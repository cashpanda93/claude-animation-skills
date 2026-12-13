"""Invented Daily #10: How noise-cancelling headphones erase sound. Visual zone y 520-1180, centre x 490."""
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
CUP = '#2A3646'
PAPER = '#F5EEDC'


def sat(g, x=0, y=0, s=1.0, **kw):
    return g.at(x, y, s if abs(s) > .002 else .002, **kw)


def gizmo(g, x, y, size, t, pose='idle', look=(0, 0), a=1.0):
    mascots.draw(g, 'gizmo', x, y, size, t, pose, look, alpha=a)


# ------------------------------------------------------------------ waves
def wave(g, x0, x1, y, amp, wl, ph, col, w=7, a=1.0, flip=1, jag=0.0, env=None):
    """Sine wave from x0 to x1 around y. jag adds a noisy harmonic. env(x) scales the amplitude."""
    if a <= 0:
        return
    cx = g.ctx
    cx.new_path()
    n = max(2, int(abs(x1 - x0) / 6))
    for i in range(n + 1):
        x = lerp(x0, x1, i / n)
        th = (x - x0) / wl * math.tau + ph
        v = math.sin(th) + jag * .45 * math.sin(th * 2.7 + 1.3) + jag * .25 * math.sin(th * 5.1)
        e = env(x) if env else 1.0
        yy = y - flip * amp * e * v
        (cx.move_to if i == 0 else cx.line_to)(x, yy)
    g.stroke(col, w, a)


def flat(g, x0, x1, y, col=GREEN, w=7, a=1.0):
    g.ctx.move_to(x0, y); g.ctx.line_to(x1, y); g.stroke(col, w, a)


def headphones(g, x, y, s, t, mic=0.0, glow=0.0, a=1.0):
    """Over-ear headphones, front view, centred at (x, y) (centre of the band arc)."""
    with sat(g, x, y, s, alpha=a):
        cx = g.ctx
        cx.new_path(); cx.arc(0, 40, 250, math.pi * 1.05, math.pi * 1.95)
        g.stroke('#4A5A6C', 46)
        cx.new_path(); cx.arc(0, 40, 250, math.pi * 1.08, math.pi * 1.92)
        g.stroke('#7A8A9C', 12, .6)
        for side in (-1, 1):
            g.rrect(side * 240 - 18, 0, 36, 110, 12); g.fill('#9AA6B2')
            with g.at(side * 250, 200, 1):
                g.rrect(-95, -120, 190, 240, 80)
                g.paint(g.lgrad(-95, 0, 95, 0, [(0, shade(CUP, .2)), (1, shade(CUP, -.25))]), keep=True)
                g.stroke(CY, 3, .45)
                g.rrect(side * 50 - 25, -100, 50, 200, 24); g.fill('#141C26')   # cushion edge
                if glow > 0:
                    g.glow(0, 0, 150, CY, .35 * glow)
                # microphone dot
                g.circle(-side * 40, -70, 12); g.fill(OR if mic > 0 else '#5A6B7C')
                if mic > 0:
                    for k in range(2):
                        ph = (t * 1.5 + k / 2) % 1
                        cx.new_path(); cx.arc(-side * 40, -70, 14 + ph * 50, 0, math.tau); g.stroke(OR, 3, mic * (1 - ph))


def chip(g, x, y, s, t, label='CHIP', col=CY):
    with sat(g, x, y, s):
        g.rrect(-80, -80, 160, 160, 16); g.fill('#1A2C40', keep=True); g.stroke(col, 4, .8)
        for k in range(5):
            for side in (-1, 1):
                g.rrect(side * 92 - 8, -64 + k * 30, 16, 10, 3); g.fill('#8E9AA6')
                g.rrect(-64 + k * 30, side * 92 - 5, 10, 16, 3); g.fill('#8E9AA6')
        g.text(0, 12, label, 34, col)
        g.glow(0, 0, 110, col, .15 + .1 * math.sin(t * 5))


def head_side(g, x, y, s, col=SIL, rim=CY, phones=True, a=1.0):
    """Faceless head and shoulders, side view facing right, chin near (x, y)."""
    with sat(g, x, y, s, alpha=a):
        cx = g.ctx
        cx.new_path(); cx.move_to(-190, 250); cx.curve_to(-180, 120, -100, 90, 0, 90)
        cx.curve_to(100, 90, 170, 120, 180, 250); cx.close_path()
        g.paint(g.lgrad(-190, 0, 190, 0, [(0, shade(col, .12)), (1, shade(col, -.1))]), keep=True)
        g.stroke(rim, 4, .5)
        g.rrect(-36, 20, 72, 90, 20); g.fill(col)
        g.ellipse(0, -70, 100, 115); g.fill(col, keep=True); g.stroke(rim, 4, .55)
        if phones:
            cx.new_path(); cx.arc(0, -70, 118, math.pi * 1.1, math.pi * 1.9); g.stroke('#4A5A6C', 22)
            g.rrect(-40, -120, 80, 110, 34); g.fill(CUP, keep=True); g.stroke(CY, 3, .5)


def plane(g, x, y, s, t, a=1.0):
    with sat(g, x, y, s, alpha=a):
        g.ellipse(0, 0, 300, 48); g.fill('#E8EEF3')
        g.poly([(-40, 0), (60, 0), (-60, 170), (-110, 170)]); g.fill('#C9D3DD')
        g.poly([(-40, 0), (60, 0), (-60, -150), (-110, -150)]); g.fill('#B9C3CD')
        g.poly([(-240, -10), (-200, -10), (-270, -110), (-300, -110)]); g.fill(OR)
        for k in range(8):
            g.circle(-150 + k * 40, -10, 9); g.fill('#3A5878')
        g.ellipse(-20, 110, 60, 22); g.fill('#9AA6B2')


def cards_icon(g, x, y, kind, t, p):
    with sat(g, x, y, lerp(.5, 1, p), alpha=clamp(p * 2)):
        g.card(-105, -130, 210, 250, '#1A2C40', 34, border='#3A5878')
        if kind == 'plane':
            plane(g, 0, -5, .3, t)
            wave(g, -80, 80, 70, 12, 60, t * 4, OR, 5, jag=.3)
        elif kind == 'alarm':
            g.circle(0, 0, 60); g.fill('#E8EEF3', keep=True); g.stroke(RED, 8)
            for side in (-1, 1):
                g.circle(side * 46, -56, 20); g.fill(RED)
            g.ctx.move_to(0, 0); g.ctx.line_to(0, -38); g.ctx.move_to(0, 0); g.ctx.line_to(26, 10); g.stroke(DARK, 6)
            for side in (-1, 1):
                g.ctx.new_path(); g.ctx.arc(0, 0, 82 + 6 * math.sin(t * 20), math.pi * (.75 if side < 0 else -.25) - .3, math.pi * (.75 if side < 0 else -.25) + .3)
                g.stroke(OR, 4, .8)
        else:
            g.qmark(0, 0, 150, OR, a=.7 + .3 * math.sin(t * 4))


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: noise in, flipped wave in the cup, silence out
    headphones(g, 490, 700, 1.0, I.t, mic=1.0, glow=.7)
    ph = I.t * 4
    y = 900
    wave(g, 20, 150, y, 60, 120, ph, OR, 8, jag=.6)
    wave(g, 165, 320, y, 60, 120, ph + 145 / 120 * math.tau, CY, 6, flip=-1, jag=.6)
    flat(g, 340, 640, y, GREEN, 8)
    g.glow(490, y, 170, GREEN, .25)
    g.text(490, 1000, 'SHHH', 56, GREEN, a=.6 + .4 * math.sin(I.t * 3))
    gizmo(g, 860, 1120, 140, I.t, 'wow', look=(-1, -.3))


def s1(g, u, I):          # sound is a wave of air pressure
    ph = I.t * 3
    for row in range(6):
        for k in range(22):
            x0 = 90 + k * 38
            th = x0 / 160 * math.tau - ph
            x = x0 + 16 * math.sin(th)
            dens = .5 + .5 * math.cos(th)
            g.circle(x, 640 + row * 50, 7 + 3 * dens); g.fill(mix(CY, OR, dens), .45 + .5 * dens)
    pw = ease(prog(u, .6, 1.4))
    wave(g, 90, 900, 1050, 70, 160, -ph + math.pi / 2, GOLD, 7, a=pw)
    with sat(g, 260, 1160, out_back(I.at('squeezing', .45))):
        g.pill(0, 0, 220, 54, OR, 'SQUEEZE', DARK, 28)
    with sat(g, 720, 1160, out_back(I.at('stretching', .45))):
        g.pill(0, 0, 220, 54, CY, 'STRETCH', DARK, 28)


def s2(g, u, I):          # microphones in the earcups listen
    headphones(g, 560, 700, 1.0, I.t, mic=I.at('microphones', .4))
    wave(g, 30, 290, 900, 50, 110, I.t * 4, OR, 7, jag=.6)
    with sat(g, 250, 1120, out_back(I.at('microphones', .45))):
        g.pill(0, 0, 160, 58, OR, 'MIC', DARK, 30)


def s3(g, u, I):          # a chip flips the wave upside down
    ph = I.t * 4
    pf = ease(I.at('flips', 1.0))
    chip(g, 490, 850, .8, I.t)
    wave(g, 60, 400, 850, 70, 130, ph, OR, 7, jag=.5)
    wave(g, 580, 920, 850, 70, 130, ph + 520 / 130 * math.tau, mix(OR, CY, pf), 7, flip=lerp(1, -1, pf), jag=.5)
    with sat(g, 750, 1060, out_back(pf)):
        g.ctx.new_path(); g.ctx.arc(0, 0, 46, -math.pi * .8, math.pi * .8); g.stroke(CY, 7)
        g.poly([(math.cos(math.pi * .8) * 46 - 16, math.sin(math.pi * .8) * 46), (math.cos(math.pi * .8) * 46 + 16, math.sin(math.pi * .8) * 46 - 4),
                (math.cos(math.pi * .8) * 46 - 2, math.sin(math.pi * .8) * 46 + 18)]); g.fill(CY)
    with sat(g, 230, 1060, out_back(prog(u, .2, .7))):
        g.pill(0, 0, 200, 54, OR, 'NOISE', DARK, 28)
    with sat(g, 750, 660, out_back(pf)):
        g.pill(0, 0, 240, 54, CY, 'ANTI-NOISE', DARK, 26)


def s4(g, u, I):          # where noise squeezes, the speaker stretches
    ph = I.t * 2
    y = 850
    wave(g, 80, 900, y, 120, 280, ph, OR, 8)
    wave(g, 80, 900, y, 120, 280, ph, CY, 8, flip=-1, a=ease(prog(u, .3, 1.0)))
    # mark a peak and the matching valley
    xp = 80 + ((math.pi / 2 - ph) % math.tau) / math.tau * 280
    if 120 < xp < 860:
        g.arrow(xp, y - 230, xp, y - 140, OR, 8, 24)
        g.arrow(xp, y + 230, xp, y + 140, CY, 8, 24)
    with sat(g, 250, 600, out_back(I.at('squeezes', .45))):
        g.pill(0, 0, 210, 54, OR, 'PUSH', DARK, 28)
    with sat(g, 730, 1110, out_back(I.at('stretches', .45))):
        g.pill(0, 0, 210, 54, CY, 'PULL', DARK, 28)


def s5(g, u, I):          # peak meets valley: they cancel
    ph = I.t * 3
    pc = ease(I.at('cancel', .9))
    rows = [(640, OR, 1), (800, CY, -1)]
    for (yy, col, fl) in rows:
        wave(g, 120, 860, yy, 60, 180, ph, col, 7, flip=fl, a=1 - .5 * pc)
    g.text(70, 820, '+', 70, '#FFFFFF')
    g.ctx.move_to(120, 905); g.ctx.line_to(860, 905); g.stroke('#5A6B7C', 3)
    wave(g, 120, 860, 1010, 60 * (1 - pc), 180, ph, mix(GOLD, GREEN, pc), 8)
    g.text(70, 1030, '=', 70, '#FFFFFF')
    if pc > .5:
        g.glow(490, 1010, 300, GREEN, .25 * pc)
        with sat(g, 760, 1120, out_back(pc)):
            g.pill(0, 0, 200, 54, GREEN, 'SILENCE', DARK, 28)


def s6(g, u, I):          # destructive interference
    p = ease(prog(u, .1, 1.2))
    ph = I.t * 4
    wave(g, lerp(-200, 120, p), lerp(300, 490, p), 800, 70, 140, ph, OR, 8)
    wave(g, lerp(1180, 860, p), lerp(680, 490, p), 800, 70, 140, -ph, CY, 8, flip=-1)
    if p > .95:
        for k in range(8):
            an = k * math.tau / 8 + I.t
            g.sparkle(490 + math.cos(an) * 60, 800 + math.sin(an) * 60, 16, GOLD, .8)
        g.glow(490, 800, 120, GOLD, .4)
    with sat(g, 490, 1030, out_back(I.at('destructive', .6))):
        g.rrect(-380, -60, 760, 120, 30); g.fill(DARK, .85, keep=True); g.stroke(GOLD, 4, .8)
        g.text(0, 16, 'DESTRUCTIVE *INTERFERENCE*', 40, '#FFFFFF', accent=OR)


def s7(g, u, I):          # it keeps adjusting as the noise changes
    ph = I.t * 4
    amp = 50 + 30 * math.sin(I.t * 1.7)
    wl = 130 + 40 * math.sin(I.t * 1.1)
    wave(g, 80, 900, 700, amp, wl, ph, OR, 7, jag=.4)
    wave(g, 80, 900, 980, amp, wl, ph, CY, 7, flip=-1, jag=.4)
    chip(g, 490, 840, .55, I.t, 'LIVE', GREEN)
    g.ctx.move_to(490, 772); g.ctx.line_to(490, 730); g.stroke(OR, 5, .6, dash=[8, 6])
    g.ctx.move_to(490, 908); g.ctx.line_to(490, 950); g.stroke(CY, 5, .6, dash=[8, 6])
    with sat(g, 760, 1110, out_back(I.at('adjusting', .45))):
        g.pill(0, 0, 230, 54, GREEN, 'NONSTOP', DARK, 28)


def s8(g, u, I):          # best on steady low sounds: engine hum
    plane(g, 500, 680, .8, I.t)
    ph = I.t * 2
    wave(g, 80, 900, 960, 60, 300, ph, OR, 8, a=.9)
    pc = ease(prog(u, 1.4, 2.4))
    wave(g, 80, 900, 960, 60, 300, ph, CY, 8, flip=-1, a=pc)
    if pc > .9:
        flat(g, 80, 900, 960, GREEN, 6, .8)
    with sat(g, 250, 1110, out_back(I.at('low', .45))):
        g.pill(0, 0, 230, 56, OR, 'LOW HUM', DARK, 28)
    with sat(g, 760, 1110, out_back(I.at('hum', .5))):
        g.circle(0, 0, 48); g.fill(GREEN)
        g.check(0, 4, .9, DARK)


def s9(g, u, I):          # sudden or complex sounds like voices are harder
    for k, (x, y) in enumerate(((230, 680), (700, 650))):
        with sat(g, x, y, out_back(prog(u, .1 + k * .3, .6 + k * .3))):
            g.rrect(-140, -70, 280, 140, 40); g.fill('#E8EEF3')
            g.poly([(-60, 60), (-20, 60), (-80, 110)]); g.fill('#E8EEF3')
            wave(g, -110, 110, 0, 34, 40, I.t * 9 + k, OR, 5, jag=1.0, env=lambda xx: .4 + .6 * abs(math.sin(xx / 30 + I.t * 3)))
    headphones(g, 490, 860, .6, I.t)
    for k in range(3):
        xx = 200 + k * 290
        g.ctx.move_to(xx, 1000); g.ctx.line_to(xx + 40 * math.sin(I.t * 6 + k), 1080)
        g.stroke(OR, 5, .7)
    with sat(g, 490, 1150, out_back(I.at('voices', .45))):
        g.pill(0, 0, 300, 56, OR, 'SNEAKS THROUGH', DARK, 26)


def s10(g, u, I):         # padding blocks the rest
    # cross-section of an earcup with thick foam
    g.rrect(380, 640, 300, 480, 110); g.fill(CUP, keep=True); g.stroke(CY, 3, .5)
    for k in range(9):
        for j in range(3):
            g.circle(420 + j * 30 + (k % 2) * 12, 680 + k * 48, 18); g.fill('#5A6B7C', .8)
    ph = I.t * 6
    pb = ease(prog(u, .4, 1.4))
    wave(g, 60, lerp(200, 410, pb), 880, 40, 50, ph, RED, 6, jag=.5)
    if pb > .9:
        g.cross(330, 760, 1.0, RED)
    head_side(g, 780, 900, .7, phones=False)
    with sat(g, 250, 1110, out_back(I.at('padding', .45))):
        g.pill(0, 0, 230, 56, CY, 'PADDING', DARK, 28)


def s11(g, u, I):         # patented in the 1930s
    with sat(g, 470, 860, out_back(prog(u, .1, .7)), rot=-.04):
        g.card(-250, -310, 500, 580, PAPER, 18, border='#C9B48A')
        g.text(0, -230, 'PATENT', 36, '#5A4A2A')
        for k in range(4):
            g.rrect(-190, -190 + k * 32, 380 - (k % 3) * 70, 10, 5); g.fill('#B9A982', .7)
        wave(g, -190, 190, 20, 50, 120, 0, '#5A4A2A', 4)
        wave(g, -190, 190, 150, 50, 120, 0, '#5A4A2A', 4, flip=-1)
        g.ctx.move_to(-190, 230); g.ctx.line_to(190, 230); g.stroke('#5A4A2A', 4)
    with sat(g, 780, 620, out_back(I.at('1930s', .45))):
        g.pill(0, 0, 200, 64, OR, '1930s', DARK, 36)


def s12(g, u, I):         # Bose says a noisy 1978 flight sparked it
    # cabin window with clouds, a faceless passenger
    g.rrect(520, 620, 330, 400, 140); g.fill('#9AA6B2')
    g.rrect(550, 650, 270, 340, 120); g.fill('#5CA8E8')
    with g.clip_rect(550, 650, 270, 340, 120):
        for k in range(3):
            g.cloud(560 + ((I.t * 80 + k * 140) % 420) - 60, 760 + k * 80, .6, '#FFFFFF', .9)
    head_side(g, 330, 900, .9)
    for k in range(3):
        ph = (I.t * .8 + k / 3) % 1
        g.ctx.new_path(); g.ctx.arc(330, 790, 150 + ph * 140, math.pi * 1.15, math.pi * 1.6); g.stroke(OR, 5, 1 - ph)
    with sat(g, 680, 1110, out_back(I.at('1978', .45))):
        g.pill(0, 0, 180, 62, OR, '1978', DARK, 36)
    with sat(g, 250, 600, out_back(I.at('noisy', .45))):
        g.pill(0, 0, 200, 54, RED, 'NOISY!', '#FFFFFF', 28)


def s13(g, u, I):         # first headset was made for pilots
    # cockpit: windscreen frame and a dash
    g.poly([(80, 560), (900, 560), (840, 900), (140, 900)]); g.fill('#1A3A5C')
    g.ctx.move_to(490, 560); g.ctx.line_to(490, 900); g.stroke('#3A4654', 14)
    for k in range(4):
        g.cloud(150 + ((I.t * 60 + k * 230) % 900) - 100, 640 + (k % 2) * 90, .5, '#FFFFFF', .6)
    g.rrect(60, 900, 860, 280, 20); g.fill('#2A3646')
    for k in range(5):
        g.circle(170 + k * 160, 980, 40); g.fill('#0E1A2A', keep=True); g.stroke(GREEN, 4, .7)
        g.ctx.move_to(170 + k * 160, 980); g.ctx.line_to(170 + k * 160 + 30 * math.cos(I.t + k), 980 + 30 * math.sin(I.t + k)); g.stroke(GREEN, 4)
    head_side(g, 330, 830, .75)
    with sat(g, 720, 1110, out_back(I.at('pilots', .45))):
        g.pill(0, 0, 200, 58, CY, 'PILOTS', DARK, 30)
    with sat(g, 760, 640, out_back(I.at('first', .45))):
        g.pill(0, 0, 170, 54, OR, '1989', DARK, 30)


def s14(g, u, I):         # what noise would you erase?
    for k, (x, kind) in enumerate(((215, 'plane'), (490, 'alarm'), (765, 'what'))):
        cards_icon(g, x, 760, kind, I.t, out_back(prog(u, .1 + k * .2, .55 + k * .2)))
    gizmo(g, 490, 1050, 200, I.t, 'think', look=(0, -.6))


SHOTS = {0: s0, 1: s1, 2: s2, 3: s3, 4: s4, 5: s5, 6: s6, 7: s7, 8: s8, 9: s9, 10: s10, 11: s11, 12: s12, 13: s13, 14: s14}
