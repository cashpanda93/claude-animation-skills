"""Strange But True #19: the Kentucky meat shower of 1876. Visual zone y 560-1180, centre x 490.
Light and playful, never gross: the meat is drawn as cute cartoon steak flakes, the vultures are friendly
cartoon birds, and nothing is ever shown coming out of a bird's mouth (flakes simply drop from under it).
People are faceless silhouettes. Every shot has its main props on screen from its first frame."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, mix

CX = 490
GREEN = '#39FF88'
LILAC = '#B48CFF'
PLATE = '#2A1352'
AMBER = '#FFC85A'
RED = '#FF5C7A'
SIL = '#160A28'
PAPER = '#F4EEDC'
INK = '#3A2A4A'
MEAT = '#F0707E'
MEAT_D = '#B8405A'
FAT = '#FFE2E6'
HILL = ('#6A8A5A', '#4E6E48', '#3A5640')
WOOD = '#7A5038'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def clip_panel(g, x=90, y=560, w=800, h=620, r=36):
    g.ctx.save(); g.rrect(x, y, w, h, r); g.ctx.clip()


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


def first(I, stem, u, d=.4, lead=.05):
    """Pop on a word unless it is the line's first word, then pop on the shot start."""
    return I.at(stem, .5) if I.word(stem) > I.start + lead else prog(u, 0, d)


def panel_card(g, col='#1E1040'):
    g.card(110, 590, 760, 560, col, 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)


# ------------------------------------------------------------------ props
def flake(g, x, y, s, rot=0.0, a=1.0, seed=0):
    """A cute cartoon meat flake: a rounded pink steak shape with a pale fat stripe."""
    if a <= 0 or s <= 0:
        return
    R = random.Random(seed)
    with g.at(x, y, S(s), rot=rot, alpha=a):
        pts = []
        for i in range(9):
            ang = i * math.tau / 9
            rr = 20 * R.uniform(.8, 1.12)
            pts.append((math.cos(ang) * rr * 1.25, math.sin(ang) * rr * .85))
        g.smooth(pts, close=True); g.fill(MEAT)
        g.smooth(pts, close=True); g.stroke(MEAT_D, 3)
        g.smooth([(-16, -4), (-4, 4), (8, -2), (18, 6)]); g.stroke(FAT, 5)
        g.circle(-10, -8, 3.5); g.fill('#FFFFFF', .5)


def flake_rain(g, t, n=26, seed=1, x0=110, x1=870, y0=560, y1=1180, a=1.0, size=1.0, speed=1.0):
    """Flakes drifting down like snow, swaying and turning."""
    if a <= 0:
        return
    R = random.Random(seed)
    for i in range(n):
        x = R.uniform(x0, x1)
        ph = (t * .16 * speed * R.uniform(.8, 1.2) + R.random()) % 1
        y = lerp(y0 - 40, y1 + 40, ph)
        sw = 22 * math.sin(t * 1.6 + i)
        flake(g, x + sw, y, size * R.uniform(.55, 1.0), .6 * math.sin(t * 1.3 + i * 2), a, i + seed)


def sky(g, top='#7A5AC0', bot='#F4B8D0'):
    """A clear daytime sky in the page's lilac-to-pink. Leaves the clip OPEN."""
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1000, [(0, top), (1, bot)]))
    clip_panel(g)


def hills(g, base, seed=2):
    R = random.Random(seed)
    for k, (col, hmax, yo) in enumerate(((HILL[0], 90, -40), (HILL[1], 70, 0))):
        pts = [(80, base + 200)]
        x = 80
        while x <= 940:
            pts.append((x, base + yo - R.uniform(.4, 1) * hmax))
            x += R.uniform(110, 170)
        pts += [(940, base + 200)]
        g.smooth(pts, close=True); g.fill(col)
    g.rrect(80, base, 840, 1200 - base, 0); g.paint(g.vgrad(base, 1180, [(0, '#5E8A50'), (1, '#3E6238')]))


def fence(g, y, x0=90, x1=890, s=1.0):
    for x in range(int(x0), int(x1) + 1, int(120 * s)):
        g.rrect(x - 7 * s, y - 70 * s, 14 * s, 74 * s, 3); g.fill(WOOD)
    for dy in (-56, -26):
        g.rrect(x0, y + dy * s, x1 - x0, 10 * s, 4); g.fill('#9A6A48')


def house(g, x, y, s=1.0):
    """A white 1870s farmhouse with a porch; (x, y) = bottom-left of the house."""
    with g.at(x, y, S(s)):
        g.shadow(170, 4, 190, 18, .3)
        g.rrect(0, -220, 300, 220, 4); g.fill('#F2ECF4')
        for k in range(8):
            g.ctx.move_to(0, -200 + k * 27); g.ctx.line_to(300, -200 + k * 27); g.stroke('#C8BED4', 2)
        g.poly([(-24, -214), (150, -330), (324, -214)]); g.fill('#6A3A4A')
        g.rrect(214, -318, 34, 70, 3); g.fill('#8A4A3A')
        for wx in (40, 190):
            g.rrect(wx, -170, 60, 70, 4); g.fill('#FFE8A0')
            g.rrect(wx, -170, 60, 70, 4); g.stroke('#5A3A4A', 5)
            g.ctx.move_to(wx + 30, -170); g.ctx.line_to(wx + 30, -100); g.stroke('#5A3A4A', 3)
        g.rrect(124, -110, 52, 110, 4); g.fill('#5A3A4A')
        # porch roof and posts
        g.poly([(-20, -128), (320, -128), (340, -100), (-40, -100)]); g.fill('#8A5A6A')
        for px in (-24, 100, 200, 316):
            g.rrect(px, -100, 10, 100, 2); g.fill('#E8E0EC')
        g.rrect(-34, -12, 368, 14, 3); g.fill('#9A7A6A')


def kettle(g, x, y, s, t, fire=True, stir=0.0):
    """A black soap kettle on a little fire, with a paddle."""
    with g.at(x, y, S(s)):
        if fire:
            g.flame(0, 0, .45, t)
            for dx in (-40, 0, 40):
                g.rrect(dx - 30, -6, 60, 14, 6); g.fill('#5A3A2A')
        g.ellipse(0, -70, 72, 62); g.paint(g.rgrad(-20, -90, 90, [(0, '#5A5266'), (1, '#16121E')]))
        g.ellipse(0, -118, 66, 16); g.fill('#26202E')
        g.ellipse(0, -118, 54, 11); g.fill('#E8DCC0')
        for dx in (-50, 50):
            g.ctx.move_to(dx, -30); g.ctx.line_to(dx * 1.1, 0); g.stroke('#16121E', 7)
        with g.at(10, -118, 1, rot=.5 + .25 * math.sin(t * 3) * stir):
            g.rrect(-5, -110, 10, 120, 4); g.fill('#B88A5A')
        for k in range(3):
            ph = (t * .5 + k / 3) % 1
            g.glow(-20 + k * 20, -130 - 80 * ph, 18 + 20 * ph, '#FFFFFF', .25 * math.sin(ph * math.pi))


def woman(g, x, y, h, a=1.0, face=1, arm=0.0):
    """A faceless farm-wife silhouette: long skirt, sleeves, a bun; lilac rim; arm lifts the front arm."""
    s = h / 600
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        g.glow(0, -300, 280, '#FFFFFF', .14)
        g.poly([(-110, 0), (110, 0), (64, -300), (-64, -300)]); g.fill(SIL)
        g.rrect(-70, -470, 140, 200, 40); g.fill(SIL)
        with g.at(-70, -440, 1, rot=.12):
            g.rrect(-20, 0, 40, 200, 20); g.fill(SIL)
        with g.at(70, -440, 1, rot=-.12 - 2.0 * arm):
            g.rrect(-20, 0, 40, 200, 20); g.fill(SIL)
        g.rrect(-18, -500, 36, 40, 10); g.fill(SIL)
        g.circle(0, -550, 58); g.fill(SIL)
        g.circle(-38, -590, 30); g.fill(SIL)
        g.ctx.arc(0, -550, 58, math.pi * 1.1, math.pi * 1.9); g.stroke(LILAC, 5, .6)
        g.ctx.arc(0, -455, 72, math.pi * 1.15, math.pi * 1.85); g.stroke(LILAC, 3, .4)


def man(g, x, y, h, a=1.0, face=1, arm=0.0, hat=True):
    """A faceless 1870s man silhouette with a wide-brim hat; lilac rim."""
    s = h / 600
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        g.glow(0, -300, 280, '#FFFFFF', .14)
        for side in (-1, 1):
            g.rrect(side * 28 - 22, -250, 44, 250, 20); g.fill(SIL)
        g.rrect(-80, -470, 160, 250, 40); g.fill(SIL)
        with g.at(-84, -440, 1, rot=.15):
            g.rrect(-20, 0, 40, 200, 20); g.fill(SIL)
        with g.at(84, -440, 1, rot=-.15 - 1.9 * arm):
            g.rrect(-20, 0, 40, 200, 20); g.fill(SIL)
        g.rrect(-18, -500, 36, 40, 10); g.fill(SIL)
        g.circle(0, -550, 60); g.fill(SIL)
        if hat:
            g.ellipse(0, -598, 104, 18); g.fill(SIL)
            g.rrect(-58, -668, 116, 74, 18); g.fill(SIL)
            g.ctx.move_to(-104, -598); g.ctx.line_to(104, -598); g.stroke(LILAC, 4, .55)
        else:
            g.ctx.arc(0, -550, 60, math.pi * 1.1, math.pi * 1.9); g.stroke(LILAC, 5, .55)
        g.ctx.arc(0, -470, 80, math.pi * 1.15, math.pi * 1.85); g.stroke(LILAC, 3, .35)


def vulture(g, x, y, s, t, flap=0.0, soar=True, a=1.0, face=1, alarm=0.0, seed=0):
    """A friendly cartoon turkey vulture. soar=True: seen from below with wings in a shallow V.
    soar=False: perched side view. alarm (0..1) adds an exclamation and ruffled feathers."""
    if a <= 0:
        return
    with g.at(x, y, S(s), sx=S(s) * face, sy=S(s), alpha=a):
        if soar:
            w = math.sin(t * 6 + seed) * flap * .5
            for side in (-1, 1):
                with g.at(0, 0, 1, sx=side, sy=1):
                    with g.at(18, -4, 1, rot=-.18 + w):
                        g.smooth([(0, -12), (70, -28), (150, -26), (196, -10), (150, 10), (60, 14), (0, 10)], close=True)
                        g.fill('#2A1E2E')
                        g.smooth([(60, 6), (150, 2), (192, -8), (150, 12), (60, 14)], close=True); g.fill('#A89AB8')
                        for k in range(4):
                            g.ctx.move_to(150 + k * 10, -20 + k * 4); g.ctx.line_to(184 + k * 8, -16 + k * 6); g.stroke('#2A1E2E', 6)
            g.ellipse(0, 4, 30, 40); g.fill('#2A1E2E')
            g.poly([(-18, 36), (18, 36), (10, 66), (-10, 66)]); g.fill('#2A1E2E')
            g.circle(0, -40, 17); g.fill('#E8707A')
            g.poly([(-6, -26), (6, -26), (0, -10)]); g.fill('#F4E8D8')
        else:
            # perched, facing right
            g.ctx.move_to(-10, 70); g.ctx.line_to(-14, 100); g.stroke('#D8C8C8', 6)
            g.ctx.move_to(14, 70); g.ctx.line_to(12, 100); g.stroke('#D8C8C8', 6)
            ruff = 6 * alarm * math.sin(t * 30)
            g.smooth([(-70, 10), (-30, -50), (30, -46), (56, 0), (40, 70), (-20, 80), (-80, 60)], close=True)
            g.paint(g.lgrad(-70, -50, 50, 80, [(0, '#3A2C40'), (1, '#1E1424')]))
            g.smooth([(-60, 0), (-10, -30), (30, 0), (10, 50), (-50, 56)], close=True); g.fill('#4A3A52')
            for k in range(3):
                g.ctx.move_to(-50 + k * 18, 40 + k * 4); g.ctx.line_to(-84 - ruff + k * 10, 70 + k * 6); g.stroke('#A89AB8', 5)
            g.ctx.move_to(30, -40); g.ctx.curve_to(46, -60, 54, -66, 60, -76); g.stroke('#E8707A', 14)
            g.circle(66, -84, 24); g.fill('#E8707A')
            g.poly([(84, -90), (110, -80), (86, -72)]); g.fill('#F4E8D8')
            g.circle(70, -90, 7); g.fill('#FFFFFF')
            g.circle(72, -90, 3.5 + 1.5 * alarm); g.fill('#1A1020')
            if alarm > 0:
                with g.at(110, -150, S(out_back(alarm))):
                    g.text(0, 0, '!', 70, AMBER, outline=PLATE, ow=6)


def newspaper(g, x, y, s=1.0, rot=0.0):
    with g.at(x, y, S(s), rot=rot):
        g.shadow(10, 190, 230, 22, .3)
        g.rrect(-240, -180, 480, 360, 10); g.fill(PAPER)
        g.text(0, -132, 'THE DAILY NEWS', 28, INK)
        g.ctx.move_to(-210, -116); g.ctx.line_to(210, -116); g.stroke(INK, 3)
        g.text(0, -66, 'MEAT FALLS', 50, '#8A2A3A')
        g.text(0, -16, 'FROM THE SKY!', 50, '#8A2A3A')
        g.rrect(-210, 10, 170, 120, 6); g.fill('#D8CCB4')
        flake(g, -150, 60, 1.2, .2, 1, 3); flake(g, -95, 95, .9, -.3, 1, 4)
        for k in range(6):
            g.rrect(-20, 18 + k * 20, 230, 8, 3); g.fill('#B8AC94')


def microscope(g, x, y, s=1.0):
    with g.at(x, y, S(s)):
        g.rrect(-90, -20, 180, 30, 10); g.fill('#5A5266')
        g.rrect(-20, -200, 36, 190, 10); g.fill('#7A7290')
        with g.at(-10, -210, 1, rot=-.4):
            g.rrect(-22, -110, 44, 130, 12); g.fill('#C8C0D8')
            g.rrect(-28, -124, 56, 26, 8); g.fill('#3A3248')
        g.rrect(-70, -90, 120, 18, 4); g.fill('#3A3248')
        g.rrect(-50, -100, 80, 10, 2); g.fill('#E8F4FF', .8)
        g.circle(-10, -95, 8); g.fill(MEAT)


def jar(g, x, y, s, t, a=1.0):
    """The preserved sample: a small old glass jar with a cork, pale liquid and a pale chunk."""
    with g.at(x, y, S(s), alpha=a):
        g.shadow(0, 6, 110, 16, .35)
        g.rrect(-90, -250, 180, 250, 30); g.fill('#F4E8A8', .55)
        g.rrect(-90, -200, 180, 200, 30); g.fill('#E8D888', .55)
        bob = 5 * math.sin(t * 1.5)
        g.smooth([(-34, -110 + bob), (-6, -134 + bob), (30, -124 + bob), (40, -96 + bob), (8, -78 + bob), (-30, -84 + bob)], close=True)
        g.fill('#F4E4D8')
        g.smooth([(-24, -104 + bob), (4, -112 + bob), (26, -100 + bob)]); g.stroke('#E0B8B0', 4)
        g.rrect(-90, -250, 180, 250, 30); g.stroke('#FFFFFF', 4, .7)
        g.rrect(-64, -290, 128, 48, 10); g.fill('#B88A5A')
        g.rrect(-64, -290, 128, 12, 6); g.fill('#D8AA7A')
        g.rrect(-70, -70, 140, 54, 6); g.fill(PAPER)
        g.text(0, -48, 'BATH CO.', 20, INK, which='body')
        g.text(0, -26, '1876', 20, INK, which='body')
        g.ctx.move_to(-70, -210); g.ctx.line_to(-60, -40); g.stroke('#FFFFFF', 8, .35)


def plane(g, x, y, s, t):
    """A small cartoon propeller plane flying right."""
    with g.at(x, y, S(s)):
        g.smooth([(-120, 0), (-60, -24), (80, -22), (120, 0), (80, 20), (-60, 18)], close=True); g.fill('#F4F0F8')
        g.poly([(-110, -2), (-140, -46), (-112, -46), (-80, -10)]); g.fill(RED)
        g.rrect(-20, -6, 80, 14, 6); g.fill('#D8D0E4')
        g.poly([(-10, 4), (40, 4), (20, 56), (-6, 56)]); g.fill(RED)
        g.rrect(30, -20, 36, 14, 6); g.fill('#5CC8FF')
        g.ellipse(124, 0, 6, 40 * abs(math.sin(t * 40)) + 6); g.fill('#3A3248', .6)
        g.circle(124, 0, 6); g.fill('#3A3248')


def jerky(g, x, y, s, rot=0.0, a=1.0):
    """An individually wrapped jerky stick."""
    with g.at(x, y, S(s), rot=rot, alpha=a):
        g.rrect(-34, -12, 68, 24, 5); g.fill('#E8E4F0')
        for dx in (-34, 30):
            for k in range(4):
                g.ctx.move_to(dx, -12 + k * 8); g.ctx.line_to(dx + 4, -8 + k * 8); g.stroke('#A89AB8', 2)
        g.rrect(-24, -6, 48, 12, 4); g.fill('#9A4A3A')


def whirlwind(g, x, y, s, t, a=1.0):
    with g.at(x, y, S(s), alpha=a):
        for i in range(10):
            f = i / 9
            sway = 18 * math.sin(t * 3 + f * 3)
            g.ellipse(sway * f, -i * 34, 18 + 90 * f, 8 + 12 * f); g.stroke('#F4ECFF', 6, .35 + .5 * f)
        g.ellipse(0, 6, 60, 10); g.fill('#C8B89A', .4)


def calendar(g, x, y, s, top, big, sub):
    with g.at(x, y, S(s)):
        g.shadow(0, 130, 120, 14, .3)
        g.rrect(-120, -100, 240, 230, 18); g.fill(PAPER)
        g.rrect(-120, -100, 240, 64, 18); g.fill(RED)
        g.rrect(-120, -56, 240, 20, 0); g.fill(RED)
        for dx in (-64, 64):
            g.rrect(dx - 7, -118, 14, 38, 6); g.fill('#8A8AA8')
        g.text(0, -54, top, 34, '#FFFFFF')
        g.text(0, 60, big, 96, INK)
        g.text(0, 110, sub, 32, INK)


def sheep(g, x, y, s):
    with g.at(x, y, S(s)):
        for dx, dy, r in ((-24, 0, 26), (4, -10, 30), (30, 2, 24), (0, 14, 26)):
            g.circle(dx, dy, r)
        g.fill('#F8F4FA')
        g.ellipse(-48, -6, 16, 20); g.fill('#3A3248')
        for dx in (-20, 20):
            g.rrect(dx - 4, 26, 8, 22, 3); g.fill('#3A3248')


def deer(g, x, y, s):
    with g.at(x, y, S(s)):
        g.ellipse(0, 10, 34, 40); g.fill('#B8805A')
        g.ellipse(0, 34, 18, 14); g.fill('#E8C8A8')
        g.circle(-12, 4, 5); g.fill('#2A1A1A'); g.circle(12, 4, 5); g.fill('#2A1A1A')
        g.circle(0, 40, 6); g.fill('#2A1A1A')
        for side in (-1, 1):
            g.ellipse(side * 34, -14, 16, 8); g.fill('#B8805A')
            g.ctx.move_to(side * 14, -26); g.ctx.line_to(side * 30, -70); g.ctx.move_to(side * 24, -52); g.ctx.line_to(side * 44, -60)
            g.ctx.move_to(side * 28, -64); g.ctx.line_to(side * 22, -86)
            g.stroke('#E8D8B8', 6)


def bubble(g, x, y, w, h, text, p, size=32, tail=(-1, 1)):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.rrect(-w / 2, -h / 2, w, h, 24); g.fill(PAPER)
        tx, ty = tail
        g.poly([(tx * 30, h / 2 - 4), (tx * 70, h / 2 - 4), (tx * 50 + tx * 30, h / 2 + 40 * ty)]); g.fill(PAPER)
        g.text(0, size * .36, text, size, INK)


# ------------------------------------------------------------------ shots
def farm(g, t, horizon=900, sun=(760, 650)):
    sky(g)
    if sun:
        g.sun(sun[0], sun[1], 34, t, '#FFE08A')
    hills(g, horizon)


def s0(g, u, I):          # poster: a sunny farmyard and meat falling like snow
    farm(g, I.t, 930, sun=(800, 640))
    for k, (x, y, sc) in enumerate(((300, 650, .45), (520, 610, .38), (650, 690, .32))):
        vulture(g, x + 30 * math.sin(I.t * .5 + k * 2), y + 10 * math.cos(I.t * .5 + k), sc, I.t, .3, seed=k)
    house(g, 120, 1010, .95)
    fence(g, 1120, 90, 890, .9)
    kettle(g, 560, 1110, .9, I.t)
    woman(g, 470, 1130, 280, 1.0, 1, arm=.55)
    flake_rain(g, I.t, 30, 1, size=1.1)
    g.ctx.restore()
    label(g, 650, 790, 'KENTUCKY, 1876', prog(u, .1, .5), 300, PLATE, GREEN, 28, 58)
    hoot(g, 790, 1060, 100, I.t, 'wow', look=(-.3, -.8))


def s1(g, u, I):          # March 3, 1876, Bath County, Kentucky
    farm(g, I.t, 960, sun=(780, 640))
    house(g, 600, 1040, .6)
    fence(g, 1130, 90, 890, .8)
    # a signpost
    sp = first(I, 'bath', u)
    with g.at(680, 1150, S(.2 + .8 * out_back(sp)) if sp > 0 else .2, alpha=clamp(.2 + sp)):
        g.rrect(-10, -230, 20, 230, 4); g.fill(WOOD)
        with g.at(0, -200, 1, rot=-.04):
            g.poly([(-150, -36), (130, -36), (166, 0), (130, 36), (-150, 36)]); g.fill('#9A6A48')
            g.text(-8, 12, 'BATH COUNTY', 32, PAPER)
        with g.at(0, -120, 1, rot=.04):
            g.poly([(150, -32), (-130, -32), (-166, 0), (-130, 32), (150, 32)]); g.fill('#8A5A3E')
            g.text(8, 11, 'KENTUCKY', 32, PAPER)
    g.ctx.restore()
    calendar(g, 280, 780, S(out_back(prog(u, 0, .4))), 'MARCH', '3', '1876')


def s2(g, u, I):          # a farmer's wife was outside, making soap
    farm(g, I.t, 900, sun=(800, 640))
    house(g, 110, 1000, .9)
    fence(g, 1150, 90, 890, .8)
    kettle(g, 620, 1120, 1.15, I.t, stir=1.0)
    woman(g, 470, 1140, 330, 1.0, 1, arm=.25 + .08 * math.sin(I.t * 3))
    g.ctx.restore()
    label(g, 270, 640, 'FARMYARD', prog(u, .05, .45), 210, PLATE, '#FFFFFF', 26, 56)
    sp = I.at('soap', .6)
    if sp > 0:
        with g.at(720, 700, S(out_back(sp))):
            for k in range(3):
                g.rrect(-60 + k * 8, -10 - k * 34, 110, 40, 8); g.fill(['#F4E8C8', '#E8F4D8', '#F4D8E8'][k])
                g.rrect(-60 + k * 8, -10 - k * 34, 110, 40, 8); g.stroke('#B8A88A', 3)
            g.pill(0, 76, 220, 58, GREEN, 'MAKING SOAP', PLATE, 26)


def s3(g, u, I):          # the sky was clear and sunny
    sky(g, '#6A4AC0', '#F4C8D8')
    sp = ease(prog(u, 0, .6))
    g.sun(CX, lerp(900, 790, sp), 70, I.t, '#FFE08A')
    hills(g, 1010, 6)
    fence(g, 1150, 90, 890, .8)
    # far specks: birds circling, barely seen
    for k in range(3):
        ang = I.t * .6 + k * 2.1
        vulture(g, 690 + 70 * math.cos(ang), 660 + 20 * math.sin(ang), .16, I.t, .2, seed=k)
    g.ctx.restore()
    label(g, 260, 650, 'NO CLOUDS', first(I, 'clear', u), 220, '#FFFFFF', PLATE, 28, 58)
    label(g, CX, 1100, 'CLEAR & SUNNY', I.at('sunny', .5), 300, AMBER, PLATE, 30, 62)


def s4(g, u, I):          # then flakes drifted down, like snow
    farm(g, I.t, 920, sun=(800, 640))
    house(g, 110, 1010, .85)
    kettle(g, 640, 1120, .9, I.t)
    woman(g, 480, 1140, 300, 1.0, 1, arm=.75 * ease(prog(I.t, I.start, I.start + 1.2)))
    fp = clamp((I.t - I.start + .6) / 1.2)
    flake_rain(g, I.t, 24, 4, y0=560, y1=lerp(700, 1180, fp), a=fp, size=.9)
    g.ctx.restore()
    sp = I.at('snow', .6)
    if sp > 0:
        with g.at(270, 680, S(out_back(sp))):
            g.rrect(-140, -50, 280, 100, 24); g.fill(PLATE, .9)
            g.star(-80, 0, 30, '#FFFFFF', .95, n=6, inner=.35)
            g.text(30, 12, 'SNOW?', 36, '#FFFFFF')


def s5(g, u, I):          # but it wasn't snow. it was meat.
    panel_card(g, '#3A2266')
    g.rrect(110, 1000, 760, 150, 0); g.paint(g.vgrad(1000, 1150, [(0, '#5E8A50'), (1, '#3E6238')]))
    for k in range(14):
        R = random.Random(k)
        g.ctx.move_to(130 + k * 54, 1000); g.ctx.line_to(140 + k * 54 + R.uniform(-8, 8), 980); g.stroke('#7AAA6A', 4)
    # one big flake falls and lands; the magnifier reveals what it is
    land = ease(prog(I.t, I.start, I.start + 1.0))
    flake(g, CX, lerp(640, 960, land), 3.2, .3 * (1 - land), 1, 7)
    flake_rain(g, I.t, 10, 9, y1=1000, a=.8, size=.7)
    mp = I.at('meat', .6)
    if mp > 0:
        with g.at(CX + 150, 860, S(out_back(mp)), rot=-.3):
            g.circle(0, 0, 110); g.stroke('#E8E0F8', 18)
            g.circle(0, 0, 110); g.fill('#FFFFFF', .15)
            g.rrect(90, -14, 150, 28, 12); g.fill(WOOD)
    snow = first(I, 'wasn', u)
    if snow > 0 and mp < 1:
        g.star(260, 720, 50, '#FFFFFF', .9 * (1 - mp), n=6, inner=.35)
        g.cross(260, 720, 1.4, RED)
    g.ctx.restore()
    label(g, 260, 660, 'NOT SNOW', snow, 210, '#FFFFFF', PLATE, 28, 58)
    stamp(g, 690, 690, 'MEAT!', mp, RED, 240, 52)


def s6(g, u, I):          # pieces about two inches wide covered a patch a hundred yards long
    panel_card(g, '#2E1A56')
    # a field from above with a dashed strip full of flakes
    g.rrect(110, 780, 760, 370, 0); g.fill('#4E7A44')
    for k in range(9):
        g.ctx.move_to(110, 800 + k * 42); g.ctx.line_to(870, 800 + k * 42); g.stroke('#5E8A50', 6, .7)
    sp = ease(prog(I.t, I.word('covered') - .3, I.word('hundred') + .3))
    x0, x1 = 150, lerp(150, 830, sp)
    g.rrect(150, 860, x1 - x0, 220, 12); g.fill(MEAT, .14)
    g.rrect(150, 860, 680, 220, 12); g.stroke('#FFFFFF', 4, .7, dash=[16, 12])
    R = random.Random(12)
    for i in range(46):
        fx, fy = R.uniform(170, 810), R.uniform(880, 1060)
        if fx < x1:
            flake(g, fx, fy, R.uniform(.45, .7), R.uniform(-1, 1), 1, i)
    # ruler inset: a flake about two inches wide
    ip = first(I, 'pieces', u)
    with g.at(300, 680, S(out_back(ip)) if ip > 0 else .001):
        g.rrect(-170, -70, 340, 140, 20); g.fill(PAPER)
        flake(g, -60, -10, 2.0, .1, 1, 5)
        g.rrect(-120, 30, 140, 22, 3); g.fill('#E8C86A')
        for k in range(9):
            g.ctx.move_to(-120 + k * 17.5, 30); g.ctx.line_to(-120 + k * 17.5, 30 + (14 if k % 4 == 0 else 8)); g.stroke(INK, 2)
        g.text(90, 16, '~2 IN', 40, INK)
    g.ctx.restore()
    label(g, 640, 690, '~100 YARDS LONG', I.at('hundred', .5), 320, GREEN, PLATE, 28, 60)


def s7(g, u, I):          # two brave men tasted it, and guessed mutton or venison
    farm(g, I.t, 930, sun=(820, 640))
    fence(g, 1060, 90, 890, .7)
    man(g, 300, 1150, 330, 1.0, 1, arm=.55 + .1 * math.sin(I.t * 4))
    man(g, 640, 1150, 320, 1.0, -1, arm=.4)
    # the tasted flake on a fork in the first man's raised hand
    with g.at(395, 805):
        g.ctx.move_to(0, 40); g.ctx.line_to(0, -10); g.stroke('#C8C8D8', 5)
        flake(g, 0, -20, .8, .2, 1, 2)
    g.ctx.restore()
    tp = first(I, 'tasted', u)
    label(g, CX, 1110, 'THEY TASTED IT', tp, 300, AMBER, PLATE, 28, 58)
    mp = I.at('mutton', .6)
    bubble(g, 230, 680, 260, 90, 'MUTTON?', mp, 34, (1, 1))
    vp = I.at('venison', .6)
    bubble(g, 730, 680, 280, 90, 'VENISON?', vp, 34, (-1, 1))
    if mp > 0:
        with g.at(150, 790, S(out_back(mp))):
            sheep(g, 0, 0, .9)
    if vp > 0:
        with g.at(830, 800, S(out_back(vp))):
            deer(g, 0, 0, .8)


def s8(g, u, I):          # people had wild ideas: a sign? a hoax? space meat?
    panel_card(g, '#241048')
    newspaper(g, CX, 800, .95, -.04 + .02 * math.sin(I.t * 2))
    g.ctx.restore()
    for k, (x, y, text, stem, w) in enumerate(((240, 1060, 'A SIGN?', 'sign', 210),
                                               (CX, 1060, 'A HOAX?', 'hoax', 210),
                                               (740, 1060, 'SPACE MEAT?', 'space', 260))):
        p = I.at(stem, .5)
        if p < 1:
            g.rrect(x - w / 2, y - 34, w, 68, 34); g.stroke(LILAC, 3, .4, dash=[10, 8])
        label(g, x, y, text, p, w, [AMBER, '#FFFFFF', GREEN][k], PLATE, 28, 68)
    sp = I.at('space', .8)
    if sp > 0:
        with g.at(760, 700, S(out_back(sp))):
            g.circle(0, 0, 50); g.fill('#7A5AC0')
            g.ellipse(0, 0, 86, 16); g.stroke(AMBER, 6)
            flake(g, 70, -50, .9, .5, 1, 6)
            flake(g, -70, 50, .7, -.4, 1, 8)


def s9(g, u, I):          # scientists studied samples. it really was animal tissue.
    panel_card(g, '#2A1656')
    man(g, 250, 1150, 330, 1.0, 1, arm=.3, hat=False)
    microscope(g, 470, 1130, 1.3)
    vp = ease(first(I, 'samples', u, .8))
    with g.at(690, 820, S(.2 + .8 * vp)):
        g.circle(0, 0, 150); g.fill('#FBE8EC')
        g.ctx.save(); g.circle(0, 0, 150); g.ctx.clip()
        for k in range(9):
            y = -140 + k * 34
            g.rrect(-170, y, 340, 26, 12); g.fill('#F4A0AE')
            for j in range(12):
                g.ctx.move_to(-160 + j * 28, y + 3); g.ctx.line_to(-160 + j * 28, y + 23); g.stroke('#D8707E', 2)
        g.ctx.restore()
        g.circle(0, 0, 150); g.stroke('#3A3248', 14)
    g.ctx.move_to(520, 900); g.ctx.line_to(560, 860); g.stroke('#FFFFFF', 3, .5 * vp, dash=[8, 8])
    g.ctx.restore()
    label(g, 300, 660, 'LAB TESTS', prog(u, 0, .4), 200, PLATE, '#FFFFFF', 26, 56)
    tp = I.at('tissue', .6)
    if tp > 0:
        with g.at(690, 1060, S(out_back(tp))):
            g.pill(0, 0, 330, 70, GREEN, 'ANIMAL TISSUE', PLATE, 30)
            g.check(-190, -4, .9, GREEN)


def s10(g, u, I):         # so what was it? the favorite answer is vultures
    panel_card(g, '#2E1A5A')
    # a police-lineup wall with height lines
    for k in range(7):
        y = 640 + k * 70
        g.ctx.move_to(110, y); g.ctx.line_to(870, y); g.stroke('#E8E0F8', 2, .35)
        g.text(150, y - 8, f'{7 - k} FT', 18, '#E8E0F8', a=.5)
    # three dim slots; the vulture pops into the middle one
    for k, x in enumerate((260, CX, 720)):
        g.rrect(x - 70, 1040, 140, 50, 8); g.fill(PAPER, .9)
        g.text(x, 1078, str(k + 1), 34, INK)
        if k != 1:
            g.qmark(x, 900, 120, LILAC, .35)
    vp = I.at('vultures', .7)
    if vp < 1:
        g.qmark(CX, 900, 140, AMBER, .5 * (1 - vp))
    with g.at(CX, 900 - 120 * (1 - ease(vp)), S(vp), alpha=clamp(vp * 2)):
        vulture(g, -20, 0, 1.2, I.t, soar=False)
    g.ctx.restore()
    label(g, CX, 660, 'WHAT WAS IT?', first(I, 'what', u), 280, '#FFFFFF', PLATE, 30, 62)
    stamp(g, CX, 1130, 'TOP SUSPECT', I.at('vultures', .5), GREEN, 330, 38, rot=-.04)


def branch(g, y):
    g.smooth([(90, y + 20), (300, y), (600, y + 8), (900, y - 10)]); g.stroke('#5A3A2A', 26)
    g.smooth([(400, y + 4), (480, y - 50), (520, y - 70)]); g.stroke('#5A3A2A', 12)


def s11(g, u, I):         # a startled vulture can throw up its last meal
    farm(g, I.t, 1000, sun=(800, 640))
    branch(g, 900)
    al = first(I, 'startled', u)
    vulture(g, 450, 820, 1.3, I.t, soar=False, alarm=al)
    # a few flakes simply drop from under the bird: no mouths, no mess
    dp = prog(I.t, I.word('meal') - .4, I.word('meal') + 1.0)
    for k in range(4):
        f = clamp(dp * 1.4 - k * .15)
        if f > 0:
            flake(g, 440 + k * 22 - 30, lerp(940, 1150, ease(f)), .7, f * 3 + k, 1, k)
    g.ctx.restore()
    label(g, 250, 660, 'STARTLED!', al, 220, AMBER, PLATE, 30, 60)
    mp = I.at('meal', .6)
    if mp > 0:
        with g.at(700, 1060, S(out_back(mp))):
            g.pill(0, 0, 300, 66, '#FFFFFF', 'BYE, LUNCH!', PLATE, 30)


def s12(g, u, I):         # to lighten its load and take off fast
    farm(g, I.t, 1040, sun=(220, 650))
    rise = ease(prog(I.t, I.start + .2, I.start + 3.0))
    vx, vy = lerp(330, 640, rise), lerp(1000, 720, rise)
    vulture(g, vx, vy, .9, I.t, 1.0, seed=2)
    # the heavy 'LUNCH' weight drops away
    wp = clamp((I.t - I.start) / 1.4)
    with g.at(lerp(330, 300, wp), lerp(1060, 1180, ease(wp) ** 2), .8, rot=.3 * wp):
        g.poly([(-50, 40), (50, 40), (34, -30), (-34, -30)]); g.fill('#5A5266')
        g.ctx.arc(0, -40, 18, math.pi, 0); g.stroke('#5A5266', 10)
        g.text(0, 22, 'LUNCH', 24, '#FFFFFF')
    for k in range(4):
        g.arrow(vx - 140 + k * 10, vy + 80 + k * 20, vx - 60 + k * 10, vy + 10 + k * 20, '#FFFFFF', 4, 16, .5 * rise)
    g.ctx.restore()
    label(g, 270, 660, 'LIGHTER LOAD', first(I, 'lighten', u), 270, GREEN, PLATE, 28, 60)
    label(g, 680, 1110, 'FAST TAKEOFF', I.at('fast', .5), 270, AMBER, PLATE, 28, 60)


def s13(g, u, I):         # and when one does, the rest may follow
    farm(g, I.t, 1080, sun=(820, 640))
    house(g, 140, 1150, .5)
    birds = [(250, 760), (390, 700), (520, 760), (650, 690), (770, 770)]
    go = clamp((I.t - I.word('one')) / max(.6, I.word('follow') + .3 - I.word('one')))
    for k, (x, y) in enumerate(birds):
        vulture(g, x + 14 * math.sin(I.t + k), y, .4, I.t, .5, seed=k)
        f = clamp(go * 1.6 - k * .15)
        if f > 0:
            # a ring shows which bird is going, then flakes drift down under it
            g.circle(x, y, 60 + 40 * f); g.stroke(GREEN, 4, .6 * (1 - f))
            R = random.Random(k)
            for j in range(4):
                ph = (f * .9 + j * .2) % 1
                flake(g, x + R.uniform(-40, 40), y + 70 + ph * 320, .55, I.t + j, math.sin(ph * math.pi) * clamp(f * 3), j + k)
    g.ctx.restore()
    label(g, 260, 1120, 'ONE GOES...', first(I, 'one', u), 230, '#FFFFFF', PLATE, 26, 56)
    label(g, 690, 1120, '...THE REST FOLLOW', I.at('rest', .5), 330, GREEN, PLATE, 26, 56)


def s14(g, u, I):         # not everyone agrees. some think a whirlwind carried it in.
    farm(g, I.t, 960, sun=None)
    wp = first(I, 'whirlwind', u, .8)
    whirlwind(g, 620, 1150, S(1.0 + .45 * ease(wp)), I.t, clamp(.8 + wp))
    # flakes ride round the funnel
    for k in range(8):
        ang = I.t * 3 + k * math.tau / 8
        h = (k * 40 + (I.t - I.start) * 60) % 320
        flake(g, 600 + math.cos(ang) * (30 + h * .3), 1120 - h, .55, ang, .5 + .45 * wp, k)
    g.ctx.restore()
    with g.at(290, 700, S(out_back(prog(u, 0, .4)))):
        g.rrect(-150, -60, 300, 120, 20); g.fill(PAPER)
        for k, dx in enumerate((-70, 0, 70)):
            g.circle(dx, -6, 26); g.fill(SIL)
        g.check(-70, 40, .5, '#3AA86A'); g.cross(0, 40, .4, RED); g.qmark(70, 46, 40, AMBER)
    label(g, 290, 800, 'NOT EVERYONE AGREES', prog(u, .1, .5), 360, '#FFFFFF', PLATE, 24, 54)
    label(g, 690, 660, 'A WHIRLWIND?', I.at('whirlwind', .5), 270, AMBER, PLATE, 30, 62)


def s15(g, u, I):         # a jar thought to hold some still sits at a Kentucky university
    panel_card(g, '#2A1656')
    g.glow(CX, 860, 300, '#FFF4C8', .25)
    g.poly([(CX - 70, 590), (CX + 70, 590), (CX + 260, 1000), (CX - 260, 1000)]); g.fill('#FFF4C8', .08)
    g.rrect(140, 1000, 700, 40, 8); g.fill('#7A5A4A')
    g.rrect(140, 1040, 700, 110, 0); g.fill('#4A3040')
    jar(g, CX, 1000, S(.7 + .3 * ease(prog(u, 0, .3))), I.t)
    g.ctx.restore()
    label(g, 260, 660, 'THE LAST SAMPLE?', first(I, 'jar', u), 300, GREEN, PLATE, 28, 60)
    up = I.at('university', .5)
    label(g, CX, 1100, 'TRANSYLVANIA UNIVERSITY', up, 460, PAPER, PLATE, 28, 60)
    if up > 0:
        with g.at(740, 700, S(out_back(up))):
            g.pill(0, 0, 220, 56, LILAC, 'LEXINGTON, KY', PLATE, 24)


def s16(g, u, I):         # and for its 150th birthday this year
    farm(g, I.t, 1010, sun=(820, 640))
    # bunting across the sky
    g.smooth([(90, 640), (300, 690), (490, 700), (680, 690), (890, 640)]); g.stroke('#FFFFFF', 3, .7)
    for k in range(13):
        x = 120 + k * 60
        y = 650 + 50 * math.sin(k / 12 * math.pi)
        g.poly([(x - 20, y), (x + 20, y), (x, y + 40)]); g.fill([GREEN, AMBER, LILAC, RED][k % 4])
    cp = first(I, 'hundred', u, .5)
    with g.at(CX, 1110, S(.3 + .7 * out_back(cp)) if cp > 0 else .3):
        g.rrect(-200, -120, 400, 120, 20); g.fill('#F4D8E8')
        g.rrect(-200, -120, 400, 30, 14); g.fill(PAPER)
        g.rrect(-150, -220, 300, 104, 18); g.fill('#F4D8E8')
        g.rrect(-150, -220, 300, 26, 12); g.fill(PAPER)
        g.text(0, -40, '150', 70, MEAT_D)
        for k in range(5):
            x = -100 + k * 50
            g.rrect(x - 6, -270, 12, 52, 4); g.fill(['#FFFFFF', LILAC][k % 2])
            g.flame(x, -272, .14, I.t + k)
    bp = I.at('birthday', .6)
    for k, (x, y, c) in enumerate(((200, 830, RED), (780, 820, GREEN), (250, 960, AMBER), (740, 950, LILAC))):
        if bp > 0:
            yy = y - 30 * ease(bp) + 8 * math.sin(I.t * 2 + k)
            g.ctx.move_to(x, yy + 50); g.ctx.line_to(x + 6, yy + 130); g.stroke('#FFFFFF', 2, .6 * bp)
            g.ellipse(x, yy, 36 * bp, 46 * bp); g.fill(c, .9)
    g.ctx.restore()
    label(g, CX, 780, 'HAPPY 150TH!', bp, 300, AMBER, PLATE, 32, 64)


def s17(g, u, I):         # a plane dropped 1,876 pieces of beef jerky!
    farm(g, I.t, 1050, sun=None)
    # a little crowd of faceless figures
    for k in range(9):
        x = 140 + k * 88
        g.circle(x, 1110, 22); g.fill(SIL)
        g.rrect(x - 26, 1130, 52, 60, 18); g.fill(SIL)
    fly = clamp((I.t - I.start) / 3.6)
    px = lerp(-40, 1020, fly)
    plane(g, px, 750, .8, I.t)
    R = random.Random(3)
    for i in range(28):
        dx = R.uniform(-600, 0)
        x0 = px + dx
        age = -dx / 300
        if age > 0 and x0 > 100:
            y = 790 + age * 200 + 40 * math.sin(age * 3 + i)
            if y < 1120:
                jerky(g, x0 + 20 * math.sin(I.t * 2 + i), y, .7, math.sin(I.t * 2 + i) * .6, 1)
    g.ctx.restore()
    cp = ease(clamp((I.t - I.word('eighteen')) / max(.3, I.word('pieces') - I.word('eighteen'))))
    if I.t >= I.word('eighteen') - .05:
        with g.at(CX, 900, S(out_back(prog(I.t, I.word('eighteen') - .05, I.word('eighteen') + .35)))):
            g.rrect(-200, -60, 400, 120, 26); g.fill(PLATE, .92)
            g.text(0, 30, f'{int(round(lerp(0, 1876, cp))):,}', 80, GREEN)
    label(g, CX, 990, 'PIECES OF BEEF JERKY', I.at('jerky', .5), 400, AMBER, PLATE, 28, 60)
    label(g, 250, 625, 'BY PLANE', first(I, 'plane', u), 190, '#FFFFFF', PLATE, 26, 54)


def s18(g, u, I):         # so, vultures, wind, or something stranger?
    panel_card(g, '#241048')
    cards = [(250, 850, 'VULTURES', 'vultures'), (490, 850, 'WIND', 'wind'), (730, 850, 'STRANGER?', 'stranger')]
    for k, (x, y, name, stem) in enumerate(cards):
        p = first(I, stem, u)
        if p < 1:
            g.rrect(x - 110, y - 160, 220, 320, 24); g.stroke(LILAC, 3, .35, dash=[12, 10])
        if p > 0:
            with g.at(x, y, S(out_back(p))):
                g.rrect(-110, -160, 220, 320, 24); g.paint(g.vgrad(-160, 160, [(0, '#7A5AC0'), (1, '#F4B8D0')]))
                g.rrect(-110, -160, 220, 320, 24); g.stroke(LILAC, 4, .8)
                if k == 0:
                    vulture(g, 0, -30, .45, I.t, .4)
                elif k == 1:
                    whirlwind(g, 0, 70, .5, I.t)
                    flake(g, 20 * math.sin(I.t * 3), -30, .6, I.t * 2, 1, 3)
                else:
                    g.qmark(0, -20, 130, AMBER, .95)
                    flake(g, 50, -100, .6, I.t, 1, 4)
                g.pill(0, 118, 190, 50, PLATE, name, '#FFFFFF', 24)
    g.ctx.restore()
    hoot(g, 760, 1150, 96, I.t, 'think', look=(-.6, -.3))
    label(g, 330, 1090, 'YOUR GUESS?', I.at('stranger', .5), 260, GREEN, PLATE, 30, 62)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18])}
