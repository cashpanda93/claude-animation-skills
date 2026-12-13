# Code buffer: build status

Built by a Claude Code session using this session's weekly usage, working through the three queues the owner assigned. Nothing here is scheduled or posted; the owner approves every reel in Claude Duet, and Muse schedules. Engine, page configs and style notes come from `claude/reel-studio-engine`, `claude/dreamy-curie-t3pum8` (Deep Space Daily) and `claude/determined-franklin-bmr5he` (MMA in 30 Seconds). A separate Claude Duet thread builds the six newer studio pages (Upgrade Daily, Invented Daily, Little Big Facts, Mindblown Minute, The Food Files, Strange But True) and Forgotten History Daily stays paused until about Dec 20 — neither is touched here.

Each page folder holds one subfolder per reel, numbered in posting order, each with the finished `.mp4` (re-encoded under 7 MB) and a `package.md` (title, length, caption with hook + question + hashtags, script with timings, facts and sources, automatic QA checks). `engine-changes/` holds the Reel Studio engine files this build added (new mascot, new background style, new page config) so they can be merged into `claude/reel-studio-engine`.

## 1. Map Mysteries (new page, live after Dec 19, 4:00 PM ET slot)

Engine: `studio/make.py` (Reel Studio). Mascot: Atlas, a spinning globe. Voice: Kokoro `bf_isabella`. Palette: ocean blue and parchment. Target: 21 reels, map comparisons / strange places and borders / map quizzes / Mars and other worlds.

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

**All 21 Map Mysteries reels are built.** Queue 1 is complete.

## 2. MMA in 30 Seconds, series 2 (from Jan 1)

Engine: moves from the series-1 stick-figure kit to `studio/make.py` for series 2 (no stick figures), per `studio/pages/mma-in-30-seconds.json`. Checked `claude/determined-franklin-bmr5he` first: series 1 holds 20 reels (couture-43, first-womens-fight, gracie-shamrock, griffin-bonnar, holm-rousey, jimmerson-one-glove, jon-jones-youngest, khabib-retires, liddell-ortiz, masvidal-askren, mcgregor-aldo, ngannou-road, nunes-two-belts, serra-gsp, silva-sonnen, ufc-100, ufc-history, ufc-wwe-tko, ufc12-weight-classes, ufc205-msg, why-octagon); none of them overlap this queue's 10 topics. Engine additions this build: an `octagon` mascot (red-and-white cage badge, in `studio/mascots.py`) and a `cage` chain-link background style (in `studio/core/look.py`), both saved under `engine-changes/` for merging into `claude/reel-studio-engine`.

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
| 9 | — | Fedor | queued |
| 10 | — | First two-division champion | queued |

## 3. Deep Space Daily, series 2 (from Jan 2)

Engine: `reels/dsd/make.py` (keeps its own cinematic style, `reels/dsd/shell.html` / `LEARNINGS.md`). Series 1 already runs 01-20. Order: Weird worlds, then Cosmic monsters, then Deep time.

| # | Group | Topic | Status |
|---|---|---|---|
| — | — | — | queued |

## Notes for whoever reviews this

- Every reel: web fact-checked script, Kokoro TTS, Parakeet word alignment, code-drawn animation (no stick figures), a quiet consistent music bed (no loud whooshes), ffmpeg mastered to -14 LUFS, and a QA contact sheet confirming captions stay clear of the bottom 20% and the right-side button column.
- First frame doubles as a movie-poster-style opening frame for every reel.
- Call to action is always like / follow / share / comment / come back tomorrow — never "subscribe".
- No personal names, emails, photos or locations anywhere (reels, files, captions, commits). Git author on this branch is a neutral bot identity, not the owner's.
- Build continues in posting order, pushing every 3 reels so nothing is lost if usage runs low.
