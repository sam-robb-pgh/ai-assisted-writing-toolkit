<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# Contributing

## General

Contributions are welcome.

**Open an issue first** to describe what you want to change — this avoids
duplicated effort and ensures the change fits the project's direction
before you invest time writing it.

All contributions are accepted under the same license as the file being modified
(see the `SPDX-License-Identifier` header in each file). By submitting a
contribution, you confirm that you have the right to license it accordingly.

---

## Contributing to the Framework

The framework document (`framework/ai-assisted-writing-framework.md`) is a
formal specification, not a style guide. Changes should be grounded in the
framework's own internal logic.

Proposals to change the framework should:

- Identify the specific claim, definition, or rule being changed.
- Explain what problem the change solves or what gap it fills.
- Show that the proposed change is consistent with the rest of the document —
  particularly the Two-Dimensional Test and Three-Condition Test.

Changes that introduce ambiguity or contradiction with existing text will be
sent back for revision. Open an issue before sending a pull request.

What framework contributions are not:

- Editorial rewrites for tone or style.
- Extensions that add operations or categories not grounded in the existing model.
- Changes that resolve the framework's acknowledged limits (e.g., the
  verifiability ceiling) by weakening the standard.

---

## Contributing to the Skill Implementation

The skill implementation (`skills/manuscript-editor/`) is a reference
implementation of the framework applied to general manuscript editing.
Changes to the skill should either track changes in the framework or fill
documented implementation gaps; they should not diverge from the framework's
intent.

**Code contributions** (`sweep.py`, `sweep_config.yaml`, and related scripts):

- Follow the existing code style and comment conventions.
- Do not break existing behavior without discussion.
- Include a plain-English description of what changed and why in the PR body.

**Document contributions** (`SKILL.md`, `reference/`, `docs/`):

- Same discussion-first approach as framework contributions.
- Changes to `reference/editing-commands.md` follow the same rule: identify the
  gap, explain the rationale, show consistency.

---

## What This Project Is Not Looking For

- Additions to the editing rule set without discussion. The rule set is
  intentionally scoped.
- Changes that reinterpret the framework's core definitions without a clear
  rationale opened as an issue first.
- AI-generated contributions submitted as human-authored.
