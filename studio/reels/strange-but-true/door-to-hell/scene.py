"""Strange But True #9: The Door to Hell. Visual zone y 520-1180, centre x 490.
The origin story is disputed: the 1971 version is shown as a legend, the geologists' version as the other story.
Real people appear only as faceless silhouettes."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, shade, mix

CX = 490
GREEN = '#39FF88'
LILAC = '#B48CFF'
SAND, SAND_D = '#7A4E5E', '#3A2238'
DUNE, DUNE_D = '#5E3A52', '#2A1630'
FIRE = '#FF7A1A'
EMBER = '#FFB14A'
PLATE = '#2A1352'
NIGHT = '#1A0B34'


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


# ------------------------------------------------------------------ helpers
def sky(g, x=60, y=560, w=860, h=620, r=36):
    g.rrect(x, y, w, h, r); g.paint(g.vgrad(y, y + h, [(0, '#2A1450'), (.7, '#4A2448'), (1, '#6A3040')]))
    R = random.Random(5)
    for k in range(24):
        g.circle(x + R.uniform(20, w - 20), y + R.uniform(15, h * .45), R.uniform(1.5, 3.2)); g.fill('#FFFFFF', R.uniform(.35, .8))


def dunes(g, y, x0=60, x1=920, bottom=1180):
    g.ctx.move_to(x0, y + 30)
    g.ctx.curve_to(x0 + 160, y - 60, x0 + 300, y - 40, x0 + 420, y + 10)
    g.ctx.curve_to(x0 + 540, y + 50, x0 + 680, y - 70, x1, y + 0)
    g.ctx.line_to(x1, bottom); g.ctx.line_to(x0, bottom); g.ctx.close_path()
    g.paint(g.vgrad(y - 70, bottom, [(0, DUNE), (1, DUNE_D)]))
    g.ctx.move_to(x0, y + 120)
    g.ctx.curve_to(x0 + 250, y + 70, x0 + 520, y + 150, x1, y + 90)
    g.ctx.line_to(x1, bottom); g.ctx.line_to(x0, bottom); g.ctx.close_path()
    g.paint(g.vgrad(y + 70, bottom, [(0, SAND), (1, SAND_D)]))


def crater(g, x, y, rx, ry, t, heat=1.0, nflames=16, seed=3):
    """A round pit seen at an angle, glowing from inside with small flames on its walls."""
    g.glow(x, y - ry, rx * 1.6, FIRE, .35 * heat)
    g.ellipse(x, y + 8, rx + 26, ry + 14); g.fill('#2A1420')
    g.ellipse(x, y, rx, ry); g.paint(g.rgrad(x, y + ry * .3, rx, [(0, mix('#3A1A1A', '#FFD27A', heat)), (.5, mix('#2A1218', FIRE, heat * .8)), (1, '#1A0A10')]))
    g.ctx.save(); g.ellipse(x, y, rx, ry); g.ctx.clip()
    R = random.Random(seed)
    for k in range(nflames):
        a = R.uniform(0, math.tau)
        rr = R.uniform(.45, .92)
        fx = x + math.cos(a) * rx * rr
        fy = y + math.sin(a) * ry * rr + ry * .25
        s = R.uniform(.12, .22) * (rx / 260) * (.4 + .6 * heat)
        if heat > .05:
            g.flame(fx, fy, s, t + k * .7, a=min(1, .3 + heat))
    g.ctx.restore()
    g.ellipse(x, y, rx, ry); g.stroke('#FFB070', 4, .35 * heat)
    # heat shimmer
    for k in range(4):
        f = (t * .3 + k / 4) % 1
        g.ctx.move_to(x - rx * .5 + k * rx * .3, y - ry - f * 160)
        g.ctx.curve_to(x - rx * .4 + k * rx * .3, y - ry - f * 160 - 30, x - rx * .6 + k * rx * .3, y - ry - f * 160 - 60,
                       x - rx * .5 + k * rx * .3, y - ry - f * 160 - 90)
        g.stroke(EMBER, 4, .25 * heat * (1 - f))


def silhouette(g, x, y, h, col='#140818', a=1.0, helmet=False, suit=False):
    """Faceless rounded figure, feet at (x, y)."""
    s = h / 600
    with g.at(x, y, S(s), alpha=a):
        body = '#C8CCD8' if suit else col
        for side in (-1, 1):
            g.rrect(side * 36 - 26, -270, 52, 270, 26); g.fill(shade(body, -.2) if suit else col)
        g.rrect(-95, -470, 190, 240, 70); g.fill(body)
        for side in (-1, 1):
            with g.at(side * 92, -440, 1, rot=side * .2):
                g.rrect(-22, 0, 44, 200, 22); g.fill(body)
        g.circle(0, -560, 74); g.fill(body)
        if suit:
            g.rrect(-52, -600, 104, 70, 30); g.fill('#E8B04A')
            g.rrect(-52, -600, 104, 70, 30); g.stroke('#6A6E80', 6)
        if helmet:
            g.ctx.arc(0, -585, 80, math.pi, 2 * math.pi); g.ctx.close_path(); g.fill('#E8B04A')
            g.rrect(-100, -592, 200, 16, 8); g.fill('#E8B04A')


def derrick(g, x, y, s, rot=0.0):
    """A lattice drilling tower, base centre at (x, y)."""
    with g.at(x, y, S(s), rot=rot):
        g.ctx.move_to(-80, 0); g.ctx.line_to(-14, -360); g.ctx.line_to(14, -360); g.ctx.line_to(80, 0)
        g.stroke('#C8C0D8', 10)
        for k in range(6):
            y0 = -k * 60; y1 = -(k + 1) * 60
            w0 = lerp(80, 14, k / 6); w1 = lerp(80, 14, (k + 1) / 6)
            g.ctx.move_to(-w0, y0); g.ctx.line_to(w1, y1); g.ctx.move_to(w0, y0); g.ctx.line_to(-w1, y1)
            g.ctx.move_to(-w1, y1); g.ctx.line_to(w1, y1)
            g.stroke('#A89CC0', 5)
        g.rrect(-110, -8, 220, 22, 6); g.fill('#8A7EA8')
        g.rrect(-20, -380, 40, 26, 4); g.fill('#E8B04A')


def pill(g, x, y, w, text, p, size=34, col=PLATE, tcol=GREEN, h=70):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, h, col, text, tcol, size)


def card(g, x, y, w, h, p, border=GREEN):
    """Pop-in card; returns a context to draw inside (origin at card centre)."""
    return g.at(x, y, S(out_back(p)))


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a glowing crater in a night desert
    sky(g)
    g.moon(220, 640, 32)
    dunes(g, 860)
    crater(g, 500, 1000, 290, 95, I.t)
    silhouette(g, 260, 1005, 120)
    mascots.draw(g, 'hoot', 810, 830, 170, I.t, 'wow' if u > 1.2 else 'idle', look=(-1, .4))


def s1(g, u, I):          # "the Door to Hell": a sign by the glowing pit
    sky(g)
    dunes(g, 880)
    crater(g, 560, 1040, 250, 80, I.t, nflames=12)
    with g.at(250, 1080, 1, rot=-.05):
        g.rrect(-10, -260, 20, 260, 6); g.fill('#6A4A3A')
    with g.at(250, 820, S(out_back(I.at('door', .5))), rot=-.05):
        g.rrect(-170, -60, 340, 120, 14); g.fill('#8A5A3A')
        g.rrect(-170, -60, 340, 120, 14); g.stroke('#4A2A1A', 6)
        g.text(0, 2, 'DOOR', 40, '#FFE7C8')
        g.text(0, 46, 'TO HELL', 40, EMBER)


def s2(g, u, I):          # where: a signpost in the Karakum Desert, Turkmenistan
    sky(g)
    dunes(g, 900)
    g.rrect(CX - 12, 700, 24, 440, 8); g.fill('#6A4A3A')
    for k, (txt, dy, d, w, word) in enumerate((('TURKMENISTAN', 760, 1, 400, 'turkmenistan'), ('KARAKUM DESERT', 880, -1, 420, 'desert'))):
        p = I.at(word, .5) if word != 'desert' else I.at('desert', .5)
        with g.at(CX, dy, S(out_back(p))):
            x0 = 0 if d > 0 else -w
            pts = [(x0, -42), (x0 + w - 40, -42), (x0 + w, 0), (x0 + w - 40, 42), (x0, 42)] if d > 0 else \
                  [(0, -42), (-w + 40, -42), (-w, 0), (-w + 40, 42), (0, 42)]
            g.poly(pts); g.fill('#E8D2B0')
            g.poly(pts); g.stroke('#6A4A3A', 5)
            g.text((x0 + w / 2 - 10) if d > 0 else (-w / 2 + 10), 13, txt, 34, '#3A2238')
    g.text(CX, 1150, 'CENTRAL ASIA', 30, LILAC, which='body')


def s3(g, u, I):          # size: a cross-section with 225 ft across and about 100 ft down
    g.rrect(60, 560, 860, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#2A1450'), (1, '#1A0B34')]))
    top = 760
    g.ctx.move_to(60, top); g.ctx.line_to(240, top)
    g.ctx.curve_to(260, 900, 300, 1040, 360, 1060); g.ctx.line_to(620, 1060)
    g.ctx.curve_to(680, 1040, 720, 900, 740, top); g.ctx.line_to(920, top)
    g.ctx.line_to(920, 1180); g.ctx.line_to(60, 1180); g.ctx.close_path()
    g.paint(g.vgrad(top, 1180, [(0, SAND), (1, SAND_D)]))
    g.ctx.move_to(240, top); g.ctx.curve_to(260, 900, 300, 1040, 360, 1060); g.ctx.line_to(620, 1060)
    g.ctx.curve_to(680, 1040, 720, 900, 740, top); g.stroke(FIRE, 8, .8)
    R = random.Random(2)
    for k in range(9):
        x = R.uniform(320, 660)
        g.flame(x, 1062, .16, I.t + k, .9)
    p = ease(prog(I.t, I.word('two'), I.word('wide')))
    g.ctx.move_to(CX - 250 * p, 700); g.ctx.line_to(CX + 250 * p, 700); g.stroke(GREEN, 6)
    if p > .05:
        g.arrow(CX, 700, CX - 250 * p, 700, GREEN, 6, 22)
        g.arrow(CX, 700, CX + 250 * p, 700, GREEN, 6, 22)
    pill(g, CX, 640, 230, '~225 FT', I.at('wide', .4), 36)
    q = ease(prog(I.t, I.word('deep') - .7, I.word('deep')))
    g.ctx.move_to(820, top); g.ctx.line_to(820, lerp(top, 1060, q)); g.stroke(LILAC, 6)
    if q > .05:
        g.arrow(820, top, 820, lerp(top, 1060, q), LILAC, 6, 22)
    pill(g, 820, 1120, 200, '~100 FT', I.at('deep', .4), 34, tcol=LILAC)


def s4(g, u, I):          # thousands of small flames on the walls (close-up)
    g.rrect(60, 560, 860, 620, 36); g.paint(g.rgrad(CX, 1000, 600, [(0, '#5A2018'), (1, '#1A0A10')]))
    g.ctx.save(); g.rrect(60, 560, 860, 620, 36); g.ctx.clip()
    R = random.Random(11)
    n = int(14 + 46 * prog(I.t, I.word('thousands') - .3, I.word('walls')))
    for k in range(60):
        if k >= n:
            break
        x = R.uniform(90, 890); y = R.uniform(640, 1160)
        g.flame(x, y, R.uniform(.16, .3), I.t + k * .37)
    g.ctx.restore()
    pill(g, CX, 640, 380, 'THOUSANDS OF FLAMES', I.at('thousands', .5), 28)


def s5(g, u, I):          # how did it start? an old storybook opens
    g.glow(CX, 860, 360, FIRE, .25)
    p = ease(prog(I.t, I.word('story') - .4, I.word('story') + .5))
    with g.at(CX, 880, 1):
        g.shadow(0, 230, 330, 30, .35)
        g.rrect(-360, -220, 720, 440, 24); g.fill('#5A2A1A')
        w = lerp(30, 330, p)
        for side in (-1, 1):
            g.ctx.move_to(0, -200); g.ctx.curve_to(side * w * .4, -220, side * w * .8, -210, side * w, -200)
            g.ctx.line_to(side * w, 200); g.ctx.curve_to(side * w * .8, 190, side * w * .4, 200, 0, 210); g.ctx.close_path()
            g.fill('#F3E6CC')
        if p > .6:
            a = (p - .6) / .4
            g.text(-165, -60, 'THE', 40, '#5A2A1A', a=a)
            g.text(-165, -6, 'STORY', 40, '#5A2A1A', a=a)
            g.flame(165, 60, .55, I.t, a)
            for k in range(4):
                g.rrect(-290, 50 + k * 34, 250, 10, 5); g.fill('#C8B8A0', a)
    pill(g, 760, 630, 140, '?', I.at('start', .4), 60, h=110)


def s6(g, u, I):          # 1971: a Soviet gas rig drills, the ground caves in
    sky(g)
    dunes(g, 900)
    cave = ease(prog(I.t, I.word('ground') - .1, I.word('cave') + .6))
    if cave > 0:
        g.ellipse(CX, 1040, 260 * cave + 1, 80 * cave + 1); g.fill('#140810')
    derrick(g, CX, 1030 + 80 * cave, 1.05, rot=.5 * cave)
    if cave > .1:
        g.smoke(CX, 1000, I.t, 1.2, '#C8B8A0', .35 * cave, seed=4)
    drill = prog(I.t, I.word('drillers') - .3, I.word('drillers') + .3) * (1 - cave)
    if drill > 0:
        for k in range(3):
            g.ctx.new_sub_path(); g.ctx.arc(CX, 1040, 40 + k * 30 + 6 * math.sin(I.t * 20), math.pi * 1.1, math.pi * 1.9)
            g.stroke('#FFFFFF', 4, .5 * drill)
    pill(g, 230, 650, 230, '1971', I.at('nineteen', .5), 44)
    pill(g, 230, 740, 260, 'THE LEGEND', I.at('soviet', .5), 26, col='#1E0B3F', tcol='#FFFFFF', h=56)


def s7(g, u, I):          # they set it on fire
    sky(g)
    dunes(g, 900)
    lit = I.at('fire', .5)
    crater(g, CX, 1040, 270, 85, I.t, heat=max(.02, lit), nflames=12)
    if lit < 1:
        t0 = I.word('set') - .3
        f = prog(I.t, t0, I.word('fire'))
        x = lerp(220, CX, f); y = lerp(760, 1020, f) - 120 * math.sin(f * math.pi)
        with g.at(x, y, 1, rot=f * 6):
            g.rrect(-8, -50, 16, 80, 6); g.fill('#8A5A3A')
            g.flame(0, -46, .35, I.t)
    pill(g, 740, 660, 260, 'GAS LEAK', I.at('gas', .5) * (1 - lit), 30, col='#1E0B3F', tcol=LILAC, h=60)


def s8(g, u, I):          # expected to burn out in weeks: a calendar flips, it is still burning
    g.glow(CX, 900, 360, FIRE, .3)
    crater(g, 680, 1080, 200, 60, I.t, nflames=10)
    with g.at(320, 840, S(out_back(I.at('expected', .5)))):
        g.card(-150, -160, 300, 320, '#F3ECFF', 26)
        g.rrect(-150, -160, 300, 70, 26); g.fill('#7A3AC8')
        g.text(0, -112, 'WEEKS?', 36, '#FFFFFF')
        n = int(3 + 10 * prog(I.t, I.word('burn'), I.word('weeks') + .6))
        g.text(0, 60, str(n), 110, PLATE)
        g.text(0, 120, 'weeks', 28, '#6A5A8A', which='body')
    pill(g, 680, 700, 320, 'STILL BURNING', I.at('weeks', .5), 30, col='#5A1E14', tcol=EMBER)


def s9(g, u, I):          # local geologists: faceless silhouettes with hard hats
    sky(g)
    dunes(g, 920)
    crater(g, 690, 1080, 190, 55, I.t, nflames=8)
    silhouette(g, 230, 1120, 300, helmet=True)
    silhouette(g, 390, 1130, 270, '#1E0E22', helmet=True)
    with g.at(470, 700, S(out_back(I.at('differently', .5)))):
        g.rrect(-190, -60, 380, 120, 40); g.fill('#F3ECFF')
        g.poly([(-110, 50), (-150, 110), (-60, 55)]); g.fill('#F3ECFF')
        g.text(0, 16, 'Not quite...', 44, PLATE, which='body')


def s10(g, u, I):         # two timelines: 1971 legend vs 1960s collapse, 1980s fire
    g.card(80, 580, 820, 580, '#1E1A34', 36, border='#4A3A7A')
    y1, y2 = 760, 990
    for y, col, lab in ((y1, '#8A7EA8', 'LEGEND'), (y2, GREEN, 'GEOLOGISTS')):
        g.ctx.move_to(150, y); g.ctx.line_to(850, y); g.stroke(col, 8, .8)
        g.text(150, y - 50, lab, 36, col, align='l')
    def xof(yr):
        return lerp(170, 830, (yr - 1960) / 30)
    for yr in (1960, 1970, 1980, 1990):
        g.text(xof(yr), 1110, f"{yr}s" if yr < 1990 else '1990', 30, '#E0D4FF', which='body')
    with g.at(xof(1971), y1, 1):
        g.circle(0, 0, 24); g.fill('#8A7EA8')
        g.flame(0, -18, .35, I.t)
        g.text(0, 66, '1971?', 30, '#FFFFFF', which='body')
    p1 = I.at('sixties', .5)
    p2 = I.at('eighties', .5)
    with g.at(xof(1965), y2, S(out_back(p1))):
        g.circle(0, 0, 24); g.fill(GREEN)
        g.text(0, 66, 'collapse', 30, '#FFFFFF', which='body')
    with g.at(xof(1983), y2, S(out_back(p2))):
        g.circle(0, 0, 24); g.fill(EMBER)
        g.flame(0, -18, .35, I.t)
        g.text(0, 66, 'lit', 30, '#FFFFFF', which='body')


def s11(g, u, I):         # no records: an empty file drawer
    g.glow(CX, 860, 340, LILAC, .2)
    with g.at(CX, 860, .85):
        g.shadow(0, 260, 260, 26, .35)
        g.rrect(-220, -240, 440, 500, 18); g.fill('#5A5470')
        for k in range(2):
            g.rrect(-190, -210 + k * 240, 380, 200, 12); g.fill('#7A7494')
            g.rrect(-60, -130 + k * 240, 120, 24, 10); g.fill('#B8B0D0')
        op = ease(prog(I.t, I.word('records') - .3, I.word('found')))
        g.rrect(-200, 30 + 90 * op, 400, 200, 12); g.fill('#8A84A8')
        g.rrect(-180, 50 + 90 * op, 360, 30, 6); g.fill('#3A3450')
        g.rrect(-60, 100 + 90 * op, 120, 24, 10); g.fill('#B8B0D0')
    with g.at(CX + 230, 620, S(out_back(I.at('prove', .5))), rot=-.08):
        g.rrect(-200, -50, 400, 100, 14); g.fill('#1E0B3F', .85)
        g.rrect(-200, -50, 400, 100, 14); g.stroke('#FF5A6A', 10)
        g.text(0, 19, 'NO RECORDS', 52, '#FF5A6A')


def s12(g, u, I):         # 2013: an explorer in a heat suit climbs down on a rope
    g.rrect(60, 560, 860, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#3A1A2A'), (1, '#8A3018')]))
    g.ctx.save(); g.rrect(60, 560, 860, 620, 36); g.ctx.clip()
    R = random.Random(7)
    for k in range(18):
        g.flame(R.uniform(90, 890), R.uniform(1060, 1190), R.uniform(.18, .3), I.t + k)
    g.ctx.restore()
    d = ease(prog(I.t, I.word('climbed') - 1.2, I.word('down') + .3))
    yb = lerp(850, 1010, d)
    g.ctx.move_to(CX, 560); g.ctx.line_to(CX, yb - 230); g.stroke('#E8D2B0', 6)
    silhouette(g, CX, yb, 260, suit=True)
    pill(g, 230, 650, 200, '2013', I.at('twenty', .5), 44)
    pill(g, 760, 650, 260, 'HEAT SUIT', I.at('suit', .5), 30, col='#1E0B3F', tcol='#FFFFFF', h=60)


def s13(g, u, I):         # bacteria living in the heat: a magnifier view
    g.rrect(60, 560, 860, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#4A1A1A'), (1, '#1A0A10')]))
    cx, cy, r = 470, 860, 250
    g.ctx.move_to(cx + r * .7, cy + r * .7); g.ctx.line_to(cx + r * 1.2, cy + r * 1.15); g.stroke('#6A5A8A', 40)
    g.circle(cx, cy, r + 16); g.fill('#B8B0D0')
    g.circle(cx, cy, r); g.fill('#2A1A2A')
    p = I.at('bacteria', .8)
    g.ctx.save(); g.circle(cx, cy, r); g.ctx.clip()
    g.glow(cx, cy, 260, FIRE, .3)
    R = random.Random(12)
    for k in range(14):
        x = cx + R.uniform(-200, 200) + 10 * math.sin(I.t * 1.5 + k)
        y = cy + R.uniform(-200, 200) + 10 * math.cos(I.t * 1.3 + k)
        a = R.uniform(0, math.pi) + .3 * math.sin(I.t * 2 + k)
        with g.at(x, y, S(out_back(clamp(p * 1.5 - k / 20))), rot=a):
            g.rrect(-34, -12, 68, 24, 12); g.fill(GREEN, .85)
            g.rrect(-34, -12, 68, 24, 12); g.stroke('#1E6A40', 3)
    g.ctx.restore()
    pill(g, 760, 640, 240, 'BACTERIA', p, 32)


def s14(g, u, I):         # new gas wells pull the gas away; the flames shrink
    sky(g)
    dunes(g, 900)
    p = prog(I.t, I.word('wells') - .3, I.word('flames') + .5)
    crater(g, 430, 1060, 230, 70, I.t, heat=1 - .6 * p, nflames=12)
    for k, x in enumerate((760, 860)):
        q = I.at('wells', .5) if k == 0 else I.at('starving', .5)
        with g.at(x, 1060, S(out_back(q))):
            g.rrect(-14, -130, 28, 130, 6); g.fill('#C8C0D8')
            g.rrect(-40, -140, 80, 26, 6); g.fill('#E8B04A')
            g.rrect(-30, -10, 60, 20, 6); g.fill('#8A7EA8')
    g.ctx.move_to(660, 1100); g.ctx.line_to(860, 1100); g.stroke('#8A7EA8', 14)
    for k in range(4):
        f = (I.t * .8 + k / 4) % 1
        g.circle(lerp(640, 860, f), 1100, 8); g.fill(LILAC, .8 * p)
    pill(g, 800, 680, 230, 'NEW WELLS', I.at('wells', .5), 30)


def s15(g, u, I):         # nearly 3x smaller: a big flame bar shrinks to a third
    g.card(100, 600, 780, 540, '#1E1A34', 36, border='#4A3A7A')
    p = ease(prog(I.t, I.word('shrunk') - .2, I.word('threefold')))
    for k, (lab, x, h) in enumerate((('BEFORE', 320, 320), ('2025', 660, lerp(320, 107, p)))):
        g.rrect(x - 80, 1040 - h, 160, h, 20); g.paint(g.vgrad(1040 - h, 1040, [(0, EMBER), (1, FIRE)]))
        g.flame(x, 1040 - h, .5 + .3 * h / 320, I.t + k)
        g.text(x, 1100, lab, 32, '#FFFFFF')
    pill(g, CX, 650, 400, 'NEARLY 3x SMALLER', I.at('threefold', .5), 32)


def s16(g, u, I):         # question: back at the rim at night
    sky(g)
    g.moon(220, 640, 32)
    dunes(g, 860)
    crater(g, 500, 1000, 290, 95, I.t, heat=.6)
    silhouette(g, 250, 1005, 120)
    mascots.draw(g, 'hoot', 810, 830, 170, I.t, 'think', look=(-1, .4))
    with g.at(CX, 700, S(out_back(prog(u, .3, .8)))):
        g.pill(0, 0, 420, 90, PLATE, 'WOULD YOU DARE?', GREEN, 42)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16])}
