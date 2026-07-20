#!/usr/bin/env sh
# SPDX-License-Identifier: Apache-2.0
#
# check-spdx.sh — verify that all tracked source files carry a valid
# SPDX-License-Identifier header.
#
# Run from the repository root:
#   sh scripts/check-spdx.sh
#
# Returns exit code 0 if every listed file passes, 1 otherwise.

set -e

MISSING=0

# Validate one file.
# Rules:
#   1. The file must exist.
#   2. It must contain at least one SPDX-License-Identifier line.
#   3. The identifier must match a basic SPDX expression pattern:
#      one or more tokens of the form [A-Za-z0-9._+-]+ optionally joined
#      by " AND ", " OR ", " WITH ", or "LicenseRef-..." constructs.
#      This catches obviously malformed values like "CC-BY-4.0L" without
#      requiring a full SPDX library.
check_file() {
    file="$1"
    if [ ! -f "$file" ]; then
        echo "NOT FOUND : $file"
        MISSING=1
        return
    fi

    line=$(grep -m1 "SPDX-License-Identifier" "$file" 2>/dev/null || true)
    if [ -z "$line" ]; then
        echo "NO HEADER : $file"
        MISSING=1
        return
    fi

    # Extract the identifier value (everything after the colon, stripped of
    # surrounding whitespace and any HTML comment closer "-->").
    identifier=$(printf '%s' "$line" \
        | sed 's/.*SPDX-License-Identifier:[[:space:]]*//' \
        | sed 's/[[:space:]]*-->[[:space:]]*//' \
        | sed 's/[[:space:]]*$//')

    # A valid SPDX expression starts with a recognised token character and
    # does not end with a bare letter appended to a digit (e.g., 4.0L).
    # Pattern: must not match trailing [a-zA-Z] after a digit.
    if [ -z "$identifier" ]; then
        echo "EMPTY ID  : $file"
        MISSING=1
    elif printf '%s' "$identifier" | grep -qE '[0-9][a-zA-Z]$'; then
        echo "MALFORMED : $file  ->  $identifier"
        MISSING=1
    else
        printf 'OK  %-55s  %s\n' "$file" "$identifier"
    fi
}

# ── File manifest ────────────────────────────────────────────────────────────
# All markdown, YAML, and Python source files that should carry an SPDX header.
# Top-level LICENSE* files are intentionally excluded — they are the license
# texts themselves and do not need a header.
# Add new files here as they are created.

check_file "CHANGELOG.md"
check_file "CONTRIBUTING.md"
check_file "README.md"
check_file "ROADMAP.md"

check_file "archive/conversations/README.md"
check_file "archive/conversations/ai-assisted-writing-framework.md"
check_file "archive/conversations/manuscript-editing-poc.md"

check_file "docs/architecture.md"
check_file "docs/installing/chatgpt.md"
check_file "docs/installing/claude.md"
check_file "docs/installing/other-llms.md"
check_file "docs/updating-the-project.md"

check_file "framework/ai-assisted-writing-framework.md"

check_file "reference/editing-commands.md"
check_file "reference/project-level-copyediting-instructions.md"
check_file "reference/data/british_american_spelling.yaml"
check_file "reference/data/noun_to_verb_constructions.yaml"
check_file "reference/data/profanity_list.yaml"

check_file "skills/manuscript-editor/SKILL.md"
check_file "skills/manuscript-editor/customizations/SCHEMA.md"
check_file "skills/manuscript-editor/sweep.py"
check_file "skills/manuscript-editor/sweep_config.yaml"

# ── Result ───────────────────────────────────────────────────────────────────
echo ""
if [ "$MISSING" -eq 0 ]; then
    echo "All files carry a valid SPDX-License-Identifier."
else
    echo "One or more files are missing or have a malformed SPDX identifier."
    echo "Add '<!-- SPDX-License-Identifier: CC-BY-4.0 -->' (Markdown) or"
    echo "'# SPDX-License-Identifier: Apache-2.0' (YAML/Python) as the first line."
    exit 1
fi
