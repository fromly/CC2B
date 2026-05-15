#!/usr/bin/env python3
from __future__ import annotations

import json
import shutil
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / ".workbrain_state"
VAULT = ROOT / "vault"


CHANNELS = [
    "slack",
    "gmail",
    "calendar",
    "drive",
    "docs",
    "sheets",
    "slides",
    "atlassian",
    "glean",
]


def yes_no(prompt: str, default: bool = False) -> bool:
    suffix = "Y/n" if default else "y/N"
    answer = input(f"{prompt} [{suffix}] ").strip().lower()
    if not answer:
        return default
    return answer in {"y", "yes"}


def detect_tools() -> dict:
    return {
        "codex": bool(shutil.which("codex")),
        "claude": bool(shutil.which("claude")),
        "cursor": bool(shutil.which("cursor")),
        "python3": bool(shutil.which("python3")),
        "npx": bool(shutil.which("npx")),
    }


def ensure_dirs() -> None:
    dirs = [
        "vault/_meta",
        "vault/_templates",
        "vault/inbox/capture",
        "vault/inbox/ai-review",
        "vault/inbox/to-compile",
        "vault/sources/sanitized",
        "vault/sources/originals-private",
        "vault/wiki/people",
        "vault/wiki/projects",
        "vault/wiki/concepts",
        "vault/wiki/patterns",
        "vault/wiki/decisions",
        "vault/wiki/questions",
        "vault/wiki/reference",
        "vault/wiki/team-share",
        "vault/maps",
        "vault/actions",
        "vault/digests/daily",
        "vault/digests/weekly",
        "vault/digests/monthly",
        "vault/digests/quarterly",
        "vault/journal/daily",
        "vault/journal/voice-notes",
        "vault/attachments",
        "exports/atlassian",
    ]
    for rel in dirs:
        (ROOT / rel).mkdir(parents=True, exist_ok=True)


def write_state(tools: dict) -> None:
    STATE.mkdir(exist_ok=True)
    selected = {}
    print("\nChoose channels to enable for daily 24-hour review.")
    for channel in CHANNELS:
        selected[channel] = {
            "daily": yes_no(f"Enable daily scan for {channel}?", False),
            "backscan": yes_no(f"Enable backwards scan for {channel}?", False),
        }
    payload = {
        "installed_at": datetime.now().isoformat(timespec="seconds"),
        "tools": tools,
        "channels": selected,
        "automation_mode": "agent_routine",
        "notes": [
            "No tokens were collected by setup.",
            "Use MCP/connector permissions already configured in the chosen agent.",
        ],
    }
    (STATE / "setup.json").write_text(json.dumps(payload, indent=2) + "\n")


def update_channel_status() -> None:
    status_md = VAULT / "_meta" / "channel-status.md"
    setup = json.loads((STATE / "setup.json").read_text())
    lines = [
        "---",
        "type: status",
        "status: active",
        f"updated: {datetime.now().date()}",
        "summary: Channel scan status and backscan progress.",
        "---",
        "",
        "# Channel Status",
        "",
        "| Channel | Daily | Backscan | Last 24h | Backscan Progress | Status |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for name, cfg in setup["channels"].items():
        daily = "on" if cfg["daily"] else "off"
        backscan = "on" if cfg["backscan"] else "off"
        lines.append(f"| {name} | {daily} | {backscan} | not run | 0% | configured |")
    status_md.write_text("\n".join(lines) + "\n")


def main() -> None:
    ensure_dirs()
    tools = detect_tools()
    print("\nDetected tools:")
    for name, found in tools.items():
        print(f"- {name}: {'found' if found else 'not found'}")
    write_state(tools)
    update_channel_status()
    print("\nSetup complete.")
    print("Open vault/ in Obsidian.")
    print("Then ask your agent to run context_eng setup.")
    if tools.get("npx"):
        print("Optional later: ask the agent before installing Kepano Obsidian skills.")


if __name__ == "__main__":
    main()

