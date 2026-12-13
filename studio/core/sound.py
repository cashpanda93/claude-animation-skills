"""Shared sound design for every page: the soft palette (sub, whoosh, ping, swell, tick, pop, shimmer), a calm pad bed,
the mix (voice on top, effects >= 6 dB under it, at most one story effect every 3 s) and the -14 LUFS master.
Ported from reels/dsd/make.py (Deep Space audio standard A1-A5) so every page sounds like one family.
"""
import json
import re
import subprocess

import numpy as np
from scipy import signal as sig

SR = 24000

# pad chords per mood (Hz). dark/awe/tense are Deep Space's; the rest are the new pages'.
MOODS = {
    'dark': [65.4, 98, 130.8, 155.6], 'awe': [65.4, 98, 130.8, 164.8], 'tense': [61.7, 92.5, 123.5, 146.8],
    'bright': [130.8, 196.0, 261.6, 329.6],      # C major, an octave up: Mindblown Minute
    'eerie': [69.3, 103.8, 138.6, 164.8],        # C# minor-ish with a raised top: Strange But True
    'playful': [174.6, 220.0, 261.6, 349.2],     # F major, light: Little Big Facts
    'warm': [110.0, 164.8, 220.0, 277.2],        # A major: The Food Files
    'focus': [73.4, 110.0, 146.8, 220.0],        # D open fifths, calm: Upgrade Daily
    'tinker': [146.8, 220.0, 293.7, 370.0],      # D major, light: Invented Daily
}


def run(cmd, **kw):
    return subprocess.run([str(c) for c in cmd], check=True, **kw)


rng = np.random.default_rng(7)


def env_exp(n, k):
    return np.exp(-np.arange(n) / SR * k)


def bandnoise(n, lo, hi):
    x = rng.standard_normal(n)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    y = np.fft.irfft(X, n)
    return y / (np.abs(y).max() + 1e-9)


def _fade(y, a=.012, r=.06):
    """soft attack and release so nothing clicks or snaps"""
    n = len(y); ia = max(1, int(a * SR)); ir = max(1, int(r * SR))
    y = y.copy(); y[:ia] *= np.linspace(0, 1, ia) ** 2; y[-ir:] *= np.linspace(1, 0, ir) ** 2
    return y


def _lowpass(y, hz, order=2):
    b, a = sig.butter(order, hz / (SR / 2), 'low'); return sig.lfilter(b, a, y)


def _band(y, lo, hi):
    b, a = sig.butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'); return sig.lfilter(b, a, y)


_IR = None


def _reverb(y, wet=.3, tail=1.6):
    """a soft hall: convolve with dark, exponentially decaying noise"""
    global _IR
    if _IR is None:
        n = int(tail * SR); r = np.random.default_rng(3)
        _IR = _lowpass(r.standard_normal(n) * np.exp(-np.arange(n) / SR * 4.2), 3500)
        _IR /= np.sqrt((_IR ** 2).sum())
    w = sig.fftconvolve(y, _IR)
    out = np.zeros(len(w)); out[:len(y)] = y * (1 - wet)
    return out + wet * w


def sfx(kind):
    """the series sound palette: soft, airy, nothing percussive or buzzy. Every sound is peak-normalised
    so a kind sounds the same in every reel; loudness is then set in one place (LEVEL)."""
    t = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731
    if kind == 'whoosh':          # air moving past: filtered noise, slow swell, band sweeping upward
        x = t(1.1); e = np.sin(np.pi * x / x[-1]) ** 3
        y = _band(rng.standard_normal(len(x)), 300, 2600) * e
        y = _lowpass(y, 1800) + .25 * _band(rng.standard_normal(len(x)), 2500, 5000) * e ** 2
        y = _reverb(y, .35)
    elif kind == 'ping':          # a gentle sonar: pure tone, slow decay, long tail
        x = t(1.8); y = (np.sin(2 * np.pi * 880 * x) + .3 * np.sin(2 * np.pi * 1320 * x)) * np.exp(-x * 3.2)
        y = _reverb(_fade(y, .006, .3), .45, 2.2)
    elif kind == 'swell':         # the payoff: a warm low chord blooming over ~2 s
        x = t(3.2); e = np.sin(np.pi * np.minimum(1, x / 2.2) / 2) ** 2 * np.minimum(1, (x[-1] - x) / 1.0)
        y = sum(np.sin(2 * np.pi * f * x + i) / (1 + i * .5) for i, f in enumerate((110, 164.8, 220, 277.2, 329.6)))
        y = _lowpass(y * e, 2000) + .15 * _band(rng.standard_normal(len(x)), 1500, 5000) * e
        y = _reverb(y, .3)
    elif kind == 'sub':           # the opening: a soft, deep bloom (no click, no crack)
        x = t(2.4); f = 58 * np.exp(-x * .6) + 38
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 1.8) * np.minimum(1, x / .04)
        y += .3 * _lowpass(rng.standard_normal(len(x)), 300) * np.exp(-x * 3) * np.minimum(1, x / .06)
        y = _reverb(y, .25)
    elif kind == 'tick':          # counters: a soft wooden tick
        x = t(.08); y = np.sin(2 * np.pi * 1400 * x) * np.exp(-x * 70)
        y = _reverb(_fade(y, .003, .02), .2, .6)
    elif kind == 'pop':           # CTA pills: a rounded bubble, falling in pitch
        x = t(.22); f = 520 * np.exp(-x * 14) + 300
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 18)
        y = _reverb(_fade(y, .008, .04), .3, .9)
    elif kind == 'shimmer':       # 'see you tomorrow': soft high chimes
        x = t(2.2); y = sum(np.sin(2 * np.pi * fr * x + i) * np.exp(-x * (2 + i * .4)) for i, fr in enumerate((1046.5, 1318.5, 1568, 2093)))
        y = _reverb(_fade(y, .02, .3), .45, 2.2)
    else:
        raise ValueError(kind)
    y = _fade(y)
    return y / (np.abs(y).max() + 1e-9)


# the old kinds map onto the soft palette; 'glitch' is retired
ALIAS = {'boom': 'sub', 'rumble': 'sub', 'riser': 'swell', 'glitch': None}
# peak level of each kind relative to the voice's peak (1.0 = as loud as the voice). Effects sit well under speech.
LEVEL = {'whoosh': .22, 'ping': .2, 'swell': .3, 'sub': .45, 'tick': .12, 'pop': .2, 'shimmer': .16}
MIN_GAP = 3.0   # seconds between story effects (CTA pops are exempt)


def bed(n, mood):
    """a calm pad: slow detuned chord, gently breathing, low-passed air. No pulse, nothing below 60 Hz."""
    x = np.arange(n) / SR
    roots = MOODS[mood]
    y = np.zeros(n)
    for i, f in enumerate(roots):
        lfo = .6 + .4 * np.sin(2 * np.pi * (.03 + .017 * i) * x + i * 1.7)
        y += (1 / (1 + i * .5)) * lfo * (np.sin(2 * np.pi * f * x) + .5 * np.sin(2 * np.pi * f * 1.004 * x + 1) + .5 * np.sin(2 * np.pi * f * .996 * x + 2))
    y = _lowpass(y, 900)
    air = _lowpass(_band(rng.standard_normal(n), 400, 6000), 3000) * (.5 + .5 * np.sin(2 * np.pi * .045 * x))
    y = y / np.abs(y).max() + .12 * air / np.abs(air).max()
    b, a = sig.butter(2, 60 / (SR / 2), 'high'); y = sig.lfilter(b, a, y)
    return y / np.abs(y).max()


def _env(v, win):
    k = int(win * SR); return np.convolve(np.abs(v), np.ones(k) / k, mode='same')


def mix(vo, total, cues, mood, dips=()):
    """voice on top; bed at about -20 dB under it and ducked while he speaks; effects at their LEVEL, ducked
    a further 40% under speech, never closer than MIN_GAP. dips: times of a reveal, where the bed falls
    away for ~0.7 s just before (a breath of near-silence) and blooms back."""
    n = int(total * SR)
    v = np.zeros(n); v[:len(vo)] = vo[:n]
    vpeak = np.percentile(np.abs(v[np.abs(v) > 1e-3]), 99.5)
    speech = np.clip(_env(v, .3) / (.25 * vpeak), 0, 1)
    speech = np.convolve(speech, np.ones(int(.15 * SR)) / int(.15 * SR), mode='same')   # smooth the gain moves
    g = (1 - .6 * speech) * np.minimum(1, np.arange(n) / (.05 * SR)) * np.minimum(1, (n - np.arange(n)) / (.4 * SR))
    for t0 in dips:
        a, b = int((t0 - .75) * SR), int(t0 * SR)
        if a > 0:
            ramp = np.ones(n); ramp[a:b] = np.linspace(1, .08, b - a); ramp[b:b + int(.6 * SR)] = np.linspace(.08, 1, len(ramp[b:b + int(.6 * SR)]))
            g *= ramp
    out = v + .1 * vpeak * bed(n, mood) * g
    fx = np.zeros(n)
    # priority: the opening and reveals, then word-anchored cues, then line-change whooshes; each must
    # keep MIN_GAP from every story effect already placed (CTA effects are exempt)
    kept, placed = [], []
    pri = {'sub': 0, 'swell': 0}
    order = sorted(range(len(cues)), key=lambda q: (cues[q][3], pri.get(ALIAS.get(cues[q][1], cues[q][1]), 1 + (len(cues[q]) > 4 and cues[q][4] == 'line'))))
    for q in order:
        t0, kind, gain, cta = cues[q][:4]
        kind = ALIAS.get(kind, kind)
        if kind is None or (not cta and any(abs(t0 - p) < MIN_GAP for p in placed)):
            continue
        if not cta:
            placed.append(t0)
        s = sfx(kind) * LEVEL[kind] * min(gain, 1) * vpeak
        i = int(t0 * SR)
        if i >= n:
            continue
        j = min(n, i + len(s)); fx[i:j] += s[:j - i]; kept.append((round(t0, 2), kind)); kept.sort()
    out += fx * (1 - .4 * speech)
    rep = {'kept': kept, 'voice_peak': float(vpeak), 'fx_peak_db_vs_voice': float(20 * np.log10(np.abs(fx).max() / vpeak + 1e-9))}
    return (out / max(1, np.abs(out).max() / .9)).astype(np.float32), rep


def loudness(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary'):]
    li = re.search(r'I:\s+(-?[\d.]+) LUFS', tail); tp = re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail)
    return float(li.group(1)), float(tp.group(1))


def master(src, dst):
    """broadcast voice compression (3:1, soft knee), then one fixed gain to -14 LUFS and an oversampled limiter at about -1.9 dBTP"""
    comp = src.with_name('comp.wav')
    run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', 'acompressor=threshold=-26dB:ratio=3:attack=4:release=150:knee=6:makeup=4,alimiter=limit=0.89:attack=2:release=60:level=false', comp])
    src = comp
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(src), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
    # one fixed gain to the target, then a transparent peak limiter (oversampled) for the true-peak ceiling;
    # the limiter shaves a little loudness, so measure once and correct
    gain = -14 - float(m['input_i'])
    for _ in range(2):
        af = f"volume={gain:.2f}dB,aresample=96000,alimiter=limit=0.8:attack=1:release=50:level=false,aresample=48000"
        run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', af, dst])
        gain += -14 - loudness(dst)[0]


