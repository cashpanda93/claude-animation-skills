"""Little Big Facts #20: many frogs drink through their skin (a drinking patch on the tummy and under the thighs).
Sunny pond bank. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
PINK = '#FF7FA8'
CORAL = '#FF8A65'
WHITE = '#FFFFFF'
GREEN = '#5CC95A'
GREEN_D = '#3FA544'        # shade
GREEN_E = '#22693A'        # outline
BELLY = '#EEF8CF'
PAD = '#9BE07D'            # toe pads
WATER = '#5CC8FF'
WATER_D = '#2F8FD8'
LILY = '#4DB85A'
LILY_E = '#2E8040'
TAU = math.pi * 2


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40, tcol=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, tcol, size)


# ------------------------------------------------------------------ setting
def pond(g, t, top='#7EC8F7', bot='#E6F7FF', horizon=900, bank_y=1090, rain=False, mist=0.0):
    """Sunny pond: sky, soft green hills and bushes, a pond with lily pads and reeds, a mossy bank in front."""
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, horizon, [(0, top), (1, bot)]))
    for (x, y, r, c) in ((-60, horizon + 40, 260, '#A6DE8E'), (330, horizon + 70, 300, '#B5E59B'),
                         (760, horizon + 30, 280, '#9ED889'), (1120, horizon + 60, 260, '#AEE296')):
        g.circle(x, y, r); g.fill(c)
    for (x, r) in ((60, 70), (150, 55), (820, 80), (930, 60)):
        g.circle(x, horizon - 10, r); g.fill('#7CC472')
    # pond
    g.ctx.rectangle(-200, horizon, 1480, bank_y - horizon + 120)
    g.paint(g.vgrad(horizon, bank_y + 60, [(0, '#8FD6F5'), (1, '#4AA7DA')]))
    R = random.Random(3)
    for i in range(10):
        x = (R.uniform(-60, 1080) + t * 10) % 1140 - 60
        y = R.uniform(horizon + 20, bank_y - 30)
        g.ctx.move_to(x - 22, y); g.ctx.line_to(x + 22, y); g.stroke(WHITE, 4, .4)
    for (x, y, r) in ((120, horizon + 70, 60), (430, horizon + 45, 46), (840, horizon + 90, 70)):
        lily_pad(g, x + 6 * math.sin(t * .7 + x), y, r, .35)
    # reeds
    for k, x in enumerate((30, 62, 880, 915, 950)):
        sw = 6 * math.sin(t * 1.2 + k)
        g.ctx.move_to(x, bank_y + 20); g.ctx.curve_to(x + 4, bank_y - 120, x + sw, bank_y - 200, x + sw * 1.5, bank_y - 260 - 20 * (k % 2))
        g.stroke('#4E9A3E', 9)
        if k % 2 == 0:
            g.rrect(x + sw * 1.3 - 9, bank_y - 250, 18, 60, 9); g.fill('#8B5A2B')
    # mossy bank in front
    g.ctx.move_to(-200, bank_y + 30)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, bank_y - 8 * math.sin(x * .012) - 10 * math.sin(x * .005 + 1))
    g.ctx.line_to(1300, 2320); g.ctx.line_to(-200, 2320); g.ctx.close_path()
    g.paint(g.vgrad(bank_y - 20, 1650, [(0, '#8FD46E'), (1, '#5FAE4E')]))
    R = random.Random(6)
    for k in range(26):
        x, y = R.uniform(-40, 1040), R.uniform(bank_y + 20, bank_y + 330)
        g.ctx.move_to(x, y); g.ctx.line_to(x - 6, y - 22); g.stroke('#4E9A3E', 4, .7)
        g.ctx.move_to(x + 6, y); g.ctx.line_to(x + 12, y - 18); g.stroke('#4E9A3E', 4, .7)
    for k, (x, c) in enumerate(((150, PINK), (300, YELLOW), (700, WHITE), (850, PINK))):
        y = bank_y + 120 + (k % 2) * 90
        for a in range(5):
            g.circle(x + 12 * math.cos(a * TAU / 5), y + 12 * math.sin(a * TAU / 5), 9); g.fill(c)
        g.circle(x, y, 7); g.fill(YELLOW if c != YELLOW else '#FF9F43')
    if rain:
        R = random.Random(9)
        for i in range(34):
            x0, sp = R.uniform(-40, 1040), R.uniform(500, 700)
            y = (R.uniform(0, 1500) + t * sp) % 1500 + 60
            g.ctx.move_to(x0, y); g.ctx.line_to(x0 - 6, y + 26); g.stroke('#E3F4FF', 5, .8)
    if mist > 0:
        g.glow(CX, 900, 600, WHITE, .3 * mist)


def lily_pad(g, x, y, r, a=1.0, wet=0.0):
    """A flat lily pad seen at an angle (squashed circle with a notch)."""
    with g.at(x, y, 1, sy=.42, alpha=a if a < 1 else 1.0):
        g.ctx.move_to(0, 0); g.ctx.arc(0, 0, r, .25, TAU - .25); g.ctx.close_path()
        g.fill(LILY_E)
        g.ctx.move_to(0, -6); g.ctx.arc(0, -6, r - 4, .25, TAU - .25); g.ctx.close_path()
        g.fill(LILY)
        for k in range(6):
            ang = .5 + k * (TAU - 1) / 5
            g.ctx.move_to(0, -6); g.ctx.line_to(math.cos(ang) * r * .85, -6 + math.sin(ang) * r * .85)
        g.stroke(LILY_E, 3, .5)
        if wet > 0:
            g.ellipse(-r * .3, -r * .3, r * .3, r * .12); g.fill(WHITE, .5 * wet)
            g.ellipse(r * .2, r * .25, r * .45, r * .2); g.fill('#BFEAFF', .55 * wet)


# ------------------------------------------------------------------ frog (side view)
def frog(g, x, y, s, t, face=1, seed=0.0, squat=0.0, look=0.0, patch=0.0, hop=0.0, shake=0.0, throat=0.0, smile=1.0):
    """A cute green tree frog sitting side-on, facing right (face=-1 flips). (x, y) = ground under the body.
    squat 0..1 presses the tummy down; patch 0..1 shows the blue drinking patch along the tummy and thigh."""
    sq = 22 * squat
    br = 1 + .015 * math.sin(t * 2.4 + seed)
    hrot = .12 * math.sin(t * 9) * shake
    with g.at(x, y - hop, 1, sx=s * face, sy=s):
        hx, hy = 95, -150 + sq

        def body():
            with g.at(-15, -100 + sq, 1, rot=-.3):
                g.ellipse(0, 0, 135, 90 * br)

        def head():
            with g.at(hx - 40, hy + 30, 1, rot=hrot):
                g.ellipse(40, -30, 94, 68)
                g.circle(0, -86, 38)
                g.circle(68, -80, 34)

        def thigh():
            with g.at(-80, -62 + sq * .6, 1, rot=-.22):
                g.ellipse(0, 0, 84, 50)

        def shin():
            g.rrect(-160, -36 + sq * .2, 175, 36, 18)

        def arm():
            with g.at(98, -96 + sq, 1, rot=-.18):
                g.rrect(-16, 0, 32, 96 - sq, 16)

        def far_arm():
            with g.at(60, -90 + sq, 1, rot=-.32):
                g.rrect(-14, 0, 28, 92 - sq, 14)

        # far arm (behind)
        far_arm(); g.stroke(GREEN_E, 10)
        far_arm(); g.fill(GREEN_D)
        for k in range(3):
            g.circle(76 + k * 16 - 6, -4, 9); g.fill(mix(PAD, GREEN_D, .4))
        # outline pass
        body(); head(); thigh(); shin(); arm()
        g.stroke(GREEN_E, 11)
        # fill pass
        body(); head(); thigh(); shin(); arm()
        g.fill(GREEN)
        # pale tummy and chin (clipped to body and head)
        g.ctx.save(); body(); head(); g.ctx.clip()
        g.ellipse(40, -20 + sq, 170, 56); g.fill(BELLY)
        g.ellipse(hx + 20, hy + 52, 80, 26); g.fill(BELLY)
        if throat > 0:
            g.ellipse(hx + 10, hy + 64, 54 * throat, 22 * throat); g.fill(WHITE, .6)
        if patch > 0:
            g.ellipse(-10, -12 + sq, 150, 46); g.fill(WATER, .55 * patch)
            g.glow(-10, -14 + sq, 150, '#BFEAFF', .5 * patch)
        # back spots and a soft top light
        for (sx, sy, r) in ((-60, -150, 16), (-20, -168, 11), (-100, -118, 12)):
            g.circle(sx, sy + sq, r); g.fill(GREEN_D, .8)
        g.ellipse(-20, -175 + sq, 70, 16); g.fill(WHITE, .35)
        g.ctx.restore()
        # thigh on top of the body, with its own edge line
        thigh(); g.fill(GREEN)
        with g.at(-80, -62 + sq * .6, 1, rot=-.22):
            g.ctx.new_path(); g.ctx.save(); g.ctx.scale(84, 50); g.ctx.arc(0, 0, 1, math.pi * 1.05, math.pi * 1.95); g.ctx.restore()
            g.stroke(GREEN_E, 6, .55)
            g.circle(-20, -12, 9); g.fill(GREEN_D, .8)
            if patch > 0:
                g.ctx.save(); g.ellipse(0, 0, 84, 50); g.ctx.clip()
                g.ellipse(0, 40, 90, 28); g.fill(WATER, .5 * patch)
                g.ctx.restore()
        shin(); g.fill(GREEN)
        if patch > 0:
            g.rrect(-150, -16 + sq * .2, 170, 14, 7); g.fill(WATER, .45 * patch)
        # toes on the back foot and the hand
        for k in range(3):
            tx = 22 + k * 15
            ty = -10 - (1 - k) * 6
            g.ctx.move_to(4, -14 + sq * .2); g.ctx.line_to(tx, ty); g.stroke(GREEN, 10)
            g.circle(tx + 3, ty, 10); g.fill(GREEN_E)
            g.circle(tx + 3, ty, 7); g.fill(PAD)
        if patch > 0:
            g.ellipse(-40, -16 + sq * .5, 150, 22); g.fill(WATER, .5 * patch)
            g.glow(-40, -18 + sq * .5, 170, '#BFEAFF', .45 * patch)
            g.ellipse(-40, -16 + sq * .5, 150, 22); g.stroke(WHITE, 4, .85 * patch, dash=[9, 11])
        arm(); g.fill(GREEN)
        for k in range(3):
            g.circle(106 + k * 18, -6, 11); g.fill(GREEN_E)
            g.circle(106 + k * 18, -6, 8); g.fill(PAD)
        # face (rotates with the head)
        with g.at(hx - 40, hy + 30, 1, rot=hrot):
            e = .1 if (t + seed * 1.9) % 3.7 < .13 else 1.0
            for (ex, ey, r) in ((0, -86, 24), (68, -80, 22)):
                g.circle(ex, ey, r); g.fill(WHITE)
                g.ellipse(ex + 5 + 4 * look, ey + 2, r * .62, r * .7 * e); g.fill('#1D2B1F')
                if e > .5:
                    g.circle(ex + 10 + 4 * look, ey - 6, r * .22); g.fill(WHITE)
            # smile, nostril and cheek
            g.ctx.move_to(40, -14); g.ctx.curve_to(70, 6 * smile, 110, 4 * smile, 128, -22)
            g.stroke(GREEN_E, 6)
            g.circle(118, -52, 4); g.fill(GREEN_E)
            g.ellipse(86, -22, 16, 8); g.fill(PINK, .45)


# ------------------------------------------------------------------ frog seen from below (on a window)
def frog_below(g, x, y, s, t, patch=0.0, legs=0.0, drops=0.0):
    """A frog stuck on a window, seen from underneath: pale tummy, bent legs and arms with round toe pads."""
    br = 1 + .02 * math.sin(t * 2.4)
    with g.at(x, y, s):
        cx = g.ctx
        LEG = [(80, 120), (205, 165), (130, 260), (165, 330)]       # hip, knee, ankle, foot
        ARM = [(85, -95), (170, -80), (185, -180)]                  # shoulder, elbow, hand

        def limb_path(pts, sd):
            cx.move_to(sd * pts[0][0], pts[0][1])
            for (px, py) in pts[1:]:
                cx.line_to(sd * px, py)

        def body():
            g.ellipse(0, 20, 135, 165 * br)
            g.ellipse(0, -140, 125, 85)
            g.circle(-90, -195, 34); g.circle(90, -195, 34)

        def toes(px, py, base, n, sd):
            for k in range(n):
                ang = base + sd * (k - (n - 1) / 2) * .42
                tx, ty = px + math.cos(ang) * 60, py + math.sin(ang) * 60
                cx.move_to(px, py); cx.line_to(tx, ty); g.stroke(GREEN_E, 21)
                cx.move_to(px, py); cx.line_to(tx, ty); g.stroke(GREEN, 11)
                g.circle(tx, ty, 15); g.fill(GREEN_E)
                g.circle(tx, ty, 11); g.fill(PAD)

        for sd in (-1, 1):
            toes(sd * 165, 330, math.pi / 2 + sd * -.15, 5, sd)
            toes(sd * 185, -180, -math.pi / 2 + sd * .35, 4, sd)
        # outline pass: limbs (thick strokes) and body
        for sd in (-1, 1):
            limb_path(LEG[:3], sd); g.stroke(GREEN_E, 90 + 11)
            limb_path(LEG[2:], sd); g.stroke(GREEN_E, 48 + 11)
            limb_path(ARM, sd); g.stroke(GREEN_E, 40 + 11)
        body(); g.stroke(GREEN_E, 11)
        for sd in (-1, 1):
            limb_path(LEG[:3], sd); g.stroke(GREEN, 90)
            limb_path(LEG[2:], sd); g.stroke(GREEN, 48)
            limb_path(ARM, sd); g.stroke(GREEN, 40)
        body(); g.fill(GREEN)
        # pale thigh undersides, tummy and throat
        for sd in (-1, 1):
            cx.move_to(sd * 95, 128); cx.line_to(sd * 195, 168); g.stroke(BELLY, 46)
            if legs > 0:
                cx.move_to(sd * 95, 128); cx.line_to(sd * 195, 168); g.stroke(WATER, 46, .6 * legs)
                g.glow(sd * 150, 150, 90, '#BFEAFF', .5 * legs)
        g.ellipse(0, 30, 108, 140 * br); g.fill(BELLY)
        g.ellipse(0, -130, 84, 50); g.fill(BELLY)
        R = random.Random(2)
        for i in range(40):
            px, py = R.uniform(-95, 95), R.uniform(-90, 160)
            if (px / 100) ** 2 + ((py - 30) / 135) ** 2 < 1:
                g.circle(px, py, 4); g.fill(GREEN_D, .14)
        if patch > 0:
            g.ellipse(0, 100, 98, 70); g.fill(WATER, .55 * patch)
            g.glow(0, 100, 130, '#BFEAFF', .55 * patch)
            g.ellipse(0, 100, 98, 70); g.stroke(WHITE, 4, .8 * patch, dash=[10, 12])
            for k in range(5):
                f = (t * .7 + k / 5) % 1
                g.sparkle(-60 + k * 30, 150 - 80 * f, 9 * math.sin(math.pi * f) * patch, WHITE)
        if drops > 0:
            for k in range(4):
                f = (t * .6 + k / 4) % 1
                g.droplet(-60 + k * 40, lerp(300, 120, f), 11, WATER, drops * math.sin(math.pi * f))


def cup(g, x, y, s, t, level=.6):
    """A clear glass of water with a striped bendy straw. (x, y) = bottom centre."""
    with g.at(x, y, s):
        g.ctx.move_to(-75, -230); g.ctx.line_to(75, -230); g.ctx.line_to(58, 0); g.ctx.line_to(-58, 0); g.ctx.close_path()
        g.fill('#E8F7FF', .55)
        wy = -230 + 230 * (1 - level)
        g.ctx.move_to(-75 + 17 * (wy + 230) / 230, wy); g.ctx.line_to(75 - 17 * (wy + 230) / 230, wy)
        g.ctx.line_to(58, 0); g.ctx.line_to(-58, 0); g.ctx.close_path()
        g.paint(g.vgrad(wy, 0, [(0, '#9EDCFF'), (1, WATER)]))
        # straw
        g.ctx.move_to(10, -20); g.ctx.line_to(30, -250); g.ctx.line_to(80, -300)
        g.stroke(PINK, 20)
        g.ctx.move_to(10, -20); g.ctx.line_to(30, -250); g.ctx.line_to(80, -300)
        g.stroke(WHITE, 20, .9, cap=0, dash=[10, 18])
        g.ctx.move_to(-75, -230); g.ctx.line_to(75, -230); g.ctx.line_to(58, 0); g.ctx.line_to(-58, 0); g.ctx.close_path()
        g.stroke(NAVY, 7, .8)
        g.ctx.move_to(-50, -200); g.ctx.line_to(-40, -30); g.stroke(WHITE, 8, .6)
        for k in range(3):
            f = (t * .8 + k / 3) % 1
            g.circle(-20 + k * 22, lerp(-20, wy + 10, f), 6); g.stroke(WHITE, 3, .7 * (1 - f))


def no_sign(g, x, y, r, p, inner=None):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r); g.fill(WHITE)
        if inner:
            inner(r)
        g.circle(0, 0, r - 8); g.stroke(CORAL, 16)
        g.ctx.move_to(-r * .66, -r * .66); g.ctx.line_to(r * .66, r * .66); g.stroke(CORAL, 16)


def sponge(g, x, y, s, t, wet=0.0):
    """A yellow kitchen sponge sitting in a puddle; wet 0..1 fills it with blue from the bottom up."""
    with g.at(x, y, s):
        g.ellipse(0, 6, 190, 34); g.fill(WATER, .55 * (1 - .5 * wet))
        g.ellipse(0, 6, 190, 34); g.stroke(WHITE, 4, .6)
        g.rrect(-140, -200, 280, 200, 40); g.fill('#E0A92E')
        g.rrect(-134, -194, 268, 188, 36); g.fill('#FFD54F')
        with g.clip_rect(-134, -194, 268, 188, 36):
            h = 188 * wet
            g.ctx.rectangle(-140, -6 - h, 280, h + 10); g.fill(WATER, .5)
            g.ctx.move_to(-140, -6 - h)
            for k in range(0, 281, 20):
                g.ctx.line_to(-140 + k, -6 - h + 5 * math.sin(k * .08 + t * 4))
            g.stroke(WHITE, 4, .6 * (wet > 0))
            R = random.Random(4)
            for i in range(16):
                g.ellipse(R.uniform(-115, 115), R.uniform(-175, -25), R.uniform(8, 16), R.uniform(6, 11)); g.fill('#C98E1E', .6)
        g.rrect(-140, -200, 280, 60, 30); g.fill('#3FA544')
        g.rrect(-140, -200, 280, 26, 13); g.fill('#5CC95A')


def bathtub(g, x, y, s):
    with g.at(x, y, s):
        g.rrect(-90, -40, 180, 70, 30); g.fill(WHITE)
        g.rrect(-90, -40, 180, 70, 30); g.stroke(NAVY, 5, .5)
        g.ellipse(0, -40, 86, 14); g.fill(WATER)
        for (bx, by, r) in ((-40, -52, 14), (-14, -60, 18), (20, -54, 13), (48, -58, 15)):
            g.circle(bx, by, r); g.fill(WHITE)
            g.circle(bx, by, r); g.stroke('#BFE6FF', 3)
        for sd in (-1, 1):
            g.circle(sd * 60, 34, 10); g.fill('#FFB020')


def puddle(g, x, y, s, t):
    with g.at(x, y, s):
        g.ellipse(0, 0, 90, 28); g.fill(WATER)
        g.ellipse(-20, -6, 40, 8); g.fill(WHITE, .6)
        f = (t * .8) % 1
        g.ellipse(20, 2, 30 * f + 6, 10 * f + 2); g.stroke(WHITE, 3, .8 * (1 - f))


def thought(g, x, y, r, p, draw):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r); g.fill(WHITE)
        g.circle(0, 0, r); g.stroke(NAVY, 6, .15)
        draw(r)


def rising_drops(g, x0, x1, y0, y1, t, a=1.0, n=5, r=12, seed=1):
    """Little water drops floating up from a wet surface into a frog's tummy."""
    if a <= 0:
        return
    R = random.Random(seed)
    for k in range(n):
        f = (t * .55 + k / n + R.uniform(0, .1)) % 1
        x = lerp(x0, x1, (k + .5) / n) + 6 * math.sin(t * 2 + k)
        g.droplet(x, lerp(y0, y1, f), r, WATER, a * math.sin(math.pi * f))


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a big frog on a wet lily pad, glowing tummy patch, drops floating up into it
    pond(g, I.t, bank_y=1185)
    lily_pad(g, 430, 1108, 290, 1, wet=1)
    k = I.at('skin', .9, line=0) if I.line == 0 else 1
    glow = math.sin(math.pi * k) if 0 < k < 1 else 0
    g.glow(440, 1060, 260, '#BFEAFF', .35 + .35 * glow)
    frog(g, 440, 1095, 1.45, I.t, seed=1.2, patch=1)
    rising_drops(g, 260, 600, 1112, 1060, I.t, n=5, r=13)
    label(g, 250, 640, 'TUMMY DRINKS!', 1, 380, YELLOW, 40)
    g.arrow(140, 690, 230, 1050, NAVY, 9, 28, .85)
    mascots.draw(g, 'pip', 835, 1175, 180, I.t, 'wave', look=(-.6, -.3))


def s1(g, u, I):          # Pip waves; a frog hops in and sits; it's a hot day, a thought of a water drop
    pond(g, I.t, top='#8FD2F8', bot='#FFF3D6')
    g.sun(800, 620, 60, I.t)
    hp = prog(u, .2, 1.4)
    if hp < 1:
        fx = lerp(980, 640, ease(hp))
        hop = 170 * math.sin(math.pi * ((hp * 2) % 1))
    else:
        fx, hop = 640, 0
    g.shadow(fx, 1102, 120 * (1 - hop / 400), 14, .2)
    frog(g, fx, 1095, .8, I.t, seed=.4, face=-1, hop=hop, look=1)
    mascots.draw(g, 'pip', 240, 1080, 320, I.t, 'wave', look=(.5, -.2))
    tp = I.at('thirsty', .6)
    for cx, cy, r in ((610, 900, 12), (590, 860, 18)):
        if tp > 0:
            g.circle(cx, cy, r * tp); g.fill(WHITE)
    thought(g, 600, 720, 100, tp, lambda r: g.droplet(0, 14, 40, WATER))
    label(g, 600, 590, 'THIRSTY!', tp, 250, YELLOW, 40)


def s2(g, u, I):          # you drink with your mouth, maybe from a cup
    pond(g, I.t, top='#A3DAF9', bot='#F0FAFF')
    g.card(110, 570, 770, 560, '#FFF6DC', 44)
    mascots.draw(g, 'pip', 330, 1060, 330, I.t, 'idle', look=(.6, 0))
    cp = I.at('cup', .7)
    mp = I.at('mouth', .6)
    with g.at(650, 1060, S(out_back(clamp(cp + mp * .999)))):
        cup(g, 0, 0, 1.05, I.t, .62)
    label(g, 330, 640, 'MOUTH', mp, 210, YELLOW, 40)
    label(g, 650, 640, 'CUP', cp, 160, MINT, 42)


def s3(g, u, I):          # but many frogs don't use their mouths at all
    pond(g, I.t)
    g.shadow(360, 1102, 220, 20, .2)
    mp = I.at('mouths', .6)
    frog(g, 340, 1095, 1.15, I.t, seed=2.3, shake=clamp(mp * 2) * (1 if u < 3.0 else 0), look=1)

    def inner(r):
        cup(g, -10, 70, .42, I.t, .6)
    no_sign(g, 740, 780, 130, I.at('don', .6), inner)
    label(g, 740, 980, 'NO SIPPING', mp, 300, YELLOW, 40)


def s4(g, u, I):          # water goes in through their thin, damp skin: a skin cross-section
    pond(g, I.t, top='#5FB3E8', bot='#BDE6FA')
    g.card(90, 560, 810, 580, '#E8F7FF', 44)
    with g.clip_rect(90, 560, 810, 580, 44):
        # wet outside (top), thin skin band, inside the frog (bottom)
        g.ctx.rectangle(90, 560, 810, 250); g.paint(g.vgrad(560, 810, [(0, '#D8F2FF'), (1, '#B9E5FB')]))
        sy = 830 + 10 * math.sin(I.t * 1.2)
        g.ctx.move_to(90, sy - 20)
        for x in range(90, 901, 30):
            g.ctx.line_to(x, sy - 20 + 6 * math.sin(x * .03 + I.t))
        g.ctx.line_to(900, sy + 30); g.ctx.line_to(90, sy + 30); g.ctx.close_path()
        g.fill(GREEN)
        R = random.Random(5)
        for i in range(10):
            g.circle(R.uniform(110, 880), sy + R.uniform(-8, 14), R.uniform(5, 9)); g.fill(GREEN_D, .8)
        g.ctx.rectangle(90, sy + 30, 810, 400); g.paint(g.vgrad(sy + 30, 1140, [(0, '#FFE3EA'), (1, '#FFD0DC')]))
        tp = I.at('thin', .8)
        wp = I.at('water', 1.0)
        # drops fall onto the skin and slip right through it
        for k in range(6):
            f = (I.t * .45 + k / 6) % 1
            x = 160 + k * 120
            if f < .5:
                g.droplet(x, lerp(600, sy - 30, f * 2), 18, WATER, wp)
            else:
                ff = (f - .5) * 2
                g.circle(x, lerp(sy + 10, sy + 230, ff), lerp(14, 26, ff)); g.fill(WATER, .5 * wp * (1 - ff * .6))
        if wp > 0:
            g.glow(CX, sy + 160, 360, '#9EDCFF', .35 * wp)
    label(g, 250, 860, 'THIN SKIN', tp, 260, YELLOW, 38)
    label(g, 680, 1080, 'WATER IN', wp, 260, MINT, 40)


def s5(g, u, I):          # many frogs have a special drinking patch on their tummy (frog on a window, seen from below)
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1700, [(0, '#7EC8F7'), (1, '#CFF0FF')]))
    g.card(100, 550, 790, 620, '#BFE6F8', 48)
    with g.clip_rect(100, 550, 790, 620, 48):
        g.ctx.rectangle(100, 550, 790, 620); g.paint(g.vgrad(550, 1170, [(0, '#2E7D4F'), (1, '#57A86B')]))
        for (x, y, r) in ((180, 640, 90), (780, 700, 120), (300, 1120, 110), (820, 1100, 90)):
            g.circle(x, y, r); g.fill('#6DBE7A', .5)
        for k in range(3):
            g.ctx.move_to(130 + k * 260, 1160); g.ctx.line_to(330 + k * 260, 560); g.stroke(WHITE, 30, .08)
    g.rrect(100, 550, 790, 620, 48); g.stroke('#F5F1E6', 18)
    pp = I.at('patch', 1.2)
    frog_below(g, 495, 800, .84, I.t, patch=clamp(pp + I.at('special', .8) * .3), drops=0)
    label(g, 495, 1150, 'DRINKING PATCH', pp, 400, YELLOW, 40)
    tp = I.at('tummy', .5)
    if tp > 0:
        g.arrow(200, 980, 400, 900, YELLOW, 10, 28, tp)


def s6(g, u, I):          # it reaches under their back legs, too
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1700, [(0, '#7EC8F7'), (1, '#CFF0FF')]))
    g.card(100, 550, 790, 620, '#BFE6F8', 48)
    with g.clip_rect(100, 550, 790, 620, 48):
        g.ctx.rectangle(100, 550, 790, 620); g.paint(g.vgrad(550, 1170, [(0, '#2E7D4F'), (1, '#57A86B')]))
        for (x, y, r) in ((180, 640, 90), (780, 700, 120), (300, 1120, 110), (820, 1100, 90)):
            g.circle(x, y, r); g.fill('#6DBE7A', .5)
    g.rrect(100, 550, 790, 620, 48); g.stroke('#F5F1E6', 18)
    lp = I.at('reaches', 1.2)
    frog_below(g, 495, 790, .84, I.t, patch=1, legs=lp)
    for sd in (-1, 1):
        if lp > 0:
            g.arrow(495 + sd * 340, 1040, 495 + sd * 190, 940, YELLOW, 10, 28, lp)
    label(g, 495, 1150, 'UNDER THE LEGS', I.at('legs', .6), 400, MINT, 40)


def s7(g, u, I):          # a thirsty frog presses its tummy on something wet
    pond(g, I.t, top='#86CDF8', bot='#E9F8FF')
    # wet moss patch with a little puddle
    g.ellipse(470, 1108, 330, 50); g.fill('#4E9A3E')
    g.ellipse(470, 1100, 300, 40); g.fill('#6DBE5A')
    g.ellipse(470, 1104, 250, 26); g.fill(WATER, .75)
    g.ellipse(400, 1098, 80, 8); g.fill(WHITE, .6)
    pp = I.at('presses', .9)
    frog(g, 470, 1100, 1.25, I.t, seed=3.1, squat=pp, patch=pp * .9)
    rising_drops(g, 320, 620, 1110, 1060, I.t, a=pp, n=5, r=12, seed=4)
    if pp > 0:
        for sd in (-1, 1):
            g.arrow(470 + sd * 330, 820, 470 + sd * 260, 980, YELLOW, 11, 30, pp)
    label(g, 470, 640, 'PRESS DOWN', pp, 320, YELLOW, 40)
    label(g, 800, 1160, 'WET!', I.at('wet', .5), 150, MINT, 40)


def s8(g, u, I):          # then water soaks right in, like a sponge
    pond(g, I.t, top='#86CDF8', bot='#E9F8FF')
    sp = I.at('soaks', 2.0)
    g.shadow(300, 1102, 190, 18, .2)
    lily_pad(g, 300, 1100, 200, 1, wet=1)
    frog(g, 300, 1095, .95, I.t, seed=1.7, squat=.6, patch=.6 + .4 * sp)
    rising_drops(g, 190, 410, 1110, 1060, I.t, n=4, r=11, seed=2)
    if sp > 0:
        with g.at(300, 940, 1):
            for k in range(3):
                g.sparkle(-90 + k * 90, 40 * math.sin(I.t * 2 + k), 16 * sp, WHITE)
    kp = I.at('like', .7)
    with g.at(720, 1100, S(out_back(kp)) if kp > 0 else .001):
        sponge(g, 0, 0, 1.1, I.t, wet=clamp(prog(I.t, I.word('sponge'), I.word('sponge') + 1.6)) * .9 + .05)
    label(g, 690, 740, 'LIKE A SPONGE', I.at('sponge', .5), 380, YELLOW, 40)


def s9(g, u, I):          # frogs even use their skin to help them breathe
    pond(g, I.t, top='#7EC8F7', bot='#E6F7FF')
    g.shadow(470, 1102, 250, 22, .2)
    lily_pad(g, 470, 1100, 260, 1, wet=.6)
    bp = I.at('breathe', 1.0)
    sk = I.at('skin', .8)
    frog(g, 470, 1095, 1.2, I.t, seed=2.8, throat=.6 + .4 * math.sin(I.t * 5), look=-.5)
    # little air dots drifting into the skin
    a = clamp(sk + bp)
    if a > 0:
        R = random.Random(11)
        for k in range(10):
            ang = R.uniform(-2.8, -.3)
            f = (I.t * .5 + k / 10) % 1
            rr = lerp(330, 150, f)
            x, y = 470 + math.cos(ang) * rr, 900 + math.sin(ang) * rr * .8
            g.circle(x, y, 13); g.fill(WHITE, .85 * a * math.sin(math.pi * f))
            g.circle(x, y, 13); g.stroke('#9EDCFF', 3, .9 * a * math.sin(math.pi * f))
    label(g, 470, 1160, 'BREATHE TOO!', bp, 340, MINT, 40)


def s10(g, u, I):         # so frogs keep their skin nice and damp: a frog resting under a big leaf in a soft drizzle
    pond(g, I.t, top='#9CC9E8', bot='#E3F2FB', rain=True, mist=.6)
    # a big leaf umbrella
    g.ctx.move_to(470, 1100); g.ctx.curve_to(480, 900, 520, 760, 560, 700); g.stroke('#3E8A36', 14)
    with g.at(560, 690, 1, rot=-.1):
        g.ctx.move_to(-330, 40); g.ctx.curve_to(-250, -120, 250, -130, 330, 40); g.ctx.curve_to(150, -10, -150, -10, -330, 40)
        g.fill('#3E8A36')
        g.ctx.move_to(-310, 34); g.ctx.curve_to(-240, -100, 240, -110, 310, 34); g.ctx.curve_to(150, -4, -150, -4, -310, 34)
        g.fill('#5CC95A')
        g.ctx.move_to(-300, 30); g.ctx.curve_to(-100, -70, 100, -70, 300, 30); g.stroke('#3E8A36', 5, .7)
        for k in range(3):
            f = (I.t * .6 + k / 3) % 1
            g.droplet(-280 + k * 280, 60 + 220 * f, 12, WATER, math.sin(math.pi * f))
    g.shadow(480, 1102, 230, 20, .2)
    frog(g, 480, 1095, 1.1, I.t, seed=3.9, look=.3)
    dp = I.at('damp', .8)
    if dp > 0:
        for k, (sx, sy) in enumerate(((330, 960), (470, 900), (600, 980), (400, 1040))):
            g.sparkle(sx, sy, 16 * dp * (.8 + .2 * math.sin(I.t * 3 + k)), WHITE)
    label(g, 480, 1160, 'NICE AND DAMP', dp, 380, YELLOW, 40)


def s11(g, u, I):         # question: where would you sit to drink like a frog?
    pond(g, I.t)
    g.shadow(720, 1102, 170, 16, .2)
    puddle(g, 720, 1110, 1.8, I.t)
    frog(g, 720, 1100, .75, I.t, seed=4.4, look=-1, face=-1, squat=.4, patch=.5)
    mascots.draw(g, 'pip', 240, 1060, 300, I.t, 'think', look=(.5, -.6))
    for cx, cy, r in ((340, 880, 14), (380, 830, 20)):
        g.circle(cx, cy, r); g.fill(WHITE)
    th = I.at('where', 1.4)
    items = (lambda r: puddle(g, 0, 20, .8, I.t), lambda r: bathtub(g, 0, 20, .8), lambda r: lily_pad(g, 0, 20, 70, 1, wet=1))
    for k, (cx, cy) in enumerate(((410, 690), (630, 630), (840, 720))):
        p = clamp(th * 1.8 - k * .35) if th > 0 else 0
        thought(g, cx, cy, 92, p, items[k])
    g.qmark(630, 860, 90, YELLOW, clamp(I.at('frog', .6)))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
