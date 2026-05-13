# Claude Code Telemetry Notes

Claude Code can export telemetry through OpenTelemetry when configured by environment variables or managed settings.

Example local configuration:

```bash
export CLAUDE_CODE_ENABLE_TELEMETRY=1
export OTEL_METRICS_EXPORTER=console
export OTEL_LOGS_EXPORTER=console
claude
```

For enterprise use, prefer managed settings controlled by IT/DevOps and send telemetry to your approved observability stack.

Important: subprocesses spawned by Claude Code, such as Bash tools, hooks and MCP servers, may need their own telemetry variables if you want those subprocesses to export telemetry too.
