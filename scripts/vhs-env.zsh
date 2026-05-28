#!/usr/bin/env zsh
# Sourced by VHS demo tape — enables terminal colors + optional command-line highlighting.

export TERM="${TERM:-xterm-256color}"
export COLORTERM=truecolor
export FORCE_COLOR=1
export CLICOLOR=1
export CLICOLOR_FORCE=1
export UV_COLOR=always
unset NO_COLOR

# Optional: syntax-highlight commands as you type (brew install zsh-syntax-highlighting)
for _zsh_hl in \
  /opt/homebrew/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh \
  /usr/local/share/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh; do
  if [[ -f "$_zsh_hl" ]]; then
    # shellcheck source=/dev/null
    source "$_zsh_hl"
    break
  fi
done
unset _zsh_hl

# Minimal prompt (no path noise)
export PS1='$ '
