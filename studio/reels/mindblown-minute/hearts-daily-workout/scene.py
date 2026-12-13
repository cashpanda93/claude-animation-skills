"""Mindblown Minute #3: Your heart's daily workout. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
RED = '#FF4D6D'
RED_D = '#B01E45'
SKIN = '#F2C9A0'


# ------------------------------------------------------------------ helpers
def beat(t, bpm=72):
    """0..1 pulse: a quick double thump each beat."""
    ph = (t * bpm / 60) % 1
    return max(math.exp(-((ph - .05) / .05) ** 2), .6 * math.exp(-((ph - .22) / .05) ** 2))


def heart(g, x, y, s, t=0.0, face='smile', pump=0.0, glow=0.0, vessels=True):
    """Friendly cartoon heart, centre (x, y), roughly 260 wide at s=1."""
    k = 1 + .07 * pump
    with g.at(x, y, s * k):
        if glow:
            g.glow(0, 0, 300, RED, .5 * glow)
        if vessels:
            for dx, col, w in ((-40, '#3D7BFF', 46), (20, RED_D, 52), (70, RED_D, 40)):
                g.ctx.move_to(dx, -60); g.ctx.curve_to(dx, -150, dx + 10, -170, dx + (30 if dx > 0 else -30), -200)
                g.stroke(shade(col, -.2), w + 10)
                g.ctx.move_to(dx, -60); g.ctx.curve_to(dx, -150, dx + 10, -170, dx + (30 if dx > 0 else -30), -200)
                g.stroke(col, w)
        cx = g.ctx
        cx.move_to(0, -70)
        cx.curve_to(-30, -150, -150, -150, -150, -40)
        cx.curve_to(-150, 50, -60, 110, 0, 160)
        cx.curve_to(60, 110, 150, 50, 150, -40)
        cx.curve_to(150, -150, 30, -150, 0, -70)
        cx.close_path()
        g.paint(g.rgrad(-50, -70, 260, [(0, '#FF9AAE'), (.55, RED), (1, '#C21E4A')]), keep=True)
        g.stroke(RED_D, 8)
        g.ellipse(-80, -70, 34, 20); g.fill('#FFFFFF', .45)
        if face:
            closed = face == 'sleep'
            for side in (-1, 1):
                if closed:
                    cx.new_sub_path(); cx.arc(side * 40, -5, 12, .15 * math.pi, .85 * math.pi); g.stroke('#5A0F25', 6)
                else:
                    g.circle(side * 40, -10, 13); g.fill('#3A0A18')
                    g.circle(side * 40 + 4, -14, 4); g.fill('#FFFFFF')
            if face == 'wow':
                g.ellipse(0, 40, 16, 20); g.fill('#5A0F25')
            elif face == 'strong':
                cx.new_sub_path(); cx.arc(0, 26, 26, .1 * math.pi, .9 * math.pi); g.stroke('#5A0F25', 7)
            else:
                cx.new_sub_path(); cx.arc(0, 22, 22, .15 * math.pi, .85 * math.pi); g.stroke('#5A0F25', 6)
            for side in (-1, 1):
                g.ellipse(side * 78, 22, 16, 9); g.fill('#FFC0CB', .55)


def ecg(g, x0, x1, y, t, amp=70, col=Y, w=8, speed=220, a=1.0):
    """Scrolling heartbeat line from x0 to x1."""
    cx = g.ctx
    period = 300
    first = True
    for i in range(0, int(x1 - x0), 4):
        x = x0 + i
        ph = ((x + t * speed) % period) / period
        v = 0
        if .40 < ph < .44:
            v = -(ph - .40) / .04 * .3
        elif .44 < ph < .48:
            v = -.3 + (ph - .44) / .04 * 1.3
        elif .48 < ph < .52:
            v = 1.0 - (ph - .48) / .04 * 1.4
        elif .52 < ph < .56:
            v = -.4 + (ph - .52) / .04 * .4
        elif .66 < ph < .76:
            v = .2 * math.sin((ph - .66) / .1 * math.pi)
        yy = y - v * amp
        (cx.move_to if first else cx.line_to)(x, yy); first = False
    g.glow((x0 + x1) / 2, y, (x1 - x0) * .4, col, .12 * a)
    g.stroke(col, w, a)


def fist(g, x, y, s, col=SKIN):
    with g.at(x, y, s):
        d = shade(col, -.25)
        g.rrect(-110, -40, 200, 190, 60); g.fill(col)
        g.rrect(-110, -40, 200, 190, 60); g.stroke(d, 6)
        for k in range(4):
            g.rrect(-112 + k * 50, -100, 52, 110, 26); g.fill(shade(col, .05 - k * .02))
            g.rrect(-112 + k * 50, -100, 52, 110, 26); g.stroke(d, 5)
        g.ctx.move_to(-100, 40); g.ctx.curve_to(-40, 70, 20, 60, 60, 20); g.stroke(d, 34)
        g.ctx.move_to(-100, 40); g.ctx.curve_to(-40, 70, 20, 60, 60, 20); g.stroke(col, 24)
        g.rrect(-80, 140, 150, 80, 20); g.fill(shade(col, -.1))


def jug(g, x, y, s, fill):
    with g.at(x, y, s):
        g.rrect(-120, -170, 240, 340, 50); g.fill('#E8F4FF', .35)
        with g.clip_rect(-120, -170, 240, 340, 50):
            h = 340 * clamp(fill)
            g.ctx.rectangle(-120, 170 - h, 240, h); g.paint(g.vgrad(170 - h, 170, [(0, '#FF6B86'), (1, '#B01E45')]))
        g.rrect(-120, -170, 240, 340, 50); g.stroke('#FFFFFF', 8, .8)
        g.rrect(-40, -230, 80, 70, 16); g.fill('#E8F4FF', .6)
        g.ctx.new_sub_path(); g.ctx.arc(120, -40, 60, -1.2, 1.2); g.stroke('#FFFFFF', 14, .7)
        g.text(0, 30, 'GAL', 56, '#FFFFFF', a=.9)


def tub(g, x, y, s, fill=1.0):
    with g.at(x, y, s):
        g.rrect(-110, -30, 220, 90, 40); g.fill('#FFFFFF')
        g.rrect(-100, -26, 200, 22, 11); g.fill('#FF6B86', clamp(fill))
        for side in (-1, 1):
            g.circle(side * 80, 70, 14); g.fill('#FFD24A')
        g.rrect(70, -80, 14, 54, 7); g.fill('#C9D4F2')
        g.rrect(50, -84, 40, 14, 7); g.fill('#C9D4F2')


def earth(g, x, y, r, t):
    g.glow(x, y, r * 1.5, '#3DA0FF', .35)
    g.circle(x, y, r)
    g.paint(g.rgrad(x - r * .3, y - r * .4, r * 1.4, [(0, '#7FD3FF'), (.6, '#1E7BD8'), (1, '#0B3A86')]))
    with g.clip_rect(x - r, y - r, 2 * r, 2 * r, r):
        for k, (dx, dy, rx, ry) in enumerate(((-.3, -.3, .35, .2), (.25, -.05, .3, .38), (-.2, .4, .25, .16), (.5, .5, .18, .12))):
            ox = ((dx + t * .03 + 1.5) % 2 - 1) * r
            g.ellipse(x + ox, y + dy * r, rx * r, ry * r); g.fill('#3CC47A', .95)


def vessel_tree(g, x, y, ang, length, depth, p, col, w):
    if depth == 0 or p <= 0:
        return
    q = clamp(p * 7)
    x1, y1 = x + math.cos(ang) * length * q, y + math.sin(ang) * length * q
    g.ctx.move_to(x, y); g.ctx.line_to(x1, y1); g.stroke(col, w)
    if q >= 1:
        for d in (-.45, .45):
            vessel_tree(g, x1, y1, ang + d, length * .72, depth - 1, p - 1 / 7, col, max(2, w * .65))


def person_age(g, x, y, h, age, t):
    """Child, adult or elder by simple cues (colour, cane)."""
    cols = {'kid': '#FF9F43', 'adult': '#4ECDC4', 'old': '#A29BFE'}
    hair = {'kid': '#3B2A20', 'adult': '#3B2A20', 'old': '#E8E8E8'}
    g.person(x, y, h, cols[age], hair=hair[age], t=t)
    if age == 'old':
        g.ctx.move_to(x + h * .25, y); g.ctx.line_to(x + h * .22, y - h * .42); g.stroke('#B07040', h * .025)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: beating heart, pulse line, 100,000 counter, Spark
    ecg(g, 110, 870, 1110, I.t, amp=60)
    heart(g, 590, 820, 1.05, I.t, 'smile', pump=beat(I.t), glow=.6)
    mascots.draw(g, 'spark', 210, 800, 190, I.t, 'wow')
    with g.at(590, 1030 - 0, 1):
        g.pill(0, 0, 320, 84, Y, '100,000', '#0A1A40', 50, glow=Y)


def s1(g, u, I):          # no days off: seven day tiles, heart on each, then night
    for k, d in enumerate('MTWTFSS'):
        x = 160 + k * 112
        p = out_back(prog(u, k * .12, k * .12 + .35))
        with g.at(x, 720, p):
            g.card(-48, -70, 96, 140, '#0A2A6E', 22, border='#2F6BFF')
            g.text(0, -24, d, 36, '#FFFFFF')
            heart(g, 0, 30, .16, I.t + k, None, pump=beat(I.t + k * .1), vessels=False)
    sl = I.at('sleep', .6)
    g.moon(780, 920, 50)
    with g.at(0, 0, 1, alpha=max(.25, sl)):
        g.rrect(240, 1000, 430, 90, 30); g.fill('#3A55B8')
        g.rrect(260, 960, 120, 60, 28); g.fill('#FFFFFF')
        heart(g, 520, 990, .32, I.t, 'sleep', pump=beat(I.t), vessels=False)
        g.rrect(380, 1010, 290, 80, 30); g.fill('#6E8BFF')
    for k in range(3):
        ph = (u * .5 + k / 3) % 1
        g.text(580 + ph * 60, 940 - ph * 120, 'z', 50 + k * 8, '#FFFFFF', a=math.sin(ph * math.pi) * sl)


def s2(g, u, I):          # about the size of your fist
    heart(g, 300, 840, .95, I.t, 'smile', pump=beat(I.t))
    f = I.at('fist', .5)
    with g.at(700, 860, lerp(.6, 1, out_back(f)), alpha=clamp(f * 2)):
        fist(g, 0, 0, 1.05)
    if f > .5:
        g.text(505, 880, '=', 120, Y, outline='#03123A', ow=8)


def s3(g, u, I):          # each beat squeezes blood around the body
    sq = I.at('squeez', .3)
    pump = max(beat(I.t * 1.1), sq * (1 - clamp((I.t - I.word('squeez')) * 2)))
    heart(g, CX, 860, 1.05, I.t, 'strong', pump=pump * 1.4)
    for k in range(8):
        ang = -math.pi / 2 + (k - 3.5) * .42
        ph = (u * .9 + k * .13) % 1
        d = 220 + ph * 200
        g.droplet(CX + math.cos(ang) * d, 860 + math.sin(ang) * d * .8, 18, RED, (1 - ph) * clamp(u * 2))
    for side in (-1, 1):
        g.arrow(CX + side * 200, 1060, CX + side * 330, 1110, Y, 10, 30)


def s4(g, u, I):          # about two thousand gallons a day
    p = I.at('two', 1.6)
    jug(g, 300, 880, 1.0, ease(p))
    g.counter(700, 860, 0, 2000, p, '{:,.0f}', 130, Y, outline='#03123A', ow=10)
    g.text(700, 940, 'gallons', 54, '#FFFFFF')
    heart(g, 700, 1080, .3, I.t, 'smile', pump=beat(I.t), vessels=False)


def s5(g, u, I):          # dozens of bathtubs
    n = int(clamp(u / 1.6) * 24) + 1
    for k in range(min(n, 24)):
        r, c = divmod(k, 6)
        x, y = 175 + c * 128, 650 + r * 130
        p = out_back(clamp((u - k * 1.6 / 24) * 4))
        tub(g, x, y, .5 * p)
    with g.at(CX, 1150, out_back(I.at('dozens', .4))):
        g.pill(0, 0, 360, 80, Y, 'DOZENS!', '#0A1A40', 46)


def s6(g, u, I):          # and it travels far: a winding red road to the horizon
    pts = []
    for k in range(40):
        f = k / 39
        pts.append((CX + math.sin(f * 7 + .5) * 260 * (1 - f * .8), 1160 - f * 560))
    for k in range(39):
        w = lerp(70, 8, k / 39)
        g.ctx.move_to(*pts[k]); g.ctx.line_to(*pts[k + 1]); g.stroke(RED_D, w + 8)
    for k in range(39):
        w = lerp(70, 8, k / 39)
        g.ctx.move_to(*pts[k]); g.ctx.line_to(*pts[k + 1]); g.stroke(RED, w)
    for j in range(5):
        f = (u * .25 + j / 5) % 1
        i = int(f * 39)
        x, y = pts[i]
        g.circle(x, y, lerp(22, 4, f)); g.fill('#FFC0CB')
    g.sun(CX, 590, 40, I.t)


def s7(g, u, I):          # vessels lined up: about 60,000 miles
    p = ease(prog(u, 0, 1.5))
    vessel_tree(g, 330, 1160, -math.pi / 2, 175, 7, p * 1.05, RED, 28)
    vessel_tree(g, 345, 1160, -math.pi / 2 + .12, 160, 7, p * 1.05 - .1, '#3D7BFF', 12)
    q = I.at('sixty', 1.2)
    with g.at(700, 760, out_back(prog(q, 0, .3))):
        g.counter(0, 0, 0, 60000, q, '{:,.0f}', 110, Y, outline='#03123A', ow=10)
        g.text(0, 76, 'miles', 54, '#FFFFFF')
    heart(g, 700, 1020, .45, I.t, 'wow', pump=beat(I.t), vessels=False)


def s8(g, u, I):          # more than twice around the Earth
    earth(g, CX, 860, 220, I.t)
    p = ease(prog(u, .1, 2.0))
    for lap in range(2):
        q = clamp(p * 2 - lap)
        if q <= 0:
            continue
        rx, ry = 300 + lap * 40, 90 + lap * 30
        g.ctx.new_sub_path()
        g.ctx.save(); g.ctx.translate(CX, 860); g.ctx.rotate(-.25 + lap * .5); g.ctx.scale(rx, ry)
        g.ctx.arc(0, 0, 1, math.pi, math.pi + q * math.tau); g.ctx.restore()
        g.stroke(RED, 12)
    with g.at(CX, 1150, out_back(I.at('twice', .4))):
        g.pill(0, 0, 220, 80, Y, '2x+', '#0A1A40', 50)


def s9(g, u, I):          # who tells your heart when to beat?
    heart(g, 600, 860, .95, I.t, 'wow', pump=beat(I.t))
    mascots.draw(g, 'spark', 220, 900, 190, I.t, 'think')
    for k in range(3):
        g.qmark(450 + k * 150, 600 + (k % 2) * 30, 90 + k * 10, Y, a=.5 + .5 * math.sin(I.t * 3 + k))


def s10(g, u, I):         # a tiny cluster of pacemaker cells
    heart(g, CX, 880, 1.25, I.t, None, pump=beat(I.t) * .5)
    p = I.at('cluster', .5)
    nx, ny = CX - 110, 760
    g.glow(nx, ny, 120, Y, .8 * p)
    for k in range(7):
        ang = k * math.tau / 7 + I.t
        g.circle(nx + math.cos(ang) * 22 * p, ny + math.sin(ang) * 22 * p, 12 * p); g.fill('#FFF3A0')
    q = I.at('pacemaker', .4)
    if q > 0:
        g.ctx.move_to(nx - 30, ny - 20); g.ctx.line_to(220, 620); g.stroke(Y, 6, q)
        with g.at(330, 590, out_back(q)):
            g.pill(0, 0, 360, 76, Y, 'PACEMAKER CELLS', '#0A1A40', 34)


def bolt(g, x, y, s, a=1.0):
    g.poly([(x, y - 60 * s), (x - 26 * s, y + 6 * s), (x - 2 * s, y + 6 * s), (x - 14 * s, y + 64 * s), (x + 28 * s, y - 12 * s), (x + 2 * s, y - 12 * s)])
    g.fill(Y, a)


def s11(g, u, I):         # electrical signal starts every beat: a built-in spark
    t0 = I.word('electrical')
    ph = ((I.t - t0) * 1.2) % 1 if I.t > t0 else 0
    heart(g, 560, 880, 1.15, I.t, 'strong', pump=math.exp(-((ph - .55) / .08) ** 2) if I.t > t0 else beat(I.t) * .4, glow=.5 if I.t > t0 else 0)
    if I.t > t0:
        y = lerp(720, 1040, clamp(ph * 1.6))
        bolt(g, 560 - 60 * math.sin(ph * 6), y, 1.0)
        g.glow(560, y, 120, Y, .5)
    mascots.draw(g, 'spark', 200, 820, 170, I.t, 'wow' if I.t > t0 else 'idle')
    bolt(g, 300, 700, .6, .5 + .5 * math.sin(I.t * 8))


def s12(g, u, I):         # add it up over a lifetime: kid, adult, elder
    for k, (x, h, age) in enumerate(((220, 300, 'kid'), (490, 470, 'adult'), (760, 430, 'old'))):
        p = clamp((u - k * .35) * 2.5)
        if p > 0:
            with g.at(0, 0, 1, alpha=p):
                person_age(g, x, 1150, h, age, I.t)
                heart(g, x, 1150 - h * .65, .11 * h / 300, I.t, None, pump=beat(I.t + k * .2), vessels=False)
    g.ctx.move_to(130, 1170); g.ctx.line_to(860, 1170); g.stroke('#FFFFFF', 6, .5)
    g.arrow(700, 1170, 860, 1170, Y, 8, 26)


def s13(g, u, I):         # more than two and a half billion beats
    for k in range(60):
        r, c = divmod(k, 10)
        p = clamp((u - k * .02) * 3)
        heart(g, 150 + c * 76, 640 + r * 90, .14 * out_back(p), I.t + k * .05, None, pump=beat(I.t + k * .05), vessels=False)
    q = I.at('billion', .8)
    with g.at(CX, 1130, out_back(prog(q, 0, .4))):
        g.pill(0, 0, 560, 120, Y, '2.5 BILLION+', '#0A1A40', 74, glow=Y)


def s14(g, u, I):         # a hundred thousand today, still going
    ecg(g, 110, 870, 1100, I.t, amp=70)
    heart(g, CX, 800, 1.1, I.t, 'smile', pump=beat(I.t), glow=.4)
    with g.at(CX, 1000, out_back(I.at('going', .4))):
        g.pill(0, 0, 360, 76, '#5CFF9D', 'STILL GOING', '#06163F', 40)


def s15(g, u, I):         # question: what makes yours race?
    icons = ('coaster', 'ghost', 'shoe')
    for k, (x, lab) in enumerate(((210, 'RIDES'), (490, 'SCARES'), (770, 'RUNNING'))):
        p = out_back(prog(u, .1 + k * .15, .5 + k * .15))
        with g.at(x, 740, p):
            g.card(-125, -150, 250, 300, '#0A2A6E', 36, border='#2F6BFF')
            if icons[k] == 'coaster':
                g.ctx.move_to(-90, 20); g.ctx.curve_to(-50, -120, 0, -120, 20, -20); g.ctx.curve_to(40, 40, 70, 0, 90, -60)
                g.stroke(Y, 10)
                g.rrect(-30, -110, 60, 34, 10); g.fill(RED)
            elif icons[k] == 'ghost':
                g.ctx.move_to(-60, 30); g.ctx.line_to(-60, -40); g.ctx.curve_to(-60, -130, 60, -130, 60, -40); g.ctx.line_to(60, 30)
                for j in range(4):
                    g.ctx.line_to(60 - j * 30 - 15, 10); g.ctx.line_to(60 - (j + 1) * 30, 30)
                g.ctx.close_path(); g.fill('#FFFFFF')
                g.circle(-22, -50, 10); g.circle(22, -50, 10); g.fill('#06163F')
            else:
                g.rrect(-80, -40, 150, 60, 28); g.fill(BLUE)
                g.rrect(-80, 10, 170, 22, 10); g.fill('#FFFFFF')
                for j in range(3):
                    g.ctx.move_to(-110, -50 + j * 26); g.ctx.line_to(-150, -50 + j * 26); g.stroke('#FFFFFF', 6, .6)
            g.text(0, 100, lab, 38, '#FFFFFF')
    heart(g, CX - 10, 1090, .38, I.t, 'wow', pump=beat(I.t * 1.8), vessels=False)
    mascots.draw(g, 'spark', CX + 170, 1110, 130, I.t, 'think')


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15))}
