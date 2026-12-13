"""Strange But True #18: Death Valley's sailing stones (Racetrack Playa). Visual zone y 560-1180, centre x 490.
Calm nature mystery, never scary. Rocks are shaded irregular stones; trails are grooves in cracked mud; the
scientists are faceless silhouettes. Every shot has its main props on screen from its first frame."""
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
RED = '#FF5C7A'
SIL = '#160A28'
PAPER = '#F4EEDC'
INK = '#3A2A4A'
ICE = '#CFEFFF'
WATER = '#5CC8FF'
MUD_N = ('#5E4E78', '#9A88AE')     # moonlit mud, far to near
MUD_D = ('#B8A07E', '#E2CFA8')     # sunlit mud
ROCKC = ['#4A3E5A', '#5A4A62', '#463A52']


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def clip_panel(g, x=90, y=560, w=800, h=620, r=36):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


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


# ------------------------------------------------------------------ props
def rock(g, x, y, r, seed=0, col=None, a=1.0, lit=1.0):
    """A shaded irregular stone sitting on the ground at (x, y); r is its half-width."""
    R = random.Random(seed)
    col = col or ROCKC[seed % len(ROCKC)]
    g.shadow(x + r * .15, y + r * .08, r * 1.05, r * .26, .45 * a)
    n = 8
    pts = []
    for i in range(n):
        ang = math.pi + i * math.pi / (n - 1)
        rr = r * R.uniform(.82, 1.08)
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr * R.uniform(.55, .8)))
    pts.append((x + r * .9, y + r * .12)); pts.append((x - r * .9, y + r * .12))
    g.smooth(pts, close=True)
    g.paint(g.lgrad(x - r, y - r, x + r * .6, y + r * .2, [(0, mix(col, '#E8DCF8', .45 * lit)), (.55, col), (1, mix(col, '#000000', .35))]))
    g.smooth([(x - r * .55, y - r * .45), (x - r * .1, y - r * .62), (x + r * .3, y - r * .5)])
    g.stroke('#FFFFFF', max(2, r * .07), .22 * lit)


def trail(g, pts, w=14, a=1.0, glow=0.0, upto=1.0):
    """A groove in the mud along pts (from the start of the track to the rock). upto clips how much is drawn."""
    if upto <= 0 or len(pts) < 2:
        return
    n = len(pts) - 1
    full = upto * n
    k = int(full)
    seg = pts[:k + 1]
    if k < n:
        f = full - k
        seg.append((lerp(pts[k][0], pts[k + 1][0], f), lerp(pts[k][1], pts[k + 1][1], f)))
    if glow > 0:
        g.smooth(seg); g.stroke(GREEN, w * 2.4, .18 * glow * a)
    g.smooth(seg); g.stroke('#2A1E3A', w, .55 * a)
    g.ctx.save(); g.ctx.translate(0, w * .35)
    g.smooth(seg); g.stroke('#E8DCF0', max(2, w * .22), .35 * a)
    g.ctx.restore()
    if glow > 0:
        g.smooth(seg); g.stroke(GLOW, max(2, w * .25), .55 * glow * a)


def end_of(pts, upto):
    n = len(pts) - 1
    full = clamp(upto) * n
    k = min(int(full), n - 1)
    f = full - k
    return lerp(pts[k][0], pts[k + 1][0], f), lerp(pts[k][1], pts[k + 1][1], f)


def curve(x0, y0, x1, y1, bend=.2, n=8):
    """Points on a gentle S-curve from (x0, y0) to (x1, y1)."""
    out = []
    for i in range(n + 1):
        f = i / n
        dx, dy = x1 - x0, y1 - y0
        off = bend * math.sin(f * math.pi) * math.hypot(dx, dy)
        nx, ny = -dy / (math.hypot(dx, dy) or 1), dx / (math.hypot(dx, dy) or 1)
        out.append((x0 + dx * f + nx * off, y0 + dy * f + ny * off))
    return out


def silhouette(g, x, y, h, a=1.0, face=1, arm=0.0):
    """Faceless person in one dark tone with a lilac rim; arm lifts the front arm (0..1)."""
    s = h / 600
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        g.glow(0, -300, 280, '#C8B8F0', .16)
        for side in (-1, 1):
            g.rrect(side * 28 - 22, -250, 44, 250, 20); g.fill(SIL)
        g.rrect(-80, -470, 160, 250, 40); g.fill(SIL)
        with g.at(-84, -440, 1, rot=.15):
            g.rrect(-20, 0, 40, 200, 20); g.fill(SIL)
        with g.at(84, -440, 1, rot=-.15 - 1.9 * arm):
            g.rrect(-20, 0, 40, 200, 20); g.fill(SIL)
        g.rrect(-18, -500, 36, 40, 10); g.fill(SIL)
        g.circle(0, -550, 62); g.fill(SIL)
        g.ctx.arc(0, -550, 62, math.pi * 1.1, math.pi * 1.9); g.stroke(LILAC, 5, .55)
        g.ctx.arc(0, -470, 80, math.pi * 1.15, math.pi * 1.85); g.stroke(LILAC, 3, .35)


def gps(g, x, y, s, t, a=1.0, seed=0):
    """A small tracker box with an antenna and a blinking green light, sitting on a rock top."""
    with g.at(x, y, S(s), alpha=a):
        g.rrect(-22, -26, 44, 26, 6); g.fill('#20202E')
        g.rrect(-22, -26, 44, 26, 6); g.stroke('#8A8AA8', 2)
        g.ctx.move_to(14, -26); g.ctx.line_to(20, -62); g.stroke('#C8C8D8', 3)
        blink = .5 + .5 * (math.sin(t * 5 + seed) > 0)
        g.glow(-8, -13, 16, GREEN, .7 * blink)
        g.circle(-8, -13, 5); g.fill(GREEN, .4 + .6 * blink)


def anemometer(g, x, y, h, t, a=1.0, spin=1.0):
    """A weather-station mast with spinning cups and a little vane."""
    with g.at(x, y, 1, alpha=a):
        g.ctx.move_to(-40, 0); g.ctx.line_to(0, -h * .35); g.ctx.line_to(40, 0); g.stroke('#8A8AA8', 4)
        g.rrect(-5, -h, 10, h, 4); g.fill('#B8B8CC')
        g.rrect(-24, -h * .55, 48, 36, 6); g.fill('#E8E8F0')
        g.rrect(-18, -h * .55 + 8, 36, 10, 3); g.fill('#3A6AB8')
        ang0 = t * 6 * spin
        for k in range(3):
            ang = ang0 + k * math.tau / 3
            cxp, cyp = math.cos(ang) * 46, math.sin(ang) * 12
            g.ctx.move_to(0, -h); g.ctx.line_to(cxp, -h + cyp); g.stroke('#C8C8D8', 3)
            g.circle(cxp, -h + cyp, 11); g.fill('#F4F4FA' if math.sin(ang) > 0 else '#A8A8BE')
        g.circle(0, -h, 7); g.fill('#5A5A72')


def camera(g, x, y, s=1.0, a=1.0, t=0.0):
    """A time-lapse camera on a tripod."""
    with g.at(x, y, S(s), alpha=a):
        for dx in (-50, 0, 50):
            g.ctx.move_to(0, -150); g.ctx.line_to(dx, 0); g.stroke('#6A6A86', 6)
        g.rrect(-50, -210, 100, 64, 12); g.fill('#2A2A3A')
        g.rrect(-50, -210, 100, 64, 12); g.stroke('#8A8AA8', 3)
        g.circle(36, -178, 24); g.fill('#4A4A62')
        g.circle(36, -178, 14); g.fill('#1A2A4A')
        g.circle(31, -183, 5); g.fill('#FFFFFF', .6)
        rec = math.sin(t * 3) > 0
        g.circle(-30, -196, 6); g.fill(RED, .9 if rec else .25)


def mountains(g, base, col='#241640', col2='#1A0E30', seed=1):
    R = random.Random(seed)
    for k, (c, hmax) in enumerate(((col, 120), (col2, 80))):
        pts = [(80, base + 4)]
        x = 80
        while x < 920:
            pts.append((x, base - R.uniform(.35, 1) * hmax))
            x += R.uniform(60, 110)
        pts += [(920, base - 40), (920, base + 4)]
        g.smooth(pts, close=True); g.fill(c)


def proj(xn, z, horizon):
    """Ground plane to screen: xn -1..1 across, z 0 (horizon) .. 1 (panel bottom)."""
    y = horizon + (1180 - horizon) * z
    return CX + xn * (200 + 520 * z), y


def ground(g, horizon, mud=MUD_N, crack='#3A2C50', a=.55, seed=2, rows=11):
    """The flat lakebed in perspective, with a polygon crack network."""
    g.rrect(80, horizon, 820, 1200 - horizon, 0); g.paint(g.vgrad(horizon, 1180, [(0, mud[0]), (1, mud[1])]))
    R = random.Random(seed)
    zs = [(i / rows) ** 1.7 for i in range(rows + 1)]
    for i in range(1, rows + 1):
        z = zs[i]
        pts = [proj(-2.2 + j * .2, z + R.uniform(-.006, .006) * z, horizon) for j in range(23)]
        g.poly(pts, close=False); g.stroke(crack, 1 + 2.5 * z, a)
    for i in range(rows):
        z0, z1 = zs[i], zs[i + 1]
        step = .34 if i > 2 else .5
        off = (i % 2) * step / 2
        xn = -2.2 + off
        while xn < 2.2:
            jit = R.uniform(-.05, .05)
            x0, y0 = proj(xn + jit, z0, horizon)
            x1, y1 = proj(xn + jit + R.uniform(-.06, .06), z1, horizon)
            g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(crack, 1 + 2.5 * z1, a)
            xn += step


def ground_cracks(g, horizon, crack, a, seed, rows, wmul=1.0):
    """Only the crack lines of ground(), for ice breaking into panels."""
    R = random.Random(seed)
    zs = [(i / rows) ** 1.5 for i in range(rows + 1)]
    for i in range(1, rows + 1):
        z = zs[i]
        pts = [proj(-2.2 + j * .2, clamp(z + R.uniform(-.03, .03) * z), horizon) for j in range(23)]
        g.poly(pts, close=False); g.stroke(crack, (1 + 3 * z) * wmul, a)
    for i in range(rows):
        z0, z1 = zs[i], zs[i + 1]
        xn = -2.2 + R.uniform(0, .4)
        while xn < 2.2:
            x0, y0 = proj(xn, z0, horizon)
            x1, y1 = proj(xn + R.uniform(-.15, .15), z1, horizon)
            g.ctx.move_to(x0, y0); g.ctx.line_to(x1, y1); g.stroke(crack, (1 + 3 * z1) * wmul, a)
            xn += R.uniform(.5, .9)


def mud_top(g, x0, y0, w, h, col='#A8947A', crack='#6A5A4A', cell=74, seed=4, a=.7):
    """Cracked mud seen from above: a jittered brick-hex network."""
    g.rrect(x0, y0, w, h, 0); g.fill(col)
    R = random.Random(seed)
    rows = int(h / (cell * .8)) + 2
    cols = int(w / cell) + 2
    V = {}
    for r in range(rows):
        for c in range(cols):
            V[(r, c)] = (x0 + c * cell + (r % 2) * cell / 2 + R.uniform(-14, 14), y0 + r * cell * .8 + R.uniform(-10, 10))
    for (r, c), (x, y) in V.items():
        for nb in ((r, c + 1), (r + 1, c + (r % 2)), (r + 1, c - 1 + (r % 2))):
            if nb in V:
                x2, y2 = V[nb]
                g.ctx.move_to(x, y); g.ctx.line_to(x2, y2)
    g.stroke(crack, 3, a)


def night_sky(g, top='#120830', bot='#3A1C5E', horizon=820, stars=22, seed=3):
    """Night panel with stars. Leaves the clip OPEN."""
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, horizon, [(0, top), (1, bot)]))
    clip_panel(g)
    R = random.Random(seed)
    for k in range(stars):
        g.circle(R.uniform(110, 870), R.uniform(580, horizon - 60), R.uniform(1, 2.6)); g.fill('#FFFFFF', .5)


def day_sky(g, horizon=820):
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, horizon, [(0, '#6A4AB0'), (1, '#E8A8C8')]))
    clip_panel(g)


def playa(g, t, horizon=830, day=False, seed=3, moon=(780, 630)):
    """Sky, mountains and the cracked lakebed. Leaves the clip OPEN."""
    if day:
        day_sky(g, horizon)
        mountains(g, horizon, '#7A5A9A', '#5E4482', seed)
        ground(g, horizon, MUD_D, '#8A7256', .55, seed)
    else:
        night_sky(g, horizon=horizon, seed=seed)
        if moon:
            g.moon(moon[0], moon[1], 26)
        mountains(g, horizon, '#2E1E4E', '#22143E', seed)
        ground(g, horizon, MUD_N, '#3A2C50', .55, seed)


def panel_card(g, col='#1E1040'):
    g.card(110, 590, 760, 560, col, 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: moonlit playa, rocks at the ends of long trails
    playa(g, I.t, 820, seed=3)
    tr = [curve(130, 876, 300, 905, .1), curve(440, 850, 650, 886, -.1), curve(100, 955, 340, 1000, .1)]
    for k, (pts, r) in enumerate(zip(tr, (26, 30, 40))):
        trail(g, pts, 8 + 4 * k, 1.0, glow=.9)
        rock(g, pts[-1][0], pts[-1][1], r, k + 1)
    big = curve(900, 880, 620, 1080, .18, 10)
    trail(g, big, 30, 1.0, glow=1.0)
    rock(g, 620, 1080, 120, 4)
    g.ctx.restore()
    label(g, 300, 650, 'DEATH VALLEY', prog(u, .1, .5), 260, PLATE, GREEN, 28, 58)
    rock(g, 230, 1150, 50, 7)
    hoot(g, 230, 1110, 104, I.t, 'wow', look=(.7, -.1))


def s1(g, u, I):          # they sit on a dry lakebed, Racetrack Playa
    playa(g, I.t, 860, seed=5, moon=(450, 640))
    # the Grandstand outcrop on the far lakebed
    g.smooth([(560, 866), (585, 836), (630, 826), (672, 840), (690, 866)], close=True); g.fill('#3A2A4E')
    # a park sign
    sp = prog(u, 0, .45)
    with g.at(270, 1120, S(out_back(sp))):
        for dx in (-110, 110):
            g.rrect(dx - 10, -150, 20, 150, 4); g.fill('#5A3A2A')
        g.rrect(-170, -280, 340, 140, 16); g.fill('#6A4630')
        g.rrect(-158, -268, 316, 116, 10); g.stroke(PAPER, 3, .8)
        g.text(0, -222, 'RACETRACK', 40, PAPER)
        g.text(0, -176, 'PLAYA', 40, PAPER)
    for k, (x, y, r) in enumerate(((620, 960, 16), (760, 1010, 22), (520, 1060, 26))):
        trail(g, curve(x + 90, y - 30, x, y, .2), 5 + 3 * k, .9)
        rock(g, x, y, r, k + 2)
    g.ctx.restore()
    label(g, 660, 660, 'DRY LAKEBED', I.at('lakebed', .5), 270, PAPER, PLATE, 30, 62)
    label(g, 660, 740, '~3 MILES LONG', I.at('racetrack', .5), 280, GREEN, PLATE, 28, 58)


def s2(g, u, I):          # hundreds lie at the ends of long trails
    panel_card(g)
    mud_top(g, 110, 590, 760, 560, '#9C8A70', '#6E5C48', 70, 4, .6)
    R = random.Random(8)
    grow = ease(prog(I.t, I.start, I.word('trails') + .4))
    for i in range(34):
        x, y = R.uniform(150, 840), R.uniform(640, 1120)
        ang = R.uniform(-.5, .5) + (math.pi if i % 3 == 0 else 0)
        ln = R.uniform(60, 220)
        x0, y0 = x - math.cos(ang) * ln, y - math.sin(ang) * ln
        pts = curve(x0, y0, x, y, R.uniform(-.2, .2), 6)
        trail(g, pts, 5, .9, glow=.4, upto=.35 + .65 * grow)
        ex, ey = end_of(pts, .35 + .65 * grow)
        r = R.uniform(9, 17)
        g.ellipse(ex + 3, ey + 4, r, r * .8); g.fill('#000000', .25)
        g.ellipse(ex, ey, r, r * .82); g.paint(g.rgrad(ex - r * .3, ey - r * .3, r * 1.3, [(0, '#8A7A9A'), (1, '#3A2E48')]))
    g.ctx.restore()
    label(g, 290, 660, 'HUNDREDS', first(I, 'hundreds', u), 230, GREEN, PLATE, 32, 64)
    label(g, 640, 1110, 'TRAILS', I.at('trails', .5), 180, PAPER, PLATE, 30, 60)


def s3(g, u, I):          # some weighing up to seven hundred pounds
    playa(g, I.t, 800, seed=9, moon=(470, 640))
    trail(g, curve(900, 900, 560, 1000, .12, 10), 30, 1.0, glow=.6)
    rock(g, 560, 1010, 160, 6, '#54465E')
    silhouette(g, 250, 1130, 300, 1.0, 1)
    g.ctx.restore()
    p = I.at('seven', .6)
    if p > 0:
        with g.at(690, 700, S(out_back(p)), rot=.06):
            g.ctx.move_to(0, 50); g.ctx.line_to(-90, 220); g.stroke(PAPER, 3, .7)
            g.rrect(-130, -50, 260, 100, 18); g.fill(PAPER)
            g.circle(-104, 0, 10); g.fill(INK)
            g.text(14, 18, '700 LB', 50, INK)
    label(g, 250, 650, 'FOR SCALE', prog(u, .1, .5), 200, PLATE, '#FFFFFF', 24, 52)


def s4(g, u, I):          # for decades, nobody had ever seen one move
    playa(g, I.t, 820, seed=11)
    trail(g, curve(820, 930, 470, 1020, .15), 18, 1.0, glow=.4)
    rock(g, 470, 1020, 60, 3)
    g.ctx.restore()
    # a calendar flipping through the decades
    yrs = ['1940s', '1950s', '1960s', '1970s', '1980s', '1990s', '2000s']
    f = clamp((I.t - I.start) / max(.5, I.word('seen') - I.start))
    k = min(len(yrs) - 1, int(f * len(yrs)))
    with g.at(240, 760):
        g.rrect(-110, -90, 220, 190, 18); g.fill(PAPER)
        g.rrect(-110, -90, 220, 56, 18); g.fill(RED)
        g.rrect(-110, -50, 220, 16, 0); g.fill(RED)
        for dx in (-60, 60):
            g.rrect(dx - 7, -108, 14, 36, 6); g.fill('#8A8AA8')
        g.text(0, 54, yrs[k], 50, INK)
    # eye with a slash: never seen
    ep = I.at('seen', .6)
    with g.at(700, 760, S(.6 + .4 * out_back(ep)) if ep > 0 else .6, alpha=.35 + .65 * ep):
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-40, -54, 40, -54, 80, 0); g.ctx.curve_to(40, 54, -40, 54, -80, 0)
        g.fill(PAPER)
        g.circle(0, 0, 30); g.fill(INK)
        g.circle(-8, -8, 9); g.fill('#FFFFFF')
        g.ctx.move_to(-80, 60); g.ctx.line_to(80, -60); g.stroke(RED, 12)
    label(g, 240, 900, 'STUDIED SINCE 1940s', prog(u, .1, .5), 330, GREEN, PLATE, 24, 54)
    stamp(g, CX, 1120, 'NEVER SEEN MOVING', I.at('seen', .5), RED, 440, 36)


def theory_card(g, x, y, p, name, t, kind):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.rrect(-170, -115, 340, 230, 24); g.fill('#2A1656')
        g.rrect(-170, -115, 340, 230, 24); g.stroke(LILAC, 4, .7)
        if kind == 0:      # hurricane: a spinning spiral
            with g.at(0, -20, 1, rot=-t * 2.5):
                for k in range(3):
                    g.ctx.new_path()
                    for i in range(40):
                        ang = k * math.tau / 3 + i * .12
                        rr = 6 + i * 1.6
                        (g.ctx.line_to if i else g.ctx.move_to)(math.cos(ang) * rr, math.sin(ang) * rr)
                    g.stroke('#E8E0F8', 8, .85)
                g.circle(0, 0, 10); g.fill(PLATE)
        elif kind == 1:    # dust devil: a swaying funnel
            for i in range(8):
                f = i / 7
                sway = 10 * math.sin(t * 3 + f * 3)
                g.ellipse(sway * f, 50 - i * 18, 14 + 46 * f, 7 + 6 * f); g.stroke('#E2CFA8', 5, .4 + .5 * f)
            g.ellipse(0, 56, 50, 8); g.fill('#E2CFA8', .3)
        elif kind == 2:    # algae: a green slick under a rock
            g.ellipse(0, 40, 130, 26); g.fill('#3AA86A', .7)
            for k in range(6):
                g.circle(-100 + k * 40, 40 + 6 * math.sin(k * 2 + t * 2), 10); g.fill('#6AE89A', .5)
            rock(g, 10, 36, 52, 2)
        else:              # thick ice: a slab lifting a rock
            g.rrect(-110, 4, 220, 50, 10); g.paint(g.vgrad(4, 54, [(0, '#E8F8FF'), (1, '#8AC8E8')]))
            g.rrect(-110, 4, 220, 50, 10); g.stroke('#FFFFFF', 3, .7)
            rock(g, 0, 8 - 6 * math.sin(t * 2) ** 2, 50, 5)
        g.text(0, 98, name, 28, '#FFFFFF')
        g.qmark(140, -78, 44, AMBER, .9)


def s5(g, u, I):          # hurricane winds? dust devils? algae? thick ice?
    panel_card(g, '#180A36')
    items = [(300, 750, 'HURRICANE WINDS', 'hurricane'), (680, 750, 'DUST DEVILS', 'dust'),
             (300, 1000, 'SLIMY ALGAE', 'algae'), (680, 1000, 'THICK ICE', 'thick')]
    for k, (x, y, name, stem) in enumerate(items):
        p = first(I, stem, u)
        if p < 1:
            g.rrect(x - 170, y - 115, 340, 230, 24); g.stroke(LILAC, 3, .35, dash=[12, 10])
            g.qmark(x, y - 10, 70, LILAC, .3)
        theory_card(g, x, y, p, name, I.t, k)
    g.ctx.restore()


def s6(g, u, I):          # in 2011 scientists from Scripps tried something new
    playa(g, I.t, 840, seed=13, moon=None)
    g.sun(825, 650, 28, I.t, '#FFE08A')
    anemometer(g, 640, 1080, 280, I.t)
    silhouette(g, 330, 1150, 330, 1.0, 1, arm=.35 + .1 * math.sin(I.t * 2))
    silhouette(g, 470, 1130, 290, 1.0, -1)
    g.ctx.restore()
    with g.at(270, 690, S(out_back(prog(u, 0, .45)))):
        g.text(0, 34, '2011', 96, LILAC, shadow=5)
    label(g, 640, 680, 'SCRIPPS', I.at('scripps', .5), 210, GREEN, PLATE, 32, 64)
    label(g, 760, 1110, 'WEATHER STATION', I.at('something', .5), 310, PAPER, PLATE, 24, 54)


def s7(g, u, I):          # they fitted fifteen rocks with GPS trackers, then waited
    panel_card(g, '#1E1040')
    mud_top(g, 110, 590, 760, 560, '#8E7C66', '#5E4E3E', 80, 6, .5)
    on = I.at('trackers', 1.4)
    for i in range(15):
        r, c = divmod(i, 5)
        x, y = 210 + c * 140, 800 + r * 125
        rock(g, x, y, 40, i)
        gp = clamp(on * 15 - i)
        if gp > 0:
            gps(g, x, y - 26, .8 * out_back(gp), I.t, 1.0, i)
    g.ctx.restore()
    with g.at(CX, 670, S(out_back(first(I, 'fifteen', u)))):
        g.pill(0, 0, 330, 70, GREEN, '15 GPS ROCKS', PLATE, 32)
    # hourglass on 'waited'
    w = I.at('waited', .6)
    if w > 0:
        with g.at(790, 672, S(.65 * out_back(w)), rot=.15 * math.sin(I.t * 2)):
            g.poly([(-40, -60), (40, -60), (6, 0), (40, 60), (-40, 60), (-6, 0)]); g.fill('#E8F0FF', .5)
            g.poly([(-26, 46), (26, 46), (0, 16)]); g.fill(AMBER)
            g.rrect(-50, -70, 100, 14, 6); g.fill('#7A5038'); g.rrect(-50, 56, 100, 14, 6); g.fill('#7A5038')


def s8(g, u, I):          # one feared it would be the most boring experiment ever
    playa(g, I.t, 840, seed=14)
    camera(g, 640, 1110, 1.2, 1.0, I.t)
    for k, (x, y, r) in enumerate(((300, 1000, 30), (420, 1080, 24), (220, 1110, 36))):
        rock(g, x, y, r, k + 3)
    g.ctx.restore()
    # a clock racing round while nothing moves
    with g.at(300, 720):
        g.circle(0, 0, 70); g.fill(PAPER)
        for k in range(12):
            ang = k * math.tau / 12
            g.ctx.move_to(math.cos(ang) * 58, math.sin(ang) * 58); g.ctx.line_to(math.cos(ang) * 66, math.sin(ang) * 66); g.stroke(INK, 4)
        ang = (I.t - I.start) * 6
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(ang) * 52, math.sin(ang) * 52); g.stroke(INK, 6)
        ang2 = (I.t - I.start) * .5
        g.ctx.move_to(0, 0); g.ctx.line_to(math.cos(ang2) * 34, math.sin(ang2) * 34); g.stroke(INK, 8)
        g.circle(0, 0, 8); g.fill(INK)
    # Zzz drifting off the camera
    for k in range(3):
        ph = ((I.t - I.start) * .4 + k / 3) % 1
        g.text(700 + 50 * ph + k * 6, 920 - 100 * ph, 'z' if k else 'Z', 40 + 14 * k, '#E8E0F8', a=math.sin(ph * math.pi))
    bp = I.at('boring', .6)
    if bp > 0:
        with g.at(600, 690, S(out_back(bp))):
            g.rrect(-220, -60, 440, 120, 26); g.fill(PAPER)
            g.poly([(-60, 56), (-20, 56), (-80, 100)]); g.fill(PAPER)
            g.text(0, -8, '"THE MOST BORING', 30, INK)
            g.text(0, 34, 'EXPERIMENT EVER"', 30, INK)


def s9(g, u, I):          # in late 2013 rain and snow formed a pond
    night_sky(g, '#1A1040', '#4A3A6E', 820, 0, 17)
    mountains(g, 820, '#2E1E4E', '#22143E', 17)
    ground(g, 820, MUD_N, '#3A2C50', .5, 17)
    fill = ease(prog(I.t, I.word('rain') - .2, I.word('pond') + .3))
    # the pond spreads over the lakebed
    top = lerp(1180, 860, fill)
    g.rrect(80, top, 820, 1180 - top, 0); g.paint(g.vgrad(top, 1180, [(0, '#7ABCE0'), (1, '#3A7AB0')]))
    g.ctx.move_to(80, top); g.ctx.line_to(900, top); g.stroke('#E8F8FF', 3, .6 * fill)
    for k, (x, y, r) in enumerate(((300, 980, 30), (620, 1040, 40), (760, 930, 22))):
        rock(g, x, y, r, k + 1)
        if y > top:
            g.ellipse(x, y + 2, r * 1.3, r * .25); g.stroke('#E8F8FF', 2, .5)
    # rain and snow
    R = random.Random(5)
    rp = first(I, 'rain', u)
    sp = I.at('snow', .5)
    for i in range(26):
        x = R.uniform(120, 860)
        ph = ((I.t - I.start) * 1.4 + R.random()) % 1
        y = lerp(600, 1160, ph)
        if i % 2 == 0 and rp > 0:
            g.ctx.move_to(x, y); g.ctx.line_to(x - 6, y + 22); g.stroke('#B8E0FF', 3, .7 * rp)
        elif sp > 0:
            g.star(x + 10 * math.sin(I.t * 2 + i), lerp(600, 1160, (ph * .5 + R.random() * .5) % 1), 7, '#FFFFFF', .8 * sp, n=6, inner=.4)
    for k, x in enumerate((250, 520, 760)):
        g.cloud(x, 640, .9, '#5A4A7A', .95)
    g.ctx.restore()
    label(g, 280, 730, 'LATE 2013', prog(u, 0, .4), 220, LILAC, PLATE, 30, 60)
    label(g, 680, 1110, 'POND ~3 IN DEEP', I.at('pond', .5), 320, WATER, PLATE, 26, 58)


def s10(g, u, I):         # freezing nights covered it in ice thinner than a quarter inch
    night_sky(g, '#0E0628', '#2E1E56', 820, 30, 19)
    g.moon(760, 640, 26)
    mountains(g, 820, '#2E1E4E', '#22143E', 19)
    ground(g, 820, MUD_N, '#3A2C50', .5, 19)
    g.rrect(80, 860, 820, 320, 0); g.paint(g.vgrad(860, 1180, [(0, '#6AA8D0'), (1, '#2A6A9A')]))
    fz = ease(prog(I.t, I.start, I.word('ice') + .4))
    # frost creeping in from both edges
    for side in (-1, 1):
        w = 410 * fz
        x0 = 80 if side < 0 else 900 - w
        g.rrect(x0, 860, w, 320, 0); g.paint(g.vgrad(860, 1180, [(0, '#E8F8FF'), (1, '#A8D8F0')]))
        R = random.Random(3 if side < 0 else 4)
        for i in range(10):
            xx = R.uniform(x0, x0 + w)
            g.ctx.move_to(xx, R.uniform(870, 1170)); g.ctx.line_to(xx + R.uniform(-40, 40), R.uniform(870, 1170)); g.stroke('#FFFFFF', 2, .6 * fz)
    for k, (x, y, r) in enumerate(((300, 1000, 30), (640, 1050, 40))):
        rock(g, x, y, r, k + 1)
    g.ctx.restore()
    # thermometer
    with g.at(200, 760):
        g.rrect(-18, -120, 36, 200, 18); g.fill(PAPER)
        g.circle(0, 90, 30); g.fill(WATER)
        lvl = lerp(120, 40, ease(first(I, 'freezing', u, 1.2)))
        g.rrect(-8, 80 - lvl, 16, lvl + 10, 8); g.fill(WATER)
        g.ctx.move_to(18, 30); g.ctx.line_to(40, 30); g.stroke(INK, 3)
    label(g, 320, 700, 'BELOW 32°F', first(I, 'freezing', u), 220, WATER, PLATE, 26, 56)
    # an ice-thickness ruler inset
    qp = I.at('quarter', .6)
    if qp > 0:
        with g.at(660, 730, S(out_back(qp))):
            g.rrect(-170, -90, 340, 180, 20); g.fill(PLATE)
            g.rrect(-170, -90, 340, 180, 20); g.stroke(LILAC, 4)
            g.rrect(-130, -6, 260, 14, 3); g.paint(g.vgrad(-6, 8, [(0, '#FFFFFF'), (1, '#A8D8F0')]))
            g.rrect(-130, 8, 260, 40, 0); g.fill('#3A7AB0', .7)
            g.ctx.move_to(146, -6); g.ctx.line_to(146, 8); g.stroke(AMBER, 4)
            g.text(0, -40, 'UNDER 1/4 INCH', 30, '#FFFFFF')
            g.text(0, 78, 'ICE', 22, ICE)


def s11(g, u, I):         # around noon, the sun cracked the ice into giant panels
    day_sky(g, 820)
    sun = ease(first(I, 'noon', u, .9))
    g.sun(700, lerp(830, 650, sun), 42, I.t, '#FFE08A')
    mountains(g, 820, '#7A5A9A', '#5E4482', 21)
    g.rrect(80, 820, 820, 360, 0); g.paint(g.vgrad(820, 1180, [(0, '#C8E8F8'), (1, '#8AC0E0')]))
    cr = I.at('cracked', 1.0)
    # the sheet splits into panels: dark water shows in the cracks
    if cr > 0:
        g.ctx.save(); g.ctx.translate(0, 0)
        ground_cracks(g, 820, '#2A5A8A', .25 + .65 * cr, 12, 7, 1 + 3 * cr)
        g.ctx.restore()
    for k in range(6):
        ph = ((I.t - I.start) * .8 + k / 6) % 1
        g.sparkle(160 + k * 130, 900 + 40 * math.sin(k * 3), 10 * math.sin(ph * math.pi), '#FFFFFF', .9)
    rock(g, 520, 1040, 44, 2, lit=1.2)
    g.ctx.restore()
    label(g, 260, 660, 'NEAR NOON', first(I, 'noon', u), 220, AMBER, PLATE, 30, 60)
    label(g, CX, 1110, 'GIANT ICE PANELS', I.at('panels', .5), 350, ICE, PLATE, 28, 60)


def wind(g, t, a=1.0, y0=650, y1=820, n=7, speed=1.0):
    if a <= 0:
        return
    R = random.Random(2)
    for i in range(n):
        ph = (t * .6 * speed + i / n) % 1
        x = lerp(40, 940, ph)
        y = R.uniform(y0, y1)
        g.ctx.move_to(x - 120, y); g.ctx.curve_to(x - 80, y - 14, x - 40, y + 14, x, y)
        g.stroke('#FFFFFF', 4, .6 * a * math.sin(ph * math.pi))


def s12(g, u, I):         # a light breeze, about ten miles an hour, pushed them
    day_sky(g, 820)
    mountains(g, 820, '#7A5A9A', '#5E4482', 23)
    g.rrect(80, 820, 820, 360, 0); g.paint(g.vgrad(820, 1180, [(0, '#6AA8D0'), (1, '#3A7AB0')]))
    drift = 60 * ease(prog(I.t, I.word('pushed') - .3, I.word('pushed') + 1.5))
    R = random.Random(9)
    for k, (x, y, w, h) in enumerate(((150, 880, 260, 70), (440, 870, 300, 80), (180, 990, 340, 110), (560, 1000, 300, 100))):
        xx = x + drift * (1 + .2 * k)
        g.rrect(xx, y, w, h, 14); g.paint(g.vgrad(y, y + h, [(0, '#F4FCFF'), (1, '#B8E0F4')]))
        g.rrect(xx, y, w, h, 14); g.stroke('#FFFFFF', 3, .8)
    wind(g, I.t, first(I, 'breeze', u), 660, 860, 8)
    g.ctx.restore()
    with g.at(270, 690, S(out_back(I.at('ten', .6)))):
        g.pill(0, 0, 220, 74, PAPER, '~10 MPH', PLATE, 36)
    label(g, 650, 690, 'LIGHT BREEZE', first(I, 'breeze', u), 270, '#FFFFFF', PLATE, 28, 60)
    label(g, 650, 1120, 'PANELS DRIFT', I.at('pushed', .5), 270, ICE, PLATE, 28, 60)


def s13(g, u, I):         # and the ice shoved the rocks across the slick mud
    panel_card(g, '#2A1E4E')
    # side cross-section: mud, a thin water layer, an ice panel pressing a rock
    g.rrect(110, 1000, 760, 150, 0); g.paint(g.vgrad(1000, 1150, [(0, '#8A7458'), (1, '#5A4A3A')]))
    g.rrect(110, 940, 760, 60, 0); g.fill('#5CA8D8', .55)
    mv = ease(prog(I.t, I.word('shoved') - .1, I.start + 3.6))
    rx = lerp(420, 620, mv)
    # the groove left behind
    g.rrect(250, 996, rx - 250, 14, 6); g.fill('#3A2A22')
    g.rrect(250, 1010, rx - 250, 4, 2); g.fill('#B8A07E', .6)
    # the ice panel, thin, riding on the water
    ix = rx - 560
    g.rrect(ix, 930, 520, 16, 4); g.paint(g.vgrad(930, 946, [(0, '#FFFFFF'), (1, '#B8E0F4')]))
    g.rrect(ix, 930, 520, 16, 4); g.stroke('#FFFFFF', 2, .8)
    rock(g, rx + 40, 1004, 80, 6, '#5A4A62')
    for k in range(3):
        g.arrow(ix + 140 + k * 120, 900, ix + 220 + k * 120, 900, '#FFFFFF', 6, 22, .8)
    wind(g, I.t, 1.0, 640, 840, 6)
    g.ctx.restore()
    label(g, 260, 880, 'THIN ICE', prog(u, 0, .4), 180, ICE, PLATE, 26, 54)
    label(g, 680, 680, 'ICE PUSHES ROCK', I.at('shoved', .5), 320, GREEN, PLATE, 28, 60)
    label(g, 300, 1100, 'SLICK MUD', I.at('mud', .5), 210, AMBER, PLATE, 26, 56)


def s14(g, u, I):         # they crept a few yards a minute, carving trails
    panel_card(g)
    mud_top(g, 110, 590, 760, 560, '#9C8A70', '#6E5C48', 70, 11, .55)
    go = clamp((I.t - I.start) / 3.6)
    paths = [curve(180, 760, 640, 700, .15), curve(160, 900, 720, 960, -.12), curve(200, 1030, 560, 1050, .15)]
    for k, pts in enumerate(paths):
        up = .25 + .7 * go
        trail(g, pts, 10, 1.0, glow=.8 * I.at('carving', 1.0), upto=up)
        ex, ey = end_of(pts, up)
        g.ellipse(ex + 4, ey + 5, 28, 22); g.fill('#000000', .25)
        g.ellipse(ex, ey, 28, 23); g.paint(g.rgrad(ex - 8, ey - 8, 36, [(0, '#8A7A9A'), (1, '#3A2E48')]))
    g.ctx.restore()
    with g.at(CX, 660, S(out_back(I.at('yards', .6)))):
        g.pill(0, 0, 440, 74, PAPER, 'A FEW YARDS A MINUTE', PLATE, 30)
    label(g, 640, 1120, 'NEW TRAILS', I.at('carving', .5), 230, GREEN, PLATE, 28, 58)


def s15(g, u, I):         # rocks three football fields apart started moving at once
    panel_card(g)
    mud_top(g, 110, 590, 760, 560, '#9C8A70', '#6E5C48', 70, 13, .55)
    mvp = ease(prog(I.t, I.word('moving'), I.word('moving') + 2.0))
    for k, (x0, y) in enumerate(((190, 920), (700, 940))):
        pts = curve(x0, y, x0 + 110, y + 70, .1, 4)
        trail(g, pts, 10, 1.0, glow=.8 * mvp, upto=max(.02, mvp))
        ex, ey = end_of(pts, max(.02, mvp))
        if mvp > 0:
            for r2 in range(2):
                ph = ((I.t - I.start) * 1.2 + r2 / 2) % 1
                g.circle(ex, ey, 30 + 60 * ph); g.stroke(GREEN, 4, .6 * (1 - ph) * clamp(mvp * 4))
        g.ellipse(ex + 4, ey + 5, 30, 24); g.fill('#000000', .25)
        g.ellipse(ex, ey, 30, 25); g.paint(g.rgrad(ex - 8, ey - 8, 38, [(0, '#8A7A9A'), (1, '#3A2E48')]))
    # dashed measure with football-field blocks
    fp = first(I, 'football', u, .6)
    y = 790
    g.ctx.move_to(190, y); g.ctx.line_to(190 + 510 * ease(fp), y); g.stroke('#FFFFFF', 4, .8, dash=[12, 10])
    for k in range(3):
        bp = clamp(fp * 3 - k)
        if bp > 0:
            with g.at(275 + k * 170, y - 70, S(out_back(bp))):
                g.rrect(-74, -34, 148, 68, 8); g.fill('#3A8A4A')
                g.rrect(-74, -34, 148, 68, 8); g.stroke('#FFFFFF', 3)
                for j in range(1, 5):
                    g.ctx.move_to(-74 + j * 29.6, -34); g.ctx.line_to(-74 + j * 29.6, 34); g.stroke('#FFFFFF', 2, .6)
    g.ctx.restore()
    label(g, CX, 870, '3 FOOTBALL FIELDS APART', fp, 440, PAPER, PLATE, 26, 56)
    stamp(g, CX, 1100, 'ALL AT ONCE', I.at('once', .5), GREEN, 320, 40)


def s16(g, u, I):         # even then, the biggest boulders weren't seen moving
    playa(g, I.t, 800, seed=25, moon=(220, 640))
    rock(g, 560, 1060, 230, 9, '#4E4258')
    rock(g, 230, 1110, 50, 2)
    g.ctx.restore()
    bp = I.at('biggest', .6)
    label(g, 560, 690, 'THE BIGGEST BOULDERS', first(I, 'biggest', u), 400, PAPER, PLATE, 28, 60)
    stamp(g, 560, 1110, 'NOT SEEN MOVING', I.at('seen', .5), LILAC, 380, 36, rot=-.05)
    if bp > 0:
        g.qmark(820, 860 + 6 * math.sin(I.t * 2), 90, AMBER, bp)


def s17(g, u, I):         # do you think they sail the same way?
    playa(g, I.t, 820, seed=27)
    trail(g, curve(110, 1040, 300, 1050, .1), 12, 1.0, glow=.8)
    g.smooth([(120, 1000), (250, 990), (282, 1030), (150, 1046)], close=True)
    g.paint(g.vgrad(990, 1046, [(0, '#F4FCFF'), (1, '#A8D8F0')]))
    g.smooth([(120, 1000), (250, 990), (282, 1030), (150, 1046)], close=True); g.stroke('#FFFFFF', 3, .8)
    rock(g, 320, 1050, 46, 3)
    rock(g, 680, 1070, 150, 9, '#4E4258')
    g.ctx.restore()
    label(g, 280, 680, 'SMALL ROCKS: ICE', first(I, 'sail', u, .4), 320, ICE, PLATE, 26, 56)
    q = I.at('same', .6)
    with g.at(680, 790, S(.001 + out_back(max(q, prog(u, .3, .8))))):
        g.pill(0, 0, 260, 70, AMBER, 'GIANTS: ?', PLATE, 32)
    hoot(g, 820, 1150, 96, I.t, 'think', look=(-.6, -.3))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17])}
