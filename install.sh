#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

echo "Work Brain setup"
echo "This does not ask for tokens and does not contact external services."

if command -v python3 >/dev/null 2>&1; then
  python3 scripts/setup.py
else
  echo "Python 3 was not found. The folder is still usable. Open vault/ in Obsidian and ask your AI agent to run context_eng setup."
fi

echo
echo "Next:"
echo "1. Open vault/ in Obsidian."
echo "2. Open this folder in Codex, Claude Code, or Cursor."
echo "3. Ask: Run context_eng setup for my Work Brain."

