#!/usr/bin/env bash
# gen.sh <slug> : write web/shots.js + audio.py from spec.json, then build with make.sh
set -euo pipefail
R="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; D="$R/$1"; cd "$D"
python3 - <<'PY'
import json
spec=json.load(open('spec.json')); n=len(spec['shots'])
s=open('../series/scenes.js').read()
assert 'SHOTS.push' not in s
s+='\nconst SPEC='+json.dumps(spec)+';\n'+''.join('SHOTS.push(buildShot(SPEC.shots[%d], %d));\n'%(i,i) for i in range(n))
open('web/shots.js','w').write(s)
open('audio.py','w').write("exec(compile(open('../series/audio_gen.py').read(),'audio_gen','exec'))\n")
PY
# check the spec before anything renders (text widths, word cues, shot lengths); stops the build on a broken cue
python3 "$R/series/lint.py" "$D"
