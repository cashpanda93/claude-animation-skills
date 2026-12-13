# Reel Studio engine

One engine for all seven faceless Facebook pages. Each page has its own look, mascot, voice, length, call to action and end card, set in `pages/<page>.json`. Each reel is a folder with a script (`reel.json`) and its drawings (`scene.py`).

The three earlier engines (Deep Space Daily, MMA in 30 Seconds, Forgotten History Daily) stay in the repo and keep making those pages' reels. The four new pages use this engine.

## Make a reel

```
source /home/claude/venv/bin/activate
python studio/make.py <page> <reel>            # full render
python studio/make.py <page> <reel> --no-render --stills   # quick check: timings + one still per shot
```

Output goes to `studio/out/<page>/<reel>/` (not committed): the mp4, `poster.png` (first frame), `qa.jpg` (contact sheet with the unsafe areas outlined in red), `package.md` (caption, hashtags, AI-label note, script with timings, facts with sources, checks), `checks.txt` and `audio-qa.txt`.

## Pipeline

1. Script in `reel.json`: lines, a headline per line with `*accent*` words, optional sound cues on words, caption, hashtags, next-reel tease, facts with sources.
2. Kokoro voice per page (`core/voice.py`), cached per line. British voices use the en-gb lexicon.
3. Word timings from a speech-recognition pass (`kit/words.py`), which also prints a pronunciation check.
4. Frames drawn with Cairo (`core/gfx.py`, `core/look.py`, `mascots.py`), 1080x1920 at 30 fps, in parallel workers, encoded with x264.
5. A synthesised music bed and soft effects (`core/sound.py`), mastered to -14 LUFS and -1 dBTP.
6. QA contact sheet and package note.

## House rules built into the layout

- The first frame is the poster: headline, hero drawing and mascot, with no captions.
- Word-by-word captions sit around y 1330, clear of the bottom 20% (y > 1536) and the right button column (x > 955).
- Headlines are five words or fewer; the hook is six or fewer.
- Shots change at least every five seconds.
- The end card is the mascot waving with LIKE, FOLLOW, SHARE, COMMENT, then "new tomorrow" and the next topic. It loops back to the poster frame.
- Never "subscribe". No em dashes in scripts.
- Captions: hook, one question, 3-4 hashtags. Every reel is AI-assisted, so Muse applies Meta's AI-content label when scheduling.
- Nothing identifies the owner anywhere: no names, emails, photos or places.

## Setup on a fresh machine

`studio/setup.sh` installs the Python packages, copies the fonts and then points to `bash kit/setup.sh --voice`, which fetches the Kokoro and Parakeet models into `kit/models/` (not committed).

## Topics

`topics/<page>.md` holds each new page's first 20 topics with the source to check. Reel #1 of each page is made; the rest follow in order once the first reels are approved.
