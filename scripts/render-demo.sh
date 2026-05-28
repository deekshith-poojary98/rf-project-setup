#!/usr/bin/env bash
# Render rfinit demo GIF/MP4 with syntax-highlighted terminal output.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [[ ! -x .venv/bin/rfinit ]]; then
  echo "→ creating venv and installing rfinit…"
  python3 -m venv .venv
  .venv/bin/pip install -e .
fi

if ! command -v vhs >/dev/null 2>&1; then
  echo "Install VHS: brew install vhs"
  exit 1
fi

if [[ ! -f /opt/homebrew/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh ]] \
  && [[ ! -f /usr/local/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh ]]; then
  echo "Tip: brew install zsh-syntax-highlighting  # colors commands while typing"
fi

mkdir -p assets
rm -f assets/rfinit-alpha.gif assets/rfinit-alpha.mp4
rm -rf ~/rfinit-demo-stage

echo "→ rendering (may take ~90s)…"
vhs scripts/demo.tape

ls -lh assets/rfinit-alpha.gif assets/rfinit-alpha.mp4
echo "→ preview: open assets/rfinit-alpha.mp4"
