# Reel rules

These apply to every reel made in this repo: any skill, any page, any session.

## Seven Facebook pages, one system
Every page's look, voice, length, mascot, call to action and end card live in `studio/pages/<page>.json`.
Read `studio/README.md` before making a reel for any page. New pages (Mindblown Minute, Strange But True,
Little Big Facts, The Food Files) are built with `studio/make.py`. Deep Space Daily keeps `reels/dsd/`
(the cinematic baseline), MMA in 30 Seconds and Forgotten History Daily keep their engines until they move to the
studio's higher-standard look (no stick figures on new reels for any page except legacy re-sends).

## Privacy (owner's standing rule)
Never put the owner's name, email, photo, city or any personal detail in a reel, caption, file, folder name or commit.
Every page speaks only as the page.

## Every reel is better than the last: the quality loop
Follow `playbook/README.md` for every reel. In short:
1. **Before:** `bash kit/playbook_sync.sh`, then read `playbook/STANDARDS.md`, `playbook/TRENDS.md` (refresh it if older than 14 days) and `playbook/.synced/ALL_NOTES.md` (what every session has learned). Read the latest feedback digest in the Drive hub's "01 Inbox for Claude" and "03 Daily digests". Pick the one or two changes this reel makes over the page's last one and say them in your plan.
2. **After:** look at the QA contact sheet and `checks.txt`, fix every FAIL, then fill in the retro and scorecard in `playbook/notes/<page>.md` and commit it with the reel on your own branch.
3. **After posting:** when audience numbers arrive (daily digest), add them to the retro and let them overrule opinion in the next reel.

`playbook/STANDARDS.md` is the bar: hook on frame 1, a new visual every 1.5 to 4 s depending on format, safe-area captions with highlighted key words, -14 LUFS, a fact-checked script.

## Every reel ends with a call to action
Facebook pages: Like, Follow, Share, Comment, plus "come back tomorrow". Say "follow", never "subscribe". Vary the wording.
The end card's four badges pop in on the spoken words; the line gets a caption; keep it out of the bottom 20% and the right-side button column.
- studio: automatic (page config `cta`).
- Deep Space: built into `reels/dsd/shell.html` (read `reels/dsd/LEARNINGS.md` before each reel).
- stick-figure: automatic (`cta.json`, see `skills/stick-figure/SKILL.md`).
Keep "like if / share if" bait out of the post caption; the call to action lives in the video.
The post caption is: one-line hook, one genuine question, 3-4 hashtags. Note the AI-content label for scheduling.

## Sound
One soft palette for every page (sub, whoosh, ping, swell, tick, pop, shimmer); no booms, glitches or loud whooshes.
Effects at least 6 dB under the voice, calm pad bed about 20 dB under it, master -14 LUFS, true peak at or below -1 dBTP.
