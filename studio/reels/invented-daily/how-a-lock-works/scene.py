"""Invented Daily #16: How a pin tumbler lock works. Visual zone y 520-1180, centre x 490.

Explains how the lock works with its own key only; nothing here shows opening a lock any other way."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

OR = '#FF8A1F'
CY = '#3DE8FF'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SIL = '#1E3046'
DARK = '#0B1320'
PAPER = '#F5EEDC'
STEEL = '#B9C4CF'
BRASS = '#E8B04A'
WOOD = '#9A6A3A'
KEYC = '#D3DCE4'

# ------------------------------------------------------------------ lock geometry (local units)
XL, XR = -340, 340          # body extent
HT = -300                   # housing top
PB = 150                    # plug bottom
KW0, KW1 = 30, 132          # keyway slot
REST = 112                  # key pin bottom with no key
PX = (-220, -110, 0, 110, 220)
RIGHT = (70, 45, 88, 55, 76)        # key pin lengths = the right key's cut depths
WRONG = (70, 72, 88, 30, 76)        # a different key: two cuts wrong
DRV = 80                    # driver pin length
PW = 40                     # pin width


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def dur(I):
    st = I.spec['starts']
    return (st[I.k + 1] - st[I.k]) if I.k + 1 < len(st) else 4.0


def profile(cuts):
    """Key blade top edge in key-local x (0 = fully inserted alignment)."""
    pts = [(XL - 60, KW0 + 4), (XL + 30, KW0 + 4)]
    for i, (x, c) in enumerate(zip(PX, cuts)):
        pts += [(x - 13, c), (x + 13, c)]
        if i < len(PX) - 1:
            pk = max(KW0 + 4, min(c, cuts[i + 1]) - 14)
            pts.append(((x + PX[i + 1]) / 2, pk))
    pts += [(PX[-1] + 46, KW0 + 8), (PX[-1] + 92, KW1 - 26), (PX[-1] + 98, KW1 - 4)]
    return pts


def blade_top(pts, xk):
    if xk < pts[0][0] or xk > pts[-1][0]:
        return None
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= xk <= x1:
            return lerp(y0, y1, (xk - x0) / max(1e-6, x1 - x0))
    return None


def spring(g, x, y0, y1, a=1.0, w=36, col='#D7DEE6'):
    n = 9
    cx = g.ctx
    cx.move_to(x, y0)
    for k in range(1, n + 1):
        yy = lerp(y0, y1, k / (n + 1))
        cx.line_to(x + (w / 2 if k % 2 else -w / 2), yy)
    cx.line_to(x, y1)
    g.stroke(col, 5, a)


def key_shape(g, cuts, dx, a=1.0, col=KEYC, bow=True):
    pts = profile(cuts)
    poly = [(x + dx, y) for x, y in pts] + [(pts[-1][0] + dx, KW1 - 2), (XL - 60 + dx, KW1 - 2)]
    g.poly(poly)
    g.paint(g.lgrad(0, KW0, 0, KW1, [(0, shade(col, .15)), (1, shade(col, -.15))]), keep=True)
    g.stroke(shade(col, -.4), 3, a)
    g.rrect(XL - 40 + dx, 84, PX[-1] - XL + 60, 6, 3); g.fill(shade(col, -.25), .6 * a)      # groove
    if bow:
        bx = XL - 150 + dx
        g.rrect(bx + 40, KW0 + 2, 90, KW1 - KW0 - 4, 10); g.fill(shade(col, -.05))
        g.circle(bx, 80, 95); g.paint(g.rgrad(bx - 25, 55, 110, [(0, shade(col, .2)), (1, shade(col, -.2))]), keep=True)
        g.stroke(shade(col, -.4), 3)
        g.circle(bx - 20, 80, 26); g.fill(DARK)


def lock(g, cx, cy, s, t, key=None, key_in=1.0, shear=0.0, bad=0.0, gaps=0.0, plug_glow=0.0,
         pins=1.0, drop=None, spring_wiggle=0.0, a=1.0, lift=None):
    """Side cutaway. key: tuple of cut depths or None. Returns list of (x, pin_bottom) in local units."""
    dx = -(1 - key_in) * 760
    out = []
    with sat(g, cx, cy, s, alpha=a):
        g.shadow(0, PB + 24, 380, 22, .4)
        # housing
        g.rrect(XL, HT, XR - XL, -HT + 6, 28)
        g.paint(g.lgrad(0, HT, 0, 0, [(0, '#2A3E56'), (1, '#1B2B3E')]))
        g.rrect(XL, HT, XR - XL, -HT + 6, 28); g.stroke('#4A6684', 4)
        # plug
        g.rrect(XL, 0, XR - XL, PB, 22)
        g.paint(g.lgrad(0, 0, 0, PB, [(0, '#5A7A9A'), (1, '#33506E')]))
        if plug_glow > 0:
            g.glow(0, 75, 360, CY, .25 * plug_glow)
            g.rrect(XL, 0, XR - XL, PB, 22); g.stroke(CY, 7, plug_glow)
        g.rrect(XL, KW0, XR - XL - 30, KW1 - KW0, 10); g.fill('#0D1828')          # keyway
        # chambers
        for x in PX:
            g.rrect(x - PW / 2 - 5, HT + 14, PW + 10, -HT - 14 + KW0, 8); g.fill('#0D1828')
        if key is not None and key_in > 0:
            with g.clip_rect(XL - 400, KW0 - 4, XR - XL + 400, KW1 - KW0 + 10, 0):
                key_shape(g, key, dx, bow=False)
        pts = profile(key) if key is not None and key_in > 0 else None
        for i, x in enumerate(PX):
            L = RIGHT[i]
            bot = REST
            if pts:
                bt = blade_top(pts, x - dx)
                if bt is not None:
                    bot = min(REST, bt)
            if lift is not None:
                bot = lerp(REST, L, lift[i])
            if drop is not None:
                pd = drop[i]
                if pd <= 0:
                    continue
                off = (1 - ease(pd)) * -260
            else:
                off = 0
            top = bot - L + off
            dtop = top - DRV
            pa = pins
            out.append((x, bot))
            # spring
            wig = spring_wiggle * 6 * math.sin(t * 9 + i)
            spring(g, x, HT + 16, dtop + wig * .3, pa)
            # driver pin
            crossing = top > 2
            dcol = mix('#C9D4DE', RED, bad if crossing else 0)
            g.rrect(x - PW / 2, dtop, PW, DRV, 8)
            g.paint(g.lgrad(x - PW / 2, 0, x + PW / 2, 0, [(0, shade(dcol, .2)), (1, shade(dcol, -.25))]))
            # key pin (pointed tip)
            g.poly([(x - PW / 2, top + 4), (x + PW / 2, top + 4), (x + PW / 2, bot + off - 14),
                    (x, bot + off), (x - PW / 2, bot + off - 14)])
            g.paint(g.lgrad(x - PW / 2, 0, x + PW / 2, 0, [(0, shade(BRASS, .2)), (1, shade(BRASS, -.25))]))
            g.rrect(x - PW / 2, top, PW, 8, 4); g.fill(shade(BRASS, .25))
            if gaps > 0 and abs(top) < 3:
                g.glow(x, 0, 60, GREEN, .5 * gaps)
                g.sparkle(x, 0, 16, '#FFFFFF', gaps)
            if bad > 0 and crossing:
                g.glow(x, 0, 70, RED, .45 * bad)
        if shear > 0:
            x1 = lerp(XL - 30, XR + 30, ease(shear))
            g.glow((XL + x1) / 2, 0, (x1 - XL) * .55, OR, .25 * shear)
            g.ctx.move_to(XL - 30, 0); g.ctx.line_to(x1, 0)
            g.stroke(OR, 7, shear, dash=[26, 16])
        if key is not None and key_in > 0:
            with g.clip_rect(XL - 600, -200, 600, 400, 0):
                key_shape(g, key, dx)
    return out


def front(g, cx, cy, r, t, rot=0.0, key=True, blocked=0.0, a=1.0, glow=0.0):
    """Front face of the cylinder: ring, plug, keyway, key head; rot in radians."""
    with sat(g, cx, cy, 1, alpha=a):
        g.shadow(0, r + 30, r * .9, 20, .4)
        g.circle(0, 0, r)
        g.paint(g.rgrad(-r * .3, -r * .3, r * 1.3, [(0, '#8C9AA8'), (1, '#3A4654')]), keep=True)
        g.stroke('#20303F', 6)
        g.circle(0, 0, r * .62)
        g.paint(g.rgrad(-r * .2, -r * .2, r * .8, [(0, '#D8B260'), (1, '#9A7228')]))
        if glow > 0:
            g.circle(0, 0, r * .62); g.stroke(CY, 8, glow)
        if blocked > 0:
            g.rrect(-r * .1, -r * .78, r * .2, r * .34, 8); g.fill(RED, blocked)
            g.glow(0, -r * .62, r * .3, RED, .5 * blocked)
        with g.at(0, 0, 1, rot=rot):
            cxx = g.ctx
            cxx.move_to(-r * .05, -r * .42); cxx.line_to(r * .05, -r * .42); cxx.line_to(r * .08, r * .1)
            cxx.line_to(r * .03, r * .14); cxx.line_to(r * .05, r * .42); cxx.line_to(-r * .05, r * .42)
            cxx.line_to(-r * .08, -r * .05); cxx.close_path(); g.fill('#0D1828')
            if key:
                g.rrect(-r * .1, -r * .5, r * .2, r * 1.0, r * .06); g.fill(KEYC)
                g.rrect(-r * .1, -r * .5, r * .2, r * 1.0, r * .06); g.stroke('#6B7885', 3)
                g.rrect(-r * .36, -r * .9, r * .72, r * .5, r * .2)
                g.paint(g.lgrad(0, -r * .9, 0, -r * .4, [(0, '#EEF3F7'), (1, '#9AA6B2')]))
                g.circle(0, -r * .68, r * .09); g.fill(DARK)


def door(g, x, y, t, bolt=0.0, a=1.0):
    """Door edge with a bolt that slides back (bolt 0 = out, 1 = retracted). Lock face centre at (x, y)."""
    with sat(g, 0, 0, 1, alpha=a):
        g.rrect(x - 330, y - 360, 520, 720, 20)
        g.paint(g.lgrad(x - 330, 0, x + 190, 0, [(0, '#6B4A2E'), (1, '#4A321F')]))
        g.rrect(x + 150, y + 150, 300, 70, 10); g.fill('#2A3B52')
        bx = x + 190 + lerp(150, 0, ease(bolt))
        g.rrect(x + 140, y + 160, bx - x - 120, 50, 10)
        g.paint(g.lgrad(0, y + 160, 0, y + 210, [(0, '#D7DEE6'), (1, '#8E9AA6')]))


def silhouette(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0, hat=False):
    """Faceless figure, feet at (x, y)."""
    s = h / 600
    cx = g.ctx
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 110, 16, .3)
        for side in (-1, 1):
            g.rrect(side * 34 - 24, -230, 48, 230, 20); g.fill(shade(col, -.25))
        for side in (-1, 1):
            rot = .12 if side < 0 else -.12 - arm
            with g.at(side * 96, -420, 1, rot=rot):
                g.rrect(-24, 0, 48, 210, 24); g.fill(shade(col, .08))
                g.circle(0, 214, 24); g.fill(shade(col, .15))
        cx.new_path()
        cx.move_to(-70, -455)
        cx.curve_to(-110, -450, -118, -420, -118, -380)
        cx.line_to(-110, -215); cx.line_to(110, -215); cx.line_to(118, -380)
        cx.curve_to(118, -420, 110, -450, 70, -455)
        cx.close_path()
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)
        if hat:
            g.rrect(-95, -598, 190, 22, 10); g.fill(shade(col, -.3))
            g.rrect(-60, -700, 120, 110, 12); g.fill(shade(col, -.3), keep=True); g.stroke(rim, 3, .5)


# ------------------------------------------------------------------ shots
LCX, LCY, LS = 560, 920, .84


def s0(g, u, I):          # poster: key fully in, every gap on the glowing shear line, ruler marks
    lock(g, LCX, LCY, LS, I.t, key=RIGHT, key_in=1, shear=1, gaps=.6 + .4 * math.sin(I.t * 3) ** 2)
    # ruler with a height number over each cut
    yr = LCY - HT * -LS - 40
    x0r, wr = LCX + XL * LS, (XR - XL) * LS
    g.rrect(x0r, yr - 70, wr, 62, 8); g.fill(GOLD, .95)
    for k in range(29):
        xx = x0r + 10 + k * (wr - 20) / 28
        g.ctx.move_to(xx, yr - 70); g.ctx.line_to(xx, yr - 70 + (20 if k % 4 == 0 else 11)); g.stroke(DARK, 3)
    for i, x in enumerate(PX):
        p = 1.0 + .08 * max(0.0, math.sin(I.t * 4 - i * .7))
        with sat(g, LCX + x * LS, yr - 24, p):
            g.text(0, 0, str(9 - RIGHT[i] // 12), 38, DARK, which='body')
        if p > 0:
            g.ctx.move_to(LCX + x * LS, yr - 2); g.ctx.line_to(LCX + x * LS, LCY - 6)
            g.stroke(OR, 3, .5 * clamp(p), dash=[8, 8])
    with sat(g, 520, 1160, out_back(I.at('ruler', .45))):
        g.pill(0, 0, 230, 58, OR, 'RULER!', DARK, 30, glow=OR)
    gizmo(g, 850, 1120, 110, I.t, 'wow', look=(-1, -.4))


def s1(g, u, I):          # the plug
    pf = ease(prog(u, 0, .7))
    pc = ease(prog(u, .5, 1.3))
    front(g, lerp(490, 210, pc), lerp(860, 640, pc), lerp(240, 110, pc), I.t, key=False,
          glow=I.at('plug', .5))
    if pc > 0:
        lock(g, LCX + 40, 930, .78, I.t, a=pc, plug_glow=I.at('plug', .6))
    with sat(g, 600, 1180, out_back(I.at('plug', .45))):
        g.pill(0, 0, 220, 62, CY, 'PLUG', DARK, 32, glow=CY)
    with sat(g, 720, 600, out_back(I.at('cylinder', .45))):
        g.pill(0, 0, 260, 54, PAPER, 'IT TURNS', DARK, 26)
    _ = pf


def s2(g, u, I):          # pin stacks: key pin + driver pin
    d = dur(I)
    drop = [clamp((u - .1 - i * .22) / .5) for i in range(5)]
    lock(g, 520, 900, .9, I.t, drop=drop)
    pk = out_back(I.at('key', .45))
    with sat(g, 230, 1170, pk):
        g.pill(0, 0, 220, 54, BRASS, 'KEY PIN', DARK, 26)
    if pk > 0:
        g.arrow(300, 1140, 520 - 110 * .9 - 10, 900 + 70 * .9, BRASS, 7, 22, a=pk)
    pd = out_back(I.at('driver', .45))
    with sat(g, 760, 580, pd):
        g.pill(0, 0, 260, 54, '#C9D4DE', 'DRIVER PIN', DARK, 26)
    if pd > 0:
        g.arrow(740, 612, 520 + 110 * .9 + 18, 900 - 70 * .9, '#C9D4DE', 7, 22, a=pd)
    _ = d


def s3(g, u, I):          # springs push down (zoom on two chambers)
    lock(g, 520, 1010, 1.38, I.t, spring_wiggle=1)
    for k, x in enumerate((-110, 0)):
        a = .5 + .5 * math.sin(I.t * 6 + k)
        g.arrow(520 + x * 1.38 + 62, 560, 520 + x * 1.38 + 62, 640, OR, 8, 24, a=a)
    with sat(g, 250, 600, out_back(I.at('springs', .45))):
        g.pill(0, 0, 240, 58, OR, 'SPRINGS', DARK, 30, glow=OR)
    with sat(g, 250, 1150, out_back(I.at('down', .45))):
        g.pill(0, 0, 260, 56, PAPER, 'PUSH DOWN', DARK, 26)


def s4(g, u, I):          # no key: driver pins reach into the plug
    pr = ease(I.at('reach', .7))
    lock(g, LCX, LCY, LS, I.t, bad=pr)
    with sat(g, 250, 580, out_back(I.at('no', .45))):
        g.pill(0, 0, 220, 58, PAPER, 'NO KEY', DARK, 28)
    if pr > 0:
        for x in PX:
            g.arrow(LCX + x * LS, LCY - 60, LCX + x * LS, LCY + 10, RED, 6, 18, a=.6 * pr)
        with sat(g, 560, 1180, out_back(pr)):
            g.pill(0, 0, 340, 58, RED, 'INTO THE PLUG', '#FFFFFF', 26)


def s5(g, u, I):          # the shear line
    ps = prog(I.since('shear'), 0, .9) if I.word('shear') else 0
    lock(g, LCX, LCY, LS, I.t, bad=1, shear=ps)
    with sat(g, 560, 1180, out_back(I.at('shear', .45))):
        g.pill(0, 0, 320, 62, OR, 'SHEAR LINE', DARK, 30, glow=OR)
    with sat(g, 250, 580, out_back(I.at('block', .45))):
        g.pill(0, 0, 220, 56, RED, 'BLOCKED', '#FFFFFF', 26)


def s6(g, u, I):          # plug can't turn
    wob = .12 * math.sin(I.t * 14) * ease(prog(u, .2, .6))
    door(g, 430, 840, I.t, bolt=0)
    front(g, 430, 840, 190, I.t, rot=wob, key=True, blocked=ease(prog(u, .3, .8)))
    pt = ease(I.at('turn', .45))
    if pt > 0:
        g.cross(430, 840, 2.2 * out_back(pt), RED)
    with sat(g, 760, 600, out_back(I.at('can', .45))):
        g.pill(0, 0, 230, 60, RED, 'JAMMED', '#FFFFFF', 30, glow=RED)


def s7(g, u, I):          # the right key slides in, cuts lift each stack
    d = dur(I)
    ki = ease(prog(u, .05, d * .6))
    lock(g, LCX, LCY, LS, I.t, key=RIGHT, key_in=ki, shear=1, bad=1 - ki)
    pe = ease(I.at('exact', .5))
    if pe > 0:
        for i, x in enumerate(PX):
            xx = LCX + x * LS
            g.ctx.move_to(xx - 30, LCY + RIGHT[i] * LS); g.ctx.line_to(xx + 30, LCY + RIGHT[i] * LS)
            g.stroke(GOLD, 4, pe)
    with sat(g, 250, 580, out_back(I.at('right', .45))):
        g.pill(0, 0, 250, 58, GREEN, 'RIGHT KEY', DARK, 28)
    with sat(g, 560, 1180, out_back(pe)):
        g.pill(0, 0, 330, 58, GOLD, 'EXACT HEIGHTS', DARK, 26, glow=GOLD)


def s8(g, u, I):          # every gap on the line
    pl = ease(I.at('lines', .6))
    lock(g, LCX, LCY, LS, I.t, key=RIGHT, shear=1, gaps=pl)
    if pl > 0:
        g.check(820, 600, 1.3 * out_back(pl), GREEN)
    with sat(g, 560, 1180, out_back(I.at('every', .45))):
        g.pill(0, 0, 340, 58, GREEN, 'ALL 5 LINED UP', DARK, 26, glow=GREEN)


def s9(g, u, I):          # the plug turns, the bolt slides back
    pt = ease(prog(I.since('turns'), 0, .9)) if I.word('turns') else 0
    pb = ease(I.at('bolt', .8))
    door(g, 430, 840, I.t, bolt=pb)
    front(g, 430, 840, 190, I.t, rot=pt * math.pi / 2, key=True, glow=pt)
    if pt > .3:
        g.arrow(430 + 230 * math.cos(-1.9), 840 + 230 * math.sin(-1.9), 430 + 230 * math.cos(-.6),
                840 + 230 * math.sin(-.6), GREEN, 8, 26, a=pt)
    with sat(g, 760, 580, out_back(I.at('turns', .45))):
        g.pill(0, 0, 220, 62, GREEN, 'CLICK!', DARK, 32, glow=GREEN)
    with sat(g, 760, 1130, out_back(pb)):
        g.pill(0, 0, 260, 54, PAPER, 'BOLT BACK', DARK, 26)


def s10(g, u, I):         # wrong key: a pin in the way
    d = dur(I)
    ki = ease(prog(u, .05, d * .5))
    stuck = ease(prog(u, d * .5, d * .7))
    lock(g, LCX, LCY, LS, I.t, key=WRONG, key_in=ki, shear=1, bad=stuck)
    if stuck > 0:
        g.cross(830, 600, 1.2 * out_back(stuck), RED)
    with sat(g, 250, 580, out_back(I.at('wrong', .45))):
        g.pill(0, 0, 250, 58, RED, 'WRONG KEY', '#FFFFFF', 28)
    with sat(g, 560, 1180, out_back(I.at('way', .45))):
        g.pill(0, 0, 300, 58, RED, 'PIN IN THE WAY', '#FFFFFF', 24)


def s11(g, u, I):         # ancient wooden pin lock
    d = dur(I)
    pk = ease(prog(u, .3, d * .6))
    cx, cy = 470, 860
    # wooden housing with pegs over a horizontal bolt
    g.rrect(cx - 340, cy - 260, 680, 200, 18)
    g.paint(g.lgrad(0, cy - 260, 0, cy - 60, [(0, '#8A5A30'), (1, '#6A4222')]))
    for k in range(6):
        g.ctx.move_to(cx - 330, cy - 240 + k * 34); g.ctx.line_to(cx + 330, cy - 236 + k * 34); g.stroke('#5A3418', 2, .5)
    bx = cx - 360 + 120 * ease(prog(u, d * .65, d * .9))
    g.rrect(bx, cy - 60, 720, 110, 14)
    g.paint(g.lgrad(0, cy - 60, 0, cy + 50, [(0, '#B07A44'), (1, '#7A4E28')]))
    pegs = (-150, -30, 90)
    lift = 70 * pk
    for k, px in enumerate(pegs):
        g.rrect(cx + px - 22, cy - 200 - lift, 44, 170, 8); g.fill('#C9A070')
    # key from below lifting the pegs
    ky = cy + 230 - 160 * pk
    g.rrect(cx - 260, ky, 470, 60, 12); g.fill('#B88A55')
    for px in pegs:
        g.rrect(cx + px - 14, ky - 70 + 10, 28, 72, 6); g.fill('#B88A55')
    g.rrect(cx + 200, ky - 10, 160, 80, 14); g.fill('#9A6A3A')
    with sat(g, 260, 1170, out_back(I.at('wooden', .45))):
        g.pill(0, 0, 280, 56, '#C9A070', 'WOODEN PINS', DARK, 26)
    with sat(g, 720, 1170, out_back(I.at('thousand', .45))):
        g.pill(0, 0, 330, 60, GOLD, '~4,000 YEARS', DARK, 28, glow=GOLD)


def s12(g, u, I):         # 1840s, Linus Yale Senior
    # workshop wall
    g.rrect(40, 560, 900, 560, 26)
    g.paint(g.lgrad(0, 560, 0, 1120, [(0, '#2A2418'), (1, '#16120C')]))
    g.glow(700, 700, 260, GOLD, .25)
    silhouette(g, 300, 1140, 480, hat=True, arm=.6)
    # bench with a lock
    g.rrect(440, 980, 480, 40, 10); g.fill('#6A4A2E')
    g.rrect(470, 1020, 30, 120, 6); g.fill('#4A321F')
    g.rrect(860, 1020, 30, 120, 6); g.fill('#4A321F')
    with sat(g, 680, 930, .32):
        lock(g, 0, 0, 1, I.t, key=RIGHT, shear=1)
    with sat(g, 300, 600, out_back(I.at('1840', .45))):
        g.pill(0, 0, 200, 64, OR, '1840s', DARK, 34)
    with sat(g, 680, 620, out_back(I.at('linus', .45))):
        g.pill(0, 0, 330, 56, PAPER, 'LINUS YALE SR.', DARK, 26)
    with sat(g, 680, 1180, out_back(I.at('modern', .45))):
        g.pill(0, 0, 300, 56, CY, 'MODERN PIN LOCK', DARK, 24)


def s13(g, u, I):         # 1861, flat key
    # patent sheet
    with sat(g, 330, 830, 1, rot=-.06):
        g.card(-210, -270, 420, 540, PAPER, 14)
        g.text(0, -200, 'PATENT', 40, DARK)
        for j in range(9):
            g.rrect(-170, -150 + j * 34, 340 if j % 3 else 250, 12, 6); g.fill('#B9A982')
        with sat(g, 0, 150, .5):
            key_shape(g, RIGHT, 150, col='#7A8794')
    ps = out_back(I.at('1861', .5))
    with sat(g, 380, 1040, ps, rot=-.15):
        g.rrect(-120, -50, 240, 100, 14); g.stroke(RED, 8, .9)
        g.text(0, 22, '1861', 60, RED, which='body', a=.9)
    pf = ease(I.at('flat', .6))
    with sat(g, 760, 830, .62 * (.7 + .3 * pf), rot=-1.2):
        key_shape(g, RIGHT, 200)
    if pf > 0:
        for k in range(5):
            an = k * math.tau / 5 + I.t
            g.sparkle(740 + 150 * math.cos(an), 820 + 230 * math.sin(an), 12, GOLD, .8 * pf)
    with sat(g, 700, 590, out_back(I.at('son', .45))):
        g.pill(0, 0, 320, 56, PAPER, 'LINUS YALE JR.', DARK, 26)
    with sat(g, 740, 1170, out_back(pf)):
        g.pill(0, 0, 260, 58, OR, 'FLAT KEY', DARK, 28, glow=OR)


def s14(g, u, I):         # how many keys on your keyring?
    sw = math.sin(I.t * 2.2) * .15
    cx, cy = 540, 620
    g.circle(cx, cy, 70); g.stroke(STEEL, 12)
    cols = (KEYC, GOLD, '#8FD3E8', '#F0A35E')
    for k, col in enumerate(cols):
        rot = -.45 + k * .32 + sw * (1 + k * .3)
        with sat(g, cx, cy + 40, .5, rot=rot):
            with g.at(0, 0, 1, rot=math.pi / 2):
                key_shape(g, (RIGHT, WRONG, (60, 50, 70, 40, 80), (40, 80, 50, 70, 45))[k], 600, col=col)
    g.qmark(760, 800, 200, OR, a=.7 + .3 * math.sin(I.t * 4))
    for k in range(5):
        an = k * math.tau / 5 + I.t * .6
        g.sparkle(760 + 160 * math.cos(an), 760 + 110 * math.sin(an), 12, GOLD, .7)
    gizmo(g, 260, 1100, 110, I.t, 'think', look=(.8, -.3))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9,
         10: s10, 11: s11, 12: s12, 13: s13, 14: s14}
