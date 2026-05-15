#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STATUS = ROOT / "vault" / "_meta" / "channel-status.md"


def main() -> None:
    if STATUS.exists():
        print(STATUS.read_text())
    else:
        print("No channel status yet. Run ./install.sh or ask the agent to run context_eng setup.")


if __name__ == "__main__":
    main()

