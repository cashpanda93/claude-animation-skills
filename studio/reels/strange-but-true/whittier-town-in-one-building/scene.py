"""Strange But True #10: The town that lives in one building (Whittier, Alaska). Visual zone y 520-1180, centre x 490.
Residents appear only as faceless silhouettes."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
GREEN = '#39FF88'
LILAC = '#B48CFF'
PLATE = '#2A1352'
SNOW = '#EEF2FA'
MTN, MTN_D = '#4A4470', '#2A2448'
SEA, SEA_D = '#2A4A7A', '#122440'
TOWER, TOWER_D = '#D8D4E4', '#A8A2C0'
WARM = '#FFD27A'
OLIVE = '#6A7A3A'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


# ------------------------------------------------------------------ helpers
def sky(g, x=60, y=560, w=860, h=620, r=36, dusk=True):
    stops = [(0, '#2A1A5A'), (.6, '#5A3A7A'), (1, '#8A5A8A')] if dusk else [(0, '#0E0828'), (1, '#2A1A4A')]
    g.rrect(x, y, w, h, r); g.paint(g.vgrad(y, y + h, stops))
    R = random.Random(4)
    for k in range(20):
        g.circle(x + R.uniform(20, w - 20), y + R.uniform(15, h * .35), R.uniform(1.4, 3)); g.fill('#FFFFFF', R.uniform(.3, .8))


def mountains(g, base=980, x0=60, x1=920):
    pts = [(x0, base), (x0, 760), (150, 650), (250, 740), (360, 600), (470, 720), (560, 640), (680, 700), (790, 610), (x1, 720), (x1, base)]
    g.poly(pts); g.paint(g.vgrad(600, base, [(0, MTN), (1, MTN_D)]))
    for (px, py), (lx, ly), (rx, ry) in (((150, 650), (110, 700), (190, 690)), ((360, 600), (310, 670), (410, 660)),
                                         ((560, 640), (520, 690), (600, 680)), ((790, 610), (740, 670), (840, 665))):
        g.poly([(px, py), (rx, ry), (px + 10, py + 30), (lx, ly)]); g.fill(SNOW, .9)


def water(g, y=1060, x0=60, x1=920, bottom=1180, t=0.0):
    g.rrect(x0, y, x1 - x0, bottom - y, 0); g.paint(g.vgrad(y, bottom, [(0, SEA), (1, SEA_D)]))
    for k in range(4):
        yy = y + 20 + k * 28
        g.ctx.move_to(x0 + 40 + (k * 70 + t * 20) % 120, yy); g.ctx.line_to(x0 + 140 + (k * 70 + t * 20) % 120, yy)
        g.stroke('#FFFFFF', 3, .15)


def snowfield(g, y, x0=60, x1=920, bottom=1180):
    g.ctx.move_to(x0, y + 10); g.ctx.curve_to(x0 + 250, y - 20, x1 - 300, y + 20, x1, y - 5)
    g.ctx.line_to(x1, bottom); g.ctx.line_to(x0, bottom); g.ctx.close_path()
    g.paint(g.vgrad(y - 20, bottom, [(0, SNOW), (1, '#B8C0D8')]))


def tower(g, x, base, w=220, floors=14, fh=30, lit=1.0, t=0.0, seed=2, col=TOWER, show=14):
    """A tall pale slab with rows of windows; show = floors drawn so far."""
    top = base - floors * fh - 20
    g.shadow(x, base + 6, w * .6, 14, .3)
    g.rrect(x - w / 2, base - show * fh - 20, w, show * fh + 20, 6)
    g.paint(g.lgrad(x - w / 2, 0, x + w / 2, 0, [(0, shade(col, .1)), (1, shade(col, -.15))]))
    R = random.Random(seed)
    cols = int(w // 34)
    for f in range(show):
        y = base - (f + 1) * fh - 6
        for c in range(cols):
            wx = x - w / 2 + 12 + c * (w - 24) / cols
            on = R.random() < .7
            flick = .85 + .15 * math.sin(t * 2 + f * 3 + c)
            g.rrect(wx + 3, y + 4, (w - 24) / cols - 8, fh - 12, 3)
            g.fill(WARM if on else '#5A5A7A', (lit * flick if on else .9))
    g.rrect(x - w / 2 - 6, base - show * fh - 26, w + 12, 12, 4); g.fill(shade(col, -.25))
    return top


def silhouette(g, x, y, h, col='#1E1030', a=1.0):
    """Faceless rounded figure, feet at (x, y)."""
    s = h / 600
    with g.at(x, y, S(s), alpha=a):
        for side in (-1, 1):
            g.rrect(side * 36 - 26, -270, 52, 270, 26); g.fill(col)
        g.rrect(-95, -470, 190, 240, 70); g.fill(col)
        for side in (-1, 1):
            with g.at(side * 92, -440, 1, rot=side * .2):
                g.rrect(-22, 0, 44, 200, 22); g.fill(col)
        g.circle(0, -560, 74); g.fill(col)


def pill(g, x, y, w, text, p, size=34, col=PLATE, tcol=GREEN, h=70):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, h, col, text, tcol, size)


def room(g, x, y, w, h, label, icon, p, col='#3A2A5A'):
    """A cutaway room tile with an icon and a label, popping in with p."""
    g.rrect(x, y, w, h, 16); g.fill('#2A2244')
    g.rrect(x, y, w, h, 16); g.stroke(LILAC, 3, .3)
    for k in range(3):
        g.rrect(x + 20, y + 30 + k * 40, w - 40, 14, 7); g.fill('#3A3058')
    if p <= 0:
        return
    with g.at(x + w / 2, y + h / 2, S(out_back(p))):
        g.rrect(-w / 2, -h / 2, w, h, 16); g.fill(col)
        g.rrect(-w / 2, -h / 2, w, h, 16); g.stroke(LILAC, 4, .6)
        icon(g, 0, -18)
        g.text(0, h / 2 - 20, label, 24, '#FFFFFF')


def i_mail(g, x, y):
    g.rrect(x - 44, y - 30, 88, 60, 6); g.fill('#F3ECFF')
    g.poly([(x - 44, y - 30), (x, y + 6), (x + 44, y - 30)], close=False); g.stroke(PLATE, 5)


def i_badge(g, x, y):
    g.star(x, y, 40, WARM, n=6, inner=.7)
    g.circle(x, y, 16); g.fill('#3A6AC8')


def i_cross(g, x, y):
    g.rrect(x - 14, y - 40, 28, 80, 6); g.fill('#FF5A6A')
    g.rrect(x - 40, y - 14, 80, 28, 6); g.fill('#FF5A6A')


def i_church(g, x, y):
    g.ctx.move_to(x - 30, y + 34); g.ctx.line_to(x - 30, y - 10); g.ctx.arc(x, y - 10, 30, math.pi, 2 * math.pi)
    g.ctx.line_to(x + 30, y + 34); g.ctx.close_path(); g.fill('#B48CFF')
    g.rrect(x - 4, y - 36, 8, 30, 2); g.fill(WARM)
    g.rrect(x - 13, y - 26, 26, 8, 2); g.fill(WARM)


def i_washer(g, x, y):
    g.rrect(x - 38, y - 40, 76, 80, 10); g.fill('#F3ECFF')
    g.circle(x, y + 6, 24); g.fill('#5ACFFF')
    g.circle(x, y + 6, 24); g.stroke('#6A6A8A', 5)


def i_cart(g, x, y):
    g.poly([(x - 44, y - 26), (x + 40, y - 26), (x + 30, y + 14), (x - 34, y + 14)]); g.fill(GREEN)
    g.circle(x - 24, y + 30, 9); g.fill('#F3ECFF')
    g.circle(x + 20, y + 30, 9); g.fill('#F3ECFF')


def portal(g, x, y, s, lit=1.0, door=0.0):
    """A tunnel mouth in rock; door = 0 open .. 1 closed."""
    with g.at(x, y, S(s)):
        g.ctx.move_to(-150, 0); g.ctx.line_to(-150, -150); g.ctx.arc(0, -150, 150, math.pi, 2 * math.pi)
        g.ctx.line_to(150, 0); g.ctx.close_path(); g.fill('#6A6488')
        g.ctx.move_to(-110, 0); g.ctx.line_to(-110, -150); g.ctx.arc(0, -150, 110, math.pi, 2 * math.pi)
        g.ctx.line_to(110, 0); g.ctx.close_path(); g.paint(g.rgrad(0, -100, 200, [(0, mix('#1A1028', WARM, .35 * lit)), (1, '#0A0614')]))
        if door > 0:
            g.rrect(-110, -260, 220, 260 * door, 4); g.fill('#8A8298')
            for k in range(int(8 * door)):
                g.ctx.move_to(-110, -260 + k * 32); g.ctx.line_to(110, -260 + k * 32); g.stroke('#6A6278', 4)


def train(g, x, y, s=1.0):
    with g.at(x, y, S(s)):
        for k in range(3):
            g.rrect(-110 + k * -230, -110, 220, 100, 14); g.fill('#2A5AA8' if k == 0 else '#3A6AB8')
            g.rrect(-110 + k * -230, -60, 220, 14, 0); g.fill(WARM)
            for j in range(4):
                g.rrect(-96 + k * -230 + j * 52, -100, 40, 30, 4); g.fill('#BFE6FF')
            for j in (-70, 70):
                g.circle(j + k * -230, -4, 16); g.fill('#2A2440')


def car(g, x, y, s=1.0, col='#FF5A6A'):
    with g.at(x, y, S(s)):
        g.rrect(-80, -60, 160, 50, 16); g.fill(col)
        g.rrect(-50, -96, 100, 44, 14); g.fill(col)
        g.rrect(-40, -88, 36, 30, 6); g.fill('#BFE6FF')
        g.rrect(6, -88, 36, 30, 6); g.fill('#BFE6FF')
        for j in (-48, 48):
            g.circle(j, -8, 18); g.fill('#2A2440')
        g.circle(76, -40, 8); g.fill(WARM)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: one glowing tower in a snowy fjord
    sky(g)
    mountains(g, 1000)
    water(g, 1080, t=I.t)
    snowfield(g, 1000, 60, 920, 1080)
    portal(g, 820, 1000, .45)
    tower(g, 430, 1050, 250, 14, 29, t=I.t)
    for k, x in enumerate((180, 230, 640)):
        silhouette(g, x, 1062, 64 + 6 * (k % 2))
    mascots.draw(g, 'hoot', 180, 880, 140, I.t, 'wow' if u > 1.2 else 'idle', look=(1, .2))


def s1(g, u, I):          # 14 stories: the floors stack up with a counter
    sky(g)
    mountains(g, 1020)
    snowfield(g, 1030)
    p = prog(I.t, I.word('town') - .2, I.word('fourteen'))
    n = max(1, int(round(3 + 11 * ease(p))))
    tower(g, 420, 1110, 240, 14, 32, t=I.t, show=n)
    g.ctx.move_to(600, 1110); g.ctx.line_to(600, 1110 - n * 32 - 20); g.stroke(GREEN, 5)
    with g.at(720, 1110 - n * 32 - 20, 1):
        g.rrect(-70, -36, 140, 72, 30); g.fill(PLATE)
        g.text(0, 14, str(n), 44, GREEN)
    g.text(720, 1150, 'FLOORS', 28, '#FFFFFF')


def s2(g, u, I):          # about 200 people through the winter: little lights + snow
    sky(g, dusk=False)
    snowfield(g, 1060)
    p = prog(I.t, I.word('about') - .2, I.word('hundred') + .4)
    R = random.Random(8)
    for k in range(200):
        x = 130 + (k % 20) * 37
        y = 640 + (k // 20) * 40
        f = clamp(p * 1.2 - k / 220)
        if f > 0:
            g.circle(x, y, 9); g.fill(WARM, f * (.7 + .3 * math.sin(I.t * 2 + k)))
    for k in range(40):
        f = (I.t * .15 + R.random()) % 1
        g.circle(R.uniform(80, 900) + 10 * math.sin(I.t + k), 570 + f * 600, R.uniform(2, 4)); g.fill('#FFFFFF', .6)
    pill(g, CX, 1110, 300, '~200 PEOPLE', I.at('hundred', .5), 34)
    pill(g, 760, 1040, 200, 'WINTER', I.at('winter', .5), 28, col='#1E0B3F', tcol='#BFE6FF', h=56)


def s3(g, u, I):          # nearly all of them live in the tower: dots stream inside
    sky(g, dusk=False)
    mountains(g, 1040)
    snowfield(g, 1060)
    top = tower(g, 560, 1110, 260, 14, 32, t=I.t, lit=.4 + .6 * I.at('tower', .8))
    p = prog(I.t, I.word('nearly'), I.word('tower') + .3)
    R = random.Random(3)
    for k in range(30):
        f = clamp(p * 1.4 - k / 40)
        sx, sy = 140 + R.uniform(0, 160), 1100 + R.uniform(-30, 30)
        ex, ey = 560 + R.uniform(-100, 100), 1110 - R.uniform(40, 440)
        x = lerp(sx, ex, ease(f)); y = lerp(sy, ey, ease(f)) - 80 * math.sin(f * math.pi)
        if f < 1:
            g.circle(x, y, 9); g.fill(WARM, .9)
    pill(g, 230, 660, 300, 'ONE ADDRESS', I.at('tower', .5), 30)


def s4(g, u, I):          # inside: post office, police, clinic
    g.card(80, 580, 820, 580, '#1E1A34', 36, border='#4A3A7A')
    g.text(CX, 640, 'INSIDE THE TOWER', 30, LILAC)
    room(g, 110, 700, 240, 300, 'POST OFFICE', i_mail, I.at('post', .5))
    room(g, 370, 700, 240, 300, 'POLICE', i_badge, I.at('police', .5))
    room(g, 630, 700, 240, 300, 'CLINIC', i_cross, I.at('clinic', .5))
    silhouette(g, CX, 1130, 100)


def s5(g, u, I):          # church, laundromat, small stores
    g.card(80, 580, 820, 580, '#1E1A34', 36, border='#4A3A7A')
    g.text(CX, 640, 'INSIDE THE TOWER', 30, LILAC)
    room(g, 110, 700, 240, 300, 'CHURCH', i_church, I.at('church', .5))
    room(g, 370, 700, 240, 300, 'LAUNDROMAT', i_washer, I.at('laundromat', .5))
    room(g, 630, 700, 240, 300, 'STORES', i_cart, I.at('stores', .5))
    silhouette(g, 300, 1130, 100)
    silhouette(g, 680, 1130, 92, '#2A1840')


def s6(g, u, I):          # the school across the street, linked by an underground tunnel
    sky(g, dusk=False)
    snowfield(g, 900, bottom=960)
    g.rrect(60, 960, 860, 220, 0); g.paint(g.vgrad(960, 1180, [(0, '#5A4A3A'), (1, '#2A2018')]))
    tower(g, 260, 920, 200, 10, 30, t=I.t)
    with g.at(720, 920, 1):
        g.rrect(-140, -150, 280, 150, 8); g.fill('#C88A6A')
        g.poly([(-160, -146), (0, -220), (160, -146)]); g.fill('#8A4A3A')
        for j in range(4):
            g.rrect(-120 + j * 64, -120, 44, 40, 4); g.fill(WARM)
        g.text(0, -20, 'SCHOOL', 30, '#FFFFFF')
    p = ease(prog(I.t, I.word('through') - .2, I.word('tunnel') + .3))
    g.ctx.move_to(260, 940); g.ctx.line_to(260, 1060); g.ctx.line_to(lerp(260, 720, p), 1060)
    if p > .98:
        g.ctx.line_to(720, 940)
    g.stroke('#8A8298', 46)
    g.ctx.move_to(260, 940); g.ctx.line_to(260, 1060); g.ctx.line_to(lerp(260, 720, p), 1060)
    if p > .98:
        g.ctx.line_to(720, 940)
    g.stroke(WARM, 6, .8, dash=[16, 12])
    pill(g, CX, 1130, 330, 'UNDERGROUND TUNNEL', I.at('underground', .5), 26)


def s7(g, u, I):          # students walk to class underground (faceless, in a lit corridor)
    g.rrect(60, 560, 860, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#8A7AA8'), (1, '#4A3E66')]))
    g.rrect(60, 560, 860, 170, 36); g.fill(SNOW)
    g.rrect(60, 690, 860, 40, 0); g.fill('#5A4A3A')
    g.ctx.move_to(60, 1100); g.ctx.line_to(920, 1100); g.stroke('#5A5070', 8)
    for k in range(6):
        g.glow(130 + k * 150, 770, 60, WARM, .4)
        g.rrect(110 + k * 150, 750, 40, 12, 6); g.fill(WARM)
    for k in range(4):
        x = (120 + k * 190 + I.t * 60) % 900 + 60
        silhouette(g, x, 1100, 240 - 30 * (k % 2), ['#1E1030', '#2A1840'][k % 2])
    R = random.Random(2)
    for k in range(20):
        f = (I.t * .2 + R.random()) % 1
        g.circle(R.uniform(80, 900), 570 + f * 140, 3); g.fill('#FFFFFF', .7)
    pill(g, CX, 640, 340, 'NO COAT NEEDED', I.at('underground', .5), 28)


def s8(g, u, I):          # built for the Army in the 1950s: blueprint style
    g.rrect(60, 560, 860, 620, 36); g.fill('#1A3A6A')
    for k in range(18):
        g.ctx.move_to(60 + k * 50, 560); g.ctx.line_to(60 + k * 50, 1180); g.stroke('#FFFFFF', 1.5, .12)
    for k in range(13):
        g.ctx.move_to(60, 560 + k * 50); g.ctx.line_to(920, 560 + k * 50); g.stroke('#FFFFFF', 1.5, .12)
    d = ease(prog(I.t, I.word('started'), I.word('housing') + .3))
    g.rrect(340, lerp(1120, 640, d), 220, 1120 - lerp(1120, 640, d), 4); g.stroke('#FFFFFF', 5)
    for k in range(int(14 * d)):
        g.ctx.move_to(350, 1120 - (k + 1) * 34); g.ctx.line_to(550, 1120 - (k + 1) * 34); g.stroke('#FFFFFF', 2, .5)
    with g.at(740, 760, S(out_back(I.at('army', .5))), rot=-.08):
        g.rrect(-130, -50, 260, 100, 10); g.stroke(GREEN, 7)
        g.text(0, 17, 'U.S. ARMY', 40, GREEN)
    pill(g, 740, 1000, 200, '1950s', I.at('nineteen', .5), 40)


def s9(g, u, I):          # getting in is strange: town boxed in by mountains and sea
    sky(g)
    mountains(g, 1060)
    water(g, 1080, t=I.t)
    tower(g, CX, 1070, 110, 14, 14, t=I.t)
    p = I.at('strange', .6)
    with g.at(CX, 860, S(1.0)):
        g.circle(0, 0, 260); g.stroke(GREEN, 5, .8 * p, dash=[14, 12])
    g.qmark(760, 700, 110, GREEN, a=p)


def s10(g, u, I):         # the only road: a one-lane tunnel
    sky(g)
    mountains(g, 1000)
    snowfield(g, 1000)
    portal(g, CX, 1040, 1.15)
    g.poly([(CX - 120, 1040), (CX + 120, 1040), (CX + 260, 1180), (CX - 260, 1180)]); g.fill('#4A4458')
    g.ctx.move_to(CX, 1050); g.ctx.line_to(CX, 1170); g.stroke(WARM, 6, .8, dash=[16, 14])
    pill(g, 760, 660, 220, 'ONE LANE', I.at('one', .5), 32)
    pill(g, 220, 660, 260, 'ONLY ROAD IN', I.at('only', .5), 28, col='#1E0B3F', tcol='#FFFFFF', h=60)


def s11(g, u, I):         # 2.5 miles, cars and trains take turns
    g.rrect(60, 560, 860, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#3A3050'), (1, '#1A1428')]))
    g.ctx.save(); g.rrect(60, 560, 860, 620, 36); g.ctx.clip()
    g.rrect(60, 760, 860, 300, 0); g.fill('#2A2240')
    g.ctx.move_to(60, 1040); g.ctx.line_to(920, 1040); g.stroke('#8A8298', 8)
    for k in range(18):
        g.rrect(70 + k * 50, 1040, 26, 12, 3); g.fill('#5A4A3A')
    for k in range(7):
        g.glow(110 + k * 130, 790, 50, WARM, .35)
    tt = I.word('cars')
    if I.t < tt + .9:
        x = lerp(-200, 1300, prog(I.t, I.word('long') - 1.5, tt + .9))
        train(g, x, 1040, .9)
    else:
        x = lerp(-100, 1100, prog(I.t, tt + .9, tt + 3.4))
        car(g, x, 1040, 1.0)
    g.ctx.restore()
    pill(g, 230, 640, 260, '~2.5 MILES', I.at('half', .5), 34)
    pill(g, 740, 640, 300, 'TAKE TURNS', I.at('turns', .5), 30)


def s12(g, u, I):         # traffic flips every half hour: a light and a clock
    sky(g, dusk=False)
    portal(g, 300, 1100, .9)
    with g.at(700, 820, 1):
        g.rrect(-60, -150, 120, 300, 30); g.fill('#2A2440')
        flip = int((I.t - I.word('flips')) * 1.2) % 2 if I.t > I.word('flips') else 0
        g.circle(0, -70, 44); g.fill('#FF5A6A' if flip == 0 else '#3A2A3A')
        g.circle(0, 70, 44); g.fill(GREEN if flip == 1 else '#2A3A2A')
        g.rrect(-8, 150, 16, 220, 4); g.fill('#5A5470')
    with g.at(520, 680, S(out_back(I.at('half', .5)))):
        g.circle(0, 0, 70); g.fill('#F3ECFF')
        g.ctx.move_to(0, 0); g.ctx.arc(0, 0, 60, -math.pi / 2, math.pi / 2); g.ctx.close_path(); g.fill(GREEN, .5)
        g.ctx.move_to(0, 0); g.ctx.line_to(0, 50); g.stroke(PLATE, 6)
        g.ctx.move_to(0, 0); g.ctx.line_to(0, -40); g.stroke(PLATE, 6)
        g.text(0, 110, '30 MIN', 30, '#FFFFFF')


def s13(g, u, I):         # closed at night: the door comes down, stuck until morning
    sky(g, dusk=False)
    g.moon(800, 640, 40)
    mountains(g, 1000)
    snowfield(g, 1000)
    door = ease(prog(I.t, I.word('closes') - .2, I.word('closes') + 1.0))
    portal(g, CX, 1080, 1.1, lit=1 - door, door=door)
    car(g, 790, 1150, .7, '#8A7EA8')
    pill(g, CX, 640, 240, '~11 PM', I.at('night', .5), 36)
    with g.at(250, 760, S(out_back(I.at('stuck', .5))), rot=-.06):
        g.rrect(-140, -46, 280, 92, 12); g.fill('#1E0B3F', .85)
        g.rrect(-140, -46, 280, 92, 12); g.stroke('#FF5A6A', 7)
        g.text(0, 16, 'CLOSED', 44, '#FF5A6A')
    pill(g, 250, 880, 290, 'UNTIL MORNING', I.at('morning', .5), 26, col='#1E0B3F', tcol='#FFFFFF', h=56)


def s14(g, u, I):         # question: the tower at night, Hoot watching
    sky(g, dusk=False)
    mountains(g, 1000)
    water(g, 1080, t=I.t)
    snowfield(g, 1000, 60, 920, 1080)
    tower(g, 520, 1050, 250, 14, 29, t=I.t)
    mascots.draw(g, 'hoot', 200, 900, 150, I.t, 'think', look=(1, .2))
    with g.at(CX, 650, S(out_back(prog(u, .3, .8)))):
        g.pill(0, 0, 480, 86, PLATE, 'NEIGHBORS DOWN THE HALL?', GREEN, 30)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14])}
