# mindblown-minute: reel retros and lessons

Newest at the bottom. Format: playbook/README.md. Style: bright blue "sparks" background, code-drawn cartoon props, Spark the lightbulb, Kokoro af_bella voice, soft sound palette.

## 2026-12-13 batch 02, reels #2 to #7 (built in one pass)
Shared process: script about 125 to 134 words, 16 to 17 lines, one new illustrated scene per line; stills contact sheet before every full build; finals in reel-studio/batch-02. Every reel came out at -14.0 LUFS, true peak -1.5 to -1.7 dBTP, loudest effect -8.9 dB below the voice, and no check warnings. The engine adds a soft whoosh on most line changes (sound.py level .22); the scene files only add tick, ping, pop and one reveal.

### #2 why-your-stomach-growls (47.0 s, 130 words)
- Tried: a gut tube with travelling squeeze waves, a cute J-shaped stomach, a clock for the cleanup-wave cycle, a broom sweeping leftovers, and a close-up card for the small intestine.
- QA: clean; longest line 3.1 s.
- Lessons: the tube first ran past x 955. Shrink the path and radius, and plan wide props against the 100 to 955 safe band. ASR heard "muscly" as "muskly"; "muscular" fixed it.
- Next: give the opening shot more motion in the first second (the growl waves start slowly).

### #3 hearts-daily-workout (46.9 s, 131 words)
- Tried: beating heart with ECG, fist-size comparison, jugs and bathtubs for 2,000 gallons, a branching vessel tree reaching 60,000 miles, an Earth wrap, and an age bar for 2.5 billion beats.
- QA: clean; longest line 3.9 s.
- Lessons: number-heavy headlines like "100,000 beats a day" wrap badly at 98 px. Keep number headlines to 2 or 3 short tokens. A recursive tree needs each level's progress offset (p minus 1/depth), or the children never draw.
- Next: the bathtub count is an estimate ("dozens"). Show a range on screen rather than one number.

### #4 bananas-are-berries (48.3 s, 125 words)
- Tried: a flower to ovary to fruit story, a checklist badge for the berry test, a banana slice with the skin labelled, strawberry seeds as tiny fruits, and a velvet-rope "berry club".
- QA: clean; longest line 3.9 s.
- Lessons: an out_back scale of 0 crashes cairo (non-invertible matrix). Wrap g.at in a helper that clamps the scale to at least 0.002. That helper is now in every scene of this batch.
- Next: the botany words (ovary, swollen base) go by fast. Hold the labelled diagram a beat longer.

### #5 why-we-get-goosebumps (48.4 s, 134 words)
- Tried: a skin magnifier, a cross-section where the hair muscle tightens and the hair stands, a puffed cat facing a dog, headphones for music chills, and now-versus-later mice cards for the 2020 stem-cell finding.
- QA: clean; longest line 4.1 s.
- Lessons: keep a magnifier handle pointing away from the mascot and the second prop. The first version crossed the cat.
- Next: at 134 words the script is at the top of the range. Trim one line so the reveal shot gets a breath.

### #6 why-you-cant-tickle-yourself (47.1 s, 130 words)
- Tried: a brain with faces, a side view with the cerebellum glowing, a predicted-versus-felt match, a feather for someone else's touch, the handle-and-robot experiment with a stopwatch and offset waves for the delay, and SELF versus OTHER brain-scan cards.
- QA: clean; longest line 3.6 s.
- Lessons: the stills caught a small poster brain, card labels on top of the drawings, and a hand off the left edge. One stills pass before the full build saved a re-render.
- Next: the poster's hand wrist touches the caption band. Lift the hero art by about 40 px.

### #7 old-windows-not-melting (50.2 s, 133 words)
- Tried: a stained-glass arched window with a MYTH stamp, a side cross-section of the pane (thin top, thick bottom), solid/glass/liquid atom boxes, a lock for "locked in place", a mid-line beat on "billions" (the thermometer gives way to an hourglass and BILLIONS OF YEARS), an ancient flask with pyramids, a blowpipe cylinder, the cylinder sliced and flattened, and the pane rotated thick edge down.
- QA: clean; longest line 4.4 s, covered by the I.at('billions') beat.
- Lessons: g.text draws at the baseline. To centre a word in a box, set y to about 0.36 x the font size.
- Next: the shot of the pane turning to "thick edge down" starts upside down for most of the line. Start the turn earlier, at "builders".

Promote: a scale-clamped `sat()` wrapper for g.at (any scene that pops props in with out_back); baseline-centred stamp text.
Audience numbers: not posted yet.

## 2026-12-13 batch 03, #8 sound-faster-underwater (51.3 s, 134 words)
- Tried: an air-over-sea split poster with slow rings above and fast rings plus a whale below and a gold 4x badge; speedometer cards (1,100 vs 4,900 ft/s); a mile ruler crossed in about a second; a water-vs-air seesaw for "denser"; a DENSITY vs STIFFNESS tug of war; squishy air particles under a piston vs a packed row that passes a push fast; a steel rail with a 15x+ card; two-ear timing and an underwater "same time" head (faceless); question marks all around; a deep sound-channel wave. Sources: NOAA Ocean Service, DOSITS, OpenStax University Physics (Table 17.1), Indiana Public Media.
- Accuracy: the common "molecules are closer together" explanation is avoided; the script says density slows sound but stiffness speeds it up (OpenStax). Ear timing is hedged as "partly".
- QA: -14.0 LUFS, -1.7 dBTP, -8.9 dB, longest line 4.0 s, no warnings. The ping on "underwater" (2.5 s) and the reveal on "everywhere" were dropped by the mixer near other cues. "heavier" was missed by ASR, so the script says "denser".
- Lessons: sound rings scaled wider than the panel spilled into the right button column; clip ring groups to their panel. Draft at about 125 words: the first draft was 136.
- Next: the tug-of-war and seesaw props are small; build comparison props at 1.3x and test one still first.
