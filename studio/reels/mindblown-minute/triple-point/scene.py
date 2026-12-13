"""Mindblown Minute #18: Water can boil and freeze at the same time. Visual zone y 580-1160 (panel x 90-890), centre x 490."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix, rgb

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
HOT = '#FF6B3D'
COLD = '#4FB8FF'
NAVY = '#0A1A40'
ICE = '#EAF8FF'
WATER = '#7FD0FF'
DEEP = '#3F8FE0'
STEEL = '#B9C6DE'
SNOW = '#F4F8FF'
ROCK = '#5B6A92'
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


# ------------------------------------------------------------------ props
def steam(g, x, y, t, s=1.0, a=1.0, n=3, col='#FFFFFF', h=150):
    """Wavy steam wisps rising from (x, y)."""
    if a <= 0:
        return
    for k in range(n):
        ph = (t * .5 + k / n) % 1
        xx = x + (k - (n - 1) / 2) * 40 * s
        g.ctx.move_to(xx, y - ph * 30 * s)
        for j in range(1, 9):
            q = j / 8
            g.ctx.line_to(xx + 14 * s * math.sin(q * 6 + t * 3 + k), y - ph * 30 * s - q * h * s)
        g.stroke(col, 9 * s, a * .7 * math.sin(math.pi * (.25 + .75 * (1 - ph))))


def crystal(g, x, y, r, a=1.0, rot=0.0, col='#FFFFFF', w=3):
    """A six-armed ice crystal."""
    if a <= 0 or r <= 0:
        return
    for j in range(3):
        ang = rot + j * math.pi / 3
        dx, dy = math.cos(ang) * r, math.sin(ang) * r
        g.ctx.move_to(x - dx, y - dy); g.ctx.line_to(x + dx, y + dy)
        for sgn in (-1, 1):
            bx, by = x + dx * .55 * sgn, y + dy * .55 * sgn
            for side in (-1, 1):
                aa = ang + side * .7 + (math.pi if sgn < 0 else 0)
                g.ctx.move_to(bx, by); g.ctx.line_to(bx + math.cos(aa) * r * .3, by + math.sin(aa) * r * .3)
    g.stroke(col, w, a)


def thermo(g, x, y, s, lvl, col, ticks=True):
    """Thermometer; (x, y) = bulb centre; tube 240 tall at s=1."""
    with sat(g, x, y, s):
        g.shadow(0, 40, 50, 8, .25)
        g.rrect(-22, -230, 44, 240, 22); g.fill('#FFFFFF')
        g.circle(0, 0, 40); g.fill('#FFFFFF')
        g.circle(0, 0, 29); g.fill(col)
        h = 200 * clamp(lvl)
        g.rrect(-11, -h - 10, 22, h + 20, 11); g.fill(col)
        if ticks:
            for k in range(5):
                g.ctx.move_to(14, -40 - k * 40); g.ctx.line_to(22, -40 - k * 40)
            g.stroke('#8A9CC8', 3)


def bubbles(g, x0, x1, ybot, ytop, t, n, a=1.0, seed=1, rmin=6, rmax=14, speed=.5):
    """Bubbles rising from ybot to ytop between x0 and x1, popping at the top."""
    if a <= 0:
        return
    R = random.Random(seed)
    for k in range(n):
        bx = R.uniform(x0, x1)
        ph = (t * R.uniform(speed * .7, speed * 1.3) + R.random()) % 1
        by = lerp(ybot, ytop, ph)
        r = lerp(rmin, rmax, ph) * R.uniform(.8, 1.1)
        aa = a * (1 if ph < .9 else (1 - ph) * 10)
        g.circle(bx + 5 * math.sin(t * 4 + k), by, r); g.fill('#FFFFFF', .18 * aa)
        g.circle(bx + 5 * math.sin(t * 4 + k), by, r); g.stroke('#FFFFFF', 3.5, .9 * aa)


def bowl(g, x, y, w, h, t, boil=0.0, ice=0.0, cool=0.0, heat=0.0, seed=3):
    """A big glass bowl seen in cross-section; (x, y) = bottom centre, w x h at the rim.
    boil: bubbles; ice 0..1: an ice sheet growing from the rim inward on top; cool tints the water; heat: red sparks leaving."""
    hw = w / 2
    top = y - h
    lvl = top + h * .2
    wc = mix(WATER, '#BFE6FF', .55 * cool)
    # water body (rounded bottom)
    g.ctx.save()
    g.ctx.move_to(x - hw + 6, lvl)
    g.ctx.line_to(x + hw - 6, lvl)
    g.ctx.curve_to(x + hw - 6, y - h * .1, x + hw * .55, y - 4, x, y - 4)
    g.ctx.curve_to(x - hw * .55, y - 4, x - hw + 6, y - h * .1, x - hw + 6, lvl)
    g.ctx.close_path()
    g.ctx.clip_preserve()
    g.paint(g.vgrad(lvl, y, [(0, shade(wc, .12)), (1, shade(wc, -.2))]))
    bubbles(g, x - hw * .7, x + hw * .7, y - 20, lvl + 6, t, 18, boil, seed, 7, 16, .7)
    if ice > 0:
        # ice grows from the top surface downward and inward from the rim
        reach = hw * ease(clamp(ice * 1.3))
        th = 26 + 40 * ease(ice)
        for side in (-1, 1):
            ex = x + side * hw
            g.ctx.move_to(ex, lvl - 4)
            g.ctx.line_to(ex - side * reach, lvl - 4)
            g.ctx.line_to(ex - side * reach, lvl + th * .6)
            g.ctx.line_to(ex - side * (reach - 30), lvl + th)
            g.ctx.line_to(ex, lvl + th + 50 * ice)
            g.ctx.close_path()
            g.paint(g.vgrad(lvl, lvl + th + 40, [(0, '#FFFFFF'), (1, '#CFEFFF')]))
        R = random.Random(seed + 5)
        for k in range(14):
            cx_ = x + R.uniform(-hw, hw)
            if abs(cx_ - x) > hw - reach:
                crystal(g, cx_, lvl + R.uniform(8, th), R.uniform(8, 15), .8, R.uniform(0, 1), '#9AD4F5', 2.5)
    g.ctx.restore()
    # surface line
    wav = 4 * math.sin(t * 5) * (1 - ice)
    g.ctx.move_to(x - hw + 6, lvl + wav); g.ctx.curve_to(x - hw / 3, lvl - wav, x + hw / 3, lvl + wav, x + hw - 6, lvl - wav)
    g.stroke('#FFFFFF', 4, .7)
    # splash pops at the surface
    if boil > 0:
        R = random.Random(seed + 9)
        for k in range(6):
            ph = (t * 1.3 + k / 6) % 1
            px = x + R.uniform(-hw * .6, hw * .6)
            if ice > 0 and abs(px - x) > hw * (1 - ease(clamp(ice * 1.3))):
                continue
            for j in (-1, 0, 1):
                g.circle(px + j * 14 * ph * 2, lvl - 6 - 26 * math.sin(math.pi * ph) * (1 - abs(j) * .4), 4); g.fill('#FFFFFF', boil * (1 - ph))
    if heat > 0:
        R = random.Random(seed + 13)
        for k in range(7):
            ph = (t * .45 + k / 7) % 1
            px = x + R.uniform(-hw * .55, hw * .55) + 18 * math.sin(t * 2 + k)
            py = lvl - 20 - ph * 230
            aa = heat * math.sin(math.pi * ph)
            g.glow(px, py, 30, HOT, .5 * aa)
            g.ctx.move_to(px, py + 18)
            for j in range(1, 7):
                g.ctx.line_to(px + 7 * math.sin(j * 1.4 + t * 6), py + 18 - j * 7)
            g.stroke(HOT, 6, aa)
            g.circle(px, py - 26, 7); g.fill('#FFB38A', aa)
    # glass
    g.ctx.move_to(x - hw - 8, top)
    g.ctx.line_to(x - hw, y - h * .1)
    g.ctx.curve_to(x - hw * .58, y + 8, x + hw * .58, y + 8, x + hw, y - h * .1)
    g.ctx.line_to(x + hw + 8, top)
    g.stroke('#FFFFFF', 8, .9)
    g.ctx.move_to(x - hw + 22, top + 30); g.ctx.line_to(x - hw + 28, y - h * .25); g.stroke('#FFFFFF', 9, .3)
    if cool > .3:
        R = random.Random(seed + 21)
        for k in range(5):
            crystal(g, x + R.choice((-1, 1)) * (hw + R.uniform(-4, 8)), top + R.uniform(10, h * .6), 11, clamp((cool - .3) * 2), R.random(), '#FFFFFF', 2.5)


def dish_in_jar(g, x, y, s, t, boil=0.0, ice=0.0, icecubes=0.0):
    """A small glass dish of water; (x, y) = dish bottom centre."""
    with sat(g, x, y, s):
        g.ctx.save()
        g.rrect(-120, -70, 240, 66, 26); g.ctx.clip_preserve()
        g.paint(g.vgrad(-70, 0, [(0, shade(WATER, .15)), (1, shade(WATER, -.2))]))
        bubbles(g, -95, 95, -10, -62, t, 9, boil, 4, 4, 9, .9)
        if ice > 0:
            reach = 120 * ease(clamp(ice * 1.2))
            for side in (-1, 1):
                g.rrect(side * 120 - (reach if side > 0 else 0), -72, reach, 22 + 20 * ice, 8); g.fill('#FFFFFF', .95)
            R = random.Random(2)
            for k in range(6):
                cx_ = R.uniform(-110, 110)
                if abs(cx_) > 120 - reach:
                    crystal(g, cx_, -60 + R.uniform(0, 12), 9, .9, R.random(), '#9AD4F5', 2)
        g.ctx.restore()
        if icecubes > 0:
            for k, (dx, rot) in enumerate(((-55, .2), (10, -.15), (65, .35))):
                with sat(g, dx, -70 + 3 * math.sin(t * 2 + k), out_back(clamp(icecubes * 3 - k)), rot=rot):
                    g.rrect(-24, -22, 48, 44, 10); g.fill('#FFFFFF', .85)
                    g.rrect(-24, -22, 48, 44, 10); g.stroke('#BFE6FF', 4)
                    g.ellipse(-8, -8, 10, 4); g.fill('#FFFFFF')
        g.rrect(-130, -100, 260, 104, 30); g.stroke('#FFFFFF', 6, .85)
        if boil > 0:
            R = random.Random(8)
            for k in range(4):
                ph = (t * 1.4 + k / 4) % 1
                px = R.uniform(-80, 80)
                if ice > 0 and abs(px) > 120 - 120 * ease(clamp(ice * 1.2)):
                    continue
                g.circle(px, -76 - 20 * math.sin(math.pi * ph), 4); g.fill('#FFFFFF', boil * (1 - ph))


def bell_jar(g, x, y, s, t, air=1.0, boil=0.0, ice=0.0, icecubes=0.0, mist=0.0, ds=1.0):
    """A glass bell jar on a steel plate with a dish of water; (x, y) = plate centre (top surface)."""
    with sat(g, x, y, s):
        g.shadow(0, 60, 260, 22, .35)
        g.rrect(-250, 0, 500, 46, 18); g.paint(g.vgrad(0, 46, [(0, '#E8EEF9'), (1, '#8E9CBC')]))
        g.rrect(-60, 46, 120, 40, 10); g.fill('#7E8BAA')
        # inside glow
        g.ctx.move_to(-200, 0); g.ctx.line_to(-200, -260)
        g.ctx.curve_to(-200, -420, 200, -420, 200, -260); g.ctx.line_to(200, 0); g.ctx.close_path()
        g.fill('#DFF2FF', .1)
        # air molecules
        if air > 0:
            R = random.Random(5)
            for k in range(26):
                if k / 26 > air:
                    continue
                ax = R.uniform(-170, 170) + 10 * math.sin(t * 2.4 + k)
                ay = R.uniform(-330, -120) + 10 * math.cos(t * 2.1 + k * 1.7)
                if abs(ax) > 150 and ay < -280:
                    continue
                g.circle(ax, ay, 11); g.fill('#C7D3F0', .8)
                g.circle(ax - 3, ay - 3, 4); g.fill('#FFFFFF', .7)
        dish_in_jar(g, 0, 0, ds, t, boil, ice, icecubes)
        if mist > 0:
            steam(g, 0, -110 * ds, t, 1.0, mist, 3, '#FFFFFF', 110)
        # glass dome
        g.ctx.move_to(-200, 0); g.ctx.line_to(-200, -260)
        g.ctx.curve_to(-200, -420, 200, -420, 200, -260); g.ctx.line_to(200, 0)
        g.stroke('#FFFFFF', 9, .9)
        g.ctx.move_to(-165, -60); g.ctx.line_to(-165, -250); g.ctx.curve_to(-165, -330, -120, -360, -80, -368)
        g.stroke('#FFFFFF', 12, .3)
        g.rrect(-36, -398, 72, 30, 12); g.fill('#E8EEF9')
        g.rrect(-36, -398, 72, 30, 12); g.stroke('#8E9CBC', 4)


def pump(g, x, y, s, t, on=1.0):
    """A vacuum pump box with a spinning fan; (x, y) = bottom centre."""
    with sat(g, x, y, s):
        g.shadow(0, 6, 150, 16, .35)
        g.rrect(-130, -190, 260, 190, 30); g.paint(g.vgrad(-190, 0, [(0, '#FF8A5C'), (1, '#D9532A')]))
        g.rrect(-130, -190, 260, 190, 30); g.stroke('#8F2E10', 5)
        g.circle(-40, -95, 62); g.fill('#2A1A40')
        g.circle(-40, -95, 62); g.stroke('#FFD1BF', 6)
        a0 = t * 14 * on
        for k in range(4):
            aa = a0 + k * TAU / 4
            with sat(g, -40, -95, 1, rot=aa):
                g.ellipse(26, 0, 26, 11); g.fill('#FFD1BF')
        g.circle(-40, -95, 10); g.fill('#FFFFFF')
        g.rrect(50, -150, 56, 100, 12); g.fill('#2A1A40')
        g.circle(78, -126, 9); g.fill(GREEN if on > .5 else '#555555', 1)
        g.rrect(62, -94, 32, 30, 6); g.fill('#FFD1BF')
        g.rrect(-110, -6, 50, 18, 6); g.fill('#3A2440')
        g.rrect(60, -6, 50, 18, 6); g.fill('#3A2440')


def hose(g, pts, w=26):
    g.smooth(pts); g.stroke('#2C3E6E', w + 8)
    g.smooth(pts); g.stroke('#5B7BC8', w)
    g.smooth(pts); g.stroke('#9DB4EE', w * .3, .6)


def gauge(g, x, y, r, val, text=None):
    """A round pressure gauge; val 0..1 = needle position (1 = full air)."""
    g.shadow(x, y + r + 8, r * .9, 10, .3)
    g.circle(x, y, r + 12); g.fill('#E8EEF9')
    g.circle(x, y, r); g.fill('#FFFFFF')
    a0, a1 = math.pi * .8, math.pi * 2.2
    g.ctx.new_sub_path(); g.ctx.arc(x, y, r * .78, a0, a0 + (a1 - a0) * .25); g.stroke(BLUE, 12, cap=0)
    g.ctx.new_sub_path(); g.ctx.arc(x, y, r * .78, a0 + (a1 - a0) * .25, a1); g.stroke('#C9D2E6', 12, cap=0)
    for k in range(9):
        aa = lerp(a0, a1, k / 8)
        g.ctx.move_to(x + math.cos(aa) * r * .6, y + math.sin(aa) * r * .6)
        g.ctx.line_to(x + math.cos(aa) * r * .68, y + math.sin(aa) * r * .68)
    g.stroke('#06163F', 4)
    na = lerp(a0, a1, clamp(val))
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(na) * r * .72, y + math.sin(na) * r * .72); g.stroke(RED, 8)
    g.circle(x, y, 11); g.fill('#06163F')
    if text:
        g.text(x, y + r * .55, text, r * .26, '#06163F')


def pot(g, x, y, s, t, boil=1.0, flame=True):
    """A cooking pot of boiling water; (x, y) = bottom centre."""
    with sat(g, x, y, s):
        if flame:
            for k in range(5):
                g.flame(-60 + k * 30, 46, .32 + .04 * math.sin(t * 9 + k), t + k)
            g.rrect(-110, 36, 220, 14, 7); g.fill('#3A4566')
        g.shadow(0, 6, 120, 12, .3)
        g.rrect(-110, -150, 220, 150, 18); g.paint(g.lgrad(-110, 0, 110, 0, [(0, '#D7DFEE'), (.5, '#FFFFFF'), (1, '#9AA8C6')]))
        g.rrect(-140, -126, 34, 18, 9); g.fill('#5B6A92')
        g.rrect(106, -126, 34, 18, 9); g.fill('#5B6A92')
        g.ellipse(0, -150, 110, 22); g.fill(shade(WATER, -.1))
        g.ellipse(0, -150, 110, 22); g.stroke('#9AA8C6', 5)
        if boil > 0:
            R = random.Random(3)
            for k in range(7):
                ph = (t * 1.2 + k / 7) % 1
                g.circle(R.uniform(-80, 80), -150 + R.uniform(-8, 8), 6 + 8 * ph); g.stroke('#FFFFFF', 3, boil * (1 - ph))
    if boil > 0:
        steam(g, x, y - 180 * s, t, s, boil)


def molecule(g, x, y, r, a=1.0, col='#C7D3F0'):
    g.circle(x, y, r); g.fill(col, a)
    g.circle(x - r * .3, y - r * .3, r * .35); g.fill('#FFFFFF', .7 * a)


def mountain(g, cx, base, w, h, t):
    """A cartoon Everest: rocky peak with a snow cap; base y = base."""
    pk = (cx, base - h)
    g.poly([(cx - w / 2, base), (cx - w * .18, base - h * .55), (cx - w * .08, base - h * .62), pk,
            (cx + w * .14, base - h * .58), (cx + w * .22, base - h * .48), (cx + w / 2, base)])
    g.paint(g.lgrad(cx - w / 2, 0, cx + w / 2, 0, [(0, '#7C8CB8'), (.5, ROCK), (1, '#3E4A70')]))
    g.poly([(cx - w * .14, base - h * .58), (cx - w * .08, base - h * .62), pk, (cx + w * .14, base - h * .58),
            (cx + w * .07, base - h * .62), (cx + w * .02, base - h * .56), (cx - w * .04, base - h * .64)])
    g.fill(SNOW)
    g.poly([(cx - w / 2 + 30, base), (cx - w * .3, base - h * .3), (cx - w * .2, base)]); g.fill('#ffffff', .08)


def phase_diagram(g, p, t, glow=0.0):
    """Water's phase diagram: ICE / WATER / VAPOR regions meeting at the triple point."""
    x0, x1, y0, y1 = 170, 860, 640, 1110          # plot box (y0 top)
    tp = (430, 960)
    g.ctx.save(); g.rrect(x0, y0, x1 - x0, y1 - y0, 20); g.ctx.clip()
    # vapor (bottom), ice (left), water (right/top)
    g.rrect(x0, y0, x1 - x0, y1 - y0, 0); g.fill('#26407E')
    # ice region: left of the fusion line and above the sublimation curve
    g.poly([(x0, y0), (tp[0] - 26, y0), tp, (x0 + 100, y1 - 30), (x0, y1)])
    g.paint(g.lgrad(x0, 0, tp[0], 0, [(0, '#BFE6FF'), (1, '#8FD0F6')]))
    # water region: right of the fusion line, above the vaporisation curve
    g.ctx.move_to(tp[0] - 26, y0); g.ctx.line_to(x1, y0); g.ctx.line_to(x1, 700)
    g.ctx.curve_to(700, 800, 560, 900, tp[0], tp[1]); g.ctx.close_path()
    g.paint(g.lgrad(tp[0], 0, x1, 0, [(0, '#3F8FE0'), (1, '#2E6CC8')]))
    g.ctx.restore()
    q = ease(clamp(p * 1.4))
    # curves drawn with p
    g.ctx.move_to(x0 + 100, y1 - 30); g.ctx.line_to(lerp(x0 + 100, tp[0], q), lerp(y1 - 30, tp[1], q)); g.stroke('#FFFFFF', 7)
    if q > .2:
        qq = clamp((q - .2) / .8)
        g.ctx.move_to(tp[0], tp[1]); g.ctx.line_to(lerp(tp[0], tp[0] - 26, qq), lerp(tp[1], y0, qq)); g.stroke('#FFFFFF', 7)
        g.ctx.move_to(tp[0], tp[1])
        g.ctx.curve_to(lerp(tp[0], 560, qq), lerp(tp[1], 900, qq), lerp(tp[0], 700, qq), lerp(tp[1], 800, qq),
                       lerp(tp[0], x1, qq), lerp(tp[1], 700, qq))
        g.stroke('#FFFFFF', 7)
    g.rrect(x0, y0, x1 - x0, y1 - y0, 20); g.stroke('#FFFFFF', 4, .6)
    g.text(290, 760, 'ICE', 46, NAVY, a=clamp(p * 3 - .3))
    g.text(690, 690 + 40, 'WATER', 46, '#FFFFFF', a=clamp(p * 3 - .6))
    g.text(680, 1060, 'VAPOR', 46, '#DCE6FF', a=clamp(p * 3 - .9))
    g.text(x0 + 12, y1 + 40, 'COLDER', 24, '#9DB4EE', align='l', a=clamp(p * 2))
    g.text(x1 - 12, y1 + 40, 'HOTTER', 24, '#9DB4EE', align='r', a=clamp(p * 2))
    with sat(g, x0 - 24, (y0 + y1) / 2, 1, rot=-math.pi / 2):
        g.text(0, 0, 'PRESSURE', 24, '#9DB4EE', a=clamp(p * 2))
    if q >= 1:
        pul = .5 + .5 * math.sin(t * 5)
        g.glow(tp[0], tp[1], 90 + 40 * glow, Y, .5 + .3 * glow * pul)
        g.circle(tp[0], tp[1], 18 + 6 * glow * pul); g.fill(Y)
        g.circle(tp[0], tp[1], 18 + 6 * glow * pul); g.stroke('#FFFFFF', 4)
    return tp


def tp_cell(g, x, y, s, t):
    """A triple-point-of-water cell: sealed glass cylinder, ice mantle round a central well, vapor at the top."""
    with sat(g, x, y, s):
        g.shadow(0, 10, 110, 14, .35)
        # water
        g.rrect(-90, -380, 180, 380, 40); g.fill('#DFF2FF', .12)
        g.rrect(-84, -300, 168, 294, 34); g.paint(g.vgrad(-300, 0, [(0, shade(WATER, .1)), (1, shade(WATER, -.2))]))
        # ice mantle around the well
        g.rrect(-58, -290, 116, 250, 40); g.paint(g.lgrad(-58, 0, 58, 0, [(0, '#FFFFFF'), (.5, '#DDF3FF'), (1, '#FFFFFF')]))
        R = random.Random(6)
        for k in range(7):
            crystal(g, R.uniform(-44, 44), R.uniform(-270, -70), 10, .8, R.random(), '#9AD4F5', 2.5)
        # well
        g.rrect(-24, -420, 48, 360, 22); g.fill('#E8EEF9')
        g.rrect(-24, -420, 48, 360, 22); g.stroke('#8E9CBC', 4)
        # vapor space wisps
        for k in range(3):
            xx = -60 + k * 50 if k != 1 else 54
            g.circle(xx + 6 * math.sin(t * 2 + k), -335 + 6 * math.cos(t * 2.4 + k), 7); g.fill('#FFFFFF', .55)
        # glass
        g.rrect(-90, -380, 180, 380, 40); g.stroke('#FFFFFF', 8, .9)
        g.ctx.move_to(-70, -340); g.ctx.line_to(-70, -60); g.stroke('#FFFFFF', 9, .3)
        # thermometer probe in the well
        g.rrect(-12, -520, 24, 440, 12); g.paint(g.lgrad(-12, 0, 12, 0, [(0, '#FFFFFF'), (1, '#C9D2E6')]))
        g.rrect(-22, -560, 44, 60, 12); g.fill('#2A3C7A')


def kelvin_medal(g, x, y, s, t):
    with sat(g, x, y, s):
        for side in (-1, 1):
            g.poly([(side * 30, 60), (side * 100, 60), (side * 80, 250), (side * 55, 215), (side * 30, 250)])
            g.fill(RED if side < 0 else BLUE)
        g.glow(0, 0, 220, Y, .3)
        g.circle(0, 0, 170); g.paint(g.rgrad(-50, -60, 240, [(0, '#FFF3A0'), (.6, '#F2C230'), (1, '#B88A10')]))
        g.circle(0, 0, 140); g.stroke('#FFF1B0', 6)
        for k in range(24):
            aa = k * TAU / 24 + t * .2
            g.circle(math.cos(aa) * 156, math.sin(aa) * 156, 4); g.fill('#FFF1B0')
        g.text(0, 52, 'K', 160, '#7A5A08')


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a bell jar where water boils and freezes at once
    card(g, '#0E2A66')
    clip_in(g)
    g.rrect(92, 582, 796, 576, 34); g.paint(g.vgrad(582, 1158, [(0, '#2E6CC8'), (1, '#0E2A66')]))
    for k in range(16):
        g.sparkle(120 + (k * 173) % 760, 610 + (k * 97) % 520, 7 + (k % 3) * 4, '#FFFFFF', .45)
    g.glow(560, 960, 300, BLUE, .3)
    hose(g, [(780, 1070), (830, 1010), (840, 900), (800, 840)], 22)
    bell_jar(g, 545, 1040, 1.08, I.t, air=0, boil=1, ice=.62, mist=.7, ds=1.45)
    thermo(g, 190, 1040, .95, .3, COLD)
    tag(g, 190, 1112, '0.01 °C', BLUE, 1, 170, 32)
    g.ctx.restore()
    with sat(g, 640, 652, 1, rot=.04):
        g.pill(0, 0, 400, 80, Y, 'BOILS + FREEZES!', NAVY, 38, glow=Y)
    mascots.draw(g, 'spark', 195, 700, 115, I.t, 'wow')


def s1(g, u, I):          # the triple point: ice, water and vapor meet at one point
    card(g)
    c = (CX, 880)
    corners = ((CX, 690), (250, 1060), (730, 1060))
    pp = [out_back(clamp(I.u * 4 - k * .5)) for k in range(3)]
    jp = ease(clamp((I.u - .6) * 1.6))
    for k, (x, y) in enumerate(corners):
        if jp > 0:
            g.ctx.move_to(x, y); g.ctx.line_to(lerp(x, c[0], jp), lerp(y, c[1], jp)); g.stroke('#FFFFFF', 6, .6, dash=[14, 10])
    # ice cube
    if pp[0] > 0:
        with sat(g, corners[0][0], corners[0][1], pp[0], rot=.1):
            g.rrect(-62, -58, 124, 116, 22); g.paint(g.lgrad(-62, -58, 62, 58, [(0, '#FFFFFF'), (1, '#BFE6FF')]))
            g.rrect(-62, -58, 124, 116, 22); g.stroke('#8FD0F6', 6)
            g.ellipse(-22, -24, 22, 9); g.fill('#FFFFFF')
    if pp[1] > 0:
        g.droplet(corners[1][0], corners[1][1] + 10, 64 * pp[1], WATER)
    if pp[2] > 0:
        g.cloud(corners[2][0], corners[2][1], .95 * pp[2], '#E6EEFF')
        steam(g, corners[2][0], corners[2][1] - 50, I.t, .6, pp[2] * .6)
    tag(g, CX + 150, 690, 'ICE', '#FFFFFF', pp[0], 110, 28)
    tag(g, 250, 1140, 'WATER', WATER, pp[1], 150, 28)
    tag(g, 730, 1140, 'VAPOR', '#E6EEFF', pp[2], 150, 28)
    tp = I.at('triple', .5)
    if tp > 0:
        pul = .5 + .5 * math.sin(I.t * 5)
        g.glow(c[0], c[1], 140, Y, .5 + .2 * pul)
        g.circle(c[0], c[1], 30 * out_back(tp)); g.fill(Y)
        g.circle(c[0], c[1], 30 * out_back(tp)); g.stroke('#FFFFFF', 5)
    label(g, c[0], c[1] + 90, 'TRIPLE POINT', tp, 300, Y, NAVY, 34)


def s2(g, u, I):          # boiling is about air pressure, not just heat
    card(g)
    pot(g, 330, 1080, 1.25, I.t, clamp(I.u * 1.5))
    # air molecules pressing down on the water
    pa = clamp(max(I.at('air', .5), (I.u - 1.6) * 2))
    R = random.Random(9)
    for k in range(12):
        mx = 160 + (k % 4) * 110 + R.uniform(-20, 20)
        my = 700 + (k // 4) * 70 + 8 * math.sin(I.t * 3 + k)
        molecule(g, mx, my, 20 * out_back(clamp(pa * 3 - k * .15)))
    if pa > 0:
        for k in range(3):
            ax = 230 + k * 100
            ph = (I.t * 1.2 + k / 3) % 1
            g.arrow(ax, 880 + ph * 10, ax, 920 + ph * 10, Y, 10, 30, pa)
    label(g, 700, 760, 'AIR PRESSES', pa, 270, '#FFFFFF', NAVY, 30)
    label(g, 700, 840, 'DOWN', pa, 150, '#FFFFFF', NAVY, 30)
    hp = clamp(I.u * 3)
    tag(g, 700, 1010, 'HEAT', HOT, hp, 140, 30, '#FFFFFF')
    g.text(700, 1080, '+ PRESSURE', 34, Y, a=pa)


def s3(g, u, I):          # Everest: water boils at about 70 °C
    card(g)
    clip_in(g)
    g.rrect(92, 582, 796, 576, 34); g.paint(g.vgrad(582, 1158, [(0, '#3B7BE0'), (1, '#9CC8FF')]))
    for k in range(5):
        g.cloud(160 + k * 170, 1040 + 30 * (k % 2), .7, '#FFFFFF', .5)
    mountain(g, 600, 1160, 620, 470, I.t)
    g.ctx.restore()
    pot(g, 600, 760, .42, I.t, 1, flame=False)
    pot(g, 210, 1120, .42, I.t, 1, flame=False)
    sp = ease(clamp(I.u * 2))
    tag(g, 210, 970, 'SEA LEVEL', '#FFFFFF', sp, 190, 26)
    tag(g, 210, 1030 - 4, '100 °C', HOT, sp, 150, 30, '#FFFFFF')
    ev = max(I.at('Everest', .5), clamp(I.u * 3 - .4))
    tag(g, 790, 650, 'EVEREST', '#FFFFFF', ev, 180, 26)
    sv = max(I.at('seventy', .5), clamp((I.u - 2.6) * 3))
    with sat(g, 790, 740, out_back(sv)):
        g.pill(0, 0, 190, 84, Y, '~70 °C', NAVY, 44, glow=Y)
    if sv > 0:
        g.text(790, 818, 'THIN AIR', 26, NAVY, a=sv)


def s4(g, u, I):          # pump the air away and even icy water boils
    card(g)
    air = 1 - ease(clamp((I.u - .3) / 1.8))
    boil = clamp((.35 - air) * 4)
    bell_jar(g, 380, 1070, .95, I.t, air=air, boil=boil, icecubes=clamp(I.u * 3))
    hose(g, [(610, 1100), (680, 1110), (760, 1060), (770, 990)], 20)
    gauge(g, 740, 860, 110, .25 + .75 * air, 'AIR')
    tag(g, 380, 1135, 'ICY WATER', BLUE, clamp(I.u * 3), 200, 28)
    bp = max(I.at('boils', .5), clamp((boil - .5) * 2))
    with sat(g, 380, 690, out_back(bp), rot=-.05):
        g.pill(0, 0, 220, 76, Y, 'BOILS!', NAVY, 40, glow=Y)


def s5(g, u, I):          # scientists: a jar and a vacuum pump
    card(g)
    bell_jar(g, 330, 1060, .9, I.t, air=.1, boil=.9, icecubes=.0)
    hose(g, [(560, 1095), (640, 1110), (700, 1080)], 22)
    on = I.at('pump', .4)
    pump(g, 730, 1100, .95, I.t, max(on, .15))
    label(g, 330, 660, 'SEALED JAR', clamp(I.u * 3), 250, '#FFFFFF', NAVY, 30)
    label(g, 730, 860, 'VACUUM PUMP', max(on, clamp(I.u * 2.5 - .6)), 280, Y, NAVY, 30)
    if on > 0:
        for k in range(3):
            ph = (I.t * 1.5 + k / 3) % 1
            px = lerp(560, 690, ph)
            g.circle(px, 1100 + 10 * math.sin(ph * 6), 8); g.fill('#C7D3F0', on * math.sin(math.pi * ph))


def s6(g, u, I):          # the escaping vapor carries heat away
    card(g)
    hp = clamp(I.u * 1.5)
    bowl(g, 420, 1110, 560, 300, I.t, boil=1, heat=hp)
    tl = lerp(.55, .4, ease(clamp(I.u / 2.5)))
    thermo(g, 800, 1060, .85, tl, COLD)
    for k in range(2):
        ph = (I.t * 1.1 + k / 2) % 1
        g.arrow(800, 760 + ph * 40, 800, 800 + ph * 40, BLUE, 8, 24, math.sin(math.pi * ph))
    label(g, 420, 660, 'HEAT LEAVES', max(I.at('heat', .5), clamp(I.u * 2 - .5)), 290, HOT, '#FFFFFF', 32)


def s7(g, u, I):          # colder and colder
    card(g)
    cool = ease(clamp(I.u / 2.4))
    bowl(g, 420, 1110, 560, 300, I.t, boil=.9, cool=cool)
    thermo(g, 800, 1060, .85, lerp(.4, .12, cool), COLD)
    for k in range(3):
        q = clamp(I.u * 2 - k * .5)
        g.arrow(700, 720 + k * 60, 700, 760 + k * 60, BLUE, 8, 22, q)
    R = random.Random(11)
    for k in range(6):
        q = clamp(cool * 3 - k * .4)
        crystal(g, R.uniform(160, 680), R.uniform(640, 760), 16 * out_back(q), q * .9, I.t * .3 + k, '#FFFFFF', 3)
    label(g, 560, 700, 'COLDER', clamp(I.at('colder', .5) + I.at('and', .5)), 190, BLUE, NAVY, 32)


def s8(g, u, I):          # ice forms while it's still boiling
    card(g)
    ip = ease(clamp(I.u / 2.0))
    bowl(g, 420, 1110, 560, 300, I.t, boil=1, ice=.15 + .75 * ip, cool=1)
    thermo(g, 800, 1060, .85, .1, COLD)
    tag(g, 420, 1135, 'STILL BUBBLING', GREEN, clamp(I.u * 3), 270, 26)
    stamp(g, 470, 690, 'BOIL + FREEZE!', max(I.at('boiling', .5), clamp((I.u - 2.6) * 3)), BLUE, 380, -.08, 50)


def s9(g, u, I):          # the spot: about 0.01 °C
    card(g)
    thermo(g, 230, 1090, 1.6, .3, COLD)
    for k in range(5):
        crystal(g, 130 + (k % 2) * 200, 680 + k * 70, 14, .45, I.t * .2 + k)
    vp = ease(prog(I.t, I.start + .3, I.word('degrees') + .1))
    g.counter(590, 860, 5, .01, vp, '{:.2f}', 170, Y)
    g.text(590, 960, '°C', 80, '#FFFFFF', a=clamp(I.u * 3))
    label(g, 590, 1080, 'JUST ABOVE 0 °C', clamp((I.u - 1.6) * 2.5), 330, BLUE, NAVY, 32)


def s10(g, u, I):         # under 1% of normal air pressure
    card(g)
    x0, w = 200, 600
    rows = ((770, 'NORMAL AIR', 1.0, '#C7D3F0', '100%'), (950, 'TRIPLE POINT', .006, Y, '~0.6%'))
    for k, (yy, name, frac, col, txt) in enumerate(rows):
        q = clamp(I.u * 3 - k * .6)
        if q <= 0:
            continue
        g.text(x0, yy - 50, name, 34, '#FFFFFF', align='l', a=q)
        g.rrect(x0, yy - 30, w, 64, 32); g.fill('#0A1A48')
        g.rrect(x0, yy - 30, w, 64, 32); g.stroke('#FFFFFF', 3, .6)
        fw = max(10, w * frac * ease(q))
        g.rrect(x0, yy - 30, fw, 64, 32 if fw > 64 else fw / 2); g.fill(col)
        g.text(x0 + w, yy - 50, txt, 34, col, align='r', a=q)
    pp = I.at('percent', .5)
    if pp > 0:
        g.arrow(x0 + 40, 1050, x0 + 10, 990, Y, 8, 24, pp)
    with sat(g, 560, 1080, out_back(pp), rot=.04):
        g.pill(0, 0, 300, 88, Y, 'UNDER 1%', NAVY, 44, glow=Y)


def s11(g, u, I):         # ice, water and vapor all exist together
    card(g)
    pp = clamp(I.u / 1.6)
    tg = I.at('together', .5)
    tp = phase_diagram(g, pp, I.t, max(tg, clamp((I.u - 1.6) * 2)))
    lp = max(tg, clamp((I.u - 1.8) * 2))
    if lp > 0:
        g.ctx.move_to(tp[0] + 20, tp[1] - 20); g.ctx.line_to(tp[0] + 90, tp[1] - 70); g.stroke(Y, 5, lp)
    label(g, tp[0] + 210, tp[1] - 90, 'ALL THREE!', lp, 230, Y, NAVY, 32)


def s12(g, u, I):         # labs use sealed triple-point cells to check thermometers
    card(g)
    g.glow(330, 900, 220, BLUE, .25)
    tp_cell(g, 330, 1120, .95, I.t)
    label(g, 650, 700, 'TRIPLE POINT CELL', clamp(I.u * 3), 380, '#FFFFFF', NAVY, 30)
    # readout box
    q = clamp(I.u * 2.5 - .6)
    if q > 0:
        with sat(g, 650, 890, out_back(q)):
            g.rrect(-170, -70, 340, 140, 24); g.fill('#0B1E3F')
            g.rrect(-170, -70, 340, 140, 24); g.stroke(BLUE, 5)
            g.text(0, 22, '0.01 °C', 60, GREEN)
        g.ctx.move_to(370, 650); g.ctx.curve_to(420, 600, 480, 820, 480, 870); g.stroke('#2A3C7A', 8, q)
    cp = max(I.at('check', .5), clamp((I.u - 2.4) * 3))
    if cp > 0:
        with sat(g, 650, 1060, out_back(cp)):
            g.circle(0, 0, 60); g.fill(GREEN)
            g.check(0, 0, 1.0, NAVY)


def s13(g, u, I):         # until 2019 it defined the kelvin
    card(g)
    kp = max(I.at('kelvin', .5), clamp((I.u - 1.8) * 2))
    mp = out_back(clamp(I.u * 3))
    kelvin_medal(g, 330, 860, .95 * mp, I.t)
    # calendar card for 2019
    cq = clamp(I.u * 3 - .4)
    if cq > 0:
        with sat(g, 690, 820, out_back(cq), rot=.06):
            g.rrect(-130, -120, 260, 240, 26); g.fill('#FFFFFF')
            g.rrect(-130, -120, 260, 70, 26); g.fill(RED)
            g.rrect(-130, -80, 260, 30, 0); g.fill(RED)
            g.text(0, -70, 'UNTIL', 34, '#FFFFFF')
            g.text(0, 60, '2019', 76, NAVY)
    label(g, 490, 1100, 'DEFINED THE KELVIN', kp, 420, Y, NAVY, 32)


def s14(g, u, I):         # question: would you believe it?
    card(g)
    bell_jar(g, 620, 1080, .78, I.t, air=0, boil=1, ice=.5, mist=.5)
    mascots.draw(g, 'spark', 230, 930, 130, I.t, 'think')
    for k, (bx, by) in enumerate(((180, 700), (330, 660), (480, 720))):
        q = clamp(I.u * 3 - .4 - k * .3)
        if q > 0:
            g.qmark(bx, by + 8 * math.sin(I.t * 3 + k), 70, Y if k != 1 else '#FFFFFF', q)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
