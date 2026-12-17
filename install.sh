#!/bin/zsh
# One-step install of the Remake System on a Mac (Apple silicon or Intel). Safe to run again.
#   cd remake-system && ./install.sh
# Installs: ffmpeg, Python 3.12, git (Homebrew) · rea-video CLI + skill + speech add-on · this package's Python env
#           · the local models (fetched once) · the /remake command for Claude Code · config.yaml
# It spends no credits and needs no API keys.
set -e
SYS="${0:A:h}"; cd "$SYS"
say(){ print -P "%F{cyan}==>%f $1"; }
warn(){ print -P "%F{yellow}!!%f $1"; }

[[ "$(uname)" == Darwin ]] || { echo "macOS only."; exit 1; }

# 1. Homebrew + system tools
if ! command -v brew >/dev/null; then
  echo "Homebrew is needed. Install it from https://brew.sh (one command), open a new Terminal, then run ./install.sh again."; exit 1
fi
for f in ffmpeg python@3.12 git; do
  brew list --versions $f >/dev/null 2>&1 || { say "brew install $f"; brew install $f; }
done
PY312="$(brew --prefix)/bin/python3.12"; [[ -x "$PY312" ]] || PY312="$(brew --prefix python@3.12)/bin/python3.12"

# 2. rea-video (the reference breakdown tool), installed with its own installer, never modified
if ! command -v rea-video >/dev/null; then
  RV="${REA_VIDEO_DIR:-$HOME/rea-video}"
  [[ -d "$RV/.git" ]] || { say "cloning rea-video to $RV"; git clone https://github.com/JuneYaooo/rea-video "$RV"; }
  say "installing rea-video"; (cd "$RV" && PYTHON_BIN="$PY312" bash scripts/install_skill.sh)
  export PATH="$HOME/.local/bin:$PATH"
fi
command -v rea-video >/dev/null || { warn "rea-video is not on PATH. Open a new Terminal and run ./install.sh again."; exit 1; }
RVPY="$(head -1 "$(command -v rea-video)" | sed 's/^#!//')"
if [[ -x "$RVPY" ]] && ! "$RVPY" -c "import sherpa_onnx" 2>/dev/null; then
  say "adding speech recognition to rea-video"; "$RVPY" -m pip install -q sherpa-onnx || warn "could not add sherpa-onnx to rea-video; lines will come from captions only"
fi

# 3. This package's own Python env (numpy, Pillow, sherpa-onnx)
[[ -x .venv/bin/python ]] || { say "creating .venv"; "$PY312" -m venv .venv; }
say "installing Python packages"; .venv/bin/python -m pip install -q --upgrade pip numpy pillow sherpa-onnx

# 4. Per-machine config
[[ -f config.yaml ]] || { cp config.example.yaml config.yaml; say "made config.yaml (edit it: approver, output folder, Higgsfield workspace)"; }

# 5. Local models: one tiny test video through rea-video fetches them (about 1 GB, only the first time)
T="$(mktemp -d)"
ffmpeg -loglevel error -y -f lavfi -i "testsrc2=s=360x640:d=4" -f lavfi -i "sine=frequency=220:duration=4" -shortest -c:v libx264 -pix_fmt yuv420p -c:a aac "$T/t.mp4"
say "fetching local models (first run can take several minutes)"
rea-video decompose "$T/t.mp4" -o "$T/out" --lang en >/dev/null 2>&1 || warn "model warm-up did not finish; rea-video will fetch models on first real use"
rea-video asr "$T/t.mp4" >/dev/null 2>&1 || true
rm -rf "$T"

# 6. The /remake command for Claude Code
mkdir -p "$HOME/.claude/skills/remake"
sed "s#__SYS__#$SYS#g" skill/SKILL.template.md > "$HOME/.claude/skills/remake/SKILL.md"
say "installed /remake into ~/.claude/skills/remake"

# 7. Self-test
for t in tools/*.py; do .venv/bin/python -I -m py_compile "$t"; done; rm -rf tools/__pycache__
echo '{"resolution":"480p","frames":1,"clips":[4]}' > /tmp/remake_q.json && tools/py tools/credit_quote.py /tmp/remake_q.json >/dev/null && rm /tmp/remake_q.json
M="${REA_VIDEO_MODELS:-$HOME/.cache/rea-video/models}"
[[ -d "$M/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17" ]] && say "speech model: ok" || warn "speech model not fetched yet (word check needs it): run 'rea-video asr <any video>' once"
say "done. Next: sign in to Claude Code with your own account, connect Higgsfield (see README), then type /remake in Claude Code."
