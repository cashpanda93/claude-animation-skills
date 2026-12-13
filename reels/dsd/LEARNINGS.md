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
| 4 | Voyager 1 | 4/5 (hook 5.4 s → shortened) | 4/5 (60.2 s) | 4/5 | 4/5 | 4/5 after remix | Budget spoken years in the hook |
| 5 | Venus backwards day (first on the cinematic standard) | 5/5 (poster frame: rays + flare + 124 px hook) | 4/5 (60.9 s) | 5/5 (lens/whip/collapse, freeze on "backwards", black beats before "Radar" and "Honestly") | 3→4/5 (flat orange limb into safe zone; tiny bars/labels; colour shift on an already-orange shot) | 5/5 (whoosh on every transition, two reveal dips) | V7-V9 below |
| 6 | Saturn would float | 5/5 (Saturn afloat on a glowing ocean) | 4/5 (58.3 s) | 5/5 (11 transitions; tank where every other planet sinks; self-drawing moon orbits; gauge) | 3→4/5 (labels leaked into the CTA; line-up ran off-frame; counter over the gauge; props waiting in the headline zone) | 5/5 | V11-V13 below; engine now clears scene overlays at the CTA |
| 7 | If the Moon disappeared | 5/5 (Moon crumbling over a night ocean) | 4/5 (59.7 s, 160 words) | 5/5 (orbiting tidal bulge; Sun-vs-Moon bars; freeze on the wobble; laser bounce; true-scale 7 m pan with live counter) | 4/5 (labels at 40 px read small on a phone) | 5/5 | V14 below; honest "older vs newer models" card worked well for unsettled science |
| 8 | If the Sun vanished | 5/5 (Sun + light stream to Earth) | 4/5 (61.6 s) | 5/5 (light band + 8:20 clock; silent black "darkness"; merger; true race lanes; cutaway descent to vents) | 3→5/5 (cutaway and globe spilled into the bottom safe zone) | 5/5 (new `hush` cue) | V15-V16 |
| 9 | Neutron star teaspoon | 5/5 (spoon + pulsar beams poster) | 5/5 (61.0 s) | 5/5 (collapse to neutrons; Manhattan overlay; balance scale vs 8 billion; pulsar lighthouse; NICER timing) | 5/5 (clipPath zone held; render 7 min vs 29 with mask) | 5/5 | scenes must not reuse engine globals (`NS`) |
| 10 | Why astronauts float | 4→5/5 (station was missing from the poster: transform clobbered) | 5/5 (61.3 s) | 5/5 (gravity bars; cable-snap elevator; Newton's cannon; inverse-square curve; 16 sunrises) | 5/5 | 5/5 | V17 |
| 11 | Stars are old light | 5/5 (starlight beams over a hill) | 5/5 (60.4 s) | 5/5 (Polaris timeline; Andromeda; flicker-then-hold; parallax orbit; Gaia map; endless highway) | 3→5/5 (labels at 32-40 px and touching the button column; re-rendered) | 5/5 | V18 |
| 12 | Pale Blue Dot | 4→5/5 (first render's poster beam was thin; doubled beam and flare) | 5/5 (59.7 s) | 5/5 (60-frame mosaic; pixel grid; tape deck; sand grain at 500 m; Polaroid) | 4→5/5 (pixel grid and counter overlapped; re-laid) | 5/5 | — |
| 13 | Europa's ocean | 5/5 (cutaway moon beside Jupiter) | 5/5 (58.9 s) | 5/5 (depth bars; paper-clip flex; magnetic field lines; crater compare; 1 tub vs 2) | 5/5 (lint caught small bar labels before render) | 5/5 | — |
| 14 | Largest star (Stephenson 2-18) | 5/5 (giant limb engulfing Saturn) | 5/5 (59.0 s) | 5/5 (orbits swallowed; light-crossing time; brightness + colour gauges; bead vs 20 m ball) | 5/5 (lint fixed labels before render) | 4→5/5 (first render crashed on mood 'epic') | V20 |
| 15 | Sagittarius B2 alcohol cloud | 5/5 (spinning ethanol in nebula) | 5/5 (59.1 s) | 5/5 (radio barcode match; sugar molecules; ice-grain kitchens; coin → 4 km cloud) | 5/5 | 5/5 | V20 |
| 16 | Neptune found by math | 5/5 (Neptune beside the equations that found it) | 5/5 (59.6 s) | 5/5 (Uranus ahead/behind; Le Verrier's page; within 1°; Galileo's 1612 sketch; one lap 1846→2011) | 5/5 | 5/5 | V19 |
| 17 | Light-year scale | 5/5 (light ring circling Earth) | 4/5 (61.3 s) | 5/5 (8:20 beam; year-long run; trillion-km bar; Io eclipses; grapefruit Sun → 4,000 km) | 5/5 | 5/5 | — |
| 18 | More stars than sand | 5/5 (night beach under the Milky Way) | 5/5 (58.9 s) | 5/5 (count clock; grain held to the sky; deep field; 1 + 22 zeros; balance 1 grain : 1,000 stars) | 5/5 | 5/5 | — |
| 19 | 55 Cancri e diamond | 5/5 (lava world cut open to a crystal core) | 5/5 (59.8 s) | 5/5 (18-hour orbit; carbon crushed to diamond; gauge drop; diamond → rock; model vs measured split) | 5/5 | 5/5 | V21 |
| 20 | Betelgeuse someday | 5/5 (Orion over a ridge, ringed red shoulder) | 5/5 (57.4 s) | 5/5 (swallows Mars's orbit; onion-shell collapse; hush + black → supernova; daylight half Moon; marble vs house) | 4→5/5 (a scene label repeated the headline; removed) | 5/5 | V21 |

## Cinematic standard (owner's upgraded brief; engine support in shell.html)
- V1. Frame one is a movie poster: hero object + `rays()` + `flare()`, hook headline (line 0 `head`) max 6 words, shown at 124 px. No fade-in, no logo.
- V2. Every second moves: the engine pushes the whole stage 1.00→1.07 across the story; each shot adds its own move (zoom, drift, orbit, draw).
- V3. Depth on every shot: nebula wisps, accent nebula, three star layers and foreground dust are automatic. Add god rays or a flare to the hero light source.
- V4. Transitions tell the story: use `lensZoom`, `whip`, `collapse` (or a match cut) between ideas, not plain cuts. Every transition gets an automatic whoosh.
- V5. Pattern interrupt every 10-15 s: `interrupt('freeze'|'black'|'shift', t)`. Pair every `black` with a `["word","reveal"]` sound cue so the black beat is also silent. check.js prints the gaps and warns over 15 s.
- V6. Colour script: set `"accent"` in reel.json (one colour per story); it grows automatically toward the climax (`"climax"`: line index, default 4 lines before the end).
- V7. (from #5) No big flat fills, even for a planet surface: draw the limb with a gradient that fades to dark well above y 1180.
- V8. (from #5) Labels at least 40 px; chart bars at least 100 px tall.
- V9. (from #5) Don't use the accent colour shift on a shot already in the accent colour; put it on a contrasting shot.
- V11. (from #6) Lay out rows of objects with a computed width check: sum of diameters + gaps must fit 60-1020 px, including any later scale-up.
- V12. (from #6) Counters never overlap a chart: put the number above the chart (y ~620) or below it, never on top.
- V13. (from #6) Props that enter later start hidden (opacity 0) and never wait inside the headline zone (y < 520).
- V14. (from #7) Labels at least 48 px (pills) and card text at least 30 px; check the QA sheet at phone size. A true-scale pan with a live counter (`counter(..., {max: panDuration})`) is a great scale set piece: reuse it.
- V15. (from #8) The engine clips every scene to y 470-1190. Big shapes may extend past it; still fade fills toward the bottom so the hard edge isn't seen. Never use an SVG mask over a full scene: it made rendering 5x slower.
- V16. (from #8) For a darkness beat, use `["word","hush"]` (bed drops on the word and stays down) with `interrupt('black', at(word)-.05, .9)`.
- V17. (from #10) A prop builder (station, probe, galaxy) must return a plain wrapper `<g>` with no transform attribute; put its translate/scale/rotate on an inner group. Any GSAP x/y/scale/rotation on a group that has a `transform` attribute throws the prop to the origin, so it silently vanishes from the shot (reel 10: the station was missing from the poster frame). Check frame 1 of qa.jpg for the hero prop.
- V18. (from #11) `check.js` now lints every prep: scene text under 44 px or reaching into the button column (x > 955) for 1.5 s or more is listed under LAYOUT WARNINGS. Fix every warning before rendering (reel 11 had to be re-rendered for this).
- V19. (from #16) Engine globals a scene must not redeclare include `INK`, `PURPLE`, `GOLD`, `ACCENT`, `NS`, `S`, `E`, `H`. `draw()` works only on a single path/line/ellipse, never a `<g>`; fade groups instead.
- V20. (from #14) `mood` must be one the music engine knows: dark, awe or tense. 'epic' crashed the render at the music step after prep had passed (prep skips music). Check it when writing reel.json.
- V21. (from #19-20) Never repeat the headline as a scene label; labels add a number or a name the headline lacks. And keep a freeze/shift from straddling a transition (freeze ≈ word time, ≤ .5 s, ending before the next line's start), or the interrupt is spent on the cut.
- V10. Prompts in brief.md carry the style lock and the hard bans automatically; write each one like a director: subject, lens, light, motion.

## Audio standard (from reel 2 A/B, owner feedback: "inconsistent, too loud and jarring")
- A1. One fixed palette for the whole series: sub (opening), whoosh, ping, swell (payoff/reveal), tick, pop (CTA), shimmer. Soft attacks, reverb tails. No boom, no glitch, no buzz (old names alias automatically).
- A2. Effects sit under the voice: loudest effect at least 6 dB below the voice peak, and ducked a further 40% while speaking. Bed about 20 dB under the voice, calm pad, no rhythmic pulse, nothing below 60 Hz.
- A3. At most one story effect every 3 s. Priority: opening and reveals, then word cues, then line whooshes.
- A4. Reveals use `["word", "reveal"]`: the bed dips to near silence for 0.75 s, then a swell blooms on the word. One or two per reel: the twist and the payoff.
- A5. Master: 3:1 voice compression, fixed gain to -14 LUFS, true peak at or below -1.5 dBTP. `audio-qa.txt` must not say FAILED.
- Measured on reel 2: opening jump over speech went from +8.4 dB to +2.6 dB at most; integrated from -16.0 to -14.2 LUFS.
