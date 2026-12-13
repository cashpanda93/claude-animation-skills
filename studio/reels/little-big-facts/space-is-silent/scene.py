"""Little Big Facts #17: space is silent (sound needs air; astronauts talk by radio). Starry space over Earth.
Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
PINK = '#FF7FA8'
RED = '#FF6B6B'
WHITE = '#FFFFFF'
SUIT = '#F4F6FB'
SUIT_S = '#D7DEEA'
EDGE = '#5D6B86'
GOLD = '#FFC94D'
SKIN = '#F6C9A8'
SKIN_E = '#C98E6C'
AIR = '#BFE6FF'
TAU = math.pi * 2


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40, tcol=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, tcol, size)


# ------------------------------------------------------------------ settings
def space(g, t, top='#0C1640', bot='#2A3C8C', earth=True, ey=1270, neb=True):
    """Starry space, soft nebula glows and the glowing curve of Earth along the bottom."""
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1400, [(0, top), (1, bot)]))
    if neb:
        g.glow(180, 640, 420, '#B58CFF', .16)
        g.glow(860, 880, 380, '#7FE0C2', .12)
    R = random.Random(17)
    for i in range(80):
        x, y, z = R.uniform(-60, 1040), R.uniform(-100, 1300), R.uniform(.3, 1)
        a = .45 + .55 * (.5 + .5 * math.sin(t * 1.8 + i * 1.7))
        if z > .86:
            g.sparkle(x, y, 8 * z, '#FFFFFF', a)
        else:
            g.circle(x, y, 2.4 * z + 1); g.fill('#FFFFFF', a * .75)
    if earth:
        r = 1300
        cx, cy = 490, ey + r
        g.glow(cx, ey + 60, 900, '#6FC3FF', .35)
        g.circle(cx, cy, r + 26); g.fill('#9FD8FF', .35)
        g.circle(cx, cy, r); g.paint(g.vgrad(ey, ey + 500, [(0, '#4FA8F0'), (1, '#1D5BB0')]))
        g.ctx.save(); g.circle(cx, cy, r); g.ctx.clip()
        for (dx, dy, rx, ry, col) in ((-300, 90, 260, 60, '#5CC56E'), (250, 130, 220, 70, '#6BCB77'),
                                      (520, 60, 150, 40, '#5CC56E'), (-650, 50, 160, 50, '#6BCB77')):
            g.ellipse(cx + dx + 8 * math.sin(t * .2), ey + dy, rx, ry); g.fill(col)
        for k in range(4):
            x = (k * 330 + t * 14) % 1500 - 260
            g.cloud(x, ey + 60 + (k % 2) * 50, .8, '#FFFFFF', .7)
        g.ctx.restore()
        g.circle(cx, cy, r); g.stroke('#DFF4FF', 6, .7)


# ------------------------------------------------------------------ props
def astronaut(g, x, y, s, t, rot=0.0, wave=False, arm=None, seed=0.0, visor=0.0, flip=False):
    """A chubby cartoon astronaut with a gold visor (no face); (x, y) = middle of the body, ~420 tall at s=1.
    arm: angle override for the right arm; visor: 0..1 extra visor shine."""
    bob = 8 * math.sin(t * 1.4 + seed)
    rr = rot + .05 * math.sin(t * .9 + seed)
    wa = (-2.3 + .35 * math.sin(t * 8)) if wave else (arm if arm is not None else .5)

    def limbs():
        # legs
        g.rrect(-66, 40, 56, 120, 28); yield 'leg'
        g.rrect(10, 40, 56, 120, 28); yield 'leg'
        g.rrect(-74, 140, 70, 46, 22); yield 'boot'
        g.rrect(4, 140, 70, 46, 22); yield 'boot'

    def arm_path(side, ang):
        sx, sy = side * 74, -54
        ex, ey = sx + math.cos(ang) * 110, sy + math.sin(ang) * 110
        return sx, sy, ex, ey

    with g.at(x, y + bob, s, rot=rr, sx=-s if flip else None, sy=s if flip else None):
        # backpack and antenna
        g.rrect(-98, -118, 196, 196, 36); g.fill(EDGE, keep=True); g.stroke(EDGE, 10)
        g.rrect(-98, -118, 196, 196, 36); g.fill(SUIT_S)
        g.ctx.move_to(72, -118); g.ctx.line_to(96, -200); g.stroke(EDGE, 7)
        blink = .5 + .5 * math.sin(t * 5 + seed)
        g.glow(96, -206, 30, RED, .5 * blink)
        g.circle(96, -206, 11); g.fill(RED)
        # legs
        for kind in limbs():
            g.fill(EDGE, keep=True); g.stroke(EDGE, 10)
        for kind in limbs():
            g.fill(SUIT if kind == 'leg' else '#8FA0BC')
        # arms (outline pass, then fill)
        lx, ly, lex, ley = arm_path(-1, math.pi - .5)
        rx, ry, rex, rey = arm_path(1, wa)
        for (ax, ay, bx, by) in ((lx, ly, lex, ley), (rx, ry, rex, rey)):
            g.ctx.move_to(ax, ay); g.ctx.line_to(bx, by); g.stroke(EDGE, 60)
            g.circle(bx, by, 32); g.fill(EDGE)
        # torso
        g.rrect(-84, -96, 168, 168, 52); g.fill(EDGE, keep=True); g.stroke(EDGE, 10)
        for (ax, ay, bx, by) in ((lx, ly, lex, ley), (rx, ry, rex, rey)):
            g.ctx.move_to(ax, ay); g.ctx.line_to(bx, by); g.stroke(SUIT, 48)
            g.circle(bx, by, 26); g.fill('#E3E8F2')
        g.rrect(-84, -96, 168, 168, 52); g.fill(SUIT)
        g.rrect(-46, -44, 92, 62, 14); g.fill('#C9D6EA')
        for k, col in enumerate((RED, YELLOW, MINT)):
            g.circle(-24 + k * 24, -14, 9); g.fill(col)
        g.rrect(-84, 40, 168, 22, 10); g.fill('#C9D6EA')
        # helmet
        g.circle(0, -170, 100); g.fill(EDGE, keep=True); g.stroke(EDGE, 10)
        g.circle(0, -170, 100); g.fill(SUIT)
        g.ellipse(0, -162, 72, 60)
        g.paint(g.lgrad(-60, -220, 60, -110, [(0, '#FFE58A'), (.45, GOLD), (1, '#E08A2E')]))
        g.ellipse(0, -162, 72, 60); g.stroke('#B8862A', 5)
        g.ctx.new_sub_path(); g.ctx.arc(-6, -168, 50, math.pi * 1.08, math.pi * 1.45); g.stroke(WHITE, 9, .75)
        g.circle(36, -196, 7); g.fill(WHITE, .8)
        if visor > 0:
            g.glow(0, -162, 120, '#FFF2B0', .45 * visor)


def pip_space(g, x, y, size, t, pose='wave', look=(0, 0), helmet=True):
    """Pip, with a round glass space helmet over the head."""
    mascots.draw(g, 'pip', x, y, size, t, pose, look=look)
    if not helmet:
        return
    s = size / 300
    dy = abs(math.sin(t * 3)) * -10 * s if pose in ('wave', 'wow') else math.sin(t * 2.2) * 5 * s
    hx, hy = x, y + dy - 40 * s
    g.circle(hx, hy, 188 * s); g.fill(AIR, .16)
    g.circle(hx, hy, 188 * s); g.stroke(WHITE, 7 * s, .85)
    g.ctx.new_sub_path(); g.ctx.arc(hx, hy, 150 * s, math.pi * 1.1, math.pi * 1.4); g.stroke(WHITE, 12 * s, .7)
    g.circle(hx + 95 * s, hy - 110 * s, 9 * s); g.fill(WHITE, .8)


def bell(g, x, y, s, swing=0.0):
    """A shiny golden bell hanging from (x, y)."""
    with g.at(x, y, s, rot=swing):
        g.ctx.new_sub_path(); g.ctx.arc(0, -8, 18, math.pi, TAU); g.stroke('#B8862A', 9)
        g.ctx.move_to(-28, 10); g.ctx.curve_to(-34, 40, -60, 70, -64, 130)
        g.ctx.curve_to(-90, 140, -90, 160, -70, 162); g.ctx.line_to(70, 162)
        g.ctx.curve_to(90, 160, 90, 140, 64, 130)
        g.ctx.curve_to(60, 70, 34, 40, 28, 10); g.ctx.curve_to(10, 0, -10, 0, -28, 10); g.ctx.close_path()
        g.fill('#B8862A', keep=True); g.stroke('#B8862A', 8)
        g.ctx.move_to(-28, 10); g.ctx.curve_to(-34, 40, -60, 70, -64, 130)
        g.ctx.curve_to(-90, 140, -90, 160, -70, 162); g.ctx.line_to(70, 162)
        g.ctx.curve_to(90, 160, 90, 140, 64, 130)
        g.ctx.curve_to(60, 70, 34, 40, 28, 10); g.ctx.curve_to(10, 0, -10, 0, -28, 10); g.ctx.close_path()
        g.paint(g.lgrad(-80, 0, 80, 0, [(0, '#FFE58A'), (.5, GOLD), (1, '#E5A91A')]))
        g.ctx.move_to(-30, 40); g.ctx.curve_to(-40, 80, -48, 110, -50, 130); g.stroke(WHITE, 8, .55)
        g.rrect(-74, 140, 148, 14, 7); g.fill('#E5A91A')
        g.circle(0, 176, 16); g.fill('#B8862A')


def rings(g, x, y, t, a=1.0, col=WHITE, r0=60, r1=300, n=3, fade=1.0, arc=None, w=8):
    """Sound rings spreading from (x, y). fade<1 makes them die out early (no air)."""
    for k in range(n):
        f = (t * .6 + k / n) % 1
        r = lerp(r0, r1, f)
        al = a * (1 - f) * (clamp((1 - f / max(fade, .01)) * 1.5) if fade < 1 else 1)
        if al <= .02:
            continue
        if arc:
            g.ctx.new_sub_path(); g.ctx.arc(x, y, r, arc[0], arc[1])
        else:
            g.circle(x, y, r)
        g.stroke(col, w, al)


def mute_badge(g, x, y, r, p, pulse=0.0):
    """A round 'no sound' badge: speaker with a red cross."""
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p)) * (1 + .12 * pulse)):
        if pulse > 0:
            g.glow(0, 0, r * 1.8, '#FFFFFF', .45 * pulse)
        g.circle(0, 0, r + 10); g.fill(NAVY)
        g.circle(0, 0, r); g.fill(WHITE)
        k = r / 100
        g.poly([(-58 * k, -22 * k), (-30 * k, -22 * k), (4 * k, -52 * k), (4 * k, 52 * k), (-30 * k, 22 * k), (-58 * k, 22 * k)])
        g.fill(NAVY)
        g.cross(40 * k, 0, .9 * k, RED)


def note(g, x, y, s, col=WHITE, a=1.0):
    """A little music note."""
    with g.at(x, y, s, alpha=a):
        g.ellipse(0, 0, 16, 12); g.fill(col)
        g.ctx.move_to(14, -2); g.ctx.line_to(14, -54); g.ctx.line_to(36, -42); g.stroke(col, 6)


def ear(g, x, y, s):
    """A friendly cartoon ear, opening to the left."""
    with g.at(x, y, s):
        g.ctx.move_to(-10, -90); g.ctx.curve_to(70, -110, 90, -10, 50, 40)
        g.ctx.curve_to(30, 70, 40, 100, 0, 100); g.ctx.curve_to(-30, 100, -40, 70, -20, 50)
        g.ctx.curve_to(-50, 0, -60, -70, -10, -90); g.ctx.close_path()
        g.fill(SKIN_E, keep=True); g.stroke(SKIN_E, 8)
        g.ctx.move_to(-10, -90); g.ctx.curve_to(70, -110, 90, -10, 50, 40)
        g.ctx.curve_to(30, 70, 40, 100, 0, 100); g.ctx.curve_to(-30, 100, -40, 70, -20, 50)
        g.ctx.curve_to(-50, 0, -60, -70, -10, -90); g.ctx.close_path()
        g.fill(SKIN)
        g.ctx.move_to(-6, -56); g.ctx.curve_to(40, -66, 50, -10, 20, 20); g.ctx.curve_to(6, 34, 10, 50, -4, 56)
        g.stroke(SKIN_E, 8)
        g.ellipse(-6, 6, 14, 20); g.fill('#D9997A')


def hand(g, x, y, s, side=1, rot=0.0):
    """A mitten-shaped open hand; side=1 palm facing right."""
    with g.at(x, y, s, rot=rot, sx=s * side, sy=s):
        g.rrect(-50, -80, 100, 150, 46); g.fill(SKIN_E, keep=True); g.stroke(SKIN_E, 8)
        g.rrect(-50, -80, 100, 150, 46); g.fill(SKIN)
        g.ellipse(-46, 8, 22, 42); g.fill(SKIN_E, keep=True); g.stroke(SKIN_E, 6)
        g.ellipse(-46, 8, 18, 38); g.fill(SKIN)
        for k in range(3):
            g.ctx.move_to(-20 + k * 22, -80); g.ctx.line_to(-20 + k * 22, -50); g.stroke(SKIN_E, 4, .7)
        g.rrect(-40, 66, 80, 60, 20); g.fill('#7FB2F0')


def air_dots(g, x0, y0, w, h, t, amp=0.0, src=0.0, density=1.0, col=AIR, a=.9, seed=3, wl=170.0, clip=True):
    """A field of air bits; with amp > 0 they jiggle back and forth in a travelling wave."""
    R = random.Random(seed)
    n = int(w * h / 2600 * density)
    for i in range(n):
        px, py = R.uniform(x0, x0 + w), R.uniform(y0, y0 + h)
        ph = (px - src) / wl * TAU - t * 7
        env = clamp((px - src) / 60 + 1) if amp > 0 else 0
        dx = amp * env * math.sin(ph)
        jx, jy = 3 * math.sin(t * 2 + i), 3 * math.cos(t * 1.7 + i * 1.3)
        g.circle(px + dx + jx, py + jy, R.uniform(5, 9)); g.fill(col, a)


def whale(g, x, y, s, t):
    """A small friendly blue whale facing left."""
    with g.at(x, y, s, rot=.05 * math.sin(t * 1.5)):
        g.ctx.move_to(-130, 0); g.ctx.curve_to(-130, -70, -20, -80, 60, -40)
        g.ctx.curve_to(100, -20, 120, -30, 150, -60); g.ctx.curve_to(150, -20, 160, 10, 180, 20)
        g.ctx.curve_to(140, 20, 120, 30, 90, 40); g.ctx.curve_to(20, 70, -130, 70, -130, 0); g.ctx.close_path()
        g.fill('#3A7BD5')
        g.ctx.move_to(-120, 20); g.ctx.curve_to(-60, 60, 40, 56, 80, 36); g.ctx.line_to(80, 40)
        g.ctx.curve_to(20, 66, -100, 64, -120, 20); g.fill('#BFE6FF')
        g.circle(-80, -12, 8); g.fill(NAVY)
        g.circle(-83, -15, 3); g.fill(WHITE)
        g.ellipse(-60, 12, 12, 7); g.fill(PINK, .6)


def drum(g, x, y, s, hit=0.0):
    with g.at(x, y, s):
        g.rrect(-70, -40, 140, 90, 16); g.fill('#FF7F7F')
        for k in range(5):
            g.ctx.move_to(-70 + k * 35, -40); g.ctx.line_to(-52 + k * 35, 50); g.stroke(WHITE, 4, .8)
        g.ellipse(0, -40, 70, 18); g.fill('#FFF1DC', keep=True); g.stroke('#C9A27A', 4)
        with g.at(60, -90 + 30 * hit, 1, rot=-.6 + .4 * hit):
            g.ctx.move_to(0, 0); g.ctx.line_to(70, -50); g.stroke('#8A5A36', 8)
            g.circle(0, 0, 12); g.fill('#FFF1DC')


def brick_wall(g, x, y, w, h):
    g.rrect(x, y, w, h, 10); g.fill('#B95C46')
    rows = int(h / 50)
    for r in range(rows):
        off = 0 if r % 2 == 0 else 40
        for c in range(-1, int(w / 80) + 1):
            bx = x + c * 80 + off
            g.ctx.save(); g.ctx.rectangle(x, y, w, h); g.ctx.clip()
            g.rrect(bx + 4, y + r * 50 + 4, 72, 42, 6); g.fill(('#D9775F', '#CC6B54')[(r + c) % 2])
            g.ctx.restore()


def station(g, x, y, s, t):
    """A cartoon space station: modules and blue solar wings."""
    with g.at(x, y, s, rot=.04 * math.sin(t * .4)):
        g.rrect(-260, -10, 520, 20, 10); g.fill('#9AA6B8')
        for side in (-1, 1):
            for k in range(2):
                px = side * (150 + k * 120)
                g.rrect(px - 46, -150, 92, 300, 8); g.fill('#2E5FB0', keep=True); g.stroke('#9AA6B8', 5)
                for q in range(1, 6):
                    g.ctx.move_to(px - 46, -150 + q * 50); g.ctx.line_to(px + 46, -150 + q * 50); g.stroke('#6EA0F0', 3, .7)
                g.ctx.move_to(px, -150); g.ctx.line_to(px, 150); g.stroke('#6EA0F0', 3, .7)
        g.rrect(-90, -42, 180, 84, 38); g.fill(SUIT, keep=True); g.stroke(EDGE, 6)
        g.rrect(-36, -82, 72, 164, 34); g.fill(SUIT_S, keep=True); g.stroke(EDGE, 6)
        for k in range(3):
            g.circle(-50 + k * 50, 0, 12); g.fill('#8FD3FF')


def radio_waves(g, x0, y0, x1, y1, t, p=1.0, col=YELLOW, amp=24, w=7):
    """A wiggly radio beam from (x0, y0) toward (x1, y1), drawn up to fraction p, with a travelling sparkle."""
    if p <= 0:
        return
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0) * p
    with g.at(x0, y0, 1, rot=ang):
        g.ctx.new_sub_path()
        n = int(L / 6) + 2
        for i in range(n):
            d = i / (n - 1) * L
            g.ctx.line_to(d, amp * math.sin(d / 38 - t * 10))
        g.stroke(col, w)
        for k in range(2):
            f = (t * .8 + k * .5) % 1
            d = f * L
            g.sparkle(d, amp * math.sin(d / 38 - t * 10), 16, WHITE)


def silhouette(g, x, y, s, t, col='#3D5FB0', arm=0.0):
    """A faceless floating crew-member silhouette (no features)."""
    with g.at(x, y, s, rot=.06 * math.sin(t * 1.1 + 1)):
        for side in (-1, 1):
            g.rrect(side * 30 - 22, 60, 44, 150, 22); g.fill(mix(col, NAVY, .25))
        for side in (-1, 1):
            ang = side * (.5 + .25 * math.sin(t * 2 + side)) if side < 0 else -(2.3 + arm)
            with g.at(side * 64, -60, 1, rot=ang if side < 0 else ang + math.pi / 2):
                g.rrect(-18, 0, 36, 140, 18); g.fill(mix(col, WHITE, .1))
        g.rrect(-70, -80, 140, 170, 50); g.fill(col)
        g.circle(0, -140, 60); g.fill(col)
        g.ctx.new_sub_path(); g.ctx.arc(0, -140, 60, math.pi * 1.1, math.pi * 1.5); g.stroke(WHITE, 6, .35)


def bubble(g, x, y, w, h, text, p, size=40, tail=(-1, 1), col=WHITE):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.poly([(tail[0] * 30, h / 2 - 6), (tail[0] * 70, h / 2 + 46), (tail[0] * 70 + tail[0] * -40 + 10, h / 2 - 6)])
        g.fill(col)
        g.rrect(-w / 2, -h / 2, w, h, h / 2); g.fill(col)
        g.text(0, size * .36, text, size, NAVY)


def thought(g, x, y, r, p, draw):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r); g.fill('#FFFFFF')
        g.circle(0, 0, r); g.stroke(NAVY, 6, .15)
        draw(r)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: astronaut rings a bell; the rings die out into a 'no sound' badge
    space(g, I.t)
    swing = .25 * math.sin(I.t * 3)
    astronaut(g, 300, 790, .82, I.t, rot=-.12, arm=-.75, seed=.4)
    bell(g, 470, 620, .9, swing)
    rings(g, 470, 720, I.t, .9, WHITE, 120, 330, 3, fade=.55, w=9)
    k = I.at('travel', .9, line=0) if I.line == 0 else 1
    mute_badge(g, 720, 760, 100, 1, math.sin(math.pi * k))
    pip_space(g, 760, 1080, 230, I.t, 'wave')


def s1(g, u, I):          # Pip floats in with a helmet, waving
    space(g, I.t, top='#13205A', bot='#36509E')
    station(g, 760, 640, .5, I.t)
    px = lerp(-120, CX, ease_out(prog(u, 0, 1.0)))
    pip_space(g, px, 900 + 20 * math.sin(I.t * 1.5), 420, I.t, 'wave', look=(.3, -.4))
    qp = I.at('find', .5)
    if qp > 0:
        g.qmark(820, 860, 200 * S(out_back(qp)), YELLOW)


def s2(g, u, I):          # sound is a tiny jiggle passing through the air
    space(g, I.t, top='#6EC1F5', bot='#CDEEFF', earth=False, neb=False)
    for k in range(3):
        g.cloud((120 + k * 380 + I.t * 12) % 1240 - 120, 560 + (k % 2) * 60, .7, WHITE, .9)
    g.card(80, 660, 830, 460, WHITE, 40)
    g.ctx.save(); g.rrect(80, 660, 830, 460, 40); g.ctx.clip()
    jig = I.at('jiggle', .8)
    air_dots(g, 200, 690, 700, 400, I.t, amp=18 * jig, src=220, col='#7FB2F0', a=.85, density=1.1)
    g.ctx.restore()
    drum(g, 170, 900, 1.0, max(0, math.sin(I.t * 7)) if jig > 0 else 0)
    if jig > 0:
        rings(g, 200, 860, I.t, .6 * jig, '#7FB2F0', 80, 700, 4, arc=(-.6, .6), w=6)
    label(g, CX, 600, 'JIGGLE!', jig, 240, YELLOW, 42)
    label(g, 650, 1170, 'AIR', I.at('air', .5), 160, '#FFFFFF', 40)


def s3(g, u, I):          # clap: the air jiggles all the way to your ears
    space(g, I.t, top='#FFD6A8', bot='#FFF1DC', earth=False, neb=False)
    c = I.word('clap')
    gap = 70 + 40 * (.5 + .5 * math.cos((I.t - c) * 9)) if I.t > c - .35 else 110
    if c - .1 < I.t < c + .1:
        gap = 0
    hand(g, 220 - gap / 2 - 62, 880, 1.25, 1, rot=.15)
    hand(g, 220 + gap / 2 + 62, 880, 1.25, -1, rot=-.15)
    cp = I.at('clap', .4)
    if cp > 0:
        for k in range(5):
            ang = -1.2 + k * .6
            g.ctx.move_to(220 + math.cos(ang) * 150, 780 + math.sin(ang) * 120)
            g.ctx.line_to(220 + math.cos(ang) * (150 + 50 * cp), 780 + math.sin(ang) * (120 + 50 * cp))
            g.stroke(YELLOW, 9, 1 - .5 * cp)
    air_dots(g, 360, 700, 420, 360, I.t, amp=16 * cp, src=330, col='#E0A070', a=.75, seed=5, density=.9)
    if cp > 0:
        rings(g, 300, 880, I.t, .7 * cp, '#FF9A5C', 60, 470, 4, arc=(-.5, .5), w=7)
    ep = I.at('ears', .5)
    ear(g, 830, 880, 1.15 * (1 + .1 * math.sin(math.pi * ep)))
    if ep > 0:
        for k in range(3):
            g.sparkle(900 + 30 * math.cos(k * 2 + I.t), 740 + 40 * k, 14 * ep, YELLOW)
    label(g, 220, 1130, 'CLAP!', cp, 200, YELLOW, 44)


def s4(g, u, I):          # sound travels through water and walls too
    space(g, I.t, top='#7EC8F7', bot='#C9ECFF', earth=False, neb=False)
    wp = I.at('water', .5)
    lp = I.at('walls', .5)
    # water card
    with g.at(260, 860, S(out_back(prog(u, 0, .5)))):
        g.card(-190, -250, 380, 480, '#1E6FC4', 36)
        g.ctx.save(); g.rrect(-190, -250, 380, 480, 36); g.ctx.clip()
        g.rrect(-190, -250, 380, 480, 36); g.paint(g.vgrad(-250, 230, [(0, '#4FB3F5'), (1, '#1A5BAE')]))
        for k in range(6):
            f = (I.t * .3 + k / 6) % 1
            g.circle(-150 + k * 60, 200 - 420 * f, 8); g.stroke(WHITE, 3, .6)
        rings(g, -60, -10, I.t, .8, WHITE, 40, 260, 3, arc=(-.7, .7), w=6)
        whale(g, -60, 0, .9, I.t)
        g.ctx.restore()
        g.text(0, 200, 'WATER', 46, WHITE)
    with g.at(720, 860, S(out_back(lp) if lp > 0 else .001)):
        g.card(-190, -250, 380, 480, WHITE, 36)
        brick_wall(g, -30, -230, 60, 380)
        drum(g, -110, 20, .7, max(0, math.sin(I.t * 7)))
        for k in range(3):
            f = (I.t * .5 + k / 3) % 1
            note(g, lerp(-100, 150, f), -80 + 40 * k - 30 * math.sin(f * 6), .9, '#7F5AF0', math.sin(math.pi * f))
        g.text(0, 200, 'WALLS', 46, NAVY)


def s5(g, u, I):          # space is almost empty: no air
    space(g, I.t)
    ap = I.at('empty', .6)
    # Earth air view
    with g.at(270, 840, 1):
        g.circle(0, 0, 190); g.fill('#9FD8FF')
        g.ctx.save(); g.circle(0, 0, 180); g.ctx.clip()
        air_dots(g, -190, -190, 380, 380, I.t, col='#3A7BD5', a=.8, seed=8, density=1.2)
        g.ctx.restore()
        g.circle(0, 0, 186); g.stroke(WHITE, 12)
        g.ctx.move_to(130, 130); g.ctx.line_to(190, 190); g.stroke(WHITE, 26)
    label(g, 270, 1110, 'AIR', 1, 160, '#9FD8FF', 40)
    with g.at(710, 760, S(.001 + out_back(ap))):
        g.circle(0, 0, 190); g.fill('#0B1436')
        g.ctx.save(); g.circle(0, 0, 180); g.ctx.clip()
        g.sparkle(-60, -50, 10, WHITE, .8); g.circle(70, 60, 3); g.fill(WHITE, .7)
        g.ctx.restore()
        g.circle(0, 0, 186); g.stroke(YELLOW, 12)
        g.ctx.move_to(130, 130); g.ctx.line_to(190, 190); g.stroke(YELLOW, 26)
    np_ = I.at('air', .5)
    label(g, 710, 1030, 'NO AIR!', np_, 220, YELLOW, 42)
    if np_ > 0:
        g.cross(710, 760, 1.4 * S(out_back(np_)), RED)


def s6(g, u, I):          # with nothing to jiggle, the sound goes nowhere
    space(g, I.t, top='#0E1A4A', bot='#3B4FA8')
    swing = .3 * math.sin(I.t * 3.2)
    astronaut(g, 270, 900, 1.0, I.t, rot=-.1, arm=-.7, seed=1.3)
    bell(g, 500, 650, 1.1, swing)
    jg = I.at('jiggle', .6)
    rings(g, 500, 770, I.t, .9, WHITE, 120, 300, 3, fade=.3, w=9)
    for k in range(5):
        a = k * TAU / 5 + I.t * .3
        g.circle(500 + math.cos(a) * 250, 770 + math.sin(a) * 220, 10); g.stroke(AIR, 4, .6 * (1 - jg))
    gp = I.at('go', .6)
    mute_badge(g, 760, 1000, 110, gp)
    label(g, 760, 1170, 'NO SOUND', gp, 280, YELLOW, 40)


def s7(g, u, I):          # how do astronauts talk on a spacewalk?
    space(g, I.t)
    station(g, CX, 640, .75, I.t)
    g.ctx.move_to(CX - 40, 700); g.ctx.curve_to(300, 820, 260, 860, 250, 900); g.stroke('#E3E8F2', 6, .8, dash=[14, 10])
    g.ctx.move_to(CX + 40, 700); g.ctx.curve_to(700, 820, 740, 860, 740, 900); g.stroke('#E3E8F2', 6, .8, dash=[14, 10])
    astronaut(g, 250, 960, .62, I.t, rot=-.15, arm=-.3, seed=.2)
    astronaut(g, 740, 960, .62, I.t, rot=.15, arm=-.3, seed=2.1, flip=True)
    tp = I.at('talk', .6)
    if tp > 0:
        for k, x in enumerate((420, 500, 580)):
            g.qmark(x, 900 + 12 * math.sin(I.t * 3 + k), 90 * S(out_back(clamp(tp * 1.6 - k * .25))), YELLOW)
    label(g, CX, 1170, 'SPACEWALK', I.at('spacewalk', .5), 300, WHITE, 40)


def s8(g, u, I):          # radios in their space suits: a big helmet with headset and backpack radio
    space(g, I.t, top='#13205A', bot='#36509E')
    rp = I.at('radios', .6)
    astronaut(g, 430, 1000, 1.35, I.t, rot=-.05, wave=True, visor=rp, seed=.9)
    if rp > 0:
        rings(g, 560, 690, I.t, rp, YELLOW, 30, 220, 3, arc=(-1.3, .2), w=9)
    with g.at(760, 640, S(out_back(rp) if rp > 0 else .001)):
        g.rrect(-90, -60, 180, 120, 24); g.fill(NAVY)
        g.rrect(-76, -46, 100, 92, 14); g.fill('#5CC8FF')
        for k in range(3):
            g.ctx.move_to(-62, -26 + k * 26); g.ctx.line_to(10, -26 + k * 26); g.stroke(NAVY, 5, .6)
        g.circle(52, -18, 16); g.fill(YELLOW)
        g.circle(52, 26, 12); g.fill(MINT)
        g.ctx.move_to(-60, -60); g.ctx.line_to(-90, -130); g.stroke(NAVY, 8)
        g.circle(-90, -134, 10); g.fill(RED)
    label(g, 760, 790, 'RADIO', rp, 200, YELLOW, 42)


def s9(g, u, I):          # radio waves are like invisible light: they zip through space
    space(g, I.t)
    astronaut(g, 210, 760, .58, I.t, rot=-.2, arm=-.9, seed=.6)
    astronaut(g, 790, 760, .58, I.t, rot=.2, arm=-.9, seed=1.8, flip=True)
    zp = I.at('zip', .7)
    lp = I.at('light', .6)
    radio_waves(g, 290, 680, 710, 680, I.t, max(lp, prog(u, .2, 1.2)), YELLOW)
    if zp > 0:
        radio_waves(g, 490, 720, 490, 1170, I.t, zp, MINT, amp=18, w=6)
    if lp > 0:
        with g.at(CX, 560, S(out_back(lp))):
            g.pill(0, 0, 420, 80, WHITE, 'INVISIBLE LIGHT', NAVY, 38)
    label(g, CX, 1000, 'ZIP!', zp, 180, YELLOW, 44)


def s10(g, u, I):         # inside the space station there's air, so they can chat
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, 1400, [(0, '#E6ECF5'), (1, '#C9D6EA')]))
    for x in (-40, 1020):
        g.rrect(x - 140, -200, 280, 2400, 120); g.fill('#B7C4D9')
    for k in range(5):
        g.rrect(100 + k * 170, 1250, 130, 90, 14); g.fill('#D7DEEA', keep=True); g.stroke('#9AA6B8', 4)
        g.circle(130 + k * 170, 1280, 9); g.fill((RED, MINT, YELLOW, '#5CC8FF', PINK)[k])
    g.rrect(80, 500, 840, 26, 13); g.fill(YELLOW)
    # round window with Earth
    g.circle(CX, 690, 150); g.fill('#9AA6B8')
    g.ctx.save(); g.circle(CX, 690, 130); g.ctx.clip()
    space(g, I.t, ey=700, neb=False)
    g.ctx.restore()
    g.circle(CX, 690, 130); g.stroke(WHITE, 10, .8)
    ap = I.at('air', .7)
    air_dots(g, 90, 860, 820, 300, I.t, amp=10 * I.at('chat', .5), src=300, col='#7FB2F0', a=.35 * ap, seed=11, density=.6)
    silhouette(g, 740, 1000, .9, I.t)
    pip_space(g, 230, 960 + 14 * math.sin(I.t * 1.3), 330, I.t, 'wave', look=(1, 0), helmet=False)
    cp = I.at('chat', .5)
    bubble(g, 250, 740, 210, 90, 'HI!', I.at('station', .5), 46, tail=(1, 1))
    bubble(g, 740, 800, 250, 90, 'HELLO!', I.at('air', .5), 42, tail=(-1, 1))
    if cp > 0:
        for k in range(3):
            f = (I.t * .5 + k / 3) % 1
            note(g, lerp(380, 600, f), 900 - 50 * math.sin(f * 3), .8, '#7F5AF0', math.sin(math.pi * f) * cp)
    label(g, CX, 1170, 'AIR INSIDE', ap, 300, YELLOW, 40)


def s11(g, u, I):         # question: which sound would you miss most?
    space(g, I.t)
    pip_space(g, 250, 1000, 300, I.t, 'think')
    for cx, cy, r in ((360, 820, 14), (390, 770, 20)):
        g.circle(cx, cy, r); g.fill('#FFFFFF')
    th = I.at('miss', 1.2)

    def bird(r):
        with g.at(-10, 10, 1):
            g.ellipse(0, 0, 40, 32); g.fill('#FF8A65')
            g.circle(26, -24, 20); g.fill('#FF8A65')
            g.poly([(44, -26), (62, -20), (44, -16)]); g.fill(YELLOW)
            g.circle(30, -28, 4); g.fill(NAVY)
            g.ellipse(-8, 2, 20, 12); g.fill('#FFB59C')
        note(g, 50, 40, .55, '#7F5AF0')

    def bellic(r):
        bell(g, 0, -55, .5, .3 * math.sin(I.t * 3))

    def laugh(r):
        g.text(0, 14, 'HA HA', 38, '#F05A8A')

    for k, (cx, cy, fn) in enumerate(((360, 650, bird), (590, 600, bellic), (810, 660, laugh))):
        thought(g, cx, cy, 90, clamp(th * 1.8 - k * .35) if th > 0 else 0, fn)
    g.qmark(640, 960, 120 * S(out_back(I.at('quiet', .5))), YELLOW)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
