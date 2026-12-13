"""Invented Daily #17: Bubble Wrap was meant to be wallpaper. Visual zone y 520-1180, centre x 490."""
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
MINT = '#9FF2E4'
WALL = '#3E5A6E'
WOOD = '#9A6A3A'
CURT = '#7FB8FF'
IBMB = '#5A7896'


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


def dur(I):
    st = I.spec['starts']
    return (st[I.k + 1] - st[I.k]) if I.k + 1 < len(st) else 4.0


# ------------------------------------------------------------------ bubbles
def bubble(g, x, y, r, tint=MINT, squash=0.0, popped=0.0, a=1.0):
    """One glossy air bubble; squash 0..1 flattens it, popped 0..1 turns it into a crinkled flat ring."""
    if r < 1:
        return
    if popped > 0:
        R = random.Random(int(x * 7 + y * 13))
        pts = []
        for k in range(10):
            an = k * math.tau / 10
            rr = r * (.75 + .25 * R.random()) * lerp(1, .9, popped)
            pts.append((x + rr * math.cos(an), y + rr * math.sin(an) * .8))
        g.poly(pts); g.fill('#FFFFFF', .10 * a, keep=True); g.stroke('#FFFFFF', 2, .35 * a)
        g.ctx.move_to(x - r * .5, y - r * .1); g.ctx.line_to(x + r * .1, y + r * .2); g.ctx.line_to(x + r * .45, y - r * .2)
        g.stroke('#FFFFFF', 2, .4 * a)
        return
    sx = 1 + .35 * squash
    sy = 1 - .55 * squash
    with g.at(x, y, 1, sx=sx, sy=sy):
        g.circle(0, 0, r)
        g.paint(g.rgrad(-r * .35, -r * .4, r * 1.25, [(0, (1, 1, 1, .55 * a)), (.45, mix(tint, '#FFFFFF', .2)[:3] + (.28 * a,)),
                                                     (1, mix(tint, DARK, .2)[:3] + (.38 * a,))]), keep=True)
        g.stroke('#FFFFFF', max(1.5, r * .07), .55 * a)
        g.ellipse(-r * .36, -r * .42, r * .3, r * .17); g.fill('#FFFFFF', .85 * a)
        g.circle(r * .42, r * .38, r * .08); g.fill('#FFFFFF', .45 * a)


def sheet(g, x, y, w, h, r=26, gap=8, tint=MINT, a=1.0, pop=None, squash=None, grow=None, film=True, rr=18):
    """Bubble sheet in rect. pop(i, j, bx, by)->0..1, squash(...)->0..1, grow(...)->0..1 radius factor."""
    if film:
        g.rrect(x, y, w, h, rr)
        g.fill(mix(tint, '#FFFFFF', .5), .10 * a, keep=True); g.stroke('#FFFFFF', 3, .28 * a)
    d = 2 * r + gap
    dy = d * .87
    with g.clip_rect(x, y, w, h, rr):
        j = 0
        by = y + r + gap * .6
        while by < y + h + r:
            off = (d / 2) if j % 2 else 0
            i = 0
            bx = x + r + gap * .6 + off
            while bx < x + w + r:
                gr = grow(i, j, bx, by) if grow else 1.0
                if gr > 0:
                    bubble(g, bx, by, r * gr, tint,
                           squash(i, j, bx, by) if squash else 0.0,
                           pop(i, j, bx, by) if pop else 0.0, a)
                bx += d
                i += 1
            by += dy
            j += 1


def pop_burst(g, x, y, s, a=1.0, col=GOLD, text='POP!'):
    with sat(g, x, y, s, alpha=a):
        g.star(0, 0, 110, col, n=10, inner=.62)
        g.star(0, 0, 86, '#FFFFFF', n=10, inner=.66)
        g.text(0, 20, text, 54, DARK)


# ------------------------------------------------------------------ props
def silhouette(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0, coat=False):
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
        cx.line_to(-110, -215 + (60 if coat else 0)); cx.line_to(110, -215 + (60 if coat else 0)); cx.line_to(118, -380)
        cx.curve_to(118, -420, 110, -450, 70, -455)
        cx.close_path()
        body = '#DDE6EE' if coat else col
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, shade(body, .12)), (1, shade(body, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)


def room_wall(g, x, y, w, h, t, tint=MINT, glow=1.0):
    """A 1950s wall papered with bubble wrap, a skirting board along the bottom."""
    g.rrect(x, y, w, h, 28)
    g.paint(g.lgrad(0, y, 0, y + h, [(0, shade(WALL, .1)), (1, shade(WALL, -.2))]))
    sheet(g, x, y, w, h - 46, r=30, gap=8, tint=tint, film=False, rr=28)
    g.glow(x + w * .5, y + h * .35, w * .55, tint, .10 * glow)
    g.rrect(x, y + h - 50, w, 50, 0); g.fill('#2A3B52')
    g.rrect(x, y + h - 54, w, 8, 0); g.fill('#7A8EA3')


def picture_frame(g, x, y, w, h):
    g.shadow(x, y + h / 2 + 10, w * .5, 14, .35)
    g.rrect(x - w / 2, y - h / 2, w, h, 8); g.fill(GOLD)
    g.rrect(x - w / 2 + 14, y - h / 2 + 14, w - 28, h - 28, 4)
    g.paint(g.lgrad(0, y - h / 2, 0, y + h / 2, [(0, '#FFB26B'), (1, '#6B4A8E')]))
    g.circle(x + w * .18, y - h * .1, h * .12); g.fill('#FFE7A8')
    g.poly([(x - w / 2 + 14, y + h / 2 - 14), (x - w * .15, y - h * .05), (x + w * .1, y + h * .2),
            (x + w * .3, y + h * .02), (x + w / 2 - 14, y + h / 2 - 14)]); g.fill('#2A3B52')


def lamp(g, x, y, s, on=1.0):
    """Retro floor lamp, foot at (x, y)."""
    with sat(g, x, y, s):
        g.shadow(0, 0, 70, 10, .35)
        g.ellipse(0, -6, 60, 12); g.fill('#2A2F38')
        g.rrect(-6, -380, 12, 376, 6); g.fill('#8E9AA6')
        g.glow(0, -420, 200, GOLD, .35 * on)
        g.poly([(-50, -470), (50, -470), (90, -370), (-90, -370)])
        g.paint(g.lgrad(-90, 0, 90, 0, [(0, '#E8A94A'), (.5, '#FFE7A8'), (1, '#D08A3A')]))


def machine(g, x, y, s, t, heat=0.0, spin=0.0):
    """Heat-sealing machine with two rollers, centre of roller nip at (x, y)."""
    with sat(g, x, y, s):
        g.shadow(0, 220, 230, 20, .4)
        g.rrect(-230, -150, 460, 300, 30)
        g.paint(g.lgrad(0, -150, 0, 150, [(0, '#4A5E74'), (1, '#24364E')]))
        g.rrect(-230, -150, 460, 300, 30); g.stroke('#7A8EA3', 4)
        for k, yy in enumerate((-58, 58)):
            g.glow(0, yy, 220, OR, .35 * heat)
            g.rrect(-200, yy - 52, 400, 104, 52)
            g.paint(g.lgrad(0, yy - 52, 0, yy + 52, [(0, mix(STEEL, OR, heat * .7)), (.5, '#FFFFFF'), (1, mix('#6A7A8A', OR, heat * .5))]))
            for m in range(6):
                lx = -180 + ((m * 70 + spin * (1 if k else -1) * 300) % 360)
                g.rrect(lx, yy - 46, 10, 92, 5); g.fill(DARK, .18)
        g.rrect(150, -135, 60, 40, 10); g.fill(DARK)
        g.circle(180, -115, 12); g.fill(mix('#3A4D62', RED, heat))
        for side in (-1, 1):
            g.rrect(side * 200 - 15, 150, 30, 70, 8); g.fill('#1A2C40')


def curtain(g, x0, y0, w, h, col, a=1.0, rings=True, stripes=True):
    g.rrect(x0, y0, w, h, 10)
    g.fill(col, .55 * a, keep=True); g.stroke('#FFFFFF', 3, .4 * a)
    if stripes:
        for k in range(1, 6):
            xx = x0 + k * w / 6
            g.rrect(xx - 3, y0, 6, h, 3); g.fill('#FFFFFF', .14 * a)
    if rings:
        for k in range(7):
            g.circle(x0 + 20 + k * (w - 40) / 6, y0 + 6, 12); g.stroke(STEEL, 4, a)


def greenhouse(g, x, y, s, t, bubbles=1.0, flop=0.0):
    """Gable greenhouse, floor centre at (x, y)."""
    with sat(g, x, y, s):
        g.shadow(0, 0, 330, 24, .4)
        body = [(-300, 0), (-300, -260), (0, -430), (300, -260), (300, 0)]
        g.poly(body); g.fill('#16314A', .85)
        g.glow(0, -170, 260, GREEN, .12)
        for k in range(5):
            px = -220 + k * 110
            g.rrect(px - 8, -80, 16, 80, 6); g.fill('#5A3E24')
            for m in range(3):
                g.ellipse(px + (m - 1) * 18, -95 - m * 12, 22, 12); g.fill(GREEN if m != 1 else shade(GREEN, -.3))
        if bubbles > 0:
            with g.clip_rect(-300, -430, 600, 430, 0):
                g.poly(body); g.ctx.clip()
                sheet(g, -300, -430, 600, 430, r=24, gap=8, tint=MINT, a=bubbles, film=False, rr=0)
        for xx in (-150, 0, 150):
            top = -260 - (150 - abs(xx)) * 170 / 300 if xx else -430
            g.ctx.move_to(xx, 0); g.ctx.line_to(xx, top)
        g.ctx.move_to(-300, -130); g.ctx.line_to(300, -130)
        g.stroke('#D7DEE6', 8, .8)
        g.poly(body); g.stroke('#D7DEE6', 10)


def mainframe(g, x, y, s, t, smudge=0.0, a=1.0):
    """Generic 1950s computer: two cabinets and a console with blinking lamps, floor at (x, y)."""
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 360, 24, .4)
        for k, (cx0, w, h) in enumerate(((-340, 220, 400), (-100, 220, 400), (140, 200, 260))):
            g.rrect(cx0, -h, w, h, 16)
            g.paint(g.lgrad(cx0, 0, cx0 + w, 0, [(0, shade(IBMB, .15)), (1, shade(IBMB, -.2))]))
            g.rrect(cx0, -h, w, 26, 10); g.fill('#2A3B52')
            if k < 2:
                g.rrect(cx0 + 24, -h + 50, w - 48, 120, 10); g.fill('#16243A')
                for m in range(12):
                    on = (math.sin(t * 6 + m * 1.7 + k) > .2)
                    g.circle(cx0 + 46 + (m % 6) * 30, -h + 85 + (m // 6) * 40, 8); g.fill(GOLD if on else '#3A4D62')
                for m in range(4):
                    g.rrect(cx0 + 24, -h + 200 + m * 40, w - 48, 8, 4); g.fill('#2A3B52')
            else:
                g.rrect(cx0 + 20, -h + 50, w - 40, 70, 8); g.fill('#E8EEF3')
                for m in range(4):
                    g.rrect(cx0 + 34, -h + 62 + m * 14, (w - 70) * (.5 + .4 * ((m + int(t * 3)) % 2)), 6, 3); g.fill('#8E9AA6')
        if smudge > 0:
            R = random.Random(9)
            for k in range(9):
                bx, by = R.uniform(-320, 320), R.uniform(-380, -60)
                g.glow(bx, by, R.uniform(40, 70) * smudge, '#05080C', .85 * smudge)


def news_ball(g, x, y, r, rot=0.0):
    with sat(g, x, y, 1, rot=rot):
        R = random.Random(int(x + y))
        pts = []
        for k in range(11):
            an = k * math.tau / 11
            rr = r * (.8 + .25 * R.random())
            pts.append((rr * math.cos(an), rr * math.sin(an)))
        g.poly(pts)
        g.paint(g.rgrad(-r * .3, -r * .3, r * 1.3, [(0, '#F3EBDA'), (1, '#A89C82')]), keep=True)
        g.stroke('#6E6450', 3)
        for k in range(3):
            g.rrect(-r * .6, -r * .4 + k * r * .3, r * (1.0 - k * .2), r * .08, 3); g.fill('#3A3A40', .7)
        g.ctx.move_to(-r * .5, r * .3); g.ctx.line_to(0, -r * .1); g.ctx.line_to(r * .4, r * .4)
        g.stroke('#8A7E66', 3)


def crate(g, x, y, w, h, a=1.0, label=None):
    """Open-top wooden crate, bottom centre at (x, y)."""
    with sat(g, x, y, 1, alpha=a):
        g.shadow(0, 0, w * .55, 18, .4)
        g.rrect(-w / 2, -h, w, h, 10)
        g.paint(g.lgrad(-w / 2, 0, w / 2, 0, [(0, shade(WOOD, -.15)), (.5, shade(WOOD, .1)), (1, shade(WOOD, -.2))]))
        for k in range(1, 4):
            g.rrect(-w / 2, -h + k * h / 4 - 3, w, 6, 3); g.fill(shade(WOOD, -.35))
        g.rrect(-w / 2, -h, w, h, 10); g.stroke(shade(WOOD, -.45), 5)
        if label:
            g.rrect(-110, -h / 2 - 30, 220, 60, 8); g.fill(PAPER)
            g.text(0, -h / 2 + 12, label, 34, DARK)


def roll(g, x, y, s, t, unroll=1.0):
    """Big roll of bubble wrap, roll centre at (x, y), a sheet unrolling to the right."""
    with sat(g, x, y, s):
        L = 520 * unroll
        if L > 4:
            g.shadow(L / 2 + 60, 120, L / 2 + 40, 16, .3)
            sheet(g, 40, 20, L, 100, r=22, gap=7, tint=MINT, rr=10)
        g.shadow(0, 120, 120, 18, .4)
        g.circle(0, 0, 120)
        g.paint(g.rgrad(-40, -40, 150, [(0, '#FFFFFF'), (.4, mix(MINT, '#FFFFFF', .4)), (1, shade(MINT, -.35))]), keep=True)
        g.stroke('#FFFFFF', 4, .6)
        for k in range(4):
            g.circle(0, 0, 110 - k * 18); g.stroke('#FFFFFF', 2, .35)
        g.circle(0, 0, 36); g.fill('#B07A4A', keep=True); g.stroke('#7A5232', 4)
        g.circle(0, 0, 18); g.fill('#5A3E24')


def name_card(g, x, y, w, h, text, col, size, a=1.0, border=None, tcol=DARK):
    with sat(g, x, y, 1, alpha=a):
        g.card(-w / 2, -h / 2, w, h, col, 28, border=border)
        lines = text.split('\n')
        for i, ln in enumerate(lines):
            g.text(0, size * .35 + (i - (len(lines) - 1) / 2) * size * 1.15, ln, size, tcol)


def stamp(g, x, y, text, col, p, rot=-.18, w=330, h=110, size=64):
    if p <= 0:
        return
    s = lerp(1.8, 1.0, ease_out(p))
    with sat(g, x, y, s, rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -h / 2, w, h, 16); g.stroke(col, 10)
        g.rrect(-w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 10); g.fill(col, .12)
        g.text(0, size * .36, text, size, col)


def swiss_flag(g, x, y, s):
    with sat(g, x, y, s):
        g.rrect(-34, -34, 68, 68, 8); g.fill('#E8303A')
        g.rrect(-8, -22, 16, 44, 2); g.fill('#FFFFFF')
        g.rrect(-22, -8, 44, 16, 2); g.fill('#FFFFFF')


def couch(g, x, y, s):
    """1950s two-seat sofa, feet at (x, y)."""
    with sat(g, x, y, s):
        g.shadow(0, 0, 230, 16, .45)
        for xx in (-170, 170):
            g.poly([(xx - 10, -40), (xx + 10, -40), (xx + 4 * (1 if xx > 0 else -1) + 4, 0), (xx - 4, 0)]); g.fill('#3A2A1E')
        g.rrect(-220, -230, 440, 130, 40)
        g.paint(g.lgrad(0, -230, 0, -100, [(0, shade(OR, .1)), (1, shade(OR, -.25))]))
        for k in (-1, 1):
            g.rrect(k * 105 - 100, -125, 200, 70, 26)
            g.paint(g.lgrad(0, -125, 0, -55, [(0, shade(OR, .25)), (1, shade(OR, -.1))]))
        g.rrect(-235, -60, 470, 30, 14); g.fill(shade(OR, -.35))
        for k in (-1, 1):
            g.rrect(k * 225 - 25, -170, 50, 130, 24); g.fill(shade(OR, -.15))
        for k in range(3):
            g.circle(-120 + k * 120, -170, 6); g.fill(shade(OR, -.4))


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a living-room wall papered in bubble wrap, one bubble bursting
    room_wall(g, 40, 540, 900, 560, I.t)
    picture_frame(g, 300, 720, 250, 180)
    lamp(g, 840, 1080, .95)
    couch(g, 270, 1150, 1.0)
    # one big bubble popping
    pz = .5 + .5 * math.sin(I.t * 3)
    bubble(g, 600, 820, 70, MINT, squash=.15 * pz)
    pop_burst(g, 640, 790, .95 + .05 * pz)
    for k in range(6):
        an = k * math.tau / 6 + I.t
        g.sparkle(620 + 160 * math.cos(an), 820 + 110 * math.sin(an), 12, '#FFFFFF', .7)
    gizmo(g, 610, 1120, 150, I.t, 'wow', look=(.3, -.7))


def garage(g, t, light=1.0):
    g.rrect(40, 540, 900, 620, 30)
    g.paint(g.lgrad(0, 540, 0, 1160, [(0, '#1E3046'), (1, '#0F1C2C')]))
    for k in range(6):
        g.rrect(80 + k * 140, 560, 120, 40, 6); g.fill('#26405A', .6)
    g.rrect(40, 1080, 900, 80, 0); g.fill('#16243A')
    g.ctx.move_to(490, 540); g.ctx.line_to(490, 610); g.stroke('#8E9AA6', 4)
    g.glow(490, 640, 300, GOLD, .25 * light)
    g.circle(490, 630, 26); g.fill(mix('#3A4D62', '#FFE7A8', light))


def s1(g, u, I):          # 1957, two inventors in New Jersey
    garage(g, I.t)
    # workbench
    g.rrect(560, 900, 340, 26, 8); g.fill('#B07A4A')
    for xx in (580, 860):
        g.rrect(xx, 920, 22, 160, 6); g.fill('#6B4A2E')
    with sat(g, 730, 880, 1):
        g.rrect(-70, -60, 140, 60, 10); g.fill('#4A5E74')
        g.circle(-30, -30, 18); g.fill(STEEL); g.circle(30, -30, 18); g.fill(STEEL)
    silhouette(g, 250, 1110, 420, arm=.3)
    silhouette(g, 420, 1110, 450, col='#24364E', rim=OR, arm=.1)
    with sat(g, 700, 680, out_back(I.at('1957', .45))):
        g.pill(0, 0, 200, 66, OR, '1957', DARK, 36)
    with sat(g, 700, 780, out_back(I.at('jersey', .45))):
        g.pill(0, 0, 270, 56, CY, 'NEW JERSEY', DARK, 28)
    pi = out_back(I.at('idea', .5))
    with sat(g, 335, 560 + 40, pi):
        g.glow(0, 0, 120, GOLD, .5)
        g.circle(0, 0, 46); g.fill('#FFE7A8')
        g.rrect(-20, 40, 40, 30, 6); g.fill(STEEL)
        for k in range(8):
            an = k * math.tau / 8 + I.t
            g.ctx.move_to(62 * math.cos(an), 62 * math.sin(an)); g.ctx.line_to(84 * math.cos(an), 84 * math.sin(an))
        g.stroke(GOLD, 6)


def swatch_book(g, x, y, s, t, p):
    with sat(g, x, y, s):
        g.card(-190, -220, 380, 440, PAPER, 20)
        g.rrect(-190, -220, 380, 60, 20); g.fill(OR)
        g.text(0, -178, 'WALLPAPER', 32, DARK)
        pats = ((0, '#C9A6D8'), (1, '#9FD8F2'), (2, MINT))
        for k, (kind, col) in enumerate(pats):
            q = ease(clamp(p * 3 - k))
            yy = -140 + k * 120
            g.rrect(-160, yy, 320, 100, 12); g.fill(mix(PAPER, col, q))
            if q > .05:
                with g.clip_rect(-160, yy, 320, 100, 12):
                    if kind == 0:
                        for m in range(8):
                            g.poly([(-140 + m * 42, yy + 50), (-120 + m * 42, yy + 20), (-100 + m * 42, yy + 50), (-120 + m * 42, yy + 80)])
                            g.fill('#FFFFFF', .5 * q)
                    elif kind == 1:
                        for m in range(10):
                            g.rrect(-160 + m * 34, yy, 10, 100, 4); g.fill('#FFFFFF', .45 * q)
                    else:
                        sheet(g, -160, yy, 320, 100, r=18, gap=6, tint=MINT, a=q, film=False, rr=12)


def s2(g, u, I):          # Alfred Fielding and a Swiss partner wanted textured wallpaper
    silhouette(g, 180, 1120, 420, arm=.2)
    silhouette(g, 400, 1120, 440, col='#24364E', rim=OR, arm=.2)
    with sat(g, 205, 1130, out_back(I.at('alfred', .45))):
        g.pill(0, 0, 290, 54, CY, 'ALFRED FIELDING', DARK, 24)
    pp = out_back(I.at('swiss', .45))
    with sat(g, 400, 1060, pp):
        g.pill(0, 0, 310, 54, OR, 'MARC CHAVANNES', DARK, 24)
    with sat(g, 400, 590, pp):
        swiss_flag(g, 0, 0, 1)
    pt = clamp(prog(u, .3, 2.2))
    swatch_book(g, 720, 830, .95, I.t, pt)
    with sat(g, 720, 600, out_back(I.at('textured', .45))):
        g.pill(0, 0, 280, 56, GOLD, 'TEXTURED!', DARK, 28)


def s3(g, u, I):          # sealed two plastic shower curtains together
    ps = ease(prog(u, .2, dur(I) - .2))
    heat = ease(I.at('sealed', .5))
    # two curtains feeding down into the rollers
    drop = lerp(0, 120, ps)
    with g.clip_rect(40, 520, 900, 380, 0):
        curtain(g, 170 + 0, 560 + drop - 120, 300, 340, CURT)
        curtain(g, 510, 560 + drop - 120, 300, 340, '#E8F4FF', stripes=False)
    with sat(g, 320, 640, out_back(prog(u, 0, .4))):
        g.pill(0, 0, 300, 54, CURT, 'SHOWER CURTAIN', DARK, 24)
    with sat(g, 660, 640, out_back(prog(u, .15, .55))):
        g.pill(0, 0, 300, 54, '#E8F4FF', 'SHOWER CURTAIN', DARK, 24)
    machine(g, 490, 940, .95, I.t, heat=heat, spin=I.t * heat)
    with sat(g, 490, 1130, out_back(I.at('sealed', .45))):
        g.pill(0, 0, 280, 56, OR, 'HEAT SEAL', DARK, 28, glow=OR)


def s4(g, u, I):          # out came a sheet of trapped air bubbles
    machine(g, 250, 820, .62, I.t, heat=.8, spin=I.t)
    pe = ease(prog(u, 0, dur(I) * .8))
    head_x = lerp(400, 940, pe)

    def grow(i, j, bx, by):
        return ease_out(clamp((head_x - bx) / 120))
    g.rrect(380, 700, max(1, head_x - 380), 240, 16); g.fill('#FFFFFF', .08)
    sheet(g, 380, 700, max(1, head_x - 380), 240, r=30, gap=8, tint=MINT, grow=grow, film=False, rr=16)
    pb = out_back(I.at('bubbles', .5))
    with sat(g, 640, 1060, pb):
        g.pill(0, 0, 320, 66, CY, 'TRAPPED AIR', DARK, 32, glow=CY)
    if pb > .3:
        for k in range(7):
            an = k * math.tau / 7 + I.t
            g.sparkle(660 + 280 * math.cos(an), 820 + 150 * math.sin(an), 12, '#FFFFFF', .7)


def s5(g, u, I):          # but the bubbly wallpaper flopped
    room_wall(g, 40, 540, 900, 560, I.t, glow=.5)
    # shop sign on the wall
    with sat(g, 340, 700, out_back(prog(u, 0, .4))):
        g.card(-210, -80, 420, 160, PAPER, 20, border=OR)
        g.text(0, -18, 'NEW!', 40, OR)
        g.text(0, 42, 'BUBBLE WALLPAPER', 30, DARK)
    # sales chart staying flat
    g.rrect(600, 640, 300, 330, 24); g.fill('#16243A', keep=True); g.stroke('#3A5878', 4)
    pf = ease(prog(u, .2, dur(I)))
    for k in range(4):
        hh = lerp(30, 18 - k * 3, pf)
        g.rrect(630 + k * 66, 940 - hh, 46, hh, 6); g.fill(RED, .9)
    g.text(750, 700, 'SALES', 30, STEEL)
    stamp(g, 490, 900, 'FLOP', RED, ease_out(prog(u, .55, .95)), w=320, h=120, size=72)
    gizmo(g, 200, 1090, 100, I.t, 'think', look=(1, -.3))


def s6(g, u, I):          # greenhouse insulation flopped too
    pb = ease(prog(u, .2, 1.4))
    greenhouse(g, 490, 1100, 1.0, I.t, bubbles=pb)
    with sat(g, 490, 600, out_back(I.at('greenhouse', .45))):
        g.pill(0, 0, 420, 58, GREEN, 'GREENHOUSE INSULATION', DARK, 26)
    stamp(g, 490, 900, 'FLOP #2', RED, I.at('which', .4), w=380, h=120, size=64)


def s7(g, u, I):          # over 400 possible uses
    pc = clamp(I.since('dreamed') / 1.8) if I.since('dreamed') > 0 else 0
    icons = ('WALL', 'GREENHOUSE', 'PACKING', '', '', '', '', '')
    for k, lab in enumerate(icons):
        q = out_back(clamp(pc * 3 - k * .3))
        if q <= 0:
            continue
        an = k * math.tau / len(icons) - math.pi / 2 + .15 * math.sin(I.t * .8)
        x = 490 + 340 * math.cos(an)
        y = 860 + 250 * math.sin(an)
        with sat(g, x, y, q):
            g.glow(0, -30, 70, GOLD, .3)
            g.circle(0, -30, 26); g.fill('#FFE7A8')
            g.rrect(-12, -6, 24, 16, 4); g.fill(STEEL)
            if lab:
                g.pill(0, 38, 170, 40, '#1A2C40', lab, '#FFFFFF', 18)
    with sat(g, 490, 860, out_back(I.at('four', .4))):
        g.glow(0, 0, 220, OR, .3)
        g.counter(0, 40, 0, 400, I.at('four', 1.4), fmt='{:.0f}+', size=150, col=OR)
    with sat(g, 490, 960, out_back(I.at('uses', .45))):
        g.pill(0, 0, 260, 58, CY, '400+ USES', DARK, 30)


def s8(g, u, I):          # 1960: Sealed Air and the name Bubble Wrap
    pr = ease(prog(u, .1, dur(I) * .7))
    roll(g, 210, 880, 1.15, I.t, unroll=pr * .9)
    with sat(g, 230, 620, out_back(I.at('1960', .45))):
        g.pill(0, 0, 200, 66, OR, '1960', DARK, 36)
    with sat(g, 640, 640, out_back(I.at('sealed', .45))):
        g.pill(0, 0, 330, 58, '#E8EEF3', 'SEALED AIR CORP.', DARK, 26)
    pw = out_back(I.at('bubble', .55))
    with sat(g, 600, 1100, pw):
        g.glow(0, 0, 260, MINT, .35)
        name_card(g, 0, 0, 440, 120, 'BUBBLE WRAP', MINT, 56, border=CY)
    if pw > .6:
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(600 + 270 * math.cos(an), 1090 + 80 * math.sin(an), 12, '#FFFFFF', .8)


def s9(g, u, I):          # IBM needed to ship its new 1401 computer
    pm = out_back(prog(u, 0, .5))
    with sat(g, 520, 1080, pm):
        mainframe(g, 0, 0, 1.0, I.t)
    with sat(g, 280, 590, out_back(I.at('ibm', .45))):
        g.pill(0, 0, 160, 66, IBMB, 'IBM', '#FFFFFF', 36)
    with sat(g, 520, 590, out_back(I.at('fourteen', .45))):
        g.pill(0, 0, 270, 66, OR, '1401', DARK, 36)
    with sat(g, 760, 590, out_back(I.at('new', .45))):
        g.pill(0, 0, 200, 54, PAPER, 'NEW IN 1959', DARK, 22)
    ps = ease(I.at('ship', .6))
    if ps > 0:
        g.rrect(150, 620 + 30, 740, 460, 20); g.stroke(GOLD, 6, ps, dash=[22, 14])
        with sat(g, 490, 1135, out_back(I.at('ship', .45))):
            g.pill(0, 0, 230, 54, GOLD, 'SHIP IT!', DARK, 28)


def s10(g, u, I):         # crumpled newspaper could smudge ink onto the parts
    sm = ease(I.at('smudge', .9))
    with g.clip_rect(40, 540, 900, 600, 0):
        mainframe(g, 490, 1040, .78, I.t, smudge=sm)
    R = random.Random(3)
    pn = ease(prog(u, 0, 1.2))
    for k in range(14):
        x = R.uniform(110, 870)
        yy = R.uniform(640, 1060)
        y = lerp(yy - 500, yy, ease(clamp(pn * 1.6 - k * .04)))
        if y > 520:
            news_ball(g, x, y, R.uniform(46, 64), rot=R.uniform(0, 6) + I.t * .2)
    with sat(g, 300, 600, out_back(I.at('crumpled', .45))):
        g.pill(0, 0, 360, 56, PAPER, 'CRUMPLED NEWSPAPER', DARK, 24)
    pi = out_back(I.at('ink', .45))
    with sat(g, 700, 1120, pi):
        g.pill(0, 0, 230, 62, RED, 'INK!', '#FFFFFF', 32)
    if pi > .5:
        g.cross(700, 1010, 1.4, RED)


def s11(g, u, I):         # each bubble squashes and soaks up the bump
    T = 1.7
    ph = ((I.t - I.start) % T) / T
    # box falls then rests; squash on landing
    fall = clamp(ph / .35)
    by_top = lerp(540, 730, ease_in2(fall))
    land = clamp((ph - .35) / .65)
    sq = math.exp(-land * 6) * math.sin(land * 11 + 1.2) * .9 if ph >= .35 else 0
    sq = clamp(.35 + .65 * abs(sq)) if ph >= .35 else 0
    box_y = by_top + 19 * sq
    g.rrect(40, 1080, 900, 70, 10); g.fill('#16243A')
    floor_y = 1080
    squash = lambda i, j, bx, by: sq * clamp(1 - abs(bx - 490) / 330)
    sheet(g, 110, floor_y - 150, 760, 150, r=34, gap=6, tint=MINT, squash=squash, rr=14)
    with sat(g, 490, box_y, 1):
        g.shadow(0, 260, 220, 16, .3)
        g.rrect(-220, 0, 440, 200, 18)
        g.paint(g.lgrad(0, 0, 0, 200, [(0, '#C8955A'), (1, '#8E6236')]))
        g.rrect(-220, 0, 440, 200, 18); g.stroke('#6B4A2E', 5)
        g.rrect(-40, 0, 80, 200, 0); g.fill('#E0B47A', .6)
        g.text(0, 120, 'FRAGILE', 40, RED)
    if sq > .05:
        for side in (-1, 1):
            for k in range(3):
                g.arrow(490 + side * (260 + k * 30), 1000 - k * 30, 490 + side * (320 + k * 40), 960 - k * 40, CY, 6, 20, a=sq)
    with sat(g, 760, 620, out_back(I.at('squashes', .45))):
        g.pill(0, 0, 300, 58, CY, 'AIR CUSHIONS', DARK, 28, glow=CY)
    with sat(g, 240, 620, out_back(I.at('bump', .45))):
        g.pill(0, 0, 260, 58, GREEN, 'SHOCK: LOW', DARK, 26)


def ease_in2(x):
    return x * x


def s12(g, u, I):         # IBM became its first packaging customer
    crate(g, 400, 1110, 440, 300, label='IBM 1401')
    sheet(g, 190, 760, 420, 90, r=24, gap=6, tint=MINT, rr=14)
    pc = ease(I.at('worked', .5))
    if pc > 0:
        g.check(400, 700, 2.0 * pc, GREEN)
    pb = out_back(I.at('first', .55))
    with sat(g, 740, 820, pb):
        g.glow(0, 0, 200, GOLD, .35)
        g.star(0, 0, 150, GOLD, n=12, inner=.8, rot=I.t * .2)
        g.circle(0, 0, 112); g.fill('#16243A', keep=True); g.stroke(GOLD, 6)
        g.text(0, -10, 'FIRST', 40, GOLD)
        g.text(0, 40, 'CUSTOMER', 30, '#FFFFFF')
    if pb > .6:
        for k in range(6):
            an = k * math.tau / 6 + I.t
            g.sparkle(740 + 190 * math.cos(an), 820 + 190 * math.sin(an), 12, '#FFFFFF', .8)


def s13(g, u, I):         # Fielding's little son may have been its first popper
    x0, y0, w, h = 330, 900, 560, 220
    t0 = I.word('son')
    order = []
    R = random.Random(4)

    def pop(i, j, bx, by):
        tt = t0 + .25 + ((i * 5 + j * 3) % 11) * .22
        return 1.0 if I.t > tt else 0.0
    sheet(g, x0, y0, w, h, r=30, gap=8, tint=MINT, pop=pop, rr=16)
    silhouette(g, 220, 1130, 300, col='#2A4466', rim=GOLD, arm=.9)
    # bursts follow the last popped bubbles
    for k in range(3):
        tt = (I.t - t0 - .25) - k * .66
        if tt > 0:
            ph = (tt % 2.0) / 2.0
            if ph < .35:
                bx = x0 + 80 + ((k * 170 + int(tt / 2) * 90) % (w - 160))
                pop_burst(g, bx, y0 - 30, .55 * out_back(ph / .35), a=1 - ph / .35 * .3)
    with sat(g, 640, 620, out_back(I.at('popper', .5))):
        g.pill(0, 0, 330, 64, GOLD, 'FIRST POPPER?', DARK, 30, glow=GOLD)
    with sat(g, 640, 720, out_back(I.at('son', .45))):
        g.pill(0, 0, 230, 52, '#E8EEF3', 'AGE ~5', DARK, 26)


def s14(g, u, I):         # one by one, or twist?
    with sat(g, 270, 860, out_back(prog(u, 0, .5))):
        g.card(-190, -230, 380, 440, '#1A2C40', 30, border=CY)
        sheet(g, -150, -170, 300, 210, r=28, gap=8, tint=MINT, rr=14,
              pop=lambda i, j, bx, by: 1.0 if (i + j * 3) < int((I.t * 2) % 12) else 0.0)
        with sat(g, 30 + 10 * math.sin(I.t * 4), 0, 1, rot=-.5):
            g.rrect(-26, 0, 52, 140, 26); g.fill('#2A4466', keep=True); g.stroke(GOLD, 3, .6)
        g.text(0, 170, 'ONE BY ONE', 34, CY)
    with sat(g, 710, 860, out_back(prog(u, .15, .65))):
        g.card(-190, -230, 380, 440, '#1A2C40', 30, border=OR)
        tw = math.sin(I.t * 2.5) * .5
        for k in range(5):
            with sat(g, 0, -150 + k * 45, 1, sx=math.cos(tw * (k - 2) * .6), sy=1):
                for m in range(-3, 4):
                    bubble(g, m * 40, 0, 17, MINT)
        for k in range(3):
            g.sparkle(-110 + k * 110, -40 + 20 * math.sin(I.t * 6 + k), 14, GOLD, .8)
        g.text(0, 170, 'TWIST!', 40, OR)
    g.qmark(490, 700, 160, '#FFFFFF', a=.7 + .3 * math.sin(I.t * 4))
    gizmo(g, 490, 1150, 100, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13, 14: s14}
