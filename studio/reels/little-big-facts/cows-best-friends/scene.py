"""Little Big Facts #7: cows can have best friends. Sunny farm scenes. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp

CX = 490
NAVY = '#0B2A55'
INK = '#2A2A33'
MUZZLE = '#FFB8C6'


# ------------------------------------------------------------------ settings
def farm(g, t, top='#8FD3FF', bot='#E3F6FF', ground=1060, barn=True, barn_x=760, fence=True, sunset=False):
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, ground, [(0, top), (1, bot)]))
    if not sunset:
        for k in range(3):
            g.cloud((150 + k * 330 + t * 14) % 1200 - 100, 600 + (k % 2) * 70, .8, '#FFFFFF', .9)
    g.ctx.move_to(-200, ground)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ground - 80 - 50 * math.sin(x * .005 + 1))
    g.ctx.line_to(1300, 2200); g.ctx.line_to(-200, 2200); g.ctx.close_path(); g.fill('#8FD47A' if not sunset else '#D9B36A')
    if barn:
        bx, by = barn_x, ground - 40
        g.rrect(bx - 110, by - 170, 220, 170, 8); g.paint(g.vgrad(by - 170, by, [(0, '#F05A4A'), (1, '#C9362A')]))
        g.poly([(bx - 130, by - 165), (bx, by - 260), (bx + 130, by - 165)]); g.fill('#8A3A30')
        g.rrect(bx - 45, by - 110, 90, 110, 6); g.fill('#FFFFFF')
        g.rrect(bx - 37, by - 102, 74, 102, 4); g.fill('#B5352A')
        g.ctx.move_to(bx - 37, by - 102); g.ctx.line_to(bx + 37, by); g.ctx.move_to(bx + 37, by - 102); g.ctx.line_to(bx - 37, by)
        g.stroke('#FFFFFF', 6)
        g.circle(bx, by - 200, 20); g.fill('#FFFFFF')
    g.ctx.rectangle(-200, ground, 1480, 1200); g.paint(g.vgrad(ground, 1600, [(0, '#7CC96B' if not sunset else '#C9A45A'), (1, '#5DAE52' if not sunset else '#A9873F')]))
    R = random.Random(5)
    for i in range(30):
        x, y = R.uniform(0, 960), R.uniform(ground + 20, 1500)
        g.ctx.move_to(x, y); g.ctx.line_to(x - 6, y - 16); g.ctx.move_to(x, y); g.ctx.line_to(x + 6, y - 16)
        g.stroke('#4E9A45', 3, .7)
    for i in range(10):
        x, y = R.uniform(40, 940), R.uniform(ground + 40, 1450)
        for k in range(5):
            ang = k * math.tau / 5
            g.circle(x + math.cos(ang) * 7, y + math.sin(ang) * 7, 5)
        g.fill(R.choice(('#FFFFFF', '#FFE066', '#FF9AB2')))
        g.circle(x, y, 4); g.fill('#FFD93D')
    if fence:
        for k in range(-1, 12):
            g.rrect(k * 100, ground - 90, 18, 110, 5); g.fill('#E8C9A0')
        for yy in (ground - 70, ground - 30):
            g.rrect(-200, yy, 1480, 14, 6); g.fill('#D9B386')


def cow(g, x, y, s, t, d=1, coat='holstein', mood='happy', chew=True, graze=0.0, lie=False, worried=0.0):
    """Friendly cow, side view facing d. (x, y) = feet line centre."""
    base, patch = ('#FFFFFF', INK) if coat == 'holstein' else ('#C98A52', '#8A5A30')
    with g.at(x, y, s, sx=s * d, sy=s):
        g.shadow(0, 4, 170, 18, .25)
        if not lie:
            for lx in (-110, -70, 70, 110):
                g.rrect(lx - 16, -120, 32, 120, 12); g.fill(base)
                g.rrect(lx - 16, -20, 32, 20, 8); g.fill('#4A3A30')
        body_y = 95 if lie else 0
        # tail
        sw = math.sin(t * 2.4) * .2
        g.ctx.move_to(-150, -200 + body_y); g.ctx.curve_to(-190, -170 + body_y, -185 + sw * 40, -110 + body_y, -180 + sw * 60, -80 + body_y)
        g.stroke(base if coat != 'holstein' else '#DDDDDD', 10)
        g.ellipse(-180 + sw * 60, -70 + body_y, 12, 20); g.fill(patch)
        # body
        g.rrect(-160, -250 + body_y, 320, 150, 70)
        g.paint(g.lgrad(0, -250 + body_y, 0, -100 + body_y, [(0, base), (1, '#E9E4DC' if coat == 'holstein' else '#B07642')]))
        g.ctx.save(); g.rrect(-160, -250 + body_y, 320, 150, 70); g.ctx.clip()
        for (px, py, rx, ry) in ((-90, -210, 55, 40), (30, -150, 60, 38), (110, -230, 40, 30), (-30, -260, 35, 25)):
            g.ellipse(px, py + body_y, rx, ry); g.fill(patch, .95 if coat == 'holstein' else .45)
        g.ctx.restore()
        if not lie and coat == 'holstein':
            g.ellipse(-60, -100, 30, 16); g.fill(MUZZLE)
        # head
        hy = -250 + body_y + graze * 160
        with g.at(160, hy, 1, rot=graze * .9):
            g.ellipse(-20, -10, 30, 14); g.fill(base)                 # ear
            g.ellipse(46, -40, 30, 13); g.fill(patch if coat == 'holstein' else '#A86A38')
            g.rrect(-10, -40, 110, 110, 50); g.fill(base)
            g.ellipse(30, -10, 26, 24); g.fill(patch, .9 if coat == 'holstein' else .4)
            g.rrect(40, 30, 84, 56, 26); g.fill(MUZZLE)
            g.circle(100, 50, 6); g.fill('#C26A7E')
            if mood == 'calm':
                g.ctx.new_sub_path(); g.ctx.arc(54, 6, 11, math.pi * 1.1, math.pi * 1.9); g.stroke(INK, 5)
            else:
                bl = 1.0 if (t % 3.4) > .12 else .1
                g.ellipse(56, 4, 11, 13 * bl); g.fill(INK)
                g.circle(59, 0, 4 * bl); g.fill('#FFFFFF')
                if worried:
                    g.ctx.move_to(40, -18); g.ctx.line_to(66, -10); g.stroke(INK, 4, worried)
            m = math.sin(t * 6) * 3 if chew else 0
            g.ctx.new_sub_path(); g.ctx.arc(88, 72 + m * .3, 12, .2 * math.pi, .8 * math.pi); g.stroke('#8A3A4A', 4)
            g.ellipse(36, 30, 12, 8); g.fill('#FF9AB2', .6)
            g.poly([(10, -36), (0, -60), (24, -42)]); g.fill('#E8DCC0')


def heart(g, x, y, s, col='#FF6F91', a=1.0):
    g.ctx.move_to(x, y + 22 * s)
    g.ctx.curve_to(x - 40 * s, y - 6 * s, x - 22 * s, y - 38 * s, x, y - 18 * s)
    g.ctx.curve_to(x + 22 * s, y - 38 * s, x + 40 * s, y - 6 * s, x, y + 22 * s)
    g.fill(col, a)


def label(g, x, y, text, p, w=340, col='#FFD93D', size=40):
    if p <= 0:
        return
    with g.at(x, y, out_back(p)):
        g.pill(0, 0, w, 80, col, text, NAVY, size)


def ecg(g, x, y, w, h, t, rate, col, a=1.0):
    g.rrect(x, y, w, h, 24); g.fill('#0E2A3F', a)
    g.ctx.save(); g.rrect(x, y, w, h, 24); g.ctx.clip()
    mid = y + h * .6
    g.ctx.move_to(x, mid)
    for i in range(0, int(w) + 4, 4):
        ph = ((i / w) * 3 - t * rate) % 1
        v = 0
        if .40 < ph < .44:
            v = -h * .45 * math.sin((ph - .4) / .04 * math.pi)
        elif .44 < ph < .47:
            v = h * .15 * math.sin((ph - .44) / .03 * math.pi)
        g.ctx.line_to(x + i, mid + v)
    g.stroke(col, 6, a)
    g.ctx.restore()


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: two buddies nuzzle, heart above, Pip on the fence
    farm(g, I.t, barn_x=330)
    cow(g, 600, 1110, .8, I.t + .7, 1, 'jersey')
    cow(g, 520, 1180, .92, I.t, 1)
    p = I.at('friends', .6)
    heart(g, 790, 780 - 8 * math.sin(I.t * 2), 2.0 + .5 * out_back(p))
    mascots.draw(g, 'pip', 165, 930, 250, I.t, 'wave')


def s1(g, u, I):          # Pip waves at the farm gate
    farm(g, I.t, barn_x=700)
    mascots.draw(g, 'pip', 360, 930, 460 * out_back(prog(u, 0, .6)), I.t, 'wave')
    for k in range(4):
        ph = (I.t * .5 + k / 4) % 1
        g.circle(820 + 20 * math.sin(k), 760 - ph * 120, 10 + 4 * k); g.fill('#FFFFFF', .7 * (1 - ph))


def s2(g, u, I):          # a herd grazing across the field
    farm(g, I.t, ground=980, barn=False, fence=False)
    spots = ((180, 1020, .5, 1, 'holstein'), (470, 1000, .45, -1, 'jersey'), (760, 1030, .5, -1, 'holstein'),
             (300, 1170, .6, 1, 'jersey'), (640, 1180, .6, 1, 'holstein'))
    for k, (x, y, sc, d, coat) in enumerate(spots):
        cow(g, x + 10 * math.sin(I.t * .5 + k), y, sc, I.t + k, d, coat, graze=.5 + .5 * math.sin(I.t * .8 + k))
    label(g, CX, 640, 'A HERD', I.at('herds', .5), 260)


def s3(g, u, I):          # two buddies stay close; others farther away
    farm(g, I.t, top='#B5E3FF', barn=False)
    cow(g, 160, 1020, .45, I.t, 1, 'jersey', graze=.6)
    cow(g, 820, 1010, .45, I.t + 1, -1, graze=.6)
    cow(g, 400, 1160, .75, I.t, 1)
    cow(g, 600, 1170, .75, I.t + .5, -1, 'jersey')
    p = I.at('buddy', .6)
    g.ellipse(500, 1040, 320 * out_back(p), 190 * out_back(p)); g.stroke('#FFD93D', 10, p, dash=[22, 14])
    label(g, 500, 760, 'BUDDIES', p, 280)


def clipboard(g, x, y, s, t, ticks=1.0):
    with g.at(x, y, s):
        g.card(-170, -220, 340, 440, '#FFFFFF', 30)
        g.rrect(-60, -240, 120, 50, 16); g.fill('#7D8CA3')
        for k in range(4):
            yy = -120 + k * 90
            g.rrect(-120, yy - 22, 44, 44, 10); g.stroke('#5E95D0', 5)
            if ticks * 4 > k:
                g.check(-98, yy, .7, '#3DBB6E')
            g.rrect(-50, yy - 8, 170 - (k % 2) * 40, 16, 8); g.fill('#D7DEE8')


def s4(g, u, I):          # a scientist in England studies cows: clipboard and a cow
    farm(g, I.t, top='#CFEFFF', barn_x=800)
    clipboard(g, 300, 860, .95, I.t, prog(I.t, I.word('studied'), I.word('buddies') + .4))
    cow(g, 690, 1150, .7, I.t, -1)
    label(g, 300, 600, 'COW STUDY', I.at('scientist', .5), 320)


def clock(g, x, y, r, p):
    g.circle(x, y, r); g.fill('#FFFFFF')
    g.circle(x, y, r); g.stroke(NAVY, 10)
    g.ctx.move_to(x, y); g.ctx.arc(x, y, r - 16, -math.pi / 2, -math.pi / 2 + p * math.pi)
    g.ctx.close_path(); g.fill('#FFD93D', .8)
    for k in range(12):
        ang = k * math.tau / 12
        g.circle(x + math.cos(ang) * (r - 24), y + math.sin(ang) * (r - 24), 5); g.fill(NAVY)
    ang = -math.pi / 2 + p * math.pi
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.cos(ang) * (r - 34), y + math.sin(ang) * (r - 34)); g.stroke('#F0475E', 9)
    g.circle(x, y, 10); g.fill(NAVY)


def s5(g, u, I):          # half an hour away from the herd: a little pen and a clock
    farm(g, I.t, barn=False, fence=False)
    for k in range(3):
        cow(g, 640 + k * 110, 1000, .3, I.t + k, -1, 'jersey' if k % 2 else 'holstein', graze=.6)
    g.rrect(110, 900, 420, 20, 6); g.rrect(110, 1060, 420, 20, 6); g.fill('#E8C9A0')
    for k in range(5):
        g.rrect(110 + k * 100, 880, 18, 220, 5); g.fill('#D9B386')
    cow(g, 320, 1150, .6, I.t, 1)
    p = prog(I.t, I.word('half'), I.word('herd') + .3)
    with g.at(730, 700, out_back(I.at('half', .4))):
        clock(g, 0, 0, 120, p)
    label(g, 730, 860, '30 MINUTES', I.at('hour', .4), 300, '#FFFFFF', 36)


def s6(g, u, I):          # buddy or not: two pens side by side
    farm(g, I.t, top='#E3F6FF', barn=False, fence=False)
    for k, (x, word, coat2) in enumerate(((270, 'best', 'jersey'), (710, 'another', 'holstein'))):
        p = I.at(word, .5)
        with g.at(x, 880, lerp(.85, 1, out_back(p)), alpha=.35 + .65 * p):
            g.card(-200, -280, 400, 520, '#FFFFFF', 40)
            cow(g, -60, 140, .42, I.t, 1)
            cow(g, 80, 160, .42, I.t + .5, -1, coat2)
            if k == 0:
                heart(g, 10, -120, 1.6)
                g.pill(0, -220, 250, 64, '#FFD93D', 'BUDDY', NAVY, 32)
            else:
                g.qmark(10, -120, 100, NAVY)
                g.pill(0, -220, 250, 64, '#E6ECF5', 'OTHER COW', NAVY, 28)


def s7(g, u, I):          # heart beat slower with a buddy: two monitors
    farm(g, I.t, top='#CFEFFF', barn=False)
    p = I.at('slower', .5)
    ecg(g, 130, 600, 720, 190, I.t, .9, '#7FE0C2')
    heart(g, 180, 650, .9, '#FF6F91')
    g.text(800, 650, 'BUDDY', 34, '#7FE0C2', align='r')
    ecg(g, 130, 830, 720, 190, I.t, 1.6, '#FF9AAE', .9)
    g.text(800, 880, 'NO BUDDY', 34, '#FF9AAE', align='r')
    cow(g, 330, 1170, .5, I.t, 1, mood='calm')
    cow(g, 470, 1180, .5, I.t + .3, -1, 'jersey', mood='calm')
    label(g, 720, 1110, 'SLOWER', p, 260)


def s8(g, u, I):          # less worried: worry cloud fades, calm face
    farm(g, I.t, top='#FFF0C9', bot='#FFFBEA', barn=False)
    p = I.at('less', .8)
    with g.at(CX + 70, 1180, 1.3):
        cow(g, 0, 0, 1, I.t, -1, mood='calm' if p > .5 else 'happy', worried=1 - p)
    with g.at(270, 690, 1 - .4 * p, alpha=1 - p):
        g.cloud(0, 0, 1.6, '#9AA6B8')
        for k in range(3):
            g.ctx.move_to(-50 + k * 50, 70); g.ctx.line_to(-60 + k * 50, 110); g.stroke('#7FB3FF', 6)
    for k in range(5):
        ang = k * math.tau / 5 + I.t
        g.sparkle(CX + math.cos(ang) * 330, 760 + math.sin(ang) * 120, 12, '#FFE680', p)


def tree(g, x, y, s, t):
    with g.at(x, y, s):
        g.rrect(-24, -220, 48, 220, 14); g.fill('#8A5A3C')
        for (dx, dy, r) in ((-80, -260, 90), (60, -280, 100), (0, -360, 110), (-20, -240, 80)):
            g.circle(dx + 4 * math.sin(t + dx), dy, r)
        g.fill('#3FA34D')


def s9(g, u, I):          # resting together under a tree at golden hour
    farm(g, I.t, top='#FFB37A', bot='#FFE6B8', barn=False, fence=False, sunset=True)
    g.sun(780, 760, 60, I.t, '#FFE066')
    tree(g, 230, 1080, 1.1, I.t)
    cow(g, 420, 1180, .6, I.t, 1, mood='calm', lie=True)
    cow(g, 640, 1190, .6, I.t + .5, -1, 'jersey', mood='calm', lie=True)
    p = I.at('calm', .6)
    for k in range(4):
        ph = (I.t * .4 + k / 4) % 1
        heart(g, 470 + k * 50, 960 - ph * 160, 1.0, '#FF6F91', p * math.sin(ph * math.pi))
    label(g, 650, 640, 'SAFE AND CALM', I.at('safe', .5), 400)


def s10(g, u, I):         # just like you: Pip and a cow buddy
    farm(g, I.t, barn_x=820)
    cow(g, 600, 1160, .85, I.t, -1)
    mascots.draw(g, 'pip', 260, 930, 330, I.t, 'wave')
    p = I.at('you', .5)
    for k in range(6):
        ang = k * math.tau / 6 + I.t * .6
        heart(g, 430 + math.cos(ang) * 260, 760 + math.sin(ang) * 90, 1.1, '#FF6F91', .3 + .7 * p)


def ball(g, x, y, s):
    with g.at(x, y, s):
        g.circle(0, 0, 46); g.fill('#FF6F59')
        g.ctx.new_sub_path(); g.ctx.arc(0, 0, 46, -.6, .6); g.stroke('#FFFFFF', 8)
        g.ctx.new_sub_path(); g.ctx.arc(0, 0, 46, math.pi - .6, math.pi + .6); g.stroke('#FFFFFF', 8)


def book(g, x, y, s):
    with g.at(x, y, s):
        g.poly([(-60, -30), (0, -10), (0, 40), (-60, 20)]); g.fill('#5E95D0')
        g.poly([(60, -30), (0, -10), (0, 40), (60, 20)]); g.fill('#7FB8F0')
        g.poly([(-52, -26), (-4, -10), (-4, 30), (-52, 14)]); g.fill('#FFFFFF')
        g.poly([(52, -26), (4, -10), (4, 30), (52, 14)]); g.fill('#FFFFFF')


def s11(g, u, I):         # question: favourite thing to do with your best friend?
    farm(g, I.t, top='#B5E3FF', barn=False)
    mascots.draw(g, 'pip', 290, 960, 380, I.t, 'think')
    for k, (x, y, fn) in enumerate(((600, 650, ball), (790, 830, book), (600, 1010, None))):
        with g.at(x + 40, y + 10 * math.sin(I.t * 2 + k), out_back(prog(u, .3 + k * .35, .8 + k * .35))):
            g.circle(0, 0, 100); g.fill('#FFFFFF')
            if fn:
                fn(g, 0, 0, 1.1)
            else:
                g.qmark(0, 0, 130, NAVY)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
