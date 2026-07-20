<!-- SPDX-License-Identifier: CC-BY-4.0 -->
# AI-Assisted Writing Toolkit

A formal classification framework for AI use in writing. Includes reference editing
rules built on that framework, and an LLM-installable skill that implements them for
general manuscript editing.

**Status:** v1.9 draft — framework and editing rules are substantively complete;
installation documentation is still being written.

---

## What This Is

This toolkit has three main components.

### 1. The AI-Assisted Writing Framework

A formal classification of what "AI-Assisted Writing" means — specifically, what
operations an LLM can perform on a manuscript while leaving the human as the sole
creative author.

The framework defines five **atomic operations** (Score, Flag, Substitute, Reorder,
Expand) and classifies each as Assistive or Generative. It distinguishes assistive
operations (spell check, grammar check, consistency flagging) from generative ones
(rewriting, suggesting content) and provides a shared vocabulary authors, publishers,
and communities can use when discussing or disclosing AI involvement in a written work.

→ [framework/ai-assisted-writing-framework.md](framework/ai-assisted-writing-framework.md) — current version (v1.9 draft)

### 2. Reference Editing Rules

A set of mechanical copy- and line-editing rules in two tiers:
- **FIX rules** applied automatically using tracked changes
- **FLAG rules** that mark text for author review.

→ [reference/editing-commands.md](reference/editing-commands.md) — editing rule set (v2.1)  
→ [reference/project-level-copyediting-instructions.md](reference/project-level-copyediting-instructions.md) — generic project-level overrides  
→ [reference/data/](reference/data/) — data files (spelling variants, word lists, noun-to-verb constructions)

### 3. The Manuscript Editor Skill

An LLM-installable skill that combines the framework and editing rules into a
complete instruction set for an AI assistant. Install it in any LLM that supports
custom instructions or project memory, load your manuscript, and run editing passes.

→ [skills/manuscript-editor/SKILL.md](skills/manuscript-editor/SKILL.md) — the skill itself  
→ [skills/manuscript-editor/sweep.py](skills/manuscript-editor/sweep.py) — batch mechanical-edit sweep script  
→ [skills/manuscript-editor/sweep_config.yaml](skills/manuscript-editor/sweep_config.yaml) — rule configuration for the sweep script  
→ [skills/manuscript-editor/customizations/SCHEMA.md](skills/manuscript-editor/customizations/SCHEMA.md) — schema for per-project customizations

---

## Who It Is For

- **Writers, editors and publishers** who need a shared vocabulary for discussing
  what "AI assisted" means in terms of workflow and disclosure statements.
- **Fiction writers** who use LLM tools for editing and want a clear, defensible
  account of what they are and are not doing to their manuscripts.
- **Anyone building LLM-based writing tools** who wants a reference implementation
  of Assistive-only operations.

---

## Getting Started

1. Read the [framework](framework/ai-assisted-writing-framework.md) to understand
   the classification model.
2. Read the [editing commands](reference/editing-commands.md) to understand the
   rule set the skill applies.
3. Install the skill using the instructions for your LLM:
   - [Claude](docs/installing/claude.md)
   - [ChatGPT](docs/installing/chatgpt.md)
   - [Other LLMs](docs/installing/other-llms.md)

For the optional sweep script and its configuration, see
[docs/architecture.md](docs/architecture.md).

---

## Project Structure

```
framework/          AI-Assisted Writing classification framework
reference/          Editing rules, project instructions, and data files
skills/             LLM-installable skill implementation(s)
docs/               Installation and maintenance documentation
archive/            Preserved conversations that produced the framework
```

---

## Versions and History

The framework document tracks its own revision history internally (see the
Revision History section of the framework file).

Repository-level changes are tracked in [CHANGELOG.md](CHANGELOG.md).

Planned work is in [ROADMAP.md](ROADMAP.md).

Current versions: framework v1.9 (draft) · editing commands v2.1

---

## Licensing

This repository contains two categories of material, licensed separately.

Individual files carry an `SPDX-License-Identifier` comment — that comment is
the authoritative statement of which license applies to that file.

| Content type | License |
|---|---|
| Framework text, reference documents, docs, archive, and skill instructions | [CC BY 4.0](LICENSE-DOCS) |
| Executable code and data files | [Apache License 2.0](LICENSE-CODE) |

See [LICENSE.md](LICENSE.md) for a summary and links to both full license texts.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Archive

[archive/](archive/) contains the original conversations that produced the
framework and the editing rules, preserved as historical record.
