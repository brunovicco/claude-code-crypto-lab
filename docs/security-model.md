# Security and Governance Model

## What is deterministic vs advisory

| Mechanism       | Type                | Enforcement strength     |
| --------------- | ------------------- | ------------------------ |
| `CLAUDE.md`     | Prompt memory       | Advisory                 |
| Skills          | Prompt procedure    | Advisory/on-demand       |
| Subagents       | Specialized context | Advisory                 |
| Hooks           | Executed commands   | Deterministic            |
| CI checks       | Pipeline validation | Deterministic            |
| MCP permissions | Tool boundary       | Depends on server/config |

## Controls included

- Bash command blocking for destructive commands.
- Sensitive file edit blocking.
- Tool-use audit JSONL.
- Prompt policy guard for financial-advice/trading requests.
- Post-edit formatting for Python files.

## Risk notes

- Hooks are only as good as their coverage and shell compatibility.
- MCP tools should be read-only unless there is a strong reason to mutate state.
- Do not expose wallet keys, private keys, seed phrases, exchange credentials or personal financial data.
- Keep sample data synthetic.
