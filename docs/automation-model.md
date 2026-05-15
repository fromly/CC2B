# Automation Model

This kit uses agent routines, not a custom server.

## Codex

Use Codex automations if available in your environment, or run the daily
routine manually from the agent:

```text
Run the daily context refresh routine.
```

## Claude Code

Claude Code can use hooks for conversation memory if the user explicitly
approves that later. The default kit does not enable automatic transcript
capture.

Use:

```text
Run the daily context refresh routine.
```

## Cursor

Use Cursor with the rules in `.cursor/rules/work-brain.mdc`. If scheduling is
not available, run the routine manually or with an approved OS scheduler.

## Safe Default

No routine sends messages, creates calendar events, publishes Atlassian pages,
or changes source systems without explicit user approval.

