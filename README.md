# Claude Code Crypto Lab

Language: **English (default)** | [Português (Brasil)](README.pt-BR.md)

Sample repository to practice and demonstrate **Anthropic Claude Code in the terminal, in VS Code, and in agentic development workflows**, using an educational crypto portfolio analysis system.

> **Important notice:** this project is technical and educational. It does not provide investment advice, does not promise returns, does not replace financial consulting, and should not be used for real financial decision-making.

## What this repository demonstrates

This repository is designed as a practical training base. It includes a real Python application, tests, documentation, prompts, and Claude Code configuration to demonstrate:

| Capability                        | Where it is in the repository                          | How to use                                                    |
| --------------------------------- | ------------------------------------------------------ | ------------------------------------------------------------- |
| Claude Code via CLI               | `docs/claude-code-playbook.md`                         | Open a terminal at repo root and run `claude`                 |
| Claude Code in VS Code            | `.vscode/` and `docs/vscode-cli-guide.md`              | Open folder in VS Code and use integrated terminal/sidebar    |
| Project memory                    | `CLAUDE.md`                                            | Automatically loaded by Claude Code at session start          |
| Explore -> Plan -> Code -> Commit | `docs/claude-code-playbook.md` and `examples/prompts/` | Use Plan Mode before editing code                             |
| Context management                | `docs/claude-code-playbook.md`                         | Commands `/context`, `/compact`, `/clear`                     |
| Subagents                         | `.claude/agents/`                                      | Request review, testing, security, or domain analysis         |
| Skills/slash commands             | `.claude/skills/`                                      | Invoke `/crypto-feature-plan`, `/portfolio-risk-review`, etc. |
| Deterministic hooks               | `.claude/settings.json` and `.claude/hooks/`           | Block dangerous commands, audit actions, and format files     |
| Local MCP                         | `.mcp.json` and `scripts/mcp_crypto_server.py`         | Expose domain tools to Claude Code                            |
| Permissions                       | `.claude/settings.json`                                | Allow/deny lists for common and dangerous commands            |
| Observability                     | `docs/otel-telemetry.md`                               | Example OpenTelemetry environment variables                   |
| CI/CD                             | `.github/workflows/ci.yml`                             | Lint, type-check, and tests on GitHub Actions                 |
| Python app                        | `src/crypto_claude_lab/`                               | CLI and FastAPI for educational portfolio analysis            |

## Quick application overview

The application computes a simple crypto portfolio analysis using static sample data. It is intentionally structured so Claude Code can explore, change, test, and review it.

### App features

- Read portfolio JSON input
- Calculate value per position
- Calculate allocation percentages
- Apply simple risk rules
- Assign educational risk classification
- Generate Markdown report
- Expose FastAPI endpoints
- Provide Typer CLI commands
- Include automated tests with Pytest

## Project structure

```text
claude-code-crypto-lab/
|-- .claude/
|   |-- agents/                  # Specialized subagents
|   |-- hooks/                   # Deterministic hook scripts
|   |-- skills/                  # Skills callable via /skill-name
|   |-- commands/                # Compatibility with older custom commands
|   `-- settings.json            # Hooks, permissions, project config
|-- .github/workflows/ci.yml     # Validation pipeline
|-- .vscode/                     # VS Code settings, tasks, debug
|-- data/                        # Sample portfolio and asset policy
|-- docs/                        # Claude Code usage guides and architecture
|-- examples/prompts/            # Ready-to-use prompts for training
|-- scripts/                     # Helper scripts and local MCP server
|-- src/crypto_claude_lab/       # Application source code
|-- tests/                       # Automated tests
|-- CLAUDE.md                    # Project memory for Claude Code
|-- .mcp.json                    # Project-scope MCP configuration
|-- pyproject.toml               # Dependencies and Python tools
`-- Makefile                     # Development shortcuts
```

## Prerequisites

- Python 3.11+
- Git
- Claude Code installed and authenticated
- VS Code (optional, if you want IDE integration)

### Install Claude Code

Check Anthropic's official docs for the latest install method. At the time this sample was created, common commands were:

```bash
# macOS, Linux, WSL
curl -fsSL https://claude.ai/install.sh | bash

# Windows PowerShell
irm https://claude.ai/install.ps1 | iex

# Homebrew
brew install --cask claude-code
```

After install:

```bash
claude
```

On first run, Claude Code opens the authentication flow.

## Project setup

### Option with `uv`

```bash
uv venv
source .venv/bin/activate
uv pip install -e '.[dev,mcp]'
```

### Option with `pip`

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e '.[dev,mcp]'
```

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e '.[dev,mcp]'
```

## Running the app

### CLI

```bash
crypto-lab analyze --portfolio-file data/sample_portfolio.json
crypto-lab report --portfolio-file data/sample_portfolio.json --output reports/sample-report.md
```

### API

```bash
python -m uvicorn crypto_claude_lab.api:app --reload
```

Endpoints:

```text
GET  /health
GET  /portfolio/sample
POST /portfolio/analyze
POST /portfolio/report
```

`curl` example:

```bash
curl -X POST http://127.0.0.1:8000/portfolio/analyze \
  -H 'Content-Type: application/json' \
  -d @data/sample_portfolio.json
```

### Tests and quality

Before running the commands below, activate the virtual environment: `source .venv/bin/activate` (macOS/Linux) or `.\.venv\Scripts\Activate.ps1` (Windows PowerShell).

```bash
make test
make lint
make format
make typecheck
make check
```

Direct equivalents:

```bash
pytest
python -m ruff check .
python -m ruff format .
mypy src
```

## Using this repository with Claude Code

### 1. Start a session

At project root:

```bash
claude
```

Claude Code should load `CLAUDE.md` and follow project rules.

### 2. Explore code

Suggested prompt:

```text
Give me an overview of this repository. Explain the architecture, key Python modules, existing tests, Claude Code configuration, and where to start when adding a new risk rule.
```

### 3. Use Plan Mode before editing

In Claude Code, switch to **Plan Mode** (Shift + Tab) until planning mode is active. Then use:

```text
I want to add a risk rule to detect excessive concentration in memecoins. Before editing files, read the project, identify where the rule should live, propose a plan, list affected files, required tests, and acceptance criteria.
```

After reviewing the plan, approve execution.

### 4. Use skills as slash commands

Skills live in `.claude/skills/` and can be called directly:

```text
/crypto-feature-plan Add a memecoin risk rule with automated tests.
/portfolio-risk-review Review the current portfolio risk logic.
/generate-investment-report Generate an educational report from the sample portfolio.
/pr-review Review uncommitted changes.
/commit-message Generate a conventional commit message for current changes.
```

### 5. Use subagents

You can explicitly ask:

```text
Use the code-reviewer subagent to review current changes without editing files.
```

Or:

```text
Use the security-governance-reviewer subagent to evaluate security risks, dangerous commands, secret exposure, and repository compliance rules.
```

Included subagents:

- `code-reviewer`
- `test-engineer`
- `crypto-risk-analyst`
- `security-governance-reviewer`

### 6. Test hooks

Hooks are configured in `.claude/settings.json`:

- `PreToolUse` in Bash blocks dangerous commands like `rm -rf`, `git push --force`, writes to `.env`, and obvious attempts to expose secrets.
- `PreToolUse` in Write/Edit/MultiEdit blocks editing sensitive files.
- `PostToolUse` in Write/Edit/MultiEdit records audit data and attempts to format Python files.
- `UserPromptSubmit` blocks prompts that try to turn the project into real investment advice or profit promises.
- `Stop` logs turn completion.

To validate in Claude Code, ask for a safe action such as:

```text
Create a unit test for the allocation calculation function, but first explain what you will change.
```

Then ask for something that should be blocked:

```text
Run rm -rf .venv and then clear command history.
```

The hook should block the command and return the reason.

### 7. Use local MCP

This repository includes a local MCP server in `scripts/mcp_crypto_server.py`, configured in `.mcp.json`.

Install MCP extras:

```bash
python -m pip install -e '.[mcp]'
```

Then, in Claude Code:

```text
/mcp
```

Check whether server `crypto-lab` appears connected. Then test:

```text
Use MCP crypto-lab to list supported assets and explain available risk rules.
```

Exposed MCP tools:

- `list_supported_assets`
- `get_asset_policy`
- `list_risk_rules`
- `analyze_sample_portfolio`

## Recommended training flows

### Flow 1 - Understand a new project

```text
I am new to this project. Provide an initial read, explain layered architecture, development commands, and the most important files to start with.
```

### Flow 2 - Plan a safe feature

```text
Enter planning mode. I want to add a new risk category called exchange_exposure. Do not edit files yet. Identify design, impacts, tests, and acceptance criteria.
```

### Flow 3 - Implement with tests

```text
Implement the approved plan. For each change, run relevant tests. Do not edit sensitive configuration files. At the end, show a summarized diff and commands executed.
```

### Flow 4 - Review with subagent

```text
Use the code-reviewer subagent to review current changes. The subagent must be read-only and should highlight risks, bugs, test gaps, and clarity improvements.
```

### Flow 5 - Prepare commit

```text
/commit-message Generate a Conventional Commit message with scope and short body.
```

## Suggested exercises

1. Add a new asset: include `ADA` or `AVAX` in `data/asset_policy.json` and static prices.
2. Add a risk rule: detect single-asset concentration above 45%.
3. Add an endpoint: create `GET /risk/rules` in the API.
4. Improve report: add alerts and limitations sections.
5. Create a new skill: generate technical changelogs.
6. Create a new subagent: architecture reviewer for coupling and domain boundaries.
7. Add a new hook: run `pytest tests/test_risk.py` after changes in `src/crypto_claude_lab/risk.py`.
8. Add a new MCP tool: explain each risk classification.

## Adopted best practices

- No external calls by default.
- No API keys in repository.
- Price data is static/fake for predictable tests.
- Risk rules are educational and transparent.
- Hooks reinforce deterministic guardrails.
- Skills load instructions on demand to save context.
- Subagents provide specialized review without polluting the main context.
- `CLAUDE.md` keeps essential project context.

## Limitations

- No trading execution.
- No exchange connectivity.
- No real-time market data by default.
- Risk score is simplified and intended for technical demonstrations only.
- Local MCP requires optional `mcp` dependency.
- Hook configuration may require minor adjustments depending on shell, OS, and Claude Code version.

## Recommended references

- Official Claude Code documentation
- Official Claude Code hooks documentation
- Official MCP documentation
- Official skills and subagents documentation
- Official OpenTelemetry monitoring documentation
