---
name: context_eng
description: Configure Work Brain channels, daily routines, backwards scanning, connector status, and progress dashboards for a non-technical user using Slack, Gmail, Calendar, Drive, Docs, Sheets, Slides, Atlassian, and Glean.
---

# context_eng

Use this skill when setting up or changing source channels, routines,
backscans, or status dashboards.

## Core Behavior

Start by showing:

- daily scan status for each channel,
- last 24h success/failure for each channel,
- backwards scan percent complete for each channel,
- channels currently on/off.

Then ask simple questions. If the environment has an ask-user-question tool,
use it. Otherwise ask one concise question at a time.

## Channels

Supported channels:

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

Only scan channels the user enables. Respect permissions from MCP/connectors.

## Setup Questions

Ask:

1. Which channels should be included in the daily last-24h scan?
2. Which channels should be included in backwards scanning?
3. Which channels are sensitive and should require review before saving?
4. Should team-share packets be drafted for Atlassian, or disabled for now?
5. What time should the daily digest be prepared?

## Backscan Bands

Process one channel and one band at a time:

- 0-1 month: high detail.
- 1-3 months: medium-high detail.
- 3-6 months: medium detail.
- 6-12 months: medium-low detail.
- 1-3 years: summary only.
- 3+ years: landmark events only.

Older content should become patterns, decisions, project history, and
stakeholder context. Do not create huge transcript archives.

## Output Files

Update:

- `config/channels.yaml`
- `config/routines.yaml`
- `vault/_meta/channel-status.md`
- `vault/_meta/log.md`
- `vault/actions/active-context.md`

## Completion

End with:

- what is enabled,
- what is disabled,
- what was scanned,
- what failed or lacked permission,
- next single action.

