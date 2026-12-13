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

## 2026-12-13 batch 03, #9 door-to-hell (60 s)
- Tried: a night desert with a big glowing crater ringed by small flames, a faceless traveler at the rim and Hoot on a dune as the poster. Other shots: a wooden DOOR TO HELL sign, a signpost (KARAKUM DESERT, TURKMENISTAN), a cross-section with ~225 FT across and ~100 FT down, a close-up wall of flames, a storybook for "the story goes", a derrick tipping into a collapsing pit (1971, THE LEGEND), a thrown torch lighting the pit, a WEEKS? calendar against STILL BURNING, two faceless geologists in hard hats, a two-row timeline (legend 1971 vs geologists: 1960s collapse, 1980s fire), an empty file cabinet with a NO RECORDS stamp, a heat-suited explorer lowered on a rope (gold visor, no face), a magnifier with green rod bacteria, new wells drawing gas off as the flames dim, and a BEFORE vs 2025 flame bar shrinking to a third.
- Accuracy: the 1971 Soviet-rig origin is told as "the story goes" / "the legend" (National Geographic calls it the common urban legend); the geologists' 1960s collapse / 1980s ignition is given as the other version, with "no records" to prove either. Size from National Geographic (225 ft wide, 99 ft deep). "Nearly threefold" is a Turkmengaz researcher's June 2025 statement (RFE/RL, Dec 2025). The explorer is not named in the voice; no deaths in this story.
- QA: 154 words, video 60.1 s, longest line 4.4 s (line 6 cut from 5.2 s by rewording the rig line), no warnings. -14.0 LUFS, -1.8 dBTP, loudest effect -8.9 dB. The hook headline was 6 words and the checker flags anything over 5, so it became "It won't stop burning".
- Lessons: g.person draws a face, so real people need a custom faceless silhouette (head, torso, arms, legs in one tone). A 90% stills pass caught an opened file drawer sliding into the caption band.
- Next: the storybook and file-cabinet shots are plain; give them a little motion (page flutter, dust) from the first word.

## 2026-12-13 batch 03, #10 whittier-town-in-one-building (60 s)
- Tried: a dusk fjord with one pale 14-story tower full of warm windows, tiny faceless silhouettes, a tunnel mouth and Hoot as the poster. Other shots: floors stacking with a counter to 14; 200 warm lights for the winter population; lights streaming into the tower (ONE ADDRESS); cutaway room tiles (post office, police, clinic, then church, laundromat, stores); a tower-to-school tunnel drawn underground; silhouettes walking a lit corridor under the snow; an Army blueprint with a 1950s pill; the town boxed in by mountains and sea; a one-lane portal; a train then a car taking turns; a traffic light flipping with a 30 MIN clock; the tunnel door coming down at ~11 PM with CLOSED / UNTIL MORNING.
- Accuracy: Smithsonian says about 218 winter residents and NPR "over 200", so the voice says "about two hundred". Smithsonian's "WWII housing" clashes with its own 1953 to 1957 build dates, so the script says Army housing built in the 1950s (NPR: a former Army barracks). Tunnel facts are from Alaska DOT and FHWA (one lane, cars and trains take turns, 2.5 to 2.6 miles). The half-hour switch and the ~11 PM closing are from Smithsonian. The building's name (Begich) stays off the voice.
- QA: 153 words, video 60.0 s, longest line 4.4 s, no warnings. -14.0 LUFS, -1.8 dBTP, loudest effect -8.9 dB. Re-rendered once so the room tiles show as dim placeholders before they pop, which avoids an empty card at the start of the line. The corridor background was lightened so the dark silhouettes read.
- Next: the water strip in the poster is a square rectangle under a rounded panel, so its corners poke out slightly. Clip water to the panel.

## 2026-12-13 batch 03, #11 the-bloop (65 s)
- Tried: a night-sea poster with a glowing moored hydrophone, a green BLOOP wave, a faint unknown shape in the deep (lilac rim so it reads on dark water), an iceberg at the edge and Hoot on a float. Other shots: a big 1997 that gives way to a sound trace and a THE BLOOP tag; a hydrophone lighting up with rings (HYDROPHONE / NOAA pills); a VERY LOW pitch trace and a volume meter filling to MAX; a map with three sensors lit by a spreading ring and a 2,000+ MILES dashed line; a speed dial from 1x to 16x beside a rising spectrogram curve and "bloooop"; a South America map with a pin far offshore; a sonar sweep with a question mark; a stylised lilac giant squid and a dark unknown shape; KNOWN ANIMALS vs THE BLOOP loudness bars with a TOO LOUD? stamp; an opening book with Hoot thinking (HORROR FANS); a sunken city of spires with A STORY and a MADE-UP stamp; an Antarctic ice shelf rising with a 2005 pill; traces stacking under the ice (NEAR THE ICE); a glacier with an iceberg cracking off and rings; a grid filling to 10,000s A YEAR; a monster-or-ice split question.
- Accuracy: from NOAA Ocean Service ("What is the Bloop?": 1997, hydrophones more than 2,000 miles apart, theories incl. giant squid and whales, solved 2005 as an icequake), NOAA PMEL Acoustics (sped up 16x; icequake), ScienceAlert 2023 (off southern Chile; too loud for a single animal; Robert Dziak's tens of thousands a year, name kept off the voice). "Too loud for any known animal" is hedged as "seemed". The Lovecraft link is told as fans noticing; Gizmodo puts R'lyeh about a thousand miles away, so the script says "in those waters" and calls the city made-up; the story and author are not named. No deaths in this story.
- QA: 156 words, video 65.4 s, longest line 4.4 s, no warnings. -14.0 LUFS, -1.8 dBTP, loudest effect -8.9 dB. All three story cues played (ping on "heard", reveal on "Antarctica", pop on "cracking").
- Lessons: a year at the start of a hook is slow to say ("nineteen ninety-seven"); the first hook ran 4.7 s, then 3.9 s, so the year moved to line 2 and the hook became "Nobody could explain this ocean sound." (2.4 s). A dark shape on a dark sea vanishes; a faint lilac rim fixes it. Props tied to a late word leave an empty panel in the QA frame; start them at the line start.
- Next: the Antarctica shot is a plain ice shelf; a small map arrow from the Pacific pin south to the ice would tie the two places together.

## 2026-12-13 batch 03, #12 phineas-gage (61 s)
- Tried: a moonlit Vermont rock cut with a faceless capped foreman and a glowing tamping iron streaking into the sky as the poster (Hoot by the tracks). Other shots: a 1848 / VERMONT crew laying track (FOREMAN pill); a rock cross-section with powder filling the hole and the bar tamping; the tapered bar over a 43-tick ruler (3 FT 7 IN) and a 13 LB tag; a spark and burst with TOO EARLY; a plain featureless head profile on a grid with a dashed path from under the cheek out the top (CHEEK / OUT THE TOP); the bar arcing away with a ~80 FEET dimension line; a clock and speech bubble, then an ox cart rolling in (SITTING UP); a quote card with a top-hatted doctor; BEFORE / AFTER silhouettes with a NO LONGER GAGE stamp; a doctor's notebook (impatient, rude, foul-mouthed #@!); a stylised brain with the front lobe lit (PERSONALITY); a stagecoach under the Andes (CHILE); a 1848 to 1860 timeline with the bar riding along (~12 YEARS); a museum case with a plain skull and the rod (HARVARD MUSEUM); YOU vs STILL YOU? silhouettes with Hoot.
- Accuracy: the injury is never drawn (no wound, no blood); the path is a dashed line on a diagram. Bar 3 ft 7 in, 13.25 lb (HMS, Smithsonian; Macmillan gives 13.5), voiced as "over three and a half feet" and "thirteen pounds". Landing distance hedged "about eighty feet" (Macmillan 25 to 30 yd; Smithsonian "several dozen feet"). "Here is business enough for you" and "no longer Gage" from Smithsonian / U. Akron. The doctor's words are a plain paraphrase of Harlow (impatient of restraint, irreverent, profane). Stagecoaches in Chile (nearly seven years, U. Akron) carry the recovery side; died May 1860, about 12 years on. Only historical figures named; the photo collectors who found his portrait are left out.
- QA: 159 words, video 61.4 s, longest line 4.1 s, no warnings. -14.0 LUFS, -1.8 dBTP, loudest effect -8.9 dB. All three story cues played (swell on "spark", pop on "landed", ping on "change"). ASR heard "stagecoaches" as "stager coaches" (accepted).
- Lessons: three or four arcs inside a brain outline read as a smiley face; wavy fold lines fix it. A long "next" title overflows the end card; keep it to about 4 words. A full head profile with neck runs past a 560 px card, so clip it to the card.
- Next: the stills-time frames of the timeline and stagecoach shots are sparse (the coach is still driving in); start moving props already on screen.
