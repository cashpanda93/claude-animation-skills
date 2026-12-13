"""Map Mysteries #27: Is the Caspian a Sea or a Lake? Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
FRESH = '#5CC8FF'
SALT = '#2E8B8B'
GOLD = '#FFD54A'
RED = '#D81E3A'


def S(v):
    return max(.001, v)


def water_blob(g, x, y, scale=1.0, col=ACCENT, a=.6):
    pts = [(-220, -140), (-80, -190), (110, -160), (210, -40),
           (180, 110), (40, 170), (-150, 140), (-230, 10)]
    pts = [(x + px * scale, y + py * scale) for px, py in pts]
    g.smooth(pts, close=True)
    g.fill(col, a)


def land(g, x, y, w, h, col=PARCH, a=.7):
    g.rrect(x - w / 2, y - h / 2, w, h, 16); g.fill(col, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # sea or lake?
    water_blob(g, CX, 850, 1.1)
    g.qmark(CX, 800, 90, PARCH, a=.5)
    mascots.draw(g, 'atlas', CX, 1180, 150, I.t, 'think')


def s1(g, u, I):   # looks like a sea
    water_blob(g, CX, 850, 1.1, col=SALT)
    p = ease_out(prog(u, .1, 1.0))
    for i in range(6):
        a = clamp(p * 8 - i, 0, 1)
        ang = i * 1.1
        g.star(CX + math.cos(ang) * 150, 850 + math.sin(ang) * 100, 8, PARCH, a * .8, n=4, inner=.3)
    g.pill(CX, 650, 180, 50, OCEAN, 'SEA?', PARCH, 24)


def s2(g, u, I):   # largest lake on earth
    water_blob(g, CX, 850, 1.1, col=FRESH)
    p = ease_out(I.at('Earth.', .8))
    with g.at(CX, 650, S(out_back(p))):
        g.pill(0, 0, 320, 60, OCEAN, 'LARGEST LAKE', PARCH, 24)


def s3(g, u, I):   # no ocean connection
    water_blob(g, CX - 160, 900, .65, col=FRESH)
    g.rrect(60, 990, 860, 120, 0); g.fill(ACCENT, .35)
    g.text(CX + 220, 1040, 'OCEAN', 22, PARCH)
    g.cross(CX + 60, 920, .8, RED)


def s4(g, u, I):   # landlocked, no natural outlet
    water_blob(g, CX, 850, .9, col=FRESH)
    for dx, dy in [(-260, -120), (260, -120), (-260, 160), (260, 160), (0, -240)]:
        land(g, CX + dx, 850 + dy, 160, 110)


def s5(g, u, I):   # technically just a lake
    water_blob(g, CX, 850, 1.1, col=FRESH)
    p = ease_out(prog(u, .1, 1.1))
    with g.at(CX, 650, lerp(.8, 1, out_back(p))):
        g.pill(0, 0, 200, 56, OCEAN, 'LAKE', PARCH, 26)


def s6(g, u, I):   # 371,000 sq km
    water_blob(g, CX, 900, 1.1, col=FRESH, a=.4)
    p = ease_out(prog(u, .1, 1.3))
    with g.at(CX, 700, 1):
        g.counter(0, 0, 0, 371000, p, '{:.0f}', 38, PARCH)
    g.text(CX, 760, 'SQ KM', 20, PARCH, a=clamp(p * 2))


def s7(g, u, I):   # half the world's lake water
    p = ease_out(prog(u, .1, 1.2))
    g.circle(CX, 800, 140); g.stroke(PARCH, 6, .4)
    with g.clip_rect(CX - 140, 660, int(280 * clamp(p * 2)), 280):
        g.circle(CX, 800, 140); g.fill(FRESH, .85)
    g.text(CX, 980, 'HALF OF ALL LAKE WATER', 20, PARCH, a=clamp(p * 2))


def s8(g, u, I):   # fresh north, salty south
    p = ease_out(prog(u, .1, 1.0))
    with g.clip_rect(CX - 240, 700, 480, int(300 * clamp(p * 2))):
        water_blob(g, CX, 850, 1.1, col=FRESH)
    with g.clip_rect(CX - 240, 700 + int(150), 480, 150):
        water_blob(g, CX, 850, 1.1, col=SALT, a=clamp((p - .5) * 2))


def s9(g, u, I):   # the label mattered for law
    water_blob(g, CX, 900, 1.0, col=FRESH, a=.5)
    p = ease_out(prog(u, .1, 1.0))
    ang = lerp(-.1, .1, p)
    with g.at(CX, 720, 1, ang):
        g.ctx.move_to(-150, 0); g.ctx.line_to(150, 0)
        g.stroke(PARCH, 6, .8)
        g.circle(-150, 30, 24); g.fill(PARCH, .8)
        g.circle(150, -30, 24); g.fill(PARCH, .8)


def s10(g, u, I):  # oil rights depended on this
    water_blob(g, CX, 900, 1.0, col=FRESH, a=.5)
    p = ease_out(I.at('oil.', .8))
    with g.at(CX, 740, S(out_back(p))):
        g.droplet(0, 0, 60, '#1A1A1A')


def s11(g, u, I):  # 2018: a special status
    water_blob(g, CX, 900, 1.0, col=FRESH, a=.5)
    p = ease_out(I.at('it.', .8))
    with g.at(CX, 700, S(out_back(p))):
        g.pill(0, 0, 200, 56, OCEAN, '2018', PARCH, 26)
    for i, dx in enumerate([-160, -80, 0, 80, 160]):
        a = clamp(p * 7 - i, 0, 1)
        g.circle(CX + dx, 1020, 14); g.fill(GOLD, a)


def s12(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
