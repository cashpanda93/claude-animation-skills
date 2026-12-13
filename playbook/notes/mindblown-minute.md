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

## 2026-12-13 batch 03, #9 lightning-hotter-than-sun (47.9 s, 130 words)
- Tried: a split poster (storm panel with a glowing bolt tagged 50,000°F beside a space panel with the Sun tagged 10,000°F, a gold 5x badge on the seam); a Sun thermometer counting to ~10,000; five "10k" blocks stacking beside a thermometer for 50,000; a stopwatch that barely moves while the thermometer jumps; a storm cloud filling with charges and a ~100 MILLION VOLTS pill; a stepped bolt with current chevrons; a magnifier where air particles jiggle and turn orange; shock rings around a channel; a BOOM burst and a house; a stopwatch counting 1 to 5; a 1-mile ruler to a house; a sand cutaway revealing a fulgurite. Sources: NWS "Lightning temperature" and "Thunder", NWS Melbourne, NASA Sun facts, NOAA NSSL Lightning FAQ.
- Accuracy: NSSL gives a range (about 18,000 up to 60,000 °F) while NWS says 50,000 °F, so the script says "as much as fifty thousand". The 100 million volts is the leader's potential (NWS Melbourne), shown on screen only, not called "charge".
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 3.7 s, no warnings. The shimmer on "surface" (about 2.5 s) was dropped next to the opening sub; the pop, thunder swell and fulgurite reveal played.
- Lessons: the default stills catch most props before they animate in. A late-in-line stills pass (each line at about 90%) found the overlapping charge dots and the BOOM text spilling past its burst before the full build. Changing a headline after a stills run needs a new make run (heads are cached in spec.json).
- Next: don't put the first accent cue in the hook line; the opening sub claims that window.

## 2026-12-13 batch 03, #10 venus-day-longer-than-year (44.1 s, 123 words)
- Tried: a poster with a big cloud-banded Venus, a slow spin arrow and DAY 243 > YEAR 225 calendar cards; a snail beside a slowly turning planet with a surface dot; a spin counter to 243; an orbit around the Sun counting to 225; a year-vs-day race (both bars on one 243-day scale, the year bar stops at 225 with a flag); Earth and Venus with opposite spin arrows; a horizon with W and E badges where the Sun comes up on the west side; Earth vs Venus at ~95% width; a warning sign; a 900°F thermometer; a lead bar (Pb) slumping into a puddle; a cloud layer trapping red heat dots; dripping sulfuric-acid clouds. Source: NASA Science, Venus facts.
- Accuracy: NASA's page says "sunrise to sunset would take 117 Earth days" while other sources give about 117 days from one sunrise to the next, so the 117 figure was left out.
- QA: -14.0 LUFS, -1.5 dBTP, -8.9 dB, longest line 3.7 s, no warnings. All four story cues played (tick, ping, shimmer, pop).
- Lessons: a race between two bars only reads right when both share one scale. The first version filled the 225-day bar to the full width and looked longer than the 243-day bar. A planet scaled past its panel spilled into the caption band; clip big props to the panel.
- Next: at 44 s this is near the bottom of the range; one more fact line (for example the acid clouds sitting high above the surface) would give the end a breath.

## 2026-12-13 batch 03, #11 sharks-older-than-trees (50.9 s, 128 words)
- Tried: a poster with a cartoon shark in a teal ancient sea under a bare shore of tiny ground plants and a dark timeline strip (SHARKS 450M flag ahead of TREES 385M), Spark gasping; a magnifier over a rock layer with denticle scales popping in; an Archaeopteris-style layered tree growing to a 385M pill; a 460-360M timeline with a gold bracket that stretches to ~60M YEARS; a bare coast with a passing fin and a NO FORESTS stamp; a magnifier over fine print ("what counts as a shark?"); scales filling a dashed shark outline next to SCALES / NO SKELETON pills; a cartilage spine that falls apart leaving teeth; a modern shark with a faint dinosaur silhouette and a ~195M pill; the shark moving ahead of the tree on the timeline; fossil stumps and roots for New York (~386M); a sea/forest split question. Sources: Live Science "Are sharks really older than trees?" (John Maisey, AMNH; Cindy Looy, UC Berkeley), AMNH "Why Are Fossil Shark Skeletons So Rare?", Cardiff University 2019 (Cairo, NY forest).
- Accuracy: 450 - 385 is about 65 million years; the script says "roughly sixty" because tree-like plants appear a few million years before Archaeopteris. The claim is hedged in the script itself ("depends on what counts as a shark"; early evidence is mostly scales; modern sharks ~195M).
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 4.5 s, no warnings. All three story cues played (ping on "sixty", reveal on "forest", pop on "York").
- Lessons: the first draft's "Modern shark groups showed up much later..." line ran 5.3 s; at 14 words a line with a long number is too long, so it became 11 words. Flags on a timeline get covered by props placed at the same x; keep props above the flag pill. A prop drawn after restoring a rounded clip shows square corners on the poster; draw everything inside the panel clip.
- Next: the dinosaur silhouette in the modern-sharks shot is too faint to read; either make it a clear prop or drop it.

## 2026-12-13 batch 03, #12 wombats-poop-cubes (47.9 s, 128 words)
- Tried: a dusk-bush poster (chubby side-view wombat, a flat rock topped with a 3-2-1 stack of poop cubes, gold CUBES! badge, Spark gasping); a big oblique cube with a ruler (~1 INCH) and a FLAT SIDES tag; a 10x9 grid of cubes popping in with a live count; a winding gut with a NOT HERE stamp at the exit and the last stretch glowing (INSIDE: LAST 17%); a straight gut where wet blobs dry and darken as water drops rise; a magnifier on a gut cross-section; a ring with two hatched gold STIFF quarters and two springy pink STRETCHY quarters; the ring squeezing (big arrows on the stiff parts, small on the soft) as the lumen morphs from circle to rounded square with sparkles at the corners; squeeze waves pushing a blob that becomes a box, SOFT BLOB to cube; a bush scene with cubes on a rock and a log, a sniffing wombat and a MY SPOT! bubble; a split slope where a ball rolls off but cubes stay; a cube on a podium with a medal and IG NOBEL PRIZE / PHYSICS 2019 pills; floating poop-coloured shapes around Spark for the question. Sources: Yang et al., Soft Matter 2021 (Georgia Tech), RSC news 2021, Smithsonian Magazine 2021, PBS NOVA, Improbable Research (2019 Ig Nobel winners).
- Accuracy: the corners sit in the middle of each quarter, not at the junctions (the paper's model: two corners in the stiff regions, two softer ones in the soft regions), so the morph puts the square's corners at the region centres. "For days" follows the 40-80 h retention time; the stacking/not-rolling purpose is hedged with "may". Contraction counts (Smithsonian 40,000 vs paper ~100,000) disagree, so no number is used. The wombat intestine length (paper 6-9 m, press 10 m) was cut for length.
- QA: -14.0 LUFS, -1.7 dBTP, -8.9 dB, longest line 4.5 s, no warnings. All four story cues played (ping on "eighty", pop on "corners", tick on "rocks", reveal swell on "physics").
- Lessons: g.check and g.cross take a scale (about 1), not a pixel size; 40 drew a full-frame tick. A label that fades out while another pops at the same spot overlaps mid-fade; give each its own spot. A superellipse (n from 2 to ~7.5) is an easy circle-to-square morph for cross-sections.
- Next: the wombat's tail is cut by the panel edge on the poster; shift the hero 20 px right or flip it so the whole animal reads.

## 2026-12-13 batch 03, #13 more-trees-than-stars (49.5 s, 126 words)
- Tried: a night poster (Milky Way band over a hill packed with pine and round trees, gold TREES WIN! badge, Spark gasping); a globe whose land fills with tiny trees while a comma counter runs to 3,040,000,000,000; a 4x3 grid of forest plots ticking off; a satellite scanning a grid over the globe; a particle spiral galaxy with a 100 TO 400 BILLION pill; a magnifier drifting over a star field with question marks and an ESTIMATE stamp; trees vs stars bars on one scale with a >7x badge; a faceless silhouette under an arch of trees (400+ EACH, 2015); OLD GUESS vs NEW COUNT cards with cross and tick; a meadow where trees turn into stumps; THEN vs NOW tree grids with half becoming stumps; a zoom-out from the Milky Way to a field of galaxies (10²²+ STARS, STARS WIN!); a tree vs a star question. Sources: Crowther et al., Nature 2015 (via Smithsonian ForestGEO), Yale News 2015, NASA Goddard (Blueshift), Smithsonian NASM, ESA.
- Accuracy: the star count is given as the sources' 100-400 billion range and called a rough estimate; ">7 to 1" uses the high end (3.04T / 400B = 7.6). The 422-per-person figure is tied to 2015 ("over four hundred"). 46% is said as "almost half". The universe figure (10^22-10^24) is on screen only, as ESA's rough number.
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 4.0 s, no warnings. All four story cues played (ping on "trillion", pop on "seven", tick on "fifteen", reveal swell on "universe").
- Lessons: a label pinned above a growing bar should ride the bar top, not a fixed y; a prop on the bar hid under the fixed label. Draw a person after the props around them, or the props cover the head. A long "next" string runs off the end card; keep it to about five words. A small late_stills script (each line at 92%) caught all three overlaps before the full build.
- Next: the plots grid and the satellite shot both use small props; push the satellite bigger so it reads on a phone.

## 2026-12-13 batch 03, #14 your-body-glows (49.1 s, 128 words)
- Tried: a dark poster with a faceless head-and-shoulders bust whose glow map is brightest on the cheeks (gold YOU GLOW! badge, crossed-out eye with TOO FAINT, Spark gasping); a lamp switching off over five silhouettes (2009, JAPAN, LIGHTS OFF); a cooled science camera on a tripod catching photons one at a time with a live count and a -120°C pill; a monitor where the bust builds up during a 20 MIN SHOT; a meter column with an EYES threshold line, a sliver of BODY GLOW and a 1,000× badge; HEAT CAMERA vs GLOW CAMERA busts with a NOT HEAT stamp and HOT/DIM rings on the neck; an apple feeding a mitochondrion that throws off free radicals (ball plus one lone orbiting electron, LIKELY tag); a radical hitting a fat chain that lights up and sends out a photon squiggle; cheeks arrow on a big bust; one daily-glow chart reused over two lines (DIMMEST at 10 AM, then the curve to a PEAK ~4 PM dot, a clock and ~2× MORNING, dashed tail after); five silhouettes under a magnifier (ONLY 5 MEN); ALIVE vs AFTER mouse cards with a KEPT WARM thermometer. Sources: Kobayashi, Kikuchi & Okamura, PLoS ONE 2009 (PMC2707605); National Geographic; Salari et al., J. Phys. Chem. Lett. 2025 via University of Calgary News and ScienceAlert.
- Accuracy: the mechanism is hedged as "the likely source" (the paper proposes it and doesn't measure it). "Not body heat" follows NatGeo: infrared imaging showed some of the hottest areas gave off few photons. The study size is said out loud ("only five men"). The chart is a sketch: only "dimmest at 10 AM, peak at 4 PM, about double" comes from the paper, and it has no y numbers. The mouse line says only that the glow dimmed after death (the mice were kept warm). Nothing is said about people glowing after death.
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 4.3 s, no warnings. All five story cues played (ping on "particles", pop on "thousand", shimmer on "cheeks", tick on "four", reveal swell on "mice").
- Lessons: two lines first ran 5.0 s and 4.9 s ("Japanese scientists...", "But in 2025, living mice..."); cut one word or two and the line comes in under 4.5. A card that waits for a keyword stays empty at the line start, and qa.jpg shows it; pop the main prop in at the line start and save the keyword for the sound and the label. A glow drawn as clipped radial gradients plus twinkling dots reads as "faint light" without looking like fire.
- Next: the free-radical and fat-chain shots are abstract; a bigger labelled cell outline around the mitochondrion would help a phone viewer.
