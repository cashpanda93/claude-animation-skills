"""Little Big Facts #16: sleepy koalas (gum leaves give little energy). Sunny Australian bush. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
PINK = '#FF7FA8'
WHITE = '#FFFFFF'
GREY = '#9CA6B2'
GREY_L = '#B4BDC8'
EDGE = '#5D6776'
FLUFF = '#F5F3EF'
NOSE = '#34303C'
BARK = '#E9E3D8'
BARK_P = '#CFC6B6'
BARK_B = '#BAC7CC'
BARK_E = '#8E8474'
LEAF = '#78A98C'
LEAF_D = '#5B8C72'
SLEEP = '#2C3E7A'
WATER = '#5CC8FF'
TAU = math.pi * 2


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40, tcol=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, tcol, size)


# ------------------------------------------------------------------ settings
def bush(g, t, top='#8FD3FF', bot='#E9F7FF', ground=1110, night=False, far=True):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, top), (1, bot)]))
    if night:
        R = random.Random(3)
        for i in range(40):
            x, y = R.uniform(-100, 1100), R.uniform(-100, 900)
            tw = .5 + .5 * math.sin(t * 2 + i)
            g.circle(x, y, R.uniform(2, 4.5)); g.fill('#FFFFFF', .4 + .5 * tw)
    else:
        for k in range(3):
            g.cloud((150 + k * 360 + t * 10) % 1240 - 120, 590 + (k % 2) * 70, .7, '#FFFFFF', .85)
    hill1 = '#3E5C7E' if night else '#B9DDB0'
    hill2 = '#33506E' if night else '#9DCB8E'
    g.ctx.move_to(-200, ground - 60)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 110 - 40 * math.sin(x * .005 + 1))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path(); g.fill(hill1)
    if far:
        for k, x in enumerate((60, 250, 720, 900)):
            gy = ground - 70
            h = 260 + 50 * (k % 2)
            g.ctx.move_to(x - 7, gy); g.ctx.line_to(x - 4, gy - h); g.ctx.line_to(x + 4, gy - h); g.ctx.line_to(x + 7, gy)
            g.ctx.close_path(); g.fill('#5E7690' if night else '#DCE6E2')
            for dx, dy, r in ((-40, -h, 50), (30, -h - 20, 56), (0, -h - 60, 48), (60, -h + 20, 36), (-70, -h + 30, 32)):
                g.circle(x + dx, gy + dy, r)
            g.fill('#4A6A86' if night else '#9EC6A6', .9)
    g.ctx.move_to(-200, ground - 30)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 45 - 18 * math.sin(x * .009 + 3))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path(); g.fill(hill2)
    g.ctx.rectangle(-200, ground, 1480, 1200)
    g.paint(g.vgrad(ground, 1600, [(0, '#2E4A63' if night else '#9CCB6E'), (1, '#203648' if night else '#6FA851')]))
    R = random.Random(7)
    for i in range(30):
        x, y = R.uniform(0, 960), R.uniform(ground + 15, 1500)
        g.ctx.move_to(x, y); g.ctx.line_to(x - 7, y - 18); g.ctx.move_to(x, y); g.ctx.line_to(x + 6, y - 20)
        g.stroke('#24384A' if night else '#5E9443', 3, .6)


def leaf(g, x, y, L, ang, col=LEAF):
    """A long, slightly curved gum leaf from its stalk at (x, y)."""
    with g.at(x, y, 1, rot=ang):
        g.ctx.move_to(0, 0)
        g.ctx.curve_to(L * .3, -L * .2, L * .7, -L * .17, L, 0)
        g.ctx.curve_to(L * .7, L * .02, L * .3, L * .07, 0, 0)
        g.fill(col)
        g.ctx.move_to(4, -1); g.ctx.curve_to(L * .35, -L * .08, L * .7, -L * .07, L * .95, 0); g.stroke('#FFFFFF', 2, .35)


def clump(g, x, y, s, t, seed=0, n=9, ang=0.0, night=False):
    """A twig with a spray of hanging gum leaves; twig base at (x, y)."""
    R = random.Random(seed)
    sway = .05 * math.sin(t * 1.3 + seed)
    with g.at(x, y, s, rot=ang + sway):
        g.ctx.move_to(0, 0); g.ctx.curve_to(40, -20, 90, -24, 140, -10); g.stroke('#8A6A4A', 7)
        for i in range(n):
            px = 20 + i * 120 / n
            py = -14 + 4 * math.sin(i)
            a = R.uniform(.6, 2.4) + .08 * math.sin(t * 1.7 + i + seed)
            col = (LEAF, LEAF_D, '#8DBA9A')[i % 3]
            if night:
                col = mix(col, '#22355A', .45)
            leaf(g, px, py, R.uniform(70, 110), a, col)


def trunk_path(g, x, y0, y1, w0, w1):
    g.poly([(x - w0 / 2, y0), (x + w0 / 2, y0), (x + w1 / 2, y1), (x - w1 / 2, y1)])


def bark(g, x, y0, y1, w, seed=1):
    """Patchy gum-tree bark marks inside the current clip."""
    R = random.Random(seed)
    for i in range(10):
        px = x + R.uniform(-w / 2, w / 2)
        py = R.uniform(min(y0, y1), max(y0, y1))
        g.ellipse(px, py, R.uniform(10, 26), R.uniform(24, 60)); g.fill((BARK_P, BARK_B)[i % 2], .7)


def fork_tree(g, x, fy, s, t, seed=2, night=False, leaves=True):
    """A pale gum tree whose trunk splits into a V at (x, fy)."""
    def parts():
        trunk_path(g, x, fy - 10 * s, 2300, 150 * s, 200 * s)
        yield
        g.poly([(x - 75 * s, fy), (x + 10 * s, fy - 20 * s), (x - 240 * s, fy - 560 * s), (x - 300 * s, fy - 540 * s)])
        yield
        g.poly([(x + 75 * s, fy), (x - 10 * s, fy - 20 * s), (x + 250 * s, fy - 600 * s), (x + 310 * s, fy - 570 * s)])
        yield
    col = mix(BARK, '#3A4E70', .5) if night else BARK
    edge = mix(BARK_E, '#1A2440', .4) if night else BARK_E
    for _ in parts():
        g.fill(edge, keep=True); g.stroke(edge, 10)
    for _ in parts():
        g.fill(col, keep=True)
        g.ctx.save(); g.ctx.clip()
        bark(g, x, fy - 600 * s, 1500, 600 * s, seed)
        if night:
            g.ctx.rectangle(-200, -200, 1480, 2400); g.fill('#22355A', .35)
        g.ctx.restore()
    if leaves:
        clump(g, x - 270 * s, fy - 545 * s, s * 1.1, t, seed + 1, ang=-2.6, night=night)
        clump(g, x - 250 * s, fy - 470 * s, s, t, seed + 2, ang=-3.4, night=night)
        clump(g, x + 280 * s, fy - 580 * s, s * 1.1, t, seed + 3, ang=-.5, night=night)
        clump(g, x + 250 * s, fy - 500 * s, s, t, seed + 4, ang=.2, night=night)


# ------------------------------------------------------------------ the koala
def koala(g, x, y, s, t, pose='sleep', seed=0.0, blink_seed=0.0, a=1.0, tilt=0.0, look=0.0, front=None,
          chew=0.0, night=False):
    """Front-facing koala sitting with its seat at (x, y); about 350 wide and 470 tall at s=1.
    pose: sleep (eyes shut, arms folded), awake, eat (paw raised to the mouth), hug (arms and legs wrap
    a trunk drawn by front())."""
    asleep = pose == 'sleep'
    br = 1 + (.025 * math.sin(t * 1.6 + seed) if asleep else 0)
    sway = (.04 * math.sin(t * .8 + seed)) if asleep else .03 * math.sin(t * 1.2 + seed)
    grey = mix(GREY, '#3A4E70', .25) if night else GREY
    with g.at(x, y, s, alpha=a):
        # body
        with g.at(0, 0, 1, sy=br):
            g.ellipse(0, -150, 125, 150); g.fill(EDGE, keep=True); g.stroke(EDGE, 10)
            g.ellipse(0, -150, 125, 150); g.fill(grey)
            g.ellipse(-30, -230, 60, 40); g.fill('#FFFFFF', .12)
            g.ellipse(0, -125, 72, 102); g.fill(FLUFF)
        if front:
            front()
        # feet
        for side in (-1, 1):
            fx = side * (110 if pose == 'hug' else 82)
            g.ellipse(fx, -28, 50, 32); g.fill(EDGE, keep=True); g.stroke(EDGE, 8)
            g.ellipse(fx, -28, 50, 32); g.fill(grey)
            for k in range(3):
                cx_ = fx - side * 30 + side * k * 18
                g.ctx.move_to(cx_, -10); g.ctx.line_to(cx_ + side * 2, 4); g.stroke(NOSE, 5)
        # arms
        if asleep:
            for side in (-1, 1):
                with g.at(side * 52, -180 * br, 1, rot=side * 1.05):
                    g.ellipse(0, 0, 32, 78); g.fill(EDGE, keep=True); g.stroke(EDGE, 8)
                    g.ellipse(0, 0, 32, 78); g.fill(grey)
        elif pose == 'hug':
            for side in (-1, 1):
                with g.at(side * 125, -245, 1, rot=side * .96):
                    g.ellipse(0, 50, 34, 80); g.fill(EDGE, keep=True); g.stroke(EDGE, 8)
                    g.ellipse(0, 50, 34, 80); g.fill(grey)
                    for k in range(3):
                        g.ctx.move_to(-16 + k * 16, 114); g.ctx.line_to(-14 + k * 16, 130); g.stroke(NOSE, 5)
        else:
            for side in (-1, 1):
                if pose == 'eat' and side == 1:
                    continue
                with g.at(side * 98, -165, 1, rot=side * .35):
                    g.ellipse(0, 40, 32, 78); g.fill(EDGE, keep=True); g.stroke(EDGE, 8)
                    g.ellipse(0, 40, 32, 78); g.fill(grey)
                    for k in range(3):
                        g.ctx.move_to(-14 + k * 14, 108); g.ctx.line_to(-12 + k * 14, 122); g.stroke(NOSE, 5)
        # head
        with g.at(0, -330 * br + (20 if pose == 'hug' else 0), 1, rot=tilt + sway):
            for side in (-1, 1):
                ex = side * 112
                g.circle(ex, -66, 64); g.fill(EDGE, keep=True); g.stroke(EDGE, 8)
                g.circle(ex, -66, 64); g.fill(grey)
                g.ellipse(ex - side * 6, -60, 42, 46); g.fill(FLUFF)
                for k in range(6):
                    ang = -math.pi / 2 + side * (.3 + k * .32)
                    r0 = 60
                    g.ctx.move_to(ex + math.cos(ang) * r0, -66 + math.sin(ang) * r0)
                    g.ctx.line_to(ex + math.cos(ang) * (r0 + 14), -66 + math.sin(ang) * (r0 + 14))
                    g.stroke(FLUFF, 7)
            g.ellipse(0, 0, 128, 110); g.fill(EDGE, keep=True); g.stroke(EDGE, 10)
            g.ellipse(0, 0, 128, 110); g.fill(grey)
            g.ellipse(-20, -62, 70, 26); g.fill('#FFFFFF', .14)
            # eyes
            blink = (t * .7 + blink_seed) % 3.9 < .13
            for side in (-1, 1):
                ex = side * 56
                if asleep or blink:
                    g.ctx.new_sub_path(); g.ctx.arc(ex, -24, 14, .15 * math.pi, .85 * math.pi); g.stroke(NOSE, 6)
                else:
                    g.circle(ex + look * 5, -20, 14); g.fill(NOSE)
                    g.circle(ex + look * 5 - 4, -25, 5); g.fill('#FFFFFF')
            # cheeks
            for side in (-1, 1):
                g.ellipse(side * 84, 26, 18, 11); g.fill(PINK, .5)
            # nose
            g.ellipse(0, 20, 36, 48); g.fill(NOSE)
            g.ellipse(-12, 0, 9, 16); g.fill('#FFFFFF', .28)
            # mouth
            mo = .5 + .5 * math.sin(t * 9) if chew > 0 else 0
            g.ctx.new_sub_path(); g.ctx.arc(0, 72, 14 + 3 * mo, .15 * math.pi, .85 * math.pi); g.stroke(NOSE, 5)
        if pose == 'eat':
            # a gum leaf held at the mouth, then the paw that holds it
            leaf(g, 0, -262, 135, .2 + .05 * math.sin(t * 9) * chew, mix(LEAF, '#22355A', .2) if night else LEAF)
            with g.at(115, -140, 1, rot=2.67):
                g.ellipse(0, 40, 32, 78); g.fill(EDGE, keep=True); g.stroke(EDGE, 8)
                g.ellipse(0, 40, 32, 78); g.fill(grey)


def zzz(g, x, y, t, s=1.0, a=1.0):
    """Three floating Z's that rise and fade, then loop."""
    for k in range(3):
        f = (t * .45 + k / 3) % 1
        al = a * math.sin(math.pi * f)
        if al <= .02:
            continue
        g.text(x + (50 * f + 10 * math.sin(t * 2 + k)) * s, y - 150 * f * s, 'Z', (34 + 26 * f) * s, '#FFFFFF',
               a=al, outline=NAVY, ow=8 * s)


def day_clock(g, x, y, r, frac, t, glow=0.0):
    """A 24-hour badge: the navy slice is sleep, the yellow slice is awake."""
    if glow > 0:
        g.glow(x, y, r * 1.8, '#FFFFFF', .5 * glow)
    g.circle(x, y, r + 14); g.fill('#FFFFFF')
    g.circle(x, y, r); g.fill('#FFE9A8')
    a0 = -math.pi / 2
    g.ctx.move_to(x, y); g.ctx.arc(x, y, r, a0, a0 + frac * TAU); g.ctx.close_path(); g.fill(SLEEP)
    am = a0 + frac * TAU * .5
    g.moon(x + math.cos(am) * r * .55, y + math.sin(am) * r * .55, r * .2, '#FFF6CC')
    aw = a0 + frac * TAU + (1 - frac) * TAU * .5
    g.sun(x + math.cos(aw) * r * .66, y + math.sin(aw) * r * .66, r * .11, t, '#FFB020')
    for k in range(24):
        ang = k / 24 * TAU
        r1 = r - (14 if k % 6 == 0 else 8)
        g.ctx.move_to(x + math.cos(ang) * r1, y + math.sin(ang) * r1)
        g.ctx.line_to(x + math.cos(ang) * r, y + math.sin(ang) * r)
        g.stroke('#FFFFFF', 3, .6)
    g.circle(x, y, r); g.stroke(NAVY, 8)


def battery(g, x, y, w, h, level, col):
    g.rrect(x - w / 2, y - h / 2, w, h, 22); g.fill('#FFFFFF', keep=True); g.stroke(NAVY, 10)
    g.rrect(x + w / 2 + 2, y - h * .2, 22, h * .4, 8); g.fill(NAVY)
    if level > 0:
        g.rrect(x - w / 2 + 14, y - h / 2 + 14, (w - 28) * level, h - 28, 12); g.fill(col)


def gear(g, x, y, r, n, rot, col):
    with g.at(x, y, 1, rot=rot):
        pts = []
        for i in range(n * 4):
            ang = i / (n * 4) * TAU
            rr = r if (i % 4) in (0, 1) else r * .78
            pts.append((math.cos(ang) * rr, math.sin(ang) * rr))
        g.poly(pts); g.fill(col)
        g.circle(0, 0, r * .3); g.fill('#FFFFFF')


def thought(g, x, y, r, p, draw):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r); g.fill('#FFFFFF')
        g.circle(0, 0, r); g.stroke(NAVY, 6, .15)
        draw(r)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a koala asleep in a gum-tree fork, Zzz, a mostly-sleep day clock
    bush(g, I.t)
    fork_tree(g, 440, 1080, 1.0, I.t)
    koala(g, 440, 1080, .95, I.t, 'sleep', blink_seed=.5)
    g.ctx.move_to(330, 1080); g.ctx.curve_to(400, 1100, 480, 1100, 560, 1070); g.stroke(BARK_E, 40)
    g.ctx.move_to(330, 1080); g.ctx.curve_to(400, 1100, 480, 1100, 560, 1070); g.stroke(BARK, 26)
    zzz(g, 600, 660, I.t + 1.2, 1.3)
    k = I.at('twenty', .8, line=0) if I.line == 0 else 1
    glow = math.sin(math.pi * k)
    day_clock(g, 790, 930, 100, 20 / 24, I.t, glow)
    g.pill(790, 1090, 220, 66, YELLOW, '20 HOURS', NAVY, 34)
    mascots.draw(g, 'pip', 140, 1100, 190, I.t, 'wave')


def s1(g, u, I):          # Pip tiptoes up to a sleeping koala
    bush(g, I.t)
    fork_tree(g, 700, 900, .62, I.t, seed=5)
    koala(g, 700, 900, .6, I.t, 'sleep', seed=1)
    zzz(g, 800, 640, I.t, .9)
    px = lerp(140, 330, ease(u))
    for k in range(4):
        fx = 120 + k * 55
        if fx < px - 60:
            g.ellipse(fx, 1150 + (k % 2) * 16, 14, 8); g.fill('#5E9443', .7)
    mascots.draw(g, 'pip', px, 1060 - 18 * abs(math.sin(I.t * 5)), 260, I.t, 'idle')
    sh = I.at('shh', .5)
    if sh > 0:
        with g.at(330, 640, S(out_back(sh))):
            g.pill(0, 0, 200, 90, '#FFFFFF', 'SHH!', NAVY, 48)
    label(g, 330, 1190, 'TIPTOE', I.at('tiptoe', .5), 220, YELLOW, 40)


def s2(g, u, I):          # koalas live in gum trees (eucalyptus)
    bush(g, I.t, far=False)
    for k, (x, fy, s) in enumerate(((150, 980, .5), (820, 960, .55))):
        fork_tree(g, x, fy, s, I.t, seed=10 + k)
    fork_tree(g, CX, 1020, .8, I.t, seed=4)
    koala(g, CX, 1020, .62, I.t, 'awake', blink_seed=1.1, look=math.sin(I.t * 1.2))
    label(g, CX, 600, 'GUM TREES', I.at('gum', .5), 300, YELLOW, 42)
    label(g, CX, 1190, 'EUCALYPTUS', I.at('eucalyptus', .5), 340, '#FFFFFF', 40)


def s3(g, u, I):          # face close-up: sniffing leaves to pick the tastiest
    bush(g, I.t, far=False)
    trunk_path(g, 160, -200, 2300, 150, 170); g.fill(BARK_E, keep=True); g.stroke(BARK_E, 10)
    trunk_path(g, 160, -200, 2300, 150, 170); g.fill(BARK)
    koala(g, 440, 1300, 1.25, I.t, 'awake', blink_seed=2.0, look=1, tilt=.06)
    sn = I.at('sniff', .6)
    # a twig of leaves held near the nose
    with g.at(640, 890, 1.3):
        g.ctx.move_to(200, 40); g.ctx.curve_to(120, 30, 60, 10, 0, 0); g.stroke('#8A6A4A', 8)
        for i, (px, a) in enumerate(((20, 2.2), (60, 1.5), (100, 2.6), (150, 1.2))):
            leaf(g, px, 6 + i * 4, 110, a + .05 * math.sin(I.t * 2 + i), (LEAF, LEAF_D)[i % 2])
    if sn > 0:
        for k in range(3):
            f = (I.t * .8 + k / 3) % 1
            g.ctx.new_sub_path()
            for q in range(12):
                qq = q / 11
                xx = lerp(650, 500, qq * f)
                yy = 900 - 30 * k + 14 * math.sin(qq * 10 + I.t * 4)
                g.ctx.line_to(xx, yy)
            g.stroke('#FFFFFF', 6, .8 * sn * math.sin(math.pi * f))
    ta = I.at('tastiest', .6)
    if ta > 0:
        with g.at(800, 760, S(out_back(ta))):
            g.circle(0, 0, 50); g.fill(MINT)
            g.check(0, 0, 1.1, '#FFFFFF')
        for k in range(4):
            g.sparkle(740 + 70 * math.cos(k * 1.6 + I.t), 900 + 60 * math.sin(k * 1.6 + I.t), 16 * ta, YELLOW)
    label(g, 440, 600, 'SNIFF SNIFF', sn, 300, YELLOW, 42)


def s4(g, u, I):          # gum leaves give very little energy
    bush(g, I.t)
    fork_tree(g, 230, 1130, .55, I.t, seed=6, leaves=False)
    koala(g, 230, 1130, .55, I.t, 'eat', chew=1, blink_seed=.3)
    lp = I.at('leaves', .6)
    if lp > 0:
        with g.at(620, 680, S(out_back(lp))):
            g.circle(0, 0, 90); g.fill('#FFFFFF')
            leaf(g, -60, 30, 130, -.5, LEAF)
    lv = lerp(.6, .14, I.at('little', 1.0))
    ep = I.at('energy', .6)
    bp = max(lp, ep)
    if bp > 0:
        g.arrow(620, 790, 620, 860, NAVY, 10, 26, a=bp)
        with g.at(640, 960, S(out_back(bp))):
            low = lv < .25
            blink = .5 + .5 * math.sin(I.t * 8) if low else 1
            battery(g, 0, 0, 280, 140, lv, mix('#FF6B6B', '#69DB7C', clamp((lv - .14) / .46)))
            if low:
                g.text(0, 22, '!', 64, '#FF6B6B', a=1 - blink * .6)
    label(g, 640, 1120, 'LOW ENERGY', ep, 300, YELLOW, 40)


def s5(g, u, I):          # tummies work hard to digest: a window on a busy tummy
    bush(g, I.t, far=False)
    koala(g, CX, 1190, .95, I.t, 'awake', blink_seed=.8, chew=1)
    wp = I.at('tummies', .6)
    if wp > 0:
        with g.at(CX, 1065, S(out_back(wp))):
            g.circle(0, 0, 118); g.fill('#FFFFFF')
            g.ctx.save(); g.circle(0, 0, 106); g.ctx.clip()
            g.ctx.rectangle(-110, -110, 220, 220); g.fill('#FFE3C4')
            hw = I.at('hard', 1.0)
            sp = 1 + 3 * hw
            gear(g, -34, 10, 46, 8, I.t * sp, '#FFB74D')
            gear(g, 44, -30, 32, 6, -I.t * sp * 1.4 + .3, '#FF8A65')
            for k in range(4):
                a = I.t * sp * .8 + k * TAU / 4
                leaf(g, 50 * math.cos(a), 40 + 40 * math.sin(a), 40, a + 1, LEAF)
            g.ctx.restore()
            g.circle(0, 0, 112); g.stroke(NAVY, 10)
    hw = I.at('hard', .6)
    if hw > 0:
        for side in (-1, 1):
            g.droplet(CX + side * 150, 790 + 10 * math.sin(I.t * 3 + side), 18 * S(out_back(hw)), WATER)
    label(g, CX, 600, 'HARD WORK!', hw, 290, YELLOW, 42)


def s6(g, u, I):          # rest a lot, like a phone saving battery
    bush(g, I.t)
    fork_tree(g, 280, 1100, .7, I.t, seed=8)
    koala(g, 280, 1100, .68, I.t, 'sleep', seed=2)
    zzz(g, 380, 760, I.t, 1.0)
    pp = I.at('phone', .6)
    if pp > 0:
        with g.at(740, 880, S(out_back(pp))):
            g.rrect(-120, -210, 240, 420, 40); g.fill(NAVY)
            g.rrect(-104, -180, 208, 360, 24); g.paint(g.vgrad(-180, 180, [(0, '#2C3E7A'), (1, '#1B2752')]))
            g.moon(0, -60, 50, '#FFF6CC')
            sv = I.at('saving', 1.2)
            battery(g, -6, 80, 130, 64, lerp(.3, .55, sv), '#69DB7C' if sv > 0 else YELLOW)
            g.circle(0, 160, 10); g.fill('#FFFFFF', .35)
    bt = I.at('battery', .5)
    if bt > 0:
        for k in range(6):
            a = k * TAU / 6 + I.t
            g.sparkle(740 + math.cos(a) * 170, 960 + math.sin(a) * 60, 14 * bt, YELLOW)
    label(g, 300, 600, 'REST A LOT', I.at('rest', .5), 280, YELLOW, 40)
    label(g, 740, 1190, 'SAVE ENERGY', bt, 300, '#FFFFFF', 38)


def s7(g, u, I):          # snooze tucked into a cosy fork in the branches
    bush(g, I.t, top='#B8C8FF', bot='#FFE6D2')
    fork_tree(g, CX, 1130, 1.05, I.t, seed=12)
    koala(g, CX, 1130, 1.0, I.t, 'sleep', seed=3)
    g.ctx.move_to(360, 1130); g.ctx.curve_to(440, 1155, 540, 1155, 625, 1120); g.stroke(BARK_E, 44)
    g.ctx.move_to(360, 1130); g.ctx.curve_to(440, 1155, 540, 1155, 625, 1120); g.stroke(BARK, 30)
    zzz(g, 650, 700, I.t, 1.2)
    fp = I.at('fork', .6)
    if fp > 0:
        g.arrow(180, 980, 330, 1080, '#FFFFFF', 12, 32, a=fp)
        g.ctx.new_sub_path(); g.ctx.arc(CX, 1110, 220, math.pi * .1, math.pi * .9)
        g.stroke(YELLOW, 10, .9 * fp, dash=[20, 16])
    label(g, 200, 930, 'COSY FORK', fp, 280, YELLOW, 38)


def s8(g, u, I):          # hot day: hugging the cool tree trunk
    bush(g, I.t, top='#FFC98A', bot='#FFF1C9', far=False)
    g.sun(800, 640, 70, I.t, '#FFB020')
    for k in range(3):
        x = 640 + k * 90
        g.ctx.new_sub_path()
        for q in range(14):
            g.ctx.line_to(x + 10 * math.sin(q * .9 + I.t * 4 + k), 760 + q * 16)
        g.stroke('#FF8A3D', 5, .5)
    cool = I.at('cool', .8)

    def trunk():
        trunk_path(g, 0, -1600, 1400, 170, 190); g.fill(BARK_E, keep=True); g.stroke(BARK_E, 10)
        trunk_path(g, 0, -1600, 1400, 170, 190); g.fill(BARK, keep=True)
        g.ctx.save(); g.ctx.clip()
        bark(g, 0, -1200, 400, 170, 9)
        g.ctx.rectangle(-120, -1600, 240, 3000); g.fill('#7FD3FF', .45 * cool)
        g.ctx.restore()
    koala(g, CX, 1120, .9, I.t, 'hug', front=trunk, tilt=.22, blink_seed=1.5)
    if cool > 0:
        for k in range(5):
            f = (I.t * .6 + k / 5) % 1
            g.sparkle(CX - 70 + 35 * k, 1150 - 500 * f, 14 * cool * math.sin(math.pi * f), '#FFFFFF')
    hg = I.at('hug', .5)
    if hg > 0:
        with g.at(CX + 170, 690, S(out_back(hg))):
            g.ctx.move_to(0, 20); g.ctx.curve_to(-32, -6, -18, -36, 0, -16); g.ctx.curve_to(18, -36, 32, -6, 0, 20)
            g.fill(PINK)
    label(g, 230, 640, 'TREE HUG!', hg, 260, YELLOW, 40)
    label(g, CX, 1190, 'COOL TRUNK', cool, 290, '#FFFFFF', 38)


def s9(g, u, I):          # they hardly drink: most water comes from the leaves
    bush(g, I.t)
    fork_tree(g, 250, 1140, .62, I.t, seed=14, leaves=False)
    koala(g, 250, 1140, .62, I.t, 'eat', chew=1, blink_seed=.6)
    wp = I.at('water', .8)
    lp = max(I.at('drink', .5), wp)
    if lp > 0:
        with g.at(680, 820, S(out_back(lp))):
            g.circle(0, 0, 150); g.fill('#FFFFFF')
            with g.at(0, 0, 1, rot=-.5):
                g.ctx.save()
                g.ctx.move_to(-120, 0); g.ctx.curve_to(-60, -60, 60, -54, 120, 0); g.ctx.curve_to(60, 14, -60, 22, -120, 0)
                g.ctx.clip_preserve(); g.fill(LEAF)
                lvl = lerp(40, -40, wp)
                g.ctx.rectangle(-130, lvl + 4 * math.sin(I.t * 3), 260, 120); g.fill(WATER, .75)
                g.ctx.restore()
            for k in range(3):
                g.droplet(-60 + k * 60, 90 + 8 * math.sin(I.t * 3 + k), 16, WATER)
    if wp > 0:
        for k in range(3):
            f = (I.t * .7 + k / 3) % 1
            x = lerp(560, 300, f); y = lerp(900, 880, f) - 60 * math.sin(math.pi * f)
            g.droplet(x, y, 14 * wp, WATER, a=math.sin(math.pi * f))
    label(g, 680, 1060, 'WATER FROM LEAVES', wp, 440, YELLOW, 36)


def s10(g, u, I):         # awake mostly at night, munching
    bush(g, I.t, top='#1A2550', bot='#3E5590', night=True)
    g.moon(800, 640, 60, '#FFF6CC')
    fork_tree(g, CX, 1120, .9, I.t, seed=16, night=True)
    koala(g, CX, 1120, .82, I.t, 'eat', chew=1, blink_seed=.2, night=True, look=math.sin(I.t * .9))
    nt = I.at('night', .6)
    if nt > 0:
        for k in range(5):
            g.sparkle(CX - 300 + 140 * k, 640 + 40 * math.sin(k * 2.1), 18 * nt * (.6 + .4 * math.sin(I.t * 3 + k)), YELLOW)
    label(g, 200, 1190, 'NIGHT SNACK', I.at('munch', .5), 300, YELLOW, 38)


def s11(g, u, I):         # question: where would you nap?
    bush(g, I.t)
    fork_tree(g, 720, 1110, .6, I.t, seed=18)
    koala(g, 720, 1110, .58, I.t, 'sleep', seed=4)
    zzz(g, 810, 840, I.t, .8)
    mascots.draw(g, 'pip', 210, 1060, 290, I.t, 'think')
    for cx, cy, r in ((300, 880, 14), (320, 830, 20)):
        g.circle(cx, cy, r); g.fill('#FFFFFF')
    th = I.at('nap', 1.2)

    def bed(r):
        g.rrect(-60, -10, 120, 40, 10); g.fill('#4DABF7')
        g.rrect(-60, -24, 40, 22, 10); g.fill('#FFFFFF', keep=True); g.stroke(NAVY, 3, .3)
        g.rrect(-66, -40, 12, 90, 6); g.fill('#8A5A36')

    def treebed(r):
        g.ctx.move_to(-50, 50); g.ctx.line_to(0, 0); g.ctx.line_to(50, 50); g.stroke('#8E8474', 18)
        g.ctx.move_to(0, 0); g.ctx.line_to(0, 60); g.stroke('#8E8474', 20)
        g.circle(0, -34, 34); g.fill(LEAF)

    def cloud(r):
        g.cloud(0, 10, .55, '#BFE6FF', 1)
        g.text(30, -20, 'z', 34, NAVY)
    for k, (cx, cy, fn) in enumerate(((330, 640, bed), (560, 590, treebed), (790, 620, cloud))):
        thought(g, cx, cy, 90, clamp(th * 1.8 - k * .35) if th > 0 else 0, fn)
    g.qmark(450, 760, 110 * S(out_back(I.at('where', .5))), '#FFFFFF')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
