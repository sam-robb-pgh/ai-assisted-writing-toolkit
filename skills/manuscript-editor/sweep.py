# SPDX-License-Identifier: Apache-2.0
"""
sweep.py — config-driven mechanical pass over a DOCX chapter region.

Reads sweep_config.yaml (rule_id -> tier/type/pattern), scopes to a chapter
by locating its heading paragraph and the next chapter's heading paragraph,
and:

  tier: sweep             -> applies the fix as a tracked change (w:ins/w:del)
  tier: sweep_candidates  -> logs every match to the report; NEVER modifies XML
  tier: context           -> ignored entirely (not machine-actionable)

Modes:
  --mode dry-run  (default) Nothing is written to document.xml. The report
                  shows exactly what *would* change for every sweep rule,
                  plus the candidate list, so you can eyeball it first.
  --mode apply    Sweep-tier fixes are written into document.xml as proper
                  tracked changes. Candidates are still only reported, never
                  auto-applied — that's the point of that tier.

Safety, consistent with the manual editing done this session:
  - Only touches <w:r> runs whose <w:rPr> contains nothing outside a small
    whitelist (sz, i, b, highlight, vertAlign, u). A run containing
    <w:commentReference>, <w:lastRenderedPageBreak/>, or any other rPr
    override is left untouched and logged as "skipped (unsafe run)" —
    never guessed at.
  - Uses defusedxml.minidom (same library the skill's merge_runs.py uses)
    for DOM-safe editing instead of raw string splicing.
  - Revision ids are a simple incrementing counter starting at --start-id;
    pass a value above whatever you've already used by hand this session.
    Do NOT rely on the 5000 default once a session is underway — it exists
    only for a cold start on a fresh document. Determine the next available
    id once per session (grep max existing w:id, +1), track it as a running
    counter across every manual edit and every sweep.py invocation, and pass
    --start-id explicitly from that counter each time. After each run, advance
    the counter by however many ids this run consumed (2 per applied fix —
    one w:del, one w:ins).

Usage:
    python sweep.py --dir unpacked/ --config sweep_config.yaml \
        --chapter-start "Chapter 6: Failure" --chapter-end "Chapter 7: Werething" \
        --mode dry-run --report report_ch6.json

    # after reviewing the report:
    python sweep.py --dir unpacked/ --config sweep_config.yaml \
        --chapter-start "Chapter 6: Failure" --chapter-end "Chapter 7: Werething" \
        --mode apply --start-id 5000 --report report_ch6.json
"""

import argparse
import json
import re
import sys
from pathlib import Path

import defusedxml.minidom
import yaml

WORDML_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
RPR_WHITELIST = {"sz", "i", "b", "highlight", "vertAlign", "u"}

SMALL_NUMS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight",
              "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
              "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


# ---------------------------------------------------------------------------
# Number <-> word conversion (no external dependency; handles 0-9999, which
# covers practical fiction usage — ages, dates, casualty counts, etc.)
# ---------------------------------------------------------------------------

def num_to_words(n: int) -> str:
    if n < 0 or n > 9999:
        raise ValueError(f"out of supported range: {n}")
    if n < 20:
        return SMALL_NUMS[n]
    if n < 100:
        tens, rem = divmod(n, 10)
        return TENS[tens] + (f"-{SMALL_NUMS[rem]}" if rem else "")
    if n < 1000:
        hund, rem = divmod(n, 100)
        return SMALL_NUMS[hund] + " hundred" + (f" {num_to_words(rem)}" if rem else "")
    thou, rem = divmod(n, 1000)
    return num_to_words(thou) + " thousand" + (f" {num_to_words(rem)}" if rem else "")


_WORD_TO_NUM = {w: i for i, w in enumerate(SMALL_NUMS)}
_WORD_TO_NUM.update({w: (i + 2) * 10 for i, w in enumerate(TENS) if w})


def words_to_num(phrase: str):
    """Best-effort parse of a spelled-out number phrase back to an int, or None."""
    words = re.split(r"[\s-]+", phrase.lower().strip())
    total, current = 0, 0
    matched_any = False
    for w in words:
        if w == "hundred":
            current = (current or 1) * 100
            matched_any = True
        elif w == "thousand":
            total += (current or 1) * 1000
            current = 0
            matched_any = True
        elif w in _WORD_TO_NUM:
            current += _WORD_TO_NUM[w]
            matched_any = True
        elif w in ("and", ""):
            continue
        else:
            return None
    if not matched_any:
        return None
    return total + current


NUMBER_WORD_PATTERN = (
    r"\b(?:(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|"
    r"fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|"
    r"sixty|seventy|eighty|ninety)(?:-\w+)?(?:\s+hundred)?(?:\s+(?:and\s+)?\w+)?"
    r"(?:\s+thousand)?(?:\s+(?:and\s+)?[\w-]+)?)\b"
)


# ---------------------------------------------------------------------------
# Named replacement-function handlers (for rules where a plain regex
# replacement string isn't expressive enough)
# ---------------------------------------------------------------------------

def _fn_capitalize_group_2(m: re.Match) -> str:
    return m.group(1) + m.group(2).upper()


def _fn_normalize_ampm(m: re.Match) -> str:
    time_part = m.group(1)
    suffix = m.group(2).lower().replace(".", "")
    suffix = "a.m." if suffix.startswith("a") else "p.m."
    return f"{time_part} {suffix}"


def _fn_numeral_to_word_plus_percent(m: re.Match) -> str:
    n = int(m.group(1))
    return f"{num_to_words(n)} percent"


REPLACEMENT_FNS = {
    "capitalize_group_2": _fn_capitalize_group_2,
    "normalize_ampm": _fn_normalize_ampm,
    "numeral_to_word_plus_percent": _fn_numeral_to_word_plus_percent,
}


# ---------------------------------------------------------------------------
# Rule handlers: each returns a list of (start, end, matched_text, replacement)
# spans for a given run's plain text. `replacement` is None for
# sweep_candidates rules (location only, never applied).
# ---------------------------------------------------------------------------

def find_regex_matches(text, rule, apply_replacement):
    spans = []
    patterns = rule.get("patterns") or {"_": rule.get("pattern")}
    for _, pat in patterns.items():
        if not pat:
            continue
        flags = re.IGNORECASE if rule.get("case_insensitive") else 0
        for m in re.finditer(pat, text, flags):
            if m.group(0) == "":
                continue  # zero-width or no-op match, never a real fix
            replacement = None
            if apply_replacement:
                if "replacement_fn" in rule:
                    fn = REPLACEMENT_FNS.get(rule["replacement_fn"])
                    replacement = fn(m) if fn else None
                elif "replacement" in rule:
                    replacement = m.expand(rule["replacement"])
            if replacement is not None and replacement == m.group(0):
                continue  # no-op: proposed fix doesn't actually change anything
            spans.append((m.start(), m.end(), m.group(0), replacement))
    return spans


def find_lookup_matches(text, rule, apply_replacement):
    table = rule.get("table") or {}
    if not table:
        return []  # table_ref external files: see load_external_table()
    spans = []
    alt = "|".join(re.escape(k) for k in sorted(table, key=len, reverse=True))
    if not alt:
        return []
    for m in re.finditer(rf"\b(?:{alt})\b", text):
        replacement = table.get(m.group(0)) if apply_replacement else None
        spans.append((m.start(), m.end(), m.group(0), replacement))
    return spans


def find_word_list_matches(text, rule):
    words = rule.get("words") or []
    if not words:
        return []
    variants = rule.get("include_variants", [])
    alts = []
    for w in words:
        alts.append(re.escape(w))
        for v in variants:
            alts.append(re.escape(w) + v)
    pattern = r"\b(?:" + "|".join(alts) + r")\b"
    # also merge any explicit phrase_patterns (e.g. "could see", "the sound of")
    spans = [(m.start(), m.end(), m.group(0), None)
             for m in re.finditer(pattern, text, re.IGNORECASE)]
    for _, pat in (rule.get("phrase_patterns") or {}).items():
        spans += [(m.start(), m.end(), m.group(0), None)
                  for m in re.finditer(pat, text, re.IGNORECASE)]
    return spans


def is_heading_paragraph(para):
    ppr = get_child(para, "w:pPr")
    if ppr is None:
        return False
    style = get_child(ppr, "w:pStyle")
    if style is None:
        return False
    val = style.getAttribute("w:val") or ""
    return val.startswith("Heading") or val.startswith("Title")


def next_run_is_superscript(para, run):
    runs = _all_runs(para)
    try:
        idx = runs.index(run)
    except ValueError:
        return False
    if idx + 1 >= len(runs):
        return False
    nxt = runs[idx + 1]
    rpr = get_child(nxt, "w:rPr")
    if rpr is None:
        return False
    va = get_child(rpr, "w:vertAlign")
    return va is not None and va.getAttribute("w:val") == "superscript"


def find_number_conversion_matches(text, rule, apply_replacement, ordinal_guard=False):
    direction = rule.get("direction")
    spans = []
    if direction == "numeral_to_words":
        lo, hi = rule.get("range", [0, 99])
        for m in re.finditer(r"\b\d+\b", text):
            n = int(m.group(0))
            if lo <= n <= (hi if hi is not None else 10**9):
                if _in_exception(text, m.start(), m.end(), rule.get("exceptions", [])):
                    continue
                # ordinal guard: skip if this number is the tail of the run
                # AND the next sibling run is a superscript "st/nd/rd/th"
                if ordinal_guard and m.end() == len(text):
                    continue
                repl = num_to_words(n) if apply_replacement else None
                spans.append((m.start(), m.end(), m.group(0), repl))
    elif direction == "words_to_numeral":
        lo, hi = rule.get("range", [101, None])
        for m in re.finditer(NUMBER_WORD_PATTERN, text, re.IGNORECASE):
            n = words_to_num(m.group(0))
            if n is None:
                continue
            if n >= lo and (hi is None or n <= hi):
                repl = str(n) if apply_replacement else None
                spans.append((m.start(), m.end(), m.group(0), repl))
    return spans


def _in_exception(text, start, end, exceptions):
    for exc in exceptions:
        pat = exc.get("pattern")
        if not pat:
            continue
        for m in re.finditer(pat, text):
            if m.start() <= start and end <= m.end():
                return True
    return False


def load_external_table(rule, config_dir: Path):
    ref = rule.get("table_ref")
    if not ref:
        return None
    path = config_dir / ref
    if not path.exists():
        return None
    with open(path) as f:
        data = yaml.safe_load(f) or {}
    return data.get("table", data)


# ---------------------------------------------------------------------------
# DOM helpers
# ---------------------------------------------------------------------------

def qname(local, dom):
    """Resolve the w: prefix actually used in this document (usually 'w')."""
    return f"w:{local}"


def is_run(node):
    return node.nodeType == node.ELEMENT_NODE and (node.tagName == "w:r")


def get_child(elem, tag):
    for c in elem.childNodes:
        if c.nodeType == c.ELEMENT_NODE and c.tagName == tag:
            return c
    return None


def get_text(elem):
    t = get_child(elem, "w:t")
    if t is None:
        return None
    return "".join(n.data for n in t.childNodes if n.nodeType == n.TEXT_NODE)


def run_is_safe(run):
    """Whitelist check: skip anything with commentReference, page breaks, or
    an rPr override outside the small formatting set already in use."""
    for c in run.childNodes:
        if c.nodeType != c.ELEMENT_NODE:
            continue
        local = c.tagName.split(":")[-1]
        if local == "commentReference" or local == "lastRenderedPageBreak":
            return False
        if local == "rPr":
            for rc in c.childNodes:
                if rc.nodeType == rc.ELEMENT_NODE:
                    rlocal = rc.tagName.split(":")[-1]
                    if rlocal not in RPR_WHITELIST:
                        return False
    return True


def find_chapter_paragraphs(root, start_marker, end_marker):
    paras = []

    def walk(node):
        for c in node.childNodes:
            if c.nodeType == c.ELEMENT_NODE:
                if c.tagName == "w:p":
                    paras.append(c)
                else:
                    walk(c)
    walk(root)

    def para_text(p):
        parts = []
        for r in _all_runs(p):
            t = get_text(r)
            if t:
                parts.append(t)
        return "".join(parts)

    start_idx = end_idx = None
    for i, p in enumerate(paras):
        if start_marker in para_text(p):
            start_idx = i
            break
    if start_idx is None:
        raise ValueError(f"chapter-start marker not found: {start_marker!r}")
    if end_marker:
        for i in range(start_idx + 1, len(paras)):
            if end_marker in para_text(paras[i]):
                end_idx = i
                break
        if end_idx is None:
            raise ValueError(f"chapter-end marker not found: {end_marker!r}")
    else:
        end_idx = len(paras)

    return paras[start_idx:end_idx]


def _all_runs(node):
    runs = []

    def walk(n):
        for c in n.childNodes:
            if c.nodeType == c.ELEMENT_NODE:
                if is_run(c):
                    runs.append(c)
                else:
                    walk(c)
    walk(node)
    return runs


def clone_rpr(dom, run):
    rpr = get_child(run, "w:rPr")
    return rpr.cloneNode(True) if rpr is not None else None


def make_run(dom, rpr_clone, text, tag="w:t"):
    r = dom.createElement("w:r")
    if rpr_clone is not None:
        r.appendChild(rpr_clone.cloneNode(True))
    t = dom.createElement(tag)
    t.setAttribute("xml:space", "preserve")
    t.appendChild(dom.createTextNode(text))
    r.appendChild(t)
    return r


def apply_spans_to_run(dom, run, spans, author, id_counter):
    """Replace `run` in its parent with a sequence of runs implementing the
    tracked-change split for each (start,end,matched,replacement) span."""
    text = get_text(run)
    parent = run.parentNode
    rpr_clone = clone_rpr(dom, run)

    spans = sorted(spans, key=lambda s: s[0])
    pieces = []
    cursor = 0
    for start, end, matched, replacement in spans:
        if start > cursor:
            pieces.append(make_run(dom, rpr_clone, text[cursor:start]))
        del_el = dom.createElement("w:del")
        del_el.setAttribute("w:id", str(next(id_counter)))
        del_el.setAttribute("w:author", author)
        del_el.setAttribute("w:date", "2026-07-17T00:00:00Z")
        del_el.appendChild(make_run(dom, rpr_clone, matched, tag="w:delText"))
        pieces.append(del_el)

        ins_el = dom.createElement("w:ins")
        ins_el.setAttribute("w:id", str(next(id_counter)))
        ins_el.setAttribute("w:author", author)
        ins_el.setAttribute("w:date", "2026-07-17T00:00:00Z")
        ins_el.appendChild(make_run(dom, rpr_clone, replacement, tag="w:t"))
        pieces.append(ins_el)
        cursor = end
    if cursor < len(text):
        pieces.append(make_run(dom, rpr_clone, text[cursor:]))

    for piece in pieces:
        parent.insertBefore(piece, run)
    parent.removeChild(run)


# ---------------------------------------------------------------------------
# Main sweep
# ---------------------------------------------------------------------------

def id_gen(start):
    n = start
    while True:
        yield n
        n += 1


def run_sweep(dom, root, rules, paragraphs, mode, author, start_id, style_class_filter, config_dir):
    counter = id_gen(start_id)
    report = {"applied": [], "candidates": [], "skipped_unsafe_runs": 0, "errors": []}

    for rule_id, rule in rules.items():
        tier = rule.get("tier")
        if tier not in ("sweep", "sweep_candidates"):
            continue
        sc = rule.get("style_class")
        if style_class_filter != "all" and sc and sc != style_class_filter:
            continue

        rtype = rule.get("type")
        scope = rule.get("scope")
        for para in paragraphs:
            if is_heading_paragraph(para):
                continue
            runs_with_text = [r for r in _all_runs(para) if get_text(r)]
            for idx, run in enumerate(runs_with_text):
                text = get_text(run)
                if scope == "paragraph_start" and idx != 0:
                    continue
                if scope == "paragraph_end" and idx != len(runs_with_text) - 1:
                    continue
                if not run_is_safe(run):
                    if tier == "sweep":
                        report["skipped_unsafe_runs"] += 1
                    continue

                try:
                    apply_now = (tier == "sweep" and mode == "apply")
                    want_preview = (tier == "sweep")
                    if rtype == "regex":
                        spans = find_regex_matches(text, rule, apply_now or want_preview)
                    elif rtype == "lookup":
                        table = rule.get("table")
                        if not table:
                            ext = load_external_table(rule, config_dir)
                            if ext:
                                rule = {**rule, "table": ext}
                        spans = find_lookup_matches(text, rule, apply_now or want_preview)
                    elif rtype == "number_conversion":
                        guard = next_run_is_superscript(para, run)
                        spans = find_number_conversion_matches(text, rule, apply_now or want_preview, ordinal_guard=guard)
                    elif rtype == "word_list":
                        spans = find_word_list_matches(text, rule)
                    else:
                        continue
                except Exception as e:
                    report["errors"].append({"rule": rule_id, "error": str(e), "text": text[:80]})
                    continue

                if not spans:
                    continue

                if tier == "sweep_candidates":
                    for s in spans:
                        report["candidates"].append({
                            "rule": rule_id, "description": rule.get("description"),
                            "match": s[2], "context": text[max(0, s[0]-30):s[1]+30],
                            "style_class": sc,
                        })
                    continue

                # tier == sweep
                usable = [s for s in spans if s[3] is not None]
                if not usable:
                    continue
                for s in usable:
                    report["applied"].append({
                        "rule": rule_id, "description": rule.get("description"),
                        "before": s[2], "after": s[3],
                        "context": text[max(0, s[0]-30):s[1]+30],
                    })
                if mode == "apply":
                    apply_spans_to_run(dom, run, usable, author, counter)

    return report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--dir", required=True, help="unpacked docx directory")
    p.add_argument("--config", required=True, help="sweep_config.yaml path")
    p.add_argument("--chapter-start", required=True, help="text found in the chapter's heading paragraph")
    p.add_argument("--chapter-end", default=None, help="text found in the next chapter's heading paragraph (omit for last chapter)")
    p.add_argument("--mode", choices=["dry-run", "apply"], default="dry-run")
    p.add_argument("--author", default="Claude")
    p.add_argument("--start-id", type=int, default=5000,
                    help="Starting w:id for tracked changes. The 5000 default is only "
                         "for a cold start on an untouched document — once a session is "
                         "underway, pass the current running counter (see module "
                         "docstring), not this default.")
    p.add_argument("--style-class", choices=["all", "craft", "personal"], default="all")
    p.add_argument("--report", default=None, help="write JSON report here (also printed as a summary)")
    args = p.parse_args()

    doc_path = Path(args.dir) / "word" / "document.xml"
    config_dir = Path(args.config).parent
    with open(args.config) as f:
        cfg = yaml.safe_load(f)
    rules = cfg["rules"]

    dom = defusedxml.minidom.parse(str(doc_path))
    root = dom.documentElement

    try:
        paragraphs = find_chapter_paragraphs(root, args.chapter_start, args.chapter_end)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    report = run_sweep(dom, root, rules, paragraphs, args.mode, args.author,
                        args.start_id, args.style_class, config_dir)

    if args.mode == "apply":
        doc_path.write_bytes(dom.toxml(encoding="UTF-8"))

    summary = {
        "mode": args.mode,
        "paragraphs_scanned": len(paragraphs),
        "sweep_fixes": len(report["applied"]),
        "candidates_found": len(report["candidates"]),
        "skipped_unsafe_runs": report["skipped_unsafe_runs"],
        "errors": len(report["errors"]),
    }
    print(json.dumps(summary, indent=2))

    if args.report:
        with open(args.report, "w") as f:
            json.dump(report, f, indent=2)
        print(f"Full report written to {args.report}")


if __name__ == "__main__":
    main()
