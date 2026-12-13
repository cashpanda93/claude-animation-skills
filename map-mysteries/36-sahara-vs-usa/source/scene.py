"""Map Mysteries #36: The Sahara vs the United States. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
SAND = '#D9A86C'
GREEN = '#6FA85A'
WHITE = '#FFFFFF'


def S(v):
    return max(.001, v)


def us_blob(g, x, y, s=1.0, a=1.0, col='#4A6A8A'):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-230, -40), (-150, -70), (0, -80), (160, -50), (230, 10),
                (150, 70), (-40, 90), (-180, 60)])
        g.fill(col)


def sahara_blob(g, x, y, s=1.0, a=1.0, col=SAND):
    with g.at(x, y, S(s), 0, a):
        g.poly([(-210, -30), (-120, -60), (40, -55), (190, -10), (200, 40),
                (80, 70), (-100, 65), (-200, 20)])
        g.fill(col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # Sahara vs the US
    us_blob(g, CX, 900, 1.0, a=.5)
    sahara_blob(g, CX, 900, 1.0, a=.85)
    mascots.draw(g, 'atlas', CX + 260, 700, 120, I.t, 'wow')


def s1(g, u, I):   # Sahara over the US map
    us_blob(g, CX, 900, 1.0, a=.6)
    p = ease_out(prog(u, .1, 1.0))
    sahara_blob(g, CX, 900, lerp(.3, 1.0, p), a=.85)


def s2(g, u, I):   # coast to coast coverage
    us_blob(g, CX, 900, 1.0, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    with g.clip_rect(80, 820, int(820 * p), 180):
        sahara_blob(g, CX, 900, 1.0, a=.9)


def s3(g, u, I):   # 9.2 million square km
    sahara_blob(g, CX, 900, 1.0, a=.6)
    p = ease_out(prog(u, .1, 1.2))
    with g.at(CX, 680, 1):
        g.counter(0, 0, 0, 9.2, p, '{:.1f}M KM2', 40, PARCH)


def s4(g, u, I):   # bigger than the lower 48
    us_blob(g, CX, 900, .9, a=.5)
    sahara_blob(g, CX, 900, 1.05, a=.7)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 680, 260, 48, OCEAN, 'LOWER 48', PARCH, 18, a=clamp(p * 2))


def s5(g, u, I):   # roughly tied with China
    sahara_blob(g, CX - 150, 900, .7, a=.8)
    p = ease_out(prog(u, .1, 1.0))
    sahara_blob(g, CX + 150, 900, lerp(.3, .68, p), a=.5, col=ACCENT)
    g.pill(CX + 150, 680, 180, 44, OCEAN, 'CHINA', PARCH, 18, a=clamp(p * 2))


def s6(g, u, I):   # spans ten different countries
    sahara_blob(g, CX, 900, 1.0, a=.6)
    p = ease_out(prog(u, .1, 1.2))
    for i in range(10):
        a = clamp(p * 11 - i, 0, 1)
        ang = i * math.tau / 10
        g.circle(CX + math.cos(ang) * 190, 900 + math.sin(ang) * 90, 9)
        g.fill(PARCH, a)


def s7(g, u, I):   # wasn't always a desert
    sahara_blob(g, CX, 900, 1.0, a=.5)
    g.qmark(CX, 700, 90, PARCH, a=.4 + .2 * math.sin(I.t * 3))


def s8(g, u, I):   # once green, with lakes
    p = ease_out(prog(u, .1, 1.0))
    sahara_blob(g, CX, 900, 1.0, a=.3)
    sahara_blob(g, CX, 900, 1.0, a=clamp(p * 2), col=GREEN)
    for i in range(3):
        aa = clamp(p * 5 - i, 0, 1)
        g.ellipse(CX - 120 + i * 120, 920, 70, 30); g.fill(ACCENT, aa * .8)


def s9(g, u, I):   # Earth's orbit dried it out
    p = ease_out(I.at('out.', .8))
    sahara_blob(g, CX, 900, 1.0, a=.5, col=GREEN if p < .5 else SAND)
    with g.at(CX, 700, S(1 + .1 * math.sin(I.t * 2))):
        g.circle(0, 0, 30); g.fill(PARCH, .6)


def s10(g, u, I):  # largest hot desert on Earth
    sahara_blob(g, CX, 900, 1.1, a=.85)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 680, 280, 50, OCEAN, '#1 HOT DESERT', PARCH, 18, a=clamp(p * 2))


def s11(g, u, I):  # one desert, nearly a continent
    us_blob(g, CX, 900, 1.0, a=.4)
    sahara_blob(g, CX, 900, 1.0, a=.9)
    p = ease_out(prog(u, .1, 1.0))
    g.pill(CX, 680, 300, 48, OCEAN, 'NEARLY A CONTINENT', PARCH, 16, a=clamp(p * 2))


def s12(g, u, I):  # cta
    sahara_blob(g, CX, 950, .8, a=.3)
    mascots.draw(g, 'atlas', CX, 1000, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
