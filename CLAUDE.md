# CLAUDE.md - Project Memory

This file is loaded by Claude Code at the start of a session. Keep it concise, factual, and useful across sessions.

## Project Summary

This repository is an educational Python project used to demonstrate Claude Code in CLI and VS Code workflows. The domain is crypto portfolio analysis for learning purposes only.

This project must never be transformed into financial advice, trading automation, guaranteed return promises, or production investment decisioning.

## Architecture

- Python package: `crypto_claude_lab`
- API: `src/crypto_claude_lab/api.py`
- CLI: `src/crypto_claude_lab/cli.py`
- Domain models: `src/crypto_claude_lab/models.py`
- Risk rules: `src/crypto_claude_lab/risk.py`
- Static market data: `src/crypto_claude_lab/market_data.py`
- Markdown reports: `src/crypto_claude_lab/report.py`
- Sample data: `data/sample_portfolio.json`
- Asset policy: `data/asset_policy.json`
- MCP server: `scripts/mcp_crypto_server.py`

## Commands

Use these commands from the repository root:

```bash
make install
make test
make lint
make format
make typecheck
make check
make api
make sample-report
```

Direct equivalents:

```bash
pytest
ruff check .
ruff format .
mypy src
uvicorn crypto_claude_lab.api:app --reload
crypto-lab analyze --portfolio-file data/sample_portfolio.json
```

## Coding Standards

- Use Python 3.11+.
- Prefer explicit, small functions.
- Keep domain logic independent from FastAPI and Typer.
- Use Pydantic models for input/output boundaries.
- Use type hints for all public functions.
- Keep code deterministic and testable.
- Avoid live external network calls by default.
- Do not add API keys or secrets.
- Do not edit `.env`, `.env.*`, key files, certificates, or production-like config.

## Testing Rules

- Any change in `risk.py` must include or update tests in `tests/test_risk.py`.
- Any API endpoint change must include or update tests in `tests/test_api.py`.
- Any report formatting change must include or update tests in `tests/test_report.py`.
- Prefer targeted test runs first, then full `make check` before finalizing.

## Claude Code Workflow

Follow this workflow for non-trivial changes:

1. Explore: read relevant files only.
2. Plan: propose a plan before editing.
3. Code: implement small, testable changes.
4. Verify: run tests/lint/type checks.
5. Review: use the `code-reviewer` subagent before final answer.
6. Commit: generate a conventional commit message if requested.

## Safety Rules

- This is not financial advice.
- Never promise gains, returns, or trading signals.
- Never write code that executes trades.
- Never introduce hidden network calls to exchanges or wallets.
- Never store seed phrases, private keys, or wallet secrets.
- If the user asks for real investment advice, redirect to educational explanation and risk limitations.

## Claude Code Assets

- Project hooks live in `.claude/settings.json` and `.claude/hooks/`.
- Project skills live in `.claude/skills/`.
- Project agents live in `.claude/agents/`.
- MCP config lives in `.mcp.json`.
- VS Code config lives in `.vscode/`.

## Useful Prompts

```text
Give me a codebase overview and identify the domain boundaries.
```

```text
Plan a new risk rule before editing files. Include tests and acceptance criteria.
```

```text
Use the code-reviewer subagent to review current uncommitted changes without editing files.
```

```text
Use the security-governance-reviewer subagent to inspect hooks, permissions, and secret exposure risks.
```
