#!/usr/bin/env python3
from __future__ import annotations

from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "vault" / "digests" / "daily" / f"{date.today().isoformat()}-daily.md"


TEMPLATE = """---
type: digest
period: daily
status: draft
created: {today}
summary: Daily Work Brain newspaper.
---

# The Work Brain Daily

Dateline: {today}

> [!summary] Front Page
> Add the three most important developments from the last 24 hours.

## Signals Worth Noticing

- 

## People And Stakeholders

- 

## Decisions And Direction

- 

## Work In Motion

- 

## Quiet Risks

- 

## Opportunities To Strengthen Relationships

- 

## Proposed Actions

| Action | Why it matters | Approval needed |
| --- | --- | --- |
|  |  |  |

## Source Trail

- Channel status: [[../_meta/channel-status]]
"""


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(TEMPLATE.format(today=date.today().isoformat()))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()

