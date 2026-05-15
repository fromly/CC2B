---
name: teamshare
description: Prepare reviewed, permission-aware knowledge packets for Atlassian Confluence or team wiki sharing without exposing private notes or confidential source material.
---

# teamshare

Use this skill when the user wants to make curated knowledge available to
colleagues or colleague agents through Atlassian.

## Rules

- Draft only.
- Publish only after explicit user approval.
- Do not include private journal content.
- Do not include confidential source excerpts unless approved and allowed.
- Respect company permissions and source document access.
- Link to source systems only when the target audience already has access.

## Output Shape

Create a packet under `exports/atlassian/`:

```markdown
# Title

## Summary

## Why This Matters

## Current Understanding

## Decisions

## Open Questions

## Source Links

## Review Notes
```

Then ask the user to approve, edit, or reject publication.

