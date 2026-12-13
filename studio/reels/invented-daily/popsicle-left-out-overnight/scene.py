"""Invented Daily #11: The Popsicle was a drink left out overnight. Visual zone y 520-1180, centre x 490."""
import math

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, shade, mix

OR = '#FF8A1F'
CY = '#3DE8FF'
RED = '#FF4D5A'
GREEN = '#5CFF9D'
GOLD = '#FFC93C'
SIL = '#1E3046'
DARK = '#0B1320'
WOOD = '#D9A86A'
PAPER = '#F5EEDC'
ICE = '#BFEFFF'
GRAPE = '#9A5CFF'
CHERRY = '#FF4D6D'


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


# ------------------------------------------------------------------ props
def stick(g, x, y, s=1.0, rot=0.0, a=1.0):
    """Wooden stick, bottom end at (x, y), pointing up."""
    with sat(g, x, y, s, rot=rot, alpha=a):
        g.rrect(-12, -230, 24, 230, 12)
        g.paint(g.lgrad(-12, 0, 12, 0, [(0, shade(WOOD, -.15)), (.5, shade(WOOD, .2)), (1, shade(WOOD, -.2))]))


def glass(g, x, y, s, t, fill=.75, col=OR, frozen=0.0, stick_up=True, frost=0.0, a=1.0):
    """A tumbler with its base centre at (x, y)."""
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 6, 110, 16, .35)
        top, bot = -300, 0
        # liquid
        lt = lerp(bot, top + 30, fill)
        g.poly([(-92 + (lt - bot) / 300 * -18, lt), (92 + (lt - bot) / 300 * 18, lt), (88, bot - 10), (-88, bot - 10)])
        liq = mix(col, ICE, .35 * frozen)
        g.paint(g.lgrad(0, lt, 0, bot, [(0, shade(liq, .2)), (1, shade(liq, -.25))]))
        if frozen > 0:
            for k in range(6):
                xx = -60 + k * 24
                g.ctx.move_to(xx, lt + 20); g.ctx.line_to(xx + 14, lt + 70); g.stroke('#FFFFFF', 3, .35 * frozen)
        else:
            g.ellipse(0, lt, 92 + (lt - bot) / 300 * 18, 10); g.fill(shade(col, .35), .8)
        if stick_up:
            stick(g, 20, lt + 120, 1.0, rot=.12)
        # glass walls
        g.poly([(-112, top), (112, top), (90, bot), (-90, bot)])
        g.fill('#FFFFFF', .10, keep=True); g.stroke('#E8F6FF', 5, .7)
        g.ctx.move_to(-80, top + 30); g.ctx.line_to(-66, bot - 30); g.stroke('#FFFFFF', 6, .35)
        if frost > 0:
            for k in range(14):
                fx = -100 + (k * 37) % 200
                fy = top + 20 + (k * 53) % 270
                g.sparkle(fx, fy, 10 + (k % 3) * 4, '#FFFFFF', .6 * frost)


def ice_pop(g, x, y, s, col=OR, rot=0.0, bite=False, a=1.0, glow=0.0, frost=True):
    """Ice pop on a stick; stick bottom at (x, y)."""
    with sat(g, x, y, s, rot=rot, alpha=a):
        stick(g, 0, 0, 1.0)
        if glow > 0:
            g.glow(0, -300, 220, col, .4 * glow)
        g.rrect(-80, -440, 160, 300, 70)
        g.paint(g.lgrad(-80, 0, 80, 0, [(0, shade(col, -.15)), (.4, shade(col, .25)), (1, shade(col, -.3))]), keep=True)
        g.stroke(shade(col, .4), 3, .6)
        g.rrect(-50, -410, 22, 220, 11); g.fill('#FFFFFF', .3)
        if bite:
            g.circle(70, -430, 34); g.fill(DARK)
        if frost:
            for k in range(5):
                g.sparkle(-50 + k * 25, -150 - (k * 61) % 260, 8, '#FFFFFF', .7)


def twin_pop(g, x, y, s, split=0.0, col=CHERRY):
    with sat(g, x, y, s):
        for side in (-1, 1):
            with g.at(side * (42 + 60 * split), 0, 1, rot=side * .18 * split):
                stick(g, 0, 0, 1.0)
                g.rrect(-62, -440, 124, 300, 50)
                g.paint(g.lgrad(-62, 0, 62, 0, [(0, shade(col, -.15)), (.45, shade(col, .25)), (1, shade(col, -.3))]), keep=True)
                g.stroke(shade(col, .4), 3, .6)


def kid(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0):
    """Faceless child silhouette, feet at (x, y)."""
    s = h / 600
    with sat(g, x, y, s, alpha=a):
        g.shadow(0, 0, 100, 14, .3)
        for side in (-1, 1):
            g.rrect(side * 34 - 26, -200, 52, 200, 22); g.fill(shade(col, -.25))
        for side in (-1, 1):
            rot = .15 if side < 0 else -.15 - arm
            with g.at(side * 92, -380, 1, rot=rot):
                g.rrect(-24, 0, 48, 170, 24); g.fill(shade(col, .08))
                g.circle(0, 172, 24); g.fill(shade(col, .15))
        g.rrect(-110, -410, 220, 220, 60)
        g.paint(g.lgrad(-110, 0, 110, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        g.circle(0, -500, 92); g.fill(col, keep=True); g.stroke(rim, 4, .55)
        # cap
        g.ctx.new_path(); g.ctx.arc(0, -510, 94, math.pi, 0); g.fill(shade(col, .2))
        g.rrect(0, -530, 120, 22, 10); g.fill(shade(col, .2))


def adult(g, x, y, h, col=SIL, rim=CY, a=1.0, arm=0.0):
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
        cx.new_path(); cx.move_to(-70, -455)
        cx.curve_to(-110, -450, -118, -420, -118, -380)
        cx.line_to(-110, -215); cx.line_to(110, -215); cx.line_to(118, -380)
        cx.curve_to(118, -420, 110, -450, 70, -455); cx.close_path()
        g.paint(g.lgrad(-120, 0, 120, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 4, .55)
        g.rrect(-18, -490, 36, 44, 10); g.fill(col)
        g.circle(0, -540, 64); g.fill(col, keep=True); g.stroke(rim, 4, .55)
        g.ellipse(0, -598, 100, 14); g.fill(shade(col, .2))
        g.rrect(-58, -660, 116, 64, 18); g.fill(shade(col, .2))


def porch(g, t, night=1.0, window=True):
    """Porch rail across the frame with a sky above; night 1 = moon and stars, 0 = morning sun."""
    sky = mix('#0E1E3A', '#4A90C8', 1 - night)
    g.rrect(40, 540, 900, 520, 30); g.paint(g.lgrad(0, 540, 0, 1060, [(0, sky), (1, shade(sky, -.4))]))
    with g.clip_rect(40, 540, 900, 520, 30):
        if night > .05:
            for k in range(18):
                g.circle(80 + (k * 149) % 840, 570 + (k * 83) % 260, 3 + (k % 3)); g.fill('#FFFFFF', night * (.5 + .5 * math.sin(t * 3 + k)))
            g.moon(780, 650, 56, '#F4F1DE', bg=sky)
        if night < .95:
            g.sun(780, 690 + 60 * night, 60, t)
        # house wall and window
        g.rrect(40, 820, 900, 240, 0); g.fill('#2A3646')
        if window:
            g.rrect(90, 850, 150, 150, 10); g.fill(mix('#FFC93C', '#8EC5FF', 1 - night), .6)
    # rail
    g.rrect(40, 1030, 900, 30, 8); g.fill('#7A5A3A')
    for k in range(10):
        g.rrect(70 + k * 92, 1060, 22, 110, 6); g.fill('#6A4A2E')
    g.rrect(40, 1160, 900, 20, 6); g.fill('#7A5A3A')


def snow(g, t, n=22, a=1.0):
    for k in range(n):
        ph = (t * .15 + k / n) % 1
        x = 60 + (k * 97) % 860 + 26 * math.sin(t + k)
        y = 540 + ph * 640
        g.circle(x, y, 5 + (k % 3) * 2); g.fill('#FFFFFF', a * .8 * math.sin(ph * math.pi))


def thermo(g, x, y, s, level, col=CY):
    with sat(g, x, y, s):
        g.rrect(-22, -200, 44, 220, 22); g.fill('#E8EEF3', keep=True); g.stroke('#9AA6B2', 4)
        g.circle(0, 30, 38); g.fill(col)
        h = 200 * level
        g.rrect(-10, 10 - h, 20, h + 10, 10); g.fill(col)
        for k in range(5):
            g.ctx.move_to(22, -170 + k * 40); g.ctx.line_to(36, -170 + k * 40)
        g.stroke('#9AA6B2', 3)


def name_card(g, x, y, s, word, col, a=1.0, sub=None):
    with sat(g, x, y, s, alpha=a):
        w = max(220, g.tw(word, 52) + 70)
        g.card(-w / 2, -60, w, 120, '#1A2C40', 30, border=col)
        g.text(0, 18, word, 52, col)
        if sub:
            g.text(0, 95, sub, 26, '#FFFFFF', which='body')


def patent(g, x, y, s, a=1.0, rot=-.04):
    with sat(g, x, y, s, rot=rot, alpha=a):
        g.card(-230, -300, 460, 560, PAPER, 18, border='#C9B48A')
        g.text(0, -220, 'UNITED STATES PATENT', 28, '#5A4A2A')
        g.text(0, -175, 'Frozen confection', 30, '#2A2210', which='body')
        for k in range(4):
            g.rrect(-180, -130 + k * 32, 360 - (k % 3) * 60, 10, 5); g.fill('#B9A982', .7)
        with g.at(0, 230, .55):
            g.rrect(-80, -440, 160, 300, 70); g.stroke('#5A4A2A', 6)
            g.rrect(-12, -150, 24, 150, 12); g.stroke('#5A4A2A', 6)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a glowing ice pop frozen in a frosty glass on a moonlit porch
    porch(g, I.t, 1.0, window=False)
    snow(g, I.t)
    g.glow(470, 820, 320, OR, .25)
    glass(g, 470, 1030, 1.05, I.t, fill=.8, frozen=1.0, frost=1.0)
    kid(g, 170, 1180, 360, a=.95, arm=.4)
    gizmo(g, 810, 1080, 150, I.t, 'wow', look=(-1, -.4))


def s1(g, u, I):          # the story goes: 1905, near San Francisco
    # a bay skyline at dusk with a little house row
    g.rrect(60, 560, 860, 560, 30); g.paint(g.lgrad(0, 560, 0, 1120, [(0, '#2A3E66'), (1, '#E58A4A')]))
    with g.clip_rect(60, 560, 860, 560, 30):
        for k in range(7):
            hx = 80 + k * 125
            hh = 120 + (k * 37) % 80
            g.rrect(hx, 980 - hh, 110, hh + 20, 4); g.fill(shade('#2A3646', (k % 3) * .06))
            g.poly([(hx - 6, 980 - hh), (hx + 55, 940 - hh), (hx + 116, 980 - hh)]); g.fill('#1A2430')
            g.rrect(hx + 30, 1000 - hh, 24, 30, 3); g.fill(GOLD, .7)
        g.rrect(60, 1000, 860, 140, 0); g.fill('#1F5A8A')
        for k in range(4):
            g.ctx.move_to(60, 1030 + k * 24)
            for i in range(30):
                g.ctx.line_to(60 + i * 30, 1030 + k * 24 + 5 * math.sin(I.t * 2 + i + k))
            g.stroke('#8EC5FF', 3, .4)
    with sat(g, 250, 640, out_back(I.at('1905', .45))):
        g.pill(0, 0, 180, 64, OR, '1905', DARK, 38)
    with sat(g, 680, 640, out_back(I.at('francisco', .45))):
        g.pill(0, 0, 300, 56, CY, 'SAN FRANCISCO', DARK, 26)
    with sat(g, 490, 1090, out_back(prog(u, .1, .6))):
        g.pill(0, 0, 280, 54, GOLD, 'THE STORY GOES', DARK, 26)


def s2(g, u, I):          # Frank mixes soda powder into water
    kid(g, 210, 1180, 520, arm=.5)
    p = ease(prog(u, .3, 1.8))
    glass(g, 620, 1080, .9, I.t, fill=.65, col=mix('#8EC5FF', OR, p), stick_up=False)
    # powder pouring from a packet
    with sat(g, 700, 640, 1, rot=-.6):
        g.rrect(-60, -80, 120, 160, 10); g.fill('#E8EEF3', keep=True); g.stroke(OR, 4)
        g.text(0, 10, 'SODA', 30, OR)
    for k in range(10):
        ph = (I.t * 1.4 + k / 10) % 1
        g.circle(650 + 8 * math.sin(k * 2), 700 + ph * 200, 5); g.fill(OR, .9 * (1 - ph) * (1 - p * .5))
    with sat(g, 210, 560, out_back(I.at('frank', .45))):
        g.pill(0, 0, 160, 54, CY, 'AGE 11', DARK, 28)


def s3(g, u, I):          # stirs with a wooden stick, then forgets it outside
    pf = ease(I.at('forgets', 1.0))
    porch(g, I.t, lerp(.35, 1.0, pf))
    sw = math.sin(I.t * 6) * (1 - pf) * .25
    with g.at(470, 1030, 1):
        glass(g, 0, 0, .9, I.t, fill=.75, stick_up=False)
        stick(g, 0, -120, .9, rot=sw)
    kid(g, lerp(250, -200, pf), 1180, 460, arm=.6 * (1 - pf))
    with sat(g, 300, 620, out_back(I.at('stick', .45))):
        g.pill(0, 0, 250, 54, GOLD, 'WOODEN STICK', DARK, 26)


def s4(g, u, I):          # that night turns freezing cold
    porch(g, I.t, 1.0)
    snow(g, I.t, a=ease(prog(u, .2, 1.0)))
    glass(g, 470, 1030, .9, I.t, fill=.75, frost=ease(prog(u, .5, 1.8)))
    thermo(g, 800, 860, 1.0, lerp(.8, .15, ease(prog(u, .2, 1.8))), CY)
    with sat(g, 250, 620, out_back(I.at('freezing', .45))):
        g.pill(0, 0, 220, 56, CY, 'FREEZING', DARK, 28)


def s5(g, u, I):          # by morning: frozen solid, stick and all
    pm = ease(prog(u, .0, 1.0))
    porch(g, I.t, 1 - pm)
    pf = I.at('frozen', .8)
    g.glow(470, 830, 260, CY, .3 * pf)
    glass(g, 470, 1030, .9, I.t, fill=.75, frozen=pf, frost=1.0)
    with sat(g, 760, 980, out_back(pf)):
        g.pill(0, 0, 240, 58, CY, 'FROZEN!', DARK, 30)


def s6(g, u, I):          # he pulls it out by the stick and takes a lick
    p = ease(prog(u, .3, 1.4))
    glass(g, 330, 1100, .8, I.t, fill=0.08, stick_up=False, frost=.6)
    ice_pop(g, lerp(330, 560, p), lerp(1050, 1010, p), .9, OR, rot=lerp(0, -.15, p), glow=.6)
    kid(g, 790, 1180, 500, arm=-.3 + .8 * p)
    pl = I.at('lick', .5)
    if pl > 0:
        for k in range(3):
            g.sparkle(600 + k * 40, 640 + k * 30, 14, GOLD, pl)
    with sat(g, 230, 620, out_back(pl)):
        g.pill(0, 0, 190, 56, OR, 'YUM!', DARK, 30)


def s7(g, u, I):          # then he waits, almost twenty years
    p = prog(u, .6, 2.0)
    yr = int(lerp(1905, 1923, ease_out(p)))
    g.card(300, 640, 380, 320, '#E8EEF3', 30, border='#9AA6B2')
    g.rrect(300, 640, 380, 80, 30); g.fill(RED)
    for k in range(2):
        g.circle(380 + k * 220, 640, 16); g.fill('#5A6B7C')
    g.text(490, 870, str(yr), 120, DARK)
    # pages flicking off
    if 0 < p < 1:
        for k in range(3):
            ph = (I.t * 3 + k / 3) % 1
            with g.at(560 + ph * 260, 700 - ph * 120, 1, rot=ph * 1.5, alpha=1 - ph):
                g.rrect(-80, -60, 160, 120, 10); g.fill('#E8EEF3')
    with sat(g, 490, 1080, out_back(I.at('twenty', .45))):
        g.pill(0, 0, 300, 58, OR, '~20 YEARS', DARK, 30)


def s8(g, u, I):          # 1920s: a patent
    adult(g, 200, 1180, 520)
    patent(g, 610, 860, out_back(prog(u, .2, .8)) * .85)
    with sat(g, 610, 1160, out_back(I.at('patent', .45))):
        g.pill(0, 0, 200, 56, OR, '1920s', DARK, 30)


def s9(g, u, I):          # Epsicle: icicle + Epperson
    p1 = out_back(I.at('icicle', .45))
    p2 = out_back(I.at('epperson', .45))
    name_card(g, 240, 680, p1, 'ICICLE', CY)
    g.text(490, 700, '+', 70, '#FFFFFF', a=clamp(p2 * 2))
    name_card(g, 740, 680, p2, 'EPPERSON', OR)
    pe = out_back(I.at('epsicle', .55))
    name_card(g, 490, 900, pe, 'EPSICLE', GOLD)
    ice_pop(g, 490, 1180, .55, CY, glow=.4, a=clamp(pe))


def s10(g, u, I):         # his kids call it Pop's 'sicle
    adult(g, 220, 1180, 480)
    for k, x in enumerate((560, 760)):
        kid(g, x, 1180, 330 + k * 30, a=.95, arm=.3)
    ps = out_back(I.at('pop', .45))
    with sat(g, 660, 640, ps):
        g.rrect(-220, -70, 440, 130, 40); g.fill('#E8EEF3')
        g.poly([(-40, 58), (20, 58), (-30, 110)]); g.fill('#E8EEF3')
        g.text(0, 20, "POP'S 'SICLE", 46, OR)


def s11(g, u, I):         # that name stuck: Popsicle
    pp = I.at('popsicle', .6)
    for k, (x, col) in enumerate(((290, CHERRY), (490, OR), (690, GRAPE))):
        ice_pop(g, x, 1170 + 20 * math.sin(I.t * 2 + k), .7 * out_back(clamp(pp * 1.5 - k * .2)), col, rot=(k - 1) * .2, glow=.5)
    with sat(g, 490, 640, out_back(pp)):
        g.text(0, 30, 'POPSICLE', 110, GOLD, outline=DARK, ow=8)


def s12(g, u, I):         # short on money, he sold the rights
    adult(g, 230, 1180, 520)
    # empty wallet with a moth
    with sat(g, 640, 760, out_back(I.at('money', .45))):
        g.rrect(-130, -80, 260, 160, 24); g.fill('#7A5A3A', keep=True); g.stroke('#5A3A20', 4)
        g.rrect(-100, -100, 200, 40, 10); g.fill('#5A3A20')
        g.text(0, 20, '$0', 60, '#F5EEDC')
    pr = I.at('sold', .45)
    with sat(g, 640, 1010, out_back(pr), rot=-.12):
        g.rrect(-190, -55, 380, 110, 16); g.stroke(RED, 8)
        g.text(0, 22, 'RIGHTS SOLD', 52, RED)


def s13(g, u, I):         # a two-stick version to share
    ps = ease(I.at('share', 1.0))
    twin_pop(g, 490, 1150, .9, split=ps)
    for k, x in enumerate((180, 800)):
        kid(g, x, 1180, 380, a=.95, arm=.3)
    if ps > .5:
        g.glow(490, 860, 200, GOLD, .2 * ps)
    with sat(g, 490, 600, out_back(I.at('two', .45))):
        g.pill(0, 0, 220, 56, CY, 'TWO STICKS', DARK, 28)


def s14(g, u, I):         # hundreds of millions every year
    n = int(lerp(3, 30, ease_out(prog(u, .2, 2.4))))
    cols = [CHERRY, OR, GRAPE, CY, GOLD]
    for k in range(n):
        x = 120 + (k % 10) * 82
        y = 1160 - (k // 10) * 130
        ice_pop(g, x, y, .3, cols[k % 5], frost=False)
    with sat(g, 490, 640, out_back(I.at('hundreds', .45))):
        g.rrect(-380, -60, 760, 120, 30); g.fill(DARK, .85, keep=True); g.stroke(GOLD, 4, .8)
        g.text(0, 18, '*100s OF MILLIONS* / YEAR', 44, '#FFFFFF', accent=GOLD)
    with sat(g, 830, 560, out_back(I.at('americans', .45))):
        g.pill(0, 0, 120, 48, CY, 'USA', DARK, 26)


def s15(g, u, I):         # favorite flavor?
    for k, (x, col) in enumerate(((215, CHERRY), (490, OR), (765, GRAPE))):
        p = out_back(prog(u, .1 + k * .2, .55 + k * .2))
        with sat(g, x, 760, lerp(.5, 1, p), alpha=clamp(p * 2)):
            g.card(-105, -150, 210, 290, '#1A2C40', 34, border='#3A5878')
            ice_pop(g, 0, 120, .5, col, frost=False)
    gizmo(g, 490, 1080, 190, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13, 14: s14, 15: s15}
