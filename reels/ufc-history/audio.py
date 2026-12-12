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
BND = [0] + [LS(i) - .1 for i in range(1, 8)] + [wt('biggest') - .14]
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
sfx = np.zeros(N)
# whips between shots
for b in BND[1:]: place(sfx, whoosh(.36), b - .22, .38)
# --- A: arena, eight fighters, no rules
place(sfx, crowd(BND[1], .22), 0, .5)
for i in range(8): place(sfx, thud(95 + (i % 3) * 12, .1, .3), wt('eight') - .35 + i * .2 + .55, .5)
nr = wt('no'); place(sfx, thud(50, .45, .9), nr + .12, .8); place(sfx, clang(300, .6), nr + .12, .35); place(sfx, whoosh(.3), nr - .05, .35)
for i in range(14): place(sfx, thud(130 + (i % 4) * 25, .08, .3), nr + .5 + i * .06, .55)
place(sfx, sparkle_sfx(), nr + .7, .25)
# --- B: Royce
b0 = BND[1]; sl = wt('beat') - .02
place(sfx, crowd(BND[2] - b0, .22), b0, .6)
place(sfx, whoosh(.3), b0 + 1.1, .45); place(sfx, swish(.2), b0 + 1.3, .35); place(sfx, whoosh(.5), b0 + 1.75, .4)
place(sfx, thud(48, .6, 1.0), sl, 1.0); place(sfx, clang(220, .8), sl, .3); place(sfx, hp(rng.standard_normal(int(.3 * SR)), 600) * np.exp(-T(int(.3 * SR)) * 14) * .5, sl)
for d in (.5, .9, 1.3): place(sfx, tick() * 1.4, sl + d, .6)
place(sfx, chime(1568, .8), sl + .4, .2)
# --- C: politicians
c0 = BND[2]; ck = wt('cockfighting') - .05; bn = wt('banned') - .04
place(sfx, boing(260, .45), wt('human'), .35)
for i in range(4): place(sfx, thud(150, .12, .45), ck + .15 + i * .42, .7)
place(sfx, hp(rng.standard_normal(int(.5 * SR)), 1200) * np.exp(-T(int(.5 * SR)) * 7) * .4, bn + .02, .6)
place(sfx, thud(46, .6, 1.0), bn + .17, 1.0); place(sfx, clang(190, .6), bn + .17, .35)
# --- D: the sale
d0 = BND[3]; two = wt('two', 1); bo = wt('bought')
place(sfx, pop(520), d0 + .1, .4)
for tt in (wt('Dana'), wt('Fertitta'), wt('Fertitta') + .25): place(sfx, pop(640), tt - .15, .4)
place(sfx, whoosh(.5, False), bo - .1, .3); place(sfx, thud(70, .2, .5), bo + .5, .5); place(sfx, chime(1760, .6), bo + .85, .25)
place(sfx, cash_reg(), two + .3, .7)
for i in range(9): place(sfx, bp(rng.standard_normal(int(.08 * SR)), 2500, 8000) * np.exp(-T(int(.08 * SR)) * 40) * .4, two + i * .05, .5)
# --- E: rules
e0 = BND[4]
for tt, ff in ((wt('weight') - .08, 600), (wt('gloves') - .08, 720), (wt('rules', 1) - .08, 880)): place(sfx, whoosh(.25), tt - .05, .35); place(sfx, pop(ff), tt + .25, .5); place(sfx, thud(70, .2, .6), tt + .27, .5)
ru = wt('rules', 1)
for i in range(3): place(sfx, chime(1046 * 2 ** (i / 4), .5), ru + .2 + i * .12, .35)
# --- F: reality show
f0 = BND[5]; st = wt('stars') - .05
place(sfx, crowd(BND[6] - f0, .3), f0, .6)
R2 = np.random.default_rng(7)
for i in range(16): place(sfx, tick() * 1.3, f0 + .4 + R2.random() * 1.7, .4)
place(sfx, sparkle_sfx(), st, .5); place(sfx, riser(.9), f0 + .1, .3)
# --- G: four billion
g0 = BND[6]; sold = wt('sold'); four = wt('four'); bil = wt('billion')
place(sfx, pop(700), g0 + .1, .4)
cnt0 = four - .05
for i in range(int((bil + .7 - cnt0) / .045)): place(sfx, tick(), cnt0 + i * .045, .3 + .2 * i / 24)
for i in range(15): place(sfx, thud(110 + i * 4, .08, .4), sold - .05 + i * (bil - sold + .75) / 15, .35)
place(sfx, cash_reg(), bil + .7, .8); place(sfx, sparkle_sfx(), bil + .2, .45)
for i in range(7): place(sfx, chime(1400 + 120 * i, .4), bil + .3 + i * .07, .2)
# --- H: the biggest
h0 = BND[7]; bec = wt('became') - .05
place(sfx, crowd(.0 + bec - h0 + .5, .1), h0, .4); place(sfx, riser(bec - h0 + .1), h0 + .0, .5)
place(sfx, roar(2.8), bec, .8); place(sfx, crash(1.8), bec, .8); place(sfx, thud(46, .5, 1.0), bec, .9)
bg = BND[8]
for i in range(8): place(sfx, pop(500 + i * 70), bg + .1 + i * .1 + .1, .35)
place(sfx, sparkle_sfx(), bg + .9, .45); place(sfx, chime(1568, 1.2), bg + 1.0, .35); place(sfx, roar(1.6), bg + .1, .45)

# ---------------- music: driving groove, E minor, 112 BPM ----------------
BPM = 112; BT = 60 / BPM
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def sawnote(m, dur, g=1.0, cut=900, det=.006):
    n = int(dur * SR); t = T(n); f = midi(m); x = np.zeros(n)
    for d in (-det, 0, det): ph = (np.cumsum(np.full(n, f * (1 + d))) / SR) % 1; x += 2 * ph - 1
    x = lp(x / 3, cut) * np.minimum(1, t / .01) * np.exp(-t * 4) * np.minimum(1, (dur - t) / .02); return x * g
def stab(ms, dur=.22, g=1.0): return sum(sawnote(m, dur, 1.0, 2200) for m in ms) / len(ms) * g
music = np.zeros(N)
RIFF = [40, 40, 43, 40, 45, 40, 43, 47]   # bass eighths over a bar of 4/4
CH = [(52, 59, 64), (52, 59, 64), (55, 62, 67), (57, 64, 69)]
def groove(t0, t1, kick_on=True, snare_on=True, hats=True, bass=True, stabs=True, lead=False, g=1.0):
    t = t0; bar = 0
    while t < t1 - .02:
        for b in range(8):
            tt = t + b * BT / 2
            if tt >= t1: break
            if kick_on and b in (0, 3, 4): place(music, kick(.9), tt, g)
            if snare_on and b in (2, 6): place(music, snare(.7), tt, g)
            if hats: place(music, hat(.6 if b % 2 else .9), tt, g)
            if bass: place(music, sawnote(RIFF[b] if bar % 2 == 0 else RIFF[b] + (2 if b > 5 else 0), BT / 2 * .9, .5, 420), tt, g)
        if stabs:
            ch = CH[bar % 4]; place(music, stab(ch, .2, .5), t + BT * 1.5, g); place(music, stab(ch, .2, .5), t + BT * 3, g)
        if lead:
            for b, m in ((0, 76), (1.5, 79), (2, 76), (3, 74)): place(music, sawnote(m + 0, BT * .45, .22, 3000), t + b * BT, g)
        t += 4 * BT; bar += 1
# A: tension, toms + low drone, riser to Royce
n = int((BND[1]) * SR); tt = T(n); place(music, (np.sin(2 * np.pi * 41.2 * tt) + .4 * np.sin(2 * np.pi * 82.4 * tt)) * .25 * np.minimum(1, tt / .8), 0, 1)
t = .3
while t < BND[1] - .3: place(music, thud(70, .3, .8), t, .8); t += BT
for k in range(3): place(music, thud(60, .5, 1.0), BND[1] - .3 + 0, .0)
# B-C: groove in
groove(BND[1], BND[3], True, True, True, True, False, False, .85)
# D: lighter, bouncy
groove(BND[3], BND[4], True, False, True, True, True, False, .65)
# E-G: full
groove(BND[4], BND[7], True, True, True, True, True, True, .9)
# H: finale big
groove(BND[7], BND[9] if False else N / SR - .8, True, True, True, True, True, True, 1.0)
place(music, crash(2.0), BND[1], .5); place(music, crash(1.5), BND[4], .4); place(music, crash(2.2), BND[7] + (wt('became') - BND[7]) - .05, .8)
music = lp(music, 7000)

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
duck = 1 - .55 * vtrack
mixL = VO * 1.0 + music * .24 * duck + sfx * .7
mixR = mixL.copy()
out = np.stack([mixL, mixR], 1)
fade = np.ones(N); fl = int(.5 * SR); fade[-fl:] = np.linspace(1, 0, fl); out *= fade[:, None]
pk = np.max(np.abs(out)); out = out / pk * .89
sf.write('audio/mix.wav', out, SR)
print('done', out.shape, 'rms dB', 20 * np.log10(np.sqrt(np.mean(out ** 2))))
