# rfinit · public alpha demo (syntax-highlighted terminal)
# Render from repo root:  vhs scripts/demo.tape
#
# Colors need:
#   - .venv with rfinit + uv:  pip install -e .
#   - zsh (macOS default)
#   - Optional (highlight while typing):  brew install zsh-syntax-highlighting

Output assets/rfinit-alpha.gif
Output assets/rfinit-alpha.mp4

Set Shell "zsh"
Set FontFamily "Menlo"
Set FontSize 18
Set Width 1080
Set Height 680
Set Padding 28
Set Theme "TokyoNight"
Set TypingSpeed 55ms
Set PlaybackSpeed 1.0

# --- Off-camera setup ---
Hide
Type "export PATH=$PWD/.venv/bin:$PATH"
Enter
Type "source $PWD/scripts/vhs-env.zsh"
Enter
Type "rm -rf ~/rfinit-demo-stage && mkdir -p ~/rfinit-demo-stage && cd ~/rfinit-demo-stage"
Enter
Type "clear"
Enter
Show
Sleep 800ms

# --- 0:00 Intro ---
Type "rfinit --version"
Sleep 400ms
Enter
Sleep 1200ms

Type "rfinit --help"
Sleep 400ms
Enter
Sleep 3500ms

# --- 0:08 Scaffold (interactive) ---
Type "rfinit create rfinit-demo"
Sleep 400ms
Enter
Sleep 1500ms

Enter            # Test Automation
Sleep 600ms
Enter            # web
Sleep 600ms
Enter            # Browser (Playwright)
Sleep 600ms
Type "uv"
Sleep 300ms
Enter
Sleep 600ms
Enter            # default reporting
Sleep 600ms
Enter            # github
Sleep 600ms
Enter            # RobotCode
Sleep 400ms
Enter            # VSCode
Sleep 400ms
Enter            # examples
Sleep 400ms
Enter            # conflict abort
Sleep 2500ms

# --- 0:30 Structure ---
Type "cd rfinit-demo"
Enter
Sleep 400ms
Type "ls -G"
Sleep 200ms
Enter
Sleep 2500ms

# --- 0:35 Install ---
Type "uv --color always sync"
Enter
Sleep 5000ms

# --- 0:46 Browser init ---
Type "uv run rfbrowser init"
Enter
Sleep 8000ms

# --- 0:55 Run tests (Robot console colors) ---
Type "uv run robot --consolecolors on tests/ui/"
Enter
Sleep 5000ms

Sleep 2500ms
