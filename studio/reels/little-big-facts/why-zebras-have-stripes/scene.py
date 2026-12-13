"""Little Big Facts #15: why zebras have stripes (the biting-fly idea). Sunny savanna. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
PINK = '#FF7FA8'
INK = '#22232E'          # zebra stripes and outline
WHITE = '#FFFFFF'
CREAM = '#FBF8F2'
SKIN = '#4A4A55'
HORSE = '#C68752'
HORSE_D = '#7A4A2A'
FLY = '#3B4252'
TAU = math.pi * 2
RAINBOW = ['#FF6B6B', '#FFA94D', '#FFD93D', '#69DB7C', '#4DABF7', '#9775FA']


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40, tcol=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, tcol, size)


# ------------------------------------------------------------------ settings
def savanna(g, t, top='#8FD3FF', bot='#FFF1CF', ground=1090, trees=True, clouds=True):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, top), (1, bot)]))
    if clouds:
        for k in range(3):
            g.cloud((120 + k * 340 + t * 12) % 1220 - 110, 600 + (k % 2) * 60, .75, '#FFFFFF', .85)
    g.ctx.move_to(-200, ground - 40)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 60 - 30 * math.sin(x * .006 + 2))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path()
    g.fill('#E9CF8A')
    if trees:
        acacia(g, 90, ground - 30, .45, '#7FA85A')
        acacia(g, 860, ground - 40, .38, '#7FA85A')
    g.ctx.rectangle(-200, ground, 1480, 1200)
    g.paint(g.vgrad(ground, 1600, [(0, '#E8C46A'), (1, '#C99A45')]))
    R = random.Random(7)
    for i in range(30):
        x, y = R.uniform(0, 960), R.uniform(ground + 15, 1500)
        g.ctx.move_to(x, y); g.ctx.line_to(x - 7, y - 18); g.ctx.move_to(x, y); g.ctx.line_to(x + 6, y - 20)
        g.stroke('#B5893A', 3, .6)


def acacia(g, x, y, s, col='#6BAF55'):
    """Flat-topped savanna tree, trunk base at (x, y)."""
    with g.at(x, y, s):
        g.ctx.move_to(-22, 0); g.ctx.curve_to(-16, -140, -10, -260, -6, -360)
        g.ctx.line_to(8, -360); g.ctx.curve_to(12, -260, 18, -140, 24, 0); g.ctx.close_path()
        g.fill('#8A5A36')
        for d in (-1, 1):
            g.ctx.move_to(0, -250); g.ctx.curve_to(50 * d, -300, 120 * d, -340, 170 * d, -370); g.stroke('#8A5A36', 14)
        for dx, dy, rx, ry in ((-160, -390, 130, 50), (0, -420, 200, 66), (160, -395, 130, 50), (-60, -450, 120, 44), (90, -455, 110, 40)):
            g.ellipse(dx, dy, rx, ry)
        g.fill(col)
        for dx, dy, rx, ry in ((-120, -400, 80, 24), (60, -440, 110, 26)):
            g.ellipse(dx, dy, rx, ry)
        g.fill('#FFFFFF', .12)


# ------------------------------------------------------------------ the zebra (and horse)
TORSO = [(-215, -330), (-200, -398), (-120, -418), (0, -402), (110, -412), (185, -390), (222, -322),
         (200, -246), (120, -214), (0, -208), (-120, -214), (-200, -252)]


def torso_path(g):
    g.smooth(TORSO, close=True)


def leg_path(g, xc, top=-270, sway=0.0):
    bx = xc + sway
    g.poly([(xc - 26, top), (xc + 26, top), (bx + 17, -30), (bx - 17, -30)])


def neck_path(g):
    g.poly([(-10, -62), (262, -40), (262, 40), (-10, 70)])


def head_path(g):
    g.circle(0, 0, 60)
    g.ellipse(90, 6, 74, 46)


def stripe_band(g, x, w, y0, y1, bend=0.0, taper=.6):
    """A slightly curved vertical band from y0 to y1, w wide at the top and w*taper at the bottom."""
    ym = (y0 + y1) / 2
    g.ctx.move_to(x - w / 2, y0)
    g.ctx.curve_to(x - w / 2 + bend, ym, x - w * taper / 2 + bend, ym, x - w * taper / 2 + bend * .6, y1)
    g.ctx.line_to(x + w * taper / 2 + bend * .6, y1)
    g.ctx.curve_to(x + w * taper / 2 + bend, ym, x + w / 2 + bend, ym, x + w / 2, y0)
    g.ctx.close_path()


def coat_fill(g, coat, R):
    """Coat over the back, already clipped to the torso."""
    col = {'black': '#2B2D3A', 'white': '#F4F4F8'}.get(coat, '#F4F4F8')
    g.rrect(-200, -440, 400, 190, 30); g.fill(col)
    if coat == 'stripes':
        for k in range(10):
            x = -190 + k * 42
            stripe_band(g, x, 20, -440, -250, 6, .8); g.fill(INK)
    g.ctx.move_to(-200, -252); g.ctx.line_to(200, -252); g.stroke('#C9A23A', 10)


def zebra(g, x, y, s, t, face=1, seed=1, graze=0.0, kind='zebra', coat=None, step=0.0,
          stripe_cols=None, blink_seed=0.0, a=1.0, mood='smile'):
    """Side-on zebra facing right (face=-1 mirrors), hooves on (x, y). About 690 wide and 640 tall at s=1.
    kind='horse' draws a plain brown horse; coat 'black'/'white'/'stripes' puts a coat on its back.
    stripe_cols: list of colours to cycle the stripes through (rainbow zebra)."""
    R = random.Random(seed)
    zeb = kind == 'zebra'
    base = CREAM if zeb else HORSE
    edge = INK if zeb else HORSE_D
    scol = (lambda k: stripe_cols[k % len(stripe_cols)]) if stripe_cols else (lambda k: INK)
    widths = [R.uniform(12, 32) for _ in range(40)]
    jit = [R.uniform(-12, 12) for _ in range(40)]
    nrot = -1.0 + 1.0 * graze
    hrot = 1.5 - .6 * graze
    near = (-175, 135)
    far = (-135, 172)
    sw = 14 * math.sin(t * 5) * step
    with g.at(x, y, 1, alpha=a):
        with g.at(0, 0, s, sx=s * face):
            g.ellipse(0, 4, 260, 26); g.fill(NAVY, .16)
            # tail
            g.ctx.move_to(-212, -360); g.ctx.curve_to(-250, -320, -246 + 8 * math.sin(t * 2), -250, -238, -200)
            g.stroke(edge, 12)
            g.ellipse(-238 + 6 * math.sin(t * 2), -180, 16, 34); g.fill(INK if zeb else HORSE_D)
            # far legs (slightly shaded)
            for i, lx in enumerate(far):
                leg_path(g, lx, sway=-sw if i else sw); g.fill(edge, keep=True); g.stroke(edge, 12)
                leg_path(g, lx, sway=-sw if i else sw); g.fill(mix(base, '#9AA0B8', .25))
                if zeb:
                    g.ctx.save(); leg_path(g, lx, sway=-sw if i else sw); g.ctx.clip()
                    for k in range(7):
                        g.rrect(lx - 60, -200 + k * 26, 120, 12, 6); g.fill(scol(k + 3))
                    g.ctx.restore()
                g.rrect(lx - 20 + (-sw if i else sw), -36, 40, 36, 8); g.fill('#2A2A33')

            # ---- outline pass (fill + wide stroke in the edge colour) so parts melt together
            def neck_frame():
                return g.at(150, -365, 1, rot=nrot)

            torso_path(g); g.fill(edge, keep=True); g.stroke(edge, 12)
            for i, lx in enumerate(near):
                leg_path(g, lx, sway=sw if i else -sw); g.fill(edge, keep=True); g.stroke(edge, 12)
            with neck_frame():
                neck_path(g); g.fill(edge, keep=True); g.stroke(edge, 12)
                with g.at(270, 0, 1, rot=hrot):
                    head_path(g); g.fill(edge, keep=True); g.stroke(edge, 12)
            # ---- fill pass (legs first, so the torso sits over their tops)
            for i, lx in enumerate(near):
                leg_path(g, lx, sway=sw if i else -sw); g.fill(base)
                if zeb:
                    g.ctx.save(); leg_path(g, lx, sway=sw if i else -sw); g.ctx.clip()
                    for kk in range(7):
                        g.rrect(lx - 60, -200 + kk * 26, 120, 12, 6); g.fill(scol(kk))
                    g.ctx.restore()
                g.rrect(lx - 20 + (sw if i else -sw), -36, 40, 36, 8); g.fill('#2A2A33')
            torso_path(g); g.fill(base)
            with neck_frame():
                neck_path(g); g.fill(base)
                with g.at(270, 0, 1, rot=hrot):
                    head_path(g); g.fill(base)
            # ---- stripes / coat
            if zeb:
                g.ctx.save(); torso_path(g); g.ctx.clip()
                k = 0
                xx = -230
                while xx < 240:
                    w = widths[k]
                    bend = -26 if xx < -120 else (10 if xx > 120 else 0)
                    stripe_band(g, xx + jit[k], w, -430, -200, bend, .55); g.fill(scol(k))
                    xx += w + 20
                    k += 1
                # rump chevrons
                for j in range(3):
                    g.ctx.move_to(-230, -370 + j * 40); g.ctx.curve_to(-180, -380 + j * 40, -150, -360 + j * 42, -130, -330 + j * 46)
                    g.stroke(scol(j + 1), 14)
                g.ellipse(-20, -380, 120, 18); g.fill('#FFFFFF', .18)
                g.ctx.restore()
            else:
                g.ctx.save(); torso_path(g); g.ctx.clip()
                g.ellipse(-20, -380, 140, 22); g.fill('#FFFFFF', .15)
                if coat:
                    coat_fill(g, coat, R)
                g.ctx.restore()
            with neck_frame():
                if zeb:
                    g.ctx.save(); neck_path(g); g.ctx.clip()
                    for k in range(7):
                        g.rrect(12 + k * 38 + jit[k + 10] * .4, -80, widths[k + 5] * .9, 170, 8); g.fill(scol(k + 2))
                    g.ctx.restore()
                # mane: a crest along the top of the neck
                for k in range(9):
                    mx = 10 + k * 30
                    g.ctx.move_to(mx - 15, -50 + k * 2); g.ctx.line_to(mx, -96 + k * 4); g.ctx.line_to(mx + 15, -48 + k * 2)
                    g.ctx.close_path()
                    if zeb:
                        g.fill(INK if k % 2 == 0 else WHITE, keep=True); g.stroke(INK, 4)
                    else:
                        g.fill(HORSE_D)
                g.ctx.move_to(-5, -58); g.ctx.line_to(262, -40); g.stroke(edge, 6)
                with g.at(270, 0, 1, rot=hrot):
                    if zeb:
                        g.ctx.save(); head_path(g); g.ctx.clip()
                        for k in range(4):
                            g.ctx.new_sub_path(); g.ctx.arc(-40, 0, 40 + k * 26, -.9, .9); g.stroke(scol(k), 11)
                        g.ctx.restore()
                    # muzzle
                    g.ellipse(128, 8, 40, 38); g.fill('#3A3A44' if zeb else '#8E5A38')
                    g.ellipse(146, -6, 7, 10); g.fill('#15151C')
                    # ears
                    for ex, er in ((-18, -.35), (8, -.1)):
                        with g.at(ex, -50, 1, rot=er + .3 * math.sin(t * 1.5 + seed) * .2):
                            g.ellipse(-6, -34, 16, 34); g.fill(edge, keep=True); g.stroke(edge, 6)
                            g.ellipse(-6, -30, 9, 24); g.fill(base if zeb else '#E0A77A')
                    # eye (head frame +x is the muzzle; -y is the top of the head)
                    blink = (t * .7 + blink_seed) % 3.7 < .13
                    if blink or mood == 'happy':
                        g.ctx.new_sub_path(); g.ctx.arc(30, -14, 13, math.pi * 1.15, math.pi * 1.85); g.stroke('#15151C', 6)
                    else:
                        g.circle(30, -18, 16); g.fill('#FFFFFF')
                        g.circle(34, -18, 11); g.fill('#15151C')
                        g.circle(37, -22, 4); g.fill('#FFFFFF')
                    g.ellipse(70, 28, 14, 9); g.fill(PINK, .55)
                    g.ctx.new_sub_path(); g.ctx.arc(130, 30, 20, .2 * math.pi, .8 * math.pi); g.stroke('#15151C', 5)


# ------------------------------------------------------------------ flies
def fly(g, x, y, s, t, rot=0.0, dizzy=0.0, seed=0.0, a=1.0, face=1):
    """A cute round fly heading right (face=-1 heads left)."""
    if a <= 0:
        return
    with g.at(x, y, 1, rot=rot, alpha=a):
        with g.at(0, 0, s, sx=s * face):
            ph = .5 + .5 * math.sin(t * 50 + seed)
            for dx, rw in ((-10, -.5), (4, -.15)):
                with g.at(dx, -12, 1, rot=rw):
                    with g.at(0, 0, 1, sy=S(.4 + .6 * ph)):
                        g.ellipse(0, -20, 14, 22); g.fill('#E8F7FF', .85)
                        g.ellipse(0, -20, 14, 22); g.stroke('#9CC9E8', 3)
            for lx in (-10, 0, 10):
                g.ctx.move_to(lx, 12); g.ctx.line_to(lx - 4, 24); g.stroke(FLY, 4)
            g.ellipse(-6, 0, 22, 16); g.fill(FLY)
            g.ellipse(-10, -6, 9, 4); g.fill('#FFFFFF', .3)
            g.circle(16, -2, 13); g.fill(FLY)
            if dizzy > 0:
                for ex in (14, 24):
                    g.circle(ex, -6, 7); g.fill('#FFFFFF')
                    g.ctx.new_sub_path()
                    for i in range(14):
                        ang = i * .9 + t * 8
                        r = 1 + i * .4
                        g.ctx.line_to(ex + math.cos(ang) * r, -6 + math.sin(ang) * r)
                    g.stroke('#15151C', 1.6)
            else:
                for ex in (14, 24):
                    g.circle(ex, -6, 7); g.fill('#FFFFFF')
                    g.circle(ex + 2, -6, 3.5); g.fill('#15151C')
            g.ctx.new_sub_path(); g.ctx.arc(20, 4, 5, .2 * math.pi, .8 * math.pi); g.stroke('#FFFFFF', 2.5)
        if dizzy > 0:
            for k in range(3):
                ang = t * 4 + k * TAU / 3
                g.star(math.cos(ang) * 34 * s, -40 * s + math.sin(ang) * 10 * s, 9 * s * dizzy, YELLOW)


def bounce_fly(g, t, t0, x0, y0, xh, yh, x1, y1, s=1.0, dur=1.4, seed=0.0, star=True):
    """A fly that flies from (x0, y0) to a hit point, then bounces off to (x1, y1). t0 = start time."""
    f = (t - t0) / dur
    if f < 0:
        return
    pts = []
    for q in range(31):
        ff = q / 30 * min(f, 1)
        if ff < .55:
            k = ff / .55
            pts.append((lerp(x0, xh, k), lerp(y0, yh, k) - 30 * math.sin(math.pi * k)))
        else:
            k = (ff - .55) / .45
            pts.append((lerp(xh, x1, ease_out(k)), lerp(yh, y1, ease_out(k)) - 60 * math.sin(math.pi * k)))
    g.ctx.move_to(*pts[0])
    for p in pts[1:]:
        g.ctx.line_to(*p)
    g.stroke('#FFFFFF', 4, .75, dash=[2, 10])
    if star and f > .55:
        sp = clamp((f - .55) / .3)
        g.star(xh, yh, 26 * S(out_back(sp)) * (1 - .3 * clamp(f - 1)), YELLOW, .9)
    x, y = pts[-1]
    if f >= 1:
        x, y = x1 + 6 * math.sin(t * 3 + seed), y1 + 6 * math.cos(t * 2.5 + seed)
    dx = (x1 - xh) if f > .55 else (xh - x0)
    fly(g, x, y, s, t, face=1 if dx >= 0 else -1, seed=seed)


def magnifier(g, x, y, r, p, inner):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.ctx.move_to(r * .7, r * .7); g.ctx.line_to(r * 1.5, r * 1.5); g.stroke('#8A5A36', 30)
        g.circle(0, 0, r); g.fill('#FFFFFF')
        g.ctx.save(); g.circle(0, 0, r - 10); g.ctx.clip()
        inner(r)
        g.ctx.restore()
        g.circle(0, 0, r - 5); g.stroke(NAVY, 12)
        g.ellipse(-r * .4, -r * .45, r * .25, r * .1); g.fill('#FFFFFF', .45)


def thought(g, x, y, r, p, draw):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r); g.fill('#FFFFFF')
        g.circle(0, 0, r); g.stroke(NAVY, 6, .15)
        draw(r)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a big zebra, flies bouncing off its stripes, a glowing shield arc
    savanna(g, I.t)
    k = I.at('shield', .8, line=0) if I.line == 0 else 1
    glow = math.sin(math.pi * k)
    g.glow(560, 880, 360, '#FFFFFF', .3 + .25 * glow)
    g.ctx.new_sub_path(); g.ctx.arc(540, 1060, 440, math.pi * 1.06, math.pi * 1.94)
    g.stroke('#FFFFFF', 30, .55 + .25 * glow)
    g.ctx.new_sub_path(); g.ctx.arc(540, 1060, 440, math.pi * 1.06, math.pi * 1.94)
    g.stroke(MINT, 14, .95, dash=[34, 18])
    zebra(g, 520, 1130, .82, I.t, seed=3, blink_seed=1.2)
    # flies frozen mid-bounce (always drawn, so the t=0 poster has them)
    for k, (hx, hy, ox, oy, sx_) in enumerate(((380, 800, 200, 640, 1), (520, 790, 470, 560, 1), (700, 900, 900, 840, -1))):
        g.ctx.move_to(hx, hy); g.ctx.curve_to(hx + (ox - hx) * .3, hy - 60, ox, oy + 40, ox, oy)
        g.stroke('#FFFFFF', 5, .85, dash=[2, 12])
        g.star(hx, hy, 24 + 4 * math.sin(I.t * 4 + k), YELLOW)
        fly(g, ox + 5 * math.sin(I.t * 3 + k), oy + 5 * math.cos(I.t * 2 + k), 1.15, I.t, face=-sx_, seed=k)
    mascots.draw(g, 'pip', 150, 1080, 220, I.t, 'wave')


def s1(g, u, I):          # Pip says hi; zebras graze behind
    savanna(g, I.t)
    zebra(g, 800, 990, .34, I.t, seed=8, graze=.9, blink_seed=.4)
    zebra(g, 520, 1080, .5, I.t, seed=5, graze=.15 + .15 * math.sin(I.t * .8), blink_seed=2.2)
    mascots.draw(g, 'pip', 230, 1040, 300, I.t, 'wave')
    label(g, 680, 600, 'ZEBRAS!', I.at('zebras', .5), 250, YELLOW, 44)


def s2(g, u, I):          # every zebra has its own stripe pattern: three frames, three different coats
    savanna(g, I.t, trees=False)
    for k, (cx, seed) in enumerate(((190, 11), (490, 23), (790, 37))):
        p = clamp(ease_out(prog(u, .1 + k * .35, .6 + k * .35)))
        if p <= 0:
            continue
        with g.at(cx, 870, S(out_back(p))):
            g.circle(0, 0, 145); g.fill('#FFFFFF')
            g.ctx.save(); g.circle(0, 0, 132); g.ctx.clip()
            g.ctx.rectangle(-140, -140, 280, 280); g.paint(g.vgrad(-140, 140, [(0, '#BFE6FF'), (1, '#FFF1CF')]))
            g.ctx.rectangle(-140, 70, 280, 80); g.fill('#E8C46A')
            zebra(g, -30, 92, .3, I.t, seed=seed, blink_seed=k)
            g.ctx.restore()
            g.circle(0, 0, 138); g.stroke((YELLOW, MINT, PINK)[k], 12)
    own = I.at('own', .5)
    for k, cx in enumerate((190, 490, 790)):
        if own > 0:
            with g.at(cx + 100, 760, S(out_back(clamp(own * 1.5 - k * .25)))):
                g.circle(0, 0, 36); g.fill(MINT)
                g.check(0, 0, 1, '#FFFFFF')
    label(g, CX, 1120, 'ONE OF A KIND', I.at('pattern', .5), 380, YELLOW, 42)


def s3(g, u, I):          # under all that fur, their skin is dark grey
    savanna(g, I.t)
    zebra(g, 450, 1130, .8, I.t, seed=3, blink_seed=.7)
    p = I.at('under', .6)

    op = I.at('skin', .8)

    def inner(r):
        g.ctx.rectangle(-r, -r, 2 * r, 2 * r); g.fill(CREAM)
        for k in range(-4, 5):
            g.rrect(k * 56 - 14, -r, 28, 2 * r, 6); g.fill(INK)
        # the fur parts in the middle to show the dark skin
        w = 18 + 62 * op
        g.ellipse(0, 0, w, r * .75); g.fill(SKIN)
        g.ellipse(-w * .3, -r * .3, w * .3, r * .12); g.fill('#FFFFFF', .15)
        for j in range(7):
            yy = -r * .6 + j * r * .2
            for side in (-1, 1):
                xx = side * w * math.sqrt(max(0, 1 - (yy / (r * .75)) ** 2))
                g.ctx.move_to(xx + side * 30, yy - 6); g.ctx.curve_to(xx + side * 14, yy - 12, xx + side * 4, yy - 4, xx, yy + 6)
                g.stroke(INK if (j + (side > 0)) % 2 else '#D9D4CA', 6)
    magnifier(g, 400, 760, 130, p, inner)
    label(g, 400, 960, 'DARK SKIN', I.at('dark', .5), 290, '#FFFFFF', 42)


def s4(g, u, I):          # so why the stripes? scientists had lots of ideas
    savanna(g, I.t)
    zebra(g, 680, 1130, .42, I.t, face=-1, seed=12, blink_seed=.9)
    mascots.draw(g, 'pip', 200, 1060, 280, I.t, 'think')
    for k, (cx, cy, r) in enumerate(((300, 880, 14), (320, 830, 20))):
        g.circle(cx, cy, r); g.fill('#FFFFFF')
    ideas = I.at('scientists', 1.2)

    def hide(r):   # zebra peeking behind grass
        zebra(g, -10, 70, .22, I.t, seed=4)
        for i in range(9):
            x = -70 + i * 17
            g.ctx.move_to(x, 70); g.ctx.line_to(x + 8 * math.sin(i), 10 - 20 * (i % 3)); g.stroke('#6BAF55', 7)

    def cool(r):   # sun and a little fan of breeze lines
        g.sun(-20, -10, 34, I.t, '#FFD24A')
        for i in range(3):
            g.ctx.move_to(10, 30 + i * 16); g.ctx.curve_to(40, 20 + i * 16, 60, 40 + i * 16, 80, 30 + i * 16); g.stroke('#4DABF7', 6)

    def friends(r):
        zebra(g, -40, 66, .13, I.t, seed=2)
        zebra(g, 40, 66, .13, I.t, face=-1, seed=9)
        heart(g, 0, -50, 20, PINK)
    for k, (cx, cy, fn, txt) in enumerate(((330, 660, hide, 'HIDE?'), (580, 620, cool, 'COOL?'), (820, 700, friends, 'FRIENDS?'))):
        p = clamp(ideas * 1.8 - k * .35) if ideas > 0 else 0
        thought(g, cx, cy, 100, p, fn)
        label(g, cx, cy + 118, txt, p, 200, YELLOW, 34)
    g.qmark(860, 1000, 110 * S(out_back(I.at('why', .5))), '#FFFFFF')


def heart(g, x, y, r, col):
    g.ctx.move_to(x, y + r)
    g.ctx.curve_to(x - r * 1.6, y - r * .2, x - r * .7, y - r * 1.3, x, y - r * .4)
    g.ctx.curve_to(x + r * .7, y - r * 1.3, x + r * 1.6, y - r * .2, x, y + r)
    g.fill(col)


def s5(g, u, I):          # one big idea is about pesky biting flies
    savanna(g, I.t)
    zebra(g, 340, 1130, .7, I.t, seed=6, blink_seed=.3)
    fp = I.at('flies', .6)
    pk = I.at('pesky', .6)
    for k in range(5):
        a = I.t * (1.3 + .2 * k) + k * 1.3
        ax, ay = 700 + math.cos(a) * (120 + 20 * k), 780 + math.sin(a * 1.3) * (90 + 10 * k)
        fly(g, ax, ay, 1.0, I.t, face=1 if -math.sin(a) > 0 else -1, seed=k, a=clamp(pk * 1.6 - k * .15))
    if pk > 0:
        with g.at(790, 980, S(out_back(pk))):
            fly(g, 0, 0, 3.0, I.t, seed=9)
    label(g, 700, 600, 'BITING FLIES', fp, 330, YELLOW, 42)


def s6(g, u, I):          # flies come to zebras just as much as to horses
    savanna(g, I.t, trees=False)
    zebra(g, 250, 1140, .5, I.t, seed=3, blink_seed=.5)
    zebra(g, 740, 1140, .5, I.t, face=-1, kind='horse', blink_seed=1.5)
    t0 = I.word('come')
    for k in range(3):
        for side, (sx_, hx) in enumerate(((CX, 280), (CX, 710))):
            f = ease(prog(I.t, t0 + k * .4, t0 + k * .4 + 1.6))
            if f <= 0:
                continue
            x0, y0 = sx_ + (k - 1) * 40, 560 + k * 40
            x1, y1 = hx + (k - 1) * 60, 800 + k * 40
            x, y = lerp(x0, x1, f), lerp(y0, y1, f) - 40 * math.sin(math.pi * f)
            fly(g, x + 4 * math.sin(I.t * 5 + k), y, .85, I.t, face=-1 if side == 0 else 1, seed=k + side)
    eq = I.at('just', .5)
    if eq > 0:
        with g.at(CX, 1000, S(out_back(eq))):
            g.circle(0, 0, 64); g.fill('#FFFFFF')
            g.text(0, 30, '=', 90, NAVY)
    label(g, 250, 1190, 'ZEBRA', 1, 200, '#FFFFFF', 38)
    label(g, 740, 1190, 'HORSE', 1, 200, '#FFFFFF', 38)


def s7(g, u, I):          # near the stripes many fly right past, or bump and bounce off
    savanna(g, I.t)
    zebra(g, 400, 1140, .85, I.t, seed=3, blink_seed=2.0)
    tp = I.word('past')
    # zip past: two flies swoop by over the back
    for k in range(2):
        f = ease(prog(I.t, tp - .3 + k * .35, tp + 1.1 + k * .35))
        if f <= 0:
            continue
        x = lerp(980, -80, f)
        y = 700 + k * 70 + 50 * math.sin(math.pi * f)
        pts = [(lerp(980, -80, q / 20 * f), 700 + k * 70 + 50 * math.sin(math.pi * q / 20 * f)) for q in range(21)]
        g.ctx.move_to(*pts[0])
        for p in pts[1:]:
            g.ctx.line_to(*p)
        g.stroke('#FFFFFF', 4, .6, dash=[2, 10])
        if f < 1:
            fly(g, x, y, .9, I.t, face=-1, seed=k)
    tb = I.word('bump')
    for k, (x0, y0, xh, yh, x1, y1) in enumerate(((900, 620, 520, 820, 820, 560), (940, 900, 600, 900, 900, 1060), (60, 560, 280, 820, 80, 640))):
        bounce_fly(g, I.t, tb - .7 + k * .3, x0, y0, xh, yh, x1, y1, 1.0, 1.4, seed=k)
    label(g, 740, 1190, 'BUMP!', I.at('bump', .5), 200, YELLOW, 46)
    label(g, 220, 600, 'ZOOM PAST', I.at('past', .5), 280, '#FFFFFF', 40)


def s8(g, u, I):          # scientists dressed horses in coats: black, white, then striped
    savanna(g, I.t, trees=False)
    for k, (cx, coat) in enumerate(((190, 'black'), (490, 'white'), (790, 'stripes'))):
        p = clamp(ease_out(prog(u, .1 + k * .4, .6 + k * .4)))
        if p <= 0:
            continue
        hi = I.at('striped', .6) if coat == 'stripes' else 0
        if hi > 0:
            g.glow(cx, 920, 200, '#FFFFFF', .5 * hi)
        with g.at(cx, 1080, S(out_back(p))):
            zebra(g, 0, 0, .36, I.t, kind='horse', coat=coat, blink_seed=k * 1.1)
    label(g, 790, 700, 'STRIPED!', I.at('striped', .5), 240, YELLOW, 42)
    label(g, CX, 1190, 'COATS ON!', I.at('dressed', .5), 280, '#FFFFFF', 40)


def s9(g, u, I):          # far fewer flies landed on the striped coat
    savanna(g, I.t, trees=False)
    zebra(g, 250, 1080, .5, I.t, kind='horse', coat='black', blink_seed=.2)
    zebra(g, 740, 1080, .5, I.t, face=-1, kind='horse', coat='stripes', blink_seed=1.4)
    lp = I.at('flies', .9)
    spots_a = [(170, 870), (220, 850), (280, 880), (320, 860), (150, 900), (250, 905), (300, 900)]
    for k, (fx, fy) in enumerate(spots_a):
        pk = clamp(lp * 2 - k * .12)
        if pk > 0:
            fly(g, fx, lerp(fy - 120, fy, ease_out(pk)), .7, I.t, seed=k)
    if lp > 0:
        fly(g, 760, lerp(760, 875, lp), .7, I.t, seed=3)
    fw = I.at('fewer', .6)
    if fw > 0:
        with g.at(740, 650, S(out_back(fw))):
            g.circle(0, 0, 70); g.fill(MINT)
            g.check(0, 0, 1.6, '#FFFFFF')
    label(g, 250, 1190, 'LOTS', I.at('landed', .5), 170, '#FFFFFF', 40)
    label(g, 740, 1190, 'FEWER!', fw, 200, YELLOW, 44)


def s10(g, u, I):         # scientists think stripes may confuse the flies' eyes
    g.ctx.rectangle(-200, -200, 1480, 2320); g.fill(CREAM)
    # a wobbly wall of stripes (the fly's close-up view)
    wob = I.at('confuse', 1.0)
    for k in range(-6, 30):
        x = -200 + k * 64
        g.ctx.move_to(x, -200)
        for yy in range(-200, 2201, 60):
            g.ctx.line_to(x + 18 * math.sin(yy * .008 + I.t * 2 * (.3 + wob)) * (.3 + wob), yy)
        g.ctx.line_to(x + 30, 2200)
        for yy in range(2200, -201, -60):
            g.ctx.line_to(x + 30 + 18 * math.sin(yy * .008 + I.t * 2 * (.3 + wob)) * (.3 + wob), yy)
        g.ctx.close_path(); g.fill(INK)
    g.ctx.rectangle(-200, -200, 1480, 2320); g.fill('#FFFFFF', .25)
    g.glow(CX, 880, 300, '#FFFFFF', .7)
    d = I.at('eyes', .6)
    fly(g, CX + 20 * math.sin(I.t * 2), 880 + 14 * math.sin(I.t * 3), 4.2, I.t, dizzy=max(d, wob * .6), seed=1)
    label(g, CX, 600, 'DIZZY!', I.at('confuse', .5), 220, YELLOW, 46)
    label(g, CX, 1190, 'SCIENTISTS THINK', I.at('think', .5), 380, '#FFFFFF', 38)


def s11(g, u, I):         # question: if you had stripes, what colour would they be?
    savanna(g, I.t)
    mascots.draw(g, 'pip', 200, 1060, 290, I.t, 'think')
    c = I.at('colour', .6)
    shift = int(I.t * 2) % len(RAINBOW)
    cols = RAINBOW[shift:] + RAINBOW[:shift]
    zebra(g, 640, 1130, .62, I.t, face=-1, seed=3, stripe_cols=cols if c > 0 else None, mood='happy' if c > 0 else 'smile')
    if c > 0:
        for k, col in enumerate(RAINBOW):
            a = k * TAU / 6 + I.t * .8
            with g.at(640 + math.cos(a) * 250, 700 + math.sin(a) * 60, S(out_back(clamp(c * 1.5 - k * .08)))):
                g.circle(0, 0, 28); g.fill(col)
                g.circle(0, 0, 28); g.stroke('#FFFFFF', 6)
    g.qmark(330, 640, 120 * S(out_back(I.at('what', .5))), '#FFFFFF')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
