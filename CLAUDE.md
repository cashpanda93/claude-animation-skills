# Reel rules

Every reel built from this repo (any skill, any topic, any channel) ends with a call to action. No exceptions unless the owner says otherwise for a specific reel.

- **Facebook channels (Deep Space Daily):** Like, Follow, Share, Comment, plus "come back tomorrow"; say "follow", never "subscribe"; vary the wording; about 4-5 s; then loop back to the opening frame. Built into `reels/dsd/shell.html` (series engine; read `reels/dsd/LEARNINGS.md` before each reel).
- **Other channels:** like, comment, share and subscribe, as below.

- **Voice:** the last line of the script is the CTA, spoken after the payoff or closing question, e.g. "Like, comment, share, and subscribe for more <channel name>." Keep it under ~4 seconds.
- **Visual:** an end card for that last line: four pills, Like, Comment, Share, Subscribe, each with its icon, popping in as its word is spoken (take the word times from `kit/words.py`), with a small final punch on Subscribe. Keep it in the safe area: away from the bottom 20% of the frame and the right-side button column.
- **Caption:** the CTA line gets a burned-in caption like every other line.
- **Reference:** `reels/olympus-mons/scene.html`, beat 15, is a working end card to copy.

When writing a Facebook or Instagram caption for a reel, keep the caption itself free of "like if / share if" bait; the CTA lives in the video.

# Session rules

- **"status update":** when the owner types "status update" in a session, reply in a few short lines with (1) what you are working on right now and (2) what is queued next.
- Never put the owner's name, email or location in anything (commits, files, captions, messages).
