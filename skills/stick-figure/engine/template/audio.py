# Sound for this reel: the shared soft palette in engine/tools/softsound.py (read its header for the rules).
# List a few cues against the word times (audio/words_new.json): a 'sub' on frame 1, a 'ping' on a big fact,
# a 'whoosh' into a new section, and one or two 'reveal's (the bed dips, then a swell blooms on the word).
# At most one story effect every 3 s; the call-to-action pops and the 'tomorrow' shimmer are added for you.
# Don't put a whoosh on every cut: owners found that annoying on two channels.
import sys, os
sys.path.insert(0, os.environ['ENGINE_TOOLS'])   # make.sh sets it to engine/tools
from softsound import build, word_time as w  # noqa: E402

build(mood='warm', cues=[            # moods: warm, history, awe, dark, tense
    (0.0, 'sub'),                    # opening bloom under the hook
    (3.05, 'ping'),                  # the patch lifts: the eye is fine
    (13.95, 'ping'),                 # the explainer fact
    (18.45, 'whoosh'),               # into the sneak-up
    (28.05, 'reveal'),               # the twist
    # word-anchored instead of hard-coded seconds: (w('fine'), 'ping')
])
