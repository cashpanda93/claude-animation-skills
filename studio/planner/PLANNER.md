# Reel planner: the "brain" for all 10 pages

This folder plans what every page posts next. Builders (the Duet build thread and Claude Code sessions) read it before each build.
It plans topics, not scripts. Every topic is a **draft** until it is re-checked and built.

Snapshot written Dec 13, 2026. Builders update the status columns in the page files as they go.

## Files

| Page | File | Planned numbers |
|---|---|---|
| Map Mysteries | `map-mysteries.md` | #1-#100 |
| Upgrade Daily | `upgrade-daily.md` | #13-#100 (#13-#20 suggested) |
| Invented Daily | `invented-daily.md` | #13-#100 (#13-#20 suggested) |
| Little Big Facts | `little-big-facts.md` | #21-#100 |
| Mindblown Minute | `mindblown-minute.md` | #21-#100 |
| The Food Files | `the-food-files.md` | #21-#100 |
| Strange But True | `strange-but-true.md` | #21-#100 |
| MMA in 30 Seconds | `mma-in-30-seconds.md` | #21-#100 |
| Deep Space Daily | `deep-space-daily.md` | #21-#100 |
| Forgotten History Daily | `forgotten-history-daily.md` | #21-#100 |

Each topic row has: number, slug, working title, one-line angle, builder, status.

## Status snapshot (Dec 13, 2026)

| Page | Built | Next number | Planned builder for next | Posts covered through |
|---|---|---|---|---|
| Map Mysteries | 0 (page goes live Dec 19) | #1 | Claude Code (Map session) | none yet |
| Upgrade Daily | #1-#12 | #13 | Duet | Dec 24 |
| Invented Daily | #1-#12 | #13 | Duet | Dec 24 |
| Little Big Facts | #1-#12 | #13 | Duet | Dec 24 |
| Mindblown Minute | #1-#12 | #13 | Duet | Dec 24 |
| The Food Files | #1-#12 | #13 | Duet | Dec 24 |
| Strange But True | #1-#12 | #13 | Duet | Dec 24 |
| MMA in 30 Seconds | #1-#20 | #21 | Claude Code | Dec 31 |
| Deep Space Daily | #1-#20 | #21 | Claude Code | Jan 1 |
| Forgotten History Daily | #1-#13 (#14-#20 in progress) | #21 | Claude Code (History session) | Dec 22 (#11-#13 awaiting approval) |

The live numbers are in the newest status file in the Drive hub's "05 Dashboard" folder. If it differs from this table, it wins.

## Post-date formulas

- Six newer pages and Forgotten History: reel #N posts on Dec 12+N (#20 = Jan 1, #100 = Mar 22, 2027).
- MMA in 30 Seconds: reel #N posts on Dec 11+N (#20 = Dec 31).
- Deep Space Daily: reel #N posts on Dec 12+N (#20 = Jan 1).
- Map Mysteries: goes live Dec 19 with 20 reels scheduled from day one; reel #N posts on Dec 18+N.
- Slots (ET): Upgrade 6 AM, Invented 10 AM, MMA 4 AM, History 4 AM, Little Big Facts 8 AM, Mindblown 12 PM, Deep Space 2 PM, Map Mysteries 4 PM, Food Files 6 PM, Strange But True 9 PM.

## Build pool vs scheduling (owner's rule)

- **Goal by Jan 8, 2027:** up to 100 reels per page **built and stored in the Drive hub pool**. They do not all need to be live or scheduled.
- **Scheduling window:** Facebook posts are scheduled at most **30 days** ahead of their post date, drawn from the pool. Nothing is scheduled further out than that.
- **Evergreen first for the pool:** later pool reels favour evergreen topics. Topics tagged `[timely]` are built close to their post date.
- **Re-check before scheduling:** just before a pooled reel is scheduled, check it is still accurate and relevant. Swap it for another pooled reel if not.

## Builder split

- Six newer pages: the **Duet** build thread builds through #20, then the near-term numbers (#21-#50). #51-#100 are planned for **Claude Code**.
- Map Mysteries: the Map Mysteries **Claude Code** session builds #1-#20; #21+ is planned for Claude Code.
- MMA, Deep Space and Forgotten History: #21+ planned for **Claude Code**. History #14-#20 is built by its own Code session.
- **From Jan 8, 2027, all building moves to Claude Code.**
- **Idle-builder rule:** a builder with spare capacity takes the lowest unbuilt number on the page with the fewest days covered, whatever the builder column says, and writes its name in that row before starting.

## Status values and the re-check step

Every topic row has a status:
- `draft`: planned, not yet re-checked.
- `confirmed`: re-checked just before build (see below) and the facts verified.
- `built`: the mp4 is in the Drive hub pool.

**Re-check before build** (every topic, every time):
1. Read the newest feedback digest ("03 Daily digests") and "01 Inbox for Claude" first, as the feedback loop requires.
2. Search the web for the topic: are the facts still right, is there new news that changes it, and is the topic getting attention now?
3. Check it doesn't repeat a reel already built on any page.
4. If it is stale, wrong, repeated or the digest says this format is failing, swap or rewrite it and note why in the row.
5. Mark it `confirmed`, then build.

**Re-check before scheduling:** a lighter version of the same check (facts still right, nothing has made it outdated or insensitive).

## Rolling plan, forever (owner's rule)

When any page reaches its **95th** built reel, the planner plans that page's next 100 (#101-#200), and so on (#195 plans #201-#300). Each new block:
- starts from the page's latest digests: double down on formats that win, retire formats that failed 3 times in a row,
- leans evergreen for the pool, keeps timely topics for near-date builds,
- avoids anything already built on any page,
- follows every rule in this file.

Don't plan further ahead than that: plans go stale.

## Rules every topic follows

- Accurate and fact-checkable. Every claim is checked on the web before the script is locked. Contested claims are framed as contested.
- Suited to the page's audience (Little Big Facts is for kids 4-10).
- Series and cliffhangers where they fit naturally ("Part 1 of 2", "True Size part N").
- Call to action: like, follow, share, comment, and come back tomorrow. Never "subscribe".
- No sensitive topics (no gore, self-harm, drug scandals, tragedies told for shock).
- No medical advice. Upgrade Daily gives a source and an evidence badge (strong / mixed / early) for each claim, never medicine doses, and ends with a not-medical-advice line.
- MMA: unofficial, not affiliated with the UFC, no fighter likenesses.
- The owner's identity never appears anywhere: no name, email, photo or location in reels, captions, files, folders or commits.

## Approvals (owner's rule)

- Until all 10 pages each have 20 reels scheduled: the owner approves each set of reels as now.
- After that: the owner approves **one weekly batch**.
- Anything that publishes or costs money needs the owner's yes.

## Target length per page (to drive views)

Facebook removed the 90-second cap on reels in 2025 and now treats all page videos as reels (TechCrunch, Jun 17, 2025).
A study of 5.8 million organic Facebook reels found engagement rises with length: 0.10% at 1-30 s, 0.18% at 30-60 s, 0.22% at 60-120 s, 0.25% at 120-180 s; average views rose from about 500 to about 1,570 (Socialinsider, 2025). This is a correlation across all pages, not proof that longer is better for ours.
Retention guides say short (15-30 s) holds attention best, and explainers need about 45 s or more to land; aim for 60%+ retention (Opus, 2025).
About 47% of Facebook's audience is 35+ (Buffer / Statista, 2025), the group most willing to watch longer story-led videos.

So: go longer only where the story earns it, because completion rate is our first target.

| Page | Band | Target | Topic types that earn the longer cut | Why |
|---|---|---|---|---|
| Forgotten History Daily | Longer | 75-120 s | Whole lives, mysteries, multi-step events (one-moment stories 60-80 s; trim over 130 s) | Story-led history holds older viewers; current reels already run 87-148 s |
| Strange But True | Longer | 60-90 s | Mysteries with a reveal at the end: 75-90 s | Unsolved stories hold viewers to the reveal; current reels 59-66 s |
| Deep Space Daily | Medium-long | 55-75 s | "What if" and deep-time stories up to 90 s | Cinematic awe content; current reels about 58-61 s |
| Invented Daily | Medium | 45-60 s | Invention stories (people, accidents, rivalries) up to 75 s | How-it-works needs ~45 s; stories hold longer |
| Upgrade Daily | Medium | 45-65 s | Myth-checks with several studies: 55-70 s | Evidence badges and sources need time |
| Map Mysteries | Medium | 35-60 s | Other worlds and border stories 50-70 s; quizzes 25-35 s | Quizzes are best short; stories need the map to move |
| The Food Files | Medium | 40-55 s | Origin legends 55-70 s | Science explainers land at ~45 s |
| Mindblown Minute | Short-medium | 35-55 s | None over 60 s | The name promises a minute |
| MMA in 30 Seconds | Short | 30-35 s | Optional test: 1 in 10 rivalry or trilogy reels at 45-60 s, only if digests support it | The name promises 30 seconds |
| Little Big Facts | Short | 30-45 s | None | Kids 4-10 |

We have no completion data for our own niches yet. Treat these as starting points: change one variable at a time and let each page's 48-hour digest numbers decide.

Sources:
- https://techcrunch.com/2025/06/17/facebook-announces-that-all-videos-on-its-platform-will-soon-be-shared-as-reels
- https://www.socialinsider.io/blog/how-long-can-a-video-be-on-facebook/
- https://www.opus.pro/blog/ideal-facebook-reels-length-format-retention
- https://buffer.com/resources/facebook-statistics/

## Constraints to plan around

- Facebook allows about 20 scheduling actions per day per account; moving a post costs actions. That is why the pool is built ahead and scheduled in 30-day windows.
- Drive storage is about 6.5 GB. 800 more reels at about 6 MB each is about 4.8 GB, so the agreed purge applies: reels live 14+ days are removed from Drive.
- Drive uploads above about 7 MB need shrinking first.
