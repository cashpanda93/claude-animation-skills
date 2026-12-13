"""Strange But True #13: The Great Emu War (Western Australia, 1932). Visual zone y 560-1180, centre x 490.
Light tone, non-graphic: no bird is ever shown hit or hurt; guns are only props, never shown firing at birds.
Real people (the major, soldiers, farmers, the politician) appear only as faceless silhouettes."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
GREEN = '#39FF88'
LILAC = '#B48CFF'
PLATE = '#2A1352'
AMBER = '#FFC85A'
RED = '#FF5C7A'
FIG = '#120618'
PAPER = '#F4EEDC'
INK = '#3A2A4A'
WHEAT, WHEAT_D = '#E8C46A', '#B08A3A'
EMU, EMU_D = '#8A7462', '#4E3E34'
NECK = '#7C8CB4'
OLIVE, OLIVE_D = '#6E7A42', '#454D28'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def clip_panel(g, x=90, y=560, w=800, h=620, r=36):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


# ------------------------------------------------------------------ helpers
def sky(g, t=0.0, x=90, y=560, w=800, h=620, moon=True, dusk=False, moon_x=None):
    """Night (or dusk) sky over flat wheat country; leaves the panel clip OPEN (caller restores)."""
    stops = [(0, '#4A2A7A'), (.55, '#C8708A'), (1, '#E8A070')] if dusk else [(0, '#140830'), (.6, '#3A1A62'), (1, '#5A2E70')]
    g.rrect(x, y, w, h, 36); g.paint(g.vgrad(y, y + h, stops))
    clip_panel(g, x, y, w, h)
    if not dusk:
        R = random.Random(13)
        for k in range(24):
            g.circle(x + R.uniform(20, w - 20), y + R.uniform(15, h * .4), R.uniform(1.3, 3))
            g.fill('#FFFFFF', R.uniform(.3, .8) * (.75 + .25 * math.sin(t * 2 + k)))
        if moon:
            g.moon(moon_x or (x + w - 130), y + 100, 38)


def field(g, y, x0=90, x1=890, bottom=1180, t=0.0, rows=True, a=1.0, col=None):
    """Flat wheat field from horizon y down, with soft rows and swaying stalk tips."""
    g.rrect(x0, y, x1 - x0, bottom - y, 0)
    g.paint(g.vgrad(y, bottom, [(0, col or '#6A4A6A'), (1, '#3A2440')]))
    if rows:
        for k in range(6):
            yy = y + 18 + k * k * 9
            g.ctx.move_to(x0, yy); g.ctx.line_to(x1, yy); g.stroke(WHEAT_D, 3 + k, .25 * a)


def stalks(g, x0, x1, y, t=0.0, n=16, h=70, a=1.0, bent=0.0, seed=3):
    """A row of wheat stalks along y; bent (0..1) flattens them."""
    R = random.Random(seed)
    for k in range(n):
        x = lerp(x0, x1, (k + .5) / n) + R.uniform(-8, 8)
        hh = h * R.uniform(.8, 1.1)
        sway = .08 * math.sin(t * 1.6 + k) + bent * R.choice((-1.2, 1.2))
        with g.at(x, y, 1, rot=sway, alpha=a):
            g.ctx.move_to(0, 0); g.ctx.line_to(0, -hh); g.stroke(WHEAT_D, 4)
            g.ellipse(0, -hh - 12, 8, 18); g.fill(WHEAT)
            for s in (-1, 1):
                g.ellipse(s * 7, -hh - 2, 5, 10); g.fill(WHEAT, .85)


def fence(g, x0, x1, y, h=90, gap=None, a=1.0, col='#8A6A4A'):
    """Post-and-wire fence; gap=(gx0, gx1, p) breaks the wires there (p 0..1) with a leaning post."""
    n = int((x1 - x0) / 110) + 1
    for k in range(n):
        x = x0 + k * 110
        lean = 0
        if gap and gap[0] <= x <= gap[1]:
            lean = .5 * gap[2] * (1 if k % 2 else -1)
        with g.at(x, y, 1, rot=lean, alpha=a):
            g.rrect(-7, -h, 14, h + 6, 4); g.fill(col)
    for wy in (.35, .7):
        yy = y - h * wy
        if gap and gap[2] > 0:
            gx0, gx1, p = gap
            g.ctx.move_to(x0, yy); g.ctx.line_to(gx0, yy); g.stroke('#C8C0D8', 3, .8 * a)
            g.ctx.move_to(gx1, yy); g.ctx.line_to(x1, yy); g.stroke('#C8C0D8', 3, .8 * a)
            sag = 50 * p
            g.ctx.move_to(gx0, yy); g.ctx.curve_to(gx0 + 30, yy + sag, gx0 + 50, yy + sag * 1.2, gx0 + 60, yy + sag * 1.3)
            g.stroke('#C8C0D8', 3, .8 * a)
            g.ctx.move_to(gx1, yy); g.ctx.curve_to(gx1 - 30, yy + sag, gx1 - 50, yy + sag * 1.2, gx1 - 60, yy + sag * 1.3)
            g.stroke('#C8C0D8', 3, .8 * a)
        else:
            g.ctx.move_to(x0, yy); g.ctx.line_to(x1, yy); g.stroke('#C8C0D8', 3, .8 * a)


def emu(g, x, y, h, t=0.0, run=0.0, face=1, rim=None, a=1.0, peck=0.0, phase=0.0, proud=0.0):
    """A friendly cartoon emu standing on (x, y), total height h. run 0..1 = leg/bob motion speed; face 1 right / -1 left.
    peck 0..1 dips the head to the ground; proud 0..1 puffs the chest and lifts the head."""
    s = h / 600
    ph = t * 11 + phase
    bob = -abs(math.sin(ph)) * 14 * run
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        # legs (behind the body), bird knee bends backward
        for side, off in ((-1, 0), (1, math.pi)):
            sw = math.sin(ph + off) * run
            lift = max(0, math.cos(ph + off)) * 50 * run
            hip = (0, -290 + bob)
            foot = (sw * 90, -lift)
            knee = ((hip[0] + foot[0]) / 2 - 46 - 20 * run, (hip[1] + foot[1]) / 2 + 10)
            col = '#5A4A5A' if side < 0 else '#6E5C6A'
            g.ctx.move_to(*hip); g.ctx.line_to(*knee); g.ctx.line_to(*foot); g.stroke(col, 22)
            for ta in (-.5, 0, .5):
                g.ctx.move_to(*foot); g.ctx.line_to(foot[0] + 34 * math.cos(ta), foot[1] + 6 * math.sin(ta) + 4); g.stroke(col, 9)
        # body: shaggy oval
        with g.at(-10, -350 + bob, 1, rot=-.12 * proud):
            g.ellipse(0, 0, 150, 98)
            g.paint(g.lgrad(0, -98, 0, 98, [(0, shade(EMU, .12)), (1, EMU_D)]))
            R = random.Random(7)
            for k in range(16):
                fx = -140 + k * 18
                fy = 60 + 30 * math.sin(k / 15 * math.pi) * .6
                g.ctx.move_to(fx, fy); g.ctx.curve_to(fx - 6, fy + 30, fx - 14, fy + 44, fx - 26 + R.uniform(-4, 4), fy + 52 + 6 * math.sin(t * 6 + k) * run)
                g.stroke(EMU_D, 10)
            for k in range(9):
                fx, fy = -110 + k * 26, -30 + 18 * math.sin(k)
                g.ctx.move_to(fx, fy); g.ctx.curve_to(fx - 10, fy + 14, fx - 18, fy + 20, fx - 30, fy + 24); g.stroke(shade(EMU, .25), 5, .6)
            if rim:
                g.ellipse(0, 0, 150, 98); g.stroke(rim, 5, .6)
        # neck and head
        hd = peck
        nx0, ny0 = 100, -400 + bob
        hx = lerp(150 + 20 * proud, 250, hd)
        hy = lerp(-610 - 20 * proud + bob * .6, -80, hd)
        cx1, cy1 = lerp(150, 240, hd), lerp(-470, -300, hd)
        g.ctx.move_to(nx0, ny0); g.ctx.curve_to(cx1, cy1, hx - 20, hy + 60, hx, hy); g.stroke(EMU_D, 44)
        g.ctx.move_to(nx0 + 8, ny0 - 10); g.ctx.curve_to(cx1, cy1, hx - 20, hy + 60, hx, hy); g.stroke(NECK, 26)
        with g.at(hx, hy, 1, rot=lerp(0, 1.3, hd)):
            g.ellipse(0, 0, 40, 32); g.fill('#5C5266')
            g.poly([(30, -10), (84, 4), (30, 14)]); g.fill('#3A3040')
            g.circle(6, -8, 12); g.fill('#FFFFFF')
            g.circle(9, -8, 6); g.fill('#1A1020')
            g.circle(11, -10, 2.2); g.fill('#FFFFFF')
            for k in range(3):
                g.ctx.move_to(-20 + k * 12, -28); g.ctx.line_to(-26 + k * 12, -44 - 4 * math.sin(t * 5 + k)); g.stroke('#5C5266', 5)
            if rim:
                g.ellipse(0, 0, 40, 32); g.stroke(rim, 4, .6)


def silhouette(g, x, y, h, col=FIG, a=1.0, hat=None, arm=0.0, rim=None):
    """Faceless rounded figure, feet at (x, y). hat: None / 'slouch' / 'cap' / 'brim'. arm: right-arm raise (rad)."""
    s = h / 600
    with g.at(x, y, S(s), alpha=a):
        for side in (-1, 1):
            g.rrect(side * 36 - 26, -270, 52, 270, 26); g.fill(col)
        top = -230
        g.rrect(-95, top - 240, 190, 250, 70); g.fill(col)
        with g.at(-92, top - 210, 1, rot=.2):
            g.rrect(-22, 0, 44, 200, 22); g.fill(col)
        with g.at(92, top - 210, 1, rot=-.2 - arm):
            g.rrect(-22, 0, 44, 200, 22); g.fill(col)
        g.circle(0, top - 330, 74); g.fill(col)
        if hat == 'slouch':                      # Australian slouch hat: wide brim, one side turned up
            g.ellipse(0, top - 370, 130, 22); g.fill(col)
            g.rrect(-70, top - 450, 140, 90, 40); g.fill(col)
            g.poly([(-130, top - 372), (-120, top - 440), (-90, top - 380)]); g.fill(col)
        elif hat == 'cap':
            g.ctx.arc(0, top - 345, 78, math.pi, 2 * math.pi); g.ctx.close_path(); g.fill(col)
            g.rrect(-10, top - 352, 120, 18, 9); g.fill(col)
        elif hat == 'brim':
            g.ellipse(0, top - 380, 120, 20); g.fill(col)
            g.rrect(-64, top - 460, 128, 90, 30); g.fill(col)
        if rim:
            g.circle(0, top - 330, 74); g.stroke(rim, 5, .55)


def lewis_gun(g, x, y, s=1.0, rot=0.0, a=1.0, jam=0.0, t=0.0):
    """A Lewis gun on a small bipod, pointing right: barrel shroud, round pan magazine on top. Never shown firing."""
    with g.at(x, y, S(s), rot=rot, alpha=a):
        for lx in (60, 110):
            g.ctx.move_to(lx, 10); g.ctx.line_to(lx - 30 + (lx - 60), 120); g.stroke('#2A2430', 10)
        g.rrect(-160, -14, 120, 34, 10); g.fill('#5A3A2A')                        # stock
        g.rrect(-50, -30, 230, 50, 20); g.paint(g.vgrad(-30, 20, [(0, '#6A6A7A'), (1, '#2E2E3A')]))
        for k in range(6):
            g.rrect(-30 + k * 34, -30, 6, 50, 3); g.fill('#22222C', .7)
        g.rrect(170, -12, 70, 14, 6); g.fill('#3A3A46')
        g.ellipse(10, -52, 74, 20); g.fill('#4A4A58')
        g.ellipse(10, -58, 74, 18); g.fill('#6A6A7A')
        g.circle(10, -58, 10); g.fill('#2E2E3A')
        if jam > 0:
            g.smoke(220, -40, t, .8, '#C8C0D8', .5 * jam, 5, 3)


def truck(g, x, y, s=1.0, t=0.0, roll=0.0, gun=True, flag=0.0, men=2, bounce=0.0):
    """A 1930s army lorry facing right; (x, y) = ground under the rear wheel."""
    with g.at(x, y + bounce * math.sin(t * 14) * 5, S(s)):
        g.rrect(-150, -170, 300, 90, 10); g.paint(g.vgrad(-170, -80, [(0, OLIVE), (1, OLIVE_D)]))
        for k in range(5):
            g.rrect(-150 + k * 62, -170, 6, 90, 3); g.fill(OLIVE_D)
        # cab
        g.smooth([(160, -80), (160, -230), (250, -230), (300, -160), (330, -150), (330, -80)], close=True)
        g.paint(g.vgrad(-230, -80, [(0, OLIVE), (1, OLIVE_D)]))
        g.rrect(180, -215, 70, 60, 10); g.fill('#B8D0E8', .7)
        g.rrect(320, -120, 18, 14, 4); g.fill(AMBER, .9)
        g.rrect(-160, -86, 500, 14, 6); g.fill('#2A2430')
        for wx in (-80, 250):
            g.circle(wx, -46, 46); g.fill('#1A141E')
            g.circle(wx, -46, 22); g.fill('#5A5A66')
            for k in range(4):
                a = roll + k * math.pi / 2
                g.ctx.move_to(wx, -46); g.ctx.line_to(wx + math.cos(a) * 20, -46 + math.sin(a) * 20); g.stroke('#2A2430', 5)
        for k in range(men):
            silhouette(g, -100 + k * 90, -170, 150, hat='slouch')
        if gun:
            lewis_gun(g, 60, -250, .7)
        if flag > 0:
            with g.at(-130, -170, 1):
                g.ctx.move_to(0, 0); g.ctx.line_to(0, -230 * flag); g.stroke('#D8D0E0', 6)
                if flag > .6:
                    wv = math.sin(t * 6)
                    g.ctx.move_to(0, -230 * flag)
                    g.ctx.curve_to(40, -240 * flag + 10 * wv, 80, -220 * flag - 10 * wv, 120, -228 * flag)
                    g.ctx.line_to(120, -168 * flag)
                    g.ctx.curve_to(80, -160 * flag - 10 * wv, 40, -180 * flag + 10 * wv, 0, -170 * flag)
                    g.ctx.close_path(); g.fill('#FFFFFF', clamp((flag - .6) * 3))


def dust(g, x, y, t, a=.5, s=1.0, seed=1):
    R = random.Random(seed)
    for k in range(7):
        ph = (t * .9 + k / 7) % 1
        g.circle(x - ph * 120 * s + R.uniform(-10, 10), y - ph * 40 * s - R.uniform(0, 20), (14 + 30 * ph) * s)
        g.fill('#C8A88A', a * (1 - ph))


def label(g, x, y, text, p, w=300, col=GREEN, tcol=PLATE, size=34, h=70):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, h, col, text, tcol, size)


def stamp(g, x, y, text, p, col=RED, w=300, size=40, rot=-.08):
    if p <= 0:
        return
    with g.at(x, y, S(1.4 - .4 * ease(p)), rot=rot, alpha=clamp(p * 2)):
        g.rrect(-w / 2, -46, w, 92, 14); g.fill('#FFFFFF', .92)
        g.rrect(-w / 2, -46, w, 92, 14); g.stroke(col, 7)
        g.text(0, 14, text, size, col)


def hoot(g, x, y, size, t, pose='idle', look=(0, 0)):
    mascots.draw(g, 'hoot', x, y, size, t, pose, look=look)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: moonlit wheat field, a strutting emu, a flock sprinting past a stalled army truck
    sky(g, I.t, moon_x=400)
    field(g, 900, t=I.t)
    stalks(g, 90, 890, 930, I.t, 22, 46, .7, seed=1)
    # the flock sprinting left to right in the distance
    for k, (fx, fy, fh) in enumerate(((330, 960, 150), (440, 950, 140), (560, 965, 160), (660, 955, 145), (770, 968, 150))):
        emu(g, fx + 30 * math.sin(I.t * .7 + k), fy, fh, I.t, run=1, phase=k * 1.3, a=.85)
    # truck left behind in dust
    dust(g, 300, 1040, I.t, .45, 1.0, 2)
    truck(g, 210, 1070, .62, I.t, roll=I.t * 2, men=2)
    stalks(g, 90, 890, 1180, I.t, 18, 90, 1, seed=4)
    g.ctx.restore()
    emu(g, 640, 1150, 470, I.t, run=.25, rim=LILAC, proud=.7 + .3 * math.sin(I.t))
    with g.at(830, 1010, 1):
        g.rrect(-12, 0, 24, 160, 6); g.fill('#8A6A4A')
    hoot(g, 830, 980, 110, I.t, 'wow', look=(-1, 0))


def s1(g, u, I):          # after WWI, veterans given farms in Western Australia
    sky(g, I.t)
    field(g, 960, t=I.t)
    grow = ease(prog(u, .2, 2.4))
    stalks(g, 380, 880, 1150, I.t, 14, 40 + 80 * grow, 1, seed=2)
    stalks(g, 380, 880, 1060, I.t, 12, 30 + 60 * grow, .8, seed=5)
    # small farmhouse with a windmill
    with g.at(230, 990, 1):
        g.rrect(-90, -120, 180, 120, 6); g.fill('#E8D8C0')
        g.poly([(-110, -116), (0, -200), (110, -116)]); g.fill('#B8402A')
        g.rrect(-24, -70, 48, 70, 4); g.fill('#5A3A2A')
        g.rrect(40, -90, 34, 30, 4); g.fill(AMBER, .9)
    with g.at(380, 980, 1):
        g.poly([(-20, 0), (20, 0), (6, -210), (-6, -210)]); g.fill('#6A5A7A')
        with g.at(0, -210, 1, rot=I.t * 1.5):
            for k in range(6):
                with g.at(0, 0, 1, rot=k * math.pi / 3):
                    g.rrect(0, -8, 80, 16, 6); g.fill('#D8D0E0')
    g.ctx.restore()
    silhouette(g, 230, 1150, 230, hat='slouch', rim=LILAC, arm=.5 * ease(prog(u, .4, 1.2)))
    label(g, 640, 650, 'WORLD WAR ONE', prog(u, .05, .4), 300, '#FFFFFF', PLATE, 28, 62)
    label(g, 230, 760, 'VETERANS', I.at('veterans', .5), 230, GREEN, PLATE, 30, 62)
    label(g, 640, 740, 'WESTERN AUSTRALIA', I.at('western', .5), 380, AMBER, PLATE, 28, 62)


def s2(g, u, I):          # 1932: about twenty thousand emus arrived
    sky(g, I.t)
    field(g, 880, t=I.t)
    arr = ease(prog(I.t, I.start, I.word('arrived') + .4))
    R = random.Random(20)
    n = int(14 + 26 * arr)
    for k in range(n):
        depth = R.uniform(0, 1)
        ex = R.uniform(110, 870) + (1 - arr) * -200 * (1 - depth)
        ey = 900 + depth * 200
        emu(g, ex, ey, 70 + 110 * depth, I.t, run=.8, phase=k, a=.55 + .45 * depth)
    g.ctx.restore()
    with g.at(CX, 690, S(out_back(prog(u, 0, .4)) * (1 - .3 * ease(prog(I.t, I.word('twenty') - .3, I.word('twenty') + .2))))):
        g.text(0, 40, '1932', 110, LILAC, shadow=5)
    with g.at(CX, 790, S(out_back(I.at('twenty', .5)))):
        g.pill(0, 0, 400, 100, GREEN, '~20,000 EMUS', PLATE, 50)


def s3(g, u, I):          # nearly as tall as a person, and hungry for wheat
    g.card(110, 590, 760, 560, PLATE, 36, border=LILAC)
    base = 1110
    emu(g, 300, base, 380, I.t, run=0, rim=LILAC, peck=.0)
    silhouette(g, 650, base, 375 * clamp(ease(prog(u, 0, .5)) + .001), '#1A0A26', hat='brim', rim=LILAC)
    # height marks
    m = ease(prog(I.t, I.word('tall') - .3, I.word('person') + .2))
    if m > 0:
        y0, y1 = base, base - 380 * 1.04
        g.ctx.move_to(490, y0); g.ctx.line_to(490, lerp(y0, y1, m)); g.stroke(AMBER, 5)
        for k in range(int(7 * m) + 1):
            yy = y0 - k * (y0 - y1) / 6
            g.ctx.move_to(476, yy); g.ctx.line_to(504, yy); g.stroke(AMBER, 3)
        if m > .98:
            g.ctx.move_to(300, y1); g.ctx.line_to(504, y1); g.stroke(AMBER, 3, .6, dash=[10, 8])
    label(g, 490, 640, 'UP TO ~6 FT', I.at('tall', .5), 260, AMBER, PLATE, 30, 62)
    # wheat bundle with a hungry thought bubble
    w = I.at('hungry', .5)
    if w > 0:
        with g.at(180, 700, S(.8 * out_back(w))):
            g.circle(0, 0, 62); g.fill('#FFFFFF')
            for k in range(3):
                g.circle(-40 + k * 14, 60 + k * 18, 12 - k * 3); g.fill('#FFFFFF')
            with g.at(0, 40, .9):
                stalks(g, -30, 30, 0, I.t, 3, 60, 1, seed=8)
    label(g, 560, 1150, 'HUNGRY', I.at('wheat', .5), 190, GREEN, PLATE, 30, 58)


def s4(g, u, I):          # they trampled the wheat and broke through fences
    sky(g, I.t)
    field(g, 900, t=I.t)
    tr = ease(prog(I.t, I.word('trampled') - .2, I.word('wheat') + .3))
    stalks(g, 110, 470, 1040, I.t, 10, 80, 1, bent=tr, seed=6)
    br = ease(prog(I.t, I.word('broke') - .2, I.word('fences') + .2))
    fence(g, 120, 870, 1000, 110, gap=(500, 680, br))
    emu(g, lerp(380, 600, br), 1150, 330, I.t, run=.6 + .4 * br, rim=LILAC)
    emu(g, 190, 1150, 250, I.t, face=-1, peck=.2 + .25 * math.sin(I.t * 3) ** 2, phase=2)
    g.ctx.restore()
    stamp(g, 700, 680, 'FENCES DOWN', I.at('fences', .5), RED, 360, 40)
    label(g, 260, 680, 'CROPS', I.at('trampled', .5), 170, AMBER, PLATE, 32)


def s5(g, u, I):          # so the farmers called in the army: a petition letter
    g.card(110, 590, 760, 560, '#16103A', 36, border=LILAC)
    with g.at(CX + 40, 860, S(out_back(prog(u, 0, .4))), rot=-.04):
        g.shadow(0, 250, 280, 20, .4)
        g.rrect(-260, -230, 520, 460, 16); g.fill(PAPER)
        g.text(-210, -160, 'To the Minister for Defence', 30, '#7A6A8A', which='body', align='l')
        rows = (('farmers', 'Emus everywhere!'), ('called', 'Please send'), ('army', 'THE ARMY'))
        for k, (st, txt) in enumerate(rows):
            a = I.at(st, .4)
            if a > 0:
                g.text(-210, -70 + k * 100, txt, 58 if k == 2 else 50, RED if k == 2 else INK, which='head' if k == 2 else 'body', align='l', a=a)
        g.ctx.move_to(-210, 170); g.ctx.curve_to(-150, 130, -100, 200, -40, 160); g.stroke(INK, 4, .7)
        g.text(150, 180, 'the farmers', 28, '#7A6A8A', which='body')
    emu(g, 210, 1140, 220, I.t, peck=0, rim=LILAC, phase=1)


def s6(g, u, I):          # a few soldiers, two machine guns and ten thousand bullets
    sky(g, I.t, moon=False)
    field(g, 1000, t=I.t, rows=False)
    drive = ease(prog(u, 0, 1.4))
    truck(g, lerp(90, 300, drive), 1120, .8, I.t, roll=-drive * 12, gun=False, men=3)
    g.ctx.restore()
    gp = I.at('two', .5)
    for k in range(2):
        with g.at(250 + k * 360, 660, S(out_back(clamp(gp * 1.4 - k * .4)))):
            lewis_gun(g, 0, 0, .65)
    label(g, CX, 770, 'x2 MACHINE GUNS', gp, 330, '#FFFFFF', PLATE, 28, 60)
    b = I.at('ten', .6)
    if b > 0:
        with g.at(720, 1100, S(out_back(b))):
            for k in range(3):
                g.rrect(-120 + k * 6, -60 - k * 44, 220, 40, 6); g.fill(OLIVE_D)
                g.rrect(-120 + k * 6, -60 - k * 44, 220, 40, 6); g.stroke(OLIVE, 3)
            g.text(0, 10, '10,000 ROUNDS', 34, AMBER, shadow=4)


def s7(g, u, I):          # the emus split into small groups and sprinted off: a map from above
    g.card(110, 590, 760, 560, '#2A1A3A', 36, border=LILAC)
    for k in range(9):
        g.ctx.move_to(110, 620 + k * 62); g.ctx.line_to(870, 620 + k * 62); g.stroke(WHEAT_D, 2, .2)
    sp = ease(prog(I.t, I.word('split') - .2, I.word('sprinted') + .5))
    R = random.Random(31)
    groups = [(-300, -200), (300, -180), (-280, 190), (290, 200), (0, -230), (20, 220)]
    for k in range(60):
        gi = k % len(groups)
        ang, d = R.uniform(0, math.tau), R.uniform(10, 120)
        bx, by = CX + math.cos(ang) * d * 1.6, 870 + math.sin(ang) * d
        tx, ty = CX + groups[gi][0] + math.cos(ang) * d * .5, 870 + groups[gi][1] * .9 + math.sin(ang) * d * .4
        x, y = lerp(bx, tx, sp), lerp(by, ty, sp)
        g.ellipse(x, y, 17, 12); g.fill(EMU)
        g.ellipse(x, y, 17, 12); g.stroke(EMU_D, 2)
        g.circle(x + 14, y - 9, 6); g.fill(NECK)
    if sp > .5:
        for gx, gy in groups:
            ex, ey = CX + gx * 1.15, 870 + gy * 1.05
            g.arrow(CX + gx * .75, 870 + gy * .7, ex, ey, GREEN, 6, 18, a=clamp((sp - .5) * 2) * .8)
    # the army's spot at the edge of the field
    with g.at(CX, 1040, S(out_back(prog(u, 0, .4)))):
        g.rrect(-70, -26, 140, 52, 12); g.fill(OLIVE)
        g.text(0, 11, 'ARMY', 28, '#FFFFFF')
    label(g, CX, 640 + 10, 'SMALL GROUPS', I.at('small', .5), 300, GREEN, PLATE, 30, 62)
    label(g, CX, 1110, 'HARD TO AIM AT', I.at('sprinted', .5), 320, '#FFFFFF', PLATE, 28, 62)


def s8(g, u, I):          # at a watering hole, about a thousand emus walked into an ambush
    sky(g, I.t, dusk=True)
    field(g, 920, t=I.t, col='#7A5A6A')
    g.ellipse(560, 1040, 280, 60); g.fill('#5A8AC8', .85)
    g.ellipse(560, 1030, 240, 40); g.fill('#9AC0F0', .4)
    walk = ease(prog(u, 0, 3))
    R = random.Random(8)
    for k in range(22):
        d = R.uniform(0, 1)
        ex = lerp(760, 620, walk) + R.uniform(-200, 220)
        emu(g, ex, 930 + d * 70, 60 + 70 * d, I.t, run=.4, face=-1, phase=k, a=.6 + .4 * d)
    # hidden gun behind a bush
    lewis_gun(g, 210, 1090, .8, rot=-.05)
    for (bx, by, br) in ((150, 1130, 80), (250, 1140, 90), (340, 1150, 70)):
        g.circle(bx, by, br); g.fill('#3A4A2A')
    silhouette(g, 120, 1180, 170, hat='slouch', a=.95)
    g.ctx.restore()
    label(g, 640, 680, '~1,000 EMUS', I.at('thousand', .5), 280, GREEN, PLATE, 34)
    label(g, 260, 680, 'WATERING HOLE', I.at('watering', .5) if I.word('watering') > I.start + .05 else prog(u, 0, .4), 300, '#FFFFFF', PLATE, 28, 62)
    stamp(g, 300, 900, 'AMBUSH', I.at('ambush', .5), AMBER, 260, 40)


def s9(g, u, I):          # then the gun jammed, and they all ran
    sky(g, I.t, dusk=True)
    field(g, 920, t=I.t, col='#7A5A6A')
    run = ease(prog(I.t, I.word('ran') - .3, I.word('ran') + 1.2))
    for k in range(8):
        emu(g, lerp(560 + k * 40, 980 + k * 60, run), 980 + (k % 3) * 50, 120 + (k % 3) * 40, I.t, run=1, phase=k, a=.9)
    g.ctx.restore()
    jam = I.at('jammed', .5)
    lewis_gun(g, 330, 940, 1.5, rot=-.06 + .05 * jam * math.sin(I.t * 30) * (1 - prog(I.t, I.word('jammed'), I.word('jammed') + .6)), jam=jam, t=I.t)
    # little gear icon, stuck
    with g.at(330, 740, S(out_back(jam)), rot=.2 * jam):
        for k in range(8):
            with g.at(0, 0, 1, rot=k * math.pi / 4):
                g.rrect(-12, -66, 24, 30, 5); g.fill('#D8D0E0')
        g.circle(0, 0, 46); g.fill('#D8D0E0')
        g.circle(0, 0, 18); g.fill(PLATE)
    stamp(g, 640, 700, 'JAMMED', jam, RED, 280, 44)
    label(g, 700, 1110, 'ALL GONE', I.at('ran', .5), 220, GREEN, PLATE, 30, 62)


def s10(g, u, I):         # a truck chased them, but couldn't keep up
    sky(g, I.t)
    field(g, 980, t=I.t, rows=False)
    # speed lines scrolling
    for k in range(10):
        yy = 1000 + k * 17
        xx = 890 - ((I.t * 900 + k * 173) % 900)
        g.ctx.move_to(xx, yy); g.ctx.line_to(xx + 120, yy); g.stroke(WHEAT_D, 4, .45)
    gap = ease(prog(I.t, I.word('couldn') - .4, I.word('up') + .4))
    for k in range(3):
        emu(g, 600 + k * 110 + 160 * gap, 1120 - k * 20, 200 - k * 20, I.t, run=1.2, phase=k * 1.7)
    dust(g, lerp(330, 220, gap) - 120, 1110, I.t * 1.5, .5, 1.2, 4)
    truck(g, lerp(330, 220, gap), 1130, .75, I.t, roll=-I.t * 14, bounce=1, men=2)
    g.ctx.restore()
    label(g, 680, 680, 'TOO FAST', I.at('couldn', .5), 220, GREEN, PLATE, 34)
    label(g, 260, 680, 'TRUCK CHASE', prog(u, .05, .4), 260, '#FFFFFF', PLATE, 28, 62)


def s11(g, u, I):         # the major said they could face machine guns like tanks
    g.card(110, 590, 760, 560, '#16103A', 36, border=LILAC)
    silhouette(g, 230, 1140, 300, '#0A0414', hat='cap', rim=LILAC)
    label(g, 230, 1100 - 0, 'THE MAJOR', prog(u, .05, .4), 230, '#FFFFFF', PLATE, 26, 54)
    q = prog(u, .1, .5)
    with g.at(570, 770, S(out_back(q))):
        g.rrect(-270, -140, 540, 280, 30); g.fill(PAPER)
        g.rrect(-270, -140, 540, 280, 30); g.stroke(AMBER, 5)
        g.text(-235, -40, '“', 100, AMBER, which='body', align='l')
        for k, (w, st) in enumerate(zip(['They can face', 'machine guns...', 'like tanks.'], ['face', 'machine', 'tanks'])):
            g.text(10, -40 + k * 70, w, 48, INK, which='body', a=q if k == 0 else I.at(st, .35))
    # an emu with a little tank turret on its back
    tk = I.at('tanks', .6)
    emu(g, 640, 1150, 240, I.t, run=.3, proud=tk, rim=GREEN if tk > 0 else None)
    if tk > 0:
        with g.at(640 - 10 * .4, 1150 - 365 * .4, S(.4 * out_back(tk))):
            g.rrect(-90, -70, 180, 60, 20); g.fill(OLIVE)
            g.rrect(60, -54, 110, 18, 8); g.fill(OLIVE_D)


def s12(g, u, I):         # one politician said any medals should go to the emus
    g.card(110, 590, 760, 560, PLATE, 36, border=LILAC)
    # a parliament bench silhouette
    clip_panel(g, 110, 590, 760, 560)
    for k in range(3):
        g.rrect(110, 980 + k * 60, 760, 40, 8); g.fill('#1E5A3A', .35 + .15 * k)
    g.ctx.restore()
    label(g, 640, 650, 'PARLIAMENT', prog(u, .05, .4) * (1 - I.at('emus', .3)), 260, '#FFFFFF', PLATE, 28, 60)
    silhouette(g, 230, 1130, 260, '#0A0414', arm=.9 * ease(prog(u, .2, .8)), rim=LILAC)
    label(g, 230, 1110, 'POLITICIAN', prog(u, .1, .45), 230, '#FFFFFF', PLATE, 26, 54)
    md = I.at('medals', .6)
    emu(g, 600, 1130, 330, I.t, proud=md, rim=GREEN if md > .1 else None)
    if md > 0:
        hy = 1130 - 380 * .55 + 60
        with g.at(632, lerp(620, hy, ease(md)), 1):
            g.poly([(-30, -110), (0, -40), (30, -110)]); g.fill(RED)
            g.poly([(-10, -110), (0, -40), (10, -110)]); g.fill('#FFFFFF', .7)
            g.circle(0, 0, 46); g.paint(g.rgrad(0, 0, 46, [(0, '#FFE8A0'), (1, '#D8A030')]))
            g.star(0, 0, 24, '#FFFFFF', .9)
            g.sparkle(40, -30, 14 * (.5 + .5 * math.sin(I.t * 5)), '#FFFFFF', .9)
    label(g, 640, 650, 'MEDALS FOR EMUS', I.at('emus', .5), 340, AMBER, PLATE, 30, 62)


def s13(g, u, I):         # after about a month and nearly ten thousand bullets, the army gave up
    sky(g, I.t, dusk=True)
    field(g, 960, t=I.t, col='#7A5A6A')
    give = ease(prog(I.t, I.word('gave') - .3, I.word('up') + .5))
    truck(g, lerp(330, 160, give), 1110, .7, I.t, roll=I.t * 2 * give, gun=True, flag=give, men=2)
    emu(g, 690, 1140, 280, I.t, proud=give, rim=GREEN if give > .3 else None)
    g.ctx.restore()
    # calendar and bullet counter
    with g.at(260, 720, S(out_back(prog(u, 0, .4)))):
        g.rrect(-90, -80, 180, 160, 16); g.fill('#FFFFFF')
        g.rrect(-90, -80, 180, 44, 16); g.fill(RED)
        g.text(0, -48, 'NOV-DEC', 24, '#FFFFFF')
        g.text(0, 40, '1932', 44, PLATE)
    b = ease(prog(I.t, I.word('nearly') - .2, I.word('bullets') + .3))
    if b > 0:
        g.counter(660, 740, 0, 9860, b, fmt='{:,.0f}', size=72, col=AMBER, shadow=4)
        g.text(660, 790, 'ROUNDS FIRED', 28, '#FFFFFF')
    stamp(g, 640, 880, 'GAVE UP', I.at('gave', .5), RED, 260, 40)


def s14(g, u, I):         # today, hundreds of thousands of emus still roam Australia
    sky(g, I.t, dusk=True)
    g.sun(700, 900, 80, I.t, '#FFD27A')
    field(g, 930, t=I.t, col='#8A5A4A')
    R = random.Random(14)
    for k in range(18):
        d = R.uniform(0, 1)
        ex = (R.uniform(0, 900) + I.t * 30 * (.5 + d)) % 900 + 40
        emu(g, ex, 950 + d * 180, 60 + 120 * d, I.t, run=.35, phase=k, a=.55 + .45 * d)
    g.ctx.restore()
    with g.at(CX, 700, S(out_back(I.at('hundreds', .5) if I.word('hundreds') > I.start + .05 else prog(u, 0, .4)))):
        g.pill(0, 0, 360, 96, GREEN, '600,000+', PLATE, 54)
    label(g, CX, 800, 'PROTECTED TODAY', I.at('roam', .5), 330, '#FFFFFF', PLATE, 28, 60)


def s15(g, u, I):         # what other animal could outsmart an army?
    sky(g, I.t)
    g.glow(CX, 860, 300, LILAC, .2 + .08 * math.sin(I.t * 2))
    field(g, 1060, t=I.t)
    g.ctx.restore()
    emu(g, 300, 1140, 380, I.t, proud=.6 + .2 * math.sin(I.t * 1.5), rim=GREEN)
    with g.at(CX + 90, 820, S(out_back(prog(u, .2, .7)))):
        g.qmark(0, 0, 200, AMBER)
    label(g, 680, 650, 'WHO IS NEXT?', I.at('outsmart', .5) if I.word('outsmart') > I.start + .05 else prog(u, .3, .7), 270, '#FFFFFF', PLATE, 30)
    label(g, 300, 650, 'CHAMPION', prog(u, .05, .4), 230, GREEN, PLATE, 30)
    hoot(g, 720, 1110, 110, I.t, 'think', look=(-.6, -.3))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15])}
