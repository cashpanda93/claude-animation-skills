# Reel standards

The bar every reel must meet, any skill or channel. Each rule says where it came from. Last updated 2026-12-12.
`kit/reel_qa.py` checks the measurable ones automatically.

## Opening (the first 3 seconds decide the reel)
- **Hook on frame 1**, no title card, date or logo first. The first spoken line states the surprising thing (stakes, a number, a contradiction). Big on-screen text and motion from the first frame. *(UFC series PLAN; Deep Space brief; TRENDS 2026-12)*
- **The hook must pay off**: the reel answers exactly what the hook promised. A bait hook loses the viewer and Meta's relevance surveys. *(TRENDS 2026-12)*
- **First visual change within 3 s.** *(QA; Forgotten History retro: first cut at 5.4 s was too slow)*

## Pacing
- **A new visual every 1.5 to 2.5 s in shorts (under 45 s), every 3 to 4 s in explainers (45 to 95 s), never more than 5 s on one shot in any format.** A "new visual" can be a cut, a reveal, a big label or a camera move to a new subject. *(UFC PLAN; Deep Space brief; Forgotten History retro: 7.4 s average shot was too slow)*
- One idea per sentence, short sentences. Cut words before cutting visuals.
- No dead air: no pause over 1 s before the ending.

## Length
- Only as long as the story needs. Default targets: shorts 26 to 30 s (about 80 words), explainers about 60 s (140 to 160 words). Long form (90 s+) only when the owner asks; it must hold the same pacing. *(UFC PLAN; Deep Space brief; TRENDS 2026-12)*

## Captions and text
- Burned-in captions, large, 1 to 4 words at a time, key word highlighted (yellow or red), timed to the word. *(all three sessions)*
- On-screen labels on every key name and number (max 5 words, huge and bold).
- **Safe area:** keep faces, text and key props out of the bottom 20% and the right-side button column, inside x 100 to 980, y 220 to 1500 on 1080x1920. *(stick-figure SKILL; Deep Space brief)*
- No em dashes on screen.

## Sound
- Voice clearly on top; music ducked under it; effects only on big beats. Master at -14 LUFS integrated, true peak at or below -1 dBTP. *(UFC PLAN; stick-figure make.sh)*
- **Soft palette, few effects** (owner: whooshes "annoying", effects "too loud and jarring", on two channels): one fixed set of soft sounds with gentle attacks (sub, whoosh, ping, swell, tick, pop, shimmer). No booms, glitches, buzz or raw-noise whoosh on every cut. Loudest effect at least 6 dB under the voice peak; at most one story effect every 3 s; a calm pad bed about 20 dB under the voice, no rhythmic pulse. One or two reveals per reel: the bed dips for 0.75 s, then a swell on the word. Master with one fixed gain plus an oversampled limiter (no loudnorm pumping). *(Deep Space LEARNINGS A1-A5; stick-figure `engine/tools/softsound.py`)*

## Facts
- Every claim source-checked before the script is locked. Correct the brief when it is wrong and tell the owner. Hedge what is uncertain ("scientists think", "so far"). *(all three sessions)*
- No real logos, real footage or realistic likenesses of real people. Add "Unofficial, not affiliated with ..." to captions where a brand is the topic. *(UFC PLAN)*

## Ending
- **Every reel ends with the call to action**: a spoken line asking viewers to like, comment, share and subscribe (or follow: the channel's verb), with an end card whose four badges pop in on the spoken words. Required unless the owner says otherwise for a specific reel. *(owner's standing rule, 2026-12-12; stick-figure engine does it automatically, see `skills/stick-figure/SKILL.md`)*
- Before the call to action, close on a line that echoes the hook (so a replay loops cleanly) and one genuine question viewers can answer in the comments. *(UFC PLAN; Deep Space brief)*
- Keep "like if / share if" bait out of the post caption; the call to action lives in the video. *(Deep Space CLAUDE.md)*

## Before handing over
- `python3 kit/reel_qa.py <reel.mp4> --channel <channel> --log`: no FAILs; every WARN fixed or explained in the retro.
- Look at the contact sheet and the frames around every flag, at full size for the busiest moments.
- Fill in the retro (see `README.md`).
