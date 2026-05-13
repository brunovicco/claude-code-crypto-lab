# Claude Code Playbook

## Mental model

Claude Code works best when you treat it as an agentic coding partner with access to your codebase, terminal, tools, hooks, memory and external context through MCP.

The productive loop is:

1. **Explore** - ask Claude to understand the relevant part of the repo.
2. **Plan** - ask for a plan before editing.
3. **Code** - let Claude make small changes.
4. **Verify** - run tests and lint.
5. **Review** - use a subagent with fresh context.
6. **Commit** - ask for a commit message or PR description.

## First prompt

```text
Give me an overview of this repository. Explain the application, Claude Code configuration, hooks, skills, subagents and MCP server. Do not edit files.
```

## Plan Mode

Use `Shift + Tab` in the Claude Code terminal until Plan Mode is active.

Prompt:

```text
I want to add a new educational risk rule. Before editing, inspect the relevant files and propose a plan with tests, acceptance criteria and safety considerations.
```

## Context management

Use:

```text
/context
/compact
/clear
```

Guidance:

- Use `/context` to understand context usage.
- Use `/compact` when continuing the same feature after a long session.
- Use `/clear` when starting a new unrelated task.
- Put stable project facts in `CLAUDE.md`.
- Put repeatable procedures in `.claude/skills`.
- Delegate focused reviews to `.claude/agents`.

## Code review

Prompt:

```text
Use the code-reviewer subagent to review my uncommitted changes. Do not edit files. Group findings by severity and include exact files.
```

## Safety

Hooks in this repo are deterministic controls. Instructions in `CLAUDE.md` are guidance. If something must always happen, prefer a hook or CI check.
