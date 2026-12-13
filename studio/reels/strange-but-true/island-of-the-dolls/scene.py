"""Strange But True #15: The Island of the Dolls (Xochimilco, Mexico City). Visual zone y 560-1180, centre x 490.
Eerie, never graphic: the drowning is only a legend in a storybook, no body or death is ever drawn, and the caretaker
and his family are faceless silhouettes. The dolls are old toys: weathered, swaying, a little unsettling, never gory.
Every shot has its main props on screen from its first frame (lesson from #14)."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
GREEN = '#39FF88'
GLOW = '#9CFFC4'
LILAC = '#B48CFF'
PLATE = '#2A1352'
AMBER = '#FFC85A'
RED = '#FF5C7A'
SIL = '#160A28'
TREE = '#0C0516'
PAPER = '#F4EEDC'
INK = '#3A2A4A'
WOOD, WOOD_D = '#7A5038', '#4A2E22'
WATER = ('#1B2550', '#0C1030')
DRESS = ('#C9A0B8', '#9FB4D0', '#D8C59A', '#A8C8A0', '#D0A0A0', '#B8A8D8', '#E0B890')
SKIN = '#E6D0BC'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def clip_panel(g, x=90, y=560, w=800, h=620, r=36):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


# ------------------------------------------------------------------ helpers
def night(g, top='#120830', bot='#2E1A56', stars=18, seed=3):
    """Night panel with stars. Leaves the clip OPEN."""
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, top), (1, bot)]))
    clip_panel(g)
    R = random.Random(seed)
    for k in range(stars):
        g.circle(R.uniform(110, 870), R.uniform(580, 820), R.uniform(1, 2.6)); g.fill('#FFFFFF', .5)


def mist(g, y, t, a=.5, seed=2):
    """Soft drifting bands of lilac mist along y."""
    R = random.Random(seed)
    for k in range(6):
        x = 90 + ((R.uniform(0, 800) + t * (14 + k * 3)) % 900) - 50
        g.glow(x, y + R.uniform(-30, 30), R.uniform(110, 170), '#C8B8F0', .10 * a)


def water(g, y0, t, y1=1180, x0=90, x1=890, lilies=True, seed=5):
    """Dark canal water from y0 down, with moving ripple lines and water lilies."""
    g.rrect(x0, y0, x1 - x0, y1 - y0, 0); g.paint(g.vgrad(y0, y1, [(0, WATER[0]), (1, WATER[1])]))
    R = random.Random(seed)
    for k in range(10):
        yy = y0 + 14 + k * (y1 - y0) / 10
        xx = x0 + ((R.uniform(0, x1 - x0) + t * 22 * (1 + k % 3)) % (x1 - x0 + 120)) - 60
        g.ctx.move_to(xx - 50, yy); g.ctx.line_to(xx + 50, yy); g.stroke('#5A6AA8', 3, .35)
    if lilies:
        for k in range(5):
            lx, ly = x0 + R.uniform(30, x1 - x0 - 30), y0 + R.uniform(30, y1 - y0 - 20)
            lily(g, lx + 4 * math.sin(t + k), ly, R.uniform(.7, 1.1), flower=k % 2 == 0)


def lily(g, x, y, s=1.0, flower=False):
    with g.at(x, y, S(s)):
        g.ctx.move_to(0, 0); g.ctx.arc(0, 0, 34, .25, math.tau - .25); g.ctx.close_path(); g.fill('#2E6A48')
        g.ctx.move_to(0, 0); g.ctx.arc(0, 0, 34, .25, math.tau - .25); g.ctx.close_path(); g.stroke('#4A9A6A', 2, .6)
        if flower:
            for k in range(6):
                ang = k / 6 * math.tau
                g.ellipse(math.cos(ang) * 10, -8 + math.sin(ang) * 6, 10, 6); g.fill('#F4B8D0')
            g.circle(0, -8, 6); g.fill(AMBER)


def doll(g, x, y, s=1.0, t=0.0, seed=1, string=60, worn=.5, a=1.0, hang=True, rot=0.0, sway=1.0, eyes=2, arms=2, mud=None):
    """An old toy doll. hang=True: (x, y) is the string's top and it sways; else (x, y) is the doll's waist.
    worn adds mud smudges; eyes 1 leaves an empty eye; arms 1 leaves one arm off."""
    R = random.Random(seed)
    dress = DRESS[seed % len(DRESS)]
    mud = worn if mud is None else mud
    ang = rot + (sway * .12 * math.sin(t * 1.5 + seed * 1.7) if hang else 0)
    with g.at(x, y, S(s), rot=ang, alpha=a):
        oy = 0
        if hang:
            g.ctx.move_to(0, 0); g.ctx.line_to(0, string); g.stroke('#C8C0B0', 2.5, .8)
            oy = string
        else:
            oy = -80
        hy = oy + 30                                                          # head centre
        # legs
        for side in (-1, 1):
            g.rrect(side * 11 - 7, hy + 92, 14, 40, 7); g.fill(mix(SKIN, '#8A7A6A', mud * .3))
        # dress (bell)
        g.smooth([(-16, hy + 26), (16, hy + 26), (34, hy + 98), (0, hy + 104), (-34, hy + 98)], close=True); g.fill(dress)
        g.ctx.move_to(-32, hy + 94); g.ctx.line_to(32, hy + 94); g.stroke('#FFFFFF', 3, .4)
        # arms
        for side in (-1, 1):
            if arms == 1 and side == 1:
                continue
            with g.at(side * 16, hy + 34, 1, rot=side * -.5):
                g.rrect(-6, 0, 12, 46, 6); g.fill(mix(SKIN, '#8A7A6A', mud * .3))
        # head and hair
        g.circle(0, hy, 30); g.fill(mix(SKIN, '#A89480', mud * .35))
        hair = ('#5A3A28', '#2A1A12', '#C89A50', '#7A4A30')[seed % 4]
        g.ctx.arc(0, hy - 2, 31, math.pi * 1.02, math.pi * 1.98); g.fill(hair)
        g.rrect(-31, hy - 6, 10, 34, 5); g.fill(hair)
        g.rrect(21, hy - 6, 10, 34, 5); g.fill(hair)
        # eyes: dark glassy dots; a missing one is a hollow ring
        for k, ex in enumerate((-11, 11)):
            if k < eyes:
                g.circle(ex, hy + 4, 5.5); g.fill('#1A1020')
                g.circle(ex - 1.5, hy + 2.5, 1.6); g.fill('#FFFFFF', .7)
            else:
                g.circle(ex, hy + 4, 6); g.fill('#5A4A40', .55)
        # mud smudges
        if mud > 0:
            for k in range(4):
                g.circle(R.uniform(-22, 22), hy + R.uniform(-10, 90), R.uniform(5, 11)); g.fill('#5A4430', .45 * mud)


TREE_PTS = ((-200, -282), (-140, -298), (-75, -283), (90, -300), (160, -312), (226, -300),
            (-95, -418), (118, -432), (-30, -372), (55, -380), (-182, -352), (196, -366))


def tree(g, x, y, s=1.0, col=TREE, rim=None):
    """Dark twisted tree, trunk base at (x, y). Returns hang points (absolute) under its branches."""
    with g.at(x, y, S(s)):
        g.smooth([(-48, 0), (-26, -140), (-44, -250), (-12, -334), (12, -334), (40, -250), (24, -140), (52, 0)], close=True)
        g.fill(col)
        for (x0, y0, cx, cy, x1, y1, w) in ((-20, -250, -120, -310, -240, -280, 22), (20, -262, 130, -330, 250, -300, 22),
                                            (-4, -318, -40, -400, -120, -436, 16), (4, -318, 60, -410, 150, -446, 16),
                                            (-120, -296, -160, -340, -210, -366, 10), (130, -318, 170, -350, 220, -378, 10),
                                            (-30, -330, -30, -360, -40, -380, 8), (30, -330, 50, -370, 60, -388, 8)):
            g.ctx.move_to(x0, y0); g.ctx.curve_to(cx, cy, cx, cy, x1, y1); g.stroke(col, w)
            if rim:
                g.ctx.move_to(x0, y0 - w / 2); g.ctx.curve_to(cx, cy - w / 2, cx, cy - w / 2, x1, y1 - w / 2); g.stroke(rim, 2.5, .35)
        g.smooth([(-48, 0), (-80, 10), (80, 10), (52, 0)], close=True); g.fill(col)
    return [(x + px * s, y + py * s) for px, py in TREE_PTS]


def dolls_on(g, pts, t, s=.55, n=None, seed=0, a=1.0, sway=1.0, pop=None):
    """Hang dolls from the first n hang points. pop(k) -> 0..1 grows each one in."""
    n = len(pts) if n is None else n
    for k, (px, py) in enumerate(pts[:n]):
        p = 1 if pop is None else pop(k)
        if p <= 0:
            continue
        doll(g, px, py - 4, s * out_back(p), t, seed=seed + k, string=40 + (k * 23) % 50, worn=.3 + (k % 3) * .25,
             a=a, sway=sway, eyes=1 if k % 5 == 3 else 2, arms=1 if k % 4 == 2 else 2)


def hut(g, x, y, s=1.0, lit=1.0):
    """Small wooden hut standing on (x, y) with a warm window."""
    with g.at(x, y, S(s)):
        g.rrect(-110, -150, 220, 150, 6); g.paint(g.lgrad(-110, 0, 110, 0, [(0, '#4A2E22'), (1, '#2E1A16')]))
        for k in range(6):
            g.ctx.move_to(-110 + k * 37, -150); g.ctx.line_to(-110 + k * 37, 0); g.stroke('#24140F', 3, .6)
        g.poly([(-135, -145), (0, -225), (135, -145)]); g.fill('#3A3A4E')
        g.ctx.move_to(-135, -145); g.ctx.line_to(0, -225); g.ctx.line_to(135, -145); g.stroke('#6A6A80', 4, .6)
        g.rrect(-80, -110, 56, 50, 6); g.fill(mix('#1A0E24', '#FFD89A', lit * .9))
        if lit > 0:
            g.glow(-52, -85, 90, AMBER, .25 * lit)
        g.rrect(28, -100, 50, 100, 4); g.fill('#1A0E14')


def island(g, x, y, w, t=0.0):
    """Low muddy chinampa bank with reeds, top at y."""
    g.smooth([(x - w / 2, y + 30), (x - w / 2 + 30, y), (x + w / 2 - 30, y - 6), (x + w / 2, y + 30)], close=True); g.fill('#1E2A1E')
    g.rrect(x - w / 2, y + 20, w, 24, 10); g.fill('#141C14')
    R = random.Random(int(x))
    for k in range(14):
        rx = x - w / 2 + 20 + k * (w - 40) / 13
        hh = R.uniform(20, 46)
        g.ctx.move_to(rx, y + 6); g.ctx.line_to(rx + 6 * math.sin(t + k), y - hh); g.stroke('#2E4A2E', 4)


def man(g, x, y, h, col=SIL, a=1.0, rim=LILAC, face=1, step=0.0, pole=False):
    """Faceless caretaker silhouette in a wide-brim hat, feet at (x, y). step swings the legs."""
    s = h / 600
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        for side in (-1, 1):
            with g.at(side * 26, -250, 1, rot=side * .25 * math.sin(step)):
                g.rrect(-24, 0, 48, 250, 22); g.fill(col)
        g.rrect(-88, -470, 176, 250, 56); g.fill(col)
        with g.at(-84, -440, 1, rot=.15):
            g.rrect(-22, 0, 44, 210, 22); g.fill(col)
        with g.at(84, -440, 1, rot=-.15 - (.7 if pole else 0)):
            g.rrect(-22, 0, 44, 210, 22); g.fill(col)
        if pole:
            g.ctx.move_to(170, -620); g.ctx.line_to(40, 40); g.stroke('#6A4A30', 14)
        g.rrect(-20, -500, 40, 40, 10); g.fill(col)
        g.circle(0, -545, 64); g.fill(col)
        g.ellipse(0, -590, 150, 22); g.fill(col)                                  # brim
        g.smooth([(-70, -596), (-56, -660), (0, -684), (56, -660), (70, -596)], close=True); g.fill(col)
        if rim:
            g.ctx.move_to(-148, -592); g.ctx.curve_to(-60, -606, 60, -606, 148, -592); g.stroke(rim, 5, .5)
            g.smooth([(-60, -650), (0, -682), (60, -650)]); g.stroke(rim, 5, .5)


def kin(g, x, y, h, col=SIL, a=1.0, rim=LILAC, hair=0):
    """Faceless family-member silhouette, feet at (x, y). hair 0 short, 1 long."""
    s = h / 600
    with g.at(x, y, S(s), alpha=a):
        for side in (-1, 1):
            g.rrect(side * 28 - 22, -240, 44, 240, 20); g.fill(col)
        g.rrect(-84, -460, 168, 250, 56); g.fill(col)
        for side in (-1, 1):
            with g.at(side * 82, -430, 1, rot=side * .15):
                g.rrect(-21, 0, 42, 200, 20); g.fill(col)
        g.rrect(-18, -490, 36, 40, 10); g.fill(col)
        g.circle(0, -540, 62); g.fill(col)
        if hair:
            g.smooth([(-64, -540), (-66, -470), (-40, -460), (40, -460), (66, -470), (64, -540)], close=True); g.fill(col)
        if rim:
            g.ctx.arc(0, -540, 62, math.pi * 1.1, math.pi * 1.9); g.stroke(rim, 5, .55)


def boat(g, x, y, s=1.0, t=0.0, name='ISLA', col='#E8506A', col2='#3AA0E0', people=0, punter=True):
    """Trajinera: long flat boat with a painted arch sign. (x, y) = waterline centre."""
    bob = 4 * math.sin(t * 1.8)
    with g.at(x, y + bob, S(s)):
        g.ellipse(0, 8, 300, 16); g.fill('#000000', .25)
        # hull
        g.smooth([(-300, -40), (300, -40), (280, 0), (-280, 0)], close=True); g.fill('#2A1A24')
        g.rrect(-300, -62, 600, 26, 8); g.fill(col)
        for k in range(10):
            g.circle(-270 + k * 60, -49, 7); g.fill(('#FFD24A', '#39C8A0', '#FFFFFF')[k % 3])
        # canopy roof and posts
        for px in (-230, -80, 80, 230):
            g.rrect(px - 5, -190, 10, 130, 4); g.fill('#5A3A2A')
        g.rrect(-250, -205, 500, 22, 8); g.fill(col2)
        # painted arch sign at the bow end
        g.ctx.move_to(-160, -205); g.ctx.curve_to(-120, -290, 120, -290, 160, -205); g.ctx.close_path(); g.fill('#FFD24A')
        g.ctx.move_to(-160, -205); g.ctx.curve_to(-120, -290, 120, -290, 160, -205); g.stroke(col, 6)
        for k in range(5):
            g.circle(-120 + k * 60, -222, 9); g.fill((col, '#39C8A0', col2, '#FF8A3A', col)[k])
        g.text(0, -238, name, 34, PLATE)
        for k in range(people):
            px = -170 + k * 110
            g.circle(px, -118, 22); g.fill(SIL)
            g.rrect(px - 26, -100, 52, 46, 16); g.fill(SIL)
        if punter:
            man(g, 270, -60, 190, rim=None, pole=True)


def label(g, x, y, text, p, w=300, col=GREEN, tcol=PLATE, size=34, h=70):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, h, col, text, tcol, size)


def stamp(g, x, y, text, p, col=RED, w=300, size=40, rot=-.08):
    if p <= 0:
        return
    with g.at(x, y, S(1.4 - .4 * ease(p)), rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -46, w, 92, 14); g.fill('#FFFFFF', .92)
        g.rrect(-w / 2, -46, w, 92, 14); g.stroke(col, 7)
        g.text(0, 14, text, size, col)


def bubble(g, x, y, w, h, text, p, size=44, tcol=INK, col='#FFFFFF', tail=(-1, 1), a=1.0):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p)), alpha=a):
        g.rrect(-w / 2, -h / 2, w, h, 26); g.fill(col)
        tx, ty = tail
        g.poly([(tx * w * .2 - 18, h / 2 - 4), (tx * w * .2 + 18, h / 2 - 4), (tx * w * .32, h / 2 + 40 * ty)]); g.fill(col)
        g.text(0, size * .36, text, size, tcol)


def hoot(g, x, y, size, t, pose='idle', look=(0, 0)):
    mascots.draw(g, 'hoot', x, y, size, t, pose, look=look)


def first(I, stem, u, d=.4, lead=.05):
    """Pop on a word unless it is the line's first word, then pop on the shot start."""
    return I.at(stem, .5) if I.word(stem) > I.start + lead else prog(u, 0, d)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: misty moonlit island, a twisted tree hung with dolls
    night(g, '#0E0628', '#2A1650', 24, 1)
    g.moon(250, 660, 40)
    mist(g, 900, I.t, .8, 4)
    island(g, CX, 1010, 760, I.t)
    hut(g, 760, 1015, .85)
    pts = tree(g, 430, 1015, 1.0, rim=LILAC)
    dolls_on(g, pts, I.t, .55, seed=1)
    water(g, 1040, I.t, seed=2)
    mist(g, 1030, I.t, 1.0, 7)
    g.ctx.restore()
    boat(g, 735, 1150, .38, I.t, punter=False)
    g.rrect(150, 1040, 22, 140, 6); g.fill(WOOD_D)
    hoot(g, 161, 990, 90, I.t, 'wow', look=(1, -.2))


def s1(g, u, I):          # it sits in the canals of Xochimilco, in Mexico City: a little map
    g.card(110, 590, 760, 560, '#16203E', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    # chinampa plots between canals (drawn from the first frame)
    for r in range(4):
        for c in range(5):
            x0, y0 = 140 + c * 150, 700 + r * 110
            g.rrect(x0, y0, 120, 78, 10); g.fill('#2E5A3A' if (r + c) % 3 else '#3A6A44')
            g.ctx.move_to(x0 + 10, y0 + 20); g.ctx.line_to(x0 + 110, y0 + 20); g.stroke('#4A8A5A', 3, .5)
    # canals: blue lanes; little boats drift along them
    for k in range(3):
        bx = 140 + ((I.t * (30 + k * 12) + k * 260) % 760)
        by = 789 + k * 110
        g.rrect(bx - 26, by - 8, 52, 16, 6); g.fill(('#E8506A', '#FFD24A', '#3AA0E0')[k])
    # the island: one plot with tiny hanging dots
    ip = ease(prog(I.t, I.word('canals') - .2, I.word('canals') + .4))
    ix, iy = 640, 950
    g.glow(ix, iy, 120, GREEN, .25 * ip)
    g.rrect(ix - 60, iy - 39, 120, 78, 10); g.stroke(GREEN, 5, ip)
    g.ctx.restore()
    # city pin
    pp = prog(u, 0, .45)
    with g.at(300, 690, S(out_back(pp))):
        g.ctx.move_to(0, 40); g.ctx.curve_to(-50, -10, -40, -70, 0, -70); g.ctx.curve_to(40, -70, 50, -10, 0, 40); g.fill(RED)
        g.circle(0, -34, 16); g.fill('#FFFFFF')
    label(g, 520, 650, 'MEXICO CITY', I.at('mexico', .5), 300, '#FFFFFF', PLATE, 30, 62)
    label(g, ix, 1080, 'XOCHIMILCO', I.at('xochimilco', .5), 300, GREEN, PLATE, 32, 64)


def s2(g, u, I):          # you reach it by trajinera, a brightly painted boat
    night(g, '#1A0C3A', '#3A2266', 14, 5)
    g.moon(760, 650, 30)
    for k in range(5):                                                      # far bank trees
        g.circle(150 + k * 170, 900, 90); g.fill('#140A26')
    g.rrect(90, 900, 800, 60, 0); g.fill('#140A26')
    water(g, 950, I.t, seed=8)
    g.ctx.restore()
    bx = lerp(380, 560, ease(prog(u, 0, 4.0)))
    boat(g, bx, 1080, .95, I.t, 'ISLA', people=2)
    br = I.at('brightly', .6)
    for k in range(6):
        if br > 0:
            g.sparkle(bx - 250 + k * 100, 800 + 20 * math.sin(I.t * 3 + k), 16 * br * (.6 + .4 * math.sin(I.t * 5 + k)), AMBER, br)
    label(g, 300, 650, 'TRAJINERA', first(I, 'trajinera', u), 280, GREEN, PLATE, 32, 64)


def s3(g, u, I):          # in the 1950s, a quiet caretaker moved here
    night(g, '#120830', '#2A1650', 18, 9)
    g.moon(220, 660, 32)
    island(g, 560, 1020, 620, I.t)
    hut(g, 700, 1025, .9)
    tree(g, 380, 1025, .7)
    water(g, 1050, I.t, seed=3)
    g.ctx.restore()
    walk = ease(prog(u, 0, 3.4))
    man(g, lerp(300, 560, walk), 1040, 230, step=(I.t - I.start) * 6 * (1 - walk), face=1)
    with g.at(640, 690, S(out_back(prog(u, 0, .45)))):
        g.text(0, 34, '1950s', 96, LILAC, shadow=5)
    label(g, 300, 760, 'CARETAKER', I.at('caretaker', .5), 270, '#FFFFFF', PLATE, 30, 62)


def s4(g, u, I):          # then the legend: told in a storybook, a quiet canal at night (no one in it)
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    bx, by = CX - 40, 910
    # open book
    g.poly([(bx - 340, by - 200), (bx, by - 170), (bx + 340, by - 200), (bx + 340, by + 190), (bx, by + 220), (bx - 340, by + 190)]); g.fill('#5A2A3A')
    for side in (-1, 1):
        g.poly([(bx, by - 160), (bx + side * 320, by - 186), (bx + side * 320, by + 176), (bx, by + 206)]); g.fill(PAPER)
    g.ctx.move_to(bx, by - 160); g.ctx.line_to(bx, by + 206); g.stroke('#B8A88A', 3)
    # left page: the canal illustration (moon, water, lilies, rings)
    g.ctx.save(); g.rrect(bx - 300, by - 150, 270, 320, 8); g.ctx.clip()
    g.rrect(bx - 300, by - 150, 270, 320, 8); g.paint(g.vgrad(by - 150, by + 170, [(0, '#1A0E3A'), (1, '#2A2A60')]))
    g.moon(bx - 100, by - 90, 24)
    g.rrect(bx - 300, by + 20, 270, 150, 0); g.fill(WATER[0])
    for k in range(3):
        rr = 30 + ((I.t * 18 + k * 30) % 90)
        g.ellipse(bx - 165, by + 90, rr, rr * .3); g.stroke('#8A9AD8', 3, clamp(1 - rr / 120))
    lily(g, bx - 250, by + 130, .7, True); lily(g, bx - 70, by + 60, .6)
    g.ctx.restore()
    # right page: text lines and a candle
    for k in range(6):
        g.rrect(bx + 40, by - 120 + k * 40, 240 - (k % 3) * 40, 12, 6); g.fill('#B8A88A', .7)
    cx2, cy2 = bx + 400, by + 150                                            # candle beside the book
    g.glow(cx2, cy2 - 90, 120, AMBER, .3 + .05 * math.sin(I.t * 7))
    g.ellipse(cx2, cy2 + 6, 46, 12); g.fill('#D8B060')
    g.rrect(cx2 - 16, cy2 - 80, 32, 84, 8); g.fill('#FFF4DC')
    g.ctx.move_to(cx2, cy2 - 80); g.ctx.line_to(cx2, cy2 - 92); g.stroke('#3A2A20', 3)
    g.flame(cx2, cy2 - 90, .32, I.t)
    # a page corner lifting and settling
    fl = .5 + .5 * math.sin(I.t * 1.8)
    g.poly([(bx + 320, by + 176), (bx + 320 - 60 - 30 * fl, by + 170), (bx + 320, by + 120 - 30 * fl)]); g.fill('#E8DCC0')
    stamp(g, CX, 660, 'THE LEGEND', I.at('legend', .5), LILAC, 320, 42, rot=-.04)


def s5(g, u, I):          # soon after, he found a doll floating in the water
    night(g, '#120830', '#24164A', 12, 11)
    water(g, 700, I.t, seed=6)
    dx = 430
    lift = ease(prog(u, .2, 2.2))
    for k in range(3):                                                       # rings where it floated
        rr = 40 + ((I.t * 30 + k * 40) % 120)
        g.ellipse(dx, 1010, rr * 1.4, rr * .32); g.stroke('#8A9AD8', 3, clamp(1 - rr / 170) * .8)
    lily(g, dx - 170, 1060, 1.0, True); lily(g, dx + 30, 1100, .8); lily(g, 200, 900, .7, True)
    # the caretaker in a small canoe lifts the doll out on the end of his pole
    cx3 = 740
    g.smooth([(cx3 - 130, 1000), (cx3 + 130, 1000), (cx3 + 96, 1034), (cx3 - 96, 1034)], close=True); g.fill('#3A2418')
    man(g, cx3, 1006, 230, face=-1)
    tipx, tipy = dx + 20, lerp(930, 770, lift) + 4 * math.sin(I.t * 2)
    g.ctx.move_to(cx3 - 10, 905); g.ctx.line_to(tipx, tipy); g.stroke('#8A6A4A', 9)
    g.glow(tipx, tipy + 110, 150, GLOW, .2)
    doll(g, tipx, tipy, 1.0, I.t, seed=3, string=24, worn=.2, sway=.5)
    for k in range(4):                                                       # drips
        ph = (I.t * 1.2 + k / 4) % 1
        g.droplet(tipx - 10 + k * 7, tipy + 170 + ph * (1000 - tipy - 170), 6, '#8AB8F0', a=lift * (1 - ph))
    g.ctx.restore()
    label(g, 300, 660, 'A DOLL', I.at('doll', .5), 200, GREEN, PLATE, 34)
    label(g, 640, 660, 'FLOATING', I.at('floating', .5), 230, '#FFFFFF', PLATE, 30, 62)


def s6(g, u, I):          # he hung it in a tree, to honor her
    night(g, '#120830', '#2A1650', 16, 13)
    g.moon(720, 650, 28)
    island(g, CX, 1100, 800, I.t)
    pts = tree(g, CX, 1100, 1.15, rim=LILAC)
    g.ctx.restore()
    tx, ty = pts[3]
    lift = ease(prog(u, 0, 1.6))
    doll(g, tx, lerp(1000, ty - 4, lift), .8, I.t, seed=3, worn=.2, string=lerp(0, 70, lift) + .001, sway=lift)
    hp = I.at('honor', .6)
    for k in range(2):                                                       # candles at the roots
        cx2 = CX - 70 + k * 140
        g.rrect(cx2 - 10, 1080, 20, 34, 4); g.fill(PAPER)
        if hp > 0:
            g.flame(cx2, 1080, .12 * hp, I.t + k)
    for k in range(5):
        g.ellipse(CX - 40 + k * 20, 1116, 12, 7); g.fill(('#F4B8D0', '#FFD24A', '#FF8A3A')[k % 3], .9)
    label(g, 280, 660, 'TO HONOR HER', hp, 300, '#FFFFFF', PLATE, 28, 60)


def s7(g, u, I):          # and he never stopped, fishing dolls from canals and trash
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    R = random.Random(14)
    for k in range(14):
        g.circle(R.uniform(130, 850), R.uniform(700, 900), R.uniform(1, 2.4)); g.fill('#FFFFFF', .45)
    g.moon(780, 760, 26)
    for k in range(6):                                                       # far bank trees
        g.circle(140 + k * 150, 960, 60); g.fill('#1A0E2E')
    water(g, 960, I.t, 1150, 110, 870, lilies=False, seed=4)
    # right: a muddy bank with a rubbish heap; a doll sits on top
    g.smooth([(500, 1150), (520, 1010), (870, 1000), (870, 1150)], close=True); g.fill('#1E2A1E')
    g.smooth([(540, 1060), (580, 1010), (650, 975), (750, 985), (830, 1030), (860, 1070)], close=True); g.fill('#3A2A3A')
    for k, (tx, ty, col) in enumerate(((610, 1035, '#6A5A4A'), (720, 1020, '#4A5A6A'), (800, 1045, '#5A4A5A'), (670, 1050, '#4A4A3A'))):
        g.rrect(tx - 30, ty - 18, 60, 36, 8); g.fill(col)
    doll(g, 700, 960, .7, I.t, seed=11, worn=.8, hang=False, rot=.25, arms=1)
    # left: a dip net rising out of the canal with a doll in it
    lift = .5 + .5 * math.sin((I.t - I.start) * 1.6 - 1.2)
    ny = lerp(985, 900, lift)
    g.ctx.move_to(470, 760); g.ctx.line_to(330, ny - 6); g.stroke('#8A6A4A', 10)
    doll(g, 270, ny + 10, .62, I.t, seed=8, worn=.7, hang=False, rot=-.3)
    g.ctx.move_to(200, ny); g.ctx.curve_to(210, ny + 90, 330, ny + 90, 340, ny); g.fill('#D8D0C0', .18)
    for k in range(5):
        g.ctx.move_to(205 + k * 32, ny + 4); g.ctx.line_to(240 + k * 16, ny + 76); g.stroke('#D8D0C0', 2, .5)
    g.ellipse(270, ny, 70, 18); g.stroke('#D8D0C0', 4)
    g.ctx.restore()
    label(g, CX, 660, 'NEVER STOPPED', prog(u, 0, .45), 330, '#FFFFFF', PLATE, 30, 62)
    label(g, 290, 1110, 'CANALS', I.at('canals', .5), 200, GREEN, PLATE, 30, 60)
    label(g, 690, 1110, 'TRASH', I.at('trash', .5), 180, AMBER, PLATE, 30, 60)


def veg(g, kind, x, y, s=1.0):
    with g.at(x, y, S(s)):
        if kind == 'corn':
            g.ellipse(0, 0, 26, 70); g.fill('#FFD24A')
            for k in range(5):
                g.ctx.move_to(-20, -50 + k * 24); g.ctx.line_to(20, -50 + k * 24); g.stroke('#D8A82A', 2)
            g.smooth([(-26, 30), (-40, -40), (-10, 60)], close=True); g.fill('#4A9A4A')
            g.smooth([(26, 30), (40, -40), (10, 60)], close=True); g.fill('#3A8A3A')
        elif kind == 'chili':
            g.ctx.move_to(-50, -10); g.ctx.curve_to(-10, 40, 30, 30, 56, -20); g.stroke(RED, 22)
            g.rrect(-62, -24, 18, 18, 5); g.fill('#3A8A3A')
        else:
            g.ellipse(0, 0, 58, 44); g.fill('#FF8A3A')
            for k in (-1, 0, 1):
                g.ellipse(k * 22, 0, 12, 42); g.stroke('#D86A2A', 3)
            g.rrect(-6, -58, 12, 20, 4); g.fill('#3A6A2A')


def s8(g, u, I):          # he even traded his vegetables for more dolls
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    # basket of vegetables (left) and a small stack of dolls (right), on screen from the start
    with g.at(280, 960, 1):
        veg(g, 'corn', -50, -70, .9); veg(g, 'squash', 40, -40, .9); veg(g, 'chili', -10, -20, .8)
        g.smooth([(-140, -30), (140, -30), (110, 90), (-110, 90)], close=True); g.fill(WOOD)
        for k in range(4):
            g.ctx.move_to(-130 + k * 6, -10 + k * 26); g.ctx.line_to(130 - k * 6, -10 + k * 26); g.stroke(WOOD_D, 4)
    for k, (dx, sd) in enumerate(((600, 2), (700, 5), (800, 9))):
        doll(g, dx, 1010, 1.05, I.t, seed=sd, worn=.5, hang=False, rot=(k - 1) * .12)
    tr = I.at('traded', .6)
    sw = ease(prog(I.t, I.word('traded'), I.word('traded') + 1.2))
    g.arrow(410, 870 - 10 * sw, 560, 870 - 10 * sw, GREEN, 10, 30, a=.35 + .65 * tr)
    g.arrow(560, 1060, 410, 1060, AMBER, 10, 30, a=.35 + .65 * tr)
    label(g, 280, 1110, 'VEGETABLES', I.at('vegetables', .5), 270, AMBER, PLATE, 28, 58)
    label(g, 680, 1110, 'MORE DOLLS', I.at('dolls', .5), 260, GREEN, PLATE, 28, 58)
    stamp(g, CX, 680, 'TRADE', tr, GREEN, 230, 42, rot=-.04)


def s9(g, u, I):          # he hung them as he found them: muddy, missing eyes or arms
    night(g, '#140830', '#24143E', 10, 17)
    g.ctx.move_to(90, 640); g.ctx.curve_to(300, 610, 600, 660, 890, 620); g.stroke(TREE, 26)
    g.ctx.restore()
    specs = ((260, 642, 4, .9, 2, 2), (490, 638, 6, .5, 1, 2), (720, 634, 1, .6, 2, 1))
    for k, (x, y, sd, w, e, ar) in enumerate(specs):
        doll(g, x, y, 1.55, I.t, seed=sd, string=50 + k * 20, worn=w, eyes=e, arms=ar, sway=.6)
    label(g, 260, 1110, 'MUDDY', I.at('muddy', .5), 180, AMBER, PLATE, 30, 60)
    label(g, 490, 1110, 'MISSING EYES', I.at('eyes', .5), 250, '#FFFFFF', PLATE, 26, 58)
    label(g, 720, 1110, 'NO REPAIRS', I.at('found', .5), 220, LILAC, PLATE, 26, 58)


def s10(g, u, I):         # for about fifty years, the dolls kept multiplying
    night(g, '#120830', '#2A1650', 14, 19)
    island(g, 400, 1040, 560, I.t)
    pts = tree(g, 400, 1040, 1.0, rim=LILAC)
    g.ctx.restore()
    grow = prog(I.t, I.start, I.word('multiplying') + .6)
    dolls_on(g, pts, I.t, .5, seed=20, pop=lambda k: clamp(grow * 14 - k + 2))
    # timeline 1950 to 2001
    yr = int(lerp(1950, 2001, ease(prog(I.t, I.start + .2, I.word('multiplying') + .4))))
    g.rrect(690, 700, 160, 330, 20); g.fill(PLATE, .85)
    g.text(770, 760, '1950', 34, LILAC)
    g.rrect(764, 780, 12, 180, 6); g.fill('#4A3A6A')
    g.rrect(764, 780, 12, 180 * (yr - 1950) / 51, 6); g.fill(GREEN)
    g.text(770, 1005, str(yr), 40, GREEN if yr == 2001 else '#FFFFFF')
    label(g, 400, 660, '~50 YEARS', I.at('fifty', .5), 240, GREEN, PLATE, 32, 64)
    label(g, 400, 1120, 'HUNDREDS', I.at('multiplying', .5), 220, '#FFFFFF', PLATE, 30, 60)


def s11(g, u, I):         # some say they whisper at night; others say it's just the wind
    night(g, '#0E0626', '#24143E', 20, 21)
    g.moon(760, 650, 28)
    wind = ease(prog(I.t, I.word('wind') - .4, I.word('wind') + .4))
    pts = tree(g, CX, 1150, 1.15, rim=LILAC)
    mist(g, 1100, I.t, .8, 2)
    g.ctx.restore()
    dolls_on(g, pts[:10], I.t * (1 + wind), .5, seed=30, sway=1 + 1.5 * wind)
    # whisper wisps from the tree, then wind streaks
    wh = I.at('whisper', .8)
    for k in range(3):
        ph = (I.t * .6 + k / 3) % 1
        g.text(CX - 160 + k * 160 + 40 * ph, 860 - 120 * ph, 'shh', 30, LILAC, a=wh * math.sin(ph * math.pi) * .8)
    for k in range(5):
        ph = (I.t * 1.4 + k / 5) % 1
        x = 90 + ph * 900
        g.ctx.move_to(x - 120, 760 + k * 70); g.ctx.curve_to(x - 60, 750 + k * 70, x - 30, 770 + k * 70, x, 760 + k * 70)
        g.stroke('#D8D0F0', 4, wind * .5)
    bubble(g, 260, 660, 260, 90, 'WHISPERS?', first(I, 'some', u), 38, PLATE, LILAC, (1, 1))
    bubble(g, 700, 660, 260, 90, 'JUST WIND', I.at('wind', .5), 38, PLATE, '#FFFFFF', (-1, 1))


def s12(g, u, I):         # even some of his relatives say he only imagined her
    night(g, '#140830', '#2E1A56', 12, 23)
    g.rrect(90, 1100, 800, 80, 0); g.fill('#1E1238')
    g.ctx.restore()
    for k, (x, h, hr) in enumerate(((220, 330, 0), (360, 300, 1), (500, 340, 0))):
        kin(g, x, 1150, h, rim=LILAC, hair=hr)
    # thought cloud with a faint dotted outline that fades
    im = I.at('imagined', .8)
    cx, cy = 680, 820
    for k, (ox, oy, r) in enumerate(((-90, 0, 70), (0, -40, 90), (90, 0, 70), (0, 40, 80))):
        g.circle(cx + ox, cy + oy, r); g.fill('#FFFFFF', .9)
    for k, (ox, oy, r) in enumerate(((-170, 120, 16), (-200, 170, 10))):
        g.circle(cx + ox, cy + oy, r); g.fill('#FFFFFF', .9)
    g.qmark(cx, cy - 10, 140, LILAC, a=.4 + .6 * im)
    label(g, 640, 660, 'RELATIVES', first(I, 'even', u), 240, '#FFFFFF', PLATE, 28, 58)
    stamp(g, 680, 1010, 'ONLY IMAGINED?', im, LILAC, 360, 36, rot=-.04)


def s13(g, u, I):         # no proof of her has ever been found: a records book and a magnifier
    g.card(110, 590, 760, 560, '#100624', 36, border=LILAC)
    # open ledger on screen from frame one
    g.rrect(170, 760, 640, 360, 16); g.fill('#5A2A3A')
    for side in (-1, 1):
        g.rrect(CX + (side < 0) * -300 + (side > 0) * 10, 780, 290, 320, 8); g.fill(PAPER)
    for k in range(8):
        for side in (-1, 1):
            x0 = CX - 280 if side < 0 else CX + 30
            g.rrect(x0, 810 + k * 36, 250 - (k * 37) % 90, 10, 5); g.fill('#B8A88A', .7)
    g.text(CX - 150, 750, 'RECORDS', 30, '#FFFFFF')
    sweep = (I.t - I.start) * .9
    mx = CX + 200 * math.sin(sweep)
    my = 930 + 60 * math.sin(sweep * 1.7)
    g.circle(mx, my, 80); g.fill('#E8F0FF', .18)
    g.circle(mx, my, 80); g.stroke('#D8B060', 12)
    with g.at(mx + 56, my + 56, 1, rot=-.8):
        g.rrect(-14, 0, 28, 120, 12); g.fill(WOOD)
    stamp(g, CX, 670, 'NO PROOF', I.at('proof', .5), RED, 280, 44)


def s14(g, u, I):         # today his family looks after it, and the dolls still hang
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#3A1A62'), (.6, '#8A4A7A'), (1, '#C87A6A')]))
    clip_panel(g)
    g.glow(700, 900, 260, AMBER, .25)
    island(g, 500, 980, 700, I.t)
    hut(g, 720, 985, .8, lit=.6)
    pts = tree(g, 380, 985, .9)
    water(g, 1010, I.t, lilies=False, seed=9)
    g.ctx.restore()
    dolls_on(g, pts, I.t, .45, seed=40)
    kin(g, 600, 990, 150, rim=AMBER)
    bx = lerp(260, 340, ease(prog(u, 0, 3.5)))
    boat(g, bx, 1130, .55, I.t, 'ISLA', '#3AA0E0', '#E8506A', people=3)
    label(g, 640, 650, 'FAMILY', I.at('family', .5), 200, '#FFFFFF', PLATE, 30, 60)
    label(g, 330, 650, 'STILL HANGING', I.at('hang', .5), 300, GREEN, PLATE, 28, 60)


def s15(g, u, I):         # would you spend a night alone on the island of the dolls?
    night(g, '#0A0420', '#22123E', 26, 27)
    g.moon(250, 660, 34)
    mist(g, 980, I.t, .9, 5)
    island(g, 420, 1040, 620, I.t)
    pts = tree(g, 380, 1040, .95, rim=LILAC)
    water(g, 1070, I.t, seed=10)
    g.ctx.restore()
    dolls_on(g, pts, I.t, .5, seed=50)
    with g.at(700, 840, S(out_back(prog(u, .2, .7)))):
        g.qmark(0, 0, 170, AMBER)
    label(g, 640, 660, 'ONE NIGHT ALONE?', prog(u, .3, .75), 340, '#FFFFFF', PLATE, 28, 60)
    hoot(g, 760, 1080, 110, I.t, 'think', look=(-.6, -.3))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
