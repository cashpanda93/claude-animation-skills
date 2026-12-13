"""Mindblown Minute #6: Why you can't tickle yourself. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
RED = '#FF4D6D'
PINK = '#FF9EBB'
PINK_D = '#C2457A'
SKIN = '#F2C9A0'
SKIN_D = '#C9946A'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


# ------------------------------------------------------------------ helpers
def brain(g, x, y, s, t=0.0, face='smile', glow=0.0, col=PINK):
    """Front-view cartoon brain with a face."""
    with sat(g, x, y, s):
        if glow:
            g.glow(0, 0, 260, Y, .5 * glow)
        for side in (-1, 1):
            g.ellipse(side * 78, 0, 112, 130)
            g.paint(g.rgrad(side * 60 - 30, -50, 190, [(0, shade(col, .35)), (.6, col), (1, shade(col, -.2))]))
            g.ellipse(side * 78, 0, 112, 130); g.stroke(PINK_D, 7)
            for k in range(4):
                yy = -80 + k * 48
                g.ctx.move_to(side * 20, yy)
                g.ctx.curve_to(side * 60, yy - 26, side * 100, yy + 26, side * 150, yy - 6)
                g.stroke(PINK_D, 5, .7)
        g.ctx.move_to(0, -120); g.ctx.line_to(0, 110); g.stroke(PINK_D, 6)
        if face:
            for side in (-1, 1):
                if face in ('meh', 'sleep'):
                    g.ctx.move_to(side * 50 - 16, 20); g.ctx.line_to(side * 50 + 16, 20); g.stroke('#4A1030', 7)
                elif face == 'laugh':
                    g.ctx.new_sub_path(); g.ctx.arc(side * 50, 26, 16, 1.1 * math.pi, 1.9 * math.pi); g.stroke('#4A1030', 7)
                else:
                    g.circle(side * 50, 16, 16); g.fill('#FFFFFF')
                    g.circle(side * 50 + 3, 18, 9); g.fill('#2A0A1A')
            if face == 'laugh':
                g.ctx.move_to(-40, 60); g.ctx.curve_to(-30, 110, 30, 110, 40, 60); g.ctx.close_path(); g.fill('#7A1030')
            elif face == 'meh':
                g.ctx.move_to(-30, 74); g.ctx.line_to(30, 70); g.stroke('#4A1030', 7)
            elif face == 'wow':
                g.ellipse(0, 76, 16, 20); g.fill('#7A1030')
            else:
                g.ctx.new_sub_path(); g.ctx.arc(0, 56, 26, .15 * math.pi, .85 * math.pi); g.stroke('#4A1030', 7)
            for side in (-1, 1):
                g.ellipse(side * 96, 54, 18, 10); g.fill('#FF6B86', .55)


def brain_side(g, x, y, s, cereb=0.0, act=0.0, t=0.0):
    """Side-view brain facing right: cerebrum, cerebellum at the back, stem."""
    with sat(g, x, y, s):
        g.rrect(-30, 80, 50, 120, 22); g.fill(shade(PINK, -.15))
        g.ellipse(-110, 95, 90, 62)
        g.paint(g.rgrad(-120, 80, 110, [(0, shade(PINK, .2)), (1, shade(PINK, -.2))]))
        for k in range(5):
            g.ctx.move_to(-190, 70 + k * 14); g.ctx.line_to(-30, 66 + k * 16)
        g.stroke(PINK_D, 3, .6)
        if cereb > 0:
            g.glow(-110, 95, 170, Y, .7 * cereb)
            g.ellipse(-110, 95, 90, 62); g.stroke(Y, 8, cereb)
        g.ellipse(0, -20, 220, 150)
        g.paint(g.rgrad(-40, -80, 260, [(0, shade(PINK, .35)), (.7, PINK), (1, shade(PINK, -.2))]))
        g.ellipse(0, -20, 220, 150); g.stroke(PINK_D, 7)
        for k in range(5):
            yy = -120 + k * 48
            g.ctx.move_to(-190, yy + 20)
            g.ctx.curve_to(-100, yy - 20, -20, yy + 40, 60, yy)
            g.ctx.curve_to(110, yy - 20, 160, yy + 30, 200, yy + 5)
            g.stroke(PINK_D, 5, .6)
        if act > 0:
            g.glow(40, -110, 130 * act + 1, '#FF9A3C', .85 * act)
            g.ellipse(40, -110, 70, 40); g.fill('#FFB25E', .7 * act)


def palm(g, x, y, s, rot=0.0, col=SKIN):
    """Open hand, palm towards us, fingers up."""
    with sat(g, x, y, s, rot=rot):
        d = shade(col, -.25)
        for k, (fx, fl) in enumerate(((-66, 150), (-22, 175), (22, 168), (64, 140))):
            g.rrect(fx - 20, -fl - 40, 40, fl + 40, 20); g.fill(col)
            g.rrect(fx - 20, -fl - 40, 40, fl + 40, 20); g.stroke(d, 4)
        with sat(g, -95, 10, 1, rot=-.7):
            g.rrect(-20, -110, 40, 120, 20); g.fill(col)
            g.rrect(-20, -110, 40, 120, 20); g.stroke(d, 4)
        g.rrect(-92, -60, 184, 170, 60); g.fill(col)
        g.rrect(-92, -60, 184, 170, 60); g.stroke(d, 4)
        g.ctx.move_to(-60, 0); g.ctx.curve_to(-20, 30, 20, 20, 60, -10); g.stroke(d, 3, .6)
        g.rrect(-70, 100, 140, 120, 30); g.fill(shade(col, -.06))


def pointer(g, x, y, s, rot=0.0, col=SKIN):
    """Hand with the index finger pointing up; tip at (x, y)."""
    with sat(g, x, y, s, rot=rot):
        d = shade(col, -.25)
        g.rrect(-20, 0, 40, 150, 20); g.fill(col)
        g.rrect(-20, 0, 40, 150, 20); g.stroke(d, 4)
        g.rrect(-70, 120, 150, 130, 50); g.fill(col)
        g.rrect(-70, 120, 150, 130, 50); g.stroke(d, 4)
        for k in range(3):
            g.rrect(28 + 0 * k, 130 + k * 34, 52, 34, 16); g.fill(shade(col, -.04))
        g.rrect(-50, 240, 110, 110, 26); g.fill(shade(col, -.06))


def feather(g, x, y, s, rot=0.0):
    with sat(g, x, y, s, rot=rot):
        g.ctx.move_to(0, 0)
        g.ctx.curve_to(60, -40, 90, -160, 20, -300)
        g.ctx.curve_to(-60, -200, -50, -60, 0, 0)
        g.ctx.close_path()
        g.paint(g.lgrad(-40, 0, 80, 0, [(0, '#FFFFFF'), (1, '#BFD8FF')]))
        g.ctx.move_to(0, 40); g.ctx.curve_to(10, -80, 30, -180, 20, -290); g.stroke('#8AA8E0', 5)
        for k in range(8):
            yy = -40 - k * 30
            g.ctx.move_to(12 + k * .5, yy); g.ctx.line_to(50, yy - 30); g.stroke('#D6E6FF', 3)
            g.ctx.move_to(10, yy); g.ctx.line_to(-30, yy - 26); g.stroke('#D6E6FF', 3)


def meter(g, x, y, v, label=None):
    """Horizontal tickle meter, v 0..1."""
    w, h = 520, 56
    g.rrect(x - w / 2, y - h / 2, w, h, h / 2); g.fill('#03123A')
    g.rrect(x - w / 2 + 6, y - h / 2 + 6, (w - 12) * clamp(v) + 1, h - 12, (h - 12) / 2)
    g.paint(g.lgrad(x - w / 2, 0, x + w / 2, 0, [(0, GREEN), (.5, Y), (1, RED)]))
    g.rrect(x - w / 2, y - h / 2, w, h, h / 2); g.stroke('#FFFFFF', 5, .8)
    if label:
        g.text(x - w / 2, y - 50, label, 40, '#FFFFFF', align='l')


def stopwatch(g, x, y, r, p):
    g.rrect(x - 22, y - r - 46, 44, 34, 10); g.fill('#C9D4F2')
    g.circle(x, y, r + 12); g.fill('#C9D4F2')
    g.blob(x, y, r, '#FFFFFF')
    g.ctx.move_to(x, y); g.ctx.arc(x, y, r * .86, -math.pi / 2, -math.pi / 2 + math.tau * clamp(p)); g.ctx.close_path()
    g.fill(Y, .8)
    ang = -math.pi / 2 + math.tau * p
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * r * .8, y + math.sin(ang) * r * .8); g.stroke('#06163F', 10)
    g.circle(x, y, 12); g.fill('#06163F')


def robot(g, x, y, s, t=0.0, reach=0.0):
    """Friendly lab robot with an arm ending in a soft foam tip; tip moves with reach."""
    with sat(g, x, y, s):
        g.rrect(-110, -40, 220, 200, 40); g.fill('#C9D4F2')
        g.rrect(-110, -40, 220, 200, 40); g.stroke('#6B7385', 6)
        g.rrect(-80, -170, 160, 120, 36); g.fill('#E3E8F0')
        g.rrect(-80, -170, 160, 120, 36); g.stroke('#6B7385', 6)
        for side in (-1, 1):
            g.circle(side * 36, -115, 20); g.fill('#06163F')
            g.circle(side * 36, -115, 9); g.fill(BLUE)
        g.ctx.move_to(0, -170); g.ctx.line_to(0, -210); g.stroke('#6B7385', 6)
        g.circle(0, -216, 12); g.fill(RED if math.sin(t * 6) > 0 else '#FF9AAE')
        g.rrect(-50, 30, 100, 50, 14); g.fill('#2F6BFF')
        ex, ey = -110, 20
        jx, jy = ex - 120, ey - 40 - 30 * reach
        tx, ty = jx - 110 - 60 * reach, jy + 30
        g.ctx.move_to(ex, ey); g.ctx.line_to(jx, jy); g.ctx.line_to(tx, ty); g.stroke('#6B7385', 30)
        g.circle(jx, jy, 22); g.fill('#8A93A6')
        g.blob(tx - 10, ty, 30, Y)
    return (x + (-110 - 120 - 110 - 60 * reach - 10) * s, y + (20 - 40 - 30 * reach + 30) * s)


def waves(g, x0, x1, y, t, shift=0.0, col=BLUE, col2=Y, amp=40):
    for k, (c, sh) in enumerate(((col, 0.0), (col2, shift))):
        first = True
        for i in range(0, int(x1 - x0), 6):
            xx = x0 + i
            yy = y + k * 0 + amp * math.sin((xx - sh * 300) / 55 + t * 3)
            (g.ctx.move_to if first else g.ctx.line_to)(xx, yy); first = False
        g.stroke(c, 10 if k == 0 else 6, .9)


def haha(g, x, y, t, a=1.0, n=3):
    for k in range(n):
        ph = (t * .8 + k / n) % 1
        g.text(x + (k - 1) * 170 + 20 * math.sin(ph * 6), y - ph * 120, 'HA', 64 + k * 6, Y, outline='#03123A', ow=8, a=a * math.sin(ph * math.pi))


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a finger tries to tickle its own palm; the brain says no
    palm(g, 360, 1010, 1.2, rot=-.08)
    pointer(g, 560 + 14 * math.sin(I.t * 6), 820, 1.0, rot=-.7)
    brain(g, 700, 640, .85, I.t, 'meh')
    with sat(g, 870, 540, 1.1):
        g.circle(0, 0, 48); g.fill(RED); g.cross(0, 0, 1.0, '#FFFFFF')
    mascots.draw(g, 'spark', 200, 680, 210, I.t, 'wow')


def s1(g, u, I):          # your brain saw it coming
    brain(g, CX, 780, .95, I.t, 'smile', glow=I.at('coming', .5))
    p = ease(prog(u, .1, 1.2))
    g.ctx.move_to(220, 1120); g.ctx.curve_to(260, 980, 400, 1000, lerp(300, 720, p), lerp(1120, 1060, p))
    g.stroke(Y, 8, .9, dash=[22, 16])
    pointer(g, lerp(300, 720, p), lerp(1120, 1060, p), .7, rot=1.2)


def s2(g, u, I):          # every move, the brain predicts the feeling
    brain(g, 300, 740, .7, I.t, 'smile')
    q = out_back(I.at('predicts', .5))
    with sat(g, 680, 680, q):
        g.circle(-170, 110, 18); g.fill('#FFFFFF'); g.circle(-120, 80, 28); g.fill('#FFFFFF')
        g.ellipse(0, 0, 180, 120); g.fill('#FFFFFF')
        palm(g, -30, 60, .3)
        pointer(g, 40, -10, .25, rot=-.6)
    sw = math.sin(I.t * 3) * 30
    palm(g, 420, 1150, .6, rot=-.1)
    pointer(g, 560 + sw, 1060, .5, rot=-.6)


def s3(g, u, I):          # the cerebellum, at the back, makes the forecast
    c = I.at('cerebellum', .6)
    brain_side(g, 470, 850, 1.05, cereb=c, t=I.t)
    if c > 0:
        g.ctx.move_to(330, 950); g.ctx.line_to(250, 1110); g.stroke(Y, 6, c)
        with sat(g, 250, 1140, out_back(c)):
            g.pill(0, 0, 300, 70, Y, 'CEREBELLUM', '#0A1A40', 36)
    f = I.at('forecast', .5)
    with sat(g, 760, 620, out_back(f)):
        g.sun(-20, 0, 36, I.t)
        g.cloud(30, 20, .6, '#FFFFFF')


def s4(g, u, I):          # forecast matches touch: the feeling is turned down
    for k, (x, lab) in enumerate(((270, 'PREDICTED'), (710, 'FELT'))):
        with sat(g, x, 720, out_back(prog(u, k * .2, k * .2 + .4))):
            g.card(-170, -120, 340, 240, '#0A2A6E', 36, border='#2F6BFF')
            g.text(0, -70, lab, 38, '#FFFFFF')
            palm(g, -20, 90, .22)
            pointer(g, 50, 20, .2, rot=-.6)
    m = I.at('matches', .4)
    if m > 0:
        g.text(490, 750, '=', 120, GREEN, outline='#03123A', ow=8, a=m)
    d = I.at('down', 1.0)
    meter(g, CX, 1040, lerp(.85, .15, ease(d)), 'TICKLE')
    if d > 0:
        g.arrow(820, 960, 820, 1080, Y, 12, 34, a=d)


def s5(g, u, I):          # your own fingers feel boring
    palm(g, 380, 1080, .9, rot=-.05)
    pointer(g, 540 + 20 * math.sin(I.t * 7), 900, .8, rot=-.6)
    brain(g, 740, 680, .5, I.t, 'meh')
    for k in range(3):
        ph = (u * .5 + k / 3) % 1
        g.text(840 + ph * 40, 620 - ph * 100, 'z', 46 + k * 8, '#FFFFFF', a=math.sin(ph * math.pi))
    with sat(g, 740, 1080, out_back(I.at('boring', .4))):
        g.pill(0, 0, 220, 72, '#8A93A6', 'MEH', '#FFFFFF', 42)


def s6(g, u, I):          # someone else tickles: no forecast
    palm(g, 360, 1080, .9, rot=-.05)
    fx = lerp(980, 560, ease(prog(u, .1, 1.0)))
    feather(g, fx + 20 * math.sin(I.t * 8), 940, .9, rot=-.9)
    brain(g, 720, 660, .5, I.t, 'wow')
    nf = I.at('forecast', .4)
    with sat(g, 520, 610, out_back(nf)):
        g.ellipse(0, 0, 120, 80); g.fill('#FFFFFF')
        g.text(0, 30, '?', 90, '#2F6BFF')


def s7(g, u, I):          # the surprise hits at full strength
    brain(g, CX, 780, .9, I.t, 'laugh', glow=I.at('full', .4))
    haha(g, CX, 700, I.t, a=I.at('surprise', .4))
    meter(g, CX, 1100, ease(prog(u, 0, 1.2)) * .98, 'TICKLE')


def s8(g, u, I):          # scientists in London tested it with a robot
    robot(g, 620, 960, 1.1, I.t, reach=.3 + .3 * math.sin(I.t * 2))
    with sat(g, 300, 640, out_back(I.at('london', .4))):
        g.pill(0, 0, 250, 76, Y, 'LONDON', '#0A1A40', 42)


def s9(g, u, I):          # people moved a handle; the robot tickled their palm
    r = .5 + .5 * math.sin(I.t * 2.4)
    tip = robot(g, 780, 980, .85, I.t, reach=r)
    palm(g, 260, 1100, .7, rot=.25)
    with sat(g, 420, 780, 1):
        g.rrect(-90, 40, 180, 50, 16); g.fill('#8A93A6')
        g.ctx.move_to(0, 40); g.ctx.line_to(30 * math.sin(I.t * 2.4), -60); g.stroke('#6B7385', 18)
        g.circle(30 * math.sin(I.t * 2.4), -70, 26); g.fill(RED)
    with sat(g, 260, 640, out_back(I.at('handle', .4))):
        g.pill(0, 0, 230, 70, '#FFFFFF', 'HANDLE', '#06163F', 38)


def s10(g, u, I):         # perfectly in sync, it barely tickled
    waves(g, 150, 830, 760, I.t, shift=0)
    g.text(CX, 640, 'IN SYNC', 56, BLUE)
    meter(g, CX, 1060, .18, 'TICKLE')
    with sat(g, 780, 960, out_back(I.at('barely', .4))):
        g.pill(0, 0, 200, 68, '#8A93A6', 'MEH', '#FFFFFF', 38)


def s11(g, u, I):         # add a delay of a fifth of a second
    d = I.at('delay', .8)
    waves(g, 150, 830, 820, I.t, shift=.35 * d)
    stopwatch(g, 300, 650, 90, .2 * ease(prog(u, .2, 1.6)) * 5 / 5)
    with sat(g, 640, 650, out_back(I.at('fifth', .4))):
        g.pill(0, 0, 300, 90, Y, '0.2 sec', '#0A1A40', 52, glow=Y)
    meter(g, CX, 1080, .18 + .1 * d, 'TICKLE')


def s12(g, u, I):         # and it felt more ticklish
    v = lerp(.28, .9, ease(prog(u, .1, 1.2)))
    meter(g, CX, 1080, v, 'TICKLE')
    brain(g, CX, 780, .75, I.t, 'laugh')
    haha(g, CX, 640, I.t, a=I.at('ticklish', .4))


def s13(g, u, I):         # brain scans: own touch gets a weaker response
    for k, (x, lab, act) in enumerate(((270, 'SELF', .25), (710, 'OTHER', 1.0))):
        with sat(g, x, 820, out_back(prog(u, k * .25, k * .25 + .4))):
            g.card(-200, -230, 400, 420, '#03123A', 40, border='#2F6BFF')
            brain_side(g, 10, -20, .7, act=act * (.75 + .25 * math.sin(I.t * 4)))
            g.text(0, 170, lab, 48, Y if k else '#FFFFFF')
    w = I.at('weaker', .4)
    if w > 0:
        with sat(g, 270, 1120, out_back(w)):
            g.pill(0, 0, 230, 66, '#8A93A6', 'WEAKER', '#FFFFFF', 36)


def s14(g, u, I):         # the brain is one step ahead of your fingers
    g.ctx.move_to(130, 1080); g.ctx.line_to(860, 1080); g.stroke('#FFFFFF', 6, .5)
    for k in range(6):
        g.ctx.move_to(170 + k * 130, 1080); g.ctx.line_to(170 + k * 130, 1100); g.stroke('#FFFFFF', 4, .5)
    bx = lerp(520, 640, ease(prog(u, 0, 2.5)))
    brain(g, bx, 900 + 10 * math.sin(I.t * 6), .75, I.t, 'smile')
    pointer(g, bx - 225, 990 + 10 * math.sin(I.t * 6 + 1), .6, rot=1.45)
    with sat(g, bx, 660, out_back(I.at('ahead', .4))):
        g.pill(0, 0, 300, 72, Y, 'ONE STEP AHEAD', '#0A1A40', 32)


def s15(g, u, I):         # question: where are you most ticklish?
    for k, (x, lab) in enumerate(((210, 'FEET'), (490, 'SIDES'), (770, 'NECK'))):
        p = out_back(prog(u, .1 + k * .15, .5 + k * .15))
        with sat(g, x, 760, p):
            g.card(-125, -150, 250, 300, '#0A2A6E', 36, border='#2F6BFF')
            if k == 0:
                g.ellipse(0, -20, 50, 90); g.fill(SKIN)
                for j in range(5):
                    g.circle(-34 + j * 17, -110 + abs(j - 1) * 5, 12 - j); g.fill(SKIN)
            elif k == 1:
                g.rrect(-60, -110, 120, 170, 50); g.fill('#5C8DFF')
                for side in (-1, 1):
                    g.arrow(side * 110, -30, side * 68, -30, Y, 8, 22)
            else:
                g.blob(0, -70, 46, SKIN)
                g.rrect(-24, -30, 48, 60, 12); g.fill(SKIN)
                feather(g, 70, 40, .25, rot=-.4)
            g.text(0, 100, lab, 40, '#FFFFFF')
    mascots.draw(g, 'spark', CX, 1100, 170, I.t, 'think')


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15))}
