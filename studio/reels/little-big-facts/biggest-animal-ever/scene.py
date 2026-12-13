"""Little Big Facts #3: the biggest animal ever (blue whale). Bright friendly ocean. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
NAVY = '#0B2A55'
WHALE_TOP, WHALE_BELLY = '#3F68A8', '#B9CCE6'


# ------------------------------------------------------------------ settings
def ocean(g, t, deep=('#5EC4F0', '#1B5FA8'), floor=True, rays=True):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1500, [(0, deep[0]), (1, deep[1])]))
    if rays:
        for k in range(6):
            x0 = -100 + k * 220 + 40 * math.sin(t * .3 + k)
            g.poly([(x0, -100), (x0 + 120, -100), (x0 + 320, 1300), (x0 + 160, 1300)])
            g.fill('#FFFFFF', .05)
    R = random.Random(3)
    for i in range(26):
        bx = R.uniform(0, 940); sp = R.uniform(40, 90); r = R.uniform(4, 12)
        by = 1250 - ((t * sp + R.uniform(0, 900)) % 900)
        g.circle(bx + 10 * math.sin(t * 2 + i), by, r); g.stroke('#FFFFFF', 2.5, .5)
    if floor:
        g.ctx.move_to(-200, 1180)
        for x in range(-200, 1300, 60):
            g.ctx.line_to(x, 1160 + 18 * math.sin(x * .01))
        g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path()
        g.paint(g.vgrad(1150, 1600, [(0, '#F4D9A0'), (1, '#D9B06A')]))
        for k, x in enumerate((80, 200, 760, 880)):
            seaweed(g, x, 1170, t + k, 200 + 40 * (k % 2))


def seaweed(g, x, y, t, h=220, col='#2FB37A'):
    g.ctx.move_to(x, y)
    for k in range(1, 9):
        g.ctx.line_to(x + math.sin(t * 1.4 + k * .8) * 18, y - k * h / 8)
    g.stroke(col, 16, .9)


def surface(g, t, y=900):
    g.ctx.rectangle(-200, -200, 1480, y + 200)
    g.paint(g.vgrad(0, y, [(0, '#8FD8FF'), (1, '#D6F2FF')]))
    g.sun(800, 620, 50, t)
    g.cloud(250 + 20 * math.sin(t * .3), 640, .9, '#FFFFFF')
    g.ctx.move_to(-200, y)
    for x in range(-200, 1300, 30):
        g.ctx.line_to(x, y + math.sin(x * .03 + t * 2) * 10)
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path()
    g.paint(g.vgrad(y, 1500, [(0, '#3FA9E8'), (1, '#1B5FA8')]))


def whale(g, x, y, s, t, mouth=0.0, flip=False, a=1.0):
    """Blue whale facing left, side view. (x, y) = body centre; body length 1000*s."""
    with g.at(x, y, s, alpha=a, sx=-s if flip else s, sy=s):
        fl = math.sin(t * 2) * .25
        with g.at(430, 0, 1, rot=fl):
            g.poly([(0, -8), (90, -95), (140, -80), (60, 0), (140, 80), (90, 95), (0, 8)])
            g.fill('#355C96')
        g.ctx.move_to(-500, -10)
        g.ctx.curve_to(-460, -90, -320, -112, -120, -112)
        g.ctx.curve_to(120, -112, 300, -60, 440, -12)
        g.ctx.line_to(440, 12)
        g.ctx.curve_to(300, 45, 120, 100, -100, 108)
        g.ctx.curve_to(-300, 116 + mouth * 60, -470, 70 + mouth * 50, -500, 12)
        g.ctx.close_path()
        g.paint(g.vgrad(-112, 110, [(0, WHALE_TOP), (.55, '#5B86C2'), (1, WHALE_BELLY)]))
        # mottling
        for k, (mx, my, r) in enumerate(((-150, -60, 16), (-40, -80, 12), (90, -55, 14), (200, -40, 10), (-260, -70, 10), (20, -30, 9))):
            g.ellipse(mx, my, r * 1.6, r); g.fill('#FFFFFF', .18)
        # throat pleats
        for k in range(5):
            g.ctx.move_to(-470, 26 + k * 10); g.ctx.curve_to(-380, 60 + k * 12 + mouth * 40, -260, 80 + k * 8 + mouth * 40, -120, 92 + k * 3)
        g.stroke('#8FA9CF', 4, .8)
        # mouth line
        g.ctx.move_to(-498, 4); g.ctx.curve_to(-440, 14 + mouth * 20, -380, 22 + mouth * 30, -330, 18 + mouth * 20)
        g.stroke('#24406E', 5)
        # eye with a friendly smile crease
        g.circle(-320, -8, 11); g.fill('#16243F')
        g.circle(-323, -12, 4); g.fill('#FFFFFF')
        g.ctx.new_sub_path(); g.ctx.arc(-320, -8, 20, math.pi * .15, math.pi * .85); g.stroke('#24406E', 3, .6)
        # flipper
        with g.at(-180, 70, 1, rot=.5 + math.sin(t * 2) * .12):
            g.ellipse(50, 0, 80, 20); g.fill('#4A73B0')
        # dorsal fin
        g.poly([(250, -70), (300, -98), (310, -62)]); g.fill('#355C96')


def sauropod(g, x, y, s, col='#7DBE6A', a=1.0, outline=False):
    """Long-necked dinosaur facing right, (x, y) = feet line centre."""
    with g.at(x, y, s, alpha=a):
        for lx in (-70, -30, 40, 80):
            g.rrect(lx - 16, -90, 32, 90, 12)
        g.ctx.move_to(-110, -110); g.ctx.curve_to(-200, -100, -280, -60, -330, -40)
        g.ctx.curve_to(-280, -80, -200, -150, -100, -170); g.ctx.close_path()
        g.ellipse(0, -130, 120, 65)
        g.ctx.move_to(70, -170); g.ctx.curve_to(120, -260, 150, -330, 190, -360)
        g.ctx.line_to(215, -340); g.ctx.curve_to(180, -300, 150, -220, 120, -110); g.ctx.close_path()
        g.ellipse(210, -360, 34, 18)
        if outline:
            g.stroke(col, 6, dash=[14, 10])
        else:
            g.fill(col)
            g.circle(222, -365, 4); g.fill('#1B2B1B')


def piano(g, x, y, s):
    with g.at(x, y, s):
        g.shadow(0, 0, 150, 16, .3)
        g.rrect(-140, -300, 280, 300, 18); g.paint(g.lgrad(-140, 0, 140, 0, [(0, '#7A4A2A'), (1, '#4E2C17')]))
        g.rrect(-150, -150, 300, 40, 8); g.fill('#3A2010')
        g.ctx.rectangle(-140, -112, 280, 34); g.fill('#FFFFFF')
        for k in range(14):
            g.ctx.move_to(-140 + k * 20, -112); g.ctx.line_to(-140 + k * 20, -78)
        g.stroke('#BBBBBB', 2)
        for k in (1, 2, 4, 5, 6, 8, 9, 11, 12, 13):
            g.ctx.rectangle(-140 + k * 20 - 6, -112, 12, 20); g.fill('#1B1B1B')
        g.rrect(-120, -280, 240, 110, 10); g.fill('#8A5A3A', .6)


def big_heart(g, x, y, s, t, a=1.0):
    beat = 1 + .05 * max(0, math.sin(t * 4)) ** 8
    with g.at(x, y, s * beat, alpha=a):
        g.ctx.move_to(0, 120)
        g.ctx.curve_to(-170, 10, -130, -130, 0, -60)
        g.ctx.curve_to(130, -130, 170, 10, 0, 120)
        g.paint(g.rgrad(-40, -40, 170, [(0, '#FF9AAE'), (.6, '#F25C78'), (1, '#C93356')]))
        g.ellipse(-60, -50, 22, 12); g.fill('#FFFFFF', .4)


def car(g, x, y, s, col='#FF7A59'):
    with g.at(x, y, s):
        g.shadow(0, 8, 130, 14, .3)
        g.rrect(-140, -70, 280, 60, 26); g.fill(col)
        g.ctx.move_to(-80, -68); g.ctx.curve_to(-60, -130, 60, -130, 85, -68)
        g.ctx.close_path(); g.fill(col)
        g.ctx.move_to(-62, -72); g.ctx.curve_to(-48, -112, -5, -114, -4, -72); g.ctx.close_path(); g.fill('#CFEFFF')
        g.ctx.move_to(6, -72); g.ctx.curve_to(8, -114, 50, -112, 66, -72); g.ctx.close_path(); g.fill('#CFEFFF')
        for k in (-1, 1):
            g.circle(k * 85, -8, 30); g.fill('#2B2B3A')
            g.circle(k * 85, -8, 12); g.fill('#D7DEE8')


def krill(g, x, y, s, t, a=1.0, rot=0.0):
    with g.at(x, y, s, rot=rot, alpha=a):
        for k in range(5):
            g.ctx.move_to(-20 + k * 12, 8); g.ctx.line_to(-24 + k * 12 + math.sin(t * 12 + k) * 4, 26)
        g.stroke('#FF8A80', 3)
        g.ctx.move_to(-55, 0); g.ctx.curve_to(-30, -22, 30, -20, 50, -4); g.ctx.curve_to(60, 6, 50, 14, 40, 10)
        g.ctx.curve_to(10, 16, -30, 14, -55, 0); g.ctx.close_path()
        g.paint(g.lgrad(0, -20, 0, 16, [(0, '#FFB3A7'), (1, '#FF6F61')]))
        g.circle(-42, -4, 5); g.fill('#1B1B1B')
        g.ctx.move_to(-52, -6); g.ctx.curve_to(-80, -30, -90, -20, -100, -40); g.stroke('#FF8A80', 2)


def ring_label(g, x, y, text, p, w=380):
    with g.at(x, y, out_back(p)):
        g.pill(0, 0, w, 86, '#FFD93D', text, NAVY, 44)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: whale glides past a dinosaur outline, Pip in a bubble
    ocean(g, I.t)
    p = I.at('dinosaur', .6)
    sauropod(g, 700, 1150, .75, '#FFFFFF', .55 + .45 * p, outline=True)
    whale(g, 510 - 15 * math.sin(I.t * .5), 860, .74, I.t)
    with g.at(185, 640, 1):
        mascots.draw(g, 'pip', 0, 0, 230, I.t, 'wave')
        g.circle(0, -10, 150); g.fill('#FFFFFF', .15)
        g.circle(0, -10, 150); g.stroke('#FFFFFF', 6, .8)
        g.ellipse(-60, -90, 30, 16); g.fill('#FFFFFF', .5)


def s1(g, u, I):          # Pip on a little boat, whale below with a spout
    surface(g, I.t, 930)
    whale(g, 500, 1080, .72, I.t, a=.85)
    sp = prog(u, .6, 1.6)
    if sp > 0:
        for k in range(10):
            ang = -math.pi / 2 + (k - 4.5) * .12
            r = 220 * ease_out(sp)
            g.droplet(300 + math.cos(ang) * r * .5, 920 + math.sin(ang) * r, 12, '#BFE9FF', clamp(1.6 - sp))
    bob = math.sin(I.t * 2) * 8
    g.ctx.move_to(560, 900 + bob); g.ctx.line_to(820, 900 + bob); g.ctx.line_to(780, 950 + bob); g.ctx.line_to(600, 950 + bob); g.ctx.close_path()
    g.fill('#FF7A59')
    mascots.draw(g, 'pip', 690, 800 + bob, 240, I.t, 'wave')
    with g.at(CX, 620, out_back(I.at('blue', .5))):
        g.pill(0, 0, 400, 86, '#FFFFFF', 'BLUE WHALE', NAVY, 44)


def s2(g, u, I):          # longer than a basketball court (top view)
    ocean(g, I.t, ('#7FD3F5', '#2E7FC4'), floor=False)
    cx0, cy0, w, h = 190, 600, 600, 300
    g.rrect(cx0, cy0, w, h, 10); g.paint(g.vgrad(cy0, cy0 + h, [(0, '#F2B66B'), (1, '#D9913F')]))
    g.rrect(cx0, cy0, w, h, 10); g.stroke('#FFFFFF', 6)
    g.ctx.move_to(cx0 + w / 2, cy0); g.ctx.line_to(cx0 + w / 2, cy0 + h); g.stroke('#FFFFFF', 6)
    g.circle(cx0 + w / 2, cy0 + h / 2, 55); g.stroke('#FFFFFF', 6)
    g.ctx.new_sub_path(); g.ctx.arc(cx0, cy0 + h / 2, 130, -math.pi / 2, math.pi / 2); g.stroke('#FFFFFF', 6)
    g.ctx.new_sub_path(); g.ctx.arc(cx0 + w, cy0 + h / 2, 130, math.pi / 2, math.pi * 1.5); g.stroke('#FFFFFF', 6)
    p = I.at('longer', 1.2)
    whale(g, lerp(1500, 480, ease(p)), 1060, .72, I.t)
    for k, xx in enumerate((cx0, cx0 + w)):
        g.ctx.move_to(xx, 960); g.ctx.line_to(xx, 1170); g.stroke('#FFFFFF', 4, .7, dash=[10, 10])
    ring_label(g, 480, 1210 - 40, 'LONGER!', I.at('court', .5), 300)


def s3(g, u, I):          # bigger than any known dinosaur
    ocean(g, I.t, ('#A9E2FF', '#4F9FDA'))
    p = I.at('bigger', .8)
    sauropod(g, 260, 1150, .85, '#8CCB77')
    whale(g, lerp(1300, 560, ease(p)), 860, .68, I.t)
    with g.at(270, 700, out_back(I.at('dinosaur', .5))):
        g.pill(0, 0, 230, 70, '#FFFFFF', 'DINOSAUR', NAVY, 32)
    with g.at(650, 700, out_back(I.at('known', .5))):
        g.pill(0, 0, 260, 70, '#FFD93D', 'BIGGER!', NAVY, 36)


def s4(g, u, I):          # heart weighs about as much as a piano (balance)
    ocean(g, I.t, ('#C9F0FF', '#6FC1EC'))
    tilt = math.sin(I.t * 1.5) * .03
    g.poly([(CX - 50, 1150), (CX + 50, 1150), (CX, 1000)]); g.fill('#5B6B82')
    with g.at(CX, 1000, 1, rot=tilt):
        g.rrect(-330, -14, 660, 28, 14); g.fill('#7D8CA3')
        for side in (-1, 1):
            g.ctx.move_to(side * 290, 0); g.ctx.line_to(side * 290 - 80, 90); g.ctx.move_to(side * 290, 0); g.ctx.line_to(side * 290 + 80, 90)
            g.stroke('#7D8CA3', 5)
            g.rrect(side * 290 - 120, 90, 240, 22, 11); g.fill('#5B6B82')
    with g.at(CX, 1000, 1, rot=tilt):
        big_heart(g, -290, -10, .75, I.t)
        pp = I.at('piano', .5)
        with g.at(290, 90, out_back(pp)):
            piano(g, 0, 0, .7)
    ring_label(g, CX, 640, 'ABOUT THE SAME', I.at('weighs', .5), 470)


def s5(g, u, I):          # newborn calf longer than a car
    surface(g, I.t, 760)
    whale(g, 520, 980, .55, I.t * 1.2)
    p = I.at('car', .6)
    with g.at(520, 1150, 1, alpha=p):
        car(g, 0, 0, .95)
    g.ctx.move_to(245, 1090); g.ctx.line_to(800, 1090); g.stroke('#FFFFFF', 5, .8, dash=[14, 10])
    for xx in (245, 800):
        g.ctx.move_to(xx, 1070); g.ctx.line_to(xx, 1110); g.stroke('#FFFFFF', 5, .8)
    with g.at(780, 820, out_back(I.at('newborn', .5))):
        g.pill(0, 0, 220, 70, '#FFD93D', 'BABY', NAVY, 36)


def s6(g, u, I):          # tiny krill swarm with one in a magnifier
    ocean(g, I.t, ('#78C6EE', '#25609E'), floor=False)
    R = random.Random(8)
    for i in range(40):
        x = (R.uniform(0, 1000) + I.t * R.uniform(20, 50)) % 1000 - 20
        y = R.uniform(560, 1180)
        krill(g, x, y + 8 * math.sin(I.t * 3 + i), .45, I.t + i, .8)
    p = I.at('tiny', .6)
    with g.at(CX, 860, out_back(p)):
        g.circle(0, 0, 210); g.fill('#E9F8FF')
        krill(g, 0, 0, 2.4, I.t)
        g.circle(0, 0, 210); g.stroke(NAVY, 16)
        g.ctx.move_to(150, 150); g.ctx.line_to(250, 250); g.stroke(NAVY, 30)
    ring_label(g, CX, 1150, 'KRILL', I.at('krill', .5), 260)


def s7(g, u, I):          # gulping six tons
    ocean(g, I.t, ('#78C6EE', '#25609E'))
    gul = ease(prog(I.t, I.word('gulp'), I.word('gulp') + .8))
    R = random.Random(2)
    for i in range(30):
        x0 = R.uniform(30, 300); y0 = R.uniform(640, 1080)
        k = gul * R.uniform(.8, 1.2)
        krill(g, lerp(x0, 360, clamp(k)), lerp(y0, 870, clamp(k)), .4 * (1 - .7 * clamp(k)), I.t + i, 1 - clamp(k - .7) * 3)
    whale(g, 620, 860, .55, I.t, mouth=math.sin(clamp(gul) * math.pi) * .9)
    pc = prog(I.t, I.word('six') - .1, I.word('day') + .2)
    with g.at(CX, 650, out_back(I.at('six', .4))):
        g.pill(0, 0, 420, 110, '#FFD93D', None)
        g.counter(-40, 26, 0, 6, pc, '{:.0f}', 76, NAVY)
        g.text(70, 26, 'TONS', 54, NAVY)


def s8(g, u, I):          # loud calls ring out
    ocean(g, I.t, ('#5EC4F0', '#1B5FA8'))
    whale(g, 545, 900, .7, I.t)
    p = I.at('loudest', .5)
    for k in range(5):
        ph = (I.t * .7 + k / 5) % 1
        r = 60 + ph * 300
        g.ctx.new_sub_path(); g.ctx.arc(190, 900, r, math.pi * .62, math.pi * 1.38)
        g.stroke('#FFE680', 10, p * (1 - ph))
    for k in range(3):
        note_y = 760 + k * 120 + 20 * math.sin(I.t * 3 + k)
        g.text(130 + k * 40, note_y, '~', 90, '#FFFFFF', a=p * .8)


def s9(g, u, I):          # heard a thousand miles away
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1500, [(0, '#8ED9FF'), (1, '#2E7FC4')]))
    for k in range(9):
        g.ctx.move_to(-200, 600 + k * 70)
        for x in range(-200, 1300, 40):
            g.ctx.line_to(x, 600 + k * 70 + math.sin(x * .02 + I.t + k) * 8)
        g.stroke('#FFFFFF', 3, .18)
    whale(g, 220, 1000, .3, I.t)
    whale(g, 780, 760, .3, I.t + 1, flip=True)
    p = prog(I.t, I.word('hear') - .1, I.word('away') + .4)
    g.ctx.move_to(290, 960); g.ctx.curve_to(400, 700, 600, 680, 710, 760)
    g.stroke('#FFFFFF', 6, .9, dash=[16, 14])
    tt = ease(p)
    bx = (1 - tt) ** 3 * 290 + 3 * (1 - tt) ** 2 * tt * 400 + 3 * (1 - tt) * tt ** 2 * 600 + tt ** 3 * 710
    by = (1 - tt) ** 3 * 960 + 3 * (1 - tt) ** 2 * tt * 700 + 3 * (1 - tt) * tt ** 2 * 680 + tt ** 3 * 760
    g.glow(bx, by, 60, '#FFE680', .9)
    g.circle(bx, by, 14); g.fill('#FFFFFF')
    with g.at(CX, 1130, out_back(I.at('thousand', .5))):
        g.pill(0, -20, 520, 100, '#FFD93D', None)
        g.counter(0, 0, 0, 1000, prog(I.t, I.word('thousand'), I.word('thousand') + 1.2), '{:,.0f} MILES', 58, NAVY)


def s10(g, u, I):         # swimming right now, Pip waves alongside
    ocean(g, I.t, ('#8ED9FF', '#2F86CC'))
    whale(g, lerp(560, 490, ease(prog(u, 0, 3))), 900, .7, I.t)
    with g.at(780, 650, 1):
        mascots.draw(g, 'pip', 0, 0, 200, I.t, 'wave')
        g.circle(0, -8, 130); g.fill('#FFFFFF', .15)
        g.circle(0, -8, 130); g.stroke('#FFFFFF', 6, .8)
    for k in range(6):
        g.sparkle(150 + k * 140, 600 + 40 * math.sin(I.t * 2 + k), 12, '#FFFFFF', .7)


def elephant(g, x, y, s):
    with g.at(x, y, s):
        g.ellipse(0, 0, 90, 60); g.fill('#9AA6B8')
        for lx in (-55, -20, 25, 60):
            g.rrect(lx - 14, 30, 28, 60, 10); g.fill('#8793A6')
        g.circle(-90, -30, 48); g.fill('#9AA6B8')
        g.ellipse(-70, -30, 34, 44); g.fill('#B5BFCE')
        g.ctx.move_to(-125, -20); g.ctx.curve_to(-150, 20, -140, 60, -120, 70); g.stroke('#9AA6B8', 22)
        g.circle(-105, -42, 6); g.fill('#1B1B2F')


def s11(g, u, I):         # question: the biggest animal you've seen
    ocean(g, I.t, ('#A9E2FF', '#4F9FDA'))
    mascots.draw(g, 'pip', 300, 980, 380, I.t, 'think')
    items = ((560, 640, 'elephant'), (760, 820, 'whale'), (580, 1000, 'q'))
    for k, (x, y, kind) in enumerate(items):
        with g.at(x + 60, y + 10 * math.sin(I.t * 2 + k), out_back(prog(u, .3 + k * .35, .8 + k * .35))):
            g.circle(0, 0, 100); g.fill('#FFFFFF')
            if kind == 'elephant':
                elephant(g, 10, 0, .7)
            elif kind == 'whale':
                whale(g, 0, 0, .16, I.t)
            else:
                g.qmark(0, 0, 130, NAVY)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
