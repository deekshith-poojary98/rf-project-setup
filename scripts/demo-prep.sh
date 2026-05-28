#!/usr/bin/env bash
# rfinit · demo recording prep
# Usage: source scripts/demo-prep.sh
#
# Stages a clean directory and sets a minimal shell prompt for asciinema.
# Source it (do not execute) so PS1 / cwd changes persist in your shell.

set -eu

STAGE_DIR="${RFINIT_DEMO_STAGE:-$HOME/rfinit-demo-stage}"
PROJECT_NAME="rfinit-demo"

echo "→ staging at $STAGE_DIR"
rm -rf "$STAGE_DIR"
mkdir -p "$STAGE_DIR"
cd "$STAGE_DIR"

export PS1='$ '
unset PROMPT_COMMAND || true
unset STARSHIP_SESSION_KEY || true
HISTFILE=/dev/null
export HISTFILE

clear
echo "✓ ready — record with:"
echo "  asciinema rec --rows 28 --cols 100 --idle-time-limit 1.5 \\"
echo "    --title 'rfinit · public alpha demo' rfinit-alpha.cast"
echo
echo "✓ then run the script in docs/guide/demo-recording.md"
echo "✓ project name to use: $PROJECT_NAME"
