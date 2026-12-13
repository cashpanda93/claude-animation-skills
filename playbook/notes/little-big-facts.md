# little-big-facts: reel retros and lessons

Newest at the bottom. Kids/family page (parents of 4 to 10 year olds), Pip the fox as host, Reel Studio engine (pycairo, Kokoro af_heart voice). Targets: 85 to 110 script words, 35 to 45 s.

## 2026-12-13 #2 why-cats-purr (39.0 s, 109 words)
- Tried: warm living-room set with a new wall colour per shot; sitting, curled and kitten-basket cats; purr waveform card; vet table; night lullaby shot; happy/calming split cards. Hedged the throat-pad mechanism and the calming effect ("scientists think ... may").
- QA: -14.0 LUFS, -1.5 dBTP, loudest effect -8.9 dB, longest line under 4 s, no warnings. Pronunciation clean.
- Next: the lower third of most frames is empty floor; put props or a rug there. The window was pulled in to x 600 to keep it inside the safe box, so plan room layouts from the safe box first.

## 2026-12-13 #3 biggest-animal-ever (38.6 s, 109 words)
- Tried: blue whale against a sauropod outline, a basketball court, a piano-sized heart, a car-sized calf, krill swarm, and sound rings. Hedged "up to six tons of krill a day" and "may hear each other 1,000 miles away"; the calf-longer-than-a-car line compares about 23 ft to a typical car of about 15 ft.
- QA: -14.0 LUFS, -1.7 dBTP, -8.9 dB, longest line 3.7 s, no warnings.
- Next: a whale this long has to be scaled to about 0.7 to fit x 100 to 955, so it reads small. Try showing only part of it (head or tail entering the frame) for scale shots. Several shots reuse the same side-on whale; vary the angle.

## 2026-12-13 #4 octopus-three-hearts (41.0 s, 109 words)
- Tried: reef set, an x-ray octopus with three beating hearts, crawling vs swimming, a copper vs iron blood card, tasting suckers, and snorkel Pip. Sources: Smithsonian Magazine; Science News on van Giesen and Bellono, Cell 2020.
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 3.3 s, no warnings. Pronunciation clean. The mixer dropped the ping planned on "blue" in the hook (it limits the number of effects).
- Next: the arms first curled inward because of a sign error in the base angle; check tentacle and limb fans on a still before building the rest of a shot.

## 2026-12-13 #5 moon-changes-shape (36.2 s, 108 words)
- Tried: night-sky set, phase moons drawn with a terminator-ellipse clip (mirrored for waning), an Earth and Sun diagram, a telescope, and a row of phases. Source: NASA Space Place (29.5 days).
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, no warnings. Pronunciation clean.
- Next: the night palette is dark and the same in every shot; add a dusk or twilight shot for contrast. The poster's small phase row has to be visible at t=0, so check anything that fades in on a poster frame.

## 2026-12-13 #6 penguins-give-pebbles (40.0 s, 107 words)
- Tried: Antarctic set with sunset, mint and lilac sky variants; gentoo and Adelie penguins; pebble nests, pebble stealing, two eggs and parents taking turns. The famous "pebble proposal" story is a myth (Snopes, BBC Discover Wildlife), so the script says a penguin "sometimes brings" a stone and experts "think it may" help bonding. Facts also cite the Australian Antarctic Division.
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 3.7 s, no warnings. The pronunciation check heard "gento" for gentoo, "adeli" for Adelie and "chili" for chilly. I kept these as close enough.
- Next: the penguin needed three redraws (flippers hidden behind the body, a headband that read as headphones, flap angle crossing the belly). Draw new animals as a single test still at large scale first. The pale snow backgrounds are low contrast; add darker rocks or sea.

## 2026-12-13 #7 cows-best-friends (38.9 s, 103 words)
- Tried: farm set with a barn and fence; Holstein and Jersey cows standing, grazing and lying; a study clipboard, a clock for "half an hour", buddy/no-buddy heart-rate traces, a calm vs worried cow, and a sunset buddies shot. Source: K. McLennan, PhD thesis, University of Northampton (2013, reported 2014). "Social support" is hedged as "scientists think".
- QA: -14.0 LUFS, -1.5 dBTP, -8.9 dB, longest line 3.4 s, no warnings. Pronunciation clean.
- Next: the cow heads are small at herd scale; use one close-up per reel where an animal's face fills a third of the frame. The two overlapping cows on the poster needed a re-layout, so keep poster animals apart or clearly in front and behind.

## Batch lessons (#2 to #7)
- Engine note: when the first word starts at about 0 s, the frame-0 poster shows the first caption chunk (for example "Cats purr when"), but the README says the poster has no captions. This needs a fix in make.py; it was not changed here because it is a shared file.
- The engine zooms each shot by up to about 1.08 around (490, 850), so draw full-bleed backgrounds from -200 to 1480 and from -200 to 2320.
- Delete the stills folder before re-running `--stills`, or old images get doubled into the tile.
- Scripts kept running to 112 to 118 words on the first draft. Draft to about 100 words to leave room.
- Audience numbers: not posted yet.

## 2026-12-13 #8 why-leaves-change-colour (37.8 s, 101 words)
- Tried: a sunny park set that warms toward autumn per shot; a poster leaf with its green layer "peeled" back to show orange; a crown of 46 small leaves that each turn colour at their own pace; tiny chlorophyll helpers catching sunbeams; a magnifier revealing hidden yellow and orange; a day/night bar for shorter days; a red/purple maple-leaf tree; leaves falling with a sleepy "zzz" winter. Sources: NPS, NOAA SciJinks, Smithsonian Science Education Center. No species named for red trees (sources differ).
- QA: -14.0 LUFS, -1.7 dBTP, -8.9 dB, longest line 3.5 s, no warnings. Pronunciation clean ("chlorophyll" fine). The ping on "inside" (about 2 s) was dropped by the mixer, next to the opening cue.
- Next: the first peel flap drawn as a separate curl looked like a stray blade of grass; a straight rolled edge inside the leaf clip read better. Keep end-card "next" text to about 3 words ("Giraffe neck bones"); a 7-word tease ran off both sides.

## 2026-12-13 #9 giraffe-neck-bones (37.3 s, 105 words)
- Tried: a savanna set (acacias, hills, dry grass); a new side-on giraffe with spots clipped to the body and neck, mane stroke, ossicones and a happy eye; an x-ray neck that pops in seven bones; a faceless child bust in a round "YOU" portrait frame with seven disc-shaped neck bones; a hand reaching to the back of the neck; one giraffe neck bone over a 0 to 30 cm ruler (25 cm); a growing neck; reaching an acacia; a head close-up with a dark purple tongue curling round leaves; a measuring stick and gold star for "tallest". Sources: Giraffe Conservation Foundation (7 vertebrae, about 25 cm each; tongue 45 to 50 cm, blue-black-purple), San Diego Zoo Wildlife Alliance Library fact sheet.
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 3.3 s, no warnings. Pronunciation clean. The ping on "secret" (about 2 s) was dropped next to the opening cue again.
- Next: cartoon bones drawn as one filled path with a stroke showed hollow rings where the knobs overlap; fill an outline copy first (fill plus wide stroke in the edge colour), then fill the body colour on top. Short, wide bones need a separate disc shape. "Almost as long as a ruler" needed the ruler on "almost", not "ruler", because the line ends 0.6 s after that word.

## 2026-12-13 #10 hummingbirds-fly-backwards (39.2 s, 106 words)
- Tried: a flower-garden set with daisies along the hills; a new hummingbird (green body, small ruby gorget, long beak, a crisp wing over a fan of faint wing blurs); red trumpet flowers with nectar drips; a curved "backwards" arrow on the poster; a bird sliding backwards with a dotted trail; up/down/sideways arrows that settle into a dashed HOVER ring; hum waves and a "hmmmm!" bubble; a HUMMINGBIRD name card with HUM highlighted; a stopwatch and 50+ counter; Pip flapping both arms with motion arcs ("Try it!"); an energy bar running low; a bird visiting three flowers; a balance with a tiny bird lighter than a dime. Sources: UC Davis Hummingbird Health and Conservation Program, Smithsonian Magazine (NMNH 2022), Smithsonian's National Zoo, San Diego Zoo Wildlife Alliance ZooNooz.
- Accuracy: "truly fly backwards" (other birds can only flutter back briefly); "more than fifty times every second" is the ruby-throated figure; "can weigh less than a dime" follows the Smithsonian wording about the smallest specimens.
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 3.6 s, no warnings. Pronunciation clean. The hook ping was dropped next to the opening cue, as usual.
- Next: the first gorget was a large red patch that read as lips; keep face-adjacent colour patches small. Pip has only one waving arm, so for an "everyone try it" beat draw two extra arms after the mascot, not before it, or they hide behind the body.

## 2026-12-13 #11 how-rainbows-happen (41.8 s, 109 words)
- Tried: a rainbow over hills with its usually hidden lower half drawn see-through inside a dotted ring (poster); Pip waving as a rainbow sweeps in; a white sunbeam that opens into seven colour strands; a big round raindrop with the beam bending in, bouncing off the back and bending out; a colour fan; RED and VIOLET tags on a big arc; a side view with the sun behind Pip and rain in front; the hidden half sweeping in to make a circle; a plane above the clouds with a full ring below; a fainter flipped double rainbow; a garden hose spraying a mini rainbow; seven paint dots for the question. Sources: NOAA SciJinks, Met Office (Rainbows; How are rainbows formed?; double rainbows), USGS Water Science School.
- Accuracy: "you might see the whole ring" from a plane (Met Office says "may"); refraction is just "bends", no harder words.
- QA: -14.0 LUFS, -1.5 dBTP, -8.9 dB, longest line 3.3 s, no warnings. ASR heard British "colours/favourite" as US spellings, fine. The hook ping on "circle" was dropped next to the opening cue.
- Next: the poster is the t = 0 frame, so whatever the hook promises (here the full circle) must already be drawn at t = 0; animate a glow on the hook word instead of revealing it. British spellings (colour, favourite) read fine in Kokoro.

## 2026-12-13 #12 elephants-trunk-hello (37.7 s, 104 words)
- Tried: a sunny grassland set with acacias and a pond; a new side-on elephant (body, four legs with toenails, round head, a big ear that flaps by x-scaling from its front edge, tail tuft) and a separate tapered trunk tube (Bezier with wrinkle rings and nostrils, drawn in local or world space); poster of two elephants whose trunks curl up into a big pink heart; nose + top lip labels on a head close-up; a trunk held out; two trunks crossing with hearts; a trunk tip into a friend's open mouth; a thought cloud of grass, fruit and leaves; ear flaps with rumble rings; slow low waves reaching a faceless child silhouette cupping an ear; a swinging-trunk wave with a calf watching (dotted look line). Sources: San Diego Zoo Wildlife Alliance Library African elephant fact sheet, Smithsonian's National Zoo (Asian elephant), ElephantVoices Elephant Ethogram (Greeting Ceremony), Eleuteri et al. Communications Biology 2024 via Smithsonian Magazine.
- Accuracy: trunk-in-mouth purpose hedged ("scientists think it may"), kept only the food reason; trunk swinging when a friend watches hedged with "may"; skipped the popular "40,000 muscles" figure because sources disagree (National Zoo says about 150,000 muscle units).
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 3.3 s, no warnings. Pronunciation clean. Dropped by the mixer: the hook ping on "hello" (next to the opening cue) and the pop on "mouth" (2.6 s after the hug shimmer).
- Next: the trunk first covered the eye whenever it pointed up, because the eye sat right above the trunk base; keep a face feature clear of every trunk or limb pose, not just the resting one. Stroke only the sides of a limb tube so its base melts into the body instead of showing a seam. Blinks are timed on global t, so give the poster animal a seed that is not blinking at t = 0. Space story cues at least 3 s apart, or the second one goes.

## 2026-12-13 #13 sea-stars-no-brain (37.3 s, 105 words)
- Tried: a sunny reef set (copied from #4 with sand flecks); a new sea star drawn from a polar outline (per-arm length and wiggle, so one arm can regrow and arm counts of 5, 20 and 40 all come from one function) with bump rows, a small face and red eye spots at the tips; a pink brain in a red "no" sign on the poster; team signals running round the middle and out the arms with check marks; a magnifier on an arm tip; a light/dark split with sun rays and a moon; an underside view with tube-foot rows plus a side-view inset of feet stepping; a pale x-ray star with blue water canals; a pink stomach spreading over a mussel under the star; a dashed outline with a regrowing arm; 5, 20 and 40-arm stars; Pip choosing among 5, 8 and 12-arm stars. Sources: Seattle Aquarium (no brain, eye spots, stomach out, regrow), NOAA Ocean Service (seawater not blood, tube feet, 10/20/40 arms), National Geographic and NatGeo Kids (eyes on arm tips, light and dark), USC Viterbi on Po and Kanso (no central controller), Smithsonian Ocean.
- Accuracy: "work together, like a team" stands in for "no central controller"; regrowth says "slowly" with no time; arm counts follow NOAA (NatGeo Kids says up to 50).
- QA: -14.0 LUFS, -1.5 dBTP, -8.9 dB, longest line 3.4 s, no warnings. Pronunciation clean. With no hook cue and story cues 7 to 10 s apart (shimmer, pop, ping), none were dropped.
- Next: labels placed at y 1250 or lower sit behind the caption pill; keep shot labels at y 1190 or above. The --stills frames come early in each line, so word-timed labels don't show; render end-of-line frames with core.render.still to check them.

## 2026-12-13 #14 bees-dance-directions (39.4 s, 108 words)
- Tried: a golden honeycomb wall (hex grid with capped, honey and empty cells, a soft central glow, a dark-hive dim mode) and a sunny meadow with a new wooden hive box; a new side-view cartoon honey bee (striped body clipped in an ellipse, round head, antennae, flapping wings, a wag mode that wiggles the body) that can head any way; a figure-8 path function that gives position and heading for a dancer (run, right loop, run, left loop); poster of a waggling bee on a dotted 8 with an arrow straight up to a sun badge and two watching bees; four followers sliding in behind the dancer in the dark; a split comb/outdoors shot where "up" on the comb matches flying toward the sun; SHORT/LONG waggle cards over near and far flowers; scent wisps and a nectar drop between two bees; five bees zooming to flowers; Pip dreaming of a dance map. Sources: Ask A Biologist (ASU), NC State Extension, University of Sussex LASI pamphlet, Wikipedia (dark nests, gravity).
- Accuracy: kept to direction (angle from straight up = angle from the sun) and distance (longer waggle run = farther); no metre figures and no von Frisch. "Friends follow close behind" stands in for dance followers; recruits "zoom off to find the flowers" (they then use flower smell).
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 3.4 s, no warnings. Pronunciation clean. Story cues (shimmer on waggle, ping on sun, pop on taste) were 6 s apart and all kept.
- Next: the first honeycomb used bright pale cells at about 22% with heavy brown edges and was too busy behind the bees; keep a repeating background low-contrast (about 10% accent cells, edge colour close to the fill) and add a soft centre glow. A tiny "?" placed behind a thought cloud vanished; check end-of-line frames for props hidden behind clouds or cards.
