"""The Food Files #20: why you shouldn't rinse raw chicken. Warm kitchen. Visual zone y 520-1180, centre x 490.
Calm, not gross: germs are soft cartoon blobs, no slime."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
INK = '#3A1608'
RED = '#E6392B'
ORANGE = '#FF8A1F'
GREEN = '#3FA35A'
BLUE = '#3A8CD9'
WATER = '#8FD3F2'
WATER_D = '#4FA9D6'
STEEL = '#C9D1D9'
STEEL_D = '#8E99A6'
GERM = '#7BC67E'
GERM_D = '#4E9A52'
RAW = '#F7BCB2'
RAW_D = '#E48F86'
COOK = '#E9A957'
COOK_D = '#A9602A'
SIL = '#5A4334'
STONE = '#F4EBDD'
LEAF = '#5DB044'
LEAF_D = '#3C8A2E'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=320, col=INK, tcol='#FFFFFF', size=38):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 76, col, text, tcol, size)


def stamp(g, x, y, text, p, rot=-.2, w=420, size=60):
    if p <= 0:
        return
    with g.at(x, y, S(lerp(1.8, 1, ease_out(p))), rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -60, w, 120, 16); g.fill('#FFFFFF', .7)
        g.rrect(-w / 2, -60, w, 120, 16); g.stroke(RED, 12)
        g.text(0, 22, text, size, RED)


def counter_top(g, y=1100):
    g.rrect(90, y, 800, 70, 24); g.paint(g.vgrad(y, y + 70, [(0, '#C98A52'), (1, '#9A6436')]))


def tag(g, x, y, text, p, col='#E0A400', tcol=INK, w=200, size=44):
    label(g, x, y, text, p, w, col, tcol, size)


# ------------------------------------------------------------------ germs and water
def germ(g, x, y, r, t, k=0, a=1.0):
    """A soft cartoon germ: a round green blob with little bumps and two dot eyes."""
    if a <= 0 or r <= 0:
        return
    with g.at(x, y + 4 * math.sin(t * 2 + k), 1, rot=.3 * math.sin(t * .8 + k), alpha=clamp(a)):
        for j in range(8):
            aa = j / 8 * 2 * math.pi
            g.circle(math.cos(aa) * r * .95, math.sin(aa) * r * .95, r * .26); g.fill(GERM_D)
        g.circle(0, 0, r); g.paint(g.rgrad(-r * .3, -r * .3, r * 1.2, [(0, '#C8F0B0'), (1, GERM)]))
        g.circle(-r * .3, -r * .1, r * .13); g.fill('#2E5A30')
        g.circle(r * .3, -r * .1, r * .13); g.fill('#2E5A30')
        g.ctx.arc(0, r * .15, r * .3, .4, math.pi - .4); g.stroke('#2E5A30', max(2, r * .08))


def spot(g, x, y, r, a=1.0):
    """A small germy splash spot on a surface."""
    if a <= 0:
        return
    g.ellipse(x, y, r * 1.4, r * .6); g.fill(GERM, .55 * a)
    g.ellipse(x, y, r * 1.4, r * .6); g.stroke(GERM_D, 3, .6 * a)


def splash(g, x, y, t, p, spread=1.0, n=16, germs=0.0, seed=4, reach=260):
    """Droplets flying out of (x, y) in a wide fan, looping; every third carries a tiny germ."""
    if p <= 0:
        return
    R = random.Random(seed)
    for k in range(n):
        a = lerp(-math.pi + .25, -.25, (k + .5) / n) + R.uniform(-.1, .1)
        v = reach * spread * R.uniform(.6, 1.1)
        ph = (t * .9 + R.uniform(0, 1)) % 1
        px = x + math.cos(a) * v * ph * 1.3
        py = y + math.sin(a) * v * ph * 1.4 + 260 * ph * ph
        al = p * math.sin(ph * math.pi)
        g.droplet(px, py, R.uniform(9, 15), WATER_D, a=al)
        if germs > 0 and k % 3 == 0:
            germ(g, px + 14, py - 18, 11, t, k, a=al * germs)


def stream(g, x, y0, y1, t, p, w=24):
    """A running tap stream from y0 down to y1."""
    if p <= 0:
        return
    yb = lerp(y0, y1, ease(p))
    g.rrect(x - w / 2, y0, w, yb - y0, w / 2); g.fill(WATER, .85)
    for k in range(3):
        ph = (t * 2.2 + k / 3) % 1
        yy = lerp(y0, yb, ph)
        g.ctx.move_to(x - w * .18, yy); g.ctx.line_to(x - w * .18, min(yb, yy + 30)); g.stroke('#FFFFFF', 4, .7)


# ------------------------------------------------------------------ food
def _breast_path(g):
    cx = g.ctx
    cx.move_to(-150, -10)
    cx.curve_to(-160, -80, -60, -100, 20, -78)
    cx.curve_to(100, -58, 160, -30, 168, 4)
    cx.curve_to(172, 40, 110, 60, 30, 70)
    cx.curve_to(-60, 82, -140, 60, -150, -10)
    cx.close_path()


def breast(g, x, y, s, rot=0.0, cook=0.0, t=0.0, a=1.0):
    """A chicken breast fillet seen from above at a slant; cook 0 = raw pink, 1 = golden with grill marks."""
    c1, c2 = mix(RAW, COOK, cook), mix(RAW_D, COOK_D, cook)
    with g.at(x, y, S(s), rot=rot, alpha=a):
        g.shadow(0, 70, 150, 16, .22)
        _breast_path(g); g.paint(g.rgrad(-40, -40, 210, [(0, mix('#FFE1DA', '#F7CD80', cook)), (.55, c1), (1, c2)]))
        _breast_path(g); g.stroke(mix('#D9786E', '#8E4D1E', cook), 4, .8)
        for k in range(3):            # soft grain lines
            g.ctx.move_to(-110 + k * 30, -30 + k * 18); g.ctx.curve_to(-40 + k * 30, -55 + k * 18, 50 + k * 20, -40 + k * 18, 120, -10 + k * 18)
        g.stroke(mix('#FFFFFF', '#FFE0A0', cook), 4, .35)
        if cook > .5:
            q = (cook - .5) * 2
            for k in range(4):
                g.ctx.move_to(-100 + k * 60, -60); g.ctx.line_to(-60 + k * 60, 55)
            g.stroke('#6B3A12', 11, .55 * q)
        g.ctx.move_to(-110, -45); g.ctx.curve_to(-80, -75, -20, -80, 30, -70); g.stroke('#FFFFFF', 7, .45)


def tray(g, x, y, s, a=1.0, film=True):
    """A white foam supermarket tray seen from above at a slant; (x, y) = centre."""
    with g.at(x, y, S(s), alpha=a):
        g.shadow(0, 96, 230, 18, .25)
        g.rrect(-220, -100, 440, 200, 36); g.paint(g.vgrad(-100, 100, [(0, '#FFFFFF'), (1, '#E3E6EA')]))
        g.rrect(-190, -78, 380, 156, 26); g.fill('#EEF1F4')
        g.rrect(-220, -100, 440, 200, 36); g.stroke('#C5CCD6', 4)


def tray_film(g, x, y, s, a=1.0):
    with g.at(x, y, S(s), alpha=a):
        g.rrect(-222, -102, 444, 204, 38); g.fill('#E8F6FF', .18)
        g.ctx.move_to(-170, -70); g.ctx.line_to(-90, -88); g.stroke('#FFFFFF', 8, .7)
        g.ctx.move_to(120, 60); g.ctx.line_to(180, 40); g.stroke('#FFFFFF', 6, .5)


def pack(g, x, y, s, t, germs=0.0, film=True, labels=0.0):
    """Raw chicken on a tray, optionally with soft germs hovering over it."""
    tray(g, x, y, s)
    breast(g, x, y - 4 * s, s * .95, t=t)
    if film:
        tray_film(g, x, y, s)
    if germs > 0:
        for k in range(4):
            q = clamp(germs * 2 - k * .3)
            germ(g, x + (-120 + k * 80) * s, y + (-40 + (k % 2) * 40) * s - 20 * s, 22 * s, t, k, a=.85 * q)


# ------------------------------------------------------------------ the sink
def sink(g, x, y, s, t, run=0.0, food=True, spots=0.0, wipe=None, left=0.0):
    """A steel kitchen sink in a stone counter, seen from above at a slant. (x, y) = basin centre.
    run starts the tap; spots shows germ spots on rim and counter; left keeps a few spots after a wipe."""
    with g.at(x, y, S(s)):
        g.rrect(-360, -170, 720, 330, 30); g.paint(g.vgrad(-170, 160, [(0, '#FBF5EA'), (1, '#E8DCC6')]))
        g.rrect(-360, -170, 720, 330, 30); g.stroke('#D6C7AC', 4)
        g.rrect(-235, -118, 470, 236, 34); g.paint(g.vgrad(-118, 118, [(0, '#E9EDF1'), (1, STEEL)]))
        g.rrect(-212, -98, 424, 198, 26); g.paint(g.vgrad(-98, 100, [(0, '#7E8894'), (.35, '#A9B3BD'), (1, '#CDD4DB')]))
        g.ellipse(0, 62, 26, 10); g.fill('#5B6573')
        # tap at the back rim
        g.rrect(-70, -150, 60, 34, 12); g.fill('#AEB8C2')
        g.ctx.move_to(-40, -140); g.ctx.line_to(-40, -300)
        g.ctx.arc(10, -300, 50, math.pi, 2 * math.pi); g.ctx.line_to(60, -270)
        g.stroke('#7E8894', 26)
        g.ctx.move_to(-40, -140); g.ctx.line_to(-40, -300)
        g.ctx.arc(10, -300, 50, math.pi, 2 * math.pi); g.ctx.line_to(60, -270)
        g.stroke('#D5DCE3', 14)
        g.rrect(48, -276, 24, 16, 6); g.fill('#5B6573')
        if food:
            breast(g, 50, 30, .85, rot=.08, t=t)
        stream(g, 60, -262, -12 if food else 60, t, run)
        if spots > 0 or left > 0:
            R = random.Random(9)
            pts = [(R.uniform(-330, 330), R.uniform(-150, 140)) for _ in range(12)]
            for k, (px, py) in enumerate(pts):
                if abs(px) < 240 and abs(py) < 120 and k % 3:
                    py = -110 if py < 0 else 110            # move to the rim
                keep = k in (2, 7)
                al = clamp(spots * 2 - k * .12)
                if wipe is not None and not keep:
                    wx = lerp(-305, 305, ease(wipe))  # sponge path in sink space
                    al *= clamp((px - wx + 30) / 60)
                if keep:
                    al = max(al, left)
                spot(g, px, py, 14 + 8 * left * keep, al)
                if keep and left > 0:
                    germ(g, px, py - 26, 26 * S(out_back(left)), t, k, a=left)


# ------------------------------------------------------------------ small props
def hand_icon(g, x, y, s, col=SIL):
    with g.at(x, y, S(s)):
        g.rrect(-50, -20, 100, 110, 40); g.fill(col)
        for k, (dx, h) in enumerate(((-36, 70), (-12, 88), (12, 92), (36, 78))):
            g.rrect(dx - 11, -20 - h, 22, h + 20, 11); g.fill(col)
        with g.at(-50, 30, 1, rot=-.7):
            g.rrect(-12, -60, 24, 70, 12); g.fill(col)


def shirt_icon(g, x, y, s, col='#5C9DE0'):
    with g.at(x, y, S(s)):
        g.poly([(-50, -90), (-110, -50), (-80, 0), (-60, -20), (-60, 100), (60, 100), (60, -20), (80, 0), (110, -50), (50, -90), (20, -70), (-20, -70)])
        g.fill(col)
        g.ctx.arc(0, -86, 24, 0, math.pi); g.fill('#FFFFFF', .5)


def spatula_icon(g, x, y, s):
    with g.at(x, y, S(s), rot=.5):
        g.rrect(-10, -10, 20, 130, 10); g.fill('#7A4518')
        g.rrect(-50, -120, 100, 115, 18); g.fill('#3A3F48')
        for k in range(3):
            g.rrect(-30 + k * 22, -100, 12, 70, 6); g.fill('#FFF3E0')


def icon_card(g, x, y, p, kind, t, germ_p, title):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.card(-120, -150, 240, 300, '#FFFFFF', 30)
        if kind == 'hand':
            hand_icon(g, 0, 10, .9)
        elif kind == 'shirt':
            shirt_icon(g, 0, 0, .8)
        else:
            spatula_icon(g, 0, 20, .8)
        germ(g, 60, 60, 24, t, hash(kind) % 7, a=germ_p)
        g.text(0, 128, title, 30, INK)


def clipboard(g, x, y, s, t, p=1.0):
    with g.at(x, y, S(s)):
        g.shadow(0, 210, 170, 16, .2)
        g.rrect(-180, -200, 360, 410, 24); g.fill('#C98A52')
        g.rrect(-158, -170, 316, 360, 14); g.fill('#FFFFFF')
        g.rrect(-70, -222, 140, 52, 16); g.fill('#8E99A6')
        g.text(0, -100, 'USDA', 52, INK)
        g.text(0, -50, 'STUDY', 40, RED)
        for k in range(4):
            q = clamp(p * 4 - k)
            yy = 10 + k * 46
            g.rrect(-120, yy - 14, 28, 28, 6); g.stroke(INK, 4)
            if q > 0:
                g.check(-106, yy, .5 * q, GREEN)
            g.ctx.move_to(-70, yy); g.ctx.line_to(110 - (k % 2) * 40, yy); g.stroke('#C5CCD6', 8)


def sink_icon(g, x, y, s, t, germy=0.0, k=0):
    with g.at(x, y, S(s)):
        g.rrect(-50, -26, 100, 56, 14); g.fill(STEEL)
        g.rrect(-40, -18, 80, 40, 10); g.paint(g.vgrad(-18, 22, [(0, '#8E99A6'), (1, '#CDD4DB')]))
        g.ctx.move_to(-10, -26); g.ctx.line_to(-10, -54); g.ctx.arc(4, -54, 14, math.pi, 2 * math.pi); g.stroke('#8E99A6', 7)
    if germy > 0:
        germ(g, x + 22 * s, y - 10 * s, 18 * s * S(out_back(germy)), t, k, a=germy)


def cook_silhouette(g, x, y, h, t, apron='#FFFFFF', a=1.0):
    """A faceless home cook silhouette: head, shoulders, arms and an apron. (x, y) = feet."""
    s = h / 600
    with g.at(x, y, s, alpha=a):
        g.shadow(0, 0, 120, 16, .22)
        g.ctx.move_to(-115, 0); g.ctx.curve_to(-125, -200, -125, -360, -95, -410)
        g.ctx.curve_to(-60, -440, 60, -440, 95, -410); g.ctx.curve_to(125, -360, 125, -200, 115, 0)
        g.ctx.close_path(); g.fill(SIL)
        g.rrect(-24, -470, 48, 60, 14); g.fill(SIL)
        g.blob(0, -520, 66, SIL)
        g.ctx.move_to(-70, -360); g.ctx.line_to(70, -360); g.ctx.line_to(85, -40); g.ctx.line_to(-85, -40); g.ctx.close_path()
        g.fill(apron, .92)
        g.ctx.move_to(-45, -360); g.ctx.line_to(-30, -430); g.ctx.move_to(45, -360); g.ctx.line_to(30, -430)
        g.stroke(apron, 8, .92)
        g.rrect(-40, -230, 80, 60, 12); g.stroke(mix(apron, INK, .25), 5, .8)
        for side in (-1, 1):
            with g.at(side * 108, -390, 1, rot=side * .12):
                g.rrect(-22, 0, 44, 230, 22); g.fill(SIL)


def sponge(g, x, y, s):
    with g.at(x, y, S(s), rot=-.1):
        g.rrect(-70, -34, 140, 68, 16); g.fill('#FFD54A')
        g.rrect(-70, -34, 140, 26, 12); g.fill(GREEN)
        for k in range(5):
            g.circle(-45 + k * 22, 14 + (k % 2) * 8, 5); g.fill('#E0A400')


def salad_bowl(g, x, y, s, t):
    """A white bowl of fresh salad leaves and tomato slices; (x, y) = rim centre."""
    with g.at(x, y, S(s)):
        g.shadow(0, 140, 220, 20, .25)
        g.ellipse(0, 0, 210, 40); g.fill('#E9EEF2')
        R = random.Random(6)
        for k in range(9):
            px = -150 + k * 37 + R.uniform(-10, 10)
            py = -20 - R.uniform(0, 50)
            with g.at(px, py, 1, rot=R.uniform(-.6, .6)):
                g.ctx.move_to(0, 40); g.ctx.curve_to(-60, 10, -40, -60, 0, -70); g.ctx.curve_to(40, -60, 60, 10, 0, 40)
                g.paint(g.lgrad(0, 40, 0, -70, [(0, '#BFE38A'), (1, LEAF if k % 2 else LEAF_D)]))
                g.ctx.move_to(0, 36); g.ctx.line_to(0, -55); g.stroke('#E9F7C8', 4, .8)
        for k, px in enumerate((-80, 30, 110)):
            g.circle(px, -30 - (k % 2) * 20, 26); g.fill('#E6392B')
            g.circle(px, -30 - (k % 2) * 20, 16); g.fill('#FF8A70')
        cx = g.ctx
        cx.save(); cx.scale(1, 40 / 210); cx.arc(0, 0, 210, 0, math.pi); cx.restore()
        cx.curve_to(-200, 160, 200, 160, 210, 0); cx.close_path()
        g.paint(g.lgrad(-210, 0, 210, 0, [(0, '#D9E2EA'), (.45, '#FFFFFF'), (1, '#C9D3DC')]))
        g.ctx.save(); g.ctx.scale(1, 40 / 210); g.ctx.arc(0, 0, 210, 0, math.pi); g.ctx.restore(); g.stroke('#7FB9DA', 8)


def burner(g, x, y, s, t, heat=1.0):
    with g.at(x, y, s):
        g.rrect(-220, 0, 440, 40, 20); g.fill('#3A3F48')
    if heat > 0:
        for k in range(4):
            g.flame(x - 150 * s + k * 100 * s, y, .5 * s * S(heat), t + k * .7, a=clamp(heat * 1.5))


def pan(g, x, y, s, t, cook=0.0, food=True, sizzle=0.0, germs=0.0, food_p=1.0):
    """A frying pan seen from above at a slant with a chicken breast; handle to the right. (x, y) = centre."""
    with g.at(x, y, S(s)):
        g.shadow(0, 120, 270, 22, .3)
        g.rrect(230, -20, 200, 40, 20); g.fill('#2E3440')
        g.ellipse(0, 0, 270, 125); g.fill('#3A3F48')
        g.ellipse(0, 0, 245, 106); g.paint(g.rgrad(-60, -40, 260, [(0, '#6B7480'), (1, '#454C57')]))
        if food and food_p > 0:
            breast(g, 0, 0, .9 * S(food_p), cook=cook, t=t)
        if sizzle > 0:
            for k in range(5):
                ph = (t * 1.2 + k * .2) % 1
                g.circle(-150 + k * 70, -10 - 70 * ph, 6 + 6 * ph); g.stroke('#FFFFFF', 3, sizzle * (1 - ph) * .8)
        if germs > 0:
            for k in range(3):
                germ(g, -90 + k * 90, -50 + (k % 2) * 30, 22, t, k, a=germs)
        g.ellipse(0, 0, 270, 125); g.stroke('#222830', 5)


def thermo_probe(g, x, y, s, t, reading=None, a=1.0):
    """A digital probe thermometer; (x, y) = probe tip, body up and to the right."""
    with g.at(x, y, S(s), alpha=a):
        g.ctx.move_to(0, 0); g.ctx.line_to(150, -170); g.stroke('#9AA4AE', 12)
        g.ctx.move_to(0, 0); g.ctx.line_to(150, -170); g.stroke('#E9EDF1', 5)
        with g.at(200, -250, 1, rot=-.15):
            g.shadow(0, 115, 90, 12, .25)
            g.rrect(-95, -110, 190, 220, 40); g.paint(g.vgrad(-110, 110, [(0, '#FF5A4A'), (1, '#C9261A')]))
            g.rrect(-70, -80, 140, 90, 16); g.fill('#E9F7E4')
            if reading:
                g.text(0, -20, reading, 44, INK)
            g.circle(0, 60, 22); g.fill('#FFFFFF', .85)


def dial_thermo(g, x, y, s, level, col=RED):
    with g.at(x, y, S(s)):
        g.rrect(-30, -240, 60, 270, 30); g.fill('#FFFFFF')
        g.rrect(-30, -240, 60, 270, 30); g.stroke(INK, 6)
        g.circle(0, 54, 48); g.fill(col)
        g.circle(0, 54, 48); g.stroke(INK, 6)
        hh = 40 + 190 * clamp(level)
        g.rrect(-14, 30 - hh, 28, hh + 10, 14); g.fill(col)
        for k in range(5):
            g.ctx.move_to(30, -200 + k * 44); g.ctx.line_to(12, -200 + k * 44)
        g.stroke(INK, 4)


def sil_hands(g, x, y, s, t, rub=0.0):
    """Two faceless silhouette hands rubbing together, palms facing; (x, y) = centre."""
    d = 10 * math.sin(t * 9) * rub
    for side in (-1, 1):
        with g.at(x + side * (52 + d * side), y + d * side * .5, S(s), rot=side * .25, sx=side * S(s)):
            g.rrect(-46, -40, 92, 120, 40); g.fill(SIL)
            for k, (dx, h) in enumerate(((-30, 70), (-8, 88), (14, 86), (34, 66))):
                g.rrect(dx - 10, -40 - h, 20, h + 20, 10); g.fill(SIL)
            g.rrect(-30, 70, 60, 110, 22); g.fill('#E07A3A')


def bubbles(g, x, y, t, p, n=10, r=70, seed=3):
    if p <= 0:
        return
    R = random.Random(seed)
    for k in range(n):
        aa = R.uniform(0, 2 * math.pi); rr = R.uniform(.3, 1) * r
        ph = (t * .5 + R.uniform(0, 1)) % 1
        bx, by = x + math.cos(aa) * rr, y + math.sin(aa) * rr * .7 - 40 * ph
        rad = R.uniform(10, 22)
        g.circle(bx, by, rad); g.fill('#FFFFFF', .35 * p)
        g.circle(bx, by, rad); g.stroke('#9CC8E0', 3, .8 * p)
        g.circle(bx - rad * .35, by - rad * .35, rad * .2); g.fill('#FFFFFF', .9 * p)


def spray_bottle(g, x, y, s, t, spray=0.0):
    with g.at(x, y, S(s)):
        g.shadow(0, 6, 70, 10, .25)
        g.rrect(-60, -200, 120, 200, 28); g.paint(g.vgrad(-200, 0, [(0, '#7FD8FF'), (1, '#3E9AD6')]))
        g.rrect(-44, -130, 88, 80, 12); g.fill('#FFFFFF', .9)
        g.text(0, -78, 'CLEAN', 24, BLUE)
        g.rrect(-24, -250, 48, 54, 10); g.fill('#FFFFFF')
        g.poly([(-30, -262), (60, -262), (66, -240), (-30, -236)]); g.fill('#F0F3F6')
        g.rrect(16, -236, 16, 50, 8); g.fill('#FFFFFF')
    if spray > 0:
        for k in range(10):
            ph = (t * 1.4 + k / 10) % 1
            a = -.35 + (k % 5) * .12
            g.circle(x + (66 + 150 * ph) * s, y + (-250 + 180 * ph * math.sin(a)) * s, 5 * s); g.fill(WATER_D, spray * (1 - ph))


def no_sign(g, x, y, r, p):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r); g.stroke(RED, 14)
        g.ctx.move_to(-r * .7, -r * .7); g.ctx.line_to(r * .7, r * .7); g.stroke(RED, 14)


# ------------------------------------------------------------------ shots
SX, SY, SS = 470, 1000, .95
IX, IY = SX + 60 * SS, SY - 12 * SS        # where the tap stream hits the chicken


def s0(g, u, I):          # poster: raw chicken under a running tap, spray of germy droplets, DON'T RINSE!
    sink(g, 450, 1000, 1.0, I.t, run=1, spots=.6)
    splash(g, 510, 988, I.t, 1, spread=1.15, n=18, germs=1)
    stamp(g, 470, 585, "DON'T RINSE!", clamp(.6 + u * 2), rot=-.08, w=520, size=62)
    mascots.draw(g, 'chef', 860, 1090, 120, I.t, 'wow')


def s1(g, u, I):          # raw chicken can carry germs like salmonella and campylobacter
    counter_top(g, 1120)
    p = I.at('raw', .6)
    pack(g, CX, 930, 1.45 * S(lerp(.8, 1, out_back(p))), I.t, germs=I.at('germs', 1.0))
    label(g, 300, 660, 'SALMONELLA', I.at('salmonella', .5), 300, GREEN, size=34)
    label(g, 680, 740, 'CAMPYLOBACTER', I.at('campylobacter', .5), 360, GERM_D, size=34)


def s2(g, u, I):          # and rinsing doesn't kill them
    sink(g, SX, SY, SS, I.t, run=I.at('rinsing', .6))
    for k in range(3):
        germ(g, 410 + k * 75, 1000 - (k % 2) * 28, 22, I.t, k, a=.9)
    n = I.at('kill', .5)
    if n > 0:
        with g.at(470, 608, S(out_back(n))):
            g.card(-190, -55, 380, 110, '#FFFFFF', 28)
            g.text(-30, 16, 'KILLS GERMS', 38, INK)
            g.cross(150, 0, .75, RED)


def s3(g, u, I):          # instead, the water splashes
    sink(g, SX, SY, SS, I.t, run=1)
    sp = I.at('splashes', .5)
    splash(g, IX, IY, I.t, clamp(.25 + sp), spread=lerp(.4, 1.15, sp), n=18, germs=.0)
    label(g, 470, 620, 'SPLASH!', sp, 260, BLUE, size=44)


def s4(g, u, I):          # droplets can carry germs onto your sink and counter
    sink(g, SX, SY, SS, I.t, run=1, spots=I.at('sink', 1.2))
    splash(g, IX, IY, I.t, 1, spread=1.1, n=16, germs=I.at('germs', .6))
    tag(g, 300, 640, 'SINK', I.at('sink', .5), col=BLUE, tcol='#FFFFFF', w=170, size=40)
    tag(g, 680, 640, 'COUNTER', I.at('counter', .5), col=ORANGE, tcol='#FFFFFF', w=230, size=40)


def s5(g, u, I):          # and even your hands, clothes and cooking tools
    icon_card(g, 215, 880, I.at('hands', .5), 'hand', I.t, I.at('hands', 1.0), 'HANDS')
    icon_card(g, 490, 880, I.at('clothes', .5), 'shirt', I.t, I.at('clothes', 1.0), 'CLOTHES')
    icon_card(g, 765, 880, I.at('tools', .5), 'tools', I.t, I.at('tools', 1.0), 'TOOLS')
    splash(g, 490, 1150, I.t, .6, spread=1.3, n=12, germs=0, seed=7, reach=300)


def s6(g, u, I):          # in a USDA study of home cooks
    counter_top(g, 1140)
    p = I.at('usda', .6)
    clipboard(g, 300, 880, .95 * S(lerp(.7, 1, out_back(p))), I.t, p=I.at('study', 1.6))
    for k in range(3):
        q = I.at('home', .5 + k * .2)
        if q > 0:
            cook_silhouette(g, 560 + k * 140, 1140, 400 - (k % 2) * 40, I.t, apron=(RED, '#FFFFFF', ORANGE)[k], a=clamp(q * 2))
    label(g, 700, 600, 'HOME COOKS', I.at('cooks', .5), 300, ORANGE)


def s7(g, u, I):          # sixty percent who rinsed poultry had bacteria in the sink
    c = I.at('sixty', 1.0)
    with g.at(CX, 700, S(out_back(clamp(c * 2)))):
        g.counter(0, 50, 0, 60, c, '{:.0f}%', size=150, col=RED)
    for k in range(10):
        x = 230 + (k % 5) * 130
        y = 920 + (k // 5) * 150
        germy = I.at('bacteria', .5 + k * .08) if k in (0, 1, 3, 5, 6, 8) else 0
        sink_icon(g, x, y, 1.05, I.t, germy=germy, k=k)


def s8(g, u, I):          # even after cleaning, some still did
    w = I.at('cleaning', 1.4)
    sink(g, SX, SY, SS, I.t, run=0, food=False, spots=1, wipe=w, left=I.at('still', .5))
    sponge(g, lerp(180, 760, ease(w)), 1000 + 30 * math.sin(I.t * 8) * (0 < w < 1), 1.0)
    for k in range(3):
        g.sparkle(250 + k * 200, 900 + (k % 2) * 60, 26 * w * (1 - I.at('still', .5) * .6), '#FFFFFF')
    label(g, 470, 620, 'STILL THERE', I.at('still', .5), 300, RED)


def s9(g, u, I):          # from there, germs can reach foods you won't cook, like salad
    counter_top(g, 1130)
    salad_bowl(g, 640, 960, 1.05, I.t)
    tray(g, 230, 1040, .55)
    breast(g, 230, 1036, .52, t=I.t)
    q = I.at('germs', 1.6)
    if q > 0:
        for k in range(3):
            qq = clamp(q * 1.4 - k * .25)
            gx = lerp(260, 560 + k * 70, ease(qq))
            gy = lerp(990, 900 - 60 * math.sin(qq * math.pi) - k * 20, qq) - 80 * math.sin(qq * math.pi)
            germ(g, gx, gy, 20, I.t, k, a=.9 * clamp(qq * 3))
    label(g, 640, 680, "WON'T BE COOKED", I.at('cook', .5), 400, ORANGE, size=34)


def s10(g, u, I):         # so what actually makes chicken safe? heat!
    counter_top(g, 1140)
    h = I.at('heat', .8)
    burner(g, 440, 1100, 1.0, I.t, heat=h)
    pan(g, 420, 1000, .95, I.t, cook=.15 * h, sizzle=h)
    if h <= 0:
        g.qmark(440, 760, 140, RED, a=I.at('safe', .5))
    label(g, 440, 650, 'HEAT', h, 220, RED, size=48)
    mascots.draw(g, 'chef', 850, 1040, 120, I.t, 'wow' if h > 0 else 'think')


def s11(g, u, I):         # cook it to 165 F
    counter_top(g, 1140)
    c = I.at('hundred', 1.8)
    burner(g, 360, 1100, .9, I.t, heat=1)
    pan(g, 340, 1010, .8, I.t, cook=lerp(.2, 1, c), sizzle=1)
    dial_thermo(g, 790, 990, 1.0, lerp(.25, .9, c), mix(ORANGE, RED, c))
    with g.at(700, 690, 1):
        g.counter(0, 40, 40, 165, c, '{:.0f}°F', size=100, col=RED)


def s12(g, u, I):         # check with a food thermometer in the thickest part
    counter_top(g, 1140)
    pan(g, 400, 1000, 1.0, I.t, cook=1, sizzle=.4)
    p = I.at('thermometer', .7)
    if p > 0:
        thermo_probe(g, 330, lerp(870, 975, ease(p)), 1.0, I.t, reading='165°F' if I.at('thickest', .3) > 0 else '...')
    tag(g, 200, 700, 'THICKEST PART', I.at('thickest', .5), col=ORANGE, tcol='#FFFFFF', w=320, size=34)
    if I.at('thickest', .5) > 0:
        g.arrow(220, 750, 310, 930, ORANGE, 8, 24, I.at('thickest', .5))


def s13(g, u, I):         # heat kills the germs that rinsing only spreads around
    counter_top(g, 1140)
    burner(g, 440, 1100, 1.0, I.t, heat=1)
    k = I.at('kills', 1.0)
    pan(g, 420, 1000, .95, I.t, cook=1, sizzle=1, germs=1 - k)
    for j in range(5):
        g.sparkle(250 + j * 85, 920 - (j % 2) * 50, 30 * math.sin(k * math.pi), '#FFC94A')
    n = I.at('heat', .5)
    if n > 0:
        with g.at(800, 700, S(out_back(n))):
            g.circle(0, 0, 80); g.fill(GREEN)
            g.check(0, 4, 1.4, '#FFFFFF')
    label(g, 400, 650, 'GERMS GONE', k, 300, GREEN)


def s14(g, u, I):         # raw chicken is ready to cook, straight from the pack
    counter_top(g, 1140)
    burner(g, 600, 1100, .8, I.t, heat=1)
    m = I.at('straight', 1.2)
    pan(g, 590, 1010, .78, I.t, cook=0, sizzle=clamp(m * 2 - 1), food=m >= .99)
    tray(g, 230, 1000, .55)
    if m < .99:
        bx = lerp(230, 590, ease(m)); by = lerp(996, 1010, m) - 200 * math.sin(m * math.pi)
        breast(g, bx, by, lerp(.52, .7, m), rot=.6 * math.sin(m * math.pi), t=I.t)
    sink_icon(g, 230, 760, 1.3, I.t)
    no_sign(g, 230, 750, 90, I.at('ready', .5))
    label(g, 600, 700, 'READY TO COOK', I.at('ready', .5), 360, GREEN, size=36)


def s15(g, u, I):         # then wash your hands, and clean and sanitize surfaces
    counter_top(g, 1140)
    w = I.at('wash', .6)
    sil_hands(g, 330, 920, 1.0, I.t, rub=w)
    bubbles(g, 330, 880, I.t, w, n=12, r=110)
    stream(g, 330, 700, 790, I.t, w)
    g.rrect(310, 690, 40, 16, 6); g.fill('#AEB8C2')
    s = I.at('clean', .6)
    if s > 0:
        spray_bottle(g, 720, 1140, .95 * S(out_back(s)), I.t, spray=I.at('sanitize', .6))
    label(g, 330, 620, 'WASH HANDS', I.at('hands', .5), 300, BLUE)


def s16(g, u, I):         # did you grow up rinsing chicken? will you stop?
    counter_top(g, 1140)
    sink(g, 270, 930, .62, I.t, run=1)
    burner(g, 640, 1100, .6, I.t, heat=1)
    pan(g, 620, 1040, .55, I.t, cook=.8, sizzle=1)
    label(g, 260, 640, 'RINSE?', I.at('rinsing', .5), 200, BLUE)
    label(g, 640, 640, 'SKIP IT', I.at('stop', .5), 220, GREEN)
    mascots.draw(g, 'chef', 860, 860, 100, I.t, 'think')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16])}
