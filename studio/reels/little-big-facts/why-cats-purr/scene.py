"""Little Big Facts #2: why do cats purr? Cosy home scenes, a ginger cat, purr waves. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
NAVY = '#0B2A55'
GINGER, GINGER_D, CREAM = '#F2A04B', '#C8732A', '#FFF1DC'
PINK = '#FF9AB2'


# ------------------------------------------------------------------ settings
def room(g, t, wall=('#FFE7CF', '#FFD3B0'), night=False, window_x=600):
    """Full-bleed cosy room: wall, window, skirting, wooden floor, rug."""
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1300, [(0, wall[0]), (1, wall[1])]))
    # wallpaper dots
    for i in range(0, 1100, 90):
        for j in range(560, 1130, 90):
            g.circle(i + (45 if (j // 90) % 2 else 0), j, 6); g.fill('#FFFFFF', .35)
    # window
    wx, wy, ww, wh = window_x, 560, 250, 300
    g.rrect(wx - 14, wy - 14, ww + 28, wh + 28, 22); g.fill('#FFFFFF')
    g.rrect(wx, wy, ww, wh, 12)
    if night:
        g.paint(g.vgrad(wy, wy + wh, [(0, '#1B2C6B'), (1, '#3A4FA0')]))
        with g.clip_rect(wx, wy, ww, wh, 12):
            g.moon(wx + 160, wy + 90, 40)
            for k, (sx, sy) in enumerate(((40, 60), (90, 200), (200, 230), (60, 150), (210, 170))):
                g.sparkle(wx + sx, wy + sy, 7 + 2 * math.sin(t * 3 + k), '#FFFFFF', .9)
    else:
        g.paint(g.vgrad(wy, wy + wh, [(0, '#8FD3FF'), (1, '#D8F2FF')]))
        with g.clip_rect(wx, wy, ww, wh, 12):
            g.cloud(wx + 80 + 20 * math.sin(t * .4), wy + 110, .6, '#FFFFFF', .95)
            g.sun(wx + 200, wy + 70, 26, t)
    g.ctx.move_to(wx + ww / 2, wy); g.ctx.line_to(wx + ww / 2, wy + wh)
    g.ctx.move_to(wx, wy + wh / 2); g.ctx.line_to(wx + ww, wy + wh / 2)
    g.stroke('#FFFFFF', 10)
    # curtains
    for side, x0 in ((-1, wx - 20), (1, wx + ww + 20)):
        g.ctx.move_to(x0, wy - 30)
        g.ctx.curve_to(x0 + side * 50, wy + 100, x0 - side * 10, wy + 220, x0 + side * 40, wy + wh + 40)
        g.ctx.line_to(x0 + side * 70, wy + wh + 40); g.ctx.line_to(x0 + side * 70, wy - 30); g.ctx.close_path()
        g.fill('#FF8FA3' if not night else '#6B78C8', .9)
    # floor
    g.ctx.rectangle(-200, 1130, 1480, 1000)
    g.paint(g.vgrad(1130, 1600, [(0, '#D9A066'), (1, '#B5773E')]))
    for k in range(-2, 14):
        g.ctx.move_to(k * 110, 1130); g.ctx.line_to(k * 140 - 200, 1700)
    g.stroke('#A86B33', 3, .5)
    g.rrect(-200, 1118, 1480, 20, 4); g.fill('#FFFFFF', .85)


def cushion(g, x, y, w=330, col='#7FB8F0'):
    g.shadow(x, y + 40, w * .55, 24, .25)
    g.ctx.move_to(x - w / 2, y)
    g.ctx.curve_to(x - w / 2, y - 70, x + w / 2, y - 70, x + w / 2, y)
    g.ctx.curve_to(x + w / 2 + 10, y + 50, x - w / 2 - 10, y + 50, x - w / 2, y)
    g.paint(g.lgrad(0, y - 60, 0, y + 50, [(0, '#BFE0FF'), (1, col)]))
    for k in (-1, 1):
        g.circle(x + k * w * .25, y - 8, 7); g.fill('#5E95D0')


def purr_waves(g, x, y, t, a=1.0, r0=80, n=3, col='#FFFFFF', spread=.9):
    for k in range(n):
        ph = (t * .9 + k / n) % 1
        r = r0 + ph * 170
        g.ctx.new_sub_path()
        g.ctx.arc(x, y, r, -math.pi / 2 - spread, -math.pi / 2 + spread)
        g.stroke(col, 9, a * (1 - ph) * .9)


def note(g, x, y, s, col=NAVY, a=1.0):
    g.ellipse(x, y, 16 * s, 12 * s); g.fill(col, a)
    g.ctx.move_to(x + 14 * s, y); g.ctx.line_to(x + 14 * s, y - 60 * s); g.ctx.line_to(x + 36 * s, y - 48 * s)
    g.stroke(col, 6 * s, a)


def heart(g, x, y, s, col='#FF6F91', a=1.0):
    g.ctx.move_to(x, y + 22 * s)
    g.ctx.curve_to(x - 40 * s, y - 6 * s, x - 22 * s, y - 38 * s, x, y - 18 * s)
    g.ctx.curve_to(x + 22 * s, y - 38 * s, x + 40 * s, y - 6 * s, x, y + 22 * s)
    g.fill(col, a)


def paw(g, x, y, s, col='#FFFFFF', a=1.0):
    g.ellipse(x, y, 22 * s, 18 * s); g.fill(col, a)
    for dx, dy in ((-24, -26), (-8, -38), (10, -38), (26, -26)):
        g.ellipse(x + dx * s, y + dy * s, 8 * s, 10 * s); g.fill(col, a)


# ------------------------------------------------------------------ the cat
def _ear(g, side, col):
    g.poly([(side * 30, -300), (side * 78, -372), (side * 92, -250)]); g.fill(col)
    g.poly([(side * 44, -296), (side * 76, -346), (side * 84, -262)]); g.fill(PINK, .8)


def cat_face(g, x, y, t, eyes='happy', mood='content', col=GINGER):
    """Face drawn at the head centre (x, y) in cat units."""
    if eyes == 'open' or eyes == 'wide':
        r = 20 if eyes == 'open' else 25
        bl = 1.0 if (t % 3.1) > .12 else .1
        for k in (-1, 1):
            g.ellipse(x + k * 38, y - 8, r, r * bl); g.fill('#7BC96F')
            g.ellipse(x + k * 38, y - 8, r * (.25 if eyes == 'open' else .45), r * .85 * bl); g.fill('#1E2A1A')
            g.circle(x + k * 38 - 6, y - 16, 5); g.fill('#FFFFFF', bl)
    else:
        for k in (-1, 1):
            g.ctx.new_sub_path(); g.ctx.arc(x + k * 38, y - 2, 18, math.pi * 1.1, math.pi * 1.9); g.stroke('#4A2A14', 6)
    g.poly([(x - 11, y + 18), (x + 11, y + 18), (x, y + 30)]); g.fill('#FF7F9A')
    if mood == 'worried':
        g.ctx.move_to(x - 14, y + 48); g.ctx.curve_to(x - 5, y + 40, x + 5, y + 40, x + 14, y + 48); g.stroke('#4A2A14', 4)
    else:
        g.ctx.move_to(x, y + 30); g.ctx.curve_to(x - 4, y + 42, x - 16, y + 44, x - 22, y + 36)
        g.ctx.move_to(x, y + 30); g.ctx.curve_to(x + 4, y + 42, x + 16, y + 44, x + 22, y + 36)
        g.stroke('#4A2A14', 4)
    for k in (-1, 1):
        g.ellipse(x + k * 62, y + 24, 16, 10); g.fill(PINK, .55)
        for j, dy in enumerate((-6, 6, 18)):
            g.ctx.move_to(x + k * 40, y + 26 + dy * .4); g.ctx.line_to(x + k * 105, y + 14 + dy * 1.1)
        g.stroke('#FFFFFF', 3, .9)


def cat(g, x, y, s, t, pose='sit', eyes='happy', mood='content', col=GINGER, breathe=0.0, rumble=0.0, look=0):
    """A ginger cat. (x, y) = bottom centre. pose: sit (front view) or curl (sleeping loaf)."""
    jit = math.sin(t * 60) * 1.6 * rumble
    with g.at(x + jit, y, s):
        if pose == 'curl':
            g.shadow(0, 10, 190, 26, .25)
            # tail around the front
            g.ctx.move_to(150, -30); g.ctx.curve_to(170, 30, 0, 40, -120, 10)
            g.stroke(GINGER_D, 34)
            sy = 1 + .04 * math.sin(t * 2.2) + breathe
            with g.at(0, 0, 1, sx=1, sy=sy):
                g.ellipse(20, -80, 170, 85); g.paint(g.rgrad(-10, -120, 210, [(0, '#FFC27A'), (.7, col), (1, GINGER_D)]))
                for k in range(4):
                    g.ctx.new_sub_path(); g.ctx.arc(40 + k * 40, -40, 70, math.pi * 1.25, math.pi * 1.55); g.stroke(GINGER_D, 9, .6)
            with g.at(-130, 50, .62):
                for side in (-1, 1):
                    _ear(g, side, col)
                g.ellipse(0, -230, 98, 82); g.paint(g.rgrad(-20, -260, 120, [(0, '#FFC27A'), (1, col)]))
                for k in (-1, 0, 1):
                    g.ctx.move_to(k * 22, -310); g.ctx.line_to(k * 16, -282); g.stroke(GINGER_D, 7)
                g.ellipse(0, -200, 52, 34); g.fill(CREAM)
                cat_face(g, 0, -230, t, 'happy')
            for k in (-1, 1):
                g.ellipse(-150 + k * 34, -10, 30, 16); g.fill(CREAM)
            return
        g.shadow(0, 6, 120, 20, .25)
        # tail
        sw = math.sin(t * 2) * 20
        g.ctx.move_to(70, -20); g.ctx.curve_to(170, -10, 190 + sw, -120, 140 + sw, -190)
        g.stroke(col, 30)
        g.ctx.move_to(165 + sw * .9, -150); g.ctx.line_to(140 + sw, -190); g.stroke(GINGER_D, 30)
        # body
        b = 1 + breathe
        with g.at(0, 0, 1, sx=b, sy=1):
            g.smooth([(-95, 0), (-80, -130), (-40, -200), (40, -200), (80, -130), (95, 0)])
            g.ctx.close_path()
            g.paint(g.rgrad(-30, -150, 200, [(0, '#FFC27A'), (.7, col), (1, GINGER_D)]))
            g.ellipse(0, -100, 48 * b, 78); g.fill(CREAM)
            for k in (-1, 1):
                for j in range(3):
                    g.ctx.move_to(k * 92, -40 - j * 40); g.ctx.line_to(k * 62, -50 - j * 40)
                g.stroke(GINGER_D, 9)
        for k in (-1, 1):
            g.ellipse(k * 36, -6, 32, 18); g.fill(CREAM)
        # head
        with g.at(0, 0, 1, rot=look * .12):
            for side in (-1, 1):
                _ear(g, side, col)
            g.ellipse(0, -230, 100, 84); g.paint(g.rgrad(-20, -270, 130, [(0, '#FFC27A'), (.8, col), (1, GINGER_D)]))
            for k in (-1, 0, 1):
                g.ctx.move_to(k * 24, -312); g.ctx.line_to(k * 17, -280); g.stroke(GINGER_D, 8)
            g.ellipse(0, -196, 56, 36); g.fill(CREAM)
            cat_face(g, 0, -228, t, eyes, mood)


def hand(g, x, y, s, skin='#F6C9A2', a=1.0):
    """A friendly rounded hand seen from above, fingers pointing left."""
    with g.at(x, y, s, alpha=a):
        g.rrect(-10, -40, 200, 80, 40); g.fill('#7FB8F0')   # sleeve
        g.ellipse(-40, 0, 80, 56); g.fill(skin)
        for k in range(4):
            g.rrect(-150, -44 + k * 24, 110, 24, 12); g.fill(skin)
        g.ellipse(-30, -52, 40, 18); g.fill(skin)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: cat on a cushion, purr waves, Pip listening
    room(g, I.t)
    cushion(g, 650, 1100, 480)
    cat(g, 690, 1080, 1.4, I.t, 'curl', rumble=.6)
    purr_waves(g, 560, 900, I.t, 1.0, 70)
    p = I.at('nervous', .5)
    if p > 0:
        with g.at(800, 640, out_back(p)):
            g.circle(0, 0, 110); g.fill('#FFFFFF')
            g.circle(-90, 120, 18); g.fill('#FFFFFF')
            cat(g, 0, 95, .42, I.t, 'sit', 'wide', 'worried', rumble=1)
    mascots.draw(g, 'pip', 150, 960, 270, I.t, 'idle', look=(1, 0))
    for k in range(2):
        note(g, 230 + k * 70, 650 - 20 * math.sin(I.t * 2 + k), 1.0, '#C8732A', .8)


def s1(g, u, I):          # Pip says hi, paw prints and notes swirl
    room(g, I.t, ('#E6F4FF', '#CBE8FF'))
    mascots.draw(g, 'pip', CX, 900, 520 * out_back(prog(u, 0, .6)), I.t, 'wave')
    for k in range(7):
        ang = k * math.tau / 7 + I.t * .5
        x, y = CX + math.cos(ang) * 340, 860 + math.sin(ang) * 290
        if k % 2:
            paw(g, x, y, 1.0, '#F2A04B', .9)
        else:
            note(g, x, y, 1.0, NAVY, .85)


def s2(g, u, I):          # rumbly hum: big face, waveform card
    room(g, I.t, ('#FFF2D6', '#FFE0B0'), window_x=600)
    with g.at(CX - 20, 1160, 1.55):
        cat(g, 0, 0, 1, I.t, 'sit', 'happy', rumble=1)
    g.card(150, 1010, 680, 150, '#FFFFFF', 40, .95)
    amp = 45 * (.6 + .4 * I.at('rumbly', .4))
    g.ctx.move_to(190, 1085)
    for x in range(190, 791, 6):
        g.ctx.line_to(x, 1085 + math.sin(x * .035 - I.t * 9) * amp * (.6 + .4 * math.sin(x * .011 + I.t * 3)))
    g.stroke('#F2A04B', 10)


def s3(g, u, I):          # breathing in and out
    room(g, I.t, ('#E8F7EE', '#CDEFD9'))
    ph = I.t - I.word('breathing')
    out_p = I.at('out', .4)
    breath = math.sin(ph * 3.2) * .07 if ph > 0 else 0
    cat(g, CX, 1090, 1.25, I.t, 'sit', 'happy', breathe=breath, rumble=.7)
    pin = I.at('in', .4)
    with g.at(220, 640, out_back(pin)):
        g.pill(0, 0, 240, 90, '#7FE0C2', 'IN', NAVY, 50)
    for k in range(3):
        y = 760 + k * 60
        g.arrow(140, y, 300, y + 40, '#3A9FDB', 10, 30, a=pin * (.5 + .5 * math.sin(I.t * 4 + k)))
    with g.at(780, 640, out_back(out_p)):
        g.pill(0, 0, 260, 90, '#FFD93D', 'OUT', NAVY, 50)
    for k in range(3):
        y = 780 + k * 60
        g.arrow(680, y + 40, 860, y, '#F2A04B', 10, 30, a=out_p * (.5 + .5 * math.sin(I.t * 4 + k + 1)))


def s4(g, u, I):          # tiny pads in the throat, seen through a magnifier
    room(g, I.t, ('#F3ECFF', '#E2D6FF'), window_x=40)
    cat(g, 330, 1110, 1.1, I.t, 'sit', 'happy', rumble=.6)
    p = I.at('throat', .6)
    mx, my = 700, 800
    g.ctx.move_to(330 + 40, 1110 - 300); g.ctx.line_to(mx - 150, my); g.stroke('#FFFFFF', 4, p, dash=[12, 10])
    with g.at(mx, my, out_back(p)):
        g.ctx.move_to(130, 130); g.ctx.line_to(220, 230); g.stroke('#8A5A3C', 34)
        g.circle(0, 0, 175); g.fill('#FFE4EA')
        g.circle(0, 0, 175); g.stroke('#0B2A55', 18)
        vib = math.sin(I.t * 40) * 6
        for side in (-1, 1):
            g.ctx.move_to(side * 120, -110)
            g.ctx.curve_to(side * (30 + vib), -40, side * (30 - vib), 40, side * 120, 110)
            g.ctx.line_to(side * 150, 110); g.ctx.line_to(side * 150, -110); g.ctx.close_path()
            g.fill('#FF8FA3')
        pp = I.at('pads', .5)
        for side in (-1, 1):
            g.glow(side * 42, 0, 60 * pp, '#FFD93D', .6)
            g.circle(side * 42, 0, 26 * out_back(pp)); g.fill('#FFB3C6')
            g.circle(side * 42, 0, 26 * out_back(pp)); g.stroke('#C2185B', 4, pp)
    with g.at(mx, 1060, out_back(I.at('pads', .5))):
        g.pill(0, 0, 300, 84, '#FFD93D', 'TINY PADS', NAVY, 42)


def basket(g, x, y, w=420):
    g.shadow(x, y + 40, w * .55, 22, .3)
    g.ctx.move_to(x - w / 2, y - 80); g.ctx.line_to(x + w / 2, y - 80)
    g.ctx.line_to(x + w / 2 - 30, y + 30); g.ctx.line_to(x - w / 2 + 30, y + 30); g.ctx.close_path()
    g.paint(g.vgrad(y - 80, y + 30, [(0, '#D9A066'), (1, '#9C6430')]))
    for k in range(9):
        g.ctx.move_to(x - w / 2 + 20 + k * w / 9, y - 76); g.ctx.line_to(x - w / 2 + 40 + k * w / 9, y + 26)
    g.stroke('#8A5428', 5, .6)
    g.rrect(x - w / 2 - 14, y - 96, w + 28, 32, 16); g.fill('#B5773E')


def s5(g, u, I):          # kittens in a basket
    room(g, I.t, ('#FFF6E0', '#FFE7B8'))
    basket(g, CX, 1080, 520)
    cols = ('#F2A04B', '#9AA3B2', '#F7E3C6')
    for k, (dx, c) in enumerate(zip((-140, 0, 140), cols)):
        with g.at(CX + dx, 1010 - 10 * math.sin(I.t * 2 + k), out_back(prog(u, .2 + k * .25, .7 + k * .25))):
            cat(g, 0, 0, .5, I.t + k, 'curl', col=c, breathe=.02 * math.sin(I.t * 3 + k))
    purr_waves(g, CX, 900, I.t, .8, 60)
    with g.at(CX, 640, out_back(I.at('few', .5))):
        g.pill(0, 0, 460, 90, '#FFD93D', 'A FEW DAYS OLD', NAVY, 44)


def s6(g, u, I):          # mom curls around kittens and purrs back
    room(g, I.t, ('#FFEAF0', '#FFD2DF'), window_x=60)
    cushion(g, CX, 1090, 640, '#F7A8C0')
    cat(g, CX + 40, 1070, 1.25, I.t, 'curl', rumble=.4)
    for k, dx in enumerate((-90, 60)):
        cat(g, CX + dx, 1105, .38, I.t + k, 'curl', col='#F7E3C6' if k else '#9AA3B2')
    purr_waves(g, CX - 150, 880, I.t, .9, 50)
    purr_waves(g, CX + 120, 860, I.t + .5, .9 * I.at('back', .4), 50, col='#FFD93D')
    p = I.at('back', .6)
    for k in range(5):
        ph = (I.t * .4 + k / 5) % 1
        heart(g, CX - 200 + k * 100, 800 - ph * 200, 1.1, '#FF6F91', p * math.sin(ph * math.pi))


def sofa(g, x, y, w=760):
    g.shadow(x, y + 30, w * .5, 26, .3)
    g.rrect(x - w / 2, y - 260, w, 170, 50); g.fill('#5E95D0')
    g.rrect(x - w / 2 + 20, y - 120, w - 40, 110, 30); g.paint(g.vgrad(y - 120, y, [(0, '#8EC2F2'), (1, '#5E95D0')]))
    for k in (-1, 1):
        g.rrect(x + k * (w / 2 - 50) - 55, y - 190, 110, 190, 45); g.fill('#4A80BC')


def s7(g, u, I):          # cozy: a gentle hand strokes the cat on the sofa
    room(g, I.t, ('#E9F6FF', '#D2ECFF'), window_x=80)
    sofa(g, CX, 1110)
    cat(g, CX + 20, 1060, 1.0, I.t, 'curl', rumble=.6)
    p = I.at('pet', .5)
    stroke_x = math.sin(I.t * 2.4) * 90
    hand(g, CX + 150 + stroke_x, 900 + math.cos(I.t * 2.4) * 8, 1.0, a=p)
    purr_waves(g, CX - 60, 870, I.t, .9, 60)
    for k in range(3):
        ph = (I.t * .5 + k / 3) % 1
        heart(g, CX - 260 + k * 60, 820 - ph * 180, 1.0, '#FF6F91', math.sin(ph * math.pi) * p)


def s8(g, u, I):          # the vet: friendly room, nervous cat still purring
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1300, [(0, '#E3FBF2'), (1, '#BDEFDC')]))
    for j in range(560, 1140, 60):
        g.ctx.move_to(-200, j); g.ctx.line_to(1300, j)
    g.stroke('#FFFFFF', 3, .5)
    g.card(640, 560, 250, 200, '#FFFFFF', 30)
    paw(g, 765, 680, 1.8, '#7FE0C2')
    g.ctx.rectangle(-200, 1150, 1480, 1000); g.fill('#9ED9C2')
    # exam table with towel
    g.rrect(200, 1000, 600, 60, 20); g.fill('#D7DEE8')
    g.rrect(250, 1060, 40, 120, 10); g.rrect(710, 1060, 40, 120, 10); g.fill('#AEB8C6')
    g.rrect(300, 975, 400, 40, 18); g.fill('#FFD93D')
    cat(g, CX, 995, 1.0, I.t, 'sit', 'wide', 'worried', rumble=1)
    purr_waves(g, CX, 800, I.t, .7, 60, spread=.7)
    # stethoscope sign
    g.ctx.new_sub_path(); g.ctx.arc(200, 690, 50, 0, math.pi); g.stroke('#5E95D0', 10)
    g.circle(200, 760, 18); g.fill('#5E95D0')


def s9(g, u, I):          # lullaby: night room, sleepy cat, floating notes
    room(g, I.t, ('#33407A', '#1F2A5C'), night=True, window_x=600)
    g.glow(380, 1000, 420, '#FFD27A', .25)
    cushion(g, 380, 1090, 460, '#8E7CC3')
    cat(g, 400, 1070, 1.1, I.t * .6, 'curl')
    for k in range(5):
        ph = (I.t * .3 + k / 5) % 1
        note(g, 300 + k * 70 + math.sin(ph * 6) * 30, 920 - ph * 330, 1.1, '#FFE680', math.sin(ph * math.pi))
    with g.at(400, 640, out_back(I.at('lullaby', .5))):
        g.pill(0, 0, 320, 84, '#FFD93D', 'CALM', NAVY, 44)


def s10(g, u, I):         # happy or calming: two cards
    room(g, I.t, ('#FFF2D6', '#FFE0B0'))
    for k, (x, lab, word) in enumerate(((290, 'HAPPY', 'happy'), (700, 'CALMING', 'better'))):
        p = I.at(word, .5)
        with g.at(x, 860, lerp(.85, 1, out_back(p)), alpha=.35 + .65 * p):
            g.card(-190, -270, 380, 470, '#FFFFFF', 40)
            if k == 0:
                cat(g, 0, 110, .8, I.t, 'sit', 'open')
                heart(g, 110, -170, 1.5)
            else:
                cat(g, 20, 110, .6, I.t, 'curl')
                purr_waves(g, -30, 0, I.t, .9, 40)
            g.pill(0, 160, 300, 70, '#FFD93D', lab, NAVY, 38)


def s11(g, u, I):         # question: Pip thinks about purring
    room(g, I.t, ('#E6F4FF', '#CBE8FF'), window_x=60)
    mascots.draw(g, 'pip', 330, 960, 400, I.t, 'think')
    p = out_back(prog(u, .3, 1.0))
    for k, (dx, dy, r) in enumerate(((560, 760, 20), (610, 700, 30))):
        g.circle(dx, dy, r * p); g.fill('#FFFFFF')
    with g.at(720, 600, p):
        g.cloud(0, 0, 2.2, '#FFFFFF')
        cat(g, -30, 90, .42, I.t, 'sit', 'happy', rumble=.5)
        g.qmark(90, 10, 110, NAVY)
    purr_waves(g, 330, 760, I.t, .5 * p, 60)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
