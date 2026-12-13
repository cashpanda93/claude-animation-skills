"""Little Big Facts #19: polar bears have black skin (see-through hairs scatter light, so the fur looks white).
Bright Arctic sea ice. Visual zone y 520-1180, centre x 490."""
import math
import random

import mascots
from core.gfx import ease, ease_out, out_back, prog, lerp, clamp, mix

CX = 490
NAVY = '#0B2A55'
YELLOW = '#FFD93D'
MINT = '#7FE0C2'
PINK = '#FF7FA8'
WHITE = '#FFFFFF'
FUR = '#FBF6EA'
FUR_S = '#E9DFCB'          # fur shade
FUR_E = '#8FA6BD'          # outline (cool grey-blue, reads on snow and sky)
SKIN = '#1E1E26'           # black skin
SKIN_PINK = '#F4A6B4'
SEA = '#3E8FD0'
ICE = '#D7EEFB'
ICE_E = '#9CCBEA'
FAT = '#FFE7A3'
SUN = '#FFD24A'
TAU = math.pi * 2


def S(v):
    """Keep a scale above zero: cairo cannot draw through a zero-scale matrix."""
    return max(.001, v)


def label(g, x, y, text, p, w=340, col=YELLOW, size=40, tcol=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.pill(0, 0, w, 80, col, text, tcol, size)


# ------------------------------------------------------------------ setting
def arctic(g, t, top='#7EC8F7', bot='#E4F5FF', horizon=960, ice_y=1100, bergs=True, snow=False, sea=SEA):
    """Bright Arctic: sky, pale ice mountains, a band of blue sea with little floes, sea ice in front."""
    g.ctx.rectangle(-200, -200, 1480, 2320)
    g.paint(g.vgrad(0, horizon, [(0, top), (1, bot)]))
    g.glow(760, 620, 300, WHITE, .35)
    if bergs:
        for (x0, w, h, c) in ((-120, 360, 150, '#EAF6FF'), (180, 260, 95, '#F4FBFF'), (620, 420, 170, '#E6F3FD'), (930, 300, 110, '#F1F9FF')):
            g.poly([(x0, horizon), (x0 + w * .3, horizon - h * .8), (x0 + w * .45, horizon - h), (x0 + w * .7, horizon - h * .55),
                    (x0 + w, horizon)])
            g.fill(c)
            g.poly([(x0 + w * .45, horizon - h), (x0 + w * .7, horizon - h * .55), (x0 + w, horizon), (x0 + w * .55, horizon)])
            g.fill('#BFDDF2', .7)
    # sea band
    g.ctx.rectangle(-200, horizon, 1480, ice_y - horizon + 80)
    g.paint(g.vgrad(horizon, ice_y + 40, [(0, mix(sea, WHITE, .25)), (1, sea)]))
    R = random.Random(3)
    for i in range(12):
        x = (R.uniform(-60, 1080) + t * 14) % 1140 - 60
        y = R.uniform(horizon + 14, ice_y - 20)
        g.ctx.move_to(x - 18, y); g.ctx.line_to(x + 18, y); g.stroke(WHITE, 4, .45)
    for (x, y, w) in ((90, horizon + 40, 70), (520, horizon + 30, 50), (880, horizon + 55, 90)):
        xx = x + 8 * math.sin(t * .6 + x)
        g.ellipse(xx, y, w, 12); g.fill(WHITE, .95)
        g.ellipse(xx, y + 9, w, 7); g.fill(ICE_E, .6)
    # sea ice in front
    g.ctx.move_to(-200, ice_y + 20)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ice_y - 6 * math.sin(x * .013) - 10 * math.sin(x * .004 + 1))
    g.ctx.line_to(1300, 2320); g.ctx.line_to(-200, 2320); g.ctx.close_path()
    g.paint(g.vgrad(ice_y - 20, 1700, [(0, WHITE), (1, '#CFE6F5')]))
    g.ctx.move_to(-200, ice_y + 18)
    for x in range(-200, 1301, 40):
        g.ctx.line_to(x, ice_y + 14 - 6 * math.sin(x * .013) - 10 * math.sin(x * .004 + 1))
    g.stroke(ICE_E, 6, .55)
    for k in range(5):
        g.ellipse(100 + k * 210, ice_y + 120 + (k % 2) * 60, 110, 12); g.fill('#BFDDF0', .55)
    for k in range(7):
        x, y = 60 + k * 145, ice_y + 70 + (k * 53) % 160
        g.sparkle(x, y, 8 + 4 * math.sin(t * 3 + k), WHITE, .8)
    if snow:
        R = random.Random(8)
        for i in range(30):
            x0, sp = R.uniform(-40, 1040), R.uniform(30, 60)
            y = (R.uniform(0, 1400) + t * sp) % 1400 + 80
            g.circle(x0 + 20 * math.sin(t * .8 + i), y, R.uniform(3, 6)); g.fill(WHITE, .8)


# ------------------------------------------------------------------ polar bear
def bear(g, x, y, s, t, face=1, step=0.0, seed=0.0, look=0.0, head_dip=0.0, skin=None, cub=False, mouth_open=0.0):
    """A friendly side-on polar bear facing right (face=-1 flips). (x, y) = ground under the body.
    step: walking phase (0 = standing). skin: colour of nose/lips (defaults to black)."""
    sk = skin or SKIN
    br = 1 + .012 * math.sin(t * 2.2 + seed)
    hd = 1.12 if cub else 1.0
    with g.at(x, y, 1, sx=s * face, sy=s):
        cx = g.ctx

        def leg(lx, sw, far=False):
            col = mix(FUR, FUR_S, .55) if far else FUR
            ang = sw
            with g.at(lx, -150, 1, rot=ang):
                g.rrect(-38, -30, 76, 182, 34); g.fill(col)
                g.ellipse(14, 142, 52, 24); g.fill(col)
                for k in range(3):
                    g.ctx.new_sub_path(); g.ctx.arc(28 + k * 13 - 10, 154, 7, 0, math.pi);
                g.stroke(FUR_E, 3, .7)

        def leg_edge(lx, sw):
            with g.at(lx, -150, 1, rot=sw):
                g.rrect(-38, -30, 76, 182, 34)
                g.ellipse(14, 142, 52, 24)
            g.stroke(FUR_E, 9)

        sw = .22 * math.sin(step) if step else 0.0
        sw2 = .22 * math.sin(step + math.pi) if step else 0.0
        # far legs (behind the body)
        leg_edge(-150, sw2); leg_edge(110, sw)
        leg(-150, sw2, True); leg(110, sw, True)

        def body_shapes():
            g.circle(-185, -215 * br, 118)                 # rump
            g.ellipse(-30, -220 * br, 215, 128 * br)      # belly
            g.circle(110, -228 * br, 118)                 # shoulder hump
            g.ellipse(-300, -250, 24, 20)                 # little tail

        def head_shapes(hx, hy):
            g.ellipse(hx, hy, 92 * hd, 70 * hd)                       # head
            g.ellipse(hx + 74 * hd, hy + 18 * hd, 62 * hd, 42 * hd)  # muzzle
            g.circle(hx - 22 * hd, hy - 60 * hd, 22 * hd)            # ears
            g.circle(hx + 18 * hd, hy - 66 * hd, 20 * hd)

        hx, hy = 300, -230 + 70 * head_dip + 4 * math.sin(t * 1.4 + seed)
        # neck
        def neck():
            g.ctx.move_to(150, -330 * br); g.ctx.curve_to(230, -320, hx - 20, hy - 70, hx, hy - 40)
            g.ctx.line_to(hx, hy + 50); g.ctx.curve_to(hx - 60, hy + 70, 210, -150, 160, -120); g.ctx.close_path()

        # outline pass
        body_shapes(); neck(); head_shapes(hx, hy)
        g.stroke(FUR_E, 10)
        # near legs outline
        leg_edge(-205, sw); leg_edge(170, sw2)
        # fill pass
        body_shapes(); neck(); head_shapes(hx, hy)
        g.fill(FUR)
        # soft shading on the belly and under the head
        g.ellipse(-40, -130 * br, 200, 40); g.fill(FUR_S, .55)
        g.ellipse(hx - 10, hy + 46 * hd, 70, 16); g.fill(FUR_S, .5)
        g.ellipse(-90, -300 * br, 120, 30); g.fill(WHITE, .7)
        leg(-205, sw); leg(170, sw2)
        # face
        e = 0.08 if (t + seed * 1.7) % 4.1 < .12 else 1.0
        ex, ey = hx + 28 * hd, hy - 12 * hd
        g.ellipse(ex + 3 * look, ey, 10 * hd, 11 * hd * e); g.fill(SKIN)
        if e > .5:
            g.circle(ex + 3 * look + 3, ey - 4, 3.5 * hd); g.fill(WHITE)
        # inner ears
        g.circle(hx - 22 * hd, hy - 60 * hd, 10 * hd); g.fill(mix(sk, FUR, .55))
        g.circle(hx + 18 * hd, hy - 66 * hd, 9 * hd); g.fill(mix(sk, FUR, .55))
        # nose and lips
        nx, ny = hx + 132 * hd, hy + 6 * hd
        g.ellipse(nx, ny, 20 * hd, 15 * hd); g.fill(sk)
        g.ellipse(nx - 6 * hd, ny - 6 * hd, 6 * hd, 3 * hd); g.fill(WHITE, .5)
        cx.move_to(nx - 4 * hd, ny + 12 * hd)
        cx.curve_to(nx - 10 * hd, ny + 34 * hd, nx - 40 * hd, ny + 40 * hd, nx - 62 * hd, ny + 30 * hd)
        g.stroke(sk, 6 * hd)
        if mouth_open > 0:
            g.ellipse(nx - 34 * hd, ny + 42 * hd, 20 * hd, 12 * hd * mouth_open); g.fill(sk)
        g.ellipse(hx + 52 * hd, hy + 22 * hd, 14 * hd, 8 * hd); g.fill(PINK, .35)


def magnifier(g, x, y, r, p, inner, rim=NAVY):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.ctx.move_to(r * .7, r * .7); g.ctx.line_to(r * 1.45, r * 1.45); g.stroke('#8A5A36', 30)
        g.circle(0, 0, r); g.fill(WHITE)
        g.ctx.save(); g.circle(0, 0, r - 10); g.ctx.clip()
        inner(r)
        g.ctx.restore()
        g.circle(0, 0, r - 5); g.stroke(rim, 12)
        g.ellipse(-r * .4, -r * .45, r * .25, r * .1); g.fill(WHITE, .45)


def fur_patch(g, r, t, reveal=1.0, skin=SKIN, n=26, seed=2):
    """Close-up of fur: black skin with clear, glassy hairs. reveal 0 = looks white, 1 = see the skin."""
    g.ctx.rectangle(-r, -r, 2 * r, 2 * r); g.fill(skin)
    g.ctx.rectangle(-r, r * .35, 2 * r, r); g.fill(mix(skin, '#000000', .2))
    R = random.Random(seed)
    for i in range(n):
        bx = -r + (i + R.uniform(-.3, .3)) * 2 * r / n
        by = r * .4
        h = R.uniform(r * .9, r * 1.4)
        lean = R.uniform(.25, .55) + .05 * math.sin(t * 1.5 + i)
        tx, ty = bx + h * lean, by - h
        g.ctx.move_to(bx, by); g.ctx.curve_to(bx + h * .1, by - h * .5, tx - h * .25, ty + h * .2, tx, ty)
        g.stroke(WHITE, 9, .35)
        g.ctx.move_to(bx, by); g.ctx.curve_to(bx + h * .1, by - h * .5, tx - h * .25, ty + h * .2, tx, ty)
        g.stroke(WHITE, 3, .8)
    if reveal < 1:
        g.ctx.rectangle(-r, -r, 2 * r, 2 * r); g.fill(FUR, 1 - reveal)


def hair_tube(g, x0, y0, x1, y1, w, t, bubbles=0.0, a=1.0, seed=0):
    """A big see-through hair: glassy tube with bright edges; bubbles 0..1 shows the air spaces inside."""
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    with g.at(x0, y0, 1, rot=ang, alpha=a):
        g.rrect(0, -w / 2, L, w, w / 2); g.fill('#E6F6FF', .28)
        g.rrect(0, -w / 2, L, w, w / 2); g.stroke(WHITE, 7, .95)
        g.rrect(6, -w / 2 + 6, L - 12, w - 12, w / 2 - 6); g.stroke('#9CCBEA', 3, .7)
        g.ctx.move_to(w * .5, -w * .28); g.ctx.line_to(L - w * .6, -w * .28); g.stroke(WHITE, 6, .8)
        if bubbles > 0:
            R = random.Random(seed)
            n = int(L / (w * .55))
            for i in range(n):
                f = clamp(bubbles * 1.6 - i / n * .6)
                if f <= 0:
                    continue
                bx = w * .5 + i * (L - w) / n + R.uniform(-6, 6)
                by = R.uniform(-w * .14, w * .14) + 3 * math.sin(t * 2 + i)
                br_ = w * R.uniform(.13, .2) * out_back(f)
                g.circle(bx, by, S(br_)); g.fill('#CFEFFF', .55)
                g.circle(bx, by, S(br_)); g.stroke(WHITE, 3, .95)
                g.circle(bx - br_ * .35, by - br_ * .35, S(br_ * .25)); g.fill(WHITE, .9)


def ray(g, pts, p, col=YELLOW, w=10, a=1.0, head=True):
    """A light ray drawn along a polyline, grown to fraction p, with an arrow head."""
    if p <= 0:
        return
    segs = list(zip(pts, pts[1:]))
    total = sum(math.hypot(b[0] - a_[0], b[1] - a_[1]) for a_, b in segs)
    left = total * clamp(p)
    g.ctx.move_to(*pts[0])
    end, d = pts[0], (1, 0)
    for a_, b in segs:
        L = math.hypot(b[0] - a_[0], b[1] - a_[1])
        if left <= 0:
            break
        f = min(1, left / L)
        end = (lerp(a_[0], b[0], f), lerp(a_[1], b[1], f))
        d = ((b[0] - a_[0]) / L, (b[1] - a_[1]) / L)
        g.ctx.line_to(*end)
        left -= L
    g.stroke(col, w, a)
    if head:
        hx, hy = end
        px, py = -d[1], d[0]
        g.poly([(hx + d[0] * 18, hy + d[1] * 18), (hx - d[0] * 10 + px * 14, hy - d[1] * 10 + py * 14),
                (hx - d[0] * 10 - px * 14, hy - d[1] * 10 - py * 14)])
        g.fill(col, a)


def paw_pad(g, x, y, s, skin=SKIN):
    """The bottom of a big paw: furry edge, black bumpy pad and toe pads."""
    with g.at(x, y, s):
        g.ellipse(0, 0, 150, 175); g.fill(FUR_E)
        g.ellipse(0, 0, 142, 167); g.fill(FUR)
        for k in range(16):
            a = k * TAU / 16
            g.ctx.move_to(math.cos(a) * 130, math.sin(a) * 155); g.ctx.line_to(math.cos(a) * 152, math.sin(a) * 178)
        g.stroke(FUR, 10)
        g.ellipse(0, 40, 82, 70); g.fill(skin)
        R = random.Random(4)
        for i in range(22):
            g.circle(R.uniform(-55, 55), 40 + R.uniform(-45, 45), 5); g.fill(WHITE, .12)
        for k, (tx, ty) in enumerate(((-88, -70), (-34, -112), (34, -112), (88, -70), (0, -100))):
            if k == 4:
                continue
            g.ellipse(tx, ty, 30, 34); g.fill(skin)
            g.ellipse(tx - 8, ty - 10, 8, 5); g.fill(WHITE, .2)


def sunscreen(g, x, y, s, t):
    """A cheerful sunscreen bottle with a sun on the label."""
    with g.at(x, y, s, rot=.08 * math.sin(t * 1.5)):
        g.rrect(-36, -190, 72, 50, 14); g.fill('#FF8C42')
        g.rrect(-80, -150, 160, 260, 50); g.fill(NAVY)
        g.rrect(-72, -142, 144, 244, 44); g.paint(g.lgrad(-72, 0, 72, 0, [(0, '#FFF6D6'), (1, '#FFE08A')]))
        g.rrect(-58, -70, 116, 120, 24); g.fill(WHITE)
        g.sun(0, -12, 24, t)
        g.text(0, 88, 'SPF', 30, NAVY)


def thermo(g, x, y, s, level):
    with g.at(x, y, s):
        g.rrect(-26, -200, 52, 260, 26); g.fill(NAVY)
        g.rrect(-18, -192, 36, 244, 18); g.fill(WHITE)
        g.circle(0, 70, 46); g.fill(NAVY)
        g.circle(0, 70, 38); g.fill('#FF6B6B')
        h = 230 * level
        g.rrect(-10, 50 - h, 20, h + 20, 10); g.fill('#FF6B6B')
        for k in range(5):
            g.ctx.move_to(18, -160 + k * 40); g.ctx.line_to(34, -160 + k * 40)
        g.stroke(NAVY, 5)


def heat_wiggle(g, x, y, h, t, a=1.0, col='#FF9F43'):
    g.ctx.new_sub_path()
    for i in range(0, int(h) + 1, 6):
        g.ctx.line_to(x + 10 * math.sin(i / 14 - t * 6), y - i)
    g.stroke(col, 7, a)


# ------------------------------------------------------------------ Pip with a scarf
def pip_scarf(g, x, y, size, t, pose='wave', look=(0, 0)):
    mascots.draw(g, 'pip', x, y, size, t, pose, look=look)
    s = size / 300
    dy = abs(math.sin(t * 3)) * -10 * s if pose in ('wave', 'wow') else math.sin(t * 2.2) * 5 * s
    rot = math.sin(t * 1.6) * .05 + (.15 if pose == 'think' else 0)
    with g.at(x, y + dy, 1, rot=rot):
        with g.at(46 * s, 70 * s, 1, rot=-.18 + .06 * math.sin(t * 2)):
            g.rrect(-15 * s, 0, 30 * s, 86 * s, 10 * s); g.fill('#2F8FD8')
            for k in range(2):
                g.rrect(-15 * s, (22 + k * 28) * s, 30 * s, 9 * s, 3 * s); g.fill(WHITE, .9)
            for k in range(4):
                g.ctx.move_to((-11 + k * 7.5) * s, 86 * s); g.ctx.line_to((-11 + k * 7.5) * s, 100 * s)
            g.stroke('#2F8FD8', 4 * s)
        g.ctx.move_to(-78 * s, 46 * s); g.ctx.curve_to(-40 * s, 92 * s, 40 * s, 92 * s, 78 * s, 46 * s)
        g.stroke('#2F8FD8', 30 * s)
        g.ctx.move_to(-78 * s, 46 * s); g.ctx.curve_to(-40 * s, 92 * s, 40 * s, 92 * s, 78 * s, 46 * s)
        g.stroke(WHITE, 30 * s, .9, cap=0, dash=[9 * s, 24 * s])
        if pose == 'wave':
            mascots._arm_wave(g, 70 * s, 80 * s, s, t, '#E5661A', 1)
        elif pose == 'think':
            g.ctx.move_to(-60 * s, 90 * s); g.ctx.curve_to(-50 * s, 60 * s, -10 * s, 70 * s, -5 * s, 45 * s); g.stroke('#E5661A', 16 * s)


def thought(g, x, y, r, p, draw):
    if p <= 0:
        return
    with g.at(x, y, S(out_back(p))):
        g.circle(0, 0, r); g.fill(WHITE)
        g.circle(0, 0, r); g.stroke(NAVY, 6, .15)
        draw(r)


# ------------------------------------------------------------------ shots
def s0(g, u, I):          # poster: a big polar bear with a magnifier showing black skin under clear hairs
    arctic(g, I.t)
    g.shadow(470, 1112, 300, 26, .25)
    bear(g, 440, 1100, .86, I.t, seed=1.3)
    k = I.at('black', .9, line=0) if I.line == 0 else 1
    glow = math.sin(math.pi * k) if 0 < k < 1 else 0
    mx, my, mr = 380, 760, 150
    g.glow(mx, my, mr * 1.8, YELLOW, .25 + .35 * glow)
    magnifier(g, mx, my, mr, 1, lambda r: fur_patch(g, r, I.t, 1.0))
    label(g, mx, 960, 'BLACK SKIN!', 1, 300, YELLOW, 42)
    pip_scarf(g, 790, 1150, 200, I.t, 'wave', look=(-.6, -.3))


def s1(g, u, I):          # Pip waves; a bear walks by; a magnifier: let's peek
    arctic(g, I.t, top='#86CDF8', bot='#E8F7FF')
    bx = lerp(1150, 620, ease_out(prog(u, 0, 2.2)))
    walking = u < 2.2
    g.shadow(bx + 30, 1112, 220, 20, .22)
    bear(g, bx, 1100, .62, I.t, step=I.t * 5 if walking else 0, seed=.4, look=-1)
    pip_scarf(g, 230, 1080, 330, I.t, 'wave', look=(.5, -.3))
    pk = I.at('peek', .6)
    if pk > 0:
        with g.at(330, 700, S(out_back(pk)), rot=-.2 + .08 * math.sin(I.t * 2)):
            g.ctx.move_to(60, 60); g.ctx.line_to(120, 120); g.stroke('#8A5A36', 22)
            g.circle(0, 0, 80); g.fill('#E6F6FF', .6)
            g.circle(0, 0, 80); g.stroke(NAVY, 10)
            g.ellipse(-30, -32, 22, 9); g.fill(WHITE, .7)
    label(g, 690, 640, 'UNDER THE FUR', I.at('under', .5), 360, YELLOW, 38)


def s2(g, u, I):          # their fur looks as white as snow
    arctic(g, I.t, top='#9ED5F8', bot='#EEF9FF', snow=True)
    # a snowy drift, and a bear lying on it: white on white
    g.ctx.move_to(-200, 1120)
    g.ctx.curve_to(150, 880, 520, 860, 1300, 1060); g.ctx.line_to(1300, 2300); g.ctx.line_to(-200, 2300); g.ctx.close_path()
    g.paint(g.vgrad(880, 1300, [(0, WHITE), (1, '#DCEFFB')]))
    g.shadow(500, 1032, 300, 20, .18)
    bear(g, 450, 1030, .8, I.t, seed=2.1, head_dip=.35)
    wp = I.at('white', .6)
    for k, (sx, sy) in enumerate(((170, 700), (820, 760), (640, 600))):
        g.sparkle(sx, sy, 22 * wp * (.8 + .2 * math.sin(I.t * 3 + k)), WHITE)
    label(g, 300, 640, 'WHITE?', I.at('looks', .5), 230, WHITE, 44)
    label(g, 680, 1170, 'LIKE SNOW', I.at('snow', .5), 290, YELLOW, 40)


def s3(g, u, I):          # but each hair is see-through, like clear glass
    arctic(g, I.t, top='#2E6FB8', bot='#7FB8EA', bergs=False, sea='#1F5E9E')
    g.card(90, 560, 810, 560, '#173F73', 44)
    g.ctx.save(); g.rrect(90, 560, 810, 560, 44); g.ctx.clip()
    # a pattern behind the hair, seen right through it
    for k in range(9):
        g.circle(160 + k * 90, 840 + 60 * math.sin(k * 1.3), 26); g.fill((YELLOW, MINT, PINK)[k % 3], .85)
    hp = I.at('hair', .8)
    hair_tube(g, lerp(-300, 150, ease_out(hp)), 700, lerp(500, 840, ease_out(hp)), 1000, 120, I.t)
    gp = I.at('glass', .9)
    if gp > 0:
        f = clamp((I.t - I.word('glass')) / 1.0)
        g.sparkle(lerp(240, 760, f), lerp(740, 960, f), 30 * math.sin(math.pi * f), WHITE)
    g.ctx.restore()
    label(g, 300, 1170, 'SEE-THROUGH', I.at('see', .5), 330, MINT, 38)
    label(g, 700, 1170, 'LIKE GLASS', gp, 290, YELLOW, 40)


def s4(g, u, I):          # inside each hair are tiny spaces full of air
    arctic(g, I.t, top='#2E6FB8', bot='#7FB8EA', bergs=False, sea='#1F5E9E')
    g.card(90, 560, 810, 560, '#173F73', 44)
    g.ctx.save(); g.rrect(90, 560, 810, 560, 44); g.ctx.clip()
    bp = I.at('tiny', 1.4)
    hair_tube(g, 40, 660, 900, 720, 110, I.t, bubbles=bp, seed=1)
    hair_tube(g, 60, 880, 940, 830, 130, I.t, bubbles=bp, seed=5)
    hair_tube(g, 20, 1040, 880, 1080, 100, I.t, bubbles=bp, seed=9)
    g.ctx.restore()
    label(g, CX, 1170, 'FULL OF AIR', I.at('air', .5), 320, YELLOW, 40)


def s5(g, u, I):          # light bounces all around, so the fur looks white
    arctic(g, I.t, top='#2E6FB8', bot='#7FB8EA', bergs=False, sea='#1F5E9E')
    g.card(90, 560, 810, 560, '#173F73', 44)
    g.ctx.save(); g.rrect(90, 560, 810, 560, 44); g.ctx.clip()
    for k, (y0, y1) in enumerate(((760, 700), (880, 900), (1000, 1030))):
        hair_tube(g, 80, y0, 900, y1, 90, I.t, bubbles=1, seed=k * 3, a=.9)
    lp = I.at('light', 1.2)
    bp = I.at('bounces', 1.6)
    g.sun(170, 640, 38, I.t)
    rays = [
        [(200, 660), (380, 760), (300, 880), (520, 900), (470, 640)],
        [(210, 680), (560, 720), (640, 1000), (760, 880), (860, 640)],
        [(190, 700), (330, 1000), (520, 1040), (620, 760), (900, 1090)],
    ]
    for k, pts in enumerate(rays):
        ray(g, pts[:2], lp, YELLOW, 9, .95, head=bp <= 0)
        if bp > 0:
            ray(g, pts, lerp(.25, 1, clamp(bp * 1.2 - k * .1)), YELLOW, 9, .95)
    wp = I.at('white', .8)
    if wp > 0:
        g.glow(CX, 860, 420, WHITE, .55 * wp)
    g.ctx.restore()
    label(g, 320, 1170, 'BOUNCE!', bp, 240, YELLOW, 42)
    label(g, 680, 1170, 'LOOKS WHITE', wp, 320, WHITE, 38)


def s6(g, u, I):          # spot the black skin on its nose, lips and paw pads
    arctic(g, I.t, top='#8FD0F8', bot='#EAF7FF')
    # a big head close-up on the left (the bear is cropped by the frame)
    g.ctx.save(); g.rrect(70, 560, 560, 470, 40); g.ctx.clip()
    g.ctx.rectangle(70, 560, 560, 470); g.paint(g.vgrad(560, 1030, [(0, '#9ED5F8'), (1, '#E4F5FF')]))
    bx, by, bs = -185, 1150, 1.55
    bear(g, bx, by, bs, I.t, seed=.9)
    g.ctx.restore()
    g.rrect(70, 560, 560, 470, 40); g.stroke(NAVY, 10)
    hy = -230 + 4 * math.sin(I.t * 1.4 + .9)
    nx, ny = bx + 432 * bs, by + (hy + 6) * bs
    np_ = I.at('nose', .5)
    lp = I.at('lips', .5)
    if np_ > 0:
        g.circle(nx, ny, 48 * S(out_back(np_))); g.stroke(YELLOW, 9)
    if lp > 0:
        g.ellipse(nx - 52, ny + 50, 78 * S(out_back(lp)), 36 * S(out_back(lp))); g.stroke(MINT, 9)
    label(g, nx - 20, 640, 'NOSE', np_, 170, YELLOW, 38)
    label(g, 250, 980, 'LIPS', lp, 160, MINT, 38)
    pp = I.at('paw', .7)
    with g.at(780, 900, S(out_back(pp)) if pp > 0 else .001):
        paw_pad(g, 0, 0, .9)
    label(g, 780, 1150, 'PAW PADS', I.at('pads', .5), 270, PINK, 38)


def s7(g, u, I):          # cubs are born with pink skin that turns black
    arctic(g, I.t, top='#B8D9FA', bot='#F2F9FF', snow=True)
    tb = I.at('turns', 1.6)
    sk = mix(SKIN_PINK, SKIN, tb)
    g.shadow(720, 1108, 230, 18, .2)
    bear(g, 700, 1100, .6, I.t, seed=2.2, head_dip=.25, face=-1, look=1)
    cp = ease_out(prog(u, 0, 1.0))
    g.shadow(330, 1110, 150, 12, .2)
    bear(g, lerp(-100, 300, cp), 1100, .4, I.t, step=I.t * 6 if cp < 1 else 0, seed=3.3, cub=True, skin=sk)
    for k in range(2):
        hp = (I.t * .5 + k * .5) % 1
        g.ctx.save(); g.ctx.translate(500 + 30 * k, 840 - 120 * hp); g.ctx.scale(1, 1)
        g.ctx.move_to(0, 8); g.ctx.curve_to(-26, -10, -14, -30, 0, -16); g.ctx.curve_to(14, -30, 26, -10, 0, 8)
        g.ctx.restore(); g.fill(PINK, .8 * math.sin(math.pi * hp))
    pk = I.at('pink', .6)

    def inner(r):
        fur_patch(g, r, I.t, 1.0, skin=sk, n=18, seed=7)
    magnifier(g, 250, 700, 120, pk, inner)
    label(g, 520, 650, 'PINK', pk * (1 - tb), 170, SKIN_PINK, 42)
    label(g, 520, 650, 'BLACK', tb, 190, NAVY, 42, tcol=WHITE)


def s8(g, u, I):          # scientists think dark skin may soak up the sun's warmth
    arctic(g, I.t, top='#7EC8F7', bot='#FFF3D6')
    g.sun(200, 650, 70, I.t)
    sp = I.at('soak', 1.0)

    def inner(r):
        fur_patch(g, r, I.t, 1.0, n=20, seed=3)
        if sp > 0:
            g.glow(0, 0, r * 1.1, '#FF9F43', .45 * sp)
    mx, my, mr = 560, 820, 170
    for k in range(4):
        f = (I.t * .8 + k / 4) % 1
        x0, y0 = 260, 690
        x1, y1 = mx - 40 + k * 20, my - 60 + k * 30
        if sp > 0:
            g.ctx.move_to(lerp(x0, x1, f * .6), lerp(y0, y1, f * .6)); g.ctx.line_to(lerp(x0, x1, f * .6 + .25), lerp(y0, y1, f * .6 + .25))
            g.stroke(SUN, 12, .9 * sp)
    magnifier(g, mx, my, mr, I.at('dark', .6), inner)
    wp = I.at('warmth', .8)
    if wp > 0:
        for k in range(3):
            heat_wiggle(g, mx - 60 + k * 60, my - mr - 20, 90 * wp, I.t + k, .8 * wp)
    thermo(g, 850, 880, .7, lerp(.25, .7, wp))
    label(g, 200, 820, 'MAYBE', I.at('think', .5), 190, WHITE, 38)
    label(g, CX, 1170, 'WARM SUN', wp, 260, YELLOW, 42)


def s9(g, u, I):          # it may also block strong sunshine, like built-in sunscreen
    arctic(g, I.t, top='#7EC8F7', bot='#FFF6DE')
    g.sun(170, 640, 60, I.t)
    bp = I.at('block', .8)
    # a shield of dark skin; strong rays bounce off it
    sx, sy = 520, 860
    with g.at(sx, sy, S(out_back(clamp(bp + (.001 if bp <= 0 else 0))))):
        g.ctx.move_to(0, -170); g.ctx.curve_to(120, -150, 150, -120, 150, -40); g.ctx.curve_to(150, 80, 60, 150, 0, 190)
        g.ctx.curve_to(-60, 150, -150, 80, -150, -40); g.ctx.curve_to(-150, -120, -120, -150, 0, -170); g.ctx.close_path()
        g.fill(NAVY, keep=True); g.stroke(YELLOW, 12)
        g.ellipse(-50, -90, 50, 26); g.fill(WHITE, .15)
        g.text(0, 30, 'SKIN', 44, WHITE)
    if bp > 0:
        for k in range(3):
            f = (I.t * .9 + k / 3) % 1
            y = 760 + k * 90
            hx = sx - 150
            if f < .5:
                x = lerp(230, hx, f * 2)
                g.ctx.move_to(x - 70, y - 20 * (1 - f * 2)); g.ctx.line_to(x, y)
            else:
                ff = (f - .5) * 2
                g.ctx.move_to(hx, y); g.ctx.line_to(hx - 90 * ff, y - 110 * ff)
            g.stroke('#FFB020', 12, .85)
    sc = I.at('like', .6)
    sunscreen(g, 830, 900, .95 * S(out_back(sc)), I.t)
    label(g, 520, 1170, 'LIKE SUNSCREEN', sc, 380, YELLOW, 38)


def s10(g, u, I):         # under the skin, thick fat keeps them cosy: fur, skin, fat layers
    arctic(g, I.t, top='#8FD0F8', bot='#EAF7FF')
    x0, w = 150, 520
    fp = I.at('fat', 1.0)
    sp = I.at('skin', .7)
    g.card(x0 - 20, 560, w + 40, 600, '#EAF6FF', 40)
    # fur layer
    with g.clip_rect(x0, 580, w, 190, 24):
        g.ctx.rectangle(x0, 580, w, 190); g.paint(g.vgrad(580, 770, [(0, '#8FC6EC'), (1, '#BFE0F5')]))
        R = random.Random(5)
        for i in range(30):
            bx = x0 + i * w / 30 + R.uniform(-4, 4)
            g.ctx.move_to(bx, 770); g.ctx.curve_to(bx + 6, 700, bx + 20, 650, bx + 34 + 6 * math.sin(I.t * 1.5 + i), 600)
            g.stroke(WHITE, 9, .9)
            g.ctx.move_to(bx, 770); g.ctx.curve_to(bx + 6, 700, bx + 20, 650, bx + 34 + 6 * math.sin(I.t * 1.5 + i), 600)
            g.stroke(FUR_E, 2, .6)
    # skin layer
    if sp > 0:
        g.rrect(x0, 770, w, 50 * sp, 6); g.fill(SKIN)
    # fat layer grows in
    if fp > 0:
        h = 300 * fp
        g.rrect(x0, 820, w, h, 24); g.paint(g.vgrad(820, 1120, [(0, '#FFF1C4'), (1, FAT)]))
        R = random.Random(2)
        for i in range(14):
            g.circle(x0 + R.uniform(30, w - 30), 820 + R.uniform(20, max(21, h - 20)), R.uniform(14, 26)); g.fill(WHITE, .35)
    label(g, 820, 680, 'FUR', 1, 150, MINT, 38)
    label(g, 820, 800, 'SKIN', sp, 170, NAVY, 38, tcol=WHITE)
    label(g, 820, 960, 'FAT', fp, 150, YELLOW, 40)
    cp = I.at('cosy', .7)
    if cp > 0:
        for k in range(3):
            g.sparkle(250 + k * 160, 980 + 30 * math.sin(I.t * 2 + k), 18 * cp, '#FFB020')
    label(g, 410, 1060, 'COSY!', cp, 200, MINT, 42)


def s11(g, u, I):         # question: what else looks white, but is really clear?
    arctic(g, I.t, snow=True)
    g.shadow(720, 1112, 200, 18, .2)
    bear(g, 690, 1100, .5, I.t, seed=4.4, look=-1, face=-1)
    pip_scarf(g, 230, 1060, 300, I.t, 'think', look=(.5, -.6))
    for cx, cy, r in ((340, 880, 14), (380, 830, 20)):
        g.circle(cx, cy, r); g.fill(WHITE)
    th = I.at('else', 1.2)
    for k, (cx, cy) in enumerate(((400, 680), (620, 620), (820, 700))):
        p = clamp(th * 1.8 - k * .35) if th > 0 else 0
        thought(g, cx, cy, 90, p, lambda r, k=k: g.qmark(0, 0, 120, (YELLOW, MINT, PINK)[k]))
    g.glow(690, 880, 160, WHITE, .3 * clamp(I.at('clear', .6)))


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11])}
