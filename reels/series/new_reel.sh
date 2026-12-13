#!/usr/bin/env bash
# new_reel.sh <slug>  : scaffold reels/<slug> from the series kit (run from anywhere)
set -euo pipefail
R="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; S="$R/series"; D="$R/$1"
mkdir -p "$D/web" "$D/audio"
cp -r "$R/ufc-history/web/fonts" "$D/web/"
for f in lib.js chars.js env.js env2.js index.html; do cp "$R/ufc-history/web/$f" "$D/web/$f"; done
python3 - "$R" "$D" <<'PY'
import sys,re
R,D=sys.argv[1:3]
m=open(R+'/ufc-history/web/main.js').read()
m=re.sub(r"^const KEYS = .*$", "const KEYS = (() => { const k = {}; const SK = (typeof SPEC !== 'undefined' && SPEC.keys) || {}; Object.keys(SK).forEach(w => k[w] = SK[w] === 'r' ? '#ff4d4d' : '#ffd23a'); return new Proxy(k, { get: (o, w) => o[w] || (/[0-9$]/.test(w) ? '#ffd23a' : undefined) }); })();", m, flags=re.M)
open(D+'/web/main.js','w').write(m)
PY
python3 "$S/patch_main.py" "$D"
echo "scaffolded $D"
