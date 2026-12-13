#!/usr/bin/env bash
# Sets up the Reel Studio engine on a fresh Linux machine. Free, open tools only.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
python3 -m venv "${VENV:-$HOME/venv}"
source "${VENV:-$HOME/venv}/bin/activate"
pip install numpy scipy soundfile kokoro-onnx sherpa-onnx pycairo espeakng_loader
mkdir -p "$HOME/.local/share/fonts"
cp "$ROOT"/reels/couture-43/web/fonts/*.ttf "$HOME/.local/share/fonts/" 2>/dev/null || true
fc-cache -f >/dev/null || true
echo "Fonts installed. Fetch the models next:"
echo "  bash kit/setup.sh --voice   (downloads the Kokoro and Parakeet models into kit/models/)"
