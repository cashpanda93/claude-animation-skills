"""The Food Files #2: why bread goes stale. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
INK = '#3A1608'
RED = '#E6392B'
CRUST, CRUST2, CRUMB = '#C9782E', '#8E4A17', '#FFE9C2'
WATER, STARCH, CRYS = '#5CC8FF', '#F6E7B8', '#9FE3FF'
COLD, WARM = '#3B82F6', '#FF8A1F'


# ------------------------------------------------------------------ props
def board(g, y=1100, x=150, w=680):
    g.shadow(x + w / 2, y + 78, w * .5, 20, .25)
    g.rrect(x, y, w, 70, 30); g.paint(g.lgrad(0, y, 0, y + 70, [(0, '#D9A066'), (1, '#B57B45')]))
    for k in range(4):
        g.ctx.move_to(x + 40 + k * 150, y + 22); g.ctx.line_to(x + 140 + k * 150, y + 24)
    g.stroke('#C48A50', 3)
    g.circle(x + w - 40, y + 35, 13); g.fill('#8A5A2C')


def loaf(g, x, y, s, t, stale=0.0, steam=0.0, face=None):
    """A crusty loaf, base centre at (x, y)."""
    with g.at(x, y, s):
        g.shadow(0, 6, 250, 22, .3)
        cx = g.ctx
        cx.move_to(-250, 0)
        cx.curve_to(-270, -120, -170, -230, 0, -235)
        cx.curve_to(170, -230, 270, -120, 250, 0)
        cx.close_path()
        g.paint(g.rgrad(-60, -170, 330, [(0, '#F2B266'), (.55, CRUST), (1, CRUST2)]))
        for k in range(4):                       # scoring slashes
            xx = -150 + k * 100
            cx.move_to(xx - 30, -150 + abs(k - 1.5) * 18); cx.curve_to(xx, -185, xx + 30, -180, xx + 50, -150 + abs(k - 1.5) * 18)
        g.stroke('#F7D49A', 12)
        g.ellipse(-90, -175, 55, 18); g.fill('#FFFFFF', .18)
        if face:
            for k in (-1, 1):
                g.circle(k * 50, -95, 16); g.fill('#FFFFFF'); g.circle(k * 50 + 3, -92, 9); g.fill(INK)
            if face == 'happy':
                cx.arc(0, -60, 26, .15 * math.pi, .85 * math.pi); g.stroke(INK, 7)
            else:
                cx.arc(0, -35, 24, 1.15 * math.pi, 1.85 * math.pi); g.stroke(INK, 7)
        if stale > 0:
            for k in range(9):
                ang = k * 2.4
                px, py = math.cos(ang) * (60 + k * 18), -110 + math.sin(ang * 1.3) * 70
                tw = .6 + .4 * math.sin(t * 5 + k)
                crystal(g, px, py, 16 * stale * tw, a=stale)
    if steam > 0:
        for k in range(3):
            g.smoke(x - 90 + k * 90, y - 240 * s, t + k * .6, .9, '#FFFFFF', a=.55 * steam, seed=k + 4)


def crystal(g, x, y, r, col=CRYS, a=1.0, rot=0.0):
    """A small hexagonal starch crystal with a shine."""
    if r <= .5:
        return
    pts = [(x + math.cos(rot + i * math.pi / 3) * r, y + math.sin(rot + i * math.pi / 3) * r) for i in range(6)]
    g.poly(pts); g.fill(col, a * .9)
    g.poly(pts); g.stroke('#FFFFFF', max(2, r * .15), a=a)
    g.sparkle(x - r * .3, y - r * .3, r * .5, '#FFFFFF', a * .9)


def slice_(g, x, y, s, toast=0.0, stale=0.0, t=0.0, face=None):
    """A slice of bread, centre (x, y)."""
    with g.at(x, y, s):
        cx = g.ctx
        def shape(k):
            cx.move_to(-150 * k, 170 * k)
            cx.line_to(-150 * k, -40 * k)
            cx.curve_to(-210 * k, -60 * k, -200 * k, -200 * k, -90 * k, -190 * k)
            cx.curve_to(-60 * k, -240 * k, 60 * k, -240 * k, 90 * k, -190 * k)
            cx.curve_to(200 * k, -200 * k, 210 * k, -60 * k, 150 * k, -40 * k)
            cx.line_to(150 * k, 170 * k)
            cx.close_path()
        g.shadow(0, 185, 170, 18, .25)
        shape(1); g.fill(lerp_col(CRUST, '#7A3B10', toast))
        shape(.9); g.paint(g.rgrad(-30, -40, 220, [(0, lerp_col('#FFF6DE', '#F4B860', toast)), (1, lerp_col(CRUMB, '#D98A3A', toast))]))
        for k in range(14):                      # crumb holes
            hx, hy = math.sin(k * 3.1) * 100, math.cos(k * 1.7) * 110 - 10
            g.ellipse(hx, hy, 7 + k % 3 * 3, 5 + k % 2 * 3); g.fill('#E8C98F' if toast < .5 else '#B86A28', .8)
        if face:
            for k in (-1, 1):
                g.circle(k * 45, -40, 14); g.fill('#FFFFFF'); g.circle(k * 45 + 2, -37, 8); g.fill(INK)
            if face == 'happy':
                cx.arc(0, 0, 26, .15 * math.pi, .85 * math.pi)
            else:
                cx.move_to(-25, 25); cx.line_to(25, 25)
            g.stroke(INK, 7)
        if stale > 0:
            for k in range(7):
                crystal(g, math.sin(k * 2.2) * 95, math.cos(k * 1.3) * 100 + 10, 15 * stale * (.7 + .3 * math.sin(t * 4 + k)), a=stale)


def lerp_col(a, b, x):
    from core.gfx import mix
    r = mix(a, b, clamp(x))
    return '#%02X%02X%02X' % tuple(int(v * 255) for v in r[:3])


def granule(g, x, y, r, t, swell=0.0, ph=0.0):
    """A starch granule: ringed oval that swells into a wobbly gel blob."""
    rr = r * (1 + 1.1 * swell)
    pts = []
    for i in range(16):
        ang = i * math.tau / 16
        w = 1 + swell * .08 * math.sin(ang * 3 + t * 4 + ph)
        pts.append((x + math.cos(ang) * rr * w, y + math.sin(ang) * rr * .85 * w))
    g.smooth(pts, close=True)
    g.paint(g.rgrad(x - rr * .3, y - rr * .3, rr * 1.4, [(0, '#FFFFFF'), (1, lerp_col(STARCH, '#CFEFFF', swell))]))
    g.smooth(pts, close=True); g.stroke('#D9B865', 4)
    for k in (1, 2):
        g.ellipse(x, y, rr * k * .3, rr * k * .25); g.stroke('#E5CB86', 3, a=1 - swell * .7)


def chains(g, x, y, w, h, order, t, col='#D9A43A'):
    """Starch chains: wiggly strands (order 0) that straighten and pack into a tight stack (order 1)."""
    n = 7
    for i in range(n):
        y0 = lerp(y + h * (.1 + .8 * ((i * 37) % 7) / 6), y + h * .2 + i * h * .6 / (n - 1), order)
        x0 = lerp(x + 20 * math.sin(i * 2), x + w * .18, order)
        x1 = lerp(x + w - 30 * math.cos(i * 3), x + w * .82, order)
        pts = []
        for j in range(12):
            f = j / 11
            amp = (1 - order) * 34
            pts.append((lerp(x0, x1, f), y0 + amp * math.sin(f * 9 + i * 1.7 + t * 2) + (1 - order) * 30 * math.sin(f * 3 + i)))
        g.smooth(pts)
        g.stroke(col, 12)
        g.smooth(pts)
        g.stroke('#FFE9A8', 4, a=.7)
    if order > .7:
        a = (order - .7) / .3
        g.rrect(x + w * .14, y + h * .14, w * .72, h * .72, 20); g.stroke(CRYS, 8, a=a)
        for k in range(4):
            g.sparkle(x + w * (.18 + .21 * k), y + h * .12 + 20 * math.sin(t * 3 + k), 20, '#FFFFFF', a)


def oven(g, x, y, s, t, heat=1.0):
    with g.at(x, y, s):
        g.shadow(0, 300, 330, 24, .3)
        g.rrect(-320, -280, 640, 580, 40); g.paint(g.lgrad(0, -280, 0, 300, [(0, '#E9EEF2'), (1, '#B8C2CC')]))
        g.rrect(-300, -260, 600, 90, 24); g.fill('#5B6573')
        for k in range(4):
            g.circle(-200 + k * 90, -215, 22); g.fill('#D7DEE6'); g.circle(-200 + k * 90, -215, 22); g.stroke('#2E3440', 4)
        g.circle(210, -215, 14); g.fill(RED if heat > .3 else '#888888')
        g.rrect(-280, -140, 560, 400, 30); g.fill('#2E3440')
        g.rrect(-250, -110, 500, 340, 22)
        g.paint(g.rgrad(0, 100, 360, [(0, lerp_col('#3A2A20', '#FFB04A', heat)), (1, lerp_col('#1E1A18', '#C2401A', heat))]))
        for k in range(5):
            g.ctx.move_to(-220 + k * 110, 200); g.ctx.line_to(-170 + k * 110, 200)
        g.stroke('#FF5A1F', 10, a=heat * (.6 + .4 * math.sin(t * 6)))
        g.rrect(-220, -150 + 0, 440, 16, 8); g.fill('#9AA3AD')


def bag(g, x, y, w, h, a=1.0):
    """A clear, sealed plastic bag (drawn over the contents)."""
    g.rrect(x - w / 2, y - h / 2, w, h, 50); g.fill('#E8F4FF', .28 * a)
    g.rrect(x - w / 2, y - h / 2, w, h, 50); g.stroke('#9EC9EE', 6, a)
    g.ctx.move_to(x - w * .35, y - h * .35); g.ctx.curve_to(x - w * .4, y - h * .1, x - w * .38, y + h * .1, x - w * .32, y + h * .3)
    g.stroke('#FFFFFF', 10, a=.6 * a)
    g.rrect(x + w / 2 - 20, y - 50, 70, 100, 18); g.fill('#F2C94C', a)


def fridge(g, x, y, s, t, open_=0.0, cold=1.0):
    with g.at(x, y, s):
        g.shadow(0, 330, 230, 22, .3)
        g.rrect(-220, -330, 440, 660, 40); g.paint(g.lgrad(-220, 0, 220, 0, [(0, '#F4F8FB'), (1, '#C9D6E2')]))
        g.rrect(-195, -305, 390, 610, 30); g.fill('#E8F6FF')
        g.glow(0, -150, 260, '#BDE8FF', .6 * cold)
        for k in range(2):
            g.rrect(-185, -90 + k * 200, 370, 12, 6); g.fill('#9ED5F5')
        for k in range(6):
            ph = (t * .3 + k / 6) % 1
            g.sparkle(-150 + k * 60, -280 + ph * 560, 12, '#FFFFFF', a=math.sin(ph * math.pi) * cold)
        # door swings open to the left
        dw = 440 * (1 - .82 * open_)
        g.rrect(-220 - (440 - dw) * 0, -330, dw, 660, 40)
        g.paint(g.lgrad(-220, 0, -220 + dw, 0, [(0, '#FFFFFF'), (1, '#D3DEE8')]))
        g.rrect(-220 + dw - 50, -120, 18, 160, 9); g.fill('#9AA3AD', 1 - open_)


def thermo(g, x, y, h, level, col):
    g.rrect(x - 24, y - h, 48, h, 24); g.fill('#FFFFFF')
    g.rrect(x - 24, y - h, 48, h, 24); g.stroke(INK, 5)
    fh = (h - 30) * clamp(level)
    g.rrect(x - 12, y - 15 - fh, 24, fh + 10, 12); g.fill(col)
    g.circle(x, y + 10, 40); g.fill(col); g.circle(x, y + 10, 40); g.stroke(INK, 5)


def toaster(g, x, y, s, t, glow=0.0):
    with g.at(x, y, s):
        g.shadow(0, 150, 240, 20, .3)
        g.rrect(-230, -110, 460, 260, 90); g.paint(g.lgrad(0, -110, 0, 150, [(0, '#F7F9FB'), (1, '#AEB8C2')]))
        for k in (-1, 1):
            g.rrect(k * 90 - 70, -122, 140, 26, 12); g.fill('#3A3F48')
        g.rrect(190, -20, 40, 80, 14); g.fill('#3A3F48')
        g.ellipse(-120, -60, 60, 16); g.fill('#FFFFFF', .5)
        g.glow(0, -110, 220, '#FF7A1A', .5 * glow)


def snail(g, x, y, s, t):
    with g.at(x, y, s):
        g.ellipse(0, 30, 120, 26); g.fill('#B8D98A')
        g.circle(-10, -20, 70); g.paint(g.rgrad(-30, -40, 90, [(0, '#F2C27A'), (1, '#B5762E')]))
        g.ctx.arc(-10, -20, 40, 0, 5); g.stroke('#8E5A20', 8)
        g.circle(95, 0, 26); g.fill('#B8D98A')
        for k in (-1, 1):
            g.ctx.move_to(95 + k * 8, -20); g.ctx.line_to(105 + k * 18, -65); g.stroke('#8FB86A', 6)
            g.circle(105 + k * 18, -68, 8); g.fill(INK)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: loaf glittering with crystals, magnifier, amazed chef
    board(g, 1110)
    loaf(g, 560, 1110, 1.05, I.t, stale=1.0)
    with g.at(640, 760, 1.0):
        g.circle(0, 0, 120); g.fill('#E8F6FF', .55)
        with g.clip_rect(-120, -120, 240, 240, 120):
            for i in range(3):
                for j in range(3):
                    crystal(g, -80 + i * 80, -80 + j * 80 + (i % 2) * 20, 34, rot=.2)
        g.circle(0, 0, 120); g.stroke('#6B4A2C', 16)
        with g.at(0, 0, 1, rot=.75):
            g.rrect(120, -20, 140, 40, 18); g.fill('#6B4A2C')
    mascots.draw(g, 'chef', 230, 830, 300, I.t, 'wow')


def s1(g, u, I):          # hot oven: granules soak up water droplets
    oven(g, CX, 840, .95, I.t, heat=ease(prog(u, 0, 1)))
    with g.clip_rect(CX - 237, 735, 475, 323, 20):
        for k in range(5):
            gx, gy = CX - 180 + k * 90, 900 + (k % 2) * 60
            granule(g, gx, gy, 32, I.t, swell=.35 * prog(u, .8, 2.6), ph=k)
            for d in range(2):
                ph = clamp((u - .3 - k * .15 - d * .5) / 1.2)
                if 0 < ph < 1:
                    g.droplet(gx + (d - .5) * 40, lerp(760, gy - 20, ease(ph)), 14, WATER, a=1 - ph * .6)
    with g.at(CX, 1180, out_back(I.at('water', .5))):
        g.pill(0, 0, 300, 74, WATER, '+ WATER', INK, 38)


def s2(g, u, I):          # granules swell into a gel
    g.card(130, 560, 720, 560, '#FFFFFF', 46)
    sw = ease(prog(u, .2, 1.6))
    for i in range(3):
        for j in range(2):
            granule(g, 260 + i * 230, 720 + j * 230, 50, I.t, swell=sw * (.85 + .15 * ((i + j) % 2)), ph=i + j * 3)
    with g.at(CX, 1170, out_back(I.at('gel', .5))):
        g.pill(0, 0, 260, 74, '#6FBF3A', 'SOFT GEL', '#FFFFFF', 38)


def s3(g, u, I):          # loaf cools on the board, steam fades, thermometer falls
    board(g, 1110)
    st = 1 - ease(prog(u, .5, 3.0))
    loaf(g, 430, 1110, 1.0, I.t, steam=st)
    thermo(g, 800, 1060, 420, lerp(.85, .25, ease(prog(u, .3, 3.0))), lerp_col(RED, COLD, prog(u, .3, 3.0)))
    with g.at(430, 640, out_back(I.at('lining', .5))):
        g.pill(0, 0, 330, 74, COLD, 'COOLING...', '#FFFFFF', 36)


def s4(g, u, I):          # strands straighten and pack into a crystal
    g.card(130, 560, 720, 560, '#FFFFFF', 46)
    order = ease(prog(u, .3, 1.8))
    chains(g, 170, 600, 640, 480, order, I.t)
    with g.at(CX, 1170, out_back(I.at('crystals', .5))):
        g.pill(0, 0, 330, 74, CRYS, 'CRYSTALS', INK, 40, glow=CRYS)


def s5(g, u, I):          # crystals pull water out of the crumb
    g.card(130, 560, 720, 560, '#FFF6DE', 46)
    for k in range(7):                       # the gluten web on the left
        g.ctx.move_to(170, 620 + k * 70); g.ctx.curve_to(260, 600 + k * 70, 330, 660 + k * 70, 420, 630 + k * 70)
    for k in range(5):
        g.ctx.move_to(190 + k * 55, 600); g.ctx.curve_to(170 + k * 55, 800, 230 + k * 55, 900, 200 + k * 55, 1090)
    g.stroke('#E3B873', 6)
    for i in range(2):
        for j in range(3):
            crystal(g, 640 + i * 110, 680 + j * 150, 48, rot=.2)
    for k in range(6):
        ph = clamp((u - .2 - k * .25) / 1.3)
        if 0 < ph < 1:
            sx, sy = 260 + (k % 3) * 50, 680 + (k // 3) * 250 + (k % 3) * 60
            g.droplet(lerp(sx, 640 + (k % 2) * 110, ease(ph)), lerp(sy, 680 + (k % 3) * 150, ease(ph)), 18, WATER)
    g.arrow(380, 1060, 600, 1060, WATER, 10, 34, a=prog(u, .4, .9))


def s6(g, u, I):          # a sealed bag can't stop it
    board(g, 1110)
    knock = I.since('firm')
    sh = 6 * math.sin(knock * 40) * math.exp(-knock * 4) if knock > 0 else 0
    loaf(g, 470 + sh, 1090, .9, I.t, stale=ease(prog(u, .4, 1.6)), face='grumpy')
    bag(g, 470, 950, 640, 360)
    with g.at(470, 640, out_back(I.at('sealed', .5))):
        g.pill(0, 0, 380, 74, RED, 'STILL STALES', '#FFFFFF', 38)


def s7(g, u, I):          # the science name on a lab card
    with g.at(CX, 720, out_back(prog(u, 0, .6))):
        g.card(-370, -130, 740, 260, '#FFFFFF', 40)
        g.text(0, -20, 'starch + time + cool', 46, '#8A6A55', which='body')
        g.text(0, 60, '= stiff crystals', 56, INK)
    slice_(g, 330, 1010, .62, stale=I.at('retro', .6), t=I.t)
    mascots.draw(g, 'chef', 700, 1080, 220, I.t, 'think')


def s8(g, u, I):          # the fridge twist
    fridge(g, 420, 860, .85, I.t, open_=ease(prog(u, .2, 1.0)))
    with g.at(420, 860, .85):
        loaf(g, 30, 85, .55, I.t, face='grumpy', stale=prog(u, 1.0, 2.0))
    mascots.draw(g, 'chef', 790, 920, 230, I.t, 'wow')
    g.qmark(790, 690, 110, RED, a=prog(u, .6, 1.0))


def s9(g, u, I):          # bar chart: fridge stales fastest
    g.card(130, 560, 720, 590, '#FFFFFF', 46)
    g.text(CX, 640, 'Staling speed', 46, INK)
    base = 1040
    bars = [('COUNTER', .55, WARM), ('FRIDGE', 1.0, COLD), ('FREEZER', .2, '#8FD3F0')]
    for k, (lab, v, col) in enumerate(bars):
        bx = 220 + k * 220
        hh = 300 * v * ease_out(prog(u, .2 + k * .2, 1.0 + k * .2))
        g.rrect(bx, base - hh, 140, hh + 1, 18); g.fill(col)
        g.text(bx + 70, base + 50, lab, 30, INK)
    p = out_back(I.at('fastest', .5))
    with g.at(510, 680, p):
        g.pill(0, 0, 220, 60, RED, 'FASTEST', '#FFFFFF', 32)


def s10(g, u, I):         # the freezer slows it: snowflakes + a snail
    g.card(150, 560, 680, 470, '#E8F6FF', 50, border='#9ED5F5')
    for k in range(9):
        ph = (u * .25 + k / 9) % 1
        x0 = 190 + (k * 73) % 600
        g.star(x0, 590 + ph * 420, 14, '#FFFFFF', math.sin(ph * math.pi), n=6, inner=.3)
    slice_(g, 380, 800, .65, t=I.t, face='happy')
    with g.at(650, 880, 1):
        snail(g, lerp(-30, 30, u / 3), 0, .9, I.t)
    with g.at(CX, 1130, out_back(I.at('slows', .5))):
        g.pill(0, 0, 300, 74, COLD, 'SLOWER', '#FFFFFF', 38)


def s11(g, u, I):         # heat can undo it
    p = I.at('heat', .6)
    g.glow(CX, 840, 420, WARM, .45 * p)
    slice_(g, CX, 840, .9, toast=.15 * p, stale=1 - p, t=I.t, face='happy' if p > .5 else None)
    for k in range(3):
        g.flame(CX - 200 + k * 200, 1170, .7, I.t + k, a=p)


def s12(g, u, I):         # toaster pops a slice, crystals melt into droplets
    pop = ease_out(prog(u, .3, .8))
    with g.clip_rect(0, 0, 1080, 840 + 0, 0):
        slice_(g, CX, lerp(900, 640, pop), .62, toast=.6, stale=1 - prog(u, .8, 1.8), t=I.t)
    toaster(g, CX, 960, 1.0, I.t, glow=1 - pop * .6)
    for k in range(4):
        ph = clamp((u - .9 - k * .2) / 1.0)
        if 0 < ph < 1:
            g.droplet(CX - 90 + k * 60, 600 + ph * 120, 12, WATER, a=1 - ph)
    g.sparkle(CX + 170, 560, 30, '#FFE066', a=prog(u, .8, 1.2))


def s13(g, u, I):         # eat it warm: steaming slice now, then a clock and it stiffens
    g.card(150, 560, 320, 520, '#FFF3E0', 40)
    g.card(510, 560, 320, 520, '#E8F6FF', 40)
    slice_(g, 310, 800, .62, toast=.4, t=I.t, face='happy')
    g.smoke(310, 700, I.t, .7, '#FFFFFF', a=.6)
    a2 = prog(u, .8, 1.4)
    slice_(g, 670, 800, .62, toast=.4, stale=I.at('cools', .8), t=I.t, face='grumpy' if a2 > .5 else None)
    g.text(310, 1040, 'WARM', 40, WARM)
    g.text(670, 1040, 'COOLED', 40, COLD, a=a2)
    g.arrow(455, 1120, 525, 1120, INK, 8, 28, a=a2)


def s14(g, u, I):         # echo: the loaf, crystals, chef
    board(g, 1110)
    loaf(g, 380, 1110, .85, I.t, stale=1.0, face='happy')
    mascots.draw(g, 'chef', 740, 930, 300, I.t, 'idle')
    with g.at(CX, 640, out_back(prog(u, .3, .8))):
        g.pill(0, 0, 380, 84, RED, 'CASE CLOSED', '#FFFFFF', 40)


def s15(g, u, I):         # question: counter, fridge or freezer?
    opts = [('COUNTER', WARM), ('FRIDGE', COLD), ('FREEZER', '#5CC8FF')]
    for k, (lab, col) in enumerate(opts):
        x = 230 + k * 260
        p = out_back(prog(u, .1 + k * .2, .5 + k * .2))
        with g.at(x, 820, p):
            g.card(-110, -170, 220, 300, '#FFFFFF', 34, border=col)
            if k == 0:
                board(g, 40, -90, 180)
                loaf(g, 0, 40, .28, I.t)
            elif k == 1:
                fridge(g, 0, -20, .3, I.t)
            else:
                g.rrect(-70, -120, 140, 170, 20); g.fill('#E8F6FF'); g.rrect(-70, -120, 140, 170, 20); g.stroke('#9ED5F5', 6)
                g.star(0, -35, 40, '#5CC8FF', n=6, inner=.3)
            g.text(0, 100, lab, 30, col)
    mascots.draw(g, 'chef', CX, 1110, 150, I.t, 'think')


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
