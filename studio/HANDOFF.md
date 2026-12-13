# Reel Studio handoff

Notes for whoever runs Reel Studio next (build threads, Claude Code sessions, the coordinator). Other sections get added here as the work moves to Claude Code.

## Command central status file

Folder: "05 Dashboard" in the Reel Studio hub (Drive folder id 1ZkgsrbknA2gpIk6bgkyOfIJmdaR_DTWf).
Command central (the owner's phone dashboard) reads the newest status file in this folder every 2 minutes and draws everything from it. The page only reads. It never writes to Drive.
Anyone on the team (coordinator, build threads, Claude Code sessions) can drop a new status file whenever something changes. Old files can stay; the page uses the newest.

### How to add a status file
1. Copy the newest YYYY-MM-DD-HHMM-status.json in this folder, change what moved, and set "updated" to now (UTC).
2. Name it YYYY-MM-DD-HHMM-status.json (UTC time). The page picks the name that sorts last.
3. Upload it here as plain text (contentMimeType text/plain, disableConversionToGoogleType true). Never as a Google Doc.
4. Never put dashboard files in 02 Inbox for Muse: Muse's watcher wakes on every new file there.

### Writer rules (the Drive reader escapes some characters)
- Valid JSON, UTF-8. No backslashes anywhere, so no escaped quotes or line breaks inside strings. Use curly quotes and apostrophes if needed.
- No personal names, emails, photos or locations of the owner. Write "the owner" or "you".
- Only real numbers. If something isn't known yet, leave it out or say no data yet.

### Fields
```
schema         "command-central-status/1"
updated        ISO time in UTC, e.g. 2026-12-13T04:58:00Z. Shown as "Updated ..." in ET.
updatedBy      who wrote the file, e.g. "Claude, dashboard thread"
headline       one or two sentences at the top of the page
watcher        one line about Muse's watcher
chart          {labels: [3 column names], note: text under the catch-up chart}
pages[]        {name, color (#hex), slot ("2:00 PM"), live (posts live now), plan ([3 numbers, one per chart column]),
                fbId (digits only, or ""), meta (one line), delayed (true if not created yet),
                queue[]: {date, title, file, status, reel (optional key of a reel in reelsToApprove)}}
approvals[]    "Waiting on you" cards: {title, text, tone, goto}
days[]         "Next two days": {label ("Sun Dec 13"), rows[]: {time, page, text, status, goto (optional)}}
flags[]        {title, text, tone, goto}
rules[]        {title, text}
next[]         {who ("You" | "Claude" | "Muse"), items[]: {text, goto}}
reelsToApprove[] {key, page, title, seconds (number or null), postsAt, driveId (Drive file id of the mp4, or ""),
                caption, hashtags, note}

status values  sched, wait (needs approval), retry, queued, paused, flag, live, build, held, notset, ok (approved)
tone values    red, yel, blue, teal (teal flags don't count as open)
goto values    "" (not tappable), review, schedule, flags, pages, reel:<key>, page:<page name>
```

Reels to approve are watched through their Drive link, so a new reel needs only a new status file, not a page republish.

## Build and upload the next reel (from Jan 8, Claude Code sessions)

Pages on this engine: Upgrade Daily, Invented Daily, Little Big Facts, Mindblown Minute, The Food Files, Strange But True. Reel #N of these pages posts on Dec 12 + N (reel #11 posts Dec 23). As of Dec 13, all six are built and in Drive through #11. Map Mysteries (Atlas globe, bf_isabella) has no page file yet; it starts after the page exists.

### 1. Pick the reel
- `playbook/topics/<page>.md` lists every reel: number, slug, title, status (built or planned). Take the lowest planned number. Round-robin across pages, the page with the fewest days covered first.
- If the list runs out, add new topics there first. Read `playbook/notes/<page>.md` (what worked, what got corrected) and the newest daily digest in hub folder 03 before choosing.

### 2. Write it
- Copy the newest reel folder for that page: `studio/reels/<page>/<slug>/` holds `reel.json` (lines, headlines, caption, hashtags, tease, facts with sources) and `scene.py` (a SHOTS dict of drawings).
- Fact-check every claim against a primary or trusted source and list it in `facts`. Upgrade Daily: an evidence badge on each claim, no medicine doses, keep the "Not medical advice" line. Little Big Facts: gentle, for kids 4 to 10.
- House rules are in `studio/README.md` and `playbook/STANDARDS.md`: poster first frame, captions clear of the bottom 20% and right column, shots under about 5 s, soft sound, CTA like/follow/share/comment/come back tomorrow, never "subscribe", caption = hook + one question + 3-4 hashtags.

### 3. Build and check
```
source /home/claude/venv/bin/activate        # first time: bash studio/setup.sh, then bash kit/setup.sh --voice
python studio/make.py <page> <slug> --no-render --stills   # quick check
python studio/make.py <page> <slug> --workers=4             # full render
```
Look at `studio/out/<page>/<slug>/qa.jpg`, `poster.png`, `checks.txt` and `audio-qa.txt` (target -14 LUFS, -1 dBTP). Known engine issues: the poster can show the first caption chip, and a sound cue within about 3 s of another is dropped. kit/reel_qa.py can warn about shot length when shots are fine.

### 4. Upload to Drive
- Re-encode to fit the connector cap: `bash studio/fit7.sh studio/out/<page>/<slug>/<file>.mp4 /tmp/<name>.mp4`.
- Name files `YYYY-MM-DD-<page>-NN-<slug>.mp4` and `YYYY-MM-DD-<page>-NN-package.md` (date = upload day, NN = reel number, two digits).
- Upload both to the page folder under "04 Reels". Upload by file reference (sha256 plus path), not typed base64. The Claude Duet Drive tool only accepted file references from paths under /home/user.

| Page | 04 Reels folder id |
|---|---|
| Upgrade Daily | 1CdfY4qUYtmLpmljYiK_fAI2gvStwOGCN |
| Invented Daily | 1nDsbwzKwfdGlwsBZQDXozQGNQ4P-9sE3 |
| Little Big Facts | 1x9pJKMsJiOM9I0EpUlhnew5oa1OVPnBY |
| Mindblown Minute | 1NVv6RNhZvQ7_KJ5kXy3y621eRC179t5f |
| The Food Files | 1kLFXjYexrbwIElFuI7dhy2urZ6Z5luf8 |
| Strange But True | 1kDKZMfg-tAdv0s5ZgsgqPglytBdcfGn8 |

- If the session has no Drive tool, push the re-encoded mp4 and package note to a `deliveries/<page>` branch and tell the coordinator, who copies them to Drive.
- Upload each reel as soon as it is built, before starting the next build.

### 5. Hand off
- Mark the topic `(built)` in `playbook/topics/<page>.md`, add a short retro to `playbook/notes/<page>.md`, commit the reel folder and both files.
- Report the Drive link and length. The owner approves in groups; the coordinator then writes the manifest to "02 Inbox for Muse". Never schedule or post, and never write to 02 yourself.
- Stop and report at any usage or spending limit. Don't work around it.
