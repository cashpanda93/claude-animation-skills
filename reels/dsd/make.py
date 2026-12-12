#!/usr/bin/env python3
"""Deep Space Daily reel builder.

    kit/.venv/bin/python reels/dsd/make.py <slug> [--no-render] [--qa-only]

reels/dsd/<slug>/reel.json  -> voiceover (Kokoro, cached per line), word timings (Parakeet),
render (shell.html + <slug>/scene.js through HyperFrames), sound design (music bed + SFX, synthesised),
mux -> <slug>/<slug>.mp4, QA contact sheet -> <slug>/qa.jpg, and the written brief -> <slug>/brief.md.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy import signal as sig

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / 'kit'))
import anim  # noqa: E402

SR = 24000
STYLE = ('cinematic CGI space imagery, deep blue and purple nebula palette, gold accents, volumetric light, layered depth, '
         'particle fields, ultra-detailed, 9:16 vertical')
BANS = ('no text in the image, no logos, no real astronaut faces, nothing implying NASA/ESA endorsement, '
        'no flat cartoon look, no empty black backgrounds')


def clean(s):
    return s.replace('*', '')


# ------------------------------------------------------------------------------------------- voice
def tts(reel, lines, adir):
    from kokoro_onnx import Kokoro, EspeakConfig
    import espeakng_loader
    voice, speed = reel.get('voice', 'am_michael'), float(reel.get('speed', 1.08))
    cache = adir / 'cache'
    cache.mkdir(parents=True, exist_ok=True)
    k = None
    out, meta, t = [], [], 0.0
    for i, line in enumerate(lines):
        key = hashlib.sha1(f'{voice}|{speed}|{line}'.encode()).hexdigest()[:16]
        f = cache / f'{key}.wav'
        if not f.exists():
            if k is None:
                esp = EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path())
                k = Kokoro(str(REPO / 'kit/models/kokoro-v1.0.onnx'), str(REPO / 'kit/models/voices-v1.0.bin'), espeak_config=esp)
            a, sr = k.create(line, voice=voice, speed=speed, lang='en-us')
            assert sr == SR
            idx = np.where(np.abs(a) > .01)[0]
            a = a[max(0, idx[0] - int(.02 * SR)): idx[-1] + int(.06 * SR)]
            sf.write(f, a, SR)
        a, _ = sf.read(f, dtype='float32')
        meta.append({'start': round(t, 3), 'dur': round(len(a) / SR, 3)})
        out.append(a)
        gap = .1 + (.22 if i == 0 or line.rstrip().endswith('?') else 0) + (.12 if i == len(lines) - 2 else 0)
        out.append(np.zeros(int(gap * SR), np.float32))
        t += len(a) / SR + gap
    vo = np.concatenate(out)
    sf.write(adir / 'vo.wav', vo, SR)
    return vo, meta


def word_times(adir, lines, meta):
    import words as W
    key = hashlib.sha1((adir / 'vo.wav').read_bytes()).hexdigest()[:16]
    f = adir / f'words-{key}.json'
    if not f.exists():
        for old in adir.glob('words-*.json'):
            old.unlink()
        f.write_text(json.dumps(W.timings(str(adir / 'vo.wav'), ' '.join(lines))))
        # pronunciation check: what the recogniser hears vs the script (numbers and homophones aside)
        import difflib
        nm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())  # noqa: E731
        heard = [nm(w[0]) for w in W.recognise(W.load(str(adir / 'vo.wav')))]
        said = [nm(w) for w in ' '.join(lines).split()]
        diffs = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=said, b=heard, autojunk=False).get_opcodes():
            if op != 'equal' and not any(c.isdigit() for c in ''.join(heard[j1:j2])):
                diffs.append(f"script: {' '.join(said[i1:i2]) or '-'}  |  heard: {' '.join(heard[j1:j2]) or '-'}")
        (adir / 'asr-diff.txt').write_text('\n'.join(diffs) + '\n')
        print('PRONUNCIATION CHECK (review; homophones are fine):\n  ' + '\n  '.join(diffs or ['clean']))
    ws = json.loads(f.read_text())
    out, n = [], 0
    for li, line in enumerate(lines):
        lo, hi = meta[li]['start'], meta[li]['start'] + meta[li]['dur']
        for _ in line.split():
            w = ws[n]; n += 1
            s = min(max(w['s'], lo), hi - .05)
            out.append({'w': w['w'], 's': round(s, 3), 'e': round(min(w['e'], hi), 3), 'l': li})
    return out


# ------------------------------------------------------------------------------------------- sound design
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
    roots = {'dark': [65.4, 98, 130.8, 155.6], 'awe': [65.4, 98, 130.8, 164.8], 'tense': [61.7, 92.5, 123.5, 146.8]}[mood]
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
    anim.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', 'acompressor=threshold=-26dB:ratio=3:attack=4:release=150:knee=6:makeup=4,alimiter=limit=0.89:attack=2:release=60:level=false', comp])
    src = comp
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(src), '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
    # one fixed gain to the target, then a transparent peak limiter (oversampled) for the true-peak ceiling;
    # the limiter shaves a little loudness, so measure once and correct
    gain = -14 - float(m['input_i'])
    for _ in range(2):
        af = f"volume={gain:.2f}dB,aresample=96000,alimiter=limit=0.8:attack=1:release=50:level=false,aresample=48000"
        anim.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', af, dst])
        gain += -14 - loudness(dst)[0]


# ------------------------------------------------------------------------------------------- main
def main():
    a = sys.argv[1:]
    slug = a[0]
    d = HERE / slug
    reel = json.loads((d / 'reel.json').read_text())
    L = reel['lines']
    lines = [clean(l['say']) for l in L] + [reel['cta']]
    adir = d / 'audio'
    vo, meta = tts(reel, lines, adir)
    words = word_times(adir, lines, meta)
    n = len(lines)
    last = [w for w in words if w['l'] == n - 1]

    def find(stem, default):
        for w in last:
            if re.sub(r'[^a-z]', '', w['w'].lower()).startswith(stem):
                return w['s']
        return default
    c0 = meta[-1]['start']
    cta = {'start': c0 - .05, 'like': find('like', c0), 'follow': find('follow', c0 + .5), 'share': find('share', c0 + 1),
           'comment': find('comment', c0 + 1.6), 'tomorrow': find('tomorrow', c0 + 3)}
    vo_end = meta[-1]['start'] + meta[-1]['dur']
    cta['loopAt'] = round(vo_end + .35, 3)
    total = round(cta['loopAt'] + .7, 3)
    heads, prev = [], ''
    for l in L:
        h = l.get('head', prev); heads.append(h); prev = h
    heads.append('')
    spec = {'starts': [m['start'] for m in meta], 'durs': [m['dur'] for m in meta], 'words': words, 'heads': heads,
            'cta': cta, 'duration': total, 'seed': reel.get('seed', 11),
            'data': {**reel.get('data', {}), **({'accent': reel['accent']} if reel.get('accent') else {}), **({'climax': reel['climax']} if 'climax' in reel else {})}}

    # ---------------- automatic checks (feed the learnings log)
    script_words = sum(len(clean(l['say']).split()) for l in L)
    longest = max(range(len(L)), key=lambda i: meta[i]['dur'])
    checks = [f'script words (without CTA): {script_words}  (target 140-160)',
              f'voice ends {vo_end:.1f}s, CTA {vo_end - c0:.1f}s, video {total:.1f}s',
              f'longest line: #{longest} {meta[longest]["dur"]:.1f}s' + ('  <-- needs a mid-line visual change' if meta[longest]['dur'] > 5 else '')]
    hook = re.sub(r'[*]', '', L[0].get('head', ''))
    if len(hook.split()) > 6:
        checks.append(f'HOOK TEXT has {len(hook.split())} words (max 6)')
    if not reel.get('accent'):
        checks.append('no accent colour set (reel.json "accent")')
    for i, l in enumerate(L):
        h = clean(l.get('head', '') or '')
        if len(h.split()) > 5:
            checks.append(f'headline #{i} has {len(h.split())} words (max 5)')
    print('\n'.join(checks))
    (d / 'checks.txt').write_text('\n'.join(checks) + '\n')

    write_brief(d, reel, lines, meta, words, total)
    if '--no-render' in a:
        json.dump(spec, open(d / 'spec.debug.json', 'w'), indent=1)
        return

    work = d / '.work'
    tpl = (HERE / 'shell.html').read_text().replace('/*SCENE_JS*/', (d / 'scene.js').read_text())
    work.mkdir(exist_ok=True)
    (work / 'template.html').write_text(tpl)
    silent = work / f'{slug}-silent.mp4'
    if '--qa-only' not in a:
        anim.prepare(work / 'template.html', spec, total, work / 'render')
        r = subprocess.run(['node', HERE / 'check.js', work / 'render' / 'index.html', *[str(x) for x in a if x.startswith('--at=')]],
                           capture_output=True, text=True, cwd=REPO / 'kit')
        print(r.stdout.strip(), r.stderr.strip()[-2000:])
        m = re.search(r'^transitions (.*)$', r.stdout, re.M)
        (work / 'marks.json').write_text(json.dumps({'transitions': json.loads(m.group(1)) if m else []}))
        if r.returncode:
            sys.exit('page check failed')
        if '--prep' in a:
            return
        anim.render(work / 'render', silent)

    # ---------------- sound: bed + cues (line cues, word cues, CTA pops, loop whoosh)
    cues, dips = [(0.0, 'sub', 1.0, False)], []
    for i, l in enumerate(L):
        for c in l.get('sfx_at', []):            # [word, kind] or [word, kind, gain]; kind 'reveal' = dip then swell
            ws = [w for w in words if w['l'] == i and re.sub(r'[^a-z0-9]', '', w['w'].lower()).startswith(c[0].lower())]
            t0 = ws[0]['s'] if ws else meta[i]['start']
            if c[1] == 'reveal':
                dips.append(t0); cues.append((t0, 'swell', 1, False))
            elif c[1] == 'hush':                   # the bed falls silent ON the word and stays down ~0.9 s (a darkness beat)
                dips.append(t0 + .85)
            else:
                cues.append((t0, c[1], c[2] if len(c) > 2 else 1, False))
        if l.get('sfx') and i:
            k = ALIAS.get(l['sfx'], l['sfx']); lead = {'whoosh': .45, 'swell': 1.4}.get(k, 0)
            cues.append((max(0, meta[i]['start'] - lead), k, 1, False, 'line'))
    marks = work / 'marks.json'                   # every visual transition gets a soft whoosh landing on the cut
    for kind, t0 in (json.loads(marks.read_text())['transitions'] if marks.exists() else []):
        cues.append((max(0, t0 - .5), 'whoosh', 1, False, 'line'))
    for k in ('like', 'follow', 'share', 'comment'):
        cues.append((cta[k], 'pop', 1, True))
    cues.append((cta['tomorrow'], 'shimmer', 1, True))
    cues.append((cta['loopAt'] - .45, 'whoosh', .8, True))
    audio, rep = mix(vo, total, cues, reel.get('mood', 'awe'), dips)
    sf.write(adir / 'mix.wav', audio, SR)
    master(adir / 'mix.wav', adir / 'master.wav')
    final = d / f'{slug}.mp4'
    anim.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', adir / 'master.wav', '-map', '0:v', '-map', '1:a',
              '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
              '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{total}', final])
    li, tp = loudness(final)
    aq = [f'integrated {li:.1f} LUFS (target -14), true peak {tp:.1f} dBTP (max -1.0)',
          f'loudest effect {rep["fx_peak_db_vs_voice"]:.1f} dB vs voice peak (target <= -6)',
          'effects kept: ' + ', '.join(f'{t}s {k}' for t, k in rep['kept'])]
    if abs(li + 14) > 1 or tp > -1 or rep['fx_peak_db_vs_voice'] > -6:
        aq.append('AUDIO QA FAILED')
    print('\n'.join(aq)); (d / 'audio-qa.txt').write_text('\n'.join(aq) + '\n')
    qa(d, final, meta, total)
    print('done:', final)


def qa(d, video, meta, total):
    ts = [0.0] + [m['start'] + min(.9, m['dur'] * .6) for m in meta] + [total - .2]
    tmp = d / '.work' / 'qa'
    tmp.mkdir(parents=True, exist_ok=True)
    for f in tmp.glob('*.png'):
        f.unlink()
    for i, t in enumerate(ts):
        anim.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1', '-vf',
                  'scale=216:384,drawbox=x=0:y=307:w=216:h=77:color=red@0.5:t=1,drawbox=x=190:y=0:w=26:h=384:color=red@0.5:t=1',
                  tmp / f'{i:03d}.png'])
    cols = 9
    anim.run(['ffmpeg', '-v', 'error', '-y', '-pattern_type', 'glob', '-i', tmp / '*.png', '-vf',
              f'tile={cols}x{-(-len(ts) // cols)}:padding=4', '-frames:v', '1', d / 'qa.jpg'])


def write_brief(d, reel, lines, meta, words, total):
    L = reel['lines']
    ts = lambda t: f'{int(t // 60)}:{t % 60:04.1f}'  # noqa: E731
    o = [f"# {reel['title']}", '', f"Deep Space Daily · {len(clean(' '.join(l['say'] for l in L)).split())} words + CTA · {total:.1f}s", '']
    o += ['## 1. Hooks', '']
    for i, h in enumerate(reel['hooks']):
        o.append(f"{i + 1}. {h}" + ('  ← used' if clean(h) == clean(L[0]['say']) else ''))
    o += ['', '## 2. Script', '']
    o += [clean(l['say']) for l in L] + [f"*CTA:* {reel['cta']}", '']
    o += ['## 3. Shot list', '', '| Time | Narration | Visual | On-screen text | Camera | Sound |', '|---|---|---|---|---|---|']
    for i, l in enumerate(L):
        a, b = meta[i]['start'], meta[i]['start'] + meta[i]['dur']
        o.append(f"| {ts(a)}–{ts(b)} | {clean(l['say'])} | {l.get('shot', '')} | {clean(l.get('head', '') or '(same)')} | {l.get('cam', '')} | {l.get('sfx_note', l.get('sfx', ''))} |")
    o.append(f"| {ts(meta[-1]['start'])}–{ts(total)} | {reel['cta']} | Stage clears; LIKE, FOLLOW, SHARE, COMMENT pills pop on their words; then cut back to the opening frame for the loop | NEW REEL TOMORROW | Slow ring rotation | Pops on each pill, shimmer, whoosh into loop |")
    o += ['', 'Layout: headline at y 250–500, visuals at y 520–1180, captions at y 1210–1410; nothing in the bottom 20% (y > 1536) or the right button column.', '']
    o += ['## 4. Image / video prompts (director level)', '',
          f'Style lock (on every prompt): *{STYLE}*', '', f'Hard bans: *{BANS}*', '',
          'Continuity: same Deep Space Daily look across the series: purple-blue nebula haze, gold rim light, drifting dust in the '
          f'foreground, and this story\'s accent colour ({reel.get("accent", "n/a")}) growing stronger toward the climax.', '']
    for i, l in enumerate(L):
        if l.get('prompt'):
            o.append(f"{i + 1}. **{clean(l.get('head', '') or '').strip() or 'Shot'}** ({l.get('cam', 'slow push-in')}): {l['prompt']} {STYLE}. {BANS[0].upper() + BANS[1:]}.")
    o += ['', '## 4b. Pattern interrupts and transitions', '', reel.get('direction_note', '(see scene.js: interrupt() and transition calls; check.js prints their times)'), '']
    o += ['', '## 5. Fact-check', '', '| Claim | Verify against | Status |', '|---|---|---|']
    for f in reel['facts']:
        o.append(f"| {f[0]} | {f[1]} | {f[2]} |")
    o += ['', '## 6. Facebook caption', '', reel['caption'], '', ' '.join(reel['hashtags']), '']
    (d / 'brief.md').write_text('\n'.join(o))


if __name__ == '__main__':
    main()
