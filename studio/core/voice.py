"""Voice: Kokoro TTS cached per line, Parakeet word timings (kit/words.py), pronunciation check."""
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / 'kit'))
SR = 24000


def clean(s):
    return s.replace('*', '')


def tts(voice, speed, lines, adir, lang='en-us'):
    """Speak each line (cached by voice|speed|text), join with short pauses. Returns (vo, meta)."""
    from kokoro_onnx import Kokoro, EspeakConfig
    import espeakng_loader
    if voice.startswith('b'):
        lang = 'en-gb'
    cache = adir / 'cache'
    cache.mkdir(parents=True, exist_ok=True)
    k = None
    out, meta, t = [], [], 0.0
    for i, line in enumerate(lines):
        key = hashlib.sha1(f'{voice}|{speed}|{lang}|{line}'.encode()).hexdigest()[:16]
        f = cache / f'{key}.wav'
        if not f.exists():
            if k is None:
                esp = EspeakConfig(lib_path=espeakng_loader.get_library_path(), data_path=espeakng_loader.get_data_path())
                k = Kokoro(str(REPO / 'kit/models/kokoro-v1.0.onnx'), str(REPO / 'kit/models/voices-v1.0.bin'), espeak_config=esp)
            a, sr = k.create(line, voice=voice, speed=speed, lang=lang)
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
    """Word-level timings, clamped to each line's span. Writes asr-diff.txt (script vs what the recogniser heard)."""
    import words as W
    key = hashlib.sha1((adir / 'vo.wav').read_bytes()).hexdigest()[:16]
    f = adir / f'words-{key}.json'
    if not f.exists():
        for old in adir.glob('words-*.json'):
            old.unlink()
        f.write_text(json.dumps(W.timings(str(adir / 'vo.wav'), ' '.join(lines))))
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
