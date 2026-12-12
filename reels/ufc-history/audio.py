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
DUR = (WARP['new_end'] + 0.6 if WARP else 37.4) + 0.6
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

END = W[-1]['e'] + .6
BND = [0, LS(1) - .1, wt('bigger') - .1, LS(2) - .1, wt('human') - .1, LS(3) - .1, LS(4) - .1, wt('bought') - .1, LS(5) - .1, LS(6) - .1, wt('ultimate') - .15, wt('made') - .1, LS(7) - .1, wt('sold') - .1, LS(8) - .1, wt('became') - .1, END - .95, END]
def stamp_hit():
    return thud(46, .6, 1.0) + clang(190, .6)[:int(.6*SR)] * .35 + hp(rng.standard_normal(int(.6 * SR)), 1500) * np.exp(-T(int(.6 * SR)) * 9) * .3
def door_slam():
    n = int(.9 * SR); t = T(n); x = thud(60, .9, 1.0)[:n] + clang(150, .9)[:n] * .5 + hp(rng.standard_normal(n), 800) * np.exp(-t * 18) * .5
    return x
sfx = np.zeros(N)
# ONLY the big beats (voice carries everything else)
place(sfx, door_slam(), BND[0] + .18, 1.0)                        # cage door slam (hook)
place(sfx, stamp_hit(), wt('banned') + .12, .9)                   # BANNED stamp (hook)
place(sfx, stamp_hit(), wt('banned', 1) + .14, .85)               # BANNED stamp (states)
place(sfx, cash_reg(), wt('two', 1) + .05, .8)                    # $2 million
place(sfx, roar(2.4), wt('stars') - .05, .75); place(sfx, crash(1.4), wt('stars') - .05, .45)   # crowd cheer, reality show
cnt_end = BND[13] + (BND[14] - BND[13]) - .6
for i in range(10): place(sfx, chime(1400 + 110 * i, .5), cnt_end + i * .05, .16)             # coins as the counter lands on $4B
place(sfx, cash_reg(), cnt_end, .6)
place(sfx, whoosh(.55), BND[16] - .1, .6); place(sfx, whoosh(.5, False), BND[16] + .05, .4)    # final whoosh into the door opening

# ---------------- music: quiet suspense bed, resolves at the end ----------------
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
pad((38, 45), 0, tot - 1.0, .55, 500)                       # low D drone (D2 + A2)
pad((50, 53, 57), 0, BND[13], .3, 900)                      # D minor pad, tense
t = .0
while t < BND[13]: place(music, thud(52, .35, .55), t, 1); place(music, thud(52, .3, .35), t + BT * .5, 1); t += BT * 2   # slow heartbeat
for k, m in enumerate((74, 77, 81)): trem(m, 2.0 + k * 4.5, 4.5, .35 + k * .08)    # high tremolo strings creep in
for i in range(int((BND[13] - BND[8]) / (BT / 2))): place(music, hat(.35), BND[8] + i * BT / 2, 1)   # light ticking pulse from the $2M beat on
# resolve to D major as the counter lands, then ring out
pad((50, 54, 57), cnt_end, tot - cnt_end - .2, .5, 1600); pad((62, 66, 69, 74), cnt_end, tot - cnt_end - .2, .3, 2400)
place(music, crash(2.0), cnt_end, .35)
music = lp(music, 5000)

# ---------------- VO + mix ----------------
vo, vsr = sf.read('audio/vo.wav')
if vo.ndim > 1: vo = vo.mean(1)
vo = signal.resample_poly(vo, SR, vsr)
vo = hp(vo, 90)
# gentle compression
envv = np.abs(signal.hilbert(vo)); envv = lp(envv, 20)
gain = np.where(envv > .15, (.15 / np.maximum(envv, 1e-6)) ** .4, 1.0); vo = vo * gain
vo = vo / np.max(np.abs(vo)) * .9
VO = np.zeros(N); VO[:min(N, len(vo))] = vo[:N]
# duck music under VO
venv = lp(np.abs(VO), 6); vtrack = np.clip(venv / .05, 0, 1)
duck = 1 - .65 * vtrack
mixL = VO * 1.0 + music * .17 * duck + sfx * .7
mixR = mixL.copy()
out = np.stack([mixL, mixR], 1)
fade = np.ones(N); fl = int(.5 * SR); fade[-fl:] = np.linspace(1, 0, fl); out *= fade[:, None]
pk = np.max(np.abs(out)); out = out / pk * .89
sf.write('audio/mix.wav', out, SR)
print('done', out.shape, 'rms dB', 20 * np.log10(np.sqrt(np.mean(out ** 2))))
