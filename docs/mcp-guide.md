# MCP Guide

This project includes a local stdio MCP server configured in `.mcp.json`.

## Why MCP here?

MCP lets Claude Code call structured tools instead of scraping project files or relying only on prompt context. In this demo, MCP exposes read-only domain tools:

- supported assets;
- asset policy metadata;
- risk rules;
- sample portfolio analysis.

## Start

```bash
python -m pip install -e '.[mcp]'
claude
/mcp
```

Then ask:

```text
Use the crypto-lab MCP server to list supported assets and summarize the current risk rules.
```

## Design rules

- Keep MCP tools read-only by default.
- Return structured data.
- Do not expose secrets.
- Avoid real trading or wallet operations.
- Keep tool names specific and predictable.
