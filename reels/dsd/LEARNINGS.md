# Deep Space Daily: feedback loop

Read this before writing each reel. After each reel: watch the QA sheet (`<slug>/qa.jpg`) and the automatic checks
(`<slug>/checks.txt`), score it, write what to change, and fold every lesson into **Standing rules** so the next
reel starts better than this one.

## Standing rules (apply to every new reel)

1. Script 140-160 words before the CTA; one idea; no line over ~12 words (no shot over 5 s; make.py flags it).
2. Line 0 is the hook and is on screen at frame 0 with its headline: no fade-in, no title card.
3. Every spoken number has an on-screen counter or scale object (`counter()`), timed with `at(line, 'word')`.
4. Headlines max 5 words, *gold* on the key word. Captions are word-by-word (automatic).
5. CTA: Like, Follow, Share, Comment + "tomorrow"; vary the wording; never "subscribe". The loop back to the opening frame is automatic.
6. Fact-check every number against a primary source; flag estimates in voice ("estimated", "may") and in the brief.
7. (from #1) Never rely on CSS flex `gap` (the renderer ignores it); headlines wrap their text in one inner div.
8. (from #1) Counters land within ~1.1 s so the final number is readable (engine caps it); keep counters clear of map labels.
9. (from #1) Hero visuals must fill the zone: main object >= 500 px wide; maps/galaxies scaled up, not tiny in the middle.
10. (from #1) Run the pronunciation check (make.py prints it); spell names the way the voice should say them.

## Scorecard

| # | Reel | Hook | Pace | Visual sync | Readability | Sound | Notes → rules |
|---|---|---|---|---|---|---|---|
| 1 | Gaia black holes | 4/5 (curiosity gap, clear) | 4/5 (57.8 s, lines ≤3.7 s) | 4/5 (word-synced counters, reveal hit) | 3→4/5 (fixed broken headline/caption spacing after first render) | 3/5 (synth bed + hits; flat) | Visual zone often half-empty; add foreground parallax dust, camera shake and flash helpers; bigger hero objects |
