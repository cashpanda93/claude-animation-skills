import numpy as np, soundfile as sf, json
from scipy import signal
SR = 44100
import json as _j, os as _os
WARP = _j.load(open('audio/warp.json')) if _os.path.exists('audio/warp.json') else None
def toNew(x):
    if not WARP: return x
    A = WARP['anchors']
    if x <= A[0][0]: return x - A[0][0] + A[0][1]
    for i in range(len(A) - 1):
        if x <= A[i + 1][0]: k = (x - A[i][0]) / (A[i + 1][0] - A[i][0]); return A[i][1] + k * (A[i + 1][1] - A[i][1])
    return x - A[-1][0] + A[-1][1]
DUR = (WARP['new_end'] + 1.4 if WARP else 37.4) + 0.6
N = int(DUR * SR)
rng = np.random.default_rng(3)
def T(n): return np.arange(n) / SR
def env(n, a=.005, d=.2, curve=4):
    t = T(n); e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) * curve / max(d, 1e-4)); return e
def place(buf, x, at, g=1.0):
    i = int(toNew(at) * SR); j = min(len(buf), i + len(x))
    if i < 0 or i >= len(buf): return
    buf[i:j] += x[:j - i] * g
def bp(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), min(hi / (SR / 2), .99)], 'band'); return signal.lfilter(b, a, x)
def lp(x, f, order=2):
    b, a = signal.butter(order, f / (SR / 2), 'low'); return signal.lfilter(b, a, x)
def hp(x, f, order=2):
    b, a = signal.butter(order, f / (SR / 2), 'high'); return signal.lfilter(b, a, x)

# ---------------- SFX ----------------
def whoosh(dur=.35, up=True):
    n = int(dur * SR); x = rng.standard_normal(n); t = T(n)
    lo, hi = bp(x, 250, 1200), bp(x, 1500, 6000); k = np.linspace(0, 1, n) if up else np.linspace(1, 0, n)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return (lo * (1 - k) + hi * k) * e * 1.6
def thud(f0=70, dur=.35, g=1):
    n = int(dur * SR); t = T(n); f = f0 * (1 + 1.5 * np.exp(-t * 30))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12)
    x += lp(rng.standard_normal(n), 900) * np.exp(-t * 40) * .6
    return x * g
def clang(f0=520, dur=1.0):
    n = int(dur * SR); t = T(n); x = np.zeros(n)
    for k, (r, a, d) in enumerate([(1, 1, 5), (2.76, .6, 7), (5.4, .4, 10), (8.9, .25, 14), (1.5, .5, 6)]):
        x += a * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t * d)
    x += hp(rng.standard_normal(n), 2000) * np.exp(-t * 60) * .8
    return x * .5 + thud(90, dur, .7)[:n]
def pluck(f, dur=.5, bright=.5):
    n = int(dur * SR); p = int(SR / f); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = bright * buf[i % p] + (1 - bright) * .5 * (buf[i % p] + buf[(i + 1) % p]) * .996 if False else .5 * (buf[i % p] + buf[(i + 1) % p]) * .995
    return out
def chime(f=1760, dur=.8):
    n = int(dur * SR); t = T(n)
    return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.01 * t) + .3 * np.sin(2 * np.pi * f * 3 * t)) * np.exp(-t * 6) * np.minimum(1, t / .003) * .5
def sparkle_sfx():
    out = np.zeros(int(.7 * SR))
    for i, f in enumerate([2093, 2637, 3136, 4186]): place(out, chime(f, .5) * .5, i * .05)
    return out
def tick(): n = int(.04 * SR); t = T(n); return hp(rng.standard_normal(n), 3000) * np.exp(-t * 200) * .8 + np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 150) * .4
def pop(f=600):
    n = int(.12 * SR); t = T(n); fr = f * (1 + 2 * t * 10); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 40)
def boing(f=220, dur=.5):
    n = int(dur * SR); t = T(n); fr = f * (1 + .35 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 3)) * (1 + t)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 5) * .6
def tweet():
    out = np.zeros(int(1.2 * SR))
    for i in range(4):
        n = int(.1 * SR); t = T(n); fr = 3200 + 900 * np.sin(2 * np.pi * 30 * t)
        place(out, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.sin(np.pi * t / .1) * .25, i * .25)
    return out
def scribble(dur=.18):
    n = int(dur * SR); t = T(n); return bp(rng.standard_normal(n), 1500, 6000) * (0.5 + .5 * np.sin(2 * np.pi * 30 * t)) * np.sin(np.pi * t / dur) * .5
def riser(dur=2.8):
    n = int(dur * SR); t = T(n); f = 200 * (2 ** (t / dur * 2.5))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * .3 + bp(rng.standard_normal(n), 800, 5000) * .3 * (t / dur)
    return x * (t / dur) ** 2
def waves(dur):
    n = int(dur * SR); t = T(n); x = lp(rng.standard_normal(n), 700, 2)
    return x * (0.5 + .5 * np.sin(2 * np.pi * t / 4.5) ** 2) * .5
def heartbeat():
    out = np.zeros(int(.8 * SR)); place(out, thud(55, .3, .8), 0); place(out, thud(50, .3, .6), .22); return out


W = json.load(open('audio/words_new.json'))
def wt(w, n=0):
    k = [x for x in W if ''.join(c for c in x['w'].lower() if c.isalnum()) == ''.join(c for c in w.lower() if c.isalnum())]
    return k[min(n, len(k) - 1)]['s']
def LS(i): return next(x['s'] for x in W if x['line'] == i)
def crowd(dur, bright=.5):
    n = int(dur * SR); t = T(n); x = bp(rng.standard_normal(n), 300, 2200) * (.6 + .4 * np.sin(2 * np.pi * .7 * t + 1)); return x * bright * np.minimum(1, t / .4) * np.minimum(1, (dur - t) / .5)
def roar(dur=2.2):
    n = int(dur * SR); t = T(n); x = bp(rng.standard_normal(n), 400, 3500) * (np.minimum(1, t / .25) ** 2) * np.exp(-np.maximum(0, t - .9) * 1.3)
    return x * 1.4
def kick(g=1.0): return thud(52, .32, 1.0) * g
def snare(g=1.0):
    n = int(.22 * SR); t = T(n); return (bp(rng.standard_normal(n), 1400, 7000) * np.exp(-t * 22) * .9 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 28) * .6) * g
def hat(g=1.0):
    n = int(.06 * SR); t = T(n); return hp(rng.standard_normal(n), 6500) * np.exp(-t * 90) * .5 * g
def crash(dur=1.6):
    n = int(dur * SR); t = T(n); return hp(rng.standard_normal(n), 3500) * np.exp(-t * 2.6) * .55
def clunk(): return thud(120, .25, .8) + clang(260, .6) * .25
def cash_reg():
    out = np.zeros(int(1.0 * SR)); place(out, tick() * 1.2, 0); place(out, chime(2093, .9), .06); place(out, chime(2637, .9), .13); place(out, bp(rng.standard_normal(int(.25 * SR)), 2500, 9000) * np.exp(-T(int(.25 * SR)) * 14) * .5, 0); return out
def swish(dur=.25): return whoosh(dur, True) * .7

SPEC = json.load(open('spec.json'))
END = W[-1]['e'] + 1.4
def CUE(c):
    if c == 'end': return END
    if isinstance(c, (int, float)): return float(c)
    if c[0] == 'e': return END + c[1]
    return wt(c[1], c[2] if len(c) > 2 else 0) + (c[3] if len(c) > 3 else 0) if c[0] == 'w' else LS(c[1]) + (c[2] if len(c) > 2 else 0)
STARTS = [CUE(s.get('at', 0)) for s in SPEC['shots']]
def stamp_hit():
    return thud(46, .6, 1.0) + clang(190, .6)[:int(.6*SR)] * .35 + hp(rng.standard_normal(int(.6 * SR)), 1500) * np.exp(-T(int(.6 * SR)) * 9) * .3
def door_slam():
    n = int(.9 * SR); t = T(n); return thud(60, .9, 1.0)[:n] + clang(150, .9)[:n] * .5 + hp(rng.standard_normal(n), 800) * np.exp(-t * 18) * .5
def impact():
    n = int(.7 * SR); return thud(55, .7, 1.0)[:n] + np.pad(snare(.8), (0, max(0, n - int(.22 * SR))))[:n] * .6
def bell():
    n = int(1.6 * SR); t = T(n); return (np.sin(2 * np.pi * 880 * t) + .6 * np.sin(2 * np.pi * 1760 * 1.003 * t) + .3 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t * 3) * .5
def coins():
    out = np.zeros(int(1.2 * SR))
    for i in range(10): place_local = int(i * .05 * SR); x = chime(1400 + 110 * i, .5) * .6; out[place_local:place_local + len(x)] += x[:len(out) - place_local]
    return out
def ticks(n=6, gap=.5):
    out = np.zeros(int((n * gap + .2) * SR))
    for i in range(n): j = int(i * gap * SR); x = tick() * 1.3; out[j:j + len(x)] += x
    return out
def rattle():
    n = int(.9 * SR); out = np.zeros(n); r2 = np.random.default_rng(11)
    for i in range(26):
        j = int(r2.uniform(0, .55) * SR); x = clang(r2.uniform(900, 2600), .18)[:int(.18 * SR)] * r2.uniform(.15, .4); out[j:j + len(x)] += x[:n - j]
    t = T(n); out += hp(rng.standard_normal(n), 2500) * np.exp(-t * 7) * .35
    return out
def swell():
    n = int(2.0 * SR); t = T(n); x = bp(rng.standard_normal(n), 300, 2600) * (t / 2.0) ** 2 * 1.4; return x
KINDS = {'door_slam': door_slam, 'stamp': stamp_hit, 'cash': cash_reg, 'roar': lambda: (lambda a, b: a[:min(len(a), len(b))] + b[:min(len(a), len(b))])(roar(2.4), np.pad(crash(1.4) * .6, (0, int(1.0 * SR)))),
         'whoosh': lambda: whoosh(.5), 'whoosh2': lambda: whoosh(.45, False), 'impact': impact, 'bell': bell, 'coins': coins, 'ticks': ticks, 'chime': lambda: chime(1568, .9), 'crash': lambda: crash(1.4), 'thud': lambda: thud(50, .5, 1.0), 'rattle': rattle, 'swell': swell}
sfx = np.zeros(N)
for kind, cue, g in SPEC['sfx']:
    x = KINDS[kind](); place(sfx, x, CUE(cue), g)
RES = CUE(SPEC.get('resolve', 'end')) if SPEC.get('resolve') else END - .95
PULSE = CUE(SPEC['pulse']) if SPEC.get('pulse') else None
ROOT = SPEC.get('root', 38)
BT = .6
def midi(m): return 440 * 2 ** ((m - 69) / 12)
music = np.zeros(N)
def pad(ms, t0, dur, g=1.0, cut=900):
    n = int(dur * SR); t = T(n); x = np.zeros(n)
    for m in ms:
        for d in (-.004, 0, .004):
            ph = np.cumsum(midi(m) * (1 + d) * (1 + .003 * np.sin(2 * np.pi * 4.5 * t))) / SR; x += 2 * (ph % 1) - 1
    x = lp(x / (len(ms) * 3), cut) * np.minimum(1, t / .8) * np.minimum(1, (dur - t) / .8); place(music, x, t0, g)
def trem(m, t0, dur, g=1.0):
    n = int(dur * SR); t = T(n); x = np.sin(2 * np.pi * midi(m) * t) * (.55 + .45 * np.sin(2 * np.pi * 7 * t)) * np.minimum(1, t / 1.0) * np.minimum(1, (dur - t) / .6); place(music, x * .5, t0, g)
tot = N / SR
pad((ROOT, ROOT + 7), 0, tot - 1.0, .55, 500)
pad((ROOT + 12, ROOT + 15, ROOT + 19), 0, RES, .3, 900)
t = .0
while t < RES: place(music, thud(52, .35, .55), t, 1); place(music, thud(52, .3, .35), t + BT * .5, 1); t += BT * 2
for k, m in enumerate((ROOT + 36, ROOT + 39, ROOT + 43)): trem(m, 2.0 + k * 4.5, 4.5, .35 + k * .08)
if PULSE:
    for i in range(int((RES - PULSE) / (BT / 2))): place(music, hat(.35), PULSE + i * BT / 2, 1)
pad((ROOT + 12, ROOT + 16, ROOT + 19), RES, tot - RES - .2, .5, 1600); pad((ROOT + 24, ROOT + 28, ROOT + 31, ROOT + 36), RES, tot - RES - .2, .3, 2400)
place(music, crash(2.0), RES, .35)
music = lp(music, 5000)
for hc in SPEC.get('hush', []):
    c = CUE(hc); i1 = int(toNew(c) * SR); i0 = int(toNew(c - .5) * SR); r = int(.08 * SR)
    g = np.ones(N); g[max(0, i0):min(N, i1)] = 0.0
    if i0 - r > 0: g[i0 - r:i0] = np.linspace(1, 0, r)
    if i1 + r < N: g[i1:i1 + r] = np.linspace(0, 1, r)
    music *= g
vo, vsr = sf.read('audio/vo.wav')
if vo.ndim > 1: vo = vo.mean(1)
vo = signal.resample_poly(vo, SR, vsr)
vo = hp(vo, 90)
envv = np.abs(signal.hilbert(vo)); envv = lp(envv, 20)
gain = np.where(envv > .15, (.15 / np.maximum(envv, 1e-6)) ** .4, 1.0); vo = vo * gain
vo = vo / np.max(np.abs(vo)) * .9
VO = np.zeros(N); VO[:min(N, len(vo))] = vo[:N]
venv = lp(np.abs(VO), 6); vtrack = np.clip(venv / .05, 0, 1)
duck = 1 - .65 * vtrack
mixL = VO * 1.0 + music * .17 * duck + sfx * .7
out = np.stack([mixL, mixL.copy()], 1)
fade = np.ones(N); fl = int(.5 * SR); fade[-fl:] = np.linspace(1, 0, fl); out *= fade[:, None]
pkv = np.max(np.abs(out)); out = out / pkv * .89
sf.write('audio/mix.wav', out, SR)
print('done', out.shape)
