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
