# my-skills — Yair's own skills

Your personal skills live here, separate from `../vendor/data-analytics-skills/` (Nimrod Fisher's upstream snapshot). Keeping them apart means upstream updates can replace `vendor/data-analytics-skills/` without touching anything of yours.

## Adding a skill
One folder per skill, with a `SKILL.md` entry point (same convention as upstream):

```
my-skills/
└── <skill-name>/
    ├── SKILL.md        # when to use it, steps, rules
    ├── references/     # optional supporting docs
    └── scripts/        # optional helper scripts
```

Then run `scripts/link_skills.sh` so Claude Code loads it. A skill here replaces a vendored one with the same name.

## Candidates to add (from existing work)
- **analysis-method** — definitions before queries, profile before metrics, QA gate, answer-first output.
- **no-ai-tells-writing** — writing filter that removes AI tells from drafts.
- **reply-style** — how replies and messages should sound.
- **dashboard-builder** — guided dashboard creation (Databricks Apps / Tableau).
- **release-impact** — before/after read of API, MCP and search releases.
- **slack-triage** — triage incoming requests.

## Overriding an upstream skill
If you want to change how an upstream skill behaves, copy it here under the same or a new name and edit the copy. Don't edit `vendor/`.
