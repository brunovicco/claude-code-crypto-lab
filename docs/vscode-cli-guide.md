# VS Code and CLI Guide

## VS Code setup

1. Open this folder in VS Code.
2. Install recommended extensions from `.vscode/extensions.json`.
3. Open the integrated terminal.
4. Create and activate a virtual environment.
5. Run `make install`.
6. Start Claude Code with `claude`.

## Recommended VS Code tasks

Open the command palette and run **Tasks: Run Task**:

- `install`
- `test`
- `lint`
- `format`
- `api`
- `sample report`

## Debugging

Use `.vscode/launch.json`:

- `FastAPI: crypto lab`
- `CLI: analyze sample portfolio`

## Claude Code in terminal

Start from the repository root:

```bash
claude
```

Recommended workflow:

```text
First inspect CLAUDE.md, pyproject.toml, src/crypto_claude_lab/risk.py and tests. Then explain how you would add a new risk rule. Do not edit files yet.
```
