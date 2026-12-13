# strange-but-true: reel retros and lessons

Newest at the bottom. Format: playbook/README.md.

## Batch lessons (reels #2 to #7, 2026-12-13)
- Spell years out in "say" ("eighteen seventy-two"). Kokoro/espeak reads a bare 1872 as "one thousand eight hundred and seventy-two", which pushed hooks past 5 s. Reel #1 (Centralia) still has this.
- Keep names espeak can't say out of the voice and put them on screen: Tunguska came out "TUNG-uska" and Saint Vitus "vit-us", so the voice says "a remote Siberian river" and "a saint's shrine" and the labels carry the names. Natron, Strasbourg and Azores were fine.
- Guard every scale that can reach 0 (out_back(0), a bare progress value) with max(.001, v): cairo throws "invalid matrix" on a zero-scale transform. The stills run can miss it, because no still lands on that exact frame.
- Don't draw a number the sources don't give. A "4x thicker" counter crept into the molasses reel and was replaced by a thermometer.
- Make counters land on the spoken word (end at I.word(...), not word + .4), or a frozen frame reads "~398" or "149 to 297 ft".
- Engine note: poster.png is grabbed at t=0 with the first caption chip on it ("In nineteen"). That is engine behaviour, not the scene's.
- QA loop that worked: stills sheet → fix → full render → a sheet of frames at 90% of each line (shows each shot's fullest state, which qa.jpg samples miss).

## 2026-12-13 #2 lake-natron-stone-animals (65 s)
- Tried: a red salt lake at night with chalk-white bird statues and Hoot as the poster. The debunk beat "not stone, natural mummies" uses the one 'reveal'. The posed photo is stated plainly, and the 75% flamingo figure is marked as an estimate.
- QA: 157 words, voice 63.5 s, longest line 4.9 s, no CLI warnings. Loudness -14.0 LUFS, peak -1.9 dBTP. ASR heard "mummies" as "mummers" (homophone level, accepted).
- Next: the microbe-red and flamingo shots are the prettiest; open on colour sooner.

## 2026-12-13 #3 dancing-plague-1518 (65 s)
- Tried: rounded dancer silhouettes in a timber-framed street, a chronicle counter at about 400 (one chronicle; estimate), and a scale for "deaths still debated". "Mass hysteria?" is a question, and "Moldy bread? Unlikely" is shown as the weaker theory.
- QA: 157 words, video 64.7 s, longest line 4.5 s after shortening line 13 (it was 5.2 s), no warnings. -14.0 LUFS, -1.8 dBTP.
- Next: the shrine and red-shoes shots are sparse at first; bring their art in on the first word.

## 2026-12-13 #4 boston-molasses-flood (63 s)
- Tried: a cracked tank over a brick skyline, with a tapered brown wave. The 15 to 40 ft wave height is shown as a reported range, and 21 candles stand for the 21 lives lost. "Blamed a bomb" is followed by the 1925 inquiry blaming the tank.
- QA: 159 words, video 63.4 s, longest line 4.6 s, no warnings. -14.0 LUFS, -1.8 dBTP. Re-rendered once to remove the unsourced "4x" figure.
- Next: "Why so deadly?" opens on a lone question mark; start the test-tank card sooner.

## 2026-12-13 #5 mary-celeste (62 s)
- Tried: a brigantine with curved sails, crew figures counted to 10, 1,701 barrels, and a last-log slate. The theories (alcohol fumes, broken pump) are labelled theory 1 and 2. The abandon-ship scenario is hedged as "one scenario".
- QA: 155 words, video 62.3 s, longest line 4.8 s, no warnings. -14.0 LUFS, -1.8 dBTP.
- Next: the "never seen again" sea is very dark; brighten the moon path.

## 2026-12-13 #6 dyatlov-pass (66 s)
- Tried: a tent on a snow slope with footprints. Nine stars stand for the nine who died, and injuries are named but never shown. Aliens, weapons and yeti appear as "rumors" cards. The 2021 slab study is explained, along with its Frozen snow-simulation code, and the reel ends with "not fully solved".
- QA: 160 words, video 65.6 s, longest line 4.8 s, no warnings. -14.0 LUFS, -1.8 dBTP.
- Next: watch comments for tone; this is the most sensitive topic of the batch.

## 2026-12-13 #7 tunguska-1908 (66 s)
- Tried: a fireball over a flattening taiga as the poster. Other shots: a radial butterfly of fallen trees, a seismograph trace for England, and a dashed empty ellipse with a red X for "no crater". The energy (10 to 30 Mt) and the size (150 to 300 ft) are labelled as estimates. The reel ends on the comet-or-asteroid question.
- QA: 160 words, video 66.0 s, longest line 4.8 s (line 0 shortened from 5.1 s), no warnings. -14.0 LUFS, -1.9 dBTP. Re-rendered once: a zero-scale crash, the porch figure read as lying still, and the airburst debris faded out.
- Next: this reel's question ("comet or asteroid?") is a vote; compare its comment count with the open-ended ones.

## 2026-12-13 #7 tunguska-1908, re-check and final render (batch 03)
- Fixed after a second fact-check: the size line now says 160 to 260 ft (NASA 2019 model, 164 to 262 ft) instead of 150 to 300; the altitude pill reads "6 TO 9 MILES UP" (NASA), not "~6". The casualties fact now notes some accounts report at least three deaths; the voice keeps "few people were hurt".
- The size card no longer counts up (mid-count frames read "39 to 64 ft"); it pops in on "one". The airburst shot got ground, a falling forest and a trail.
- QA: 159 words (trimmed "It was" from line 9), video 66.2 s, longest line 4.8 s. -14.0 LUFS, -1.9 dBTP, loudest effect -8.9 dB under voice. The "blew" reveal and "crater" hush cues are dropped by the engine (within 3 s of transition cues).
- Next: give story cues 3+ s of clear air from shot transitions, or they vanish.

## 2026-12-13 #8 lake-nyos (61 s)
- Tried: a night crater lake with a foam column and a pale gas cloud spilling over the rim as the poster. Other shots: an AIR vs CO2 seesaw, a cloud hugging a slope down to huts, a 16-mile radius map, rows of quiet lights for the lives lost (no bodies, no gore), the lake turning red from iron, a shaken-soda bottle, the degassing pipes, and Monoun 1984 vs Nyos 1986 as the only two recorded cases. The column height is hedged ("perhaps three hundred feet"), and the deaths are given as "about seventeen hundred".
- QA: 155 words, video 61.3 s, longest line 4.1 s (line 9 shortened from 5.0 s, with "thousands of animals" moved to a mid-line pill), no warnings. -14.0 LUFS, -1.8 dBTP, loudest effect -8.9 dB under voice.
- Next: the gas cloud read as heavy smoke at first; a pale, glowing, see-through cloud reads better as "invisible gas". The engine poster grabs the first caption chip ("In nineteen").
