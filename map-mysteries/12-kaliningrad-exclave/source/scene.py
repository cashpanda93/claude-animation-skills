"""Map Mysteries #12: The Russian City Cut Off From Russia (Kaliningrad). Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
PARCH = '#E8D7A8'
OCEAN = '#0E3E63'
ACCENT = '#5CC8FF'
RED = '#D81E3A'
GREEN = '#7FD48C'


def S(v):
    return max(.001, v)


def kaliningrad_blob(g, x, y, scale=1.0, col=RED, a=1.0):
    g.rrect(x - 60 * scale, y - 50 * scale, 120 * scale, 100 * scale, 24 * scale)
    g.fill(col, a)


def neighbor(g, x, y, w, h, col, label=None):
    g.rrect(x - w / 2, y - h / 2, w, h, 20)
    g.fill(col, .7)
    if label:
        g.text(x, y + 8, label, 22, OCEAN)


# ------------------------------------------------------------------ shots
def s0(g, u, I):   # poster
    neighbor(g, 260, 850, 280, 360, GREEN, 'POLAND')
    neighbor(g, 720, 850, 280, 360, ACCENT, 'LITHUANIA')
    kaliningrad_blob(g, CX, 780, 1.0)
    g.ctx.move_to(CX, 850); g.ctx.line_to(910, 1050)
    g.stroke(PARCH, 3, .6, dash=[10, 8])
    g.pill(850, 1100, 160, 50, OCEAN, 'MOSCOW', PARCH, 16)
    mascots.draw(g, 'atlas', CX, 1230, 150, I.t, 'point')


def s1(g, u, I):   # Kaliningrad, between Poland and Lithuania
    neighbor(g, 260, 850, 280, 360, GREEN, 'POLAND')
    neighbor(g, 720, 850, 280, 360, ACCENT, 'LITHUANIA')
    p = ease_out(I.at('Kaliningrad', .8))
    kaliningrad_blob(g, CX, 780, S(1.0 + .25 * p))
    g.pill(CX, 1100, 380, 70, OCEAN, 'KALININGRAD', PARCH, 26)


def s2(g, u, I):   # cross 2 countries from Moscow
    kaliningrad_blob(g, 200, 780, .8)
    p = ease_out(I.at('two', 1.2))
    g.ctx.move_to(200, 780)
    g.ctx.line_to(lerp(200, 870, p), lerp(780, 1000, p))
    g.stroke(PARCH, 4, .8, dash=[12, 8])
    g.pill(870, 1030, 170, 56, OCEAN, 'MOSCOW', PARCH, 18)


def s3(g, u, I):   # a different country's city
    kaliningrad_blob(g, CX, 870, 1.4, col='#8A8578')
    mascots.draw(g, 'atlas', CX, 1120, 170, I.t, 'think')


def s4(g, u, I):   # Konigsberg, a German city
    p = I.at('Konigsberg', .8)
    with g.at(CX, 850, S(out_back(p))):
        g.rrect(-90, -90, 180, 180, 16); g.fill('#8A6A3A')
        g.poly([(-100, -90), (0, -160), (100, -90)]); g.fill('#5A4426')
    g.pill(CX, 1080, 360, 70, OCEAN, 'KONIGSBERG', PARCH, 24)


def s5(g, u, I):   # founded in 1255
    p = I.at('1255', .6)
    with g.at(CX, 850, S(out_back(p))):
        g.rrect(-160, -55, 320, 110, 22); g.fill('#8A6A3A')
        g.text(0, 18, '1255', 56, '#FFFFFF')


def s6(g, u, I):   # WWII leveled, Soviets took it
    p = ease_out(prog(u, .1, 1.2))
    kaliningrad_blob(g, CX, 870, 1.3, col='#5A4426', a=1 - .5 * p)
    if p > .4:
        g.circle(CX, 820, 40 * (p - .4) * 2); g.fill(RED, .9)
        g.text(CX, 830, '★', 36, '#FFD54A')


def s7(g, u, I):   # renamed for Kalinin in 1946
    p = I.at('renamed', .8)
    kaliningrad_blob(g, CX, 870, 1.3, col=RED)
    with g.at(CX, 1080, S(out_back(p))):
        g.pill(0, 0, 400, 76, OCEAN, 'KALININGRAD · 1946', PARCH, 22)


def s8(g, u, I):   # 1991 USSR broke apart
    p = ease_out(I.at('1991', 1.0))
    pieces = [(-120, -60), (100, -40), (-60, 80), (120, 70), (0, -10)]
    for i, (dx, dy) in enumerate(pieces):
        a = clamp(p * 5 - i, 0, 1)
        with g.at(CX + dx * a, 870 + dy * a, 1):
            g.rrect(-50, -40, 100, 80, 14); g.fill(RED, .85)


def s9(g, u, I):   # stranded from the rest
    neighbor(g, 260, 850, 280, 360, GREEN)
    neighbor(g, 720, 850, 280, 360, ACCENT)
    p = (math.sin(I.t * 4) + 1) / 2
    kaliningrad_blob(g, CX, 780, S(1.0 + .1 * p))
    g.pill(CX, 1100, 300, 68, OCEAN, 'STRANDED', PARCH, 26)


def s10(g, u, I):  # alone on the Baltic Sea
    g.rrect(70, 560, 840, 620, 0); g.fill(ACCENT, .25)
    kaliningrad_blob(g, CX, 850, 1.3)
    g.text(CX, 1080, 'BALTIC SEA', 26, PARCH)


def s11(g, u, I):  # surrounded by NATO countries
    neighbor(g, 260, 850, 280, 360, GREEN)
    neighbor(g, 720, 850, 280, 360, ACCENT)
    kaliningrad_blob(g, CX, 780, 1.0)
    p = ease_out(I.at('NATO', .8))
    with g.at(260, 1040, S(out_back(p))):
        g.pill(0, 0, 180, 54, OCEAN, 'NATO', PARCH, 20)
    with g.at(720, 1040, S(out_back(p))):
        g.pill(0, 0, 180, 54, OCEAN, 'NATO', PARCH, 20)


def s12(g, u, I):  # a relic on someone's map
    kaliningrad_blob(g, CX, 870, 1.3, col='#8A6A3A')
    g.circle(CX, 780, 50); g.stroke(PARCH, 5, .8)
    g.text(CX, 790, '1255', 20, PARCH)


def s13(g, u, I):  # could this really belong here?
    g.qmark(CX, 800, 170, PARCH, a=.3 + .2 * math.sin(I.t * 3))
    mascots.draw(g, 'atlas', CX, 1010, 200, I.t, 'think')


def s14(g, u, I):  # cta
    mascots.draw(g, 'atlas', CX, 900, 220, I.t, 'wave')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
