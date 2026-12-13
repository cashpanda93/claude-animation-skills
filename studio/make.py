#!/usr/bin/env python3
"""Reel Studio builder for the code-animated pages.

    python studio/make.py <page-slug> <reel-slug> [--no-render] [--stills] [--workers=N]

Reads studio/pages/<page>.json and studio/reels/<page>/<reel>/{reel.json,scene.py}.
Writes studio/out/<page>/<reel>/: <reel>.mp4, qa.jpg, poster.png, package.md, checks.txt.
Pipeline: Kokoro voice (cached per line) -> Parakeet word timings -> cairo frames (parallel) ->
synthesised bed + soft effects -> master to -14 LUFS / -1 dBTP -> QA contact sheet + package note.
"""
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import soundfile as sf  # noqa: E402

from core import sound, voice  # noqa: E402
from core.look import Look  # noqa: E402
from core import render as R  # noqa: E402

SR = voice.SR


def load_scene(path):
    spec = importlib.util.spec_from_file_location('scene', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build(page_slug, slug, args):
    page = json.loads((HERE / 'pages' / f'{page_slug}.json').read_text())
    src = HERE / 'reels' / page_slug / slug
    reel = json.loads((src / 'reel.json').read_text())
    scene = load_scene(src / 'scene.py')
    out = HERE / 'out' / page_slug / slug
    adir = out / 'audio'
    adir.mkdir(parents=True, exist_ok=True)

    L = reel['lines']
    cta_text = reel.get('cta', page['cta'])
    lines = [voice.clean(l['say']) for l in L] + [cta_text]
    v = page['voice']
    vo, meta = voice.tts(reel.get('voice', v['kokoro']), float(reel.get('speed', v['speed'])), lines, adir)
    words = voice.word_times(adir, lines, meta)
    last = [w for w in words if w['l'] == len(lines) - 1]

    def find(stem, default):
        for w in last:
            if re.sub(r'[^a-z]', '', w['w'].lower()).startswith(stem):
                return w['s']
        return default
    c0 = meta[-1]['start']
    vo_end = c0 + meta[-1]['dur']
    cta = {'start': c0 - .05, 'like': find('like', c0), 'follow': find('follow', c0 + .5), 'share': find('share', c0 + 1),
           'comment': find('comment', c0 + 1.6), 'tomorrow': find('tomorrow', c0 + 3)}
    cta['loopAt'] = round(vo_end + .35, 3)
    total = round(cta['loopAt'] + .7, 3)
    heads, prev = [], ''
    for l in L:
        h = l.get('head', prev); heads.append(h); prev = h
    heads.append('')
    spec = {'starts': [m['start'] for m in meta], 'durs': [m['dur'] for m in meta], 'words': words, 'heads': heads,
            'cta': cta, 'duration': total, 'next': reel.get('next')}

    # ---------------- automatic checks
    nwords = sum(len(voice.clean(l['say']).split()) for l in L)
    lo, hi = page['words']
    smin, smax = page['length_s']
    longest = max(range(len(L)), key=lambda i: meta[i]['dur'])
    checks = [f'script words (without CTA): {nwords}  (target {lo}-{hi})',
              f'voice ends {vo_end:.1f}s, CTA {vo_end - c0:.1f}s, video {total:.1f}s  (target {smin}-{smax}s)',
              f'longest line: #{longest} {meta[longest]["dur"]:.1f}s' + ('  <-- needs a mid-line visual change' if meta[longest]['dur'] > 5 else '')]
    if not (smin - 3 <= total <= smax + 3):
        checks.append('LENGTH OUTSIDE TARGET')
    hook = voice.clean(L[0].get('head', ''))
    if len(hook.split()) > 6:
        checks.append(f'HOOK TEXT has {len(hook.split())} words (max 6)')
    for i, l in enumerate(L):
        h = voice.clean(l.get('head', '') or '')
        if len(h.split()) > 5:
            checks.append(f'headline #{i} has {len(h.split())} words (max 5)')
        if '—' in h or '—' in l['say']:
            checks.append(f'line #{i} has an em dash')
    gaps = [b - a for a, b in zip([0] + [s for s in spec['starts'][:len(L)]], spec['starts'][:len(L)] + [c0])]
    if max(gaps) > 5.5:
        checks.append(f'a shot lasts {max(gaps):.1f}s: add a beat inside it (max ~5 s without a visual change)')
    print('\n'.join(checks))
    (out / 'checks.txt').write_text('\n'.join(checks) + '\n')
    json.dump(spec, open(out / 'spec.json', 'w'), indent=1)

    look = Look(page, spec, scene)
    if '--stills' in args:
        sdir = out / 'stills'; sdir.mkdir(exist_ok=True)
        ts = [0.0] + [m['start'] + min(1.2, m['dur'] * .7) for m in meta] + [cta['tomorrow'] + .6, total - .05]
        for i, t in enumerate(ts):
            R.still(look, t, total, sdir / f'{i:02d}_{t:05.2f}.png')
        tile(sdir, out / 'stills.jpg')
        print('stills:', out / 'stills.jpg')
        return
    if '--no-render' in args:
        return

    workers = next((int(a.split('=')[1]) for a in args if a.startswith('--workers=')), None)
    silent = out / '.work' / 'silent.mp4'
    R.render(look, total, silent, out / '.work', workers)
    R.still(look, 0.0, total, out / 'poster.png')

    # ---------------- sound
    cues, dips = [(0.0, 'sub', .8, False)], []
    for i, l in enumerate(L):
        for c in l.get('sfx_at', []):
            ws = [w for w in words if w['l'] == i and re.sub(r'[^a-z0-9]', '', w['w'].lower()).startswith(c[0].lower())]
            t0 = ws[0]['s'] if ws else meta[i]['start']
            if c[1] == 'reveal':
                dips.append(t0); cues.append((t0, 'swell', 1, False))
            elif c[1] == 'hush':
                dips.append(t0 + .85)
            else:
                cues.append((t0, c[1], c[2] if len(c) > 2 else 1, False))
    for t0 in look.transitions:
        cues.append((max(0, t0 - .25), 'whoosh', .7, False, 'line'))
    for k in ('like', 'follow', 'share', 'comment'):
        cues.append((cta[k], 'pop', 1, True))
    cues.append((cta['tomorrow'], 'shimmer', 1, True))
    cues.append((cta['loopAt'] - .45, 'whoosh', .7, True))
    audio, rep = sound.mix(vo, total, cues, page.get('mood', 'awe'), dips)
    sf.write(adir / 'mix.wav', audio, SR)
    sound.master(adir / 'mix.wav', adir / 'master.wav')
    final = out / f'{slug}.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', adir / 'master.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{total}', final], check=True)
    li, tp = sound.loudness(final)
    aq = [f'integrated {li:.1f} LUFS (target -14), true peak {tp:.1f} dBTP (max -1.0)',
          f'loudest effect {rep["fx_peak_db_vs_voice"]:.1f} dB vs voice peak (target <= -6)',
          'effects kept: ' + ', '.join(f'{t}s {k}' for t, k in rep['kept'])]
    if abs(li + 14) > 1 or tp > -1 or rep['fx_peak_db_vs_voice'] > -6:
        aq.append('AUDIO QA FAILED')
    print('\n'.join(aq))
    (out / 'audio-qa.txt').write_text('\n'.join(aq) + '\n')
    qa(out, final, meta, total)
    package(out, page, reel, lines, meta, total, checks + aq)
    print('done:', final)


def tile(d, dst, cols=6):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-pattern_type', 'glob', '-i', str(d / '*.png'), '-vf',
                    f'scale=270:480,tile={cols}x{-(-len(list(d.glob("*.png"))) // cols)}:padding=4', '-frames:v', '1', str(dst)], check=True)


def qa(out, video, meta, total):
    """Contact sheet with the unsafe areas outlined in red: bottom 20% and the right button column."""
    ts = [0.0] + [m['start'] + min(.9, m['dur'] * .6) for m in meta] + [total - .2]
    tmp = out / '.work' / 'qa'
    tmp.mkdir(parents=True, exist_ok=True)
    for f in tmp.glob('*.png'):
        f.unlink()
    for i, t in enumerate(ts):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', video, '-frames:v', '1', '-vf',
                        'scale=216:384,drawbox=x=0:y=307:w=216:h=77:color=red@0.5:t=1,drawbox=x=191:y=0:w=25:h=384:color=red@0.5:t=1',
                        tmp / f'{i:03d}.png'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-pattern_type', 'glob', '-i', str(tmp / '*.png'), '-vf',
                    f'tile=9x{-(-len(ts) // 9)}:padding=4', '-frames:v', '1', str(out / 'qa.jpg')], check=True)


def package(out, page, reel, lines, meta, total, checks):
    ts = lambda t: f'{int(t // 60)}:{t % 60:04.1f}'  # noqa: E731
    L = reel['lines']
    o = [f"# {reel['title']}", '', f"{page['name']} · reel #{reel.get('number', 1)} · {total:.0f} s · voice {reel.get('voice', page['voice']['kokoro'])}", '',
         '## Caption (for Muse)', '', reel['caption'], '', ' '.join(reel['hashtags']), '',
         '**AI label:** this reel is AI-assisted (code-drawn animation, synthetic voice). Apply Meta\'s AI-content label when scheduling.', '',
         f"**Status:** reel #{reel.get('number', 1)}, final cut and caption. Ready to post in the {page.get('slot_et', 'page')} slot once the owner approves it. Not scheduled yet.", '',
         '## First frame', '', reel.get('poster', 'Opening frame doubles as the poster: headline, hero illustration, mascot.'), '',
         '## Script', '']
    for i, l in enumerate(L):
        o.append(f"- {ts(meta[i]['start'])}  {voice.clean(l['say'])}")
    o += [f"- {ts(meta[-1]['start'])}  {lines[-1]}", '', '## Facts and sources', '']
    for f in reel.get('facts', []):
        o.append(f"- {f['claim']} ({f['source']})")
    o += ['', '## Automatic checks', ''] + [f'- {c}' for c in checks]
    (out / 'package.md').write_text('\n'.join(o) + '\n')


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    build(sys.argv[1], sys.argv[2], sys.argv[3:])
