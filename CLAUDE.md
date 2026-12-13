# Reel rules

These apply to every reel made in this repo: any skill, any channel, any session.

## Every reel is better than the last: the quality loop
Follow `playbook/README.md` for every reel. In short:
1. **Before:** `bash kit/playbook_sync.sh`, then read `playbook/STANDARDS.md`, `playbook/TRENDS.md` (refresh it if older than 14 days) and `playbook/.synced/ALL_NOTES.md` (what every session has learned). Pick the one improvement this reel makes over the channel's last one and say it in your plan.
2. **After:** `python3 kit/reel_qa.py <reel.mp4> --channel <channel> --log`, look at the contact sheet, fix every FAIL, then fill in the retro and scorecard in `playbook/notes/<channel>.md` and commit it with the reel on your own branch.
3. **After posting:** when the owner shares audience numbers, add them to the retro and let them overrule opinion in the next reel.

`playbook/STANDARDS.md` is the bar: hook on frame 1, a new visual every 1.5 to 4 s depending on format, safe-area captions with highlighted key words, -14 LUFS, a fact-checked script.

## Every reel ends with a call to action
A spoken line asking viewers to like, follow, share and comment, and to come back tomorrow (never say "subscribe"), with an end card whose badges pop in on the spoken words, and a caption for that line. Vary the wording each reel. No exceptions unless the owner says otherwise for a specific reel.
- stick-figure: automatic (`cta.json`, see `skills/stick-figure/SKILL.md`).
- Other engines: build the same end card in the scene; keep it out of the bottom 20% and the right-side button column.
- Keep "like if / share if" bait out of the post caption; the call to action lives in the video.

## "Status update" rule
Whenever the owner types "status update" in a session, reply in a few short lines with (1) what you are working on right now and (2) what is queued next for you. Include whether anything is paused or waiting on someone. Keep personal details (names, emails, locations) out of the reply and out of any file.
