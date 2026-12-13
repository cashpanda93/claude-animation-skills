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
# loudness master -> -14 LUFS, true peak under -1 dBTP after AAC (playbook STANDARDS: Sound).
# gain to the target, then an oversampled limiter at -3 dBFS (AAC adds about 1 dB of overshoot); the limiter
# shaves about 1 dB of loudness off a busy mix, so measure the encode once and correct the gain.
lufs() { ffmpeg -hide_banner -nostats -i "$1" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}'; }
master() { ffmpeg -v error -y -i silent.mp4 -i audio/mix.wav -map 0:v -map 1:a -c:v copy \
  -af "volume=${1}dB,aresample=192000,alimiter=limit=0.71:attack=1:release=60:level=false,aresample=48000" \
  -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart "$2.part.mp4"; }
G=$(python3 -c "print(round(-12.9-($(lufs audio/mix.wav)),2))"); master "$G" "$1"
G=$(python3 -c "print(round($G+(-14.0-($(lufs "$1.part.mp4"))),2))"); master "$G" "$1"
mv "$1.part.mp4" "$1.mp4"
echo "== QA"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$1.mp4"
ffmpeg -hide_banner -nostats -i "$1.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
echo -n "voice gaps>=0.25s: "; ffmpeg -hide_banner -i audio/vo.wav -af silencedetect=n=-38dB:d=0.25 -f null - 2>&1 | grep -c silence_start || true
echo -n "words: "; python3 -c "import json;print(sum(len(l.split()) for l in json.load(open('script.json'))))"
