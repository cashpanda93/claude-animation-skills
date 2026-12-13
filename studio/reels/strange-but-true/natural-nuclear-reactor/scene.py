"""Strange But True #17: Earth's natural nuclear reactor (Oklo, Gabon). Visual zone y 560-1180, centre x 490.
Calm science mystery, never scary: no bombs, no warning trefoils. The reactor is a glowing green ore lens in a rock
cross-section; atoms are soft coloured balls; the scientist is a faceless silhouette in a lab coat.
Every shot has its main props on screen from its first frame."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, mix

CX = 490
GREEN = '#39FF88'
GLOW = '#9CFFC4'
LILAC = '#B48CFF'
PLATE = '#2A1352'
AMBER = '#FFC85A'
ORANGE = '#FF9A3C'
RED = '#FF5C7A'
SIL = '#160A28'
PAPER = '#F4EEDC'
INK = '#3A2A4A'
WATER = '#5CC8FF'
ROCK = ['#3A2A4E', '#2E2240', '#3E2C44', '#261C36', '#32243E']


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def clip_panel(g, x=90, y=560, w=800, h=620, r=36):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


def dur(I):
    st = I.spec['starts']
    return (st[I.k + 1] - st[I.k]) if I.k + 1 < len(st) else 4.0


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


def hoot(g, x, y, size, t, pose='idle', look=(0, 0)):
    mascots.draw(g, 'hoot', x, y, size, t, pose, look=look)


def first(I, stem, u, d=.4, lead=.05):
    """Pop on a word unless it is the line's first word, then pop on the shot start."""
    return I.at(stem, .5) if I.word(stem) > I.start + lead else prog(u, 0, d)


# ------------------------------------------------------------------ backdrops
def night(g, top='#120830', bot='#2E1A56', stars=18, seed=3):
    """Night panel with stars. Leaves the clip OPEN."""
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, top), (1, bot)]))
    clip_panel(g)
    R = random.Random(seed)
    for k in range(stars):
        g.circle(R.uniform(110, 870), R.uniform(580, 760), R.uniform(1, 2.6)); g.fill('#FFFFFF', .5)


def jungle(g, y, t, col='#120A1E', seed=2):
    """Rainforest skyline sitting on ground level y."""
    R = random.Random(seed)
    x = 70
    while x < 920:
        h = R.uniform(36, 84)
        r = R.uniform(24, 40)
        g.rrect(x - 5, y - h, 10, h, 3); g.fill(col)
        sway = 3 * math.sin(t * .9 + x)
        for dx, dy, rr in ((-r * .6, 6, r * .7), (r * .6, 6, r * .7), (0, -r * .35, r)):
            g.circle(x + dx + sway, y - h + dy, rr); g.fill(col)
        x += R.uniform(46, 74)


def strata(g, top, t, seed=5):
    """Layered rock from ground level top down to the panel bottom, with pebbles and cracks."""
    R = random.Random(seed)
    y = top
    k = 0
    while y < 1180:
        h = R.uniform(46, 90)
        pts = [(90, y)]
        for i in range(1, 9):
            pts.append((90 + i * 100, y + R.uniform(-8, 8)))
        pts += [(890, y + h + 20), (90, y + h + 20)]
        g.poly(pts); g.fill(ROCK[k % len(ROCK)])
        y += h
        k += 1
    for i in range(40):
        g.ellipse(R.uniform(100, 880), R.uniform(top + 20, 1170), R.uniform(4, 10), R.uniform(3, 6)); g.fill('#4E3E64', .6)
    g.rrect(90, top - 4, 800, 10, 0); g.fill('#1A3A24')


def ore(g, x, y, rx, ry, t, heat=1.0, col=GREEN, seed=3):
    """The ore lens. heat 0..1 sets how bright it glows; col shifts the hot colour."""
    pulse = .9 + .1 * math.sin(t * 2.6)
    g.glow(x, y, rx * 1.5, col, .55 * heat * pulse)
    g.smooth([(x - rx, y), (x - rx * .6, y - ry), (x + rx * .5, y - ry * 1.05), (x + rx, y - ry * .1),
              (x + rx * .6, y + ry), (x - rx * .5, y + ry * .95)], close=True)
    g.paint(g.rgrad(x, y, rx, [(0, mix('#3A5A44', '#E8FFF0', heat)), (.45, mix('#2E4A3A', col, heat)), (1, mix('#22302A', '#1E6A40', heat))]))
    R = random.Random(seed)
    for i in range(14):
        px, py = x + R.uniform(-.7, .7) * rx, y + R.uniform(-.6, .6) * ry
        g.circle(px, py, R.uniform(3, 7)); g.fill('#FFFFFF', .25 + .55 * heat * (.5 + .5 * math.sin(t * 3 + i)))


def drops(g, x0, x1, ytop, ybot, t, a=1.0, n=7, speed=.5, seed=1, rev=False):
    """Groundwater drops seeping down (or back up when rev) through the rock."""
    if a <= 0:
        return
    R = random.Random(seed)
    for i in range(n):
        ph = (t * speed + i / n) % 1
        if rev:
            ph = 1 - ph
        x = R.uniform(x0, x1)
        y = lerp(ytop, ybot, ph)
        g.droplet(x, y, 9, WATER, a * math.sin(ph * math.pi))


def steam(g, x, y, t, a=1.0, n=3):
    if a <= 0:
        return
    for k in range(n):
        g.smoke(x + (k - (n - 1) / 2) * 70, y, t + k * .7, .55, '#E8E0F8', .45 * a, 5, k + 1)


def nucleus(g, x, y, r, t, a=1.0, seed=0, hot=0.0):
    """A soft nucleus: a cluster of lilac protons and grey neutrons."""
    R = random.Random(seed)
    g.glow(x, y, r * 2.2, mix(LILAC, GREEN, hot), .35 * a)
    pts = []
    for i in range(16):
        ang = R.uniform(0, math.tau)
        d = r * .62 * math.sqrt(R.random())
        pts.append((x + math.cos(ang) * d, y + math.sin(ang) * d, i % 2))
    for px, py, kind in sorted(pts, key=lambda p: p[1]):
        g.circle(px, py, r * .36); g.fill('#B48CFF' if kind else '#8A8AA8', a)
        g.circle(px - r * .1, py - r * .1, r * .12); g.fill('#FFFFFF', .35 * a)


def neutron(g, x, y, r=12, a=1.0, col='#D8D8E8', trail=0.0, ang=0.0):
    if trail > 0:
        g.ctx.move_to(x, y); g.ctx.line_to(x - math.cos(ang) * trail, y - math.sin(ang) * trail)
        g.stroke(col, r * .9, .35 * a)
    g.circle(x, y, r); g.fill(col, a)
    g.circle(x - r * .3, y - r * .3, r * .35); g.fill('#FFFFFF', .5 * a)


def fission(g, x, y, r, ph, t, a=1.0, seed=0):
    """One split, looped by ph 0..1: a neutron flies in, the nucleus splits in two and throws out neutrons."""
    if ph < .4:
        q = ph / .4
        nucleus(g, x, y, r, t, a, seed)
        neutron(g, lerp(x - r * 4, x - r * 1.1, q), y, r * .3, a, trail=r * 1.2)
    else:
        q = ease(clamp((ph - .4) / .5))
        g.glow(x, y, r * 3, GREEN, .7 * a * (1 - q))
        for side, s2 in ((-1, 1), (1, 2)):
            nucleus(g, x + side * r * 1.3 * q, y + side * r * .5 * q, r * .7, t, a, seed + s2, hot=1 - q)
        for k in range(3):
            ang = -1.0 + k * 1.0
            d = r * (1 + 3 * q)
            neutron(g, x + math.cos(ang) * d, y + math.sin(ang) * d, r * .3, a * (1 - .3 * q), trail=r * .9 * q, ang=ang)


def atom_icon(g, x, y, r, t, a=1.0, col=GREEN):
    g.glow(x, y, r * 1.8, col, .4 * a)
    for k in range(3):
        with g.at(x, y, 1, rot=k * math.pi / 3 + t * .3):
            g.ellipse(0, 0, r, r * .36); g.stroke(col, r * .07, .9 * a)
    g.circle(x, y, r * .2); g.fill('#FFFFFF', a)
    for k in range(3):
        ang = t * 2.2 + k * math.tau / 3
        with g.at(x, y, 1, rot=k * math.pi / 3 + t * .3):
            g.circle(math.cos(ang) * r, math.sin(ang) * r * .36, r * .09); g.fill('#FFFFFF', a)


def scientist(g, x, y, h, a=1.0, face=1, t=0.0):
    """Faceless silhouette in a lab coat (coat lighter than the body so it reads)."""
    s = h / 600
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        g.glow(0, -300, 280, '#C8B8F0', .18)
        for side in (-1, 1):
            g.rrect(side * 28 - 22, -240, 44, 240, 20); g.fill(SIL)
        g.poly([(-92, -450), (92, -450), (108, -150), (-108, -150)]); g.fill('#5A4A7A')
        g.poly([(-8, -450), (8, -450), (0, -300)]); g.fill(SIL)
        for side in (-1, 1):
            with g.at(side * 86, -430, 1, rot=side * .2):
                g.rrect(-20, 0, 40, 200, 20); g.fill('#5A4A7A')
        g.rrect(-18, -490, 36, 40, 10); g.fill(SIL)
        g.circle(0, -540, 60); g.fill(SIL)
        g.ctx.arc(0, -540, 60, math.pi * 1.1, math.pi * 1.9); g.stroke(LILAC, 5, .55)
        g.poly([(-92, -450), (92, -450), (108, -150), (-108, -150)]); g.stroke(LILAC, 3, .35)


def globe(g, x, y, r, t, africa_a=1.0, pin=1.0):
    """A night Earth turned to show Africa, with a green pin on Gabon."""
    g.glow(x, y, r * 1.4, '#5A8AD8', .3)
    g.circle(x, y, r); g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.3, [(0, '#3A6AB8'), (1, '#142A5A')]))
    g.ctx.save(); g.circle(x, y, r); g.ctx.clip()
    africa(g, x - r * .62, y - r * .82, r * 1.25 / 100, '#2E6A44', africa_a)
    g.ctx.restore()
    g.circle(x, y, r); g.stroke('#8AB8FF', 3, .5)
    if pin > 0:
        px, py = x - r * .62 + 41 * r * 1.25 / 100, y - r * .82 + 52 * r * 1.25 / 100
        g.glow(px, py, 40, GREEN, .7 * pin)
        g.circle(px, py, 10 * S(out_back(pin))); g.fill(GREEN)


AFRICA = [(12, 16), (22, 8), (36, 6), (48, 10), (60, 10), (66, 16), (72, 28), (80, 38), (94, 38), (88, 50), (78, 62),
          (76, 72), (66, 86), (54, 96), (48, 92), (44, 78), (42, 64), (40, 54), (38, 48), (28, 46), (16, 44), (6, 36), (4, 26)]
GABON = (41, 52)


def africa(g, x, y, s, col='#2E5A44', a=1.0, rim=None):
    pts = [(x + px * s, y + py * s) for px, py in AFRICA]
    g.smooth(pts, close=True); g.fill(col, a)
    if rim:
        g.smooth(pts, close=True); g.stroke(rim, 3, .6 * a)
    g.ellipse(x + 86 * s, y + 76 * s, 3 * s, 8 * s); g.fill(col, a)


def bar(g, x, y, w, h, frac, col, back='#1A0E2E'):
    g.rrect(x, y - h, w, h, 12); g.fill(back)
    hh = max(0.0, h * frac)
    if hh > 1:
        g.rrect(x, y - hh, w, hh, 12); g.paint(g.vgrad(y - hh, y, [(0, col), (1, mix(col, '#000000', .35))]))
    g.rrect(x, y - h, w, h, 12); g.stroke('#6A5A8A', 3, .7)


def cross_section(g, t, ground=760, heat=1.0, oy=980, orx=230, ory=95, seed=5, col=GREEN):
    """Night sky, rainforest, rock layers and the ore lens. Leaves the clip OPEN."""
    night(g, '#100628', '#3A1C5E', 20, seed)
    g.moon(790, 620, 24)
    jungle(g, ground, t, '#1A0E2A')
    strata(g, ground, t, seed)
    # cracks from the surface down to the ore
    for cx2, wig in ((300, 1), (520, -1), (690, 1)):
        g.ctx.move_to(cx2, ground)
        for k in range(1, 7):
            g.ctx.line_to(cx2 + wig * 14 * (1 if k % 2 else -1) + (CX - cx2) * k / 10, ground + k * (oy - ground - 40) / 6)
        g.stroke('#150C22', 5, .9)
    ore(g, CX, oy, orx, ory, t, heat, col)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a glowing ore lens under the Gabon rainforest
    cross_section(g, I.t)
    drops(g, 300, 690, 780, 930, I.t, .9, 7, .45, 3)
    steam(g, CX, 900, I.t, .7)
    atom_icon(g, CX, 985, 62, I.t, 1.0, '#E8FFF0')
    g.ctx.restore()
    label(g, 720, 640, 'GABON, AFRICA', prog(u, .1, .5), 250, PLATE, GREEN, 26, 56)
    hoot(g, 220, 762, 90, I.t, 'wow', look=(.5, .7))


def s1(g, u, I):          # in 1972 French scientists checked uranium ore
    g.card(110, 590, 760, 560, '#3A2266', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    # bench, a lab machine with a screen of peaks, and an ore sample jar
    g.rrect(110, 1040, 760, 30, 0); g.fill('#5A3A2A')
    g.rrect(110, 1070, 760, 90, 0); g.fill('#2A1830')
    g.rrect(430, 790, 400, 250, 18); g.fill('#6A6A86')
    g.rrect(430, 790, 400, 250, 18); g.stroke('#9A9AB8', 4)
    g.rrect(460, 815, 250, 150, 10); g.fill('#0E1A14')
    g.ctx.move_to(470, 945)
    for i in range(1, 46):
        x = 470 + i * 5.2
        pk = 90 * math.exp(-((i - 14) / 2.2) ** 2) + 30 * math.exp(-((i - 32) / 1.8) ** 2)
        g.ctx.line_to(x, 945 - pk - 4 * math.sin(i * 1.7 + I.t * 6))
    g.stroke(GREEN, 4)
    for k in range(3):
        g.circle(770, 840 + k * 45, 13); g.fill((GREEN, AMBER, RED)[k], .5 + .5 * (math.sin(I.t * 3 + k) > 0))
    g.rrect(470, 985, 330, 30, 8); g.fill('#4A4A62')
    # sample jar of yellow ore
    g.rrect(290, 930, 90, 110, 14); g.fill('#E8F0FF', .35)
    g.rrect(296, 975, 78, 60, 10); g.fill('#E8C84A')
    g.rrect(284, 918, 102, 22, 6); g.fill('#8A8AA8')
    g.ctx.restore()
    scientist(g, 210, 1150, 420)
    with g.at(300, 690, S(out_back(prog(u, 0, .45)))):
        g.text(0, 34, '1972', 96, LILAC, shadow=5)
    label(g, 640, 690, 'FRANCE', I.at('french', .5), 200, '#FFFFFF', PLATE, 32, 64)
    label(g, 335, 880, 'ORE', I.at('ore', .5), 120, GREEN, PLATE, 28, 56)


def s2(g, u, I):          # from the Oklo mine, in Gabon, Africa
    night(g, '#0E0628', '#241450', 24, 7)
    zoom = 1 + .06 * ease(prog(u, 0, 3))
    s = 5.4 * zoom
    x0, y0 = 300 - GABON[0] * s + 200, 600
    with g.at(0, 0):
        africa(g, x0, y0, s, '#2E5A44', 1.0, rim=GLOW)
    px, py = x0 + GABON[0] * s, y0 + GABON[1] * s
    pin = I.at('oklo', .5) if I.word('oklo') > I.start + .05 else prog(u, 0, .4)
    for k in range(3):
        ph = ((I.t - I.start) * .7 + k / 3) % 1
        g.circle(px, py, 20 + 90 * ph); g.stroke(GREEN, 4, .6 * (1 - ph) * clamp(pin * 2))
    g.ctx.restore()
    if pin > 0:
        with g.at(px, py, S(out_back(pin))):
            g.glow(0, -40, 60, GREEN, .6)
            g.circle(0, -46, 26); g.fill(GREEN)
            g.poly([(-18, -34), (18, -34), (0, 0)]); g.fill(GREEN)
            g.circle(0, -46, 10); g.fill(PLATE)
    label(g, px + 210, py - 50, 'OKLO MINE', pin, 240, GREEN, PLATE, 30, 62)
    label(g, px + 190, py + 50, 'GABON', I.at('gabon', .5), 190, '#FFFFFF', PLATE, 30, 60)
    label(g, 680, 1110, 'AFRICA', I.at('africa', .5), 190, LILAC, PLATE, 30, 60)


def s3(g, u, I):          # some of its rare uranium 235 was missing
    g.card(110, 590, 760, 560, '#1E1040', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    gone = I.at('missing', .9)
    R = random.Random(9)
    rare = {3, 17, 26, 38, 44, 51, 60}
    vanish = {17, 38, 51}
    for i in range(70):
        r, c = divmod(i, 10)
        x, y = 200 + c * 66, 760 + r * 52
        if i in rare:
            a = 1 - gone if i in vanish else 1
            if i in vanish:
                g.circle(x, y, 20); g.stroke(GREEN, 3, .8 * gone, dash=[6, 6])
            g.glow(x, y, 40, GREEN, .5 * a)
            g.circle(x, y, 20); g.fill(GREEN, a)
        else:
            g.circle(x, y + 2 * math.sin(I.t * 2 + i), 18); g.fill('#7A6A9A')
            g.circle(x - 6, y - 6, 6); g.fill('#FFFFFF', .25)
    g.ctx.restore()
    label(g, 290, 660, 'U-235: RARE', first(I, 'some', u), 270, GREEN, PLATE, 30, 62)
    label(g, 680, 660, 'U-238', prog(u, .2, .6), 170, '#7A6A9A', '#FFFFFF', 30, 62)
    stamp(g, CX, 1100, 'MISSING', I.at('missing', .5), RED, 280, 42)


def s4(g, u, I):          # uranium is the same everywhere, even in Moon rocks
    night(g, '#0E0628', '#2A1650', 30, 11)
    items = [(220, 'EARTH', 'uranium'), (490, 'MOON', 'moon'), (760, 'METEORITES', 'same')]
    for x, name, stem in items:
        p = first(I, stem, u) if stem != 'uranium' else prog(u, 0, .4)
        if name == 'EARTH':
            with g.at(x, 860, S(out_back(p))):
                globe(g, 0, 0, 100, I.t, pin=0)
        elif name == 'MOON':
            with g.at(x, 860, S(out_back(p))):
                g.glow(0, 0, 150, '#F4F1DE', .3)
                g.circle(0, 0, 100); g.paint(g.rgrad(-30, -30, 130, [(0, '#F4F1DE'), (1, '#9A96A8')]))
                for cx2, cy2, rr in ((-30, -20, 22), (35, 30, 16), (20, -45, 12), (-40, 45, 14)):
                    g.circle(cx2, cy2, rr); g.fill('#8A8698', .7)
        else:
            with g.at(x, 860, S(out_back(p)), rot=.3):
                g.smooth([(-90, -20), (-50, -80), (30, -76), (92, -20), (70, 60), (-10, 84), (-80, 50)], close=True)
                g.fill('#5A4A3A')
                for cx2, cy2, rr in ((-30, -10, 14), (30, 20, 10), (10, -40, 8)):
                    g.circle(cx2, cy2, rr); g.fill('#3A2E24')
                g.glow(-60, 40, 80, AMBER, .25)
        label(g, x, 1010, name, p, 230 if name == 'METEORITES' else 170, PLATE, '#FFFFFF', 24, 50)
        label(g, x, 1090, '0.720%', p, 170, GREEN, PLATE, 30, 60)
    label(g, CX, 660, 'SAME EVERYWHERE', I.at('everywhere', .5), 380, '#FFFFFF', PLATE, 30, 62)
    g.ctx.restore()


def s5(g, u, I):          # but this ore came up short
    g.card(110, 590, 760, 560, '#1E1040', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    drop = I.at('short', .9)
    base, H = 1080, 300
    bar(g, 240, base, 160, H, 1.0, GREEN)
    bar(g, 580, base, 160, H, 1.0 - .1 * drop, AMBER)
    g.ctx.move_to(220, base - H); g.ctx.line_to(760, base - H); g.stroke('#FFFFFF', 3, .6, dash=[10, 10])
    g.text(320, base + 50, 'NORMAL', 28, '#FFFFFF')
    g.text(660, base + 50, 'OKLO', 28, '#FFFFFF')
    g.text(320, base - H - 20, '0.720%', 34, GREEN)
    g.text(660, base - H - 20 + 30 * drop, '0.717%' if drop > .5 else '0.720%', 34, AMBER)
    # magnifier over the gap
    if drop > 0:
        mx, my = 805, base - H + 70
        with g.at(mx, my, S(out_back(drop))):
            g.circle(0, 0, 54); g.fill('#E8F0FF', .15)
            g.circle(0, 0, 54); g.stroke('#D8B060', 9)
            with g.at(40, 40, 1, rot=-.8):
                g.rrect(-10, 0, 20, 70, 8); g.fill('#7A5038')
    g.ctx.restore()
    stamp(g, CX, 660, 'A TINY GAP', I.at('short', .5), RED, 300, 38)


def s6(g, u, I):          # in the rock they found leftovers of nuclear fission
    g.card(110, 590, 760, 560, '#1E1040', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    # a rock sample on the left with a glowing vein
    with g.at(270, 930):
        g.smooth([(-140, 20), (-110, -90), (-20, -130), (100, -100), (150, 0), (110, 100), (-60, 120)], close=True)
        g.fill('#4A3A5E')
        g.smooth([(-100, 10), (-40, -30), (40, 0), (110, -40)]); g.stroke(GREEN, 10, .8)
        g.glow(0, -10, 120, GREEN, .25)
    # the split, looping
    ph = ((I.t - I.start) * .55) % 1
    fission(g, 640, 900, 52, ph, I.t, 1.0, 4)
    g.ctx.restore()
    label(g, 270, 1110, 'OKLO ROCK', prog(u, 0, .4), 230, PLATE, '#FFFFFF', 28, 58)
    label(g, 640, 1110, 'FISSION LEFTOVERS', I.at('leftovers', .5), 360, GREEN, PLATE, 28, 62)
    label(g, 640, 680, 'ATOMS SPLIT', I.at('fission', .5), 260, '#FFFFFF', PLATE, 28, 60)


def s7(g, u, I):          # that uranium had been burned nearly two billion years ago
    night(g, '#0E0628', '#2A1650', 26, 13)
    # timeline from deep past to 1972
    y = 940
    g.rrect(140, y - 8, 700, 16, 8); g.fill('#3A2A5E')
    back = ease(prog(I.t, I.start + .2, I.word('billion') + .2))
    mx = lerp(800, 180, back)
    g.rrect(mx, y - 8, 820 - mx, 16, 8); g.paint(g.lgrad(mx, 0, 820, 0, [(0, GREEN), (1, LILAC)]))
    for k in range(11):
        x = 180 + k * 62
        g.ctx.move_to(x, y - 22); g.ctx.line_to(x, y + 22); g.stroke('#8A7AA8', 3, .7)
    g.circle(800, y, 16); g.fill(LILAC)
    g.text(800, y + 70, '1972', 32, '#FFFFFF')
    g.glow(mx, y, 90, GREEN, .7)
    g.circle(mx, y, 20); g.fill('#E8FFF0')
    # the young Earth at the far end
    rev = I.at('billion', .7)
    with g.at(220, 780, S(.4 + .6 * out_back(rev))):
        g.glow(0, 0, 130, ORANGE, .4)
        g.circle(0, 0, 80); g.paint(g.rgrad(-20, -20, 100, [(0, '#5A8AD8'), (1, '#2A3A6A')]))
        g.smooth([(-50, -20), (-10, -50), (30, -30), (20, 10), (-30, 20)], close=True); g.fill('#6A5A3A')
    g.ctx.restore()
    with g.at(600, 760, S(out_back(rev))):
        g.text(0, 20, 'NEARLY', 34, '#FFFFFF')
        g.text(0, 90, '2 BILLION', 70, GREEN, shadow=5)
        g.text(0, 140, 'YEARS AGO', 34, '#FFFFFF')
    label(g, 400, 1080, 'ALREADY BURNED', I.at('burned', .5), 340, AMBER, PLATE, 28, 62)


def s8(g, u, I):          # the rock had been a natural nuclear reactor
    hot = .6 + .4 * I.at('reactor', 1.0)
    cross_section(g, I.t, heat=hot, seed=6)
    for k in range(4):
        ph = ((I.t - I.start) * .6 + k / 4) % 1
        g.ellipse(CX, 980, 230 + 200 * ph, 95 + 90 * ph); g.stroke(GREEN, 4, .5 * (1 - ph) * hot)
    atom_icon(g, CX, 985, 70, I.t, 1.0, '#E8FFF0')
    g.ctx.restore()
    label(g, CX, 1120, 'NATURAL REACTOR', I.at('natural', .5), 360, GREEN, PLATE, 30, 64)
    hoot(g, 760, 762, 80, I.t, 'wow', look=(-.6, .7))


def s9(g, u, I):          # back then uranium was richer, like power plant fuel today
    g.card(110, 590, 760, 560, '#1E1040', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    rich = ease(prog(I.t, I.start + .1, I.word('richer') + .3))
    base = 1060
    bar(g, 170, base, 140, 360, .23 + .77 * rich, GREEN)
    bar(g, 370, base, 140, 360, .23, '#7A6A9A')
    g.text(240, base + 46, 'THEN', 28, '#FFFFFF')
    g.text(440, base + 46, 'TODAY', 28, '#FFFFFF')
    if rich > .05:
        g.text(240, base - 30 - 360 * (.23 + .77 * rich) + 2, '~3%', 34, GREEN)
    g.text(440, base - 30 - 360 * .23, '0.7%', 34, '#D8D0E8')
    # power plant fuel: a cooling tower and pellets
    pp = I.at('power', .6)
    with g.at(700, 880, S(out_back(pp))):
        g.poly([(-90, 140), (-60, 0), (-75, -110), (75, -110), (60, 0), (90, 140)]); g.paint(g.vgrad(-110, 140, [(0, '#B8B0D0'), (1, '#6A6288')]))
        g.smoke(0, -110, I.t, .4, '#F4F0FF', .5, 5, 2)
        for k in range(3):
            g.rrect(-70 + k * 50, 160, 40, 56, 10); g.paint(g.vgrad(160, 216, [(0, '#5ADA8A'), (1, '#1E7A44')]))
    g.ctx.restore()
    label(g, 340, 660, 'RICHER FUEL', I.at('richer', .5), 270, GREEN, PLATE, 30, 62)
    label(g, 700, 660, 'LIKE TODAY', I.at('today', .5), 240, '#FFFFFF', PLATE, 28, 60)


def s10(g, u, I):         # groundwater seeped in and slowed the neutrons, starting a chain reaction
    cross_section(g, I.t, heat=.45 + .55 * I.at('chain', 1.0), seed=8)
    drops(g, 300, 690, 780, 930, I.t, 1.0, 9, .55, 5)
    # neutrons: fast streaks above the ore, slow dots inside
    slow = I.at('slowed', .8)
    for k in range(5):
        ph = ((I.t - I.start) * (1.6 - 1.1 * slow) + k / 5) % 1
        x = lerp(300, 680, ph)
        y = 960 + 40 * math.sin(k * 2.1)
        neutron(g, x, y, 10, .9, trail=60 * (1 - slow))
    chain = I.at('chain', 1.2)
    for k in range(5):
        on = clamp(chain * 5 - k)
        if on > 0:
            g.glow(330 + k * 80, 1000 + 20 * math.sin(k), 50, '#FFFFFF', .6 * on)
    g.ctx.restore()
    label(g, 680, 650, 'GROUNDWATER', first(I, 'groundwater', u), 270, WATER, PLATE, 28, 60)
    label(g, 260, 1120, 'NEUTRONS SLOW', I.at('slowed', .5), 300, '#FFFFFF', PLATE, 26, 58)
    label(g, 680, 1120, 'CHAIN REACTION', I.at('chain', .5), 310, GREEN, PLATE, 26, 58)


def s11(g, u, I):         # the heat boiled the water off, and it shut down
    boil = I.at('boiled', 1.0)
    off = I.at('shut', 1.0)
    hot = (1 - off) * 1.0 + off * .12
    cross_section(g, I.t, heat=hot, seed=8, col=mix(GREEN, ORANGE, boil * (1 - off)))
    drops(g, 300, 690, 780, 930, I.t, 1 - boil, 9, .55, 5)
    steam(g, CX, 900, I.t, boil, 4)
    g.ctx.restore()
    # water gauge
    g.card(740, 600, 120, 300, PLATE, 20, border=LILAC)
    lvl = 1 - boil
    if lvl > .02:
        g.rrect(760, 880 - 240 * lvl, 80, 240 * lvl, 10); g.paint(g.vgrad(640, 880, [(0, '#8AD8FF'), (1, '#2A7AB8')]))
    g.text(800, 940, 'WATER', 24, '#FFFFFF')
    label(g, 280, 650, 'TOO HOT', I.at('heat', .5), 200, ORANGE, PLATE, 30, 60)
    stamp(g, CX, 1100, 'SHUTS DOWN', I.at('shut', .5), LILAC, 320, 38, rot=-.05)


def s12(g, u, I):         # then water returned, and it switched back on
    back = I.at('water', 1.0)
    on = I.at('switched', .8)
    cross_section(g, I.t, heat=.12 + .88 * on, seed=8)
    drops(g, 300, 690, 780, 930, I.t, back, 9, .55, 5)
    g.ctx.restore()
    # a big toggle switch
    with g.at(780, 690):
        g.rrect(-60, -60, 120, 120, 26); g.fill(PLATE)
        g.rrect(-60, -60, 120, 120, 26); g.stroke(LILAC, 4)
        g.rrect(-22, -44, 44, 88, 22); g.fill('#0E0620')
        ky = lerp(26, -26, ease(on))
        g.glow(0, ky, 50, GREEN, .6 * on)
        g.circle(0, ky, 20); g.fill(mix('#8A8AA8', GREEN, on))
    g.text(780, 790, 'ON' if on > .5 else 'OFF', 30, GREEN if on > .5 else '#D8D0E8')
    label(g, 260, 650, 'WATER BACK', first(I, 'water', u), 250, WATER, PLATE, 28, 60)


def s13(g, u, I):         # trapped gas hints at thirty minutes on, then hours of rest
    g.card(110, 590, 760, 560, '#1E1040', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    # a crystal grain with trapped gas bubbles
    with g.at(270, 900):
        g.poly([(0, -150), (90, -70), (100, 80), (0, 150), (-100, 80), (-90, -70)]); g.fill('#5A4A7A', .9)
        g.poly([(0, -150), (90, -70), (100, 80), (0, 150), (-100, 80), (-90, -70)]); g.stroke(LILAC, 4, .7)
        g.poly([(0, -150), (90, -70), (0, -10), (-90, -70)]); g.fill('#FFFFFF', .08)
        for k, (bx, by, br) in enumerate(((-30, -20, 16), (30, 30, 12), (-10, 70, 10), (40, -60, 9), (-50, 40, 8))):
            jig = 3 * math.sin(I.t * 3 + k)
            g.glow(bx, by + jig, br * 3, GLOW, .4)
            g.circle(bx, by + jig, br); g.fill('#E8FFF0', .85)
    # clock: green 30-minute wedge then a long lilac rest
    cx2, cy2, r = 640, 890, 150
    g.circle(cx2, cy2, r + 12); g.fill(PAPER)
    onp = I.at('thirty', .8)
    offp = I.at('hours', 1.0)
    a0 = -math.pi / 2
    # one full turn = one 3-hour cycle: 30 minutes on (1/6), 2.5 hours off (5/6)
    if onp > 0:
        g.ctx.move_to(cx2, cy2); g.ctx.arc(cx2, cy2, r, a0, a0 + math.tau / 6 * onp); g.ctx.close_path(); g.fill(GREEN)
    if offp > 0:
        g.ctx.move_to(cx2, cy2); g.ctx.arc(cx2, cy2, r, a0 + math.tau / 6, a0 + math.tau / 6 + math.tau * 5 / 6 * offp); g.ctx.close_path(); g.fill(LILAC, .8)
    for k in range(12):
        ang = k * math.tau / 12
        g.ctx.move_to(cx2 + math.cos(ang) * (r - 6), cy2 + math.sin(ang) * (r - 6))
        g.ctx.line_to(cx2 + math.cos(ang) * (r + 8), cy2 + math.sin(ang) * (r + 8)); g.stroke(INK, 5)
    hand = a0 + math.tau / 6 * onp + math.tau * 5 / 6 * offp
    g.ctx.move_to(cx2, cy2); g.ctx.line_to(cx2 + math.cos(hand) * (r - 30), cy2 + math.sin(hand) * (r - 30)); g.stroke(INK, 8)
    g.circle(cx2, cy2, 12); g.fill(INK)
    g.ctx.restore()
    label(g, 270, 660, 'TRAPPED XENON', first(I, 'trapped', u), 290, '#FFFFFF', PLATE, 26, 58)
    label(g, 640, 660, '3-HOUR CYCLE', prog(u, .2, .6), 250, PLATE, '#FFFFFF', 26, 58)
    label(g, 510, 1110, '~30 MIN ON', I.at('thirty', .5), 220, GREEN, PLATE, 28, 58)
    label(g, 745, 1110, '~2.5 HRS OFF', I.at('hours', .5), 220, LILAC, PLATE, 26, 58)


def s14(g, u, I):         # off and on for hundreds of thousands of years
    g.card(110, 590, 760, 560, '#1E1040', 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)
    # scrolling on/off pulse train
    sc = (I.t - I.start) * 160
    y0 = 960
    g.ctx.move_to(110, y0)
    x = 110
    while x < 880:
        ph = ((x + sc) % 120) / 120
        yy = y0 - (150 if ph < .2 else 0)
        g.ctx.line_to(x, yy)
        x += 4
    g.stroke(GREEN, 6)
    for k in range(8):
        px = 110 + ((k * 120 - sc) % 960)
        if 110 < px < 880:
            g.glow(px + 12, y0 - 150, 50, GREEN, .35)
    g.ctx.move_to(110, y0 + 4); g.ctx.line_to(880, y0 + 4); g.stroke('#6A5A8A', 2, .6)
    g.ctx.restore()
    label(g, 300, 660, 'ON, OFF, ON...', prog(u, 0, .4), 300, '#FFFFFF', PLATE, 28, 60)
    with g.at(CX, 1080, S(out_back(I.at('hundreds', .6)))):
        g.pill(0, 0, 560, 96, GREEN, None)
        g.text(0, 16, '100,000s OF YEARS', 46, PLATE)


def s15(g, u, I):         # much of its waste barely moved, a lesson for nuclear storage
    cross_section(g, I.t, heat=.25, seed=9)
    R = random.Random(4)
    for i in range(22):
        ang = R.uniform(0, math.tau)
        d = R.uniform(.3, 1.08)
        x = CX + math.cos(ang) * 230 * d
        y = 980 + math.sin(ang) * 95 * d + 2 * math.sin(I.t * 2 + i)
        g.circle(x, y, 8); g.fill(AMBER, .9)
    # a ruler showing only centimetres
    rp = I.at('barely', .6)
    if rp > 0:
        with g.at(CX + 250, 900, S(out_back(rp))):
            g.rrect(0, -20, 150, 40, 6); g.fill(PAPER)
            for k in range(11):
                g.ctx.move_to(10 + k * 13, -20); g.ctx.line_to(10 + k * 13, -20 + (16 if k % 5 == 0 else 9)); g.stroke(INK, 2)
            g.text(75, 14, 'cm', 20, INK)
    # a modern storage tunnel with canisters on the right of the surface
    sp = I.at('storage', .6)
    if sp > 0:
        with g.at(220, 840, S(.8 * out_back(sp))):
            g.rrect(-110, -60, 220, 120, 50); g.fill('#0E0620')
            g.rrect(-110, -60, 220, 120, 50); g.stroke(LILAC, 4)
            for k in range(3):
                g.rrect(-80 + k * 56, -24, 44, 64, 10); g.paint(g.vgrad(-24, 40, [(0, '#C8C8D8'), (1, '#7A7A92')]))
    g.ctx.restore()
    label(g, CX, 1120, 'BARELY MOVED', first(I, 'barely', u), 300, AMBER, PLATE, 30, 62)
    label(g, 640, 680, 'NUCLEAR STORAGE', I.at('storage', .5), 330, '#FFFFFF', PLATE, 26, 58)
    if sp > 0:
        g.arrow(470, 700, 330, 790, '#FFFFFF', 5, 24, .7 * sp)


def s16(g, u, I):         # the only natural reactor ever found. could there be another?
    night(g, '#0E0628', '#2A1650', 30, 15)
    globe(g, CX, 900, 200, I.t, pin=1.0)
    q = I.at('another', .6)
    for k, (qx, qy) in enumerate(((210, 740), (770, 760), (230, 1060), (770, 1050))):
        if q > 0:
            with g.at(qx, qy + 6 * math.sin(I.t * 2 + k), S(out_back(q))):
                g.qmark(0, 0, 70, LILAC, .9)
    g.ctx.restore()
    label(g, CX, 650, 'ONLY ONE FOUND', first(I, 'only', u), 330, GREEN, PLATE, 30, 62)
    hoot(g, 770, 1150, 100, I.t, 'think', look=(-.6, -.4))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16])}
