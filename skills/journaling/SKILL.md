---
name: journaling
description: Help the user offload context into the Work Brain from typed notes, voice-note transcripts, Google file links, email references, Slack context, and reflections, with objective advice and memory filing.
---

# journaling

Use this skill when the user wants to offload context, reflect, process a
meeting, comment on a file, or capture a thought.

## Accepted Inputs

- typed journal notes,
- voice-note transcripts,
- Google Docs/Sheets/Slides/Drive links,
- Gmail thread references,
- Slack message/thread references,
- Atlassian issue/page references,
- rough meeting notes,
- emotional or relationship context.

If the agent cannot read an attachment or voice note, ask for a transcript or
summary.

## Workflow

1. Identify what kind of context this is.
2. Separate facts, feelings, assumptions, decisions, and possible actions.
3. Save a journal note under `vault/journal/daily/`.
4. Promote durable material to wiki pages when useful.
5. Update `vault/_meta/index.md` and `vault/_meta/log.md`.
6. Offer objective advice when it can improve the outcome.

## Advice Standard

Be useful, not sycophantic. The advice should support:

- the user's real goals,
- the relationship,
- the team or organization,
- mutual benefit,
- sustainable partnership outcomes.

Avoid turning temporary emotion into a permanent belief. Sensitive patterns
should be marked `needs-review`.

