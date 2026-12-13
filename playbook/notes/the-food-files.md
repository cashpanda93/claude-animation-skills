# the-food-files: reel retros and lessons

Newest at the bottom. Faceless food science and history page, Chef Tomato as host, Reel Studio engine (pycairo, Kokoro bf_emma voice at 1.05). Targets: 115 to 140 script words, 45 to 58 s.

## 2026-12-13 #2 why-bread-goes-stale (47.3 s, 139 words)
- Tried: a loaf whose starch turns to ice-blue crystals under a magnifier, a "retrogradation" card, and a counter, fridge and freezer comparison. A toast/oven reheat shows that staling can be reversed. Sources: Scientific American (BeMiller), Quadram Institute, FAO AGRIS storage study (staling fastest in the fridge).
- QA: -14.0 LUFS, -1.6 dBTP, loudest effect -8.9 dB, longest line 3.1 s, no warnings. Pronunciation only flagged crystallises/crystallizes (a homophone).
- Next: the first draft ran 141 words; trim filler adverbs in the first pass. Keep one-word technical headlines short, because "Retrogradation" alone overflowed and became "Called retrogradation".

## 2026-12-13 #3 honey-never-spoils (49.5 s, 137 words)
- Tried: a honey jar with a bee, sugar molecules pulling water from microbes, an acid and hydrogen-peroxide card, an hourglass, and a tomb jar. Source: Smithsonian (Amina Harris). Hedges: the tomb honey is "thousands of years old, still unspoiled", with no exact age and no claim that anyone ate it. The script says "up to 80 percent" sugar, matching the 60 to 80 percent range in the source.
- QA: -14.0 LUFS, -1.5 dBTP, -8.9 dB, no warnings.
- Next: the render crashed with cairo "invalid matrix" because g.at got scale 0 (ease_out(0) is exactly 0). Guard every animated scale with max(p, .001) or skip drawing when p is 0.

## 2026-12-13 #4 why-popcorn-pops (46.7 s, 132 words)
- Tried: a kernel as a pressure cooker with a gauge, steam building to about 180 C, puff and flip, duds with cracked hulls, and topping icons. Sources: Popcorn Board (13.5 to 14 percent moisture, 40 to 50 times expansion), Purdue (Hamaker), Smithsonian, Scientific American. The cause of the pop sound is hedged with "Scientists think"; 180 C is approximate.
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, no warnings.
- Next: the voice said "holes" for "hulls", so the line became the singular "a cracked hull". Listen for plural -ulls words. A shrinking kernel needs the same zero-scale guard as reel #3.

## 2026-12-13 #5 ketchup-was-medicine (50.6 s, 131 words)
- Tried: an 1830s apothecary look with a "Tomato cure" bottle, a faceless top-hat silhouette for the doctor (no likeness), pill boxes, "easy money", and the fad ending. Sources: JSTOR Daily (Andrew F. Smith), Popular Science, Mental Floss. The critic's quote is paraphrased as "a tax on the gullible". The script says "many pills had no tomato", and the end of the craze is hedged as "by about 1850".
- QA: -14.0 LUFS, -1.5 dBTP, -8.9 dB, longest line 4.4 s (two mid-line pill beats keep it moving). Pronunciation clean.
- Next: history topics with named people need a non-likeness treatment; silhouettes work but read small, so draw them tall (h about 500).

## 2026-12-13 #6 why-apples-turn-brown (50.0 s, 134 words)
- Tried: apple halves (fresh and browned), plant cells breaking, an oxygen-chomping enzyme, melanin pigments, a defence shield, and fixes with lemon, pineapple, syrup and blanching. Sources: UW-Madison (Hartel), Scientific American (McLandsborough). The defence role is hedged with "Scientists think".
- QA: -14.0 LUFS, -1.5 dBTP, -8.9 dB, longest line 4.4 s, no warnings. Pronunciation clean. Re-rendered once after making the browning shot bigger.
- Next: the enzyme and polyphenol shots are abstract cards. A close-up of the browning surface spreading reads better than diagrams, so lead with the food.

## 2026-12-13 #7 carrots-werent-always-orange (50.7 s, 138 words)
- Tried: wild pale carrot, Central Asian field, purple and yellow carrots, a mutation sparkle, a Dutch windmill field, a merchant ship, a royal crown myth with an evidence magnifier, and beta carotene. Sources: WSU Ask Dr. Universe, US Botanic Garden, Live Science (Stolarczyk: no documentary evidence for the House of Orange story). The domestication date is an estimate ("over a thousand years ago") because sources differ.
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 4.4 s (with a mid-beat at "vitamin"), no warnings. Pronunciation flagged honoured/honored and beta carotene/betacarotene, both fine.
- Next: one line ran 4.8 s, so it was split into two shots. Write the say text for years in words ("fifteen hundreds") from the start.

## 2026-12-13 #8 why-chili-burns (45.8 s, 132 words)
- Tried: a smirking chili in cartoon flames beside a thermometer reading NOT HOT (poster); oily capsaicin droplets; a tongue with heat sensors and a soup bowl; capsaicin keys switching lock-shaped sensors on; a nerve signal to a brain card that says FIRE!; a 2021 medal (no likeness of the laureates); oil beads in a water glass; milk carton plus "72 tasters"; a fizzy can crossed out; a chili cut lengthwise with the pale ribs scraped out, then the ribs glowing hot; a bird pecking chilies and dropping seeds that sprout. Sources: NobelPrize.org 2021 press release, PBS NOVA, Penn State News (2019 beverage study), Popular Science, Scientific American (Tewksbury and Nabhan, Nature 2001).
- Accuracy: in the Penn State study every drink, water included, cut the burn somewhat, so the script says water doesn't help "much" and milk was "a top fix" (Kool-Aid did about as well). Birds are hedged as "don't seem to feel the burn".
- QA: -14.1 LUFS, -1.7 dBTP, -8.9 dB, longest line 3.6 s, no warnings. ASR heard "eat" as "ate", so the line became "gobble up". The "tricks" tick and "burn" pop were dropped by the mixer near transition cues.
- Next: at 45.8 s this sits at the bottom of the 45 to 58 s range; draft closer to 135 words. The first stills had small props (glass, medal); scale hero props so they fill about half the visual zone.
