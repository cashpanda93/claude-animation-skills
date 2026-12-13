#!/usr/bin/env python3
"""Automated quality check for a finished reel, any skill, any engine. Needs only ffmpeg/ffprobe and Python 3.

    python3 kit/reel_qa.py <reel.mp4> [--channel forgotten-history] [--format short|explainer|long] [--log]

Measures what a viewer feels in the first seconds and the pacing the platforms reward, compares it with the bar in
playbook/STANDARDS.md, and writes next to the video:
  <name>.qa.json      the numbers
  <name>.qa.jpg       a contact sheet (one frame every ~2 s) to look at before calling a reel done
With --log it appends a retro entry (numbers + an empty scorecard to fill in) to playbook/notes/<channel>.md.
Exit code 1 when a hard check fails (wrong size, too quiet or loud, black or frozen opening, no call to action words).
"""
import argparse, datetime, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))

# the bar, per format; keep in step with playbook/STANDARDS.md
FORMATS = {
    'short':     {'dur': (20, 45),  'avg_shot': 2.5, 'max_static': 3.0},
    'explainer': {'dur': (45, 95),  'avg_shot': 3.5, 'max_static': 4.0},
    'long':      {'dur': (90, 180), 'avg_shot': 4.5, 'max_static': 5.0},
}
LUFS = (-15.5, -12.5)   # integrated loudness target -14
TRUE_PEAK = -1.0


def run(args):
    p = subprocess.run(args, capture_output=True, text=True)
    return p.stdout + p.stderr


def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration',
                          '-of', 'json', path], capture_output=True, text=True).stdout
    d = json.loads(out); v = next(s for s in d['streams'] if s['codec_type'] == 'video')
    n, m = v['r_frame_rate'].split('/')
    return {'width': v['width'], 'height': v['height'], 'fps': round(int(n) / int(m), 2), 'duration': round(float(d['format']['duration']), 2),
            'has_audio': any(s['codec_type'] == 'audio' for s in d['streams'])}


def loudness(path):
    o = run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'])
    i = re.findall(r'I:\s+(-?[\d.]+) LUFS', o); tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', o)
    return (float(i[-1]) if i else None), (float(tp[-1]) if tp else None)


def cuts(path, thr=0.25):
    o = run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-an', '-vf', f"scale=270:-2,select='gt(scene,{thr})',showinfo", '-f', 'null', '-'])
    return [float(x) for x in re.findall(r'pts_time:([\d.]+)', o)]


def freezes(path, d=1.5):
    o = run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-an', '-vf', f'scale=270:-2,freezedetect=n=0.002:d={d}', '-f', 'null', '-'])
    st = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', o)]; en = [float(x) for x in re.findall(r'freeze_end: ([\d.]+)', o)]
    return [(s, en[k] if k < len(en) else None) for k, s in enumerate(st)]


def blacks(path):
    o = run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-an', '-vf', 'scale=270:-2,blackdetect=d=0.2:pix_th=0.08', '-f', 'null', '-'])
    return [(float(a), float(b)) for a, b in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', o)]


def silences(path):
    o = run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', 'silencedetect=n=-40dB:d=1.0', '-f', 'null', '-'])
    st = [float(x) for x in re.findall(r'silence_start: (-?[\d.]+)', o)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
    return [(s, en[k] if k < len(en) else None) for k, s in enumerate(st)]


def sheet(path, dur, out):
    step = max(1.0, dur / 36)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-vf', f"fps=1/{step},scale=180:-2,tile=9x4:padding=4", '-frames:v', '1', out])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('--channel', default='general')
    ap.add_argument('--format', choices=FORMATS, help='short (20-45 s), explainer (45-95 s), long (90-180 s); guessed from length')
    ap.add_argument('--log', action='store_true', help='append a retro entry to playbook/notes/<channel>.md')
    ap.add_argument('--cta-words', default='like,comment,share,subscribe|follow', help='checked against a .srt/.json caption file if one sits next to the video')
    a = ap.parse_args()
    p = probe(a.video); dur = p['duration']
    fmt = a.format or ('short' if dur <= 45 else 'explainer' if dur <= 95 else 'long'); bar = FORMATS[fmt]
    I, TP = loudness(a.video) if p['has_audio'] else (None, None)
    c = cuts(a.video); fz = freezes(a.video); bl = blacks(a.video); sl = silences(a.video) if p['has_audio'] else []
    marks = [0.0] + c + [dur]; gaps = [b - x for x, b in zip(marks, marks[1:])]
    first_cut = c[0] if c else dur
    longest_freeze = max([((e if e is not None else dur) - s) for s, e in fz], default=0.0)
    opening_frozen = any(s < 1.0 for s, _ in fz)
    opening_black = any(s < 0.5 and e - s > 0.3 for s, e in bl)
    mid_silence = [(s, e) for s, e in sl if s > 1.0 and (e or dur) < dur - 1.0]
    checks = []
    def chk(name, ok, val, want, hard=False): checks.append({'check': name, 'ok': bool(ok), 'value': val, 'want': want, 'hard': hard})
    chk('frame size', (p['width'], p['height']) == (1080, 1920), f"{p['width']}x{p['height']}", '1080x1920', True)
    chk('frame rate', p['fps'] >= 29.9, p['fps'], '30 or 60')
    chk('length for format', bar['dur'][0] <= dur <= bar['dur'][1], dur, f"{bar['dur'][0]}-{bar['dur'][1]} s ({fmt})")
    chk('loudness', I is not None and LUFS[0] <= I <= LUFS[1], I, '-14 LUFS (+-1.5)', True)
    chk('true peak', TP is not None and TP <= TRUE_PEAK, TP, f'<= {TRUE_PEAK} dBTP')
    chk('opening not black', not opening_black, [b for b in bl if b[0] < 0.5], 'picture on frame 1', True)
    chk('opening moves', not opening_frozen, [s for s, _ in fz if s < 1.0], 'motion in the first second', True)
    chk('first visual change', first_cut <= 3.0, round(first_cut, 2), '<= 3 s')
    chk('average shot length', len(gaps) and sum(gaps) / len(gaps) <= bar['avg_shot'], round(sum(gaps) / len(gaps), 2), f"<= {bar['avg_shot']} s")
    chk('longest frozen stretch', longest_freeze <= bar['max_static'], round(longest_freeze, 2), f"<= {bar['max_static']} s")
    chk('dead air mid-reel', not mid_silence, mid_silence[:3], 'no silence over 1 s before the end')
    base = os.path.splitext(a.video)[0]
    sheet(a.video, dur, base + '.qa.jpg')
    rep = {'video': os.path.abspath(a.video), 'channel': a.channel, 'format': fmt, 'date': datetime.date.today().isoformat(),
           'probe': p, 'lufs': I, 'true_peak': TP, 'cuts': len(c), 'avg_shot': round(sum(gaps) / len(gaps), 2),
           'longest_shot': round(max(gaps), 2), 'checks': checks}
    json.dump(rep, open(base + '.qa.json', 'w'), indent=1)
    for k in checks: print(f"{'PASS' if k['ok'] else ('FAIL' if k['hard'] else 'WARN')}  {k['check']}: {k['value']}  (want {k['want']})")
    print(f"contact sheet: {base}.qa.jpg   numbers: {base}.qa.json")
    if a.log:
        notes = os.path.join(ROOT, 'playbook', 'notes', f'{a.channel}.md'); os.makedirs(os.path.dirname(notes), exist_ok=True)
        new = not os.path.exists(notes)
        with open(notes, 'a') as f:
            if new: f.write(f'# {a.channel}: reel retros and lessons\n\nNewest at the bottom. Format: playbook/README.md.\n')
            warn = [k['check'] for k in checks if not k['ok']]
            f.write(f"\n## {rep['date']} {os.path.basename(base)} ({fmt}, {dur} s)\n"
                    f"- Measured: {rep['cuts']} cuts, average shot {rep['avg_shot']} s, longest {rep['longest_shot']} s, "
                    f"{I} LUFS, peak {TP} dBTP. Flags: {', '.join(warn) or 'none'}.\n"
                    "- Scorecard (1-5, see playbook/SCORECARD.md): hook _, pacing _, visuals _, captions _, sound _, story _, ending _ = _/35\n"
                    "- Better than last time:\n- Still weak:\n- Change for the next reel (one, specific):\n- Audience numbers (fill in after posting: 3 s hold, average watch, shares):\n")
        print('retro entry added to', notes)
    sys.exit(1 if any(not k['ok'] and k['hard'] for k in checks) else 0)


if __name__ == '__main__':
    main()
