# Daily Context Refresh Routine

Goal: review the last 24 hours across enabled channels, update memory, and
produce the daily Work Brain newspaper.

## Steps

1. Read `config/channels.yaml`, `config/priorities.yaml`, and
   `vault/_meta/channel-status.md`.
2. Show the user a short status table before asking questions.
3. For each enabled daily channel, scan only the last 24 hours.
4. Respect connector permissions. If access fails, record `permission_denied`
   or `not_connected`.
5. Create or update source packets in `vault/sources/sanitized/`.
6. Update relevant wiki pages in `vault/wiki/`.
7. Update `vault/_meta/index.md`, `vault/_meta/log.md`, and
   `vault/_meta/channel-status.md`.
8. Create `vault/digests/daily/YYYY-MM-DD-daily.md`.
9. Propose actions for review. Do not send, publish, or create events without
   approval.

## Daily Highlight Rules

Prioritize:

- stakeholder changes,
- relationship context,
- commitments,
- decisions,
- risks,
- useful documents,
- meeting context,
- signals tied to the user's objectives.

Avoid:

- raw dumps,
- metrics-only summaries,
- private content without need,
- content outside permissions.

