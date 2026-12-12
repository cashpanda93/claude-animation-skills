# forgotten-history: reel retros and lessons

Newest at the bottom. Format: playbook/README.md.

## Channel brief (owner, 2026-12-12; overrides STANDARDS where they differ)
- Facebook. Length set per topic: 60 to 90 s for one moment, 2 to 3 min for a bigger story. A new visual every 3 to 5 s, never a static frame.
- Deliverables per topic: 3 hooks (question, bold claim, result-first), script with an open loop every ~15 s and an evidence beat, MYTH/RECORD on screen, shot list, generation prompts, fact-check list, Facebook caption plus pinned source comment, first-frame check.
- Call to action: LIKE, FOLLOW, SHARE, COMMENT plus "come back tomorrow", 4 to 5 s, wording varied every reel, never "subscribe". Then loop visually back to the opening frame.
- Captions word by word, key words in gold, lower-middle, out of the bottom 20% and the button column. Hook text on frame 1, max 6 words. Counters for years, distances and tolls; maps with drawn routes.
- Look: cinematic painterly, warm gold and deep brown, one accent colour per story, atmosphere in every scene (dust, smoke, embers, god rays), silhouettes instead of faces. No flat vector or cartoon look.
- Style split (owner, 2026-12-12): alternate reels. Odd topics (1, 3, 5, ...) in painterly scenes drawn in code; even topics (2, 4, 6, ...) in the stick-figure style of the Library of Alexandria launch reel (the brief's "no cartoon look" doesn't apply to those). Name the style in each retro and compare audience numbers between the two styles: that is an A/B test, and the numbers decide whether the split changes.

## 2026-12-12 library-of-alexandria (long, 133.1 s)
- Measured: 17 cuts, average shot 7.39 s, longest 25.5 s (scene detection misses cuts between look-alike library shots, so real shots are somewhat shorter), -14.8 LUFS, peak -1.2 dBTP. Flags: first visual change (5.4 s), average shot length.
- Scorecard: hook 3, pacing 2, visuals 3, captions 4, sound 3, story 4, ending 4 = 23/35
  - Pacing 2: shots run 5 to 8 s with only slow camera drift; the decline section (76 to 97 s) is long stretches of a dimming hall.
- Better than last time: first reel of the channel. Stick-figure engine with the ElevenLabs narrator; MYTH and RECORD tags make the debunk readable; spoken and on-screen call to action.
- Still weak: too long for the format (2:13 at the owner's script length); pacing; scholars are generic and the decline section repeats one set.
- Change for the next reel: script at 60 s or less (140 to 160 words) and plan one new visual every 3 to 4 s before building, with the shot list checked against the word times.
- Promote: none yet (the pacing rule already in STANDARDS came from the UFC plan).
- Technical lessons (stick-figure engine):
  - `mix()` in env.js only takes hex colours; feeding it its own rgb() output gives NaN and a black fill. Mix from hex constants.
  - `drawLantern` takes a normal scale (about 1 to 2), not a tiny one.
  - Render stills at 6 to 20 timestamps and tile them into one contact sheet before the full build: it caught a black background, an empty fire scene and characters in the caption band in one look.
- Audience numbers: not posted yet.
