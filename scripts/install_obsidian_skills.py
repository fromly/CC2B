#!/usr/bin/env python3
from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NEXT = ROOT / "NEXT_STEPS.md"


def ask(prompt: str) -> bool:
    answer = input(f"{prompt} [y/N] ").strip().lower()
    return answer in {"y", "yes"}


def main() -> None:
    lines = [
        "# Obsidian Skills Next Steps",
        "",
        "Kepano Obsidian Skills can be installed for skills-compatible agents.",
        "",
    ]
    npx = shutil.which("npx")
    if npx and ask("Install Kepano Obsidian Skills now using npx? This contacts GitHub."):
        subprocess.run(
            [npx, "skills", "add", "https://github.com/kepano/obsidian-skills"],
            check=False,
        )
        lines.append("Attempted `npx skills add https://github.com/kepano/obsidian-skills`.")
    else:
        lines.extend(
            [
                "Manual options:",
                "",
                "- Codex CLI: copy the repo `skills/` directory into `~/.codex/skills`.",
                "- Claude Code: add the repo contents under `.claude` for the vault/project.",
                "- npx: `npx skills add https://github.com/kepano/obsidian-skills`.",
            ]
        )
    NEXT.write_text("\n".join(lines) + "\n")
    print(f"Wrote {NEXT}")


if __name__ == "__main__":
    main()

