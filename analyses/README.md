# analyses/

One folder per analysis, named by start date and topic:

```
analyses/
└── YYYY-MM-DD-topic/
    ├── README.md        # the brief (copy templates/analysis-brief.md)
    ├── sql/             # queries, rerunnable
    ├── src/             # Python notebooks/scripts
    ├── notes.md         # assumptions log, QA notes, what changed
    └── output/          # charts/tables for sharing (no raw data)
```

Rules
- Every number in the brief traces to a script in the folder.
- Record the QA gate result (`standards/QA_GATE.md`) before sharing.
- Keep raw data and query exports out of git (blocked by `.gitignore`).
- Drop scratch tables when the analysis is done and note it in `notes.md`.
