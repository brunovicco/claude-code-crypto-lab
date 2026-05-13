---
name: commit-message
description: Generate Conventional Commit messages from the current diff. Use when preparing commits.
---

Generate a Conventional Commit message based on the current diff.

Format:

```text
<type>(<scope>): <short summary>

<body with what changed and why>

Refs: <optional>
```

Allowed types: feat, fix, docs, test, refactor, chore, ci.

Keep it factual. Do not mention Claude unless the user asks.
