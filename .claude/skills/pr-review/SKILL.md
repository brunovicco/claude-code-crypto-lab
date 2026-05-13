---
name: pr-review
description: Review current git changes before pull request. Use when the user asks for PR review or code review.
---

Review the current git diff using read-only behavior unless explicitly asked to edit.

Checklist:

- correctness;
- tests;
- type safety;
- API compatibility;
- CLI behavior;
- documentation updates;
- security and secrets;
- accidental financial advice;
- deterministic behavior.

Suggested commands:

```bash
git status --short
git diff --stat
git diff
pytest
ruff check .
mypy src
```

Return findings by severity and include exact files.
