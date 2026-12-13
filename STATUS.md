# Code buffer: build status

Built by a Claude Code session using this session's weekly usage. Nothing here is scheduled or posted; the owner approves every reel in Claude Duet, and Muse schedules. Engine, page configs and style notes come from `claude/reel-studio-engine`, `claude/dreamy-curie-t3pum8` (Deep Space Daily) and `claude/determined-franklin-bmr5he` (MMA in 30 Seconds). A separate Claude Duet thread builds the six newer studio pages (Upgrade Daily, Invented Daily, Little Big Facts, Mindblown Minute, The Food Files, Strange But True) — neither it nor Forgotten History Daily is touched here.

**Owner scope update (Dec 13):** the original three-queue plan (Map Mysteries, then MMA series 2, then Deep Space Daily series 2) was narrowed. `studio/planner/` landed on `claude/reel-studio-engine` with a numbered topic list for every page. Per that planner and the owner's own message: MMA and Deep Space Daily each already have 20 reels live (their series-1 runs), so this session's MMA series-2 build (8 of 10 done, below) is paused for now and Deep Space Daily is not started. This session's build now focuses on Map Mysteries, picking up from `studio/planner/map-mysteries.md` topic #21 onward (skipping any topic that duplicates one already built here) until usage runs low.

**Paused Dec 13 (coordinator/usage):** the reel_creator-channel coordinator session asked this session to stop at Map Mysteries #52 to conserve weekly usage ahead of a Thursday 11 AM ET deadline. All finished work through #52 is committed to `build/local-engine` (local-only) and pushed here to `deliveries/code-buffer`. No reel is mid-build. This session is holding and will resume only when the coordinator or the owner asks.

Each page folder holds one subfolder per reel, numbered in posting order, each with the finished `.mp4` (re-encoded under 7 MB) and a `package.md` (title, length, caption with hook + question + hashtags, script with timings, facts and sources, automatic QA checks). `engine-changes/` holds the Reel Studio engine files this build added (new mascot, new background style, new page config) so they can be merged into `claude/reel-studio-engine`.

## 1. Map Mysteries (new page, live after Dec 19, 4:00 PM ET slot)

Engine: `studio/make.py` (Reel Studio). Mascot: Atlas, a spinning globe. Voice: Kokoro `bf_isabella`. Palette: ocean blue and parchment. Reels 1-21 cover the original 21-reel queue (map comparisons / strange places and borders / map quizzes / Mars and other worlds). From #22 on, topics are picked in order from `studio/planner/map-mysteries.md` (slugs there differ from the ones built here for #1-#20, so topics are cross-checked for overlap before each build, e.g. its own "mercator-greenland-vs-africa" and "diomede-islands-time" were skipped as duplicates of #1 and #14 below).

| # | Slug | Title | Status |
|---|---|---|---|
| 1 | greenland-vs-africa | Greenland vs Africa | built |
| 2 | baarle-crooked-border | The Town Split by a Crooked Border | built |
| 3 | guess-the-country-1 | Guess the Country by Its Outline (1) | built |
| 4 | moon-far-side | The Far Side of the Moon | built |
| 5 | true-size-africa | Africa Swallows the Map | built |
| 6 | point-roberts-exclave | The US Town You Reach Through Canada | built |
| 7 | farther-north-quiz | Farther North Than You Think (quiz) | built |
| 8 | valles-marineris | The Scar That Could Swallow a Continent (Mars) | built |
| 9 | russia-time-zones | One Country, 11 Different Times | built |
| 10 | lesotho-enclave | The Country Trapped Inside Another Country (Lesotho) | built |
| 11 | guess-the-country-2 | Guess the Country by Its Outline (2) | built |
| 12 | kaliningrad-exclave | The Russian City Cut Off From Russia (Kaliningrad) | built |
| 13 | four-corners | The Only Spot Where Four States Meet (Four Corners) | built |
| 14 | diomede-islands | Two Islands, 21 Hours Apart (Diomede Islands) | built |
| 15 | null-island | The Map Point With Nothing On It (Null Island) | built |
| 16 | pluto-heart | The Heart-Shaped Glacier on a Dwarf Planet (Pluto) | built |
| 17 | guess-the-country-3 | Guess the Country by Its Outline (3) | built |
| 18 | titan-lakes | The Moon Where Lakes Are Made of Liquid Gas (Titan) | built |
| 19 | date-line-zigzag | The Line That Zigzags Across the Pacific (Date Line) | built |
| 20 | alaska-too-small | The State That's Always Drawn Too Small (Alaska) | built |
| 21 | dmz-wildlife | The World's Most Dangerous Border Is Also a Wildlife Paradise (DMZ) | built |
| 22 | point-nemo | The Loneliest Point in the Ocean (Point Nemo) | built |
| 23 | olympus-mons-vs-everest | The Volcano That Makes Everest Look Small (Mars) | built |
| 24 | bir-tawil | The Land No Country Wants (Bir Tawil) | built |
| 25 | everest-in-the-mariana-trench | Everest in the Mariana Trench | built |
| 26 | chile-over-europe | Chile Laid Over Europe | built |
| 27 | quiz-caspian-sea-or-lake | Is the Caspian a Sea or a Lake? (quiz) | built |
| 28 | pheasant-island | The Island That Changes Country Every Six Months | built |
| 29 | mars-ice-caps | Mars Has Ice Caps You Can See From Earth | built |
| 30 | france-most-time-zones | The Country With the Most Time Zones (France) | built |
| 31 | china-one-time-zone | China Spans Five Time Zones but Uses One | built |
| 32 | quiz-is-australia-an-island | Map Quiz: Is Australia an Island? | built |
| 33 | lake-baikal-water | One Lake Holds a Fifth of Earth's Fresh Water (Lake Baikal) | built |
| 34 | haskell-library-border | The Library With a Border Line on the Floor | built |
| 35 | curiosity-rover-route | Where Curiosity Has Driven on Mars | built |
| 36 | sahara-vs-usa | The Sahara vs the United States | built |
| 37 | quiz-dead-sea-salt | Map Quiz: How Salty Is the Dead Sea? | built |
| 38 | greenland-ice-thickness | Greenland's Ice Is Up to 3 Kilometers Thick | built |
| 39 | gibraltar-14-km | Europe and Africa Are Just 14 Kilometers Apart | built |
| 40 | why-every-map-is-wrong | Why Every Flat Map Is "Wrong" | built |
| 41 | saudi-arabia-no-rivers | The Huge Country With No Permanent Rivers (Saudi Arabia) | built |
| 42 | mars-land-vs-earth-land | Mars Has Almost as Much Land as Earth | built |
| 43 | quiz-city-on-two-continents | Map Quiz: Which City Sits on Two Continents? (Istanbul) | built |
| 44 | countries-on-the-equator | Every Country the Equator Actually Runs Through | built |
| 45 | tristan-da-cunha | The Tiny Island So Remote It Has No Airport (Tristan da Cunha) | built |
| 46 | moon-over-the-usa | The Night the Moon Looked Bigger Than a Skyline (moon illusion) | built |
| 47 | jezero-crater-delta | The Spot on Mars Where an Ancient River Built a Delta | built |
| 48 | canada-longest-coastline | Which Country Actually Has the World's Longest Coastline (Canada) | built |
| 49 | silfra-between-continents | The Spot Where You Can Swim Between Two Continents (Silfra, Iceland) | built |
| 50 | quiz-highest-capital | Map Quiz: Can You Guess the World's Highest Capital? (La Paz) | built |
| 51 | us-canada-longest-border | The World's Longest Border Is Shared by Just Two Countries | built |
| 52 | gambia-shape-myth | Why This African Country Is a Long, Thin Sliver (The Gambia) | built |

**52 Map Mysteries reels are built.** The original 21-reel queue is complete and done; #22+ continues from the planner, in order, skipping duplicates, until usage runs low.

## 2. MMA in 30 Seconds, series 2 — paused by owner (page already has 20 reels)

Engine: moves from the series-1 stick-figure kit to `studio/make.py` for series 2 (no stick figures), per `studio/pages/mma-in-30-seconds.json`. Checked `claude/determined-franklin-bmr5he` first: series 1 holds 20 reels (couture-43, first-womens-fight, gracie-shamrock, griffin-bonnar, holm-rousey, jimmerson-one-glove, jon-jones-youngest, khabib-retires, liddell-ortiz, masvidal-askren, mcgregor-aldo, ngannou-road, nunes-two-belts, serra-gsp, silva-sonnen, ufc-100, ufc-history, ufc-wwe-tko, ufc12-weight-classes, ufc205-msg, why-octagon); none of them overlap this queue's 10 topics. Engine additions this build: an `octagon` mascot (red-and-white cage badge, in `studio/mascots.py`) and a `cage` chain-link background style (in `studio/core/look.py`), both saved under `engine-changes/` for merging into `claude/reel-studio-engine`. Per the owner's Dec 13 scope update, this queue is paused with 8 of 10 built — MMA already has 20 live reels (series 1), so reels 9-10 are left queued below until the owner asks for more.

| # | Slug | Topic | Status |
|---|---|---|---|
| 1 | silva-front-kick | Silva front kick KO of Belfort (UFC 126) | built |
| 2 | weidman-silva | Weidman KO of Silva (UFC 162) | built |
| 3 | gsp-bisping | GSP's comeback sub of Bisping (UFC 217) | built |
| 4 | demetrious-johnson | Demetrious Johnson's flying armbar on Ray Borg | built |
| 5 | khabib-mcgregor | Khabib vs McGregor, UFC 229 and the brawl | built |
| 6 | zhang-jedrzejczyk | Zhang vs Jedrzejczyk, one-point split decision | built |
| 7 | adesanya-pereira | Pereira TKOs Adesanya, UFC 281 | built |
| 8 | holloway-ufc300 | Holloway's last-second KO of Gaethje, UFC 300 | built |
| 9 | — | Fedor | paused |
| 10 | — | First two-division champion | paused |

## 3. Deep Space Daily, series 2 — not started (page already has 20 reels)

Engine: `reels/dsd/make.py` (keeps its own cinematic style, `reels/dsd/shell.html` / `LEARNINGS.md`). Series 1 already runs 01-20. Per the owner's Dec 13 scope update, this queue is not started: Deep Space Daily already has 20 live reels, so it's lower priority than continuing Map Mysteries. Planned order when resumed: Weird worlds, then Cosmic monsters, then Deep time.

| # | Group | Topic | Status |
|---|---|---|---|
| — | — | — | not started |

## Notes for whoever reviews this

- Every reel: web fact-checked script, Kokoro TTS, Parakeet word alignment, code-drawn animation (no stick figures), a quiet consistent music bed (no loud whooshes), ffmpeg mastered to -14 LUFS, and a QA contact sheet confirming captions stay clear of the bottom 20% and the right-side button column.
- First frame doubles as a movie-poster-style opening frame for every reel.
- Call to action is always like / follow / share / comment / come back tomorrow — never "subscribe".
- No personal names, emails, photos or locations anywhere (reels, files, captions, commits). Git author on this branch is a neutral bot identity, not the owner's.
- Build continues in posting order, pushing every 3 reels so nothing is lost if usage runs low.
- Map Mysteries #22+ topics come from `studio/planner/map-mysteries.md` on `claude/reel-studio-engine`; each is fact-checked fresh and checked against everything already built on any page before it's scripted.
