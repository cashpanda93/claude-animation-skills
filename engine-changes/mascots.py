"""The new-page mascots, drawn in cairo. Each: draw(g, x, y, size, t, pose).

(x, y) is the centre of the character, size is roughly its height in px.
Poses: idle, wave, think, wow, sleep, goggles (Chef Tomato), point.
"""
import math

from core.gfx import ease, rgb, shade


def _blink(t, seed=0.0):
    ph = (t + seed) % 3.7
    return .12 if ph < .12 else 1.0


def _eyes(g, x, y, r, t, look=(0, 0), seed=0.0, pupil='#1B1B2F', white='#FFFFFF', closed=False):
    k = 0.08 if closed else _blink(t, seed)
    for side in (-1, 1):
        ex = x + side * r * 1.25
        g.ellipse(ex, y, r, r * k); g.fill(white)
        if k > .5:
            g.circle(ex + look[0] * r * .35, y + look[1] * r * .35, r * .55); g.fill(pupil)
            g.circle(ex + look[0] * r * .35 - r * .18, y + look[1] * r * .35 - r * .2, r * .18); g.fill('#FFFFFF')
        else:
            g.ctx.move_to(ex - r, y); g.ctx.line_to(ex + r, y); g.stroke(pupil, r * .25)


def _smile(g, x, y, w, col='#1B1B2F', open_=False, lw=6):
    cx = g.ctx
    if open_:
        cx.move_to(x - w, y); cx.curve_to(x - w * .6, y + w * 1.2, x + w * .6, y + w * 1.2, x + w, y); cx.close_path()
        g.fill(col)
        g.ellipse(x, y + w * .55, w * .45, w * .22); g.fill('#FF6B6B')
    else:
        cx.move_to(x - w, y); cx.curve_to(x - w * .5, y + w * .7, x + w * .5, y + w * .7, x + w, y)
        g.stroke(col, lw)


def _arm_wave(g, x, y, s, t, col, side=1, wave=True, length=1.0):
    ang = (-2.2 if side > 0 else -0.95) + (.35 * math.sin(t * 9) if wave else 0)
    if side < 0:
        ang = math.pi - ang
    ex, ey = x + math.cos(ang) * 70 * s * length, y + math.sin(ang) * 70 * s * length
    g.ctx.move_to(x, y); g.ctx.line_to(ex, ey); g.stroke(col, 16 * s)
    g.circle(ex, ey, 13 * s); g.fill(col)


# ---------------------------------------------------------------- Spark: yellow lightbulb with rays
def spark(g, x, y, size, t, pose='idle', look=(0, 0)):
    s = size / 300
    bob = math.sin(t * 2.6) * 8 * s
    y += bob
    glow_k = .55 + .15 * math.sin(t * 3)
    if pose == 'wow':
        glow_k = .9
    g.glow(x, y - 30 * s, 220 * s, '#FFE45C', glow_k)
    cx = g.ctx
    # rays
    for i in range(9):
        ang = -math.pi + i * math.pi / 8
        r0, r1 = 118 * s, (150 + 14 * math.sin(t * 6 + i)) * s
        cx.move_to(x + math.cos(ang) * r0, y - 30 * s + math.sin(ang) * r0)
        cx.line_to(x + math.cos(ang) * r1, y - 30 * s + math.sin(ang) * r1)
    g.stroke('#FFD700', 12 * s)
    # base (screw)
    g.rrect(x - 42 * s, y + 62 * s, 84 * s, 70 * s, 16 * s)
    g.paint(g.lgrad(x - 42 * s, 0, x + 42 * s, 0, [(0, '#8A93A6'), (.5, '#E3E8F0'), (1, '#6B7385')]))
    for k in range(3):
        cx.move_to(x - 42 * s, y + (78 + k * 18) * s); cx.line_to(x + 42 * s, y + (82 + k * 18) * s)
    g.stroke('#5B6375', 5 * s)
    g.ellipse(x, y + 140 * s, 22 * s, 10 * s); g.fill('#3B4150')
    # bulb
    cx.move_to(x - 44 * s, y + 66 * s)
    cx.curve_to(x - 50 * s, y + 20 * s, x - 108 * s, y - 10 * s, x - 108 * s, y - 70 * s)
    cx.curve_to(x - 108 * s, y - 140 * s, x - 56 * s, y - 182 * s, x, y - 182 * s)
    cx.curve_to(x + 56 * s, y - 182 * s, x + 108 * s, y - 140 * s, x + 108 * s, y - 70 * s)
    cx.curve_to(x + 108 * s, y - 10 * s, x + 50 * s, y + 20 * s, x + 44 * s, y + 66 * s)
    cx.close_path()
    g.paint(g.rgrad(x - 35 * s, y - 110 * s, 190 * s, [(0, '#FFFBE0'), (.45, '#FFE14A'), (1, '#F5B800')]), keep=True)
    g.stroke('#E0A000', 5 * s)
    g.ellipse(x - 52 * s, y - 120 * s, 18 * s, 32 * s); g.fill('#FFFFFF', .65)
    # face
    closed = pose == 'sleep'
    _eyes(g, x, y - 80 * s, 17 * s, t, look, 0.3, closed=closed)
    if pose == 'wow':
        g.ellipse(x, y - 30 * s, 16 * s, 20 * s); g.fill('#5A3A00')
    elif pose == 'think':
        g.ctx.move_to(x - 18 * s, y - 32 * s); g.ctx.line_to(x + 20 * s, y - 38 * s); g.stroke('#5A3A00', 6 * s)
    else:
        _smile(g, x, y - 42 * s, 26 * s, '#5A3A00', open_=pose in ('wave', 'idle'), lw=6 * s)
    for side in (-1, 1):
        g.ellipse(x + side * 58 * s, y - 50 * s, 14 * s, 9 * s); g.fill('#FF8A65', .6)
    # arms
    if pose == 'wave':
        _arm_wave(g, x + 96 * s, y - 40 * s, s, t, '#E0A000', 1)
    if pose == 'think':
        g.ctx.move_to(x - 96 * s, y - 30 * s); g.ctx.curve_to(x - 120 * s, y + 10 * s, x - 60 * s, y + 10 * s, x - 40 * s, y - 15 * s)
        g.stroke('#E0A000', 14 * s); g.circle(x - 38 * s, y - 18 * s, 12 * s); g.fill('#E0A000')


# ---------------------------------------------------------------- Hoot: purple night owl, green belly
def hoot(g, x, y, size, t, pose='idle', look=(0, 0)):
    s = size / 300
    y += math.sin(t * 2) * 5 * s
    tilt = math.sin(t * 1.3) * .06 + (.18 if pose == 'think' else 0)
    with g.at(x, y, 1, rot=tilt):
        g.glow(0, 0, 200 * s, '#39FF88', .12)
        # body
        g.ctx.move_to(0, -150 * s)
        g.ctx.curve_to(105 * s, -150 * s, 125 * s, -40 * s, 118 * s, 40 * s)
        g.ctx.curve_to(110 * s, 125 * s, 60 * s, 150 * s, 0, 150 * s)
        g.ctx.curve_to(-60 * s, 150 * s, -110 * s, 125 * s, -118 * s, 40 * s)
        g.ctx.curve_to(-125 * s, -40 * s, -105 * s, -150 * s, 0, -150 * s)
        g.paint(g.rgrad(-30 * s, -80 * s, 230 * s, [(0, '#8A5CE0'), (.6, '#5B2BB0'), (1, '#3B1470')]))
        # ear tufts
        for side in (-1, 1):
            g.poly([(side * 60 * s, -138 * s), (side * 112 * s, -200 * s), (side * 104 * s, -110 * s)]); g.fill('#4A1E95')
        # belly
        g.ellipse(0, 70 * s, 70 * s, 72 * s)
        g.paint(g.rgrad(0, 50 * s, 80 * s, [(0, '#9DFFC4'), (1, '#39D97A')]))
        for k in range(3):
            for j in range(-1, 2):
                g.ctx.arc(j * 28 * s, (40 + k * 26) * s, 10 * s, .15 * math.pi, .85 * math.pi); g.stroke('#2AA860', 4 * s)
        # wings
        flap = math.sin(t * 10) * .5 if pose in ('wave', 'wow') else 0
        for side in (-1, 1):
            with g.at(side * 112 * s, 10 * s, 1, rot=side * (.15 + (flap if side > 0 else 0))):
                g.ellipse(0, 50 * s, 34 * s, 80 * s); g.fill('#4A1E95')
        # eye discs
        for side in (-1, 1):
            g.circle(side * 50 * s, -60 * s, 50 * s)
            g.paint(g.rgrad(side * 50 * s, -60 * s, 50 * s, [(0, '#FFFFFF'), (.8, '#EDE3FF'), (1, '#C9B3F5')]))
        k = .1 if pose == 'sleep' else _blink(t, 1.1)
        for side in (-1, 1):
            ex = side * 50 * s
            if k > .5:
                big = 1.25 if pose == 'wow' else 1
                g.circle(ex + look[0] * 12 * s, -60 * s + look[1] * 12 * s, 26 * s * big); g.fill('#1A0B33')
                g.circle(ex + look[0] * 12 * s - 8 * s, -68 * s + look[1] * 12 * s, 8 * s); g.fill('#39FF88')
            else:
                g.ctx.arc(ex, -60 * s, 26 * s, .1 * math.pi, .9 * math.pi); g.stroke('#1A0B33', 7 * s)
        # beak
        g.poly([(-16 * s, -22 * s), (16 * s, -22 * s), (0, 8 * s)]); g.fill('#FFB830')
        # feet
        for side in (-1, 1):
            for j in (-1, 0, 1):
                g.ellipse(side * 40 * s + j * 13 * s, 152 * s, 8 * s, 12 * s); g.fill('#FFB830')


# ---------------------------------------------------------------- Pip: orange fox, cream muzzle, pink cheeks
def pip(g, x, y, size, t, pose='idle', look=(0, 0)):
    s = size / 300
    y += abs(math.sin(t * 3)) * -10 * s if pose in ('wave', 'wow') else math.sin(t * 2.2) * 5 * s
    O, D, C = '#FF8A3D', '#E5661A', '#FFF1DC'
    with g.at(x, y, 1, rot=math.sin(t * 1.6) * .05 + (.15 if pose == 'think' else 0)):
        # tail
        sw = math.sin(t * 3) * .25
        with g.at(90 * s, 110 * s, 1, rot=-.6 + sw):
            g.ellipse(70 * s, 0, 80 * s, 38 * s); g.fill(O)
            g.ellipse(130 * s, 0, 28 * s, 26 * s); g.fill(C)
        # body
        g.ellipse(0, 105 * s, 82 * s, 70 * s); g.paint(g.rgrad(-20 * s, 80 * s, 110 * s, [(0, '#FFAA66'), (1, D)]))
        g.ellipse(0, 120 * s, 46 * s, 48 * s); g.fill(C)
        # ears
        for side in (-1, 1):
            g.poly([(side * 40 * s, -95 * s), (side * 105 * s, -175 * s), (side * 112 * s, -60 * s)]); g.fill(O)
            g.poly([(side * 58 * s, -92 * s), (side * 100 * s, -148 * s), (side * 102 * s, -78 * s)]); g.fill('#FFC8D2')
        # head
        g.ctx.move_to(0, -120 * s)
        g.ctx.curve_to(95 * s, -120 * s, 128 * s, -50 * s, 120 * s, 0)
        g.ctx.curve_to(105 * s, 40 * s, 40 * s, 62 * s, 0, 62 * s)
        g.ctx.curve_to(-40 * s, 62 * s, -105 * s, 40 * s, -120 * s, 0)
        g.ctx.curve_to(-128 * s, -50 * s, -95 * s, -120 * s, 0, -120 * s)
        g.paint(g.rgrad(-30 * s, -70 * s, 170 * s, [(0, '#FFB173'), (.7, O), (1, D)]))
        # muzzle
        g.ctx.move_to(-78 * s, 0); g.ctx.curve_to(-60 * s, 58 * s, 60 * s, 58 * s, 78 * s, 0)
        g.ctx.curve_to(40 * s, -18 * s, -40 * s, -18 * s, -78 * s, 0); g.fill(C)
        g.ellipse(0, 6 * s, 16 * s, 11 * s); g.fill('#3A2418')
        # cheeks
        for side in (-1, 1):
            g.ellipse(side * 76 * s, 8 * s, 20 * s, 13 * s); g.fill('#FF7FA0', .75)
        _eyes(g, 0, -40 * s, 15 * s, t, look, .7, pupil='#3A2418', white='#FFFFFF', closed=pose == 'sleep')
        if pose == 'wow':
            g.ellipse(0, 34 * s, 11 * s, 14 * s); g.fill('#3A2418')
        else:
            _smile(g, 0, 24 * s, 18 * s, '#3A2418', open_=pose in ('wave', 'idle'), lw=5 * s)
        # arms
        if pose == 'wave':
            _arm_wave(g, 70 * s, 80 * s, s, t, D, 1)
        elif pose == 'think':
            g.ctx.move_to(-60 * s, 90 * s); g.ctx.curve_to(-50 * s, 60 * s, -10 * s, 70 * s, -5 * s, 45 * s); g.stroke(D, 16 * s)


# ---------------------------------------------------------------- Chef Tomato: red tomato in a white chef's hat
def chef(g, x, y, size, t, pose='idle', look=(0, 0)):
    s = size / 300
    y += math.sin(t * 2.4) * 6 * s
    with g.at(x, y, 1, rot=math.sin(t * 1.5) * .04 + (.12 if pose == 'think' else 0)):
        g.shadow(0, 140 * s, 100 * s, 16 * s, .25)
        # tomato body
        g.ctx.move_to(0, -95 * s)
        g.ctx.curve_to(85 * s, -110 * s, 135 * s, -40 * s, 128 * s, 25 * s)
        g.ctx.curve_to(120 * s, 105 * s, 60 * s, 135 * s, 0, 132 * s)
        g.ctx.curve_to(-60 * s, 135 * s, -120 * s, 105 * s, -128 * s, 25 * s)
        g.ctx.curve_to(-135 * s, -40 * s, -85 * s, -110 * s, 0, -95 * s)
        g.paint(g.rgrad(-40 * s, -40 * s, 200 * s, [(0, '#FF7A66'), (.55, '#E6392B'), (1, '#A81E14')]))
        g.ellipse(-60 * s, -40 * s, 20 * s, 34 * s); g.fill('#FFFFFF', .35)
        # leaves
        for i in range(5):
            ang = -math.pi / 2 + (i - 2) * .55
            with g.at(0, -96 * s, 1, rot=ang + math.pi / 2):
                g.ellipse(0, -28 * s, 13 * s, 34 * s); g.fill('#3FA34D')
        # chef hat
        g.rrect(-70 * s, -165 * s, 140 * s, 70 * s, 12 * s); g.fill('#FFFFFF')
        for dx, dy, r in ((-55, -195, 48), (0, -225, 58), (55, -195, 48)):
            g.circle(dx * s, dy * s, r * s)
        g.paint(g.rgrad(-20 * s, -230 * s, 120 * s, [(0, '#FFFFFF'), (1, '#E6E1D8')]))
        g.ctx.move_to(-70 * s, -120 * s); g.ctx.line_to(70 * s, -120 * s); g.stroke('#E0D8CC', 4 * s)
        # face
        _eyes(g, 0, -10 * s, 17 * s, t, look, .2, closed=pose == 'sleep')
        if pose == 'goggles':
            for side in (-1, 1):
                g.circle(side * 21 * s, -10 * s, 34 * s); g.fill('#7FD8FF', .45)
                g.circle(side * 21 * s, -10 * s, 34 * s); g.stroke('#2B3A55', 9 * s)
            g.ctx.move_to(-55 * s, -14 * s); g.ctx.line_to(-128 * s, -6 * s)
            g.ctx.move_to(55 * s, -14 * s); g.ctx.line_to(128 * s, -6 * s); g.stroke('#2B3A55', 9 * s)
        if pose == 'wow':
            g.ellipse(0, 50 * s, 14 * s, 18 * s); g.fill('#5A1008')
        else:
            _smile(g, 0, 40 * s, 26 * s, '#5A1008', open_=pose in ('wave', 'idle', 'goggles'), lw=6 * s)
        for side in (-1, 1):
            g.ellipse(side * 70 * s, 28 * s, 16 * s, 10 * s); g.fill('#FFB3A0', .6)
        # mustache
        for side in (-1, 1):
            g.ctx.move_to(0, 22 * s); g.ctx.curve_to(side * 20 * s, 8 * s, side * 44 * s, 14 * s, side * 50 * s, 28 * s)
            g.ctx.curve_to(side * 34 * s, 26 * s, side * 16 * s, 30 * s, 0, 28 * s); g.fill('#5A1008')
        if pose == 'wave':
            _arm_wave(g, 118 * s, 40 * s, s, t, '#3FA34D', 1)



# ---------------------------------------------------------------- Volt: teal battery with a charge meter (Upgrade Daily)
def volt(g, x, y, size, t, pose='idle', look=(0, 0)):
    s = size / 300
    y += math.sin(t * 2.4) * 7 * s
    cx = g.ctx
    g.glow(x, y, 200 * s, '#2EF2D0', .35 + (.3 if pose == 'wow' else 0))
    # terminal nub
    g.rrect(x - 30 * s, y - 150 * s, 60 * s, 26 * s, 8 * s)
    g.paint(g.lgrad(x - 30 * s, 0, x + 30 * s, 0, [(0, '#7C8A90'), (.5, '#E8F1F2'), (1, '#5E6B70')]))
    # body
    g.rrect(x - 88 * s, y - 128 * s, 176 * s, 250 * s, 34 * s)
    g.paint(g.lgrad(x - 88 * s, 0, x + 88 * s, 0, [(0, '#0E1A1C'), (.5, '#1E3236'), (1, '#0A1416')]), keep=True)
    g.stroke('#2EF2D0', 6 * s)
    # charge meter on the lower half: level pulses up, full on 'wow'
    lvl = 1.0 if pose == 'wow' else (.35 if pose == 'sleep' else .7 + .08 * math.sin(t * 2))
    hgt = 108 * s
    g.rrect(x - 66 * s, y + 104 * s - hgt * lvl, 132 * s, hgt * lvl, 14 * s)
    g.paint(g.vgrad(y + 104 * s - hgt, y + 104 * s, [(0, '#7DFFE9'), (1, '#12B89C')]))
    # bolt on the meter
    g.poly([(x + 6 * s, y - 8 * s), (x - 18 * s, y + 46 * s), (x + 2 * s, y + 46 * s), (x - 8 * s, y + 92 * s),
            (x + 22 * s, y + 30 * s), (x + 2 * s, y + 30 * s)])
    g.fill('#FFC857')
    # face on the top half
    _eyes(g, x, y - 72 * s, 15 * s, t, look, 0.6, pupil='#021A1C', closed=pose == 'sleep')
    if pose == 'wow':
        g.ellipse(x, y - 34 * s, 13 * s, 16 * s); g.fill('#2EF2D0')
    elif pose == 'think':
        cx.move_to(x - 16 * s, y - 34 * s); cx.line_to(x + 18 * s, y - 40 * s); g.stroke('#2EF2D0', 5 * s)
    else:
        _smile(g, x, y - 42 * s, 22 * s, '#2EF2D0', open_=False, lw=6 * s)
    for side in (-1, 1):
        g.ellipse(x + side * 52 * s, y - 50 * s, 11 * s, 7 * s); g.fill('#2EF2D0', .35)
    # arms and legs
    for side in (-1, 1):
        cx.move_to(x + side * 40 * s, y + 122 * s); cx.line_to(x + side * 46 * s, y + 160 * s); g.stroke('#2EF2D0', 12 * s)
        g.ellipse(x + side * 52 * s, y + 164 * s, 22 * s, 10 * s); g.fill('#2EF2D0')
    if pose in ('wave', 'idle', 'wow', 'point'):
        _arm_wave(g, x + 88 * s, y - 10 * s, s, t, '#2EF2D0', 1, wave=pose == 'wave')
        _arm_wave(g, x - 88 * s, y - 10 * s, s, t, '#2EF2D0', -1, wave=False)
    elif pose == 'think':
        cx.move_to(x - 88 * s, y); cx.curve_to(x - 120 * s, y + 30 * s, x - 70 * s, y - 20 * s, x - 40 * s, y - 20 * s)
        g.stroke('#2EF2D0', 12 * s); g.circle(x - 38 * s, y - 22 * s, 11 * s); g.fill('#2EF2D0')


# ---------------------------------------------------------------- Gizmo: small silver robot, cyan screen face, orange antenna (Invented Daily)
def gizmo(g, x, y, size, t, pose='idle', look=(0, 0)):
    s = size / 300
    y += math.sin(t * 2.8) * 7 * s
    cx = g.ctx
    g.glow(x, y - 40 * s, 200 * s, '#3DE8FF', .3 + (.3 if pose == 'wow' else 0))
    # antenna
    cx.move_to(x, y - 140 * s); cx.line_to(x + 6 * s * math.sin(t * 3), y - 186 * s); g.stroke('#B9C4CF', 6 * s)
    g.glow(x, y - 192 * s, 30 * s, '#FF8A1F', .6 + .3 * math.sin(t * 5))
    g.circle(x + 6 * s * math.sin(t * 3), y - 192 * s, 14 * s); g.fill('#FF8A1F')
    # head
    g.rrect(x - 105 * s, y - 145 * s, 210 * s, 150 * s, 40 * s)
    g.paint(g.lgrad(x - 105 * s, 0, x + 105 * s, 0, [(0, '#8C99A6'), (.45, '#F2F6FA'), (1, '#7A8794')]), keep=True)
    g.stroke('#5D6A77', 4 * s)
    for side in (-1, 1):
        g.rrect(x + side * 113 * s - 10 * s, y - 95 * s, 20 * s, 50 * s, 8 * s); g.fill('#FF8A1F')
    # screen face
    g.rrect(x - 82 * s, y - 124 * s, 164 * s, 108 * s, 26 * s); g.fill('#0B1A2A')
    g.glow(x, y - 70 * s, 90 * s, '#3DE8FF', .25)
    if pose == 'sleep':
        for side in (-1, 1):
            cx.move_to(x + side * 34 * s - 14 * s, y - 78 * s); cx.line_to(x + side * 34 * s + 14 * s, y - 78 * s)
        g.stroke('#3DE8FF', 6 * s)
    else:
        k = 1 if pose == 'wow' else (0.15 if (t % 3.3) < .12 else 1)
        for side in (-1, 1):
            g.ellipse(x + side * 34 * s + look[0] * 6 * s, y - 82 * s + look[1] * 6 * s, 14 * s, 18 * s * k); g.fill('#3DE8FF')
    if pose == 'wow':
        g.ellipse(x, y - 44 * s, 11 * s, 9 * s); g.fill('#3DE8FF')
    elif pose == 'think':
        cx.move_to(x - 14 * s, y - 44 * s); cx.line_to(x + 16 * s, y - 48 * s); g.stroke('#3DE8FF', 5 * s)
    else:
        _smile(g, x, y - 50 * s, 18 * s, '#3DE8FF', lw=5 * s)
    # body
    g.rrect(x - 70 * s, y + 12 * s, 140 * s, 110 * s, 30 * s)
    g.paint(g.lgrad(x - 70 * s, 0, x + 70 * s, 0, [(0, '#8C99A6'), (.45, '#EEF3F8'), (1, '#7A8794')]), keep=True)
    g.stroke('#5D6A77', 4 * s)
    g.circle(x, y + 66 * s, 22 * s); g.fill('#FF8A1F')
    g.circle(x, y + 66 * s, 10 * s); g.fill('#FFD2A6')
    # wheels / feet
    for side in (-1, 1):
        g.ellipse(x + side * 40 * s, y + 132 * s, 30 * s, 14 * s); g.fill('#3A4652')
    # arms
    col = '#B9C4CF'
    if pose in ('wave', 'idle', 'wow', 'point'):
        _arm_wave(g, x + 70 * s, y + 40 * s, s, t, col, 1, wave=pose == 'wave')
        _arm_wave(g, x - 70 * s, y + 40 * s, s, t, col, -1, wave=False)
    elif pose == 'think':
        cx.move_to(x - 70 * s, y + 50 * s); cx.curve_to(x - 110 * s, y + 20 * s, x - 70 * s, y - 20 * s, x - 40 * s, y - 20 * s)
        g.stroke(col, 14 * s); g.circle(x - 38 * s, y - 22 * s, 12 * s); g.fill('#FF8A1F')


# ---------------------------------------------------------------- Atlas: spinning globe, ocean blue and parchment (Map Mysteries)
def atlas(g, x, y, size, t, pose='idle', look=(0, 0)):
    s = size / 300
    y += math.sin(t * 2.3) * 7 * s
    cx = g.ctx
    OCEAN = '#1E6FA8'
    LAND = '#E8D7A8'
    g.glow(x, y - 10 * s, 220 * s, '#5CC8FF', .3 + (.25 if pose == 'wow' else 0))
    spin = t * .35
    # little stand
    g.poly([(x - 36 * s, y + 158 * s), (x + 36 * s, y + 158 * s), (x + 14 * s, y + 118 * s), (x - 14 * s, y + 118 * s)])
    g.fill('#8A6A3A')
    # sphere
    g.circle(x, y, 132 * s)
    g.paint(g.rgrad(x - 40 * s, y - 50 * s, 220 * s, [(0, '#8FD8FF'), (.55, OCEAN), (1, '#0E3E63')]), keep=True)
    with g.clip_rect(x - 132 * s, y - 132 * s, 264 * s, 264 * s, 132 * s):
        # continents: soft blobs that drift sideways to sell the spin
        blobs = [(-70, -40, 46, 30), (10, -60, 38, 26), (60, 10, 42, 34), (-30, 50, 50, 28), (-90, 20, 30, 22)]
        for bx, by, bw, bh in blobs:
            px = x + ((bx * s + spin * 60 * s) % (280 * s)) - 140 * s
            g.ellipse(px, y + by * s, bw * s, bh * s); g.fill(LAND, .92)
        for lat in (-60, -20, 20, 60):
            g.ellipse(x, y + lat * s * .9, 132 * s, 10 * s); g.stroke('#FFFFFF', 2 * s, .18)
    g.circle(x, y, 132 * s); g.stroke('#0E3E63', 6 * s)
    g.ellipse(x - 44 * s, y - 50 * s, 34 * s, 50 * s); g.fill('#FFFFFF', .22)
    # face
    closed = pose == 'sleep'
    _eyes(g, x, y + 14 * s, 16 * s, t, look, .4, pupil='#0E3E63', closed=closed)
    if pose == 'wow':
        g.ellipse(x, y + 58 * s, 13 * s, 16 * s); g.fill('#0E3E63')
    elif pose == 'think':
        cx.move_to(x - 16 * s, y + 56 * s); cx.line_to(x + 18 * s, y + 50 * s); g.stroke('#0E3E63', 5 * s)
    else:
        _smile(g, x, y + 46 * s, 22 * s, '#0E3E63', open_=pose in ('wave', 'idle'), lw=5 * s)
    for side in (-1, 1):
        g.ellipse(x + side * 54 * s, y + 38 * s, 12 * s, 8 * s); g.fill('#FF9A6B', .45)
    # a pin stuck in the globe, doubling as a compass point
    with g.at(x + 70 * s, y - 70 * s, 1, rot=.5):
        g.droplet(0, 0, 26 * s, '#FF4D6A')
        g.circle(0, -2 * s, 9 * s); g.fill('#FFFFFF')
    # arms
    if pose == 'wave':
        _arm_wave(g, x + 118 * s, y + 30 * s, s, t, OCEAN, 1)
    elif pose == 'think':
        cx.move_to(x - 118 * s, y + 40 * s); cx.curve_to(x - 150 * s, y + 70 * s, x - 90 * s, y + 70 * s, x - 70 * s, y + 46 * s)
        g.stroke(OCEAN, 14 * s); g.circle(x - 68 * s, y + 42 * s, 11 * s); g.fill(OCEAN)
    elif pose == 'point':
        cx.move_to(x - 118 * s, y + 30 * s); cx.line_to(x - 180 * s, y + 4 * s); g.stroke(OCEAN, 14 * s)
        g.circle(x - 180 * s, y + 4 * s, 11 * s); g.fill(OCEAN)


# ---------------------------------------------------------------- Octagon: red-and-white cage badge (MMA in 30 Seconds)
def octagon(g, x, y, size, t, pose='idle', look=(0, 0)):
    s = size / 300
    y += math.sin(t * 2.2) * 6 * s
    cx = g.ctx
    RED, DARK = '#E10600', '#4A0000'
    g.glow(x, y, 220 * s, '#E10600', .3 + (.25 if pose == 'wow' else 0))
    R = 132 * s
    pts = [(x + R * math.cos(-math.pi / 2 + math.pi / 8 + i * math.pi / 4),
            y + R * math.sin(-math.pi / 2 + math.pi / 8 + i * math.pi / 4)) for i in range(8)]
    g.poly(pts)
    g.paint(g.rgrad(x - 40 * s, y - 50 * s, 220 * s, [(0, '#FF4A3D'), (.6, RED), (1, DARK)]), keep=True)
    g.stroke('#FFFFFF', 7 * s)
    with g.clip_rect(x - R, y - R, R * 2, R * 2, 0):
        for k in range(-2, 6):
            cx.move_to(x - R + k * 46 * s, y - R); cx.line_to(x - R + k * 46 * s + R * 2, y + R)
            cx.move_to(x + R - k * 46 * s, y - R); cx.line_to(x + R - k * 46 * s - R * 2, y + R)
        g.stroke('#FFFFFF', 2 * s, .16)
    closed = pose == 'sleep'
    _eyes(g, x, y - 10 * s, 17 * s, t, look, .3, pupil=DARK, closed=closed)
    if pose == 'wow':
        g.ellipse(x, y + 34 * s, 14 * s, 18 * s); g.fill(DARK)
    elif pose == 'think':
        cx.move_to(x - 16 * s, y + 32 * s); cx.line_to(x + 18 * s, y + 26 * s); g.stroke(DARK, 5 * s)
    else:
        _smile(g, x, y + 22 * s, 24 * s, DARK, open_=pose in ('wave', 'idle'), lw=6 * s)
    for side in (-1, 1):
        g.ellipse(x + side * 58 * s, y + 14 * s, 12 * s, 8 * s); g.fill('#FFB3A0', .45)
    if pose == 'wave':
        _arm_wave(g, x + 118 * s, y + 10 * s, s, t, '#FFFFFF', 1)
    elif pose == 'think':
        cx.move_to(x - 118 * s, y + 20 * s); cx.curve_to(x - 150 * s, y + 50 * s, x - 90 * s, y + 50 * s, x - 70 * s, y + 26 * s)
        g.stroke('#FFFFFF', 14 * s); g.circle(x - 68 * s, y + 22 * s, 11 * s); g.fill('#FFFFFF')
    elif pose == 'point':
        cx.move_to(x - 118 * s, y + 10 * s); cx.line_to(x - 180 * s, y - 16 * s); g.stroke('#FFFFFF', 14 * s)
        g.circle(x - 180 * s, y - 16 * s, 11 * s); g.fill('#FFFFFF')


DRAW = {'spark': spark, 'hoot': hoot, 'pip': pip, 'chef': chef, 'volt': volt, 'gizmo': gizmo, 'atlas': atlas, 'octagon': octagon}


def draw(g, kind, x, y, size, t, pose='idle', look=(0, 0), alpha=1.0):
    fn = DRAW.get(kind)
    if not fn:
        return
    if alpha < .999:
        with g.at(0, 0, 1, alpha=alpha):
            fn(g, x, y, size, t, pose, look)
    else:
        fn(g, x, y, size, t, pose, look)
