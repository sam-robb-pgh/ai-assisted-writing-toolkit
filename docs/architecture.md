<!-- SPDX-License-Identifier: CC-BY-4.0 -->
/
├── README.md
├── LICENSE                    # placeholder / TBD until license decision is made
├── CONTRIBUTING.md
├── CHANGELOG.md
├── ROADMAP.md
│
├── framework/
│   ├── ai-assisted-writing-framework.md
│   └── CHANGELOG.md
│
├── reference/
│   ├── editing-commands.md
│   ├── project-copyediting-instructions.md
│   └── data/
│       ├── british-american-spelling.yaml
│       ├── profanity-list.yaml
│       └── noun-to-verb-constructions.yaml
│
├── skills/
│   └── manuscript-editor/
│       ├── SKILL.md
│       ├── sweep_config.yaml
│       ├── sweep.py
│       ├── validate.py
│       └── customizations/
│           ├── SCHEMA.md
│           └── example.customizations.yaml
│
├── docs/
│   ├── installing/
│   │   ├── claude.md
│   │   ├── chatgpt.md
│   │   └── other-llms.md
│   ├── updating-the-project.md
│   └── architecture.md
│
└── archive/
    └── conversations/
        ├── ai-assisted-writing-framework/
        │   └── *.md   (one file per session, YAML frontmatter)
        └── manuscript-editing-poc/
            └── *.md
