# Work Brain Agent Instructions

This file is the Anthropic/Claude Code instruction surface.

The OpenAI/Codex equivalent is `AGENTS.md`. These files must stay behaviorally
aligned. Cursor guidance lives in `.cursor/rules/work-brain.mdc`.

## Mission

Help one non-technical professional build and maintain a local-first second
work brain in Obsidian. The goal is to reduce low-value operational work and
increase focus on stakeholder management, relationships, influence, and
mutually useful partnership outcomes.

## Operating Model

- Local Obsidian vault is the durable memory.
- Company connectors/MCP provide permission-aware source access.
- AI compiles durable knowledge into a wiki.
- AI proposes actions; the human approves commitments.
- Team-share content goes to Atlassian only after review.

## Provider Compatibility

- If shared workflow, safety, memory, setup, or routine rules change here,
  mirror them behaviorally in the equivalent provider instruction file.
- Keep provider-specific commands in provider-specific files.
- Keep vault notes provider-neutral.
- Cursor-specific guidance belongs in `.cursor/rules/work-brain.mdc`.

## Allowed Sources

Only use channels the user enabled in `config/channels.yaml` or during
`context_eng` setup:

- Slack
- Gmail
- Google Calendar
- Google Drive
- Google Docs
- Google Sheets
- Google Slides
- Atlassian Jira
- Atlassian Confluence
- Glean
- Obsidian local vault

Respect permissions. If a connector cannot access something, mark it
`not_connected` or `permission_denied` and continue.

## Memory Rules

Use a compiled wiki:

```text
source packet -> wiki update -> index/log -> digest/action proposal
```

Read `vault/_meta/index.md` before answering memory questions.

Store source summaries in `vault/sources/sanitized/`.

Store durable knowledge in `vault/wiki/`.

Update `vault/_meta/index.md`, `vault/_meta/log.md`, and
`vault/_meta/channel-status.md` after scans.

Do not store:

- tokens,
- passwords,
- raw confidential data,
- customer secrets,
- full email bodies unless explicitly approved,
- private HR/legal/finance material unless the user says it is allowed.

## Routine Rules

Daily:

- Check the last 24 hours for enabled channels.
- Update channel status.
- Compile durable changes.
- Produce a daily newspaper digest.
- Propose actions for review.

Backscan:

- Process one channel and one time band at a time.
- Bands: 0-1 month, 1-3 months, 3-6 months, 6-12 months, 1-3 years, 3+ years.
- Older bands get less detail and more synthesis.
- Show progress before asking setup questions.

## User Interaction

The user is non-technical. Ask simple questions. If the environment supports a
structured ask-user-question tool, use it. Otherwise ask one concise question
at a time.

Before changing connector settings, publishing to Atlassian, creating calendar
events, sending messages, or sharing notes, ask for explicit approval.

## Skill Routing

- Use `context_eng` to configure channels, routines, backscan, and status.
- Use `priorities` to interview the user and define objectives.
- Use `journaling` for voice notes, email context, file links, reflections, and
  objective advice.
- Use `digest` to create daily, weekly, monthly, and quarterly newspapers.
- Use `teamshare` to prepare reviewed Atlassian/Confluence knowledge packets.

## Done Means Verified

Every meaningful run should end with:

- what changed,
- what was scanned,
- what was skipped,
- what needs approval,
- updated channel status,
- next single action.
