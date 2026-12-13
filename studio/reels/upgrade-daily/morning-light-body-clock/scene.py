"""Upgrade Daily #1: Morning light sets your body clock. Visual zone y 560-1180, centre x 490, art inside x 100-955."""
import math
from contextlib import contextmanager

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, wobble, shade

CX = 490
TEAL = '#2EF2D0'
GOLD = '#FFC857'
SUN = '#FFD24A'
INK = '#021A1C'
DEEP = '#06454A'
NIGHT = '#0A1F3A'
SCREEN = '#5CA8FF'
SKIN = '#E8B990'
SHIRT = '#FF8A5C'
BRAIN = '#F4A3B4'


# ---------------------------------------------------------------- helpers
@contextmanager
def sat(g, x, y, s=1.0, **kw):
    """g.at with the scale clamped (an out_back scale of 0 breaks cairo)."""
    with g.at(x, y, max(s, .002), **kw):
        yield g


def badge(g, I, level='STRONG', y=585, stem=None, line=None):
    """Small evidence badge: EVIDENCE: STRONG / MIXED / EARLY."""
    p = I.at(stem, .4, line) if stem else ease_out(prog(I.u, .25, .65))
    if p <= 0:
        return
    col = {'STRONG': TEAL, 'MIXED': GOLD, 'EARLY': '#FF9A7A'}[level]
    with sat(g, CX, y, lerp(.7, 1, out_back(p)), alpha=clamp(p * 1.5)):
        g.rrect(-200, -30, 400, 60, 30)
        g.fill(INK, .85)
        g.rrect(-200, -30, 400, 60, 30)
        g.stroke(col, 4)
        g.circle(-168, 0, 10); g.fill(col)
        g.text(-150, 11, 'EVIDENCE: ', 30, '#FFFFFF', which='body', align='l')
        w = g.tw('EVIDENCE: ', 30, 'body')
        g.text(-150 + w, 11, level, 30, col, align='l')


def dial(g, x, y, r, ang, t=0.0, glow=1.0, face=INK, hand=TEAL, ticks=12, ang2=None, sunmoon=False):
    """A clock face. ang = angle of the main hand in turns (0 = 12 o'clock)."""
    if glow:
        g.glow(x, y, r * 1.9, TEAL, .35 * glow)
    g.circle(x, y, r)
    g.paint(g.rgrad(x - r * .3, y - r * .3, r * 1.4, [(0, shade(face, .18)), (1, face)]), keep=True)
    g.stroke(TEAL, max(4, r * .06))
    if sunmoon:
        g.sun(x, y - r * .5, r * .14, t, SUN)
        g.moon(x, y + r * .5, r * .14)
    for i in range(ticks):
        a = i / ticks * math.tau
        r0 = r * (.78 if i % (ticks // 4) else .7)
        g.ctx.move_to(x + math.sin(a) * r0, y - math.cos(a) * r0)
        g.ctx.line_to(x + math.sin(a) * r * .88, y - math.cos(a) * r * .88)
    g.stroke('#FFFFFF', max(2, r * .03), .8)
    if ang2 is not None:
        a = ang2 * math.tau
        g.ctx.move_to(x, y); g.ctx.line_to(x + math.sin(a) * r * .5, y - math.cos(a) * r * .5)
        g.stroke('#FFFFFF', r * .07)
    a = ang * math.tau
    g.ctx.move_to(x, y); g.ctx.line_to(x + math.sin(a) * r * .74, y - math.cos(a) * r * .74)
    g.stroke(hand, r * .06)
    g.circle(x, y, r * .07); g.fill(hand)


def head_path(g, x, y, s):
    pts = [(-150, -40), (-120, -150), (-30, -205), (80, -185), (148, -110), (160, -50), (205, 10), (168, 32),
           (172, 62), (150, 108), (90, 135), (62, 230), (-60, 230), (-95, 125), (-150, 45)]
    g.smooth([(x + px * s, y + py * s) for px, py in pts], close=True)


def head(g, x, y, s, a=1.0):
    """Side profile of a head facing right; (x, y) roughly the centre of the skull."""
    head_path(g, x, y, s)
    g.paint(g.lgrad(x - 150 * s, 0, x + 200 * s, 0, [(0, '#0B3D42'), (1, '#12666B')]), keep=True)
    g.stroke(TEAL, 5, a * .8)


def brain(g, x, y, s, t=0.0, glow=0.0, clock=0.0):
    """Cartoon brain seen from the side, with the master clock glowing deep inside."""
    lobes = [(-70, -20, 70), (-10, -50, 78), (60, -30, 70), (85, 25, 52), (-60, 35, 60), (10, 30, 64)]
    with sat(g, x, y, s):
        g.shadow(0, 110, 150, 20, .25)
        for lx, ly, r in lobes:
            g.blob(lx, ly, r, BRAIN)
        g.ellipse(-20, 95, 90, 30); g.fill(shade(BRAIN, -.18))   # cerebellum-ish base
        g.ellipse(40, 120, 26, 40); g.fill(shade(BRAIN, -.3))    # stem
        cx = g.ctx
        for k, (px, py) in enumerate(((-110, -30), (-60, -80), (10, -95), (80, -70), (120, 0), (40, 60), (-40, 70))):
            cx.move_to(px, py)
            cx.curve_to(px + 20, py + 25, px - 10, py + 35, px + 14, py + 55)
        g.stroke(shade(BRAIN, -.3), 6, .8)
        if glow:
            g.glow(20, 40, 120, TEAL, .7 * glow)
        if clock:
            dial(g, 20, 40, 36 * clock, t * .3, t, glow=0)


def eye(g, x, y, s, look=(0, 0), open_=1.0):
    with sat(g, x, y, s):
        h = 60 * open_
        g.ctx.move_to(-110, 0); g.ctx.curve_to(-50, -h * 1.3, 50, -h * 1.3, 110, 0)
        g.ctx.curve_to(50, h * 1.3, -50, h * 1.3, -110, 0)
        g.fill('#FFFFFF', keep=True); g.stroke(TEAL, 6)
        if open_ > .2:
            g.circle(look[0], look[1], 46 * min(1, open_ * 1.2)); g.fill('#2A8C8A')
            g.circle(look[0], look[1], 22 * min(1, open_ * 1.2)); g.fill(INK)
            g.circle(look[0] - 14, look[1] - 14, 9); g.fill('#FFFFFF')


def phone(g, x, y, s, glow=1.0, t=0.0):
    with sat(g, x, y, s):
        if glow:
            g.glow(0, 0, 260, SCREEN, .45 * glow)
        g.rrect(-70, -130, 140, 260, 26); g.fill('#1A1E24')
        g.rrect(-60, -116, 120, 232, 18)
        g.paint(g.lgrad(0, -116, 0, 116, [(0, '#9FD0FF'), (1, '#3C6FE0')]))
        for k in range(4):
            g.rrect(-44, -88 + k * 48, 88 - (k % 2) * 30, 22, 10); g.fill('#FFFFFF', .55)


def lamp(g, x, y, s, on=1.0):
    with sat(g, x, y, s):
        if on:
            g.glow(0, -10, 300, GOLD, .5 * on)
        g.poly([(-70, -120), (70, -120), (110, 0), (-110, 0)])
        g.paint(g.vgrad(-120, 0, [(0, '#FFE7A8'), (1, '#F2B24A')]))
        g.rrect(-8, 0, 16, 160, 6); g.fill('#B8C4C6')
        g.ellipse(0, 165, 70, 16); g.fill('#7C8A90')


def window(g, x, y, w, h, sky, t=0.0, sun_y=None, night=False):
    g.rrect(x - 12, y - 12, w + 24, h + 24, 18); g.fill('#D9E8E6')
    with g.clip_rect(x, y, w, h, 8):
        g.ctx.rectangle(x, y, w, h)
        g.paint(g.vgrad(y, y + h, sky))
        if night:
            for k in range(14):
                g.circle(x + (k * 71) % w, y + (k * 43) % (h * .7), 2.5); g.fill('#FFFFFF', .5 + .4 * math.sin(t * 3 + k))
            g.moon(x + w * .7, y + h * .3, 30)
        elif sun_y is not None:
            g.sun(x + w * .55, sun_y, 46, t, SUN)
        g.ctx.rectangle(x, y + h * .78, w, h * .22); g.fill('#0D4A40' if not night else '#06222A')
    g.ctx.move_to(x + w / 2, y); g.ctx.line_to(x + w / 2, y + h)
    g.ctx.move_to(x, y + h / 2); g.ctx.line_to(x + w, y + h / 2)
    g.stroke('#D9E8E6', 10)


def bed(g, x0, y, w, sleeper=True, t=0.0, blanket='#2E8C85', shirt=SHIRT, lie=1.0):
    g.rrect(x0, y, w, 110, 26); g.fill('#3A5A5E')
    g.rrect(x0, y + 100, 28, 90, 10); g.fill('#26383A'); g.rrect(x0 + w - 28, y + 100, 28, 90, 10); g.fill('#26383A')
    g.rrect(x0 + 30, y - 60, 140, 76, 34); g.fill('#F2F7F6')
    if sleeper:
        with g.at(x0 + w - 70, y - 20, 1, rot=-math.pi / 2 * lie):
            g.ctx.save(); g.ctx.scale(.75, .75); g._person_body(shirt, SKIN, '#3B2A20', t); g.ctx.restore()
    g.rrect(x0 + 200, y - 70, w - 200, 100, 40); g.fill(blanket)


def rays(g, x0, y0, x1, y1, p, col=SUN, n=3, spread=28, t=0.0):
    """Light beams from (x0, y0) toward (x1, y1), drawn to fraction p."""
    for k in range(n):
        off = (k - (n - 1) / 2) * spread
        ex, ey = lerp(x0, x1, p), lerp(y0, y1, p) + off
        g.ctx.move_to(x0, y0 + off * .3); g.ctx.line_to(ex, ey)
        g.stroke(col, 10, .45 + .2 * math.sin(t * 5 + k))
    if p > .05:
        g.glow(lerp(x0, x1, p), lerp(y0, y1, p), 70, col, .5)


def dayscape(g, t, y=1180, a=1.0):
    g.ctx.move_to(100, y)
    g.ctx.curve_to(260, y - 90, 420, y - 40, 560, y - 70)
    g.ctx.curve_to(700, y - 100, 860, y - 40, 955, y - 60)
    g.ctx.line_to(955, y + 30); g.ctx.line_to(100, y + 30); g.ctx.close_path()
    g.paint(g.vgrad(y - 100, y + 30, [(0, '#1F8F6F'), (1, '#0B4A3C')]))


def tree(g, x, y, s):
    g.rrect(x - 10 * s, y - 90 * s, 20 * s, 90 * s, 6 * s); g.fill('#6B4A2E')
    for dx, dy, r in ((0, -140, 60), (-40, -105, 45), (40, -105, 45)):
        g.blob(x + dx * s, y + dy * s, r * s, '#2FAE7A')


# ---------------------------------------------------------------- shots
def s0(g, u, I):          # poster: sunrise beams into a head with a glowing clock-brain, Volt
    g.glow(820, 760, 420, SUN, .25)
    g.sun(820, 760 - 30 * ease(prog(u, 0, 2)), 78, I.t, SUN)
    head(g, 430, 860, 1.45)
    brain(g, 400, 770, .95, I.t, glow=.6 + .4 * I.at('clock', .5), clock=1.0)
    p = clamp(.55 + .45 * I.at('morning', 1.0))
    rays(g, 740, 760, 560, 860, p, t=I.t)
    mascots.draw(g, 'volt', 195, 1050, 250, I.t, 'wow' if I.at('clock') > .5 else 'idle')


def s1(g, u, I):          # inside the brain: the master clock cluster lights up
    brain(g, CX, 880, 2.0, I.t, glow=I.at('master', .6), clock=0)
    p = I.at('master', .7)
    with sat(g, CX + 40, 960, lerp(.2, 1, out_back(p)), alpha=clamp(p * 2)):
        dial(g, 0, 0, 80, I.t * .25, I.t, glow=.6)
    q = I.at('cluster', .6)
    for k in range(14):
        ang = k / 14 * math.tau + I.t * .4
        rr = lerp(40, 125 + 10 * math.sin(k), q)
        g.circle(CX + 40 + math.cos(ang) * rr, 960 + math.sin(ang) * rr * .7, 9); g.fill(TEAL, q * .9)
    if q > 0:
        with sat(g, 790, 1120, out_back(q)):
            g.pill(0, 0, 250, 64, TEAL, 'NERVE CELLS', INK, 30)
    badge(g, I, 'STRONG', stem='master')


def s2(g, u, I):          # a 24-hour dial: sun by day, moon by night, hand sweeps a full day
    p = ease(prog(u, .2, 2.6))
    dial(g, CX, 880, 250, p, I.t, ticks=24, sunmoon=True)
    q = I.at('twenty', .6)
    with sat(g, 820, 1120, out_back(q)):
        g.pill(0, 0, 210, 84, GOLD, '24 h', INK, 46)
    badge(g, I, 'STRONG', stem='roughly')


def s3(g, u, I):          # the clock runs a little long: hand overshoots midnight by 11 minutes
    extra = 11 / 1440 * 9 * I.at('eleven', 1.0)   # exaggerated so it reads on screen
    p = ease(prog(u, .1, 1.6)) + extra
    dial(g, CX, 880, 250, p, I.t, ticks=24, sunmoon=True)
    g.ctx.move_to(CX, 880); g.ctx.line_to(CX, 630); g.stroke('#FFFFFF', 6, .5, dash=[14, 12])
    q = I.at('eleven', .5)
    if q > 0:
        g.ctx.new_sub_path(); g.ctx.arc(CX, 880, 290, -math.pi / 2, -math.pi / 2 + extra * math.tau)
        g.stroke(GOLD, 12)
        with sat(g, 760, 640, out_back(q)):
            g.pill(0, 0, 230, 76, GOLD, '+11 min', INK, 40)
    # lab-study clipboard
    with sat(g, 210, 1080, out_back(I.at('lab', .5))):
        g.rrect(-70, -90, 140, 180, 16); g.fill('#E8F1F2')
        g.rrect(-30, -102, 60, 26, 8); g.fill('#7C8A90')
        for k in range(4):
            g.rrect(-50, -50 + k * 32, 100 - (k % 2) * 30, 12, 6); g.fill(TEAL, .7)
    badge(g, I, 'STRONG', stem='lab')


def s4(g, u, I):          # body clock drifts from the sun's day; a beam of light nudges it back
    nd = I.at('nudge', .6)
    drift = .06 * ease(prog(u, 0, 1.4)) * (1 - nd)
    g.text(270, 640, 'SUN', 40, GOLD)
    g.text(710, 640, 'BODY', 40, TEAL)
    g.sun(270, 860, 120, I.t, SUN)
    g.ctx.move_to(270, 860); g.ctx.line_to(270, 700); g.stroke('#FFFFFF', 8, .8)
    dial(g, 710, 860, 150, drift, I.t, glow=.5 + .5 * nd)
    if nd > 0:
        rays(g, 400, 860, 590, 860, min(1, nd * 1.6), n=3, spread=26, t=I.t)
    if drift > .01:
        g.ctx.new_sub_path(); g.ctx.arc(710, 860, 185, -math.pi / 2, -math.pi / 2 + drift * math.tau)
        g.stroke('#FF9A7A', 10, .8)
    if nd > .6:
        g.check(710, 1110, 1.3 * out_back(prog(nd, .6, 1)), TEAL)


def s5(g, u, I):          # light and dark: an eye takes in day light, the brain clock answers
    split = 560
    g.rrect(100, 600, split - 100, 560, 30)
    g.paint(g.vgrad(600, 1160, [(0, '#FFE7A8'), (1, '#F2B24A')]))
    g.rrect(split, 600, 955 - split, 560, 30)
    g.paint(g.vgrad(600, 1160, [(0, '#0A1F3A'), (1, '#020B0D')]))
    g.sun(250, 720, 60, I.t, SUN)
    g.moon(820, 720, 48)
    for k in range(10):
        g.circle(620 + (k * 61) % 300, 830 + (k * 37) % 250, 3); g.fill('#FFFFFF', .4 + .4 * math.sin(I.t * 3 + k))
    look = (lerp(-30, 30, .5 + .5 * math.sin(I.t * 1.2)), 0)
    eye(g, CX + 40, 940, 1.15, look)
    p = I.at('light', .8)
    rays(g, 280, 760, CX - 40, 930, p, n=3, spread=20, t=I.t)
    badge(g, I, 'STRONG', stem='biggest')


def s6(g, u, I):          # brightness bars: indoor lamp versus daylight that towers over it
    base = 1140
    lamp(g, 300, 760, .7, on=.6)
    g.sun(690, 720, 55, I.t, SUN)
    p1 = I.at('daylight', .8)
    p2 = I.at('brighter', 1.2)
    h1 = 70 * p1
    g.rrect(240, base - h1, 120, h1, 18); g.paint(g.vgrad(base - 120, base, [(0, '#FFE7A8'), (1, '#F2B24A')]))
    h2 = lerp(70, 250, p2) * p1
    g.rrect(630, base - h2, 120, h2, 18); g.paint(g.vgrad(base - 250, base, [(0, '#FFF6CC'), (1, SUN)]))
    if p2 > .8:
        g.glow(690, base - h2, 140, SUN, .6)
        for k in range(5):
            ang = k / 5 * math.tau + I.t
            g.sparkle(690 + math.cos(ang) * 110, base - h2 + math.sin(ang) * 50, 12, '#FFFFFF', .8)
    g.ctx.move_to(170, base); g.ctx.line_to(860, base); g.stroke('#FFFFFF', 5, .6)
    g.text(300, base + 48, 'INDOOR', 34, '#FFFFFF', which='body')
    g.text(690, base + 48, 'DAYLIGHT', 34, GOLD)
    badge(g, I, 'STRONG', stem='far')


def s7(g, u, I):          # sunrise through the window, a sleeper wakes, the clock moves earlier
    r = ease(prog(u, 0, 2.2))
    window(g, 150, 620, 330, 300, [(0, '#FFB27A'), (1, '#FFE7A8')], I.t, sun_y=lerp(860, 720, r))
    rays(g, 400, 760, 560, 1010, clamp(.4 + .6 * I.at('morning', .8)), n=3, spread=24, t=I.t)
    bed(g, 140, 1030, 560, t=I.t, lie=1.0)
    for k in range(3):
        ph = (u * .7 + k / 3) % 1
        g.sparkle(250 + ph * 120, 990 - ph * 80, 10, SUN, math.sin(ph * math.pi) * I.at('bright', .5))
    p = I.at('earlier', .8)
    dial(g, 790, 800, 120, lerp(.25, .17, p), I.t)
    if p > 0:
        g.ctx.new_sub_path(); g.ctx.arc_negative(790, 800, 150, -math.pi / 2 + .25 * math.tau, -math.pi / 2 + lerp(.25, .17, p) * math.tau)
        g.stroke(TEAL, 10)
        with sat(g, 790, 990, out_back(p)):
            g.pill(0, 0, 220, 64, TEAL, 'EARLIER', INK, 32)
    badge(g, I, 'STRONG', stem='shifts')


def s8(g, u, I):          # night room, bright lamp late, the clock moves later
    window(g, 150, 620, 300, 260, [(0, '#0A1F3A'), (1, '#16324F')], I.t, night=True)
    on = I.at('bright', .4)
    lamp(g, 330, 1000, .9, on=on)
    g.rrect(220, 1166, 220, 18, 8); g.fill('#3A5A5E')
    p = I.at('later', .8)
    dial(g, 760, 820, 130, lerp(.9, .98, p), I.t)
    if p > 0:
        g.ctx.new_sub_path(); g.ctx.arc(760, 820, 162, -math.pi / 2 + .9 * math.tau, -math.pi / 2 + lerp(.9, .98, p) * math.tau)
        g.stroke(GOLD, 10)
        with sat(g, 760, 1020, out_back(p)):
            g.pill(0, 0, 200, 64, GOLD, 'LATER', INK, 32)
    badge(g, I, 'STRONG', stem='pushes')


def s9(g, u, I):          # a phone glowing in a dark bedroom; the jury is still out
    g.rrect(110, 600, 845, 580, 36); g.fill('#051622', .9)
    bed(g, 160, 1040, 620, t=I.t, blanket='#1F4E6E', shirt='#5C7BA8')
    ph = I.at('screens', .5)
    phone(g, 330, 900, .75 * clamp(.4 + ph), glow=ph, t=I.t)
    g.glow(220, 980, 160, SCREEN, .35 * ph)
    q = I.at('debated', .6)
    if q > 0:
        with sat(g, 720, 760, out_back(q)):
            g.qmark(0, 0, 130, GOLD)
    badge(g, I, 'MIXED', stem='may')


def s10(g, u, I):         # a day-long alertness curve: a dot travels from sleepy night to alert day
    x0, x1, y0 = 150, 860, 1060
    pts = []
    for k in range(61):
        f = k / 60
        pts.append((lerp(x0, x1, f), y0 - 260 * (.5 - .5 * math.cos(f * math.tau))))
    g.smooth(pts); g.stroke(TEAL, 10)
    g.ctx.move_to(x0, y0 + 30); g.ctx.line_to(x1, y0 + 30); g.stroke('#FFFFFF', 4, .5)
    g.moon(x0, y0 + 90, 30)
    g.sun(CX + 15, y0 + 90, 28, I.t, SUN)
    g.moon(x1, y0 + 90, 30)
    f = ease(prog(u, .2, 3.4))
    px, py = lerp(x0, x1, f), y0 - 260 * (.5 - .5 * math.cos(f * math.tau))
    g.glow(px, py, 60, GOLD, .7); g.circle(px, py, 18); g.fill(GOLD)
    s = I.at('sleepy', .5)
    with sat(g, 200, 780, out_back(s)):
        g.pill(0, 0, 200, 60, '#5C7BA8', 'SLEEPY', '#FFFFFF', 30)
    a = I.at('alert', .5)
    with sat(g, CX + 15, 720, out_back(a)):
        g.pill(0, 0, 190, 60, TEAL, 'ALERT', INK, 30)
    mascots.draw(g, 'volt', 830, 760, 150, I.t, 'wow' if a > .3 else 'sleep')
    badge(g, I, 'STRONG', stem='decide')


def s11(g, u, I):         # tip: an outdoor morning walk, then a dim cosy evening
    g.card(110, 610, 400, 560, '#FFE3B0', 34)
    with g.clip_rect(110, 610, 400, 560, 34):
        g.sun(400, 720, 50, I.t, SUN)
        dayscape(g, I.t, 1100)
        tree(g, 190, 1080, .9)
        g.person(320, 1120, 300, SHIRT, skin=SKIN, t=I.t)
    g.card(560, 610, 380, 560, '#0E2238', 34)
    with g.clip_rect(560, 610, 380, 560, 34):
        g.moon(840, 700, 38)
        lamp(g, 680, 980, .6, on=.25)
        g.rrect(600, 1120, 300, 50, 16); g.fill('#3A5A5E')
        g.blob(820, 1080, 60, '#2E8C85')
    p1 = I.at('daylight', .5)
    with sat(g, 310, 660, out_back(p1)):
        g.pill(0, 0, 200, 56, GOLD, 'EARLY', INK, 30)
    p2 = I.at('dimmer', .5)
    with sat(g, 750, 660, out_back(p2)):
        g.pill(0, 0, 200, 56, '#5C7BA8', 'DIM', '#FFFFFF', 30)
    badge(g, I, 'STRONG', y=1150, stem='suggest')


def s12(g, u, I):         # echo of the hook: sunrise, the head, and the clock lit up bright
    g.glow(CX, 880, 520, SUN, .2 + .2 * I.at('clock', .5))
    g.sun(780, 690, 60, I.t, SUN)
    head(g, CX - 40, 900, 1.3)
    brain(g, CX - 70, 820, .85, I.t, glow=1.0, clock=1.0)
    rays(g, 730, 700, 610, 840, 1.0, t=I.t)
    p = I.at('clock', .6)
    for k in range(8):
        ang = k / 8 * math.tau + I.t * .5
        g.sparkle(CX - 50 + math.cos(ang) * 200 * p, 840 + math.sin(ang) * 150 * p, 12, '#FFFFFF', p)


def s13(g, u, I):         # the question: sun or phone, Volt thinking, Not medical advice
    for x, lab, which in ((280, 'SUN', 'sun'), (700, 'PHONE', 'phone')):
        hot = I.at('sun' if which == 'sun' else 'phone', .5)
        with sat(g, x, 800, lerp(1, 1.06, hot)):
            g.card(-170, -200, 340, 380, '#0B3D42', 36, border=TEAL if hot > .5 else '#1E6B6E')
            if which == 'sun':
                g.sun(0, -50, 70, I.t, SUN)
            else:
                phone(g, 0, -40, .7, glow=.5, t=I.t)
            g.text(0, 140, lab, 44, '#FFFFFF')
    mascots.draw(g, 'volt', CX, 1080, 190, I.t, 'think')
    g.qmark(CX + 120, 990, 90, GOLD, a=.5 + .5 * math.sin(I.t * 4))
    g.rrect(CX - 170, 532, 340, 50, 25); g.fill(INK, .8)
    g.text(CX, 567, 'Not medical advice', 30, '#FFFFFF', which='body', a=.9)


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13}
