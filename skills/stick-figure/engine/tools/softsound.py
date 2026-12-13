"""Soft sound set and mix for every reel (adopted from the Deep Space Daily audio standard, 2026-12-12).

Owner feedback across channels: effects were "too loud and jarring" and the whooshes were annoying.
The rules (see playbook/STANDARDS.md, Sound):
  A1. One fixed palette: sub (opening), whoosh, ping, swell (payoff/reveal), tick, pop (call to action), shimmer.
      Soft attacks and reverb tails. No boom, no glitch, no buzz, no raw-noise whoosh on every cut.
  A2. Effects sit under the voice: loudest effect at least 6 dB below the voice peak, ducked a further 40 %
      while speaking. Music bed about 20 dB under the voice, a calm pad: no rhythmic pulse, nothing below 60 Hz.
  A3. At most one story effect every 3 s. Priority: opening and reveals, then other cues, then whooshes.
  A4. Reveals: the bed dips to near silence for 0.75 s, then a swell blooms on the word. One or two per reel.
  A5. Master: 3:1 voice compression, one fixed gain to -14 LUFS, oversampled limiter, true peak <= -1.5 dBTP.

Use from a reel's audio.py:
    from softsound import build
    build(cues=[(0.0, 'sub'), (12.3, 'ping'), (35.6, 'reveal'), ...], mood='dark')
cue = (time in final seconds, kind[, gain 0..1[, exempt from the 3 s gap]]); kind 'reveal' = dip + swell. Call-to-action pops and the
'tomorrow' shimmer come from audio/cta.json automatically and are exempt from the 3 s gap.
Writes audio/mix.wav (unmastered, peak 0.9); make.sh masters it with master().
"""
import json, os, re, subprocess
import numpy as np, soundfile as sf
from scipy import signal as sig

SR = 44100
rng = np.random.default_rng(7)


def _fade(y, a=.012, r=.06):
    n = len(y); ia = max(1, min(n, int(a * SR))); ir = max(1, min(n, int(r * SR)))
    y = y.copy(); y[:ia] *= np.linspace(0, 1, ia) ** 2; y[-ir:] *= np.linspace(1, 0, ir) ** 2
    return y


def _lowpass(y, hz, order=2):
    b, a = sig.butter(order, hz / (SR / 2), 'low'); return sig.lfilter(b, a, y)


def _band(y, lo, hi):
    b, a = sig.butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'); return sig.lfilter(b, a, y)


_IR = {}


def _reverb(y, wet=.3, tail=1.6):
    """a soft hall: convolve with dark, exponentially decaying noise"""
    if tail not in _IR:
        n = int(tail * SR); r = np.random.default_rng(3)
        ir = _lowpass(r.standard_normal(n) * np.exp(-np.arange(n) / SR * 4.2), 3500)
        _IR[tail] = ir / np.sqrt((ir ** 2).sum())
    w = sig.fftconvolve(y, _IR[tail])
    out = np.zeros(len(w)); out[:len(y)] = y * (1 - wet)
    return out + wet * w


def sfx(kind):
    """the palette: soft, airy, nothing percussive or buzzy; peak-normalised, loudness set by LEVEL"""
    t = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731
    if kind == 'whoosh':          # air moving past: slow swell, band sweeping upward, dark
        x = t(1.1); e = np.sin(np.pi * x / x[-1]) ** 3
        y = _band(rng.standard_normal(len(x)), 300, 2600) * e
        y = _lowpass(y, 1800) + .25 * _band(rng.standard_normal(len(x)), 2500, 5000) * e ** 2
        y = _reverb(y, .35)
    elif kind == 'ping':          # a gentle bell: pure tone, slow decay, long tail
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
    elif kind == 'pop':           # call-to-action badges: a rounded bubble, falling in pitch
        x = t(.22); f = 520 * np.exp(-x * 14) + 300
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 18)
        y = _reverb(_fade(y, .008, .04), .3, .9)
    elif kind == 'shimmer':       # 'come back tomorrow': soft high chimes
        x = t(2.2); y = sum(np.sin(2 * np.pi * fr * x + i) * np.exp(-x * (2 + i * .4)) for i, fr in enumerate((1046.5, 1318.5, 1568, 2093)))
        y = _reverb(_fade(y, .02, .3), .45, 2.2)
    else:
        raise ValueError(kind)
    y = _fade(y)
    return y / (np.abs(y).max() + 1e-9)


ALIAS = {'boom': 'sub', 'rumble': 'sub', 'thud': 'sub', 'riser': 'swell', 'chime': 'ping', 'glitch': None, 'clang': None}
LEVEL = {'whoosh': .22, 'ping': .2, 'swell': .3, 'sub': .45, 'tick': .12, 'pop': .2, 'shimmer': .16}
MIN_GAP = 3.0
MOODS = {'dark': [65.4, 98, 130.8, 155.6], 'awe': [65.4, 98, 130.8, 164.8], 'tense': [61.7, 92.5, 123.5, 146.8],
         'history': [73.4, 110, 146.8, 174.6], 'warm': [73.4, 110, 146.8, 185]}


def bed(n, mood):
    """a calm pad: slow detuned chord, gently breathing, low-passed air. No pulse, nothing below 60 Hz."""
    x = np.arange(n) / SR; y = np.zeros(n)
    for i, f in enumerate(MOODS[mood]):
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
    """cues: (t, kind, gain, exempt). Voice on top, bed ~-20 dB and ducked under speech, effects at LEVEL,
    ducked 40 % more under speech, MIN_GAP apart by priority. dips: reveal times (bed falls away 0.75 s before)."""
    n = int(total * SR)
    v = np.zeros(n); v[:min(n, len(vo))] = vo[:n]
    vpeak = np.percentile(np.abs(v[np.abs(v) > 1e-3]), 99.5)
    speech = np.clip(_env(v, .3) / (.25 * vpeak), 0, 1)
    speech = np.convolve(speech, np.ones(int(.15 * SR)) / int(.15 * SR), mode='same')
    g = (1 - .6 * speech) * np.minimum(1, np.arange(n) / (.05 * SR)) * np.minimum(1, (n - np.arange(n)) / (.4 * SR))
    for t0 in dips:
        a, b = int((t0 - .75) * SR), int(t0 * SR)
        if a > 0:
            ramp = np.ones(n); ramp[a:b] = np.linspace(1, .08, b - a); k = len(ramp[b:b + int(.6 * SR)])
            ramp[b:b + k] = np.linspace(.08, 1, k); g *= ramp
    out = v + .1 * vpeak * bed(n, mood) * g
    fx = np.zeros(n); kept, placed = [], []
    pri = lambda c: (c[3], {'sub': 0, 'swell': 0, 'whoosh': 2}.get(c[1], 1))  # noqa: E731
    for t0, kind, gain, exempt in sorted(((t, ALIAS.get(k, k), g_, e) for t, k, g_, e in cues), key=pri):
        if kind is None or (not exempt and any(abs(t0 - p) < MIN_GAP for p in placed)):
            continue
        if not exempt:
            placed.append(t0)
        s = sfx(kind) * LEVEL[kind] * min(gain, 1) * vpeak
        i = int(t0 * SR)
        if 0 <= i < n:
            j = min(n, i + len(s)); fx[i:j] += s[:j - i]; kept.append((round(t0, 2), kind))
    out += fx * (1 - .4 * speech)
    rep = {'kept': sorted(kept), 'fx_peak_db_vs_voice': round(float(20 * np.log10(np.abs(fx).max() / vpeak + 1e-9)), 1)}
    return (out / max(1, np.abs(out).max() / .9)).astype(np.float32), rep


def word_time(word, line=None, nth=0, path='audio/words_new.json'):
    """start time of a spoken word (case and punctuation ignored), so cues follow the voice"""
    ws = [w for w in json.load(open(path)) if re.sub(r'[^a-z0-9]', '', w['w'].lower()) == word.lower() and (line is None or w['line'] == line)]
    return ws[nth]['s']


def build(cues, mood='history', vo_path='audio/vo.wav', out_path='audio/mix.wav', total=None, extra_vo=()):
    """cues as (t, kind[, gain]); 'reveal' = dip + swell. extra_vo: [(wav, start_s)] placed on the voice track."""
    vo, vsr = sf.read(vo_path)
    if vo.ndim > 1: vo = vo.mean(1)
    vo = sig.resample_poly(vo, SR, vsr)
    cta = json.load(open('audio/cta.json')) if os.path.exists('audio/cta.json') else None
    if cta and os.path.exists('audio/cta.wav'):
        extra_vo = list(extra_vo) + [('audio/cta.wav', cta['start'])]
    dur = total or max([len(vo) / SR + .6] + ([cta['end'] + .8] if cta else []))
    V = np.zeros(int(dur * SR)); V[:min(len(V), len(vo))] = vo[:len(V)]
    for path, st in extra_vo:
        c, csr = sf.read(path)
        if c.ndim > 1: c = c.mean(1)
        c = sig.resample_poly(c, SR, csr); c = c / np.abs(c).max() * np.abs(vo).max()
        i = int(st * SR); j = min(len(V), i + len(c)); V[i:j] += c[:j - i]
    C, dips = [], []
    for c in cues:
        t0, kind, gain, ex = c[0], c[1], (c[2] if len(c) > 2 else 1), (c[3] if len(c) > 3 else False)
        if kind == 'reveal':
            dips.append(t0); C.append((t0, 'swell', gain, ex))
        else:
            C.append((t0, kind, gain, ex))
    if cta:
        for k, tt in cta['times'].items(): C.append((tt, 'pop', 1, True))
        tw = [w for w in cta.get('words', []) if re.sub(r'[^a-z]', '', w['w'].lower()) == 'tomorrow']
        if tw: C.append((tw[0]['s'], 'shimmer', 1, True))
    out, rep = mix(V, dur, C, mood, dips)
    sf.write(out_path, np.stack([out, out], 1), SR)
    print('sound: effects kept', rep['kept']); print('sound: loudest effect', rep['fx_peak_db_vs_voice'], 'dB vs voice peak (target <= -6)')
    return rep


def loudness(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary'):]
    return float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1)), float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail).group(1))


def master(src, dst, target=-14.0):
    """3:1 soft-knee voice compression, one fixed gain to the target, oversampled limiter (true peak about -1.9 dBTP);
    the limiter shaves a little loudness, so measure and correct once"""
    comp = os.path.join(os.path.dirname(os.path.abspath(dst)), 'comp.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', 'acompressor=threshold=-26dB:ratio=3:attack=4:release=150:knee=6:makeup=4,alimiter=limit=0.89:attack=2:release=60:level=false', comp], check=True)
    gain = target - loudness(comp)[0]
    for _ in range(2):
        af = f"volume={gain:.2f}dB,aresample=96000,alimiter=limit=0.8:attack=1:release=50:level=false,aresample=48000"
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', comp, '-af', af, dst], check=True)
        gain += target - loudness(dst)[0]
    li, tp = loudness(dst); print(f'master: {li} LUFS, true peak {tp} dBTP')


if __name__ == '__main__':  # python softsound.py master in.wav out.wav
    import sys
    if sys.argv[1] == 'master': master(sys.argv[2], sys.argv[3])
