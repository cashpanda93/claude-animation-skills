# Series kit: one spec file per reel

This folder builds a whole series of 30 to 35 s stick-figure reels from a shared scene library. It made the 20-reel "MMA in 30 Seconds" series: each reel is a `script.json`, a `captions.json` and a `spec.json`; everything else is shared. Read `playbook/STANDARDS.md` first; this README says how to meet it with this kit.

## Files
| File | What it does |
|---|---|
| `scenes.js` | The scene library (below) and the cue system. New scenes go in before `// cage door swings open`. |
| `audio_gen.py` | Music bed, sound effects, ducking and the CTA chimes, from the `sfx` list in `spec.json`. |
| `new_reel.sh <slug>` | Scaffolds `reels/<slug>/` (web player, fonts). |
| `gen.sh <slug>` | Writes `web/shots.js` + `audio.py` from `spec.json`, then runs `lint.py`. |
| `lint.py <dir>` | Checks a spec before rendering: text too wide, word cues that don't exist, shots over 4 s, reel over 35.5 s. |
| `build.sh <slug>` | Full build: gen, voice (if missing), render, loudness master (-14 LUFS, true peak under -1 dBTP), QA numbers. |

## Making a reel (the order that worked)
1. **Facts first.** Search and verify every number, date and quote; note disputes. Write them into the fact-check table before the script.
2. **Script** (`script.json`, one line per beat): result-first hook, an open loop by about 4 s, 70 to 85 story words, a debate question, then the CTA ("Like, follow, share, and comment ... New reel tomorrow."). The whole reel lands at about 33 to 35 s.
3. **Captions** (`captions.json`): spoken form to display form ("two thousand five" -> "2005"). This rewrite happens **before** alignment, so any word cue in the spec must use the rewritten word.
4. **Voice and timings**, from `reels/<slug>`:
   ```
   K=../../kit; E=../../skills/stick-figure/engine
   echo '{"shots":[{"scene":"stat","lines":[["X",500,100,"#fff",0]],"at":0}],"sfx":[],"keys":{}}' > spec.json   # placeholder
   rm -rf audio/* && bash ../series/gen.sh <slug>
   $K/.venv/bin/python $E/tools/tts_kokoro.py am_michael 1.18
   ffmpeg -i audio/vo_kokoro.wav -af "silenceremove=stop_periods=-1:stop_duration=0.15:stop_threshold=-38dB:stop_silence=0.1,silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse" audio/vo.wav
   $K/.venv/bin/python $E/tools/align.py audio/vo.wav
   ```
   Print the line starts and every word time from `audio/words_new.json`; END is the last word end + 1.4 s. Trim the script now if END is over about 35 s.
5. **Spec** (`spec.json`): shots, `sfx`, highlighted `keys`. Plan a cut every 2 to 3 s and never over 4 s; split any line over 4 s with a closeup or stat on a mid-line word.
6. **Stills check**: `bash ../series/gen.sh <slug>` (lint must pass), then
   `node $E/tools/render.js stills 0.0,4.5,...` and tile them with ffmpeg. Look at every shot, the hook frame at full size, and the frames just before each cut.
7. **Build**: `bash ../series/build.sh <slug>` (about 2 minutes with the arena blur fix), then `python3 ../../kit/reel_qa.py <slug>.mp4 --channel <channel> --log` and the contact sheet.

## Cues
A number is seconds; `["w", word, nth, offset]` is a word (nth -1 = last); `["l", line, offset]` is a line start; `["e", offset]` is from the end. Label `at` values inside `labels`/`labelsIn` are plain seconds relative to the shot, not cues. A shot's `tr` is its transition **out** (`whip`, `punch`, `cut`); the CTA and the loop end use `cut`.

## The hook and loop pattern
Define `hook = dict(scene=..., poster=True, lines=[[text, colour], ...], sizes=[...], ys=[...])`, use `dict(hook, at=0, tr='punch')` first and `dict(hook, at=["e", -0.55], tr='cut', loopEnd=True)` last, so the final frame is the first frame.

## Scene library
Each one was added for a reel as that reel's new visual. All accept `title` and most `lines`/`after`; read the comment above each scene for its parameters.

| Scene | What it shows | First used |
|---|---|---|
| `hook`, `fight`, `brawl`, `closeup`, `versus`, `tape` | Cage, fighters trading or landing a hit, a closeup, tale of the tape | early reels |
| `stat`, `counter`, `clock`, `list`, `streak`, `gloves`, `timeline`, `route`, `homes` | Big text, counting numbers, stopwatch, list cards, streak count | early reels |
| `cta` | The like / follow / share / comment end card with "new reel tomorrow" | all |
| `lineup` | Height-chart wall with a scan line | Couture |
| `board` | Split-flap departures board | Serra |
| `door` | Vault door that opens on a cue | first women's fight |
| `skyline` | City under a padlock that shatters | UFC 205 |
| `journey` | Map with a travelling figure and camera follow | Ngannou |
| `odometer` | Rolling digit wheels | Jon Jones |
| `mic` | Hot mic, censor bars, BLEEP stamp, BOOs | UFC 100 |
| `wall` | Grid of result tiles that cracks and falls (`ts` scales tiles) | Nunes |
| `blueprint` | Self-drawing line art, red strike-outs, a sketch that builds solid | why the octagon |
| `scale` | Bar chart that zooms out as values grow | UFC + WWE |
| `merge` | Two emblems slam into one badge | UFC + WWE |

## Lessons from the MMA series (most were bugs found in stills or contact sheets)
- **Caption rewrites break cues**: "five" became "2005" and "seven" became "7", so `["w","five"]` failed. `lint.py` now catches this.
- **Text width**: debate lines like "GREATEST RIVALRY" at size 110 ran off both edges, and the fix needed 5 re-renders. Keep stat lines within `lint.py`'s max size.
- **First frame**: the hook poster must sit clear of the caption band (y about 1100 to 1250). Three reels (Nunes, Ngannou, UFC 100) had graphics under the first words.
- **Let a payoff land**: a strike or stamp must finish at least 0.3 s before the shot's cut (the octagon "FALL OUT" stamp was cut off).
- **Performance**: a canvas `filter` set while drawing many shapes blurs each one separately; paint to an offscreen canvas and blur once (`arena()`: 10 s to 0.3 s per frame).
- **Loudness**: `loudnorm` alone left true peaks up to +2.5 dBTP after AAC; `build.sh` now uses gain plus an oversampled limiter and corrects the gain from one measured encode.
- **Queue order**: a line-indexed build queue breaks if you insert above the running line; only append.
