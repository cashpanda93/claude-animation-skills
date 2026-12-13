#!/usr/bin/env python3
"""lint.py <reel dir> : check a reel's spec.json before rendering. Catches the mistakes the MMA series hit by hand:
  - text too wide for the 960-unit canvas (stat lines, hook lines, CTA question)
  - word cues that do not exist after captions.json rewrites ("five" -> "2005", "seven" -> "7")
  - shots longer than the 4 s limit (CTA and loop end excepted), and a reel longer than about 35.5 s
Word checks need audio/words_new.json (after align). Prints WARN lines; exit 1 on any ERROR.
"""
import json, os, re, sys

D = sys.argv[1] if len(sys.argv) > 1 else '.'
spec = json.load(open(os.path.join(D, 'spec.json')))
W = 920                     # usable width in the 960-unit canvas
# Poppins Bold caps: about 0.6 x size per character, 0.3 for narrow ones. Calibrated on this series: 'GREATEST RIVALRY' @110
# and 'SAVED THE UFC?' @120 clipped on screen; 'ALLIGATOR' @170 and '2.6 MILLION' @150 fit.
NARROW = set(" .,:;'!I1|")
MAX_SHOT, MAX_LEN = 4.05, 35.5
errs, warns = [], []
nz = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())

def width(txt, size): return size * sum(.3 if ch in NARROW else .6 for ch in txt)
def maxsize(txt): return int(W / width(txt, 1))

for i, sh in enumerate(spec['shots']):
    tag = f"shot {i} ({sh.get('scene')})"
    for L in sh.get('lines', []):
        if isinstance(L, list) and len(L) >= 3 and isinstance(L[2], (int, float)):        # stat: [text, y, size, ...]
            if width(L[0], L[2]) > W: warns.append(f"{tag}: '{L[0]}' at size {L[2]} is about {int(width(L[0], L[2]))} wide; max size {maxsize(L[0])}")
    if sh.get('scene') not in ('stat',) and sh.get('lines'):                                # hook/poster: lines=[[text,col]], sizes=[..]
        for k, L in enumerate(sh['lines']):
            size = (sh.get('sizes') or [])[k] if k < len(sh.get('sizes') or []) else 140
            if width(L[0], size) > W: warns.append(f"{tag}: hook line '{L[0]}' at size {size} is about {int(width(L[0], size))} wide; max size {maxsize(L[0])}")
    for q in sh.get('q', []) if sh.get('scene') == 'cta' else []:
        if len(q) > 24: warns.append(f"{tag}: CTA question line '{q}' is {len(q)} characters; keep it to 24 or fewer")

wf = os.path.join(D, 'audio', 'words_new.json')
if os.path.exists(wf):
    words = json.load(open(wf)); end = words[-1]['e'] + 1.4
    starts = {}
    for x in words: starts.setdefault(x['line'], x['s'])
    def cue(c):
        if isinstance(c, (int, float)): return c
        if c == 'end': return end
        if c[0] == 'e': return end + c[1]
        if c[0] == 'l': return starts[c[1]] + (c[2] if len(c) > 2 else 0)
        hits = [x for x in words if nz(x['w']) == nz(c[1])]
        if not hits: raise KeyError(c[1])
        n = c[2] if len(c) > 2 else 0
        if n < 0 and -n > len(hits): raise KeyError(f"{c[1]} (occurrence {n}, only {len(hits)})")
        return hits[n if n >= 0 else len(hits) + n]['s'] + (c[3] if len(c) > 3 else 0)
    def walk(o, path):
        if isinstance(o, list) and o and o[0] == 'w' and len(o) >= 2 and isinstance(o[1], str):
            try: cue(o)
            except KeyError as e: errs.append(f"{path}: word cue {o} not found in the aligned words ({e}); check captions.json rewrites")
        elif isinstance(o, dict):
            for k, v in o.items(): walk(v, f"{path}.{k}")
        elif isinstance(o, list):
            for k, v in enumerate(o): walk(v, f"{path}[{k}]")
    walk(spec, 'spec')
    if not errs:
        ats = [cue(sh['at']) for sh in spec['shots']]
        for i, sh in enumerate(spec['shots'][:-1]):
            d = ats[i + 1] - ats[i]
            if d > MAX_SHOT and sh.get('scene') != 'cta': warns.append(f"shot {i} ({sh.get('scene')}) runs {d:.2f} s; split it (no shot over 4 s)")
            if d < 0: errs.append(f"shot {i + 1} starts before shot {i}")
    if end > MAX_LEN: warns.append(f"reel is {end:.2f} s; trim the script or CTA to stay near 35 s")
else:
    warns.append('no audio/words_new.json yet: word cues and shot lengths not checked')

for w in warns: print('WARN ', w)
for e in errs: print('ERROR', e)
print(f"lint: {len(errs)} errors, {len(warns)} warnings")
sys.exit(1 if errs else 0)
