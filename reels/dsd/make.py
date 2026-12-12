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

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / 'kit'))
import anim  # noqa: E402

SR = 24000
STYLE = ('cinematic CGI space imagery, deep blue and purple nebula palette with gold accents, volumetric light, '
         'slow push-in with layered parallax depth, vertical 9:16, no text, no logos, no human faces, no agency insignia')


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


def sfx(kind):
    t = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731
    if kind == 'pop':
        x = t(.14); f = 1300 * np.exp(-x * 9) + 420
        return .55 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(len(x), 32)
    if kind == 'tick':
        x = t(.035); return .35 * np.sin(2 * np.pi * 2600 * x) * env_exp(len(x), 160)
    if kind == 'whoosh':
        n = int(.55 * SR); e = np.sin(np.pi * (np.arange(n) / n) ** .7) ** 2
        return .45 * bandnoise(n, 350, 4200) * e
    if kind == 'boom':
        x = t(1.8); f = 75 * np.exp(-x * 1.6) + 34
        body = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(len(x), 2.2)
        hit = bandnoise(len(x), 40, 900) * env_exp(len(x), 14)
        return .9 * body + .35 * hit
    if kind == 'ping':
        x = t(1.4); return .32 * (np.sin(2 * np.pi * 1568 * x) + .5 * np.sin(2 * np.pi * 2352 * x)) * env_exp(len(x), 3.5)
    if kind == 'riser':
        x = t(1.3); f = 180 + 1100 * (x / x[-1]) ** 2
        e = (x / x[-1]) ** 1.6
        return .3 * (np.sin(2 * np.pi * np.cumsum(f) / SR) + .8 * bandnoise(len(x), 900, 7000)) * e
    if kind == 'shimmer':
        x = t(1.6); y = sum(np.sin(2 * np.pi * fr * x + rng.random() * 6) for fr in (2093, 2637, 3136, 4186))
        return .12 * y * env_exp(len(x), 2.2) * np.minimum(1, x / .05)
    if kind == 'rumble':
        x = t(3.0); return .5 * bandnoise(len(x), 25, 160) * np.sin(np.pi * x / x[-1])
    if kind == 'glitch':
        x = t(.25); return .3 * np.sign(np.sin(2 * np.pi * 180 * x)) * (rng.random(len(x)) > .5) * env_exp(len(x), 10)
    raise ValueError(kind)


def bed(n, mood):
    """an evolving ambient drone: detuned low partials, slow swells, airy noise"""
    x = np.arange(n) / SR
    roots = {'dark': [55, 82.4, 110, 130.8], 'awe': [65.4, 98, 130.8, 164.8], 'tense': [55, 77.8, 110, 116.5]}[mood]
    y = np.zeros(n)
    for i, f in enumerate(roots):
        lfo = .55 + .45 * np.sin(2 * np.pi * (.05 + .023 * i) * x + i)
        y += (.5 / (1 + i * .4)) * lfo * (np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * f * 1.003 * x + 1))
    y += .25 * bandnoise(n, 2000, 6000) * (.5 + .5 * np.sin(2 * np.pi * .07 * x))
    # a slow pulse on the beat (~100 bpm) gives forward motion under the voice
    beat = (x * 100 / 60) % 1
    y += .35 * np.sin(2 * np.pi * 55 * x) * np.exp(-beat * 9)
    return y / np.abs(y).max()


def mix(vo, total, cues, mood):
    n = int(total * SR)
    v = np.zeros(n); v[:len(vo)] = vo[:n]
    m = bed(n, mood)
    # duck the bed under the voice
    envv = np.convolve(np.abs(v), np.ones(int(.25 * SR)) / int(.25 * SR), mode='same')
    duck = 1 - .55 * np.clip(envv / .04, 0, 1)
    fade = np.minimum(1, (n - np.arange(n)) / (.25 * SR))
    out = v + .16 * m * duck * fade
    for t0, kind, gain in cues:
        s = sfx(kind) * gain
        i = int(t0 * SR)
        if i >= n:
            continue
        j = min(n, i + len(s)); out[i:j] += s[:j - i]
    return (out / max(1, np.abs(out).max() / .95)).astype(np.float32)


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
            'cta': cta, 'duration': total, 'seed': reel.get('seed', 11), 'data': reel.get('data', {})}

    # ---------------- automatic checks (feed the learnings log)
    script_words = sum(len(clean(l['say']).split()) for l in L)
    longest = max(range(len(L)), key=lambda i: meta[i]['dur'])
    checks = [f'script words (without CTA): {script_words}  (target 140-160)',
              f'voice ends {vo_end:.1f}s, CTA {vo_end - c0:.1f}s, video {total:.1f}s',
              f'longest line: #{longest} {meta[longest]["dur"]:.1f}s' + ('  <-- needs a mid-line visual change' if meta[longest]['dur'] > 5 else '')]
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
        if r.returncode:
            sys.exit('page check failed')
        if '--prep' in a:
            return
        anim.render(work / 'render', silent)

    # ---------------- sound: bed + cues (line cues, word cues, CTA pops, loop whoosh)
    cues = [(0.0, 'boom', 1.0)]
    for i, l in enumerate(L):
        for c in l.get('sfx_at', []):            # [word, kind] or [word, kind, gain]
            ws = [w for w in words if w['l'] == i and re.sub(r'[^a-z0-9]', '', w['w'].lower()).startswith(c[0].lower())]
            cues.append((ws[0]['s'] if ws else meta[i]['start'], c[1], c[2] if len(c) > 2 else .8))
        if l.get('sfx') and i:
            k = l['sfx']; lead = {'whoosh': .25, 'riser': 1.2}.get(k, 0)
            cues.append((max(0, meta[i]['start'] - lead), k, .8))
    for k in ('like', 'follow', 'share', 'comment'):
        cues.append((cta[k], 'pop', .9))
    cues.append((cta['tomorrow'], 'shimmer', 1))
    cues.append((cta['loopAt'] - .2, 'whoosh', .8))
    audio = mix(vo, total, cues, reel.get('mood', 'awe'))
    sf.write(adir / 'mix.wav', audio, SR)
    final = d / f'{slug}.mp4'
    anim.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', adir / 'mix.wav', '-map', '0:v', '-map', '1:a',
              '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
              '-af', 'loudnorm=I=-14:TP=-1.5', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{total}', final])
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
    o += ['## 4. Image / video prompts', '', f'Style suffix for every prompt: *{STYLE}*', '']
    for i, l in enumerate(L):
        if l.get('prompt'):
            o.append(f"{i + 1}. {l['prompt']}")
    o += ['', '## 5. Fact-check', '', '| Claim | Verify against | Status |', '|---|---|---|']
    for f in reel['facts']:
        o.append(f"| {f[0]} | {f[1]} | {f[2]} |")
    o += ['', '## 6. Facebook caption', '', reel['caption'], '', ' '.join(reel['hashtags']), '']
    (d / 'brief.md').write_text('\n'.join(o))


if __name__ == '__main__':
    main()
