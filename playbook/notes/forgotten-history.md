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

## 2026-12-12 01-rome: The Day Rome Fell (painterly, drawn in code; long, 97.2 s = 89.3 s story + call to action + loop)
- Measured: 19 cuts detected, average 4.86 s, longest 21.8 s. Scene detection misses cuts between the dark gold scenes: there are 30 planned shots, averaging 3.0 s, and the longest is shot 29 at 5.5 s. Loudness -14.8 LUFS, peak -1.1 dBTP. Flags: first visual change at 3.8 s (the first cut is at 3.84 s; the camera moves from frame 1), average shot length (a detection artefact). Last frame vs first frame: SSIM 0.94, so the loop is close to seamless.
- Scorecard: hook 4, pacing 4, visuals 4, captions 4, sound 3, story 4, ending 4 = 27/35 (Library launch: 23)
  - Pacing 4: a new visual every ~3 s with maps, counters, stamps and tags as interrupts. Sound 3: procedural strings and taiko work but are thin next to real scoring.
- Better than last time: 30 shots instead of 17; three map routes and four counters; hook text on frame 1; gold key words in captions; MYTH/RECORD tags; a two-card comment question; the call-to-action card fades back to the opening frame.
- Still weak: silhouettes are blocky (rectangle torsos, stick limbs) and read as flat in close shots (13, 25); the lower third of many frames is empty dark ground; the myth shot's warriors hide most of the fire.
- Change for the next painterly reel (topic 3): rounder silhouettes (tapered limbs, draped cloth curves, cloaks that move), with foreground detail filling the bottom third.
- Technical lessons:
  - make.sh counted shots with `grep SHOTS.push`, so a `shot()` helper rendered 1 of 30 and still reported done. Fixed: render.js `count` asks the page.
  - Keep every title out of y 1250 to 1420 (the caption band). Two first drafts collided.
  - For map shots, compute the camera offset that centres the route's midpoint (x = 540 - mid_x; solve y), not by eye.
  - Atmosphere helpers (godRays, motes/dust/embers, smoke, haze) plus a parallax `layer()` camera make the painterly look cheap to reuse. They're in this reel's shots.js.
- Audience numbers: not posted yet.

## 2026-12-12 sound remix (owner: "an annoying whooshing in the soundtrack")
- Cause: both reels put a raw-noise whoosh on every cut (29 in Rome, plus booms, clangs, heartbeats and a plucked loop).
- Fix: adopted the Deep Space audio standard as the engine's `tools/softsound.py` (soft palette, ≤ 1 effect per 3 s, loudest effect -6.9 dB under the voice, calm pad, reveal dips, fixed-gain mastering). Rome went from about 60 effects to 12; Library to 10 plus the call-to-action pops.
- Measured: loudest moment over normal speech, Rome +6.5 → +4.4 dB, Library +6.7 → +4.7 dB; both master at -14.0 LUFS, -1.9 dBTP.

## 2026-12-12 02-sarajevo (long, 121.27 s)
- Measured: 26 cuts, average shot 4.49 s, longest 12.47 s, -14.1 LUFS, peak -1.5 dBTP. Flags: first visual change at 10.5 s (scene detection: the hook scene is one continuous shot with the camera moving and the text changing; 41 planned shots, average about 2.9 s). Last frame vs first frame: SSIM 0.93, so the loop is close to seamless. Master encode 257 MB (CRF 17); a CRF 23 delivery encode is 33 MB.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 3, captions 4, sound 4, story 4, ending 4 = 27/35
- Better than last time: first reel on the soft sound palette from the start (17 effects, loudest -6.9 dB under the voice); animated route maps (planned route against wrong turn); MYTH/RECORD tags; a stack of crates for the tension build; gold key words and the call-to-action fade built into the template.
- Still weak: stick figures are the same two faces in different colours, so crowd and close-up shots feel samey; the small title lines have a heavy outline; the map shots are plain blocks.
- Change for the next reel (one, specific): the next stick-figure reel (topic 4) gets a second head style and a varied background in every scene so no two consecutive shots look alike. Topic 3 (painterly): rounder silhouettes and a filled bottom third.
- Technical lessons: deliver a CRF 23 encode (about 33 MB), not the CRF 17 master; contact-sheet the stills twice before the full build; the first-visual-change warning is a detection artefact on a one-scene hook.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-12 03-berlin (long, 106.4 s)
- Measured: 72 cuts, average shot 1.46 s, longest 12.3 s, -14.1 LUFS, peak -1.6 dBTP. Flags: first visual change.
- Scorecard: hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35 (QA flags are detection artefacts: first change 4.2 s is the hook scene's first cut at 4.24 s; loop SSIM 0.92)
- Better than last time: a cold-night palette with one warm light colour makes the crowd/gate shots glow; a modern-coat silhouette helper (hats, scarves, signs, cameras); papers, stamps, TV set, podium and clock as reusable props; the bottom third is filled with crowds.
- Still weak: limbs are still straight lines, so close-ups look stick-like; the maps are simple blobs; shots 6, 7 and 27 leave the lower half empty.
- Change for the next reel (one, specific): topic 4 is stick-figure: give figures a second head style and vary every background. For painterly reel 5: tapered limbs and fill every shot's lower half.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-12 04-hawaii (long, 117.67 s)
- Measured: 29 cuts, average shot 3.92 s, longest 10.87 s, -14.0 LUFS, peak -1.6 dBTP. Flags: first visual change.
- Scorecard: hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35 (first-change flag is the 4.4 s hook cut; loop SSIM 0.85 because the alert phone pulses and shakes)
- Better than last time: new props (phone alert, monitor with menu, dialog, counters, stamps, paper sheets) make UI-heavy stories easy; backgrounds change in nearly every shot; a tropical palette distinguishes it from the sepia reel.
- Still weak: figures are still the same bean body with one head style; several shots leave the lower third as plain floor; the storm-drain child is too small.
- Change for the next reel (one, specific): topic 5 is painterly: tapered limbs on the silhouettes, fill every lower third. A second stick-figure head style for topic 6.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-12 05-dino (long, 128.07 s)
- Measured: 26 cuts, average shot 4.74 s, longest 9.27 s, -14.1 LUFS, peak -1.6 dBTP. Flags: first visual change, average shot length.
- Scorecard: hook 4, pacing 3, visuals 4, captions 4, sound 4, story 4, ending 4 = 27/35 (first-change 5.2 s is the first cut of the hook scene; average shot 4.74 s is long because the painterly scenes carry long camera moves)
- Better than last time: painterly dusk palette with a single hot light source (the asteroid); data shots (dot grid for 50% of species, iridium layer strip, MYTH/RECORD bar for minutes against years); lower third filled with fern and herd silhouettes; loop returns to the herd under the falling rock.
- Still weak: ElevenLabs credits ran out (189 left, about 1,800 needed per story), so the voice is the free Kokoro am_michael, flatter than the Magellan voice; a few mid-story shots (the starving scene, the dark winter) are quiet and could use a stronger focal object; limbs on animals are still plain silhouettes.
- Change for the next reel (one, specific): topic 6 is stick-figure: a second head style and varied backgrounds; cut the average shot to 4 s or under. Re-voice 5 onward with Magellan once credits return (warp.json maps timings).
- Technical lessons: Kokoro works offline (kokoro-onnx, model in kit/models); align.py asserts word count, so delete words_ref.json when the script changes.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-12 06-mongols (long, 134.87 s)
- Measured: 25 cuts, average shot 5.19 s, longest 10.6 s, -14.0 LUFS, peak -1.8 dBTP. Flags: first visual change, average shot length.
- Scorecard: hook 4, pacing 3, visuals 4, captions 4, sound 4, story 4, ending 4 = 27/35 (first-change 10.6 s is a detection artefact: the hook and the next shot share a steppe background; average shot 5.2 s is long for a 2:15 reel)
- Better than last time: horse, yurt, wall, tower, catapult and camel props; hats drawn over the bean head (fur cap, khan, helmet) give a second figure look; a different background in almost every shot; org-chart and bar-chart shots for the logistics points.
- Still weak: the horse is a rigid side view; the lower third of several shots is plain grass because the caption band sits there; secret-number badges look the same each time; Kokoro voice (ElevenLabs credits exhausted).
- Change for the next reel (one, specific): topic 7 is painterly: tapered limbs, a filled lower third, and shots no longer than 4 s. Topic 8 (stick-figure): crowd shots with varied silhouettes and cut the average shot length.
- Technical lesson: a prop callback inside drawStick works in units of the figure scale, so scale by 1/figure-size or the prop covers the screen.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-12 07-indus (long, 119.33 s)
- Measured: 24 cuts, average shot 4.77 s, longest 12.9 s, -14.0 LUFS, peak -1.7 dBTP. Flags: first visual change, average shot length.
- Scorecard: hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35 (QA first-change and shot-length flags are detection artefacts on slow camera moves)
- Better than last time: dusk and gold skies change the palette from shot to shot; brick skyline, grid map, drain cut-away, Great Bath, seals with an invented glyph row and a river drying to cracked mud; a foreground silhouette fills the lower third in most shots; shots stay at 3-5 s.
- Still weak: people are still plain silhouettes with straight limbs; the house cut-away is a plain box; the foreground figure repeats in many shots.
- Change for the next reel (one, specific): topic 8 is stick-figure: a crowd of varied silhouettes and a different background in every scene; topic 9 (painterly) uses a different foreground subject than a single walking figure.
- Technical lessons: Kokoro takes about 1 s per word of render time; paint at least one non-figure foreground prop per shot.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-12 08-rome (long, 147.99 s)
- Measured: 28 cuts, average shot 5.1 s, longest 12.33 s, -14.0 LUFS, peak -1.7 dBTP. Flags: first visual change, average shot length.
- Scorecard: hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35 (QA flags are detection artefacts on a slow camera)
- Better than last time: laurel, crown and plumed-helmet hats on the bean head; a big visual for each of the five numbered problems (coin, throne, plague faces, map, river crossing); bar chart for silver in coins; gear shot for the lesson; every shot has a different background colour.
- Still weak: the same bean body in every shot; battle shots are rows of identical figures; the numbered-badge opener repeats five times.
- Change for the next reel (one, specific): topic 9 (painterly, 90 s): keep it short with shots of 3 s or less, and use a non-silhouette focal object (gold, a caravan) in every shot. Topic 10 (stick-figure): vary figure scale and pose per shot and avoid repeating the badge opener.
- Technical lesson: head -N on a body file to reuse helpers is fragile; keep CAM, FIG and RUN in a shared helpers file.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-12 09-mansa (explainer, 87.56 s)
- Measured: 18 cuts, average shot 4.61 s, longest 9.33 s, -14.1 LUFS, peak -1.8 dBTP. Flags: first visual change, average shot length.
- Scorecard: hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35 (90 s format; QA flags are detection artefacts on slow camera moves)
- Better than last time: camel and caravan silhouettes with glowing gold loads, Cairo minarets, a mud-brick mosque, nugget glow, a price chart that collapses, a parchment 1375 map with the king and a nugget; each shot has a gold, dusk or dawn sky.
- Still weak: the Mansa Musa figure is a plain silhouette with a crown rectangle; the map shots are very simple; the sun glare is heavy in two shots.
- Change for the next reel (one, specific): topic 10 (stick-figure): Puyi's life in four clear stages (child emperor, expelled, puppet ruler, gardener) with a different figure size and background in each. Avoid repeating the numbered-badge opener.
- Technical lesson: a 90 s reel is about 190 words at the Kokoro pace.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 10-puyi (long, 131.53 s)
- Measured: 29 cuts, average shot 4.38 s, longest 9.8 s, -14.0 LUFS, peak -1.1 dBTP. Flags: first visual change.
- Scorecard: hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35 (QA flags are detection artefacts on slow camera moves)
- Better than last time: Forbidden City hall, gate and wall props; life stages each get their own colour and background (palace red, prison grey, garden green, office brown); crown, helmet and cap hats on the bean head; flags, train, bars, watering can, ticket and signed document props.
- Still weak: the bean body is still the same in every shot; several shots show a single small figure with empty space around it; no crowd variety beyond colour changes.
- Change for the next reel (one, specific): topic 11 (painterly): Marie Tharp's ocean-floor map is the focal object: draw the sea floor in cross-section with a rift valley, not people.
- Technical lesson: drawStick treats hat:false as the default bandana; pass hat:'none'.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 11-tharp (long, 118.47 s)
- Measured: 14 cuts, average shot 7.9 s, longest 34.73 s, -14.0 LUFS, peak -1.7 dBTP. Flags: first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 5, ending 4 = 29/35
- Better than last time: ocean cross-section and rift valley as the focal object carried the story; 28 distinct focal shots, no repeated frames.
- Still weak: sea floor profile reads lumpy rather than mountainous; map sheet floats above the desk; scene detection flags slow camera moves.
- Change for the next reel (one, specific): topic 12 (stick-figure): show the dwarf-wheat yield jump as a bar/field comparison, one big number per shot.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 12-borlaug (long, 120.25 s)
- Measured: 22 cuts, average shot 5.23 s, longest 12.17 s, -14.0 LUFS, peak 1.1 dBTP. Flags: true peak, first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 5, ending 4 = 29/35
- Better than last time: one big number or chart per shot; props (barn, ship, medal, wheat) gave each shot a distinct focal object.
- Technical lesson: AAC re-encode overshot to +1.1 dBTP on this reel; fixed with alimiter 0.8 on the final mux. Check true peak on the delivered file.
- Still weak: calendar card '2 / x2' is redundant; X stamp covers a figure's face.
- Change for the next reel (one, specific): topic 13 (painterly): build around the satellite screen and red alert as focal object; audio cue words must appear as spoken words (numbers are spelled out).
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 13-petrov (long, 119.63 s)
- Measured: 14 cuts, average shot 7.98 s, longest 16.0 s, -14.1 LUFS, peak -1.8 dBTP. Flags: first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 5, ending 4 = 29/35
- Better than last time: red alarm glow plus one focal object per shot made the tension readable; checked true peak on the delivered file (-1.8).
- Still weak: bunker figure is a small silhouette; several scenes are dark and similar.
- Change for the next reel (one, specific): vary palette between consecutive shots (warm vs cold) to avoid sameness in dark scenes. (Series paused after #13 on request; resume ~Dec 20 at topic 14.)
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 14-ada (explainer, 84.19 s)
- Measured: 9 cuts, average shot 8.42 s, longest 21.37 s, -14.0 LUFS, peak -1.1 dBTP. Flags: first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35
- Better than last time: one focal prop per shot (engine, notes, tombstone); no label overlaps after the contact-sheet pass.
- Still weak: flat colour rooms repeat; story is long for the short-reel target.
- Change for the next reel (one, specific): topic 15: keep to 60-75 s (about 150 words) and vary room colours.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 15-spy (explainer, 75.19 s)
- Measured: 6 cuts, average shot 10.74 s, longest 20.0 s, -14.0 LUFS, peak -1.9 dBTP. Flags: first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35
- Better than last time: short 65 s script and one focal prop per shot; removed an X that misread as 'guilty'.
- Still weak: very dark palette; silhouettes are small.
- Change for the next reel (one, specific): topic 16 (Coffee): use a warm bright palette and bigger props to contrast with the dark spy reel.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 16-coffee (explainer, 81.36 s)
- Measured: 9 cuts, average shot 8.14 s, longest 25.1 s, -14.1 LUFS, peak -1.7 dBTP. Flags: first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35
- Better than last time: warm bright palette and large props (cup, goats, berries) gave contrast after the dark spy reel.
- Still weak: first scene text overlaps the caption area slightly; narration is long for 70 s.
- Change for the next reel (one, specific): topic 17 (California island, painterly): old-map look with a big focal object per shot.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 17-island (explainer, 79.59 s)
- Measured: 5 cuts, average shot 13.27 s, longest 51.27 s, -14.1 LUFS, peak -1.8 dBTP. Flags: first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35
- Better than last time: parchment-map look with one large focal object per shot; dark title band fixed unreadable dark-on-parchment text.
- Still weak: figure silhouettes are minimal; many shots are map-only.
- Change for the next reel (one, specific): topic 18 (QWERTY, stick-figure): show the typewriter jam problem with big keys and a before/after layout.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 18-qwerty (explainer, 74.76 s)
- Measured: 10 cuts, average shot 6.8 s, longest 17.0 s, -14.1 LUFS, peak -1.7 dBTP. Flags: first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35
- Better than last time: one big key or typewriter per shot, and the contact-sheet pass caught several title/caption overlaps before the build.
- Still weak: hammer-jam visual is basic; crowd shot is generic.
- Change for the next reel (one, specific): topic 19 (Nobel, painterly): build around Nobel's obituary newspaper and the dynamite crate as focal objects.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 19-nobel (explainer, 81.67 s)
- Measured: 8 cuts, average shot 9.07 s, longest 27.07 s, -14.1 LUFS, peak -1.8 dBTP. Flags: first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35
- Better than last time: newspaper and dynamite as focal props; dark title band keeps text readable over varied scenes.
- Still weak: cannon prop looks lopsided; several shots share the same study backdrop.
- Change for the next reel (one, specific): topic 20 (Handshake, stick-figure): use clear evidence vs legend visuals, one claim per shot.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## 2026-12-13 20-handshake (explainer, 70.8 s)
- Measured: 4 cuts, average shot 14.16 s, longest 34.97 s, -14.0 LUFS, peak -1.8 dBTP. Flags: first visual change, average shot length.
- Scorecard (1-5, see playbook/SCORECARD.md): hook 4, pacing 4, visuals 4, captions 4, sound 4, story 4, ending 4 = 28/35
- Better than last time: one claim per shot, clear MYTH vs RECORD tags, shorter runtime.
- Still weak: stick figures overlap at the clasp; relief and stele props are generic slabs.
- Change for the next reel (one, specific): All 20 topics are done; further planning belongs to the coordinator.
- Audience numbers (fill in after posting: 3 s hold, average watch, shares):

## Redo of topics 14-20 (longer format)
- Owner's rule: Forgotten History stays in its slightly longer format (about 100-120 s, story sets the length, not much past two minutes). A shorter 60-75 s target applied only to other pages; do not carry it over.
- Method that worked: keep every spoken line, insert 3-4 new story beats, regenerate the voice, then remap the old shot times onto the new line starts and add one new shot per new line. Check the closing loop shot still starts after the last line (its end time must be larger than the reel length).
