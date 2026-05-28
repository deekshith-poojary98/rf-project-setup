# Asciinema Demo Recording

A polished, honest 60–90 second terminal demo of the rfinit golden path — for the README hero, docs homepage, talks, and OSS launch posts.

::: tip Demo opts into uv
For a tighter recording, the demo uses `--package-manager uv`. The CLI default is still `pip`; uv is a one-flag opt-in. Both are validated.
:::

## 1. Demo plan (≈ 65 seconds)

| Time | Scene | Goal | What viewer sees |
|------|-------|------|------------------|
| 0:00–0:05 | Intro | Set context | `rfinit --version` and `rfinit --help` (one screen) |
| 0:05–0:25 | Scaffold | Show the prompt UX | `rfinit create rfinit-demo` then **Enter** through prompts |
| 0:25–0:35 | Structure | Reveal what was generated | `tree` of the project (or `ls`) |
| 0:35–0:55 | Install + browser init | Real wiring works | `uv sync` then `uv run rfbrowser init` |
| 0:55–1:05 | Run tests | Payoff | `uv run robot tests/ui/` ending with **1 passed** |

Hard cap: **75 seconds**. If it runs long, trim browser init in post.

## 2. Exact recording script

### Prep (do not record this)

```bash
mkdir -p ~/rfinit-demo-stage && cd ~/rfinit-demo-stage
rm -rf rfinit-demo
clear
```

Set a clean prompt for the recording window only:

```bash
export PS1="$ "
unset PROMPT_COMMAND
```

If you use Starship, temporarily disable it:

```bash
export STARSHIP_CONFIG=/dev/null
```

### Take 1 — full take (paste these blocks one at a time, press Enter for empty prompts)

```bash
# 0:00 — intro (~5s, slow)
rfinit --version
rfinit --help
```

Pause **1 beat** so the help table is readable.

```bash
# 0:05 — interactive scaffold (~20s)
rfinit create rfinit-demo
```

When the prompts appear, press **Enter** for every default:

```
Test Automation     [Enter]
web                 [Enter]
Browser (Playwright)[Enter]
uv                  ← TYPE this (default is pip in alpha; we opt in for the demo)
default             [Enter]
github              [Enter]
y                   [Enter]   # RobotCode
y                   [Enter]   # VSCode settings
y                   [Enter]   # Include examples
abort               [Enter]
```

Pause **1 beat** at the "Project ready" panel — it is a good still frame.

```bash
# 0:25 — structure (~10s)
cd rfinit-demo
tree -L 2 -I '__pycache__|.venv'
```

(If `tree` is not installed, use `find . -not -path './.venv/*' -maxdepth 2 | sort`.)

Pause **1 beat** so the tree is readable.

```bash
# 0:35 — install + browser init (~20s)
uv sync
uv run rfbrowser init
```

`rfbrowser init` may be slow. **Plan to trim** that section in post — see Pacing below.

```bash
# 0:55 — run tests (~10s)
uv run robot tests/ui/
```

End on the **PASS** line. Do not type anything else.

### Total time

Roughly **60–75 seconds** depending on network + first-time browser install. With a warm cache, expect ~50 seconds.

## 3. Terminal environment

| Setting | Recommended |
|---------|-------------|
| Window | 100 cols × 28 rows |
| Font | JetBrains Mono / Fira Code, **16–18 pt** |
| Theme | Dark — Catppuccin Mocha, Tokyo Night, or GitHub Dark Default |
| Cursor | Block, no blink during recording |
| Prompt | `$ ` (literal) — see prep block above |
| Padding | 16–24 px around the terminal |
| OS bar | Hide menu bar / titlebar text if possible |

### Shell hygiene

```bash
# Disable noisy plugins
unset MOTD_SHOWN
unset NVM_AUTO_USE
# Keep history clean
HISTFILE=/dev/null
```

Disable autosuggestions (zsh) before recording so phantom text does not appear:

```bash
unset ZSH_AUTOSUGGEST_USE_ASYNC
bindkey -r '^I'
```

Or simply open a vanilla `zsh -f` / `bash --noprofile --norc` session for the recording.

### Directory naming

- Use a short, generic name: `rfinit-demo` — not `~/Desktop/Projects/2024/test-rfinit-shop-checkout`.
- Stage in `~/rfinit-demo-stage/` and `cd` into it before recording.
- The viewer should not see any path longer than ~30 chars.

## 4. Asciinema best practices

```bash
asciinema rec \
  --rows 28 --cols 100 \
  --idle-time-limit 1.5 \
  --title "rfinit · public alpha demo" \
  rfinit-alpha.cast
```

Key flags:

- `--idle-time-limit 1.5` — collapses pauses longer than 1.5s. Keeps the recording feeling tight without removing intentional beats.
- `--rows / --cols` — pin geometry so it embeds predictably.

### Typing rhythm

- **Type live, do not paste.** Pasted blocks look robotic.
- Aim for ~6–8 characters/sec for commands. Slower for the long `rfinit create` line.
- Hit Enter and **wait** until the previous block has rendered — do not stack commands.
- After interactive prompts finish and the success panel renders, count "one… two…" before moving on.

### Where to slow down

- The `rfinit --help` table — viewer needs to read flags.
- The "Project ready" success panel — sells the value.
- The final `1 test, 1 passed` — the payoff.

### Where to speed up (or trim in post)

- `uv sync` resolver output.
- `rfbrowser init` browser download.
- Any error retry — re-record instead of recovering on camera.

### Avoid

- Typos and backspaces — start over instead.
- Tab completion that expands long paths.
- Scrolling. If output overflows, narrow the demo or use `head -N`.
- `clear` mid-recording — it disorients viewers.

## 5. Convert to GIF / MP4 for README

Two clean options. Pick one.

### Option A — VHS (recommended for embeddable GIFs)

[VHS by Charm](https://github.com/charmbracelet/vhs) renders deterministic GIF/MP4 from a `.tape` script. No live recording needed, perfect for CI-reproducible README assets.

```bash
brew install vhs
# Optional: highlight commands while typing in the recording
brew install zsh-syntax-highlighting

# Render (sets TERM, FORCE_COLOR, TokyoNight theme, colored uv/robot)
./scripts/render-demo.sh
# or: vhs scripts/demo.tape
```

Colors in the GIF/MP4 come from **ANSI output** (Rich, uv, Robot), not from VHS painting the `.tape` file. The tape sources `scripts/vhs-env.zsh` to force color on.

The tape activates `./.venv/bin` automatically — but the venv must exist first. If your GIF comes out tiny (< 1 MB) and uniform, `rfinit` was not on PATH and every command rendered as *command not found*.

A starter tape lives at [`scripts/demo.tape`](https://github.com/your-org/rfinit/blob/main/scripts/demo.tape) in the repo.

### Option B — agg (asciinema → GIF)

If you already love your live `.cast` recording:

```bash
brew install agg
agg --theme monokai --font-size 16 --speed 1.2 \
  rfinit-alpha.cast rfinit-alpha.gif
```

Trim before converting:

```bash
asciinema cat rfinit-alpha.cast | head -n 200 > trimmed.cast
agg trimmed.cast rfinit-alpha.gif
```

### Hosting

| Asset | Where |
|-------|-------|
| `.cast` | `asciinema upload rfinit-alpha.cast` → `https://asciinema.org/a/...` |
| `.gif` | `assets/rfinit-alpha.gif` in repo, or a release tag |
| `.mp4` | GitHub release attachment (better quality than GIF) |

## 6. Demo narrative

What the viewer should feel by 1:05:

> "I could ship this layout to my team tomorrow."

What rfinit shows visually:

- ✅ **Sensible defaults** — the user just presses Enter
- ✅ **Real wiring** — `rfbrowser init` runs, tests actually pass
- ✅ **Modern stack** — RF Browser + uv + GitHub Actions
- ✅ **Clean structure** — `tests/ui`, `pages`, `resources` are familiar to web testers

What to **leave out** of the alpha demo:

- ❌ Selenium / API / mobile / desktop options
- ❌ GitLab / Jenkins CI templates
- ❌ Allure HTML viewer (CLI install adds friction; if you want it, show only the listener flag)
- ❌ Plugin system, custom generators, architecture
- ❌ "Enterprise-ready", "production-grade", "scales to thousands of tests" language
- ❌ Anything labeled **preview** in [Supported Alpha Stack](/guide/alpha-stack)

The demo should reinforce: **"rfinit gives Robot Framework users a clean, modern, validated starting point."** Nothing more.

## 7. Checklists

### Terminal setup checklist

- [ ] Window 100 × 28
- [ ] Mono font 16+
- [ ] Dark theme
- [ ] `$ ` prompt
- [ ] Vanilla shell (`zsh -f` or unset autosuggestions)
- [ ] Staged directory: `~/rfinit-demo-stage` empty
- [ ] uv installed (`uv --version` works)
- [ ] rfinit installed (`rfinit --version` works)
- [ ] Network reachable (browser binaries can download)
- [ ] Notifications muted, screen recorder NOT running

### Recording checklist

- [ ] `clear` before pressing record
- [ ] Run the demo once dry — confirm everything passes
- [ ] Record with `--idle-time-limit 1.5 --rows 28 --cols 100`
- [ ] Type live, accept defaults, no clipboard
- [ ] End on `1 test, 1 passed`
- [ ] Stop with Ctrl-D (clean exit, no `^C`)
- [ ] Watch playback once before publishing

### Post-record checklist

- [ ] Trim leading/trailing dead time
- [ ] (Optional) `agg` → GIF, or VHS → GIF/MP4
- [ ] Title and description set
- [ ] Upload to asciinema.org
- [ ] Embed in README

## 8. README embedding

asciinema (preferred — searchable, copy-paste-able, accessible):

```markdown
[![rfinit demo](https://asciinema.org/a/XXXXX.svg)](https://asciinema.org/a/XXXXX)
```

GIF (better for previews on GitHub mobile):

```markdown
![rfinit demo](./assets/rfinit-alpha.gif)
```

Side-by-side block in README hero:

```markdown
## Demo

[![rfinit demo](https://asciinema.org/a/XXXXX.svg)](https://asciinema.org/a/XXXXX)

> 65 seconds — golden path: scaffold, install, run, pass.
```

## 9. Common mistakes to avoid

- **Recording in your real shell** with custom aliases, color prompts, or git-status segments — distracts.
- **Showing your home directory path** — leaks personal info.
- **Pasting commands** — feels artificial; viewers tune out.
- **Long browser-init waits unedited** — trim or speed up.
- **Trying to demo Selenium / Allure HTML / plugin system** — out of alpha scope, undermines trust.
- **Re-recording on top of a partial cleanup** — start fresh from `~/rfinit-demo-stage/`.
- **Including error recovery on camera** — re-record. The demo is a *pitch*, not a livestream.

---

A reproducible VHS tape lives at [`scripts/demo.tape`](https://github.com/your-org/rfinit/blob/main/scripts/demo.tape).
