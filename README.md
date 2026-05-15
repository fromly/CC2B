# Work Brain Starter Kit

Version: 0.1

This is a self-installable, local-first second work brain for a non-technical
operator. It is designed to work with OpenAI Codex, Claude Code, or Cursor.

It does not require VPN, OpenRouter, Hermes, Obsidian Sync, servers, or custom
runtime infrastructure.

## What It Does

- Uses a local Obsidian vault as the durable work memory.
- Helps an AI agent scan Slack, Gmail, Calendar, Drive, Docs, Sheets, Slides,
  Atlassian, and Glean through existing MCP/connectors.
- Builds a compiled wiki instead of a pile of notes.
- Produces daily, weekly, monthly, and quarterly "work newspaper" digests.
- Helps the user set priorities and keeps scans action-aware.
- Supports journaling, voice-note summaries, file-link comments, email context,
  and objective advice.
- Publishes only curated knowledge to an Atlassian team wiki when approved.

## What It Does Not Do

- It does not store tokens in the repo.
- It does not bypass company permissions.
- It does not auto-send Slack, Gmail, Calendar, or Atlassian changes.
- It does not publish private notes without approval.
- It does not require Obsidian plugins.

## Quick Start

1. Extract the zip.
2. Open this folder in Codex, Claude Code, or Cursor.
3. Run:

```bash
./install.sh
```

4. Open `vault/` in Obsidian.
5. Ask your AI agent:

```text
Run the context_eng setup for my Work Brain. Configure channels, priorities,
daily refresh, backwards scan, digest cadence, and safe team sharing. Use the
rules in AGENTS.md or CLAUDE.md.
```

Optional later, after setup:

```bash
python3 scripts/install_obsidian_skills.py
```

This offers to install Kepano's Obsidian skills for skills-compatible agents.

## Required Before Use

The user should already have:

- Obsidian installed locally.
- Codex, Claude Code, or Cursor installed and working.
- Company-approved MCP/connectors already configured for Slack, Google
  Workspace, Atlassian, and Glean.
- Atlassian access and token configured in the approved agent/secret store.

Do not paste tokens into chat.

## Core Loop

```text
Connectors -> source packets -> compiled wiki -> digest -> priorities/actions
```

Every day:

- Check the last 24 hours per enabled channel.
- Update the channel status dashboard.
- Compile durable knowledge into the wiki.
- Produce a daily newspaper digest.
- Propose actions, not commitments.

Gradually:

- Backscan 1 month, 3 months, 6 months, 12 months, 1-3 years, then 3+ years.
- Older content gets less detail.
- Each channel is processed independently with checkpoints.

## Main Files

- `START_HERE.md`: non-technical starting point.
- `AGENTS.md`: OpenAI/Codex instructions.
- `CLAUDE.md`: Claude Code instructions.
- `.cursor/rules/work-brain.mdc`: Cursor guidance.
- `CURSOR.md`: human-readable Cursor notes.
- `vault/`: local Obsidian vault.
- `skills/`: agent skills for setup, priorities, journaling, digest, and team
  sharing.
- `routines/`: daily and backscan routine prompts.
- `docs/`: setup and safety references.
- `scripts/`: local helper scripts with no external dependencies.
