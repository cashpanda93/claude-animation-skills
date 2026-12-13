"""Mindblown Minute #5: Why we get goosebumps. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade

CX = 490
Y = '#FFD700'
BLUE = '#5CE1FF'
GREEN = '#5CFF9D'
SKIN = '#F2C9A0'
SKIN_D = '#D9A47A'
DERMIS = '#F7B6A8'
MUSCLE = '#E8505B'
NERVE = '#FFD700'


def sat(g, x=0, y=0, s=1.0, **kw):
    """g.at with the scale kept off zero (a zero scale makes cairo's matrix singular)."""
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


# ------------------------------------------------------------------ helpers
def snow(g, t, a=1.0, n=14, seed=3, box=(120, 560, 760, 620)):
    R = random.Random(seed)
    x0, y0, w, h = box
    for k in range(n):
        x = x0 + R.uniform(0, w) + 20 * math.sin(t + k)
        y = y0 + (R.uniform(0, h) + t * 60 * R.uniform(.6, 1.2)) % h
        g.sparkle(x, y, 10 + R.uniform(0, 6), '#FFFFFF', a * .8)


def arm(g, x, y, w, raise_=0.0, bumps=0.0, t=0.0, ghost=0.0, hairs=1.0):
    """A forearm seen side-on, from x to x+w, centre line y. raise_ 0..1 lifts the hairs, bumps 0..1."""
    h = 190
    if ghost > 0:
        for k in range(60):
            px = x + 30 + k * (w - 60) / 60
            for side in (-1, 1):
                ln = 50 + 18 * math.sin(k * 1.7)
                g.ctx.move_to(px, y + side * h / 2); g.ctx.line_to(px + 10 * math.sin(t * 2 + k), y + side * (h / 2 + ln))
        g.stroke('#FFE6B0', 6, .45 * ghost)
        g.rrect(x - 40, y - h / 2 - 70, w + 80, h + 140, 120); g.stroke('#FFE6B0', 5, .5 * ghost, dash=[18, 16])
    g.rrect(x, y - h / 2, w, h, h / 2)
    g.paint(g.lgrad(0, y - h / 2, 0, y + h / 2, [(0, shade(SKIN, .15)), (.6, SKIN), (1, SKIN_D)]))
    with g.clip_rect(x, y - h / 2, w, h, h / 2):
        R = random.Random(7)
        for k in range(46):
            px, py = x + 40 + R.uniform(0, w - 80), y - h / 2 + 22 + R.uniform(0, h - 44)
            if bumps > 0:
                g.circle(px + 2, py + 3, 9 * bumps); g.fill(SKIN_D, .7)
                g.circle(px, py, 8 * bumps); g.fill(shade(SKIN, .3))
            if hairs > 0:
                ang = lerp(.25, 1.45, raise_)
                ln = 22
                g.ctx.move_to(px, py); g.ctx.line_to(px + math.cos(ang) * ln * .9, py - math.sin(ang) * ln)
                g.stroke('#5A3A28', 3, hairs)
    # hand end
    g.circle(x + w + 10, y, 80); g.fill(SKIN)
    for k in range(4):
        g.rrect(x + w + 50, y - 70 + k * 36, 90, 30, 15); g.fill(shade(SKIN, -.05 * k))


def skin_zoom(g, x, y, r, t, raise_=1.0, bumps=1.0):
    """Magnifier on skin: goosebumps with hairs standing up."""
    g.glow(x, y, r * 1.3, '#FFFFFF', .15)
    with g.clip_rect(x - r, y - r, 2 * r, 2 * r, r):
        g.ctx.rectangle(x - r, y - r, 2 * r, 2 * r)
        g.paint(g.rgrad(x - r * .3, y - r * .4, r * 1.6, [(0, shade(SKIN, .2)), (1, SKIN_D)]))
        for row in range(5):
            for col in range(5):
                bx = x - r + 30 + col * (2 * r - 60) / 4 + (row % 2) * 22
                by = y - r + 40 + row * (2 * r - 70) / 4
                if bumps > 0:
                    g.circle(bx + 4, by + 6, 30 * bumps); g.fill(SKIN_D, .8)
                    g.circle(bx, by, 28 * bumps)
                    g.paint(g.rgrad(bx - 8, by - 10, 34 * bumps + 1, [(0, shade(SKIN, .45)), (1, SKIN)]))
                ang = lerp(.3, 1.5, raise_) + .08 * math.sin(t * 3 + row + col)
                g.ctx.move_to(bx, by); g.ctx.line_to(bx + math.cos(ang) * 46, by - math.sin(ang) * 58)
                g.stroke('#4A3020', 5)
    g.circle(x, y, r); g.stroke('#E0E6F5', 16)
    g.ctx.move_to(x - r * .35, y + r * .94); g.ctx.line_to(x - r * .55, y + r * 1.4); g.stroke('#B07040', 30)


def section(g, t, theta=.65, sq=0.0, bump=0.0, nerve=0.0, stem=0.0, newhair=0.0, pulse=None):
    """Skin cross-section: surface, follicle, hair, tiny muscle, nerve, stem cells."""
    x0, x1, top, bot = 130, 850, 760, 1170
    S = (470, top)
    with g.clip_rect(x0, 560, x1 - x0, bot - 560, 50):
        # dermis and epidermis, surface bumps up over the follicle
        g.ctx.move_to(x0, bot)
        pts = []
        for i in range(0, 73):
            x = x0 + i * 10
            yy = top - bump * 55 * math.exp(-((x - S[0] - 10) / 70) ** 2)
            pts.append((x, yy))
        for p in pts:
            g.ctx.line_to(*p)
        g.ctx.line_to(x1, bot); g.ctx.close_path()
        g.paint(g.vgrad(top, bot, [(0, DERMIS), (1, '#E58C80')]))
        g.ctx.move_to(*pts[0])
        for p in pts[1:]:
            g.ctx.line_to(*p)
        g.stroke(SKIN_D, 34)
        g.ctx.move_to(*pts[0])
        for p in pts[1:]:
            g.ctx.line_to(*p)
        g.stroke(SKIN, 22)
        sy = top - bump * 55
        S = (S[0], sy)
        dx, dy = -math.sin(theta), math.cos(theta)
        L = 300
        B = (S[0] + dx * L, S[1] + dy * L)
        # follicle
        g.ctx.move_to(*S); g.ctx.line_to(*B); g.stroke('#C77A6A', 74)
        g.ctx.move_to(*S); g.ctx.line_to(*B); g.stroke('#F0A59A', 56)
        g.circle(*B, 46); g.fill('#C77A6A')
        g.circle(*B, 36); g.fill('#F0A59A')
        # stem cells in the bulge
        if stem > 0:
            cxp, cyp = S[0] + dx * L * .45, S[1] + dy * L * .45
            g.glow(cxp, cyp, 110, GREEN, .7 * stem)
            for k in range(6):
                ang = k * math.tau / 6 + t
                g.circle(cxp + math.cos(ang) * 30, cyp + math.sin(ang) * 30, 13 * stem); g.fill('#B6FFD0')
        # hair: from the bulb out through the surface
        hl = 330 + 80 * newhair
        tip = (S[0] - dx * hl * .9, S[1] - dy * hl)
        g.ctx.move_to(*B); g.ctx.line_to(*tip); g.stroke('#3B2A20', 16)
        if newhair > 0:
            g.ctx.move_to(B[0] + 30, B[1]); g.ctx.line_to(lerp(B[0] + 30, S[0] + 30, newhair), lerp(B[1], S[1] - 40, newhair)); g.stroke('#6B4A30', 11)
        # muscle from the follicle to an anchor under the surface
        M = (S[0] + dx * L * .62, S[1] + dy * L * .62)
        A = (700, top + 70)
        mx, my = lerp(M[0], A[0], .5), lerp(M[1], A[1], .5)
        g.ctx.move_to(*M); g.ctx.curve_to(mx, my + 40 * (1 - sq), mx, my + 40 * (1 - sq), *A)
        g.stroke('#A0283A', 44 + 18 * sq)
        g.ctx.move_to(*M); g.ctx.curve_to(mx, my + 40 * (1 - sq), mx, my + 40 * (1 - sq), *A)
        g.stroke(MUSCLE, 32 + 18 * sq)
        # nerve
        if nerve > 0:
            g.ctx.move_to(x1, 1080)
            g.ctx.curve_to(780, 1060, 760, 960, mx + 20, my + 10)
            g.stroke(NERVE, 10, nerve)
            if stem > 0:
                cxp, cyp = S[0] + dx * L * .45, S[1] + dy * L * .45
                g.ctx.move_to(760, 1000); g.ctx.curve_to(680, 1000, 620, cyp + 40, cxp + 30, cyp)
                g.stroke(NERVE, 8, stem)
            if pulse is not None:
                ph = pulse % 1
                px, py = lerp(x1, mx + 20, ph), lerp(1080, my + 10, ph) - 60 * math.sin(ph * math.pi)
                g.glow(px, py, 50, Y, .9)
                g.circle(px, py, 12); g.fill('#FFFFFF')
    g.rrect(x0, 560, x1 - x0, bot - 560, 50); g.stroke('#2F6BFF', 6)
    return M, A


def cat(g, x, y, s, puff=0.0, t=0.0, scared=False):
    """Side-view cartoon cat facing right; puff 0..1 raises the fur and arches the back."""
    with sat(g, x, y, s * (1 + .25 * puff)):
        col, dark = '#FF9F43', '#C46A1A'
        arch = 60 * puff
        # tail
        g.ctx.move_to(-140, -60); g.ctx.curve_to(-230, -120 - arch, -200, -260 - arch, -160, -280 - arch)
        g.stroke(dark, 34 + 30 * puff); g.ctx.move_to(-140, -60); g.ctx.curve_to(-230, -120 - arch, -200, -260 - arch, -160, -280 - arch)
        g.stroke(col, 24 + 28 * puff)
        # legs
        for lx in (-110, -60, 60, 110):
            g.rrect(lx - 16, -40, 32, 110 + arch * .6, 16); g.fill(dark)
        # body (arched)
        g.ctx.move_to(-160, -40)
        g.ctx.curve_to(-160, -140 - arch * 2, 160, -140 - arch * 2, 160, -40)
        g.ctx.curve_to(160, 20, -160, 20, -160, -40); g.ctx.close_path()
        g.fill(col)
        if puff > 0:
            for k in range(26):
                f = k / 25
                bx = lerp(-150, 150, f)
                by = -40 - (100 + arch * 2) * math.sin(f * math.pi) * .75
                ang = -math.pi / 2 + (f - .5) * 1.6
                ln = 46 * puff
                g.poly([(bx - 9, by + 4), (bx + math.cos(ang) * ln, by + math.sin(ang) * ln), (bx + 9, by + 4)]); g.fill(col)
        # head
        hx, hy = 170, -150 - arch * .4
        for side in (-1, 1):
            g.poly([(hx + side * 50 - 20, hy - 50), (hx + side * 56, hy - 120 - 10 * puff), (hx + side * 50 + 24, hy - 40)]); g.fill(col)
        g.blob(hx, hy, 80, col)
        if puff > 0:
            for k in range(14):
                ang = k * math.tau / 14
                g.poly([(hx + math.cos(ang - .15) * 74, hy + math.sin(ang - .15) * 74), (hx + math.cos(ang) * (80 + 34 * puff), hy + math.sin(ang) * (80 + 34 * puff)),
                        (hx + math.cos(ang + .15) * 74, hy + math.sin(ang + .15) * 74)]); g.fill(col)
        for side in (-1, 1):
            g.circle(hx + 10 + side * 26, hy - 10, 14 if scared else 10); g.fill('#FFFFFF')
            g.circle(hx + 14 + side * 26, hy - 10, 7 if scared else 8); g.fill('#1B1B1B')
        g.poly([(hx + 18, hy + 12), (hx + 4, hy + 2), (hx + 32, hy + 2)]); g.fill('#FF6B86')
        if scared:
            g.ellipse(hx + 18, hy + 38, 12, 14); g.fill('#5A1A1A')
        for side in (-1, 1):
            g.ctx.move_to(hx + 40, hy + 20 + side * 8); g.ctx.line_to(hx + 110, hy + 14 + side * 22)
        g.stroke('#FFFFFF', 3, .8)


def dog(g, x, y, s, t=0.0, back=0.0):
    """Side-view cartoon dog facing left."""
    with sat(g, x + 80 * back, y, s):
        col, dark = '#8D6E63', '#5D4037'
        for lx in (-90, -40, 70, 120):
            g.rrect(lx - 18, -40, 36, 120, 16); g.fill(dark)
        g.rrect(-140, -170, 300, 150, 70); g.fill(col)
        g.ctx.move_to(150, -120); g.ctx.curve_to(220, -160, 230, -220, 210, -240); g.stroke(col, 26)
        hx, hy = -150, -200
        g.blob(hx, hy, 80, col)
        g.rrect(hx - 120, hy - 10, 100, 64, 30); g.fill(shade(col, .15))
        g.circle(hx - 120, hy + 8, 16); g.fill('#1B1B1B')
        g.ellipse(hx + 30, hy - 30, 30, 60); g.fill(dark)
        g.circle(hx - 30, hy - 20, 10); g.fill('#1B1B1B')
        if back > 0:
            g.ctx.new_sub_path(); g.ctx.arc(hx - 70, hy + 50, 16, 1.15 * math.pi, 1.85 * math.pi); g.stroke('#1B1B1B', 5)


def mouse(g, x, y, s, t=0.0, fluff=0.0):
    with sat(g, x, y, s):
        col = '#D7DCE6'
        g.ctx.move_to(-120, 20); g.ctx.curve_to(-220, 30, -230, -60, -280, -40); g.stroke('#FFB3C1', 10)
        g.ellipse(0, -40, 140, 90); g.paint(g.rgrad(-30, -80, 170, [(0, '#FFFFFF'), (1, col)]))
        if fluff > 0:
            for k in range(22):
                ang = math.pi + k * math.pi / 21
                g.poly([(math.cos(ang - .08) * 136, -40 + math.sin(ang - .08) * 86), (math.cos(ang) * (140 + 36 * fluff), -40 + math.sin(ang) * (90 + 36 * fluff)),
                        (math.cos(ang + .08) * 136, -40 + math.sin(ang + .08) * 86)]); g.fill(col)
        for ex in (60, 120):
            g.circle(ex, -130, 48); g.fill(col); g.circle(ex, -130, 30); g.fill('#FFB3C1')
        g.blob(120, -50, 70, '#FFFFFF')
        g.circle(140, -70, 10); g.fill('#1B1B1B'); g.circle(143, -73, 3); g.fill('#FFFFFF')
        g.circle(190, -40, 12); g.fill('#FF6B86')
        for side in (-1, 1):
            g.ctx.move_to(185, -36); g.ctx.line_to(250, -40 + side * 20)
        g.stroke('#8A93A6', 3)


def notes(g, x, y, t, a=1.0):
    for k in range(4):
        ph = (t * .5 + k / 4) % 1
        nx, ny = x + k * 50 + 30 * math.sin(ph * 6), y - ph * 220
        al = a * math.sin(ph * math.pi)
        g.ellipse(nx, ny, 18, 13); g.fill(Y, al)
        g.ctx.move_to(nx + 16, ny); g.ctx.line_to(nx + 16, ny - 60); g.stroke(Y, 6, al)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: goosebumps close-up beside a fluffed-up cat, Spark
    skin_zoom(g, 340, 830, 220, I.t)
    cat(g, 700, 1110, .55, puff=1, t=I.t)
    mascots.draw(g, 'spark', 790, 660, 150, I.t, 'wow')
    snow(g, I.t, .5, n=8, box=(140, 560, 760, 200))


def s1(g, u, I):          # every hair has a tiny muscle at its root
    section(g, I.t)
    q = I.at('muscle', .4)
    if q > 0:
        g.glow(600, 900, 120, MUSCLE, .5 * q)
        with sat(g, 690, 620, out_back(q)):
            g.pill(0, 0, 300, 76, MUSCLE, 'TINY MUSCLE', '#FFFFFF', 38)
    with sat(g, 300, 620, out_back(prog(u, .1, .5))):
        g.pill(0, 0, 160, 66, '#3B2A20', 'HAIR', '#FFFFFF', 34)


def s2(g, u, I):          # cold: a nerve tells the muscle to tighten
    n = I.at('nerve', .5)
    tt = I.at('tighten', .5)
    section(g, I.t, theta=.65, sq=tt, nerve=max(n, .001), pulse=(I.t * .8) if n > 0 else None)
    snow(g, I.t, .9, n=10, box=(140, 570, 720, 170))
    if n > 0:
        with sat(g, 720, 620, out_back(n)):
            g.pill(0, 0, 220, 70, NERVE, 'NERVE', '#0A1A40', 38)


def s3(g, u, I):          # the hair stands up and the skin bumps
    p = ease(prog(u, .1, 1.4))
    section(g, I.t, theta=lerp(.65, .08, p), sq=1, bump=I.at('bumps', .6), nerve=1)
    if I.at('bumps', .4) > 0:
        with sat(g, 300, 620, out_back(I.at('bumps', .4))):
            g.pill(0, 0, 220, 70, Y, 'BUMP!', '#0A1A40', 40)


def s4(g, u, I):          # fluffed-up fur traps warm air
    p = I.at('fluffed', 1.0)
    w = I.at('warm', .6)
    g.glow(CX, 880, 330, '#FF9A3C', .55 * w)
    g.circle(CX, 900, 260 + 20 * math.sin(I.t * 2)); g.stroke('#FFB25E', 6, .6 * w, dash=[20, 14])
    cat(g, CX - 40, 1010, .95, puff=p * .7, t=I.t)
    snow(g, I.t, .9, n=16, box=(120, 560, 760, 620))
    if w > 0:
        with sat(g, CX, 600, out_back(w)):
            g.pill(0, 0, 300, 76, '#FF9A3C', 'WARM AIR', '#06163F', 40)


def s5(g, u, I):          # fear does it too
    g.ctx.rectangle(0, 0, 1080, 1920); g.fill('#000820', .35 * ease(prog(u, 0, .5)))
    cat(g, 270, 1060, .72, puff=0, scared=True, t=I.t)
    dog(g, 740, 1070, .75, I.t)
    with sat(g, 300, 650, out_back(I.at('fear', .3))):
        g.text(0, 0, '!', 160, Y, outline='#03123A', ow=10)


def s6(g, u, I):          # a puffed-up cat looks bigger to a dog
    p = ease(I.at('puffed', .8))
    cat(g, 270, 1060, .72, puff=p, scared=True, t=I.t)
    dog(g, 740, 1070, .75, I.t, back=I.at('dog', .5) * .6)
    b = I.at('bigger', .4)
    if b > 0:
        with sat(g, 320, 590, out_back(b)):
            g.pill(0, 0, 260, 76, Y, 'BIGGER!', '#0A1A40', 44)


def s7(g, u, I):          # we lost most of our fur but kept the reflex
    f = 1 - ease(I.at('lost', 1.0))
    arm(g, 170, 900, 560, raise_=I.at('reflex', .6), bumps=I.at('reflex', .6), t=I.t, ghost=f)
    q = I.at('reflex', .4)
    if q > 0:
        with sat(g, CX, 640, out_back(q)):
            g.pill(0, 0, 340, 80, Y, 'REFLEX KEPT', '#0A1A40', 42)


def s8(g, u, I):          # even a favorite song can do it
    p = I.at('song', .8)
    arm(g, 170, 980, 560, raise_=p, bumps=p, t=I.t)
    with sat(g, 300, 700, 1):
        g.ctx.new_sub_path(); g.ctx.arc(0, 0, 110, math.pi, 0); g.stroke('#2F6BFF', 22)
        for side in (-1, 1):
            g.rrect(side * 110 - 32, -10, 64, 110, 26); g.fill('#FF4D6D')
    notes(g, 450, 820, I.t)
    mascots.draw(g, 'spark', 780, 740, 150, I.t, 'wow' if p > .5 else 'idle')


def s9(g, u, I):          # but scientists found a twist
    for k in range(3):
        ph = (u * .6 + k / 3) % 1
        g.ctx.new_sub_path(); g.ctx.arc(CX, 860, 80 + ph * 300, 0, math.tau); g.stroke(Y, 8, (1 - ph) * .7)
    mascots.draw(g, 'spark', CX, 930, 260, I.t, 'wow')
    with sat(g, CX + 210, 640, out_back(I.at('twist', .4))):
        g.text(0, 0, '?!', 140, Y, outline='#03123A', ow=10)


def s10(g, u, I):         # 2020: scientists studied goosebumps in mice
    mouse(g, 400, 1040, 1.0, I.t)
    with sat(g, 760, 960, 1):
        g.rrect(-30, -260, 60, 200, 20); g.fill('#E0E6F5')
        g.rrect(-80, -60, 160, 40, 14); g.fill('#8A93A6')
        g.rrect(-100, 80, 200, 40, 14); g.fill('#8A93A6')
        g.rrect(-16, -20, 32, 110, 10); g.fill('#8A93A6')
        g.circle(0, -270, 36); g.fill('#2F6BFF')
    with sat(g, 400, 640, out_back(prog(u, .05, .4))):
        g.pill(0, 0, 220, 84, Y, '2020', '#0A1A40', 50)


def s11(g, u, I):         # the same nerve also reaches stem cells
    st = I.at('stem', .6)
    section(g, I.t, theta=.4, sq=.5, nerve=1, stem=max(st, .001), pulse=I.t * .8)
    if st > 0:
        with sat(g, 290, 620, out_back(st)):
            g.pill(0, 0, 300, 76, GREEN, 'STEM CELLS', '#06163F', 40)


def s12(g, u, I):         # long cold spells: stem cells wake up, new hair grows
    w = I.at('woke', .6)
    gr = I.at('grew', 1.2)
    section(g, I.t, theta=.4, sq=.5, nerve=1, stem=.4 + .6 * w, newhair=gr, pulse=I.t * 1.2)
    snow(g, I.t, .8, n=8, box=(140, 570, 720, 160))
    if gr > 0:
        with sat(g, 690, 620, out_back(gr)):
            g.pill(0, 0, 260, 76, GREEN, 'NEW HAIR', '#06163F', 40)


def s13(g, u, I):         # in mice: warmth now, more fur later
    for k, (x, lab) in enumerate(((290, 'NOW'), (690, 'LATER'))):
        p = out_back(prog(u, .1 + k * .5, .5 + k * .5))
        with sat(g, x, 860, p):
            g.card(-180, -260, 360, 520, '#0A2A6E', 40, border='#2F6BFF')
            g.text(0, -190, lab, 54, Y)
            if k == 0:
                g.glow(0, 40, 160, '#FF9A3C', .5)
                mouse(g, 20, 120, .8, I.t)
            else:
                mouse(g, 20, 120, .8, I.t, fluff=1)
    with sat(g, CX, 1170, out_back(I.at('mice', .4))):
        g.pill(0, 0, 220, 64, '#FFFFFF', 'IN MICE', '#06163F', 34)


def s14(g, u, I):         # echo: still fluffing up fur that isn't there
    skin_zoom(g, 340, 830, 220, I.t, raise_=.5 + .5 * ease(prog(u, 0, .8)))
    cat(g, 700, 1110, .55, puff=ease(prog(u, .2, 1.0)), t=I.t)
    mascots.draw(g, 'spark', 790, 660, 150, I.t, 'idle')


def s15(g, u, I):         # question: what gives you goosebumps?
    for k, (x, lab) in enumerate(((210, 'MUSIC'), (490, 'SCARES'), (770, 'COLD'))):
        p = out_back(prog(u, .1 + k * .15, .5 + k * .15))
        with sat(g, x, 760, p):
            g.card(-125, -150, 250, 300, '#0A2A6E', 36, border='#2F6BFF')
            if k == 0:
                g.ellipse(-20, -10, 26, 19); g.fill(Y)
                g.ctx.move_to(4, -10); g.ctx.line_to(4, -100); g.ctx.line_to(50, -80); g.stroke(Y, 9)
            elif k == 1:
                g.ctx.move_to(-60, 30); g.ctx.line_to(-60, -40); g.ctx.curve_to(-60, -130, 60, -130, 60, -40); g.ctx.line_to(60, 30)
                for j in range(4):
                    g.ctx.line_to(60 - j * 30 - 15, 10); g.ctx.line_to(60 - (j + 1) * 30, 30)
                g.ctx.close_path(); g.fill('#FFFFFF')
                g.circle(-22, -50, 10); g.circle(22, -50, 10); g.fill('#06163F')
            else:
                for j in range(3):
                    ang = j * math.pi / 3
                    g.ctx.move_to(math.cos(ang) * -70, -40 + math.sin(ang) * -70); g.ctx.line_to(math.cos(ang) * 70, -40 + math.sin(ang) * 70)
                g.stroke(BLUE, 10)
            g.text(0, 100, lab, 40, '#FFFFFF')
    mascots.draw(g, 'spark', CX, 1100, 170, I.t, 'think')


SHOTS = {i: f for i, f in enumerate((s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15))}
