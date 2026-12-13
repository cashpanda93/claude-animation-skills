# The quality loop

Every animation session in this repo (any skill, any channel) follows the same loop, so each reel starts from everything the earlier reels taught, in every session, not just its own.

```
 sync ──> plan ──> build ──> QA ──> retro ──> (post) ──> audience numbers
   ^                                  │                        │
   └──────── next reel ◄──────────────┴────────────────────────┘
```

## Before each reel (5 minutes)
1. **Sync.** `bash kit/playbook_sync.sh`, then read `playbook/STANDARDS.md`, `playbook/TRENDS.md` and `playbook/.synced/ALL_NOTES.md`. The last one has the retros from every session's branch.
2. **Trends check.** If `TRENDS.md` was last refreshed more than 14 days ago, refresh it (web search: what short-form explainers are getting reach now, on the channel's platform) and date every claim with its source. Platform numbers from blogs are directional, so label them that way.
3. **Pick the one improvement.** Take the "Change for the next reel" line from your channel's last retro (and any lesson from other channels that applies) and say in your plan how this reel does it. One concrete change per reel, kept, is how quality compounds.

## Build
Follow the skill (`skills/<style>/SKILL.md`) and `STANDARDS.md`. Where a standard and a skill disagree, the standard wins unless the user said otherwise.

## After each reel
4. **QA.** `python3 kit/reel_qa.py <reel.mp4> --channel <channel> --log` measures size, loudness, opening, pacing and dead air, writes a contact sheet, and appends a retro entry to `playbook/notes/<channel>.md`. Look at the contact sheet and at frames around every flag. Fix every FAIL before handing over; fix a WARN or write in the retro why it stays.
5. **Score and retro.** Fill in the scorecard (`SCORECARD.md`) honestly against the previous reel of the channel, and the three lines: better than last time, still weak, the one change for the next reel. Lessons that apply to every channel go under "Promote" in the entry.
6. **Commit the notes** on your own branch with the reel (`playbook: retro <reel>`). Never edit another channel's notes file: it lives on another branch and edits there cause conflicts.

## After posting
7. **Audience numbers beat opinions.** When the owner shares numbers (3-second hold, average watch time, completion, shares, follows), add them to that reel's retro. A hook, length or pacing choice that lost viewers is reversed in the next reel even if it scored well here.

## Keeping the standards current
- A lesson that shows up in two channels' retros, or that audience numbers back, gets promoted into `STANDARDS.md` with the date and where it came from. Promote by editing `STANDARDS.md` on your branch; the owner merges it to `main` with the reel PR.
- `STANDARDS.md` and `TRENDS.md` on `main` are the shared truth. `playbook_sync.sh` tells you when another branch has a newer version, so merge it in rather than diverge.

## Files
| File | What it holds | Who writes it |
|---|---|---|
| `STANDARDS.md` | The current bar every reel must meet | Any session, by promotion |
| `TRENDS.md` | Dated, sourced notes on what is getting reach now | The session that finds it stale |
| `SCORECARD.md` | How to score a reel 1 to 5 on seven things | Rarely changes |
| `notes/<channel>.md` | One retro per reel, newest last | That channel's session only |
| `../kit/reel_qa.py` | Automated checks and contact sheet | |
| `../kit/playbook_sync.sh` | Gathers every branch's notes | |
