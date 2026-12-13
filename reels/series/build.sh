#!/usr/bin/env bash
# build.sh <slug> : full build of one reel (voice, align, audio, render, loudness master) + QA numbers
set -euo pipefail
R="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; K="$(cd "$R/../kit" && pwd)"; E="$R/../skills/stick-figure/engine"
D="$R/$1"; PY="$K/.venv/bin/python"; export NODE_PATH="$K/node_modules"
bash "$R/series/gen.sh" "$1"
cd "$D"; mkdir -p audio
if [ ! -f audio/vo.wav ]; then
  "$PY" "$E/tools/tts_kokoro.py" am_michael 1.18
  ffmpeg -v error -y -i audio/vo_kokoro.wav -af "silenceremove=stop_periods=-1:stop_duration=0.15:stop_threshold=-38dB:stop_silence=0.1" audio/vo.wav
fi
rm -f audio/words_ref.json audio/warp.json
bash "$E/make.sh" "$D"
# measured two-pass loudness master -> -14 LUFS
M=$(ffmpeg -hide_banner -i silent.mp4 -i audio/mix.wav -map 1:a -af "loudnorm=I=-14:TP=-1.2:LRA=9:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i silent.mp4 -i audio/mix.wav -map 0:v -map 1:a -c:v copy \
  -af "loudnorm=I=-14:TP=-1.2:LRA=9:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true" \
  -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$1.part.mp4" && mv "$1.part.mp4" "$1.mp4"
echo "== QA"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$1.mp4"
ffmpeg -hide_banner -i "$1.mp4" -af ebur128 -f null - 2>&1 | grep -A1 "Integrated" | grep "I:" | tail -1
echo -n "voice gaps>=0.25s: "; ffmpeg -hide_banner -i audio/vo.wav -af silencedetect=n=-38dB:d=0.25 -f null - 2>&1 | grep -c silence_start || true
echo -n "words: "; python3 -c "import json;print(sum(len(l.split()) for l in json.load(open('script.json'))))"
