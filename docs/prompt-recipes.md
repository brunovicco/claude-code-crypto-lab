# Prompt Recipes

## Repository overview

```text
Give me an overview of this repository. Explain the app, tests, Claude Code settings, hooks, skills, subagents and MCP server. Do not edit files.
```

## Add a risk rule

```text
Use Plan Mode. I want to add a new educational risk rule for concentration above 45% in any single asset. Do not edit yet. Propose files, tests and acceptance criteria.
```

## Implement after plan

```text
Implement the approved plan. Keep changes small. Update tests. Run targeted tests first, then full checks.
```

## Review

```text
Use the code-reviewer subagent to review uncommitted changes. Do not edit files. Group findings by severity.
```

## Security review

```text
Use the security-governance-reviewer subagent to review hooks, permissions, MCP scope and secrets exposure. Do not edit files.
```

## Report generation

```text
/generate-investment-report Improve the report format while preserving the educational disclaimer and avoiding financial advice.
```
