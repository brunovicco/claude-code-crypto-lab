# Architecture

```mermaid
flowchart TD
    user[User/Developer] --> cli[Typer CLI<br/>crypto-lab]
    user --> api[FastAPI<br/>HTTP API]
    cli --> service[Application Service]
    api --> service
    service --> risk[Risk Engine<br/>Transparent Rules]
    service --> market[Static Market Data]
    service --> policy[Asset Policy JSON]
    risk --> models[Pydantic Domain Models]
    service --> report[Markdown Report Renderer]

    claude[Claude Code] --> memory[CLAUDE.md<br/>Project Memory]
    claude --> skills[.claude/skills<br/>On-demand Skills]
    claude --> agents[.claude/agents<br/>Specialized Subagents]
    claude --> hooks[.claude/hooks<br/>Deterministic Controls]
    claude --> mcp[MCP Server<br/>crypto-lab tools]
    mcp --> service

    classDef app fill:#eef6ff,stroke:#168CFF,stroke-width:1px,color:#050B24;
    classDef claude fill:#f4f6f8,stroke:#3F444D,stroke-width:1px,color:#050B24;
    classDef guard fill:#fff4e5,stroke:#cc7a00,stroke-width:1px,color:#050B24;

    class cli,api,service,risk,market,policy,models,report app;
    class claude,memory,skills,agents,mcp claude;
    class hooks guard;
```

## Design intent

The codebase is intentionally small, deterministic, and easy for Claude Code to inspect. Domain rules live outside API and CLI layers so Claude can change risk logic without coupling it to FastAPI or Typer.

## Boundaries

- `models.py`: typed contract.
- `risk.py`: educational risk rules.
- `market_data.py`: deterministic price data.
- `policy.py`: static metadata.
- `service.py`: dependency wiring.
- `api.py`: HTTP boundary.
- `cli.py`: command-line boundary.
- `report.py`: markdown rendering.
