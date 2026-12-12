# Deep Space Daily: feedback loop

Read this before writing each reel. After each reel: watch the QA sheet (`<slug>/qa.jpg`) and the automatic checks
(`<slug>/checks.txt`), score it, write what to change, and fold every lesson into **Standing rules** so the next
reel starts better than this one.

## Standing rules (apply to every new reel)

1. Target 58-62 s total runtime (make.py prints it); at this voice ~150-160 words. Script 140-160 words before the CTA; one idea; no line over ~12 words (no shot over 5 s; make.py flags it).
2. Line 0 is the hook and is on screen at frame 0 with its headline: no fade-in, no title card.
3. Every spoken number has an on-screen counter or scale object (`counter()`), timed with `at(line, 'word')`.
4. Headlines max 5 words, *gold* on the key word. Captions are word-by-word (automatic).
5. CTA: Like, Follow, Share, Comment + "tomorrow"; vary the wording; never "subscribe". The loop back to the opening frame is automatic.
6. Fact-check every number against a primary source; flag estimates in voice ("estimated", "may") and in the brief.
7. (from #1) Never rely on CSS flex `gap` (the renderer ignores it); headlines wrap their text in one inner div.
8. (from #1) Counters land within ~1.1 s so the final number is readable (engine caps it); keep counters clear of map labels.
9. (from #1) Hero visuals must fill the zone: main object >= 500 px wide; maps/galaxies scaled up, not tiny in the middle.
11. (from #2) When a chart/label set appears, clear or move the previous hero object; never stack info over a bright object.
12. (from #2) Avoid huge flat fills; keep the frame mostly dark space with glowing objects.
13. (from #3) Keep every bright visual inside y 520-1170 so nothing sits behind the captions (y 1210-1410).
14. (from #3) pop()/zoom() set scale; never pop a node that has its own base scale: nest a group (holder > pop > scaled).
15. (from #4) Hook line must be <= ~3.5 s spoken; years like "1977" are long to say, so budget for them.
10. (from #1) Run the pronunciation check (make.py prints it); spell names the way the voice should say them.

## Scorecard

| # | Reel | Hook | Pace | Visual sync | Readability | Sound | Notes → rules |
|---|---|---|---|---|---|---|---|
| 1 | Gaia black holes | 4/5 (curiosity gap, clear) | 4/5 (57.8 s, lines ≤3.7 s) | 4/5 (word-synced counters, reveal hit) | 3→4/5 (fixed broken headline/caption spacing after first render) | 3/5 (synth bed + hits; flat) | Visual zone often half-empty; add foreground parallax dust, camera shake and flash helpers; bigger hero objects |
| 2 | Glass-rain planet | 5/5 (visual + impossible claim) | 4/5 (59.6 s) | 4/5 (glitch hit, speedometer, bars) | 3→4/5 (light bars overlapped the star; flat blue limb) | 4/5 (shake + flash on hits) | Clear old hero before charts; no big flat fills |
| 3 | Falling into a black hole | 5/5 | 4/5 (58.6 s) | 4/5 (stretch, frozen-fade) | 3→4/5 (disk under captions; pop() reset a scaled suit) | 4/5 | Visual bounds y<=1170; nest before pop |

## Audio standard (from reel 2 A/B, owner feedback: "inconsistent, too loud and jarring")
- A1. One fixed palette for the whole series: sub (opening), whoosh, ping, swell (payoff/reveal), tick, pop (CTA), shimmer. Soft attacks, reverb tails. No boom, no glitch, no buzz (old names alias automatically).
- A2. Effects sit under the voice: loudest effect at least 6 dB below the voice peak, and ducked a further 40% while speaking. Bed about 20 dB under the voice, calm pad, no rhythmic pulse, nothing below 60 Hz.
- A3. At most one story effect every 3 s. Priority: opening and reveals, then word cues, then line whooshes.
- A4. Reveals use `["word", "reveal"]`: the bed dips to near silence for 0.75 s, then a swell blooms on the word. One or two per reel: the twist and the payoff.
- A5. Master: 3:1 voice compression, fixed gain to -14 LUFS, true peak at or below -1.5 dBTP. `audio-qa.txt` must not say FAILED.
- Measured on reel 2: opening jump over speech went from +8.4 dB to +2.6 dB at most; integrated from -16.0 to -14.2 LUFS.
