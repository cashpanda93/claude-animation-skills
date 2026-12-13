"""Mindblown Minute #17: Are you mostly bacteria? Visual zone y 580-1160 (panel x 90-890), centre x 490."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix, rgb

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
NAVY = '#0A1A40'
PINK = '#FFB3C7'
NUC = '#8E5BD6'
RBC = '#E8384F'
GUT = '#FF9DB0'
BAC = ('#5CFF9D', '#B98CFF', '#5CE1FF', '#FFB347', '#7CF0C8')
TAU = math.pi * 2


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def label(g, x, y, text, p, w=320, col=Y, tcol=NAVY, size=36):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 72, col, text, tcol, size)


def card(g, col='#0F2560'):
    g.card(90, 580, 800, 580, col, 36, border='#4A6AD0')


def clip_in(g, x=92, y=582, w=796, h=576, r=34):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


def stamp(g, x, y, text, p, col=RED, w=300, rot=-.18, size=60):
    if p <= 0:
        return
    sc = lerp(1.8, 1.0, ease(p))
    with sat(g, x, y, sc, rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -50, w, 100, 18); g.fill('#FFFFFF', .94)
        g.rrect(-w / 2, -50, w, 100, 18); g.stroke(col, 10)
        g.text(0, size * .36, text, size, col)


def tag(g, x, y, text, col, p=1.0, w=150, size=30, tcol=NAVY):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 58, col, text, tcol, size)


def pow10(g, x, y, exp, size, col, a=1.0):
    """'10' with a raised exponent, centred on x (baseline y)."""
    w1 = g.tw('10', size)
    w2 = g.tw(str(exp), size * .55)
    x0 = x - (w1 + w2 + 4) / 2
    g.text(x0, y, '10', size, col, align='l', a=a)
    g.text(x0 + w1 + 4, y - size * .42, str(exp), size * .55, col, align='l', a=a)


def ratio(g, x, y, text, p, col=Y, w=260, size=60, tcol=NAVY):
    if p <= 0:
        return
    with sat(g, x, y, out_back(p)):
        g.pill(0, 0, w, 104, col, text, tcol, size, glow=col)


# ------------------------------------------------------------------ props
def bacterium(g, x, y, s=1.0, rot=0.0, col=BAC[0], t=0.0, seed=0, face=True, a=1.0):
    """A cute rod-shaped bacterium with a wiggly tail; 100 x 48 at s=1, centred on (x, y)."""
    if s <= 0 or a <= 0:
        return
    with sat(g, x, y, s, rot=rot, alpha=a):
        g.ctx.move_to(46, 0)
        for j in range(1, 11):
            q = j / 10
            g.ctx.line_to(46 + 62 * q, 11 * q * math.sin(q * 9 + t * 9 + seed))
        g.stroke(shade(col, -.35), 5)
        g.rrect(-50, -24, 100, 48, 24)
        g.paint(g.lgrad(0, -24, 0, 24, [(0, shade(col, .3)), (.55, col), (1, shade(col, -.2))]))
        g.rrect(-50, -24, 100, 48, 24); g.stroke(shade(col, -.4), 4)
        g.ellipse(-16, -12, 20, 5); g.fill('#FFFFFF', .5)
        if face:
            for ex in (-12, 10):
                g.circle(ex, -1, 4.6); g.fill(NAVY)
            g.ctx.new_sub_path(); g.ctx.arc(-1, 4, 8, .25 * math.pi, .75 * math.pi); g.stroke(NAVY, 3)


def swarm(g, cx, cy, rx, ry, n, t, p=1.0, s=.6, seed=7, face=True):
    """n bacteria scattered in an ellipse, popping in with p (0..1), gently drifting."""
    R = random.Random(seed)
    for k in range(n):
        ang, rr = R.uniform(0, TAU), math.sqrt(R.random())
        x = cx + math.cos(ang) * rx * rr + 6 * math.sin(t * 1.5 + k)
        y = cy + math.sin(ang) * ry * rr + 5 * math.cos(t * 1.3 + k * 2)
        q = clamp(p * n * 1.2 - k * 1.0) if p < 1 else 1
        if q > 0:
            bacterium(g, x, y, s * out_back(q), R.uniform(-.8, .8), BAC[k % len(BAC)], t, k, face)


def hcell(g, x, y, r, col=PINK, a=1.0):
    """A round human cell with a purple nucleus."""
    if r <= 0:
        return
    with sat(g, x, y, 1, alpha=a):
        g.circle(0, 0, r)
        g.paint(g.rgrad(-r * .3, -r * .35, r * 1.2, [(0, mix(col, '#FFFFFF', .6)), (.6, col), (1, shade(col, -.15))]))
        g.circle(0, 0, r); g.stroke(shade(col, -.35), max(2, r * .07))
        g.circle(r * .15, -r * .08, r * .38)
        g.paint(g.rgrad(r * .05, -r * .2, r * .45, [(0, '#C7A3FF'), (1, NUC)]))
        g.circle(r * .05, -r * .18, r * .1); g.fill('#FFFFFF', .5)


def rbc(g, x, y, r, tilt=1.0, rot=0.0, a=1.0):
    """A red blood cell: a disc with a dimpled middle; tilt squashes it (seen at an angle)."""
    if r <= 0:
        return
    with sat(g, x, y, 1, rot=rot, alpha=a, sx=1, sy=max(.15, tilt)):
        g.circle(0, 0, r)
        g.paint(g.rgrad(0, 0, r, [(0, shade(RBC, -.3)), (.45, shade(RBC, -.05)), (.75, shade(RBC, .2)), (1, shade(RBC, -.1))]))
        g.circle(0, 0, r); g.stroke(shade(RBC, -.4), max(2, r * .08))
        g.ellipse(-r * .35, -r * .5, r * .3, r * .12); g.fill('#FFFFFF', .35)


def silhouette(g, x, y, h, col='#2E4A9A', a=1.0):
    """A faceless rounded person silhouette; (x, y) = feet centre."""
    s = h / 600
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 18, .25)
        for side in (-1, 1):
            g.rrect(side * 38 - 26, -270, 52, 272, 26); g.fill(shade(col, -.2))
        g.rrect(-95, -470, 190, 240, 70); g.paint(g.lgrad(-95, 0, 95, 0, [(0, col), (1, shade(col, -.15))]))
        for side in (-1, 1):
            with sat(g, side * 92, -440, 1, rot=side * .18):
                g.rrect(-22, 0, 44, 210, 22); g.fill(shade(col, -.08))
        g.rrect(-22, -500, 44, 50, 10); g.fill(shade(col, -.1))
        g.circle(0, -560, 72); g.fill(col)


def balance(g, cx, cy, s, tilt, t, left=None, right=None):
    """A gold balance scale; (cx, cy) = beam pivot. left/right(g, x, y) draw the pan contents (pan top at y)."""
    L = 250 * s
    with sat(g, cx, cy, s):
        g.shadow(0, 300, 150, 16, .35)
        g.rrect(-120, 270, 240, 34, 14); g.paint(g.vgrad(270, 304, [(0, '#FFE680'), (1, '#C99A1A')]))
        g.rrect(-16, 0, 32, 280, 12); g.paint(g.lgrad(-16, 0, 16, 0, [(0, '#FFE680'), (.6, '#F2C230'), (1, '#B88A10')]))
    ends = []
    for side in (-1, 1):
        ex = cx + side * L * math.cos(tilt)
        ey = cy + side * L * math.sin(tilt)
        ends.append((ex, ey))
    g.ctx.move_to(*ends[0]); g.ctx.line_to(*ends[1]); g.stroke('#B88A10', 20 * s)
    g.ctx.move_to(*ends[0]); g.ctx.line_to(*ends[1]); g.stroke('#FFD94A', 12 * s)
    g.circle(cx, cy, 22 * s); g.fill('#FFE680')
    g.circle(cx, cy, 22 * s); g.stroke('#B88A10', 5)
    drop = 170 * s
    for k, (ex, ey) in enumerate(ends):
        py = ey + drop
        for side in (-1, 1):
            g.ctx.move_to(ex, ey); g.ctx.line_to(ex + side * 110 * s, py)
        g.stroke('#E8D9A8', 4, .9)
        fn = left if k == 0 else right
        if fn:
            fn(g, ex, py)
        g.ctx.move_to(ex - 130 * s, py)
        g.ctx.curve_to(ex - 100 * s, py + 46 * s, ex + 100 * s, py + 46 * s, ex + 130 * s, py)
        g.ctx.close_path()
        g.paint(g.vgrad(py, py + 40 * s, [(0, '#FFE680'), (1, '#C99A1A')]))
        g.ellipse(ex, py, 130 * s, 10 * s); g.fill('#FFF1B0')
        g.circle(ex, ey, 9 * s); g.fill('#B88A10')
    return ends


def cell_pile(g, x, y, s, t, p=1.0):
    """Human cells and red blood cells heaped on a pan; (x, y) = pan top."""
    pts = ((-80, -30, 'c', 40), (-10, -36, 'r', 34), (62, -30, 'c', 38), (-48, -88, 'r', 32), (28, -92, 'c', 40), (-6, -146, 'r', 30))
    for k, (dx, dy, kind, r) in enumerate(pts):
        q = clamp(p * 7 - k) if p < 1 else 1
        if q <= 0:
            continue
        rr = r * s * out_back(q)
        if kind == 'c':
            hcell(g, x + dx * s, y + dy * s, rr)
        else:
            rbc(g, x + dx * s, y + dy * s, rr, .72 + .1 * math.sin(t * 2 + k), .2 * math.sin(k))


def bac_pile(g, x, y, s, t, p=1.0):
    """A heap of bacteria on a pan; (x, y) = pan top."""
    pts = ((-80, -26, .2), (0, -28, -.1), (80, -26, .3), (-50, -72, -.4), (40, -74, .15), (-8, -118, .5), (60, -120, -.3), (-62, -118, .1), (10, -162, -.2))
    for k, (dx, dy, rot) in enumerate(pts):
        q = clamp(p * 10 - k) if p < 1 else 1
        if q <= 0:
            continue
        bacterium(g, x + dx * s, y + dy * s + 3 * math.sin(t * 2 + k), .78 * s * out_back(q), rot, BAC[k % len(BAC)], t, k)


def napkin(g, x, y, s, rot, p):
    """A paper napkin with back-of-the-envelope maths; p writes the lines."""
    with sat(g, x, y, s, rot=rot):
        g.shadow(0, 200, 230, 18, .35)
        g.rrect(-250, -190, 500, 380, 14); g.fill('#FFFDF4')
        for k in range(1, 6):
            g.ctx.move_to(-250, -190 + k * 64); g.ctx.line_to(250, -190 + k * 64)
        g.stroke('#E6E0CC', 3)
        g.rrect(-250, -190, 500, 380, 14); g.stroke('#D9D2BB', 4)
        ink = '#23306B'
        q1, q2, q3 = clamp(p * 3), clamp(p * 3 - 1), clamp(p * 3 - 2)
        if q1 > 0:
            pow10(g, -120, -82, 11, 62, ink, a=q1)
            g.text(40, -84, 'PER GRAM', 36, ink, align='l', a=q1)
        if q2 > 0:
            g.text(-196, 16, '×  ~1 LITER OF GUT', 40, ink, align='l', a=q2)
        if q3 > 0:
            g.ctx.move_to(-200, 52); g.ctx.line_to(-200 + 400 * ease(q3), 52); g.stroke(ink, 5)
            g.text(-120, 130, '≈', 62, RED, a=q3)
            pow10(g, 10, 132, 14, 70, RED, a=q3)


def pencil(g, x, y, s, rot):
    with sat(g, x, y, s, rot=rot):
        g.rrect(-150, -16, 260, 32, 6); g.paint(g.vgrad(-16, 16, [(0, '#FFD24A'), (1, '#E0A800')]))
        g.rrect(110, -16, 34, 32, 4); g.fill('#C9C9D6')
        g.rrect(-176, -16, 30, 32, 10); g.fill('#FF8FA3')
        g.poly([(-150, -16), (-150, 16), (-200, 0)]); g.fill('#F2D2A0')
        g.poly([(-184, -5), (-184, 5), (-200, 0)]); g.fill('#333A55')


def clipboard(g, x, y, s, p):
    """A clipboard whose tally marks grow with p."""
    with sat(g, x, y, s):
        g.shadow(0, 230, 170, 16, .35)
        g.rrect(-170, -220, 340, 440, 22); g.fill('#B07A45')
        g.rrect(-145, -190, 290, 390, 10); g.fill('#FFFFFF')
        g.rrect(-60, -238, 120, 46, 12); g.fill('#C9D2E6')
        n = int(20 * p)
        for k in range(n):
            grp, i = divmod(k, 5)
            row, col = divmod(grp, 2)
            bx, by = -110 + col * 130, -140 + row * 90
            if i < 4:
                g.ctx.move_to(bx + i * 20, by); g.ctx.line_to(bx + i * 20, by + 60)
            else:
                g.ctx.move_to(bx - 10, by + 50); g.ctx.line_to(bx + 74, by + 10)
            g.stroke('#23306B', 6)


def magnifier(g, x, y, r, t, rot=.7):
    g.circle(x, y, r); g.fill('#DFF4FF', .18)
    g.circle(x, y, r); g.stroke('#FFFFFF', 12)
    hx, hy = x + math.cos(rot) * (r + 10), y + math.sin(rot) * (r + 10)
    with sat(g, hx, hy, 1, rot=rot):
        g.rrect(0, -16, 120, 32, 16); g.fill('#7A5434')


def colon(g, cx, cy, s, t, p=1.0, dots=True):
    """A cartoon large intestine (an upside-down U with bumps) full of tiny bacteria."""
    pts = [(-150, 170), (-150, 40), (-150, -90), (-120, -140), (0, -150), (120, -140), (150, -90), (150, 40), (120, 140), (60, 175)]
    with sat(g, cx, cy, s):
        g.smooth(pts)
        g.stroke(shade(GUT, -.3), 96)
        g.smooth(pts)
        g.stroke(GUT, 80)
        # haustra bumps
        for k in range(1, len(pts) - 1):
            x0, y0 = pts[k]
            g.circle(x0, y0, 30); g.fill(mix(GUT, '#FFFFFF', .25), .6)
        g.smooth(pts); g.stroke('#5A1830', 36, .35)
        if dots and p > 0:
            R = random.Random(4)
            for k in range(70):
                seg = R.randrange(len(pts) - 1)
                q = R.random()
                (x0, y0), (x1, y1) = pts[seg], pts[seg + 1]
                bx = lerp(x0, x1, q) + R.uniform(-12, 12) + 3 * math.sin(t * 3 + k)
                by = lerp(y0, y1, q) + R.uniform(-12, 12)
                g.ellipse(bx, by, 7, 4); g.fill(BAC[k % len(BAC)], clamp(p * 3 - k / 40))


def jug(g, x, y, s, lvl, col='#7FD0FF', text=None, t=0.0):
    """A measuring jug; (x, y) = bottom centre; 180 wide x 260 tall at s=1."""
    with sat(g, x, y, s):
        W, H = 90, 260
        g.shadow(0, 8, 110, 14, .3)
        top = -H * lvl
        wav = 4 * math.sin(t * 3 + x)
        g.ctx.move_to(-W + 6, -8); g.ctx.line_to(-W + 6, top + wav)
        g.ctx.curve_to(-30, top - wav, 30, top + wav, W - 6, top - wav); g.ctx.line_to(W - 6, -8); g.ctx.close_path()
        g.paint(g.vgrad(top, 0, [(0, shade(col, .15)), (1, shade(col, -.15))]))
        g.ctx.move_to(-W, -H); g.ctx.line_to(-W, 0); g.ctx.line_to(W, 0); g.ctx.line_to(W, -H)
        g.stroke('#FFFFFF', 7, .9)
        g.ctx.move_to(-W, -H); g.ctx.line_to(-W - 20, -H - 16); g.stroke('#FFFFFF', 7, .9)
        for k in range(1, 5):
            g.ctx.move_to(W - 34, -k * 52); g.ctx.line_to(W - 8, -k * 52)
        g.stroke('#FFFFFF', 4, .7)


def donut(g, x, y, r, frac, t):
    """84% donut: red blood cells versus all the other cells."""
    g.circle(x, y, r); g.stroke('#2B4A9C', 70)
    if frac > 0:
        a0 = -math.pi / 2
        g.ctx.new_sub_path(); g.ctx.arc(x, y, r, a0, a0 + TAU * frac); g.stroke(RBC, 70, cap=0)
        g.ctx.new_sub_path(); g.ctx.arc(x, y, r + 26, a0, a0 + TAU * frac); g.stroke(shade(RBC, .3), 6, .6, cap=0)
    g.circle(x, y, r - 35); g.fill('#0F2560')


def kscale(g, x, y, s, reading, a=1.0):
    """A kitchen scale; (x, y) = platform top centre."""
    with sat(g, x, y, s):
        g.shadow(0, 150, 220, 18, .35)
        g.rrect(-210, 10, 420, 140, 40); g.paint(g.vgrad(10, 150, [(0, '#F4F7FF'), (1, '#BAC6DE')]))
        g.rrect(-230, -14, 460, 30, 14); g.fill('#E4EAF6')
        g.rrect(-230, -14, 460, 30, 14); g.stroke('#8FA0C6', 4)
        g.rrect(-120, 50, 240, 70, 14); g.fill('#0B1E3F')
        g.text(0, 100, reading, 44, GREEN, a=a)


def toilet(g, x, y, s, t, flush=0.0):
    """A friendly cartoon toilet; (x, y) = floor centre."""
    with sat(g, x, y, s):
        g.shadow(0, 0, 150, 16, .35)
        g.rrect(40, -420, 120, 230, 22); g.paint(g.lgrad(40, 0, 160, 0, [(0, '#FFFFFF'), (1, '#CCD6EA')]))
        g.rrect(36, -430, 128, 26, 12); g.fill('#E6ECF8')
        g.rrect(118, -380, 36, 14, 7); g.fill('#9AAAD0')
        g.poly([(-60, 0), (60, 0), (80, -140), (-80, -140)]); g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#FFFFFF'), (1, '#CCD6EA')]))
        g.ellipse(-10, -170, 160, 50); g.fill('#FFFFFF')
        g.ellipse(-10, -170, 160, 50); g.stroke('#9AAAD0', 5)
        g.ellipse(-10, -166, 112, 28); g.fill('#7FD0FF')
        if flush > 0:
            for k in range(3):
                a0 = t * 6 + k * TAU / 3
                g.ctx.new_sub_path(); g.ctx.arc(-10, -166, 60 + k * 14, a0, a0 + 1.6)
                g.stroke('#FFFFFF', 5, .8 * flush)
        g.ellipse(-10, -190, 160, 40); g.stroke('#E6ECF8', 10)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a balance almost level, human cells vs bacteria
    card(g, '#0E2A66')
    clip_in(g)
    g.rrect(92, 582, 796, 576, 34); g.paint(g.vgrad(582, 1158, [(0, '#2E6CC8'), (1, '#0E2A66')]))
    for k in range(16):
        g.sparkle(120 + (k * 173) % 760, 610 + (k * 97) % 520, 7 + (k % 3) * 4, '#FFFFFF', .45)
    g.glow(CX, 960, 260, Y, .25)
    tilt = .05 + .015 * math.sin(I.t * 2)
    balance(g, CX, 840, 1.0, tilt, I.t,
            left=lambda g_, x, y: cell_pile(g_, x, y, 1.0, I.t),
            right=lambda g_, x, y: bac_pile(g_, x, y, 1.0, I.t))
    tag(g, 240, 1110, 'YOU  30T', PINK, 1, 190, 32, NAVY)
    tag(g, 740, 1110, 'BACTERIA  38T', GREEN, 1, 260, 32, NAVY)
    g.ctx.restore()
    with sat(g, 625, 650, 1, rot=.04):
        g.pill(0, 0, 400, 80, Y, 'MOSTLY BACTERIA?', NAVY, 36, glow=Y)
    mascots.draw(g, 'spark', 190, 690, 95, I.t, 'wow')


def s1(g, u, I):          # the famous claim: ten bacteria per human cell
    card(g)
    hp = out_back(clamp(I.u * 4))
    g.glow(260, 900, 200, PINK, .3)
    hcell(g, 260, 900, 140 * hp + .1)
    label(g, 260, 1100, '1 HUMAN CELL', clamp(I.u * 3), 280, PINK, NAVY, 30)
    for k in range(10):
        r, c = divmod(k, 2)
        bx, by = 560 + c * 170, 720 + r * 84
        q = clamp((I.u - .1) * 5 - k)
        bacterium(g, bx, by + 4 * math.sin(I.t * 3 + k), .82 * out_back(q), .15 * math.sin(k), BAC[k % len(BAC)], I.t, k)
    label(g, 640, 1120, '10 BACTERIA', clamp(I.u * 2.2 - .6), 280, GREEN, NAVY, 30)
    ratio(g, CX - 20, 660, '10 : 1', I.at('ten', .5), Y, 230, 54)


def s2(g, u, I):          # a rough estimate from 1972
    card(g)
    wp = ease(clamp((I.u - .1) / 2.4))
    napkin(g, 470, 900, .95, -.05, wp)
    pencil(g, 760, 1080, .8, -.6)
    label(g, 230, 660, '1972', clamp(I.u * 4), 170, Y, NAVY, 40)
    stamp(g, 690, 690, 'ROUGH GUESS', I.at('estimate', .5), RED, 320, .12, 44)


def s3(g, u, I):          # 2016: a careful recount
    card(g)
    clipboard(g, 290, 900, .95, ease(clamp(I.u / 3.0)))
    swarm(g, 660, 930, 150, 130, 14, I.t, 1, .55, seed=3)
    mx = 640 + 60 * math.sin(I.t * 1.4)
    my = 920 + 40 * math.cos(I.t * 1.1)
    magnifier(g, mx, my, 92, I.t)
    label(g, 560, 680, '2016', clamp(I.u * 4), 160, Y, NAVY, 38)
    label(g, 760, 680, 'ISRAEL', clamp(I.u * 3 - .3), 180, '#FFFFFF', NAVY, 32)
    stamp(g, 300, 1100, 'RECOUNT', I.at('recount', .5), GREEN, 290, -.1, 50)


def s4(g, u, I):          # most bacteria live in the colon, which holds less than assumed
    card(g)
    cp = out_back(clamp(I.u * 4))
    colon(g, 300, 905, .88 * cp + .002, I.t, clamp(I.u * 2.5))
    label(g, 300, 990, 'COLON', clamp(I.u * 3), 170, GUT, NAVY, 32)
    lp = max(I.at('less', .5), clamp((I.u - 3.2) * 3))
    jug(g, 600, 1060, .82, .86, '#9BB0D8', t=I.t)
    jug(g, 790, 1060, .82, lerp(.86, .36, ease(lp)), GUT, t=I.t)
    g.text(600, 1110, 'OLD: ~1 L', 26, '#FFFFFF')
    g.text(790, 1110, 'COLON: ~0.4 L', 26, Y, a=clamp(lp * 2))
    label(g, 695, 680, 'LESS THAN ASSUMED', lp, 380, Y, NAVY, 30)


def s5(g, u, I):          # a typical young man: about 38 trillion bacteria
    card(g)
    silhouette(g, 230, 1150, 500, '#2E4A9A')
    tag(g, 230, 1030, '~70 KG', '#FFFFFF', clamp(I.u * 4), 160, 28)
    tag(g, 230, 1100, 'IN HIS 20s', BLUE, clamp(I.u * 4 - .4), 200, 26)
    sp = ease(clamp(I.u / 2.0))
    swarm(g, 640, 980, 200, 130, 22, I.t, sp, .52, seed=11)
    tp = prog(I.t, I.start + .2, I.word('trillion') + .1)
    g.counter(640, 760, 0, 38, tp, '{:.0f}', 120, Y)
    label(g, 640, 820, 'TRILLION BACTERIA', I.at('trillion', .5), 360, GREEN, NAVY, 30)


def s6(g, u, I):          # about 30 trillion human cells
    card(g)
    silhouette(g, 230, 1150, 500, '#3A5AB0')
    g.glow(230, 900, 220, PINK, .25 + .1 * math.sin(I.t * 3))
    for k in range(15):
        r, c = divmod(k, 5)
        x = 450 + c * 82 + (41 if r % 2 else 0)
        y = 900 + r * 80
        q = clamp(I.u * 7 - k)
        if (k % 3) == 1:
            rbc(g, x, y, 34 * out_back(q), .75, .3 * math.sin(k))
        else:
            hcell(g, x, y, 36 * out_back(q))
    tp = prog(I.t, I.start + .2, I.word('trillion') + .1)
    g.counter(640, 760, 0, 30, tp, '{:.0f}', 120, PINK)
    label(g, 640, 820, 'TRILLION HUMAN CELLS', I.at('trillion', .5), 400, PINK, NAVY, 30)


def s7(g, u, I):          # roughly one to one, not ten to one
    card(g)
    lv = ease(clamp(I.u / 1.2))
    tilt = lerp(.32, .05, lv) + .012 * math.sin(I.t * 2)
    balance(g, CX, 860, .95, tilt, I.t,
            left=lambda g_, x, y: cell_pile(g_, x, y, .9, I.t),
            right=lambda g_, x, y: bac_pile(g_, x, y, .9, I.t))
    tag(g, 250, 1110, '30T', PINK, 1, 130, 32)
    tag(g, 730, 1110, '38T', GREEN, 1, 130, 32)
    rp = max(I.at('roughly', .5), clamp(I.u * 3 - 1.5))
    ratio(g, 340, 670, '~1.3 : 1', rp, Y, 270, 50)
    np_ = I.at('not', .5)
    if np_ > 0:
        with sat(g, 690, 670, out_back(np_)):
            g.pill(0, 0, 210, 84, '#FFFFFF', '10 : 1', RED, 44)
            g.ctx.move_to(-92, 26); g.ctx.line_to(-92 + 184 * ease(np_), 26 - 52 * ease(np_)); g.stroke(RED, 9)


def s8(g, u, I):          # red blood cells: about 84% of your cells
    card(g)
    fp = ease(prog(I.t, I.start + .2, I.word('percent') + .2))
    donut(g, 300, 880, 160, .84 * fp, I.t)
    g.text(300, 900, f'{84 * fp:.0f}%', 70, '#FFFFFF')
    label(g, 300, 1110, 'RED BLOOD CELLS', clamp(I.u * 3), 340, RBC, '#FFFFFF', 30)
    for k in range(6):
        ang = I.t * .6 + k * TAU / 6
        x = 690 + 110 * math.cos(ang)
        y = 870 + 150 * math.sin(ang)
        rbc(g, x, y, 42 * out_back(clamp(I.u * 6 - k * .4)), .5 + .45 * abs(math.sin(I.t * 1.5 + k)), ang)
    tag(g, 690, 690, 'TINY', '#FFFFFF', max(I.at('tiny', .5), clamp(I.u * 3)), 140, 30)


def s9(g, u, I):          # all your bacteria weigh under half a pound
    card(g)
    pp = clamp(I.u / 2.0)
    rd = f'{.2 * ease(pp):.1f} KG'
    kscale(g, CX, 1010, .9, rd)
    bac_pile(g, CX, 1010, 1.0, I.t, clamp(I.u * 2))
    label(g, CX, 655, 'ALL OF THEM', clamp(I.u * 4), 270, GREEN, NAVY, 32)
    with sat(g, CX, 765, out_back(I.at('pound', .5)), rot=.04):
        g.pill(0, 0, 330, 76, Y, 'UNDER ½ POUND', NAVY, 32, glow=Y)


def s10(g, u, I):         # each bathroom trip flushes out up to a third
    card(g)
    fl = I.at('flushes', 1.2)
    toilet(g, 260, 1130, 1.0, I.t, fl)
    # gauge of colon bacteria dropping by up to a third
    x0, yb, H = 640, 1080, 360
    lvl = lerp(1.0, .67, ease(I.at('third', .9)))
    g.rrect(x0 - 70, yb - H - 10, 140, H + 20, 30); g.fill('#0A1A48')
    g.rrect(x0 - 70, yb - H - 10, 140, H + 20, 30); g.stroke('#FFFFFF', 5, .8)
    hh = H * lvl
    g.ctx.save(); g.rrect(x0 - 60, yb - hh, 120, hh, 24); g.ctx.clip()
    g.rrect(x0 - 60, yb - hh, 120, hh, 24); g.paint(g.vgrad(yb - hh, yb, [(0, shade(GREEN, .2)), (1, shade(GREEN, -.3))]))
    for k in range(10):
        bacterium(g, x0 + (-25 if k % 2 else 25), yb - 30 - k * 38, .38, .3 * math.sin(k), BAC[(k + 1) % len(BAC)], I.t, k, False)
    g.ctx.restore()
    g.ctx.move_to(x0 + 80, yb - H); g.ctx.line_to(x0 + 110, yb - H); g.stroke('#FFFFFF', 4, .7, dash=[6, 6])
    tp = I.at('third', .5)
    if tp > 0:
        g.arrow(x0 + 130, yb - H + 10, x0 + 130, yb - H * .67 - 6, Y, 9, 26, tp)
        label(g, 620, 650, 'UP TO 1/3 OUT', tp, 320, Y, NAVY, 32)
    tag(g, x0, yb + 40, 'COLON', GUT, clamp(I.u * 3), 150, 28)


def s11(g, u, I):         # afterward you may be mostly human again
    card(g)
    tp = ease(clamp(I.u / 2.2))
    tilt = lerp(.05, -.2, tp) + .012 * math.sin(I.t * 2)
    balance(g, CX, 860, .95, tilt, I.t,
            left=lambda g_, x, y: cell_pile(g_, x, y, .9, I.t),
            right=lambda g_, x, y: bac_pile(g_, x, y, .75, I.t))
    label(g, 330, 670, 'MOSTLY HUMAN', max(I.at('human', .5), clamp(I.u * 2.2 - .8)), 320, PINK, NAVY, 32)
    with sat(g, 700, 680, out_back(max(I.at('may', .5), clamp(I.u * 3 - .4))), rot=.1):
        g.pill(0, 0, 220, 64, '#FFFFFF', 'FOR A BIT', NAVY, 28)


def s12(g, u, I):         # question: did you believe the 10 to 1 claim?
    card(g)
    mascots.draw(g, 'spark', CX, 960, 150, I.t, 'think')
    with sat(g, CX, 670, out_back(prog(u, .05, .4))):
        g.pill(0, 0, 300, 90, '#FFFFFF', '10 : 1 ?', RED, 46)
    for k, (bx, txt, col) in enumerate(((220, 'YES', GREEN), (760, 'NO', RED))):
        q = clamp(I.u * 3 - .5 - k * .3)
        if q > 0:
            with sat(g, bx, 880 + 8 * math.sin(I.t * 3 + k), out_back(q)):
                g.rrect(-90, -55, 180, 110, 30); g.fill('#FFFFFF')
                g.poly([(-12, 50), (12, 50), (14 if k == 0 else -14, 82)]); g.fill('#FFFFFF')
                g.text(0, 17, txt, 46, col)
    swarm(g, 220, 1080, 70, 40, 3, I.t, 1, .45, seed=5)
    for k in range(3):
        hcell(g, 720 + k * 50, 1080 + 10 * math.sin(I.t * 2 + k), 26)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12])}
