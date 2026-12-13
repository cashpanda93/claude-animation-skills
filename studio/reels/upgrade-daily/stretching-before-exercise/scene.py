"""Upgrade Daily #14: Does stretching prevent injury? Visual zone y 560-1180, centre x 490, art inside x 100-900."""
import math
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
CORAL = '#FF9A7A'
INK = '#021A1C'
DEEP = '#0B3D42'
PANEL = '#0E4A50'
EDGE = '#1E6B6E'
PAPER = '#E8F1F2'
FIG = '#8FB3B8'
GREY = '#5E6B70'
OLIVE = '#7E8F5A'
PITCH = '#1F7A4C'
WARM = ('#F2B27A', '#E8907A', '#C9A0DC', '#F2D07A', '#9FD3C7')


# ---------------------------------------------------------------- helpers
@contextmanager
def sat(g, x, y, s=1.0, **kw):
    """g.at with the scale clamped (an out_back scale of 0 breaks cairo)."""
    with g.at(x, y, max(s, .002), **kw):
        yield g


def badge(g, I, level='STRONG', y=585, stem=None, line=None):
    """Small evidence badge: EVIDENCE: STRONG / MIXED / EARLY."""
    p = I.at(stem, .4, line) if stem else ease_out(prog(I.u, .25, .65))
    if p <= 0:
        return
    col = {'STRONG': TEAL, 'MIXED': GOLD, 'EARLY': CORAL}[level]
    with sat(g, CX, y, lerp(.7, 1, out_back(p)), alpha=clamp(p * 1.5)):
        g.rrect(-200, -30, 400, 60, 30)
        g.fill(INK, .85)
        g.rrect(-200, -30, 400, 60, 30)
        g.stroke(col, 4)
        g.circle(-168, 0, 10); g.fill(col)
        g.text(-150, 11, 'EVIDENCE: ', 30, '#FFFFFF', which='body', align='l')
        w = g.tw('EVIDENCE: ', 30, 'body')
        g.text(-150 + w, 11, level, 30, col, align='l')


# Poses for a faceless athlete silhouette; hip at (0, 0), y down, ~375 px tall at s=1, facing right.
STAND = dict(neck=(0, -150), head=(0, -205), eb=(-14, -78), hb=(-18, -8), ef=(14, -78), hf=(18, -8),
             kb=(-14, 85), fb=(-18, 170), kf=(14, 85), ff=(18, 170))
FOLD = dict(neck=(122, -72), head=(172, -96), eb=(140, -2), hb=(128, 72), ef=(156, 4), hf=(146, 80),
            kb=(26, 82), fb=(-6, 168), kf=(76, 76), ff=(150, 152))
JOG_A = dict(neck=(25, -148), head=(38, -202), eb=(62, -92), hb=(98, -128), ef=(-34, -92), hf=(-52, -40),
             kb=(-24, 82), fb=(-78, 150), kf=(72, 8), ff=(62, 95))
JOG_B = dict(neck=(25, -148), head=(38, -202), eb=(-34, -92), hb=(-52, -40), ef=(62, -92), hf=(98, -128),
             kb=(72, 8), fb=(62, 95), kf=(-24, 82), ff=(-78, 150))
BALANCE = dict(neck=(0, -150), head=(0, -205), eb=(-80, -138), hb=(-152, -150), ef=(80, -138), hf=(152, -150),
               kb=(0, 85), fb=(0, 170), kf=(58, 36), ff=(30, 112))


def mix(pa, pb, f):
    return {k: (lerp(pa[k][0], pb[k][0], f), lerp(pa[k][1], pb[k][1], f)) for k in pa}


def figure(g, x, y, s, P, col=FIG, a=1.0):
    """A faceless athlete silhouette with thick rounded limbs and a sneaker on each foot."""
    back = shade(col, -.2)
    cx = g.ctx

    def limb(p0, p1, p2, c, w):
        cx.move_to(*p0); cx.line_to(*p1); cx.line_to(*p2)
        cx.set_line_join(1)
        g.stroke(c, w)

    def shoe(p, c):
        g.ellipse(p[0] + 10, p[1] + 4, 26, 13); g.fill(c)

    with sat(g, x, y, s, alpha=a):
        nk = P['neck']
        sh = (nk[0] * .9, nk[1] * .9)
        limb(sh, P['eb'], P['hb'], back, 26)
        limb((0, 0), P['kb'], P['fb'], back, 34)
        shoe(P['fb'], shade(TEAL, -.25))
        cx.move_to(0, 0); cx.line_to(*nk); g.stroke(col, 64)
        g.circle(P['head'][0], P['head'][1], 36); g.fill(col)
        limb((0, 0), P['kf'], P['ff'], col, 34)
        shoe(P['ff'], TEAL)
        limb(sh, P['ef'], P['hf'], col, 26)


def shield(g, x, y, s, col=TEAL, a=.25, crack=0.0, t=0.0):
    with sat(g, x, y, s):
        cx = g.ctx

        def path():
            cx.move_to(0, -170); cx.curve_to(60, -130, 110, -130, 150, -140); cx.line_to(150, 10)
            cx.curve_to(150, 110, 60, 160, 0, 192); cx.curve_to(-60, 160, -150, 110, -150, 10)
            cx.line_to(-150, -140); cx.curve_to(-110, -130, -60, -130, 0, -170); cx.close_path()
        path(); g.fill(col, a)
        path(); g.stroke(col, 8, .9)
        if crack > 0:
            pts = [(x + 85 + (0 if x < 0 else 0), y) for x, y in ((18, -150), (-12, -96), (26, -34), (-16, 34), (14, 104), (-4, 140))]
            n = max(2, int(len(pts) * crack + .99))
            g.poly(pts[:n], close=False); g.stroke(GOLD, 9)


def study_card(g, x, y, s, col=PAPER, top=TEAL):
    with sat(g, x, y, s):
        g.rrect(-45, -58, 90, 116, 12); g.fill(col, .95)
        g.rrect(-30, -40, 60, 9, 4); g.fill(top)
        for k in range(3):
            g.rrect(-30, -18 + k * 16, 60 - k * 12, 7, 3); g.fill(FIG)
        g.circle(0, 36, 10); g.fill(GREY)


def recruit(g, x, y, s, a=1.0):
    """Faceless head-and-shoulders figure in an olive cap; (x, y) = base centre."""
    with sat(g, x, y, s, alpha=a):
        g.ctx.move_to(-80, 0); g.ctx.curve_to(-80, -80, -50, -100, 0, -100)
        g.ctx.curve_to(50, -100, 80, -80, 80, 0); g.ctx.close_path(); g.fill(shade(OLIVE, -.15))
        g.circle(0, -145, 48); g.fill('#C9A27E')
        g.ctx.arc(0, -150, 52, math.pi, math.tau)
        g.fill(OLIVE)
        g.rrect(-60, -156, 120, 14, 7); g.fill(shade(OLIVE, -.25))


def dumbbell(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-110, -12, 220, 24, 10); g.fill('#B8C4C6')
        for side in (-1, 1):
            g.rrect(side * 110 - 22, -70, 44, 140, 14); g.fill('#5E6B70')
            g.rrect(side * 150 - 16, -50, 32, 100, 12); g.fill('#7C8A90')


def ball(g, x, y, r, rot=0.0):
    with sat(g, x, y, 1, rot=rot):
        g.circle(0, 0, r); g.fill('#FFFFFF')
        g.circle(0, 0, r); g.stroke(INK, 3)
        g.poly([(math.cos(k * 1.2566 - 1.5708) * r * .38, math.sin(k * 1.2566 - 1.5708) * r * .38) for k in range(5)])
        g.fill(INK)
        for k in range(5):
            ang = k * 1.2566 - 1.5708
            g.circle(math.cos(ang) * r * .85, math.sin(ang) * r * .85, r * .2); g.fill(INK)


def stopwatch(g, x, y, r, frac, col=GOLD):
    g.rrect(x - 18, y - r - 34, 36, 26, 8); g.fill('#B8C4C6')
    g.circle(x, y, r); g.fill('#071F22')
    g.circle(x, y, r); g.stroke('#FFFFFF', 7, .85)
    if frac > 0:
        g.ctx.move_to(x, y); g.ctx.arc(x, y, r - 14, -math.pi / 2, -math.pi / 2 + math.tau * clamp(frac)); g.ctx.close_path()
        g.fill(col, .35)
    ang = -math.pi / 2 + math.tau * frac
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * (r - 20), y + math.sin(ang) * (r - 20)); g.stroke(col, 8)
    g.circle(x, y, 9); g.fill('#FFFFFF')


def jog_pose(t):
    return mix(JOG_A, JOG_B, .5 + .5 * math.sin(t * 6))


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: a cracked shield around an athlete in a hamstring stretch, Volt thinking
    g.glow(380, 880, 300, TEAL, .18)
    shield(g, 380, 880, 1.45, TEAL, .2, crack=1.0)
    figure(g, 315, 905, .76, FOLD, PAPER)
    g.qmark(650, 660, 110, GOLD, a=.75 + .25 * math.sin(I.t * 4))
    mascots.draw(g, 'volt', 790, 960, 290, I.t, 'think')
    badge(g, I, 'MIXED', stem='protect')


def s1(g, u, I):          # rows of faceless recruits in caps fill in: 1,538 RECRUITS, 12 WEEKS
    p = max(ease(prog(u, 0, .7)), .001)
    for j in range(18):
        q = clamp(p * 2.2 - j * .06)
        r, c = divmod(j, 6)
        recruit(g, 170 + c * 128 + (r % 2) * 20, 800 + r * 120, .5 * out_back(q))
    with sat(g, 320, 1130, out_back(I.at('fifteen', .5))):
        g.pill(0, 0, 290, 62, GOLD, '1,538 RECRUITS', INK, 28)
    with sat(g, 690, 1130, out_back(I.at('followed', .5))):
        g.pill(0, 0, 230, 62, PANEL, '12 WEEKS', '#FFFFFF', 28)
    badge(g, I, 'STRONG', stem='trial')


def s2(g, u, I):          # two panels: STRETCH (athlete folds, 20 s timer) vs NO STRETCH (athlete stands)
    for k, (lab, col) in enumerate((('STRETCH', TEAL), ('NO STRETCH', GREY))):
        x0 = 120 + k * 390
        q = ease_out(prog(u, k * .1, .4 + k * .1))
        with sat(g, x0 + 175, 900, lerp(.85, 1, q), alpha=clamp(q * 1.5 + .1)):
            g.card(-175, -230, 350, 430, DEEP, 30, border=EDGE)
        if k == 0:
            f = ease(prog(u, 0, .5))
            figure(g, x0 + 140, 900, .62, mix(STAND, FOLD, f), PAPER, a=clamp(q * 2))
            stopwatch(g, x0 + 285, 740, 40, (I.t * .25) % 1)
            g.text(x0 + 285, 815, '20 s', 26, GOLD)
        else:
            figure(g, x0 + 175, 900, .62, STAND, FIG, a=clamp(q * 2))
        with sat(g, x0 + 175, 1060, out_back(clamp(q * 1.3))):
            g.pill(0, 0, 250, 56, col, lab, INK if k == 0 else '#FFFFFF', 26)
    with sat(g, CX, 1140, out_back(I.at('session', .5))):
        g.pill(0, 0, 330, 54, PANEL, 'BOTH WARMED UP', '#FFFFFF', 24)
    badge(g, I, 'STRONG', stem='half')


def s3(g, u, I):          # injury bars: STRETCH vs NO STRETCH nearly equal
    base, H = 1070, 330
    p = ease(prog(u, 0, .5))
    for j, (lab, col, frac) in enumerate((('STRETCH', TEAL, .95), ('NO STRETCH', GREY, 1.0))):
        x = 320 + j * 340
        hh = H * frac * max(p, .02)
        g.rrect(x - 95, base - hh, 190, hh, 24); g.fill(col)
        g.text(x, base + 48, lab, 28, '#FFFFFF', which='body')
    g.ctx.move_to(150, base); g.ctx.line_to(830, base); g.stroke('#FFFFFF', 4, .6)
    g.text(CX, 690, 'INJURY RISK', 26, '#FFFFFF', which='body', a=.8)
    q = I.at('almost', .5)
    if q > 0:
        g.ctx.move_to(200, base - H * .95); g.ctx.line_to(lerp(200, 780, q), base - H * .95)
        g.stroke(GOLD, 5, .9, dash=[14, 10])
    with sat(g, CX, base - H - 50, out_back(q)):
        g.pill(0, 0, 300, 60, GOLD, 'ABOUT THE SAME', INK, 28)
    badge(g, I, 'STRONG', stem='injury')


def s4(g, u, I):          # a review document under a magnifier, stamped TOO LITTLE EVIDENCE
    p = ease_out(prog(u, 0, .4))
    with sat(g, 400, 890, lerp(.9, 1, p), rot=-.04):
        g.rrect(-200, -240, 400, 480, 24); g.fill(PAPER)
        g.rrect(-150, -195, 220, 22, 8); g.fill(TEAL)
        for k in range(9):
            g.rrect(-150, -140 + k * 38, 300 - (k % 3) * 50, 14, 6); g.fill(FIG)
        g.text(0, 200, 'STRETCHING vs INJURY', 22, INK, which='body')
    mx = lerp(300, 520, .5 + .5 * math.sin(I.t * 1.6))
    my = 840 + 40 * math.cos(I.t * 1.6)
    g.circle(mx, my, 80); g.fill('#FFFFFF', .12)
    g.circle(mx, my, 80); g.stroke(GOLD, 12)
    g.ctx.move_to(mx + 56, my + 56); g.ctx.line_to(mx + 120, my + 120); g.stroke(GOLD, 20)
    q = I.at('little', .5)
    with sat(g, 600, 1050, lerp(1.6, 1, out_back(q)), rot=-.12, alpha=clamp(q * 2)):
        g.rrect(-220, -46, 440, 92, 14); g.fill(INK, .6)
        g.rrect(-220, -46, 440, 92, 14); g.stroke(CORAL, 7)
        g.text(0, 14, 'TOO LITTLE EVIDENCE', 32, CORAL)
    with sat(g, 760, 720, out_back(I.at('review', .5))):
        g.pill(0, 0, 160, 56, PANEL, 'CDC', '#FFFFFF', 28)
    badge(g, I, 'MIXED', stem='found')


def s5(g, u, I):          # 25 trial cards: 25 TRIALS, ~26,600 PEOPLE
    p = max(ease(prog(u, 0, .7)), .001)
    for j in range(25):
        q = clamp(p * 1.8 - j * .03)
        r, c = divmod(j, 5)
        study_card(g, 230 + c * 130, 700 + r * 82, .62 * out_back(q), PAPER, (TEAL, GOLD, CORAL)[j % 3])
    with sat(g, 320, 1135, out_back(I.at('twentyfive', .5))):
        g.pill(0, 0, 250, 60, GOLD, '25 TRIALS', INK, 28)
    with sat(g, 680, 1135, out_back(I.at('review', .5))):
        g.pill(0, 0, 300, 60, PANEL, '~26,600 PEOPLE', '#FFFFFF', 26)
    badge(g, I, 'STRONG', stem='bigger')


def risk_bars(g, u, I, stage):
    """CONTROL / STRETCH / STRENGTH / BALANCE injury-risk bars; stage reveals the next bar."""
    base, H = 1060, 330
    vals = (('CONTROL', GREY, 1.0), ('STRETCH', CORAL, .96), ('STRENGTH', TEAL, .32), ('BALANCE', TEAL, .55))
    g.text(160, 655, 'INJURY RISK', 24, '#FFFFFF', which='body', a=.8, align='l')
    for j, (lab, col, frac) in enumerate(vals):
        x = 205 + j * 190
        if j <= stage:
            grow = ease(prog(u, 0, .5)) if j == stage else 1.0
            hh = H * frac * max(grow, .02)
            focus = j == stage or (stage == 0 and j == 1)
            g.rrect(x - 70, base - hh, 140, hh, 20); g.fill(col, 1 if focus or j == 0 else .5)
        else:
            g.rrect(x - 70, base - H * frac, 140, H * frac, 20); g.stroke('#FFFFFF', 3, .25, dash=[10, 10])
        g.text(x, base + 44, lab, 23, '#FFFFFF', which='body', a=1 if j <= stage else .4)
    g.ctx.move_to(120, base); g.ctx.line_to(880, base); g.stroke('#FFFFFF', 4, .6)
    if stage >= 2:
        dumbbell(g, 585, base - 50, .3)
    if stage >= 3:
        g.ctx.move_to(730, base - 40); g.ctx.line_to(820, base - 40); g.stroke('#FFFFFF', 8)
        g.circle(775, base - 26, 14); g.fill('#FFFFFF')


def s6(g, u, I):          # STRETCH bar matches CONTROL: NO EFFECT
    risk_bars(g, u, I, 1)
    with sat(g, 395, 1060 - 330 * .96 - 50, out_back(I.at('protective', .5))):
        g.pill(0, 0, 220, 58, CORAL, 'NO EFFECT', INK, 28)
    badge(g, I, 'STRONG', stem='showed')


def s7(g, u, I):          # STRENGTH bar grows to under a third
    risk_bars(g, u, I, 2)
    with sat(g, 585, 1060 - 330 * .32 - 50, out_back(I.at('cut', .5))):
        g.pill(0, 0, 180, 58, TEAL, '< 1/3', INK, 30)
    badge(g, I, 'MIXED', stem='strength')


def s8(g, u, I):          # BALANCE bar grows to about half
    risk_bars(g, u, I, 3)
    with sat(g, 775, 1060 - 330 * .55 - 50, out_back(I.at('roughly', .5))):
        g.pill(0, 0, 170, 58, TEAL, '~1/2', INK, 30)
    badge(g, I, 'MIXED', stem='balance')


def s9(g, u, I):          # a soccer pitch with a jogging player and drill chips: RUN / JUMP / STRENGTH / BALANCE
    g.rrect(120, 650, 760, 400, 30); g.fill(PITCH)
    g.rrect(120, 650, 760, 400, 30); g.stroke('#FFFFFF', 5, .6)
    g.ctx.move_to(CX, 650); g.ctx.line_to(CX, 1050); g.stroke('#FFFFFF', 4, .5)
    g.circle(CX, 850, 80); g.stroke('#FFFFFF', 4, .5)
    xr = lerp(260, 560, ease(prog(u, 0, 1)))
    figure(g, xr, 860, .55, jog_pose(I.t), PAPER)
    ball(g, xr + 110, 980, 30, I.t * 4)
    cones = [(640, 1010), (720, 960), (800, 1010)]
    for x, y in cones:
        g.poly([(x - 18, y + 16), (x + 18, y + 16), (x, y - 24)]); g.fill(GOLD)
    for k, (lab, stem) in enumerate((('RUN', 'running'), ('JUMP', 'jumps'), ('STRENGTH', 'strength'), ('BALANCE', 'balance'))):
        with sat(g, 200 + k * 193, 1120, out_back(I.at(stem, .5))):
            g.pill(0, 0, 178, 56, TEAL if k % 2 == 0 else GOLD, lab, INK, 23)
    badge(g, I, 'STRONG', stem='soccer')


def s10(g, u, I):         # WITHOUT vs WITH the warm-up: -30%
    base, H = 1060, 330
    p = ease(prog(u, 0, .5))
    for j, (lab, col, frac) in enumerate((('USUAL WARM-UP', GREY, 1.0), ('MOVING WARM-UP', TEAL, .70))):
        x = 300 + j * 380
        hh = H * frac * max(p, .02)
        g.rrect(x - 95, base - hh, 190, hh, 24); g.fill(col)
        g.text(x, base + 48, lab, 26, '#FFFFFF', which='body')
    g.ctx.move_to(150, base); g.ctx.line_to(830, base); g.stroke('#FFFFFF', 4, .6)
    ball(g, 680, base - 50, 30, I.t)
    q = I.at('thirty', .5)
    if q > 0:
        g.arrow(420, base - H + 30, 520, base - H * .7 - 20, GOLD, 8, 26, a=q)
    with sat(g, 680, base - H * .7 - 64, out_back(q)):
        g.pill(0, 0, 160, 62, GOLD, '-30%', INK, 32)
    with sat(g, 300, 690, out_back(I.at('six', .5))):
        g.pill(0, 0, 360, 56, PANEL, '6 TRIALS, 6,344 PLAYERS', '#FFFFFF', 23)
    badge(g, I, 'STRONG', stem='across')


def s11(g, u, I):         # a 0-100 soreness scale: STRETCH and NO STRETCH markers almost touching
    x0, x1, y = 160, 820, 900
    g.text(CX, 760, 'NEXT-DAY SORENESS (0-100)', 26, '#FFFFFF', which='body', a=.85)
    g.rrect(x0, y - 22, x1 - x0, 44, 22)
    g.paint(g.lgrad(x0, 0, x1, 0, [(0, TEAL), (.5, GOLD), (1, CORAL)]))
    for v in (0, 50, 100):
        g.text(lerp(x0, x1, v / 100), y + 70, str(v), 24, '#FFFFFF', which='body', a=.7)
    p = ease(prog(u, 0, .6))
    for v, lab, col, up in ((41, 'NO STRETCH', '#FFFFFF', True), (40, 'STRETCH', TEAL, False)):
        x = lerp(x0, lerp(x0, x1, v / 100), p)
        if up:
            g.poly([(x - 18, y - 52), (x + 18, y - 52), (x, y - 26)]); g.fill(col)
            g.text(x + 30, y - 66, lab, 24, col, which='body', align='l')
        else:
            g.poly([(x - 18, y + 52), (x + 18, y + 52), (x, y + 26)]); g.fill(col)
            g.text(x - 30, y + 118, lab, 24, col, which='body', align='r')
    with sat(g, CX, 1100, out_back(I.at('barely', .5))):
        g.pill(0, 0, 340, 62, GOLD, '~1 POINT APART', INK, 28)
    badge(g, I, 'STRONG', stem='stretching')


def s12(g, u, I):         # a long-hold stopwatch past 60 s beside a strength meter that dips slightly
    f = ease(prog(u, 0, .7)) * 1.25
    figure(g, 250, 900, .55, FOLD, PAPER)
    stopwatch(g, 300, 1060, 62, min(f, 1) if f < 1 else 1 + (f - 1), GOLD)
    with sat(g, 420, 1060, out_back(I.at('long', .5))):
        g.pill(60, 0, 140, 50, GOLD, '60 s+', INK, 26)
    bx, by, bw, bh = 640, 700, 130, 380
    g.rrect(bx, by, bw, bh, 24); g.fill(DEEP)
    g.rrect(bx, by, bw, bh, 24); g.stroke(EDGE, 5)
    lvl = 1 - .07 * I.at('sap', .8)
    g.rrect(bx + 12, by + 12 + (bh - 24) * (1 - lvl * .92), bw - 24, (bh - 24) * lvl * .92, 16); g.fill(TEAL)
    g.ctx.move_to(bx - 20, by + 12 + (bh - 24) * .08); g.ctx.line_to(bx + bw + 20, by + 12 + (bh - 24) * .08)
    g.stroke('#FFFFFF', 3, .6, dash=[10, 8])
    g.text(bx + bw / 2, by + bh + 46, 'STRENGTH', 24, '#FFFFFF', which='body', a=.85)
    with sat(g, 760, 660, out_back(I.at('little', .5))):
        g.pill(0, 0, 220, 56, GOLD, 'SMALL DIP', INK, 26)
    badge(g, I, 'MIXED', stem='holds')


def s13(g, u, I):         # left: athlete with a growing range-of-motion arc and a check; right: cracked shield with a cross
    g.card(110, 650, 380, 440, DEEP, 30, border=EDGE)
    g.card(510, 650, 380, 440, DEEP, 30, border=EDGE)
    f = ease(prog(u, 0, .6))
    figure(g, 260, 920, .55, mix(STAND, FOLD, .6 + .4 * f), PAPER)
    g.ctx.arc(260, 920, 150, -math.pi / 2, -math.pi / 2 + lerp(.3, 1.2, f)); g.stroke(TEAL, 10, .9)
    with sat(g, 300, 1040, out_back(I.at('flexibility', .5))):
        g.pill(0, 0, 250, 56, TEAL, 'FLEXIBILITY', INK, 25)
    g.check(420, 720, .9, TEAL)
    q = I.at('shield', .5)
    shield(g, 700, 860, .8, TEAL, .2, crack=clamp(.3 + q))
    with sat(g, 700, 1040, out_back(I.at('injury', .5))):
        g.pill(0, 0, 270, 56, GREY, 'INJURY SHIELD', '#FFFFFF', 25)
    with sat(g, 820, 720, out_back(q)):
        g.cross(0, 0, .9, CORAL)
    badge(g, I, 'STRONG', stem='builds')


def s14(g, u, I):         # the question: STRETCH FIRST vs MOVE FIRST cards, Volt thinking, Not medical advice
    for k, (lab, col) in enumerate((('STRETCH FIRST', GOLD), ('MOVE FIRST', TEAL))):
        x0 = 120 + k * 390
        g.card(x0, 640, 350, 340, DEEP, 30, border=col)
        if k == 0:
            figure(g, x0 + 140, 840, .5, mix(STAND, FOLD, .5 + .5 * math.sin(I.t * 1.5)), PAPER)
        else:
            figure(g, x0 + 175, 840, .5, jog_pose(I.t), PAPER)
        g.pill(x0 + 175, 940, 270, 52, col, lab, INK, 24)
    mascots.draw(g, 'volt', CX, 1085, 180, I.t, 'think')
    g.qmark(600, 1060, 80, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14))}
