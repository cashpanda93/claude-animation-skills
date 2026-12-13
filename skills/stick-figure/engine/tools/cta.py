# Times the call-to-action ending that closes every reel. Run from a reel folder after align.py (make.sh does it).
# Reads cta.json and audio/cta.wav (the spoken line, recorded separately from the story so the story timing never changes),
# places the line just after the story voice, and writes audio/cta.json (for audio.py) and web/cta_data.js (for main.js).
import json, os, re, sys, numpy as np, soundfile as sf
GAP = 0.6       # air between the last story word and the call to action
KEYS = ['like', 'comment', 'share', 'subscribe|follow']   # the last one is 'follow' on Facebook pages, 'subscribe' on YouTube
cfg = json.load(open('cta.json'))
line = cfg['line']
low = line.lower()
missing = [k for k in KEYS if not re.search(r'\b(' + k + ')', low)]
if missing: sys.exit(f'cta.json: the line must say like, comment, share and subscribe (missing: {", ".join(missing)})')
if not os.path.exists('audio/cta.wav'): sys.exit('audio/cta.wav is missing: make.sh records it, or put your own take there')
a, sr = sf.read('audio/cta.wav')
if a.ndim > 1: a = a.mean(1)
idx = np.where(np.abs(a) > .01)[0]                      # trim silence at both ends
a = a[max(0, idx[0] - int(.02 * sr)): idx[-1] + int(.08 * sr)]
sf.write('audio/cta.wav', a, sr)
vo, vsr = sf.read('audio/vo.wav')
start = round(len(vo) / vsr + GAP, 3); dur = round(len(a) / sr, 3)
# word times: from the word-timing model when it is installed, else spread over the take by letters spoken
toks = line.split(); w8 = [len(re.sub(r'[^\w]', '', t)) + 1.5 for t in toks]; tot = sum(w8)
rel, acc = [], 0.0
for w in w8: rel.append(dur * acc / tot); acc += w
try:
    import glob, difflib, sherpa_onnx
    KIT = os.path.realpath(os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', '..', '..', '..', 'kit'))
    d = glob.glob(os.path.join(KIT, 'models', 'sherpa-onnx-nemo-parakeet*'))[0]
    rec = sherpa_onnx.OfflineRecognizer.from_transducer(encoder=f'{d}/encoder.int8.onnx', decoder=f'{d}/decoder.int8.onnx',
        joiner=f'{d}/joiner.int8.onnx', tokens=f'{d}/tokens.txt', model_type='nemo_transducer')
    a16 = np.interp(np.linspace(0, len(a) - 1, int(len(a) * 16000 / sr)), np.arange(len(a)), a).astype(np.float32)
    st = rec.create_stream(); st.accept_waveform(16000, a16); rec.decode_stream(st); r = st.result
    asr = []
    for tok, ts in zip(r.tokens, r.timestamps):
        if tok.startswith(' ') or tok.startswith('\u2581') or not asr: asr.append([tok.strip(' \u2581'), ts])
        else: asr[-1][0] += tok
    norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
    sm = difflib.SequenceMatcher(a=[norm(t) for t in toks], b=[norm(w) for w, _ in asr], autojunk=False)
    for b in sm.get_matching_blocks():
        for k in range(b.size): rel[b.a + k] = asr[b.b + k][1]
    for i in range(1, len(rel)): rel[i] = max(rel[i], rel[i - 1] + .05)
    print('call to action: word times from the word-timing model')
except Exception as e:
    print('call to action: word times estimated from the text (' + type(e).__name__ + ')')
words = []
for i, t in enumerate(toks):
    e = rel[i + 1] if i + 1 < len(toks) else dur
    words.append({'w': t, 's': round(start + rel[i], 3), 'e': round(start + min(e, rel[i] + 1.2), 3), 'line': 999})
times = {}
for k in KEYS:
    w = next(w for w in words if re.match(r'(' + k + ')', w['w'].lower()))
    times[re.match(r'(' + k + ')', w['w'].lower()).group(1)] = w['s']
data = {'start': start, 'dur': dur, 'end': round(start + dur, 3), 'times': times, 'words': words,
        'title': cfg.get('title', ''), 'tagline': cfg.get('tagline', '')}
json.dump(data, open('audio/cta.json', 'w'), indent=1)
open('web/cta_data.js', 'w').write('window.CTA=' + json.dumps(data) + ';')
print('call to action', start, '->', data['end'], ' '.join(f'{k}@{v:.2f}' for k, v in times.items()))
