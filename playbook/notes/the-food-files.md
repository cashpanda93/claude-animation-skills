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

## 2026-12-13 #9 who-invented-the-sandwich (45.7 s, 139 words)
- Tried: a stacked sandwich wearing a tilted crown beside a question mark (poster); a faceless 1700s silhouette with a curled wig, queue bow and cravat in pale panelled rooms; a green card table dealing cards; beef and toast dropping onto a plate; three silhouettes with "Same as Sandwich!" and "Me too!" bubbles; a red travel book with a "1 SOURCE" badge; a diary with "a Sandwich" underlined and a 1762 tag; the earl seated at a desk with papers and a small sandwich; a NOT THE FIRST stamp as the crown falls; a timeline sliding back past 1762; matzo, lamb and bitter herbs stacking; a SANDWICH name tag with NAME: YES / START: NO; three sandwich styles for the question. Sources: PBS Food, History.com, National Geographic (Bee Wilson), Wordorigins.org (Grosley, Gibbon, Rodger).
- Accuracy: the gambling story is "the story goes" and "the story says" (one French travel book, which History.com says may be made up); Gibbon's diary date is only "by 1762" because sources give July or November; Hillel "is said to"; the desk idea is credited to "his biographer".
- QA: -14.0 LUFS, -1.5 dBTP, -8.9 dB, longest line 3.9 s, no warnings. Pronunciation clean. The tick on "invent" in the hook was dropped near the opening cue.
- Next: the first room walls were dark (sage, plum, brown) and the page's dark headline ink vanished on them; on this page keep every full-bleed set pale. The first cut ran 44.7 s, under the 45 s floor; 139 words at speed 1.05 is about the minimum, so draft to about 138 to 140 words.

## 2026-12-13 #10 why-soda-fizzes (49.1 s, 139 words)
- Tried: a sealed bottle with a magnifier showing CO2 molecules beside a bubbly glass (poster); a red and black CO2 molecule; a gas tank pumping through a hose; a padlocked cap; the cap popping off with HISS lines and landing on the counter; bubbles escaping from a dropping level; a magnifier on scratches and dust in a glass; bubbles rising in lines; a bumpy candy geyser; a cold bottle with ice and a thermometer beside a warm one; Chef Tomato tingling; a mouse beside sour-sensing cells ("in mice"); a slow pour down the side of a tilted glass; super fizzy vs flat glasses. Sources: RSC Education, Live Science, ACS "Unleashing Carbon Dioxide" guide, ScienceDaily (Chandrashekar et al., Science 2009).
- Accuracy: the fizz-taste finding is hedged as "partly taste" and "found in mice"; the candy is "a bumpy candy" with no brand named.
- QA: -14.0 LUFS, -1.6 dBTP, -8.9 dB, longest line 4.1 s, no warnings. Pronunciation flagged "sour sensing" as one word, fine.
- Next: a cap or lid that pops must land somewhere inside the visual zone, or it flies into the headline; plan its arc first. A pouring bottle reads best drawn rotated past -90 degrees from the top right, with the glass tilted toward it. A drawn tongue read as something else, so use the mascot for taste beats.

## 2026-12-13 #11 peanuts-arent-nuts (49.2 s, 139 words)
- Tried: a big netted peanut shell with a NOT A NUT! stamp beside a pea pod (poster); beans, peas and lentils popping in; the shell lifting to show two seeds next to a pod; a garden cutaway window (pale sky, soil below) where the yellow flowers bend down, push into the soil and grow pods underground; a GROUNDNUTS pill; a hazelnut and an acorn as true nuts with the peanut crossed out; root nodules releasing N bubbles; a faceless suited silhouette with a lapel flower for Carver (no likeness), seedlings and a 1900s tag; an ABOUT 300 counter with product tiles (paper, ink, dye, soap, milk, cream); a peanut butter jar stamped MYTH; a peanut vs tree nut Venn that slides into a small overlap; smooth vs crunchy jars. Sources: NPS 'The Mighty Peanut', Cornell World Crops, Live Science, USDA ARS Peanuts 101, Smithsonian Magazine (2019), National Peanut Board, AAAAI.
- Accuracy: "He's credited with about three hundred uses" because Smithsonian says the count may be inflated (the Tuskegee museum counts 287); the allergy line only says they are different and "some people have both" (AAAAI: about 30%), with no advice; the year is spoken as "nineteen-hundreds".
- QA: -14.0 LUFS, -1.7 dBTP, -8.9 dB, longest line 4.4 s, no warnings. Pronunciation flagged groundnuts/ground nuts, fine. The hook tick on "nuts" was dropped next to the opening cue.
- Next: a cutaway card (rounded window with its own sky and soil) shows underground action without a dark full-bleed set behind the dark headline. Words that land at the very end of a line (acorns, both) leave their visual on screen for under a second; key reveals to an earlier word in the line.

## 2026-12-13 #12 caramel-vs-toasting (55.0 s, 138 words)
- Tried: buttered toast vs a steel pot of caramel with a spoon drizzling a ribbon and a red VS badge (poster); sugar cubes dropping into a pan over a burner; a thermometer counting to 170 C beside a two-ring sugar molecule snapping apart; the pan turning amber as small brown rings rise, with a butter pat; a bread slice tagged SUGARS + PROTEIN; a toaster popping two slices under a MAILLARD pill; a sugar hexagon and an amino-acid bead chain sliding together and browning; toast with aroma lines and a ring of flavour bubbles ("100s"); caramel 170 C vs Maillard 140 C thermometers; a faceless lab-coat silhouette with a flask, a 1912 tag and a notebook curve (no likeness); steak, coffee, chocolate and chicken tiles; a boiling pot of pale dumplings; a blue thermometer stuck at 100 C under a dashed 140 C line; onions browning in a steel pan with a MAILLARD TOO! stamp; a baking soda box tipping a pinch in. Sources: Wikipedia (Maillard reaction; Caramelization), University of Richmond Chemistry of Cooking notes, NC State CALS (Harris), Modernist Cuisine, Scientific American (2012 centennial), Smithsonian, Khymos.
- Accuracy: caramel temperature is "around" 170 C because sources give 160 to 177 C; Maillard "starts lower, around" 140 C (Wikipedia: rapid from 140 to 165 C); the onion twist is hedged as "much of that brown" (Richmond notes call the caramel label a misnomer); baking soda only "browns them faster", no amount.
- QA: -14.0 LUFS, -1.7 dBTP, -8.9 dB, longest line 4.0 s, no warnings. Pronunciation: Maillard came out fine with the en-gb voice; only buttery-tasting and flavour/flavor flagged. The hook tick on "different" and the "cool" pop were dropped by the mixer near other cues.
- Next: a long-handled saucepan pokes into its neighbours; give pots two short loop handles when they share the frame. A spoon or prop angled up and right easily crosses x 955, so check its tip. Default stills land early in each line, so render a late-in-line frame per shot to check staggered reveals.
