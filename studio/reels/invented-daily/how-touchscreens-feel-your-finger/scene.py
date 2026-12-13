"""Invented Daily #7: How a touchscreen feels your finger. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

OR = '#FF8A1F'
CY = '#3DE8FF'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SKIN = '#3A5878'      # faceless silhouette tone for hands
SIL = '#1E3046'
DARK = '#0B1320'
SAUS = '#C8643A'
GLOVE = '#7A4FB8'

# phone geometry at scale 1, centred on (0, 0)
PW, PH = 380, 640
COLS, ROWS = 6, 9


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def grid_pts():
    xs = [-PW / 2 + 40 + i * (PW - 80) / (COLS - 1) for i in range(COLS)]
    ys = [-PH / 2 + 70 + j * (PH - 140) / (ROWS - 1) for j in range(ROWS)]
    return xs, ys


def phone(g, x, y, s, t, grid=1.0, touches=(), scan=None, field=0.0, glass=1.0, wall=None):
    """Phone front view centred at (x, y). touches: list of (lx, ly, strength) in phone-local coords."""
    xs, ys = grid_pts()
    with sat(g, x, y, s):
        g.shadow(0, PH / 2 + 10, PW * .5, 22, .4)
        g.rrect(-PW / 2 - 18, -PH / 2 - 18, PW + 36, PH + 36, 56)
        g.paint(g.lgrad(-PW / 2, 0, PW / 2, 0, [(0, '#3A4654'), (.5, '#6B7885'), (1, '#2E3A46')]))
        g.rrect(-PW / 2, -PH / 2, PW, PH, 42)
        g.paint(g.lgrad(0, -PH / 2, 0, PH / 2, [(0, '#12233A'), (1, '#0A1626')]))
        if wall:
            with g.clip_rect(-PW / 2, -PH / 2, PW, PH, 42):
                wall(g)
        if grid > 0:
            for j, yy in enumerate(ys):
                hot = scan is not None and j == scan
                g.ctx.move_to(-PW / 2 + 16, yy); g.ctx.line_to(PW / 2 - 16, yy)
                g.stroke(OR if hot else CY, 6 if hot else 4, grid * (.95 if hot else .5))
            for xx in xs:
                g.ctx.move_to(xx, -PH / 2 + 30); g.ctx.line_to(xx, PH / 2 - 30)
                g.stroke(OR, 4, grid * .45)
            for j, yy in enumerate(ys):
                for xx in xs:
                    d = 1.0
                    for (tx, ty, st) in touches:
                        dist = math.hypot(xx - tx, yy - ty)
                        d = min(d, 1 - st * clamp(1 - dist / 95))
                    r = 7 + 3 * field * math.sin(t * 4 + xx * .03 + yy * .02)
                    if field > 0:
                        g.glow(xx, yy, 26, CY, .35 * field * d)
                    g.circle(xx, yy, r); g.fill(mix(RED, '#E8FBFF', d), grid * lerp(.4, 1, d))
        # glass sheen
        g.ctx.new_path()
        g.poly([(-PW / 2 + 30, -PH / 2), (-PW / 2 + 150, -PH / 2), (-PW / 2 + 10, PH / 2 - 160), (-PW / 2, PH / 2 - 260)])
        g.fill('#FFFFFF', .05 * glass)
        g.rrect(-50, -PH / 2 - 6, 100, 18, 9); g.fill('#05090F')


def fingertip(g, x, y, s=1.0, rot=0.0, col=SKIN, a=1.0):
    """A faceless finger seen from above coming down from the lower right; tip at (x, y)."""
    with g.at(x, y, s, rot=rot, alpha=a):
        g.rrect(-46, -40, 92, 360, 46)
        g.paint(g.lgrad(-46, 0, 46, 0, [(0, shade(col, -.15)), (.5, shade(col, .15)), (1, shade(col, -.2))]), keep=True)
        g.stroke(CY, 3, .45)
        g.rrect(-30, -28, 60, 66, 26); g.fill(shade(col, .28), .6)
        g.ctx.move_to(-30, 120); g.ctx.line_to(30, 120); g.stroke(shade(col, -.3), 4, .6)


def glove(g, x, y, s=1.0, rot=0.0, a=1.0):
    with g.at(x, y, s, rot=rot, alpha=a):
        g.rrect(-54, -46, 108, 330, 54)
        g.paint(g.lgrad(-54, 0, 54, 0, [(0, shade(GLOVE, -.2)), (.5, shade(GLOVE, .15)), (1, shade(GLOVE, -.25))]), keep=True)
        g.stroke('#B48CF0', 3, .5)
        for k in range(4):
            g.ctx.move_to(-40, 40 + k * 50); g.ctx.line_to(40, 40 + k * 50)
        g.stroke(shade(GLOVE, -.35), 4, .6)
        g.rrect(-62, 250, 124, 60, 18); g.fill(shade(GLOVE, -.15))


def sausage(g, x, y, s=1.0, rot=0.0, a=1.0):
    """Snack sausage with its tip at (x, y), body extending downwards."""
    with g.at(x, y, s, rot=rot, alpha=a):
        g.rrect(-36, -36, 72, 330, 36)
        g.paint(g.lgrad(-36, 0, 36, 0, [(0, shade(SAUS, -.25)), (.4, shade(SAUS, .25)), (1, shade(SAUS, -.3))]), keep=True)
        g.stroke(shade(SAUS, -.45), 3, .7)
        g.ctx.move_to(-14, 10); g.ctx.line_to(-14, 250); g.stroke('#FFFFFF', 6, .25)
        g.rrect(-40, 290, 80, 24, 8); g.fill('#E04040')


def ripple(g, x, y, t, col=CY, a=1.0):
    for k in range(3):
        ph = (t * 1.2 + k / 3) % 1
        g.ctx.new_path(); g.ctx.arc(x, y, 20 + ph * 90, 0, math.tau); g.stroke(col, 5, a * (1 - ph))


def bolt(g, x, y, s, col=GOLD, a=1.0):
    with sat(g, x, y, s):
        g.poly([(10, -60), (-30, 8), (-4, 8), (-14, 60), (30, -10), (4, -10)]); g.fill(col, a)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: phone grid, a sausage tapping, a glove crossed out
    tx, ty = 70, 130
    tap = .5 + .5 * math.sin(I.t * 3)
    g.glow(420, 850, 360, CY, .12)
    phone(g, 420, 860, .95, I.t, touches=[(tx, ty, .9)], field=.6)
    ripple(g, 420 + tx * .95, 860 + ty * .95, I.t, OR)
    sausage(g, 420 + tx * .95 + 8 * tap, 860 + ty * .95 + 10 * tap, .95, rot=-.55)
    glove(g, 790, 700, .55, rot=.5, a=.9)
    g.cross(790, 700, 1.5, RED)
    gizmo(g, 830, 1060, 150, I.t, 'wow', look=(-1, -.2))


def s1(g, u, I):          # not pressure: electricity
    phone(g, 490, 870, .85, I.t, grid=ease(prog(u, 1.0, 1.8)), field=.4)
    pp = out_back(prog(u, .1, .6))
    with sat(g, 230, 640, pp):
        g.rrect(-60, -40, 120, 90, 16); g.fill('#8E9AA6')
        g.rrect(-26, -64, 52, 30, 12); g.fill('#6B7885')
        g.text(0, 22, 'KG', 34, DARK)
    if pp > .5:
        g.cross(230, 640, 1.5, RED)
    pe = I.at('electricity', .5)
    with sat(g, 760, 640, out_back(pe)):
        g.circle(0, 0, 66); g.fill(DARK, .7)
        bolt(g, 0, 0, 1.0)
        g.glow(0, 0, 110, GOLD, .4)


def s2(g, u, I):          # a grid of see-through wires: layers fly in
    p = ease(prog(u, .1, 1.6))
    with sat(g, 490, 860, .85):
        g.rrect(-PW / 2 - 18, -PH / 2 - 18, PW + 36, PH + 36, 56); g.fill('#3A4654')
        g.rrect(-PW / 2, -PH / 2, PW, PH, 42); g.fill('#0A1626')
        xs, ys = grid_pts()
        off = (1 - p) * 520
        for yy in ys:
            g.ctx.move_to(-PW / 2 + 16 - off, yy); g.ctx.line_to(PW / 2 - 16 - off, yy)
        g.stroke(CY, 6, .9)
        for xx in xs:
            g.ctx.move_to(xx + off, -PH / 2 + 30); g.ctx.line_to(xx + off, PH / 2 - 30)
        g.stroke(OR, 6, .9)
    with sat(g, 230, 1150, out_back(I.at('rows', .45))):
        g.pill(0, 0, 160, 56, CY, 'ROWS', DARK, 30)
    with sat(g, 750, 1150, out_back(I.at('columns', .45))):
        g.pill(0, 0, 200, 56, OR, 'COLUMNS', DARK, 30)
    pg = ease(prog(u, .1, .7)) * (1 - ease(prog(u, 1.6, 2.2)))
    if pg > 0:
        g.rrect(490 - 175, 860 - 290, 350, 580, 40); g.fill('#BFE3F5', .25 * pg)


def s3(g, u, I):          # every crossing makes a tiny field (zoom on a few crossings)
    z = ease(prog(u, 0, 1.0))
    with g.clip_rect(130, 560, 720, 620, 40):
        with g.at(lerp(490, 490, z), lerp(860, 860, z), lerp(.85, 2.2, z)):
            phone(g, 0, 0, 1, I.t, field=ease(prog(u, .6, 1.4)))
    pf = I.at('field', .45)
    with sat(g, 490, 1150, out_back(pf)):
        g.pill(0, 0, 300, 58, CY, 'ELECTRIC FIELDS', DARK, 28)


def s4(g, u, I):          # a fingertip weakens the field
    p = ease(prog(u, .2, 1.6))
    tx, ty = 40, 40
    phone(g, 470, 860, .85, I.t, touches=[(tx, ty, p)], field=.6)
    fx, fy = 470 + tx * .85, 860 + ty * .85
    fingertip(g, lerp(fx + 260, fx, p), lerp(fy + 260, fy, p), .9, rot=-.75, a=.95)
    if p > .9:
        g.ctx.new_path(); g.ctx.arc(fx, fy, 70 + 6 * math.sin(I.t * 6), 0, math.tau); g.stroke(RED, 5, .8)
    with sat(g, 250, 640, out_back(I.at('conducts', .45))):
        g.pill(0, 0, 300, 58, GOLD, 'BODY CONDUCTS', DARK, 28)


def s5(g, u, I):          # a chip pulses the rows one at a time
    row = int((I.t * 10) % ROWS)
    phone(g, 420, 860, .85, I.t, scan=row, field=.2)
    # chip
    g.rrect(730, 780, 150, 150, 16); g.fill('#1A2C40', keep=True); g.stroke(CY, 4, .7)
    for k in range(5):
        for side in (-1, 1):
            g.rrect(805 + side * 88 - 6, 795 + k * 28, 12, 10, 3); g.fill('#8E9AA6')
    g.text(805, 870, 'CHIP', 32, CY)
    xs, ys = grid_pts()
    ry = 860 + ys[row] * .85
    g.ctx.move_to(730, 855); g.ctx.line_to(600, ry); g.stroke(OR, 5, .8, dash=[10, 8])
    with sat(g, 805, 1000, out_back(I.at('again', .45))):
        g.pill(0, 0, 200, 56, OR, 'NONSTOP', DARK, 28)


def s6(g, u, I):          # wherever the signal drops, that's your finger
    tx, ty = -60, -40
    phone(g, 330, 860, .8, I.t, touches=[(tx, ty, 1.0)], field=.3)
    # signal bars for one row
    pd = I.at('drops', .6)
    g.rrect(560, 680, 330, 300, 20); g.fill('#1A2C40', keep=True); g.stroke('#3A5878', 4)
    for k in range(6):
        drop = pd * (1 if k == 1 else (.35 if k in (0, 2) else 0))
        h = 210 * (1 - .75 * drop)
        g.rrect(585 + k * 50, 950 - h, 34, h, 6); g.fill(RED if drop > .5 else CY)
    g.text(725, 1030, 'SIGNAL', 32, '#FFFFFF')
    if pd > 0:
        fx, fy = 330 + tx * .8, 860 + ty * .8
        ripple(g, fx, fy, I.t, RED, pd)
        with sat(g, fx, fy - 120, out_back(pd)):
            g.pill(0, 0, 220, 56, RED, 'FINGER!', '#FFFFFF', 30)


def s7(g, u, I):          # two fingers, two dips: pinch and zoom
    spread = ease(prog(u, 1.0, 2.4))
    d = lerp(50, 120, spread)
    def wall(g_):
        sc = lerp(1, 1.7, spread)
        with g_.at(0, 0, sc):
            g_.circle(0, -40, 90); g_.fill(GOLD, .5)
            g_.poly([(-150, 160), (-40, 0), (40, 90), (90, 30), (170, 160)]); g_.fill('#2F7D5A', .6)
    phone(g, 490, 860, .85, I.t, touches=[(-d, -d, 1), (d, d, 1)], field=.3, wall=wall)
    fingertip(g, 490 - d * .85, 860 - d * .85, .8, rot=2.4, a=.95)
    fingertip(g, 490 + d * .85, 860 + d * .85, .8, rot=-.75, a=.95)
    with sat(g, 490, 600, out_back(I.at('pinch', .45))):
        g.pill(0, 0, 260, 58, CY, 'PINCH + ZOOM', DARK, 28)


def s8(g, u, I):          # gloves are insulators
    p = ease(prog(u, .2, 1.4))
    tx, ty = 40, 40
    phone(g, 470, 860, .85, I.t, touches=[], field=.6)
    fx, fy = 470 + tx * .85, 860 + ty * .85
    glove(g, lerp(fx + 260, fx, p), lerp(fy + 260, fy, p), .85, rot=-.75)
    pi = I.at('insulators', .45)
    with sat(g, 250, 640, out_back(pi)):
        g.pill(0, 0, 260, 58, '#B48CF0', 'INSULATOR', DARK, 30)
    pb = ease(prog(u, 1.6, 2.2))
    if pb > 0:
        with sat(g, 800, 660, out_back(pb)):
            g.circle(0, 0, 54); g.fill(DARK, .8)
            g.cross(0, 0, 1.3, RED)


def s9(g, u, I):          # a sausage conducts like a finger
    p = ease(prog(u, .1, 1.0))
    tx, ty = 40, 40
    phone(g, 470, 860, .85, I.t, touches=[(tx, ty, p)], field=.6)
    fx, fy = 470 + tx * .85, 860 + ty * .85
    sausage(g, lerp(fx + 260, fx, p), lerp(fy + 260, fy, p), .9, rot=-.75)
    if p > .9:
        ripple(g, fx, fy, I.t, OR)
    pc = ease(prog(u, 1.2, 1.8))
    with sat(g, 800, 660, out_back(pc)):
        g.circle(0, 0, 54); g.fill(GREEN)
        g.check(0, 4, 1.1, DARK)


def s10(g, u, I):         # cold 2010 winter, South Korea
    for k in range(14):
        ph = (I.t * .12 + k / 14) % 1
        x = 150 + (k * 97) % 700 + 30 * math.sin(I.t + k)
        y = 560 + ph * 620
        g.circle(x, y, 6 + (k % 3) * 3); g.fill('#FFFFFF', .7 * math.sin(ph * math.pi))
    phone(g, 430, 880, .7, I.t, touches=[(30, 60, 1)], field=.3)
    fx, fy = 430 + 30 * .7, 880 + 60 * .7
    tap = .5 + .5 * math.sin(I.t * 4)
    sausage(g, fx + 6 * tap, fy + 6 * tap, .8, rot=-.7)
    glove(g, fx + 210, fy + 170, .6, rot=-.75)
    with sat(g, 760, 640, out_back(I.at('2010', .45))):
        g.pill(0, 0, 180, 62, OR, '2010', DARK, 36)
    with sat(g, 300, 640, out_back(I.at('koreans', .45))):
        g.pill(0, 0, 270, 58, CY, 'SOUTH KOREA', DARK, 28)


def s11(g, u, I):         # 1965: the first finger touchscreen
    # retro console with a round-cornered CRT
    g.rrect(170, 700, 560, 420, 30); g.fill('#4A5A4A', keep=True); g.stroke('#6E806E', 5)
    g.rrect(220, 740, 460, 300, 60); g.fill('#0E1A10')
    g.glow(450, 890, 220, GREEN, .25)
    for k in range(5):
        ang = I.t * 1.5 + k * 1.2
        g.circle(450 + math.cos(ang) * (40 + k * 28), 890 + math.sin(ang) * (30 + k * 18), 7); g.fill(GREEN, .8)
    g.ctx.new_path(); g.ctx.arc(450, 890, 120, 0, math.tau); g.stroke(GREEN, 3, .4)
    g.ctx.move_to(450, 890); g.ctx.line_to(450 + math.cos(I.t * 2) * 140, 890 + math.sin(I.t * 2) * 110); g.stroke(GREEN, 3, .6)
    p = ease(prog(u, .4, 1.4))
    fingertip(g, lerp(700, 520, p), lerp(1100, 930, p), .8, rot=-.75)
    if p > .9:
        ripple(g, 520, 930, I.t, GREEN)
    with sat(g, 760, 640, out_back(ease(prog(u, 1.6, 2.2)))):
        g.pill(0, 0, 180, 62, OR, '1965', DARK, 36)
    with sat(g, 340, 640, out_back(ease(prog(u, .9, 1.4)))):
        g.pill(0, 0, 300, 58, CY, 'UK ENGINEER', DARK, 28)


def card(g, x, y, kind, t, p):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-105, -130, 210, 250, '#1A2C40', 34, border='#3A5878')
        if kind == 'finger':
            fingertip(g, 0, -60, .5, rot=0)
        elif kind == 'sausage':
            sausage(g, 0, -80, .5, rot=0)
        else:
            g.qmark(0, 0, 150, OR, a=.7 + .3 * math.sin(t * 4))


def s12(g, u, I):         # weirdest thing you've used to tap a screen?
    for k, (x, kind) in enumerate(((215, 'finger'), (490, 'sausage'), (765, 'what'))):
        card(g, x, 760, kind, I.t, out_back(prog(u, .1 + k * .2, .55 + k * .2)))
    gizmo(g, 490, 1050, 200, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12}
