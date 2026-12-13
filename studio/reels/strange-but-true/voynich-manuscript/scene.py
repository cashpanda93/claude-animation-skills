"""Strange But True #20: the Voynich manuscript. Visual zone y 560-1180, centre x 490.
Eerie but calm: candlelit parchment, green-ink 'Voynichese' drawn as invented squiggles (never real text),
odd plants, a zodiac wheel and little faceless bathers shown only from the shoulders up. People are faceless
silhouettes. Every shot has its main props on screen from its first frame."""
import math
import random

import mascots
from core.gfx import ease, out_back, prog, lerp, clamp, mix, rgb

CX = 490
GREEN = '#39FF88'
GLOW = '#9CFFC4'
LILAC = '#B48CFF'
PLATE = '#2A1352'
AMBER = '#FFC85A'
RED = '#FF5C7A'
SIL = '#160A28'
PAPER = '#F4EEDC'
PARCH = ('#F2E2BC', '#D8BE8A')
INK = '#3A2A4A'
VINK = '#5A3A22'          # the manuscript's brown ink
POOL = '#4FC79A'
WOOD = '#6A4430'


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


def END(I):
    """Absolute end time of this shot's line (the next line's start)."""
    st = I.spec['starts']
    return st[I.k + 1] if I.k + 1 < len(st) else I.start + 4.0


def panel_card(g, col='#1E1040'):
    g.card(110, 590, 760, 560, col, 36, border=LILAC)
    clip_panel(g, 110, 590, 760, 560, 36)


def library_bg(g, t):
    """A dark library: shelves of spines fading into purple fog. Leaves the clip OPEN."""
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#2A1452'), (1, '#120624')]))
    clip_panel(g)
    R = random.Random(5)
    for row, y in enumerate((600, 760, 920)):
        g.rrect(90, y + 140, 800, 16, 0); g.fill('#3A2048', .8)
        x = 96
        while x < 884:
            w = R.uniform(18, 34); h = R.uniform(100, 138)
            g.rrect(x, y + 140 - h, w, h, 3); g.fill(R.choice(['#3E2458', '#4A2A50', '#2E1E4A', '#523060']), .75)
            x += w + 3
    g.rrect(90, 560, 800, 620, 0); g.paint(g.vgrad(560, 1180, [(0, rgb('#120624', .25)), (1, rgb('#120624', .65))]))


# ------------------------------------------------------------------ the script
def glyph(g, x, y, s, kind, col=VINK, w=3.2, a=1.0):
    """One invented 'Voynichese'-style glyph (loops, hooks and tall looped 'gallows'); baseline y."""
    c = g.ctx
    with g.at(x, y, S(s)):
        if kind == 0:      # o
            g.ellipse(0, -7, 6, 7); g.stroke(col, w, a)
        elif kind == 1:    # a: loop with a tail
            g.ellipse(-1, -7, 6, 7); g.stroke(col, w, a)
            c.move_to(5, -12); c.curve_to(6, -4, 6, 0, 9, 1); g.stroke(col, w, a)
        elif kind == 2:    # 9: loop with a descender curling left
            g.ellipse(0, -9, 6, 6); g.stroke(col, w, a)
            c.move_to(6, -9); c.curve_to(7, 4, 2, 10, -5, 8); g.stroke(col, w, a)
        elif kind == 3:    # gallows: two tall strokes joined by a loop
            c.move_to(-6, 0); c.line_to(-6, -24); g.stroke(col, w, a)
            c.move_to(4, 0); c.line_to(4, -24); g.stroke(col, w, a)
            c.move_to(-6, -14); c.curve_to(-14, -26, 14, -30, 10, -12); g.stroke(col, w, a)
        elif kind == 4:    # c-hook
            c.move_to(6, -12); c.curve_to(-6, -16, -8, 2, 6, -1); g.stroke(col, w, a)
        elif kind == 5:    # 8-like double loop
            g.ellipse(0, -5, 5, 5); g.stroke(col, w, a)
            g.ellipse(0, -15, 4, 5); g.stroke(col, w, a)
        else:              # i-i-n: little humps
            c.move_to(-8, 0); c.curve_to(-8, -10, -2, -10, -2, 0)
            c.curve_to(-2, -10, 4, -10, 4, 0); c.curve_to(6, 2, 10, 0, 10, -4); g.stroke(col, w, a)


def word_glyphs(R, lo=2, hi=5):
    return [R.choice((0, 1, 1, 2, 3, 4, 5, 6, 0, 2)) for _ in range(R.randint(lo, hi))]


def script_lines(g, x0, y0, w, rows, seed=1, col=VINK, s=1.0, gap=34, p=1.0, a=1.0, lw=3.2):
    """Rows of flowing glyph-words, written left to right; p (0..1) reveals them in reading order."""
    R = random.Random(seed)
    total = rows * 1.0
    for r in range(rows):
        x = x0
        y = y0 + r * gap
        while True:
            wd = word_glyphs(R)
            ww = len(wd) * 15 * s
            if x + ww > x0 + w:
                break
            if (r + (x - x0) / w) / total < p:
                for k, kind in enumerate(wd):
                    glyph(g, x + k * 15 * s, y, s, kind, col, lw, a)
            x += ww + 14 * s


def parchment(g, x, y, w, h, r=10, a=1.0):
    g.rrect(x, y, w, h, r); g.paint(g.rgrad(x + w * .45, y + h * .4, max(w, h) * .75, [(0, PARCH[0]), (.7, PARCH[0]), (1, PARCH[1])]))
    g.rrect(x, y, w, h, r); g.stroke('#B89A66', 3, .6 * a)


def weird_plant(g, x, y, s, t=0.0, col=VINK):
    """An unidentifiable plant in the manuscript's style: bulbous roots, odd leaves, a strange flower; (x, y) = root crown."""
    with g.at(x, y, S(s)):
        # roots: fat bulbs and tendrils
        for k, (dx, dy, rx) in enumerate(((-34, 34, 26), (10, 46, 30), (46, 28, 20))):
            g.ellipse(dx, dy, rx, rx * .7); g.fill('#C89A6A')
            g.ellipse(dx, dy, rx, rx * .7); g.stroke(col, 3)
        for k in range(5):
            g.smooth([(-40 + k * 22, 60), (-50 + k * 26, 90), (-36 + k * 22, 120)]); g.stroke(col, 2.5)
        # stem with a gentle sway
        sw = 6 * math.sin(t * 1.2)
        g.smooth([(0, 10), (sw * .3, -60), (sw, -140), (sw * 1.4, -200)]); g.stroke('#4A7A3A', 6)
        # leaves: rounded, oddly lobed
        for k, (yy, side, ln) in enumerate(((-50, -1, 80), (-90, 1, 90), (-140, -1, 70), (-160, 1, 60))):
            with g.at(sw * (-yy / 200), yy, 1, sx=side, sy=1, rot=-.3):
                g.smooth([(0, 0), (ln * .4, -26), (ln, -10), (ln * .8, 10), (ln * .5, 14), (ln * .3, 6)], close=True)
                g.fill('#7FBF5A')
                g.smooth([(0, 0), (ln * .4, -26), (ln, -10), (ln * .8, 10), (ln * .5, 14), (ln * .3, 6)], close=True)
                g.stroke(col, 2.5)
                g.smooth([(4, 0), (ln * .5, -6), (ln * .9, -8)]); g.stroke(col, 1.5)
        # a strange flower: cup with tendrils and eye-like dots (no face)
        with g.at(sw * 1.4, -210):
            g.poly([(-30, 0), (30, 0), (44, -40), (-44, -40)]); g.fill('#5C8AD8')
            g.poly([(-30, 0), (30, 0), (44, -40), (-44, -40)]); g.stroke(col, 3)
            for k in range(5):
                ang = math.pi + k * math.pi / 4
                g.smooth([(0, -40), (math.cos(ang) * 30, -40 + math.sin(ang) * 30 - 10), (math.cos(ang) * 50, -40 + math.sin(ang) * 40)])
                g.stroke('#C84A4A', 4)
            g.ellipse(0, -40, 44, 10); g.fill('#F2D27A')
            g.ellipse(0, -40, 44, 10); g.stroke(col, 2.5)


def zodiac(g, x, y, r, t, spin=0.0, col=VINK):
    """A zodiac-style wheel: rings of segments with little stars, a sun in the centre (no face)."""
    with g.at(x, y, 1, rot=spin):
        g.circle(0, 0, r); g.fill('#E8D2A0')
        g.circle(0, 0, r); g.stroke(col, 4)
        g.circle(0, 0, r * .72); g.stroke(col, 3)
        g.circle(0, 0, r * .42); g.fill('#9CC8E8')
        g.circle(0, 0, r * .42); g.stroke(col, 3)
        for k in range(12):
            ang = k * math.tau / 12
            g.ctx.move_to(math.cos(ang) * r * .42, math.sin(ang) * r * .42)
            g.ctx.line_to(math.cos(ang) * r, math.sin(ang) * r); g.stroke(col, 2)
            mid = ang + math.tau / 24
            g.star(math.cos(mid) * r * .86, math.sin(mid) * r * .86, r * .06, '#D8A030', 1, 5, .45, mid)
            # a tiny glyph in each inner segment
            with g.at(math.cos(mid) * r * .58, math.sin(mid) * r * .58, 1, rot=mid + math.pi / 2):
                glyph(g, 0, 6, r / 160, k % 7, col, 2.5)
        for k in range(16):
            ang = k * math.tau / 16 + t * .3
            g.ctx.move_to(math.cos(ang) * r * .16, math.sin(ang) * r * .16)
            g.ctx.line_to(math.cos(ang) * r * .34, math.sin(ang) * r * .34); g.stroke('#E8A030', 5)
        g.circle(0, 0, r * .16); g.fill('#F2C04A')
        g.circle(0, 0, r * .16); g.stroke(col, 2.5)


def bather(g, x, y, s, col='#F2D6CE'):
    """A tiny faceless bather, shown from the shoulders up only; (x, y) = waterline."""
    with g.at(x, y, S(s)):
        g.ellipse(0, -6, 22, 14); g.fill(col)
        g.ellipse(0, -6, 22, 14); g.stroke(VINK, 2.5)
        g.circle(0, -32, 14); g.fill(col)
        g.circle(0, -32, 14); g.stroke(VINK, 2.5)
        g.ctx.arc(0, -34, 14, math.pi * 1.05, math.pi * 1.95); g.stroke('#8A5A3A', 5)


def tub(g, x, y, w, h, t, n=2, seed=0):
    """A green pool in a rounded tub with bathers; (x, y) = top-left of the water."""
    R = random.Random(seed)
    g.rrect(x - 10, y - 6, w + 20, h + 16, 22); g.fill('#C8A878')
    g.rrect(x - 10, y - 6, w + 20, h + 16, 22); g.stroke(VINK, 3)
    for k in range(n):
        bx = x + (k + .5) * w / n + R.uniform(-8, 8)
        bather(g, bx, y + 14 + 3 * math.sin(t * 2 + k + seed), .9)
    g.rrect(x, y + 10, w, h - 4, 14); g.fill(POOL, .92)
    for k in range(3):
        yy = y + 22 + k * 12
        g.smooth([(x + 10, yy), (x + w * .3, yy - 4 + 3 * math.sin(t * 2 + k)), (x + w * .6, yy + 3), (x + w - 10, yy)]); g.stroke('#A8F0D0', 2.5, .7)


def pipe(g, pts, t, flow=1.0):
    g.smooth(pts); g.stroke(VINK, 20)
    g.smooth(pts); g.stroke('#D8B888', 14)
    g.smooth(pts); g.stroke(POOL, 6, .9, dash=[10, 12])
    # water dashes move along the pipe
    if flow > 0:
        g.ctx.save()
        g.smooth(pts)
        g.ctx.set_dash([10, 14], -t * 40)
        g.set('#E0FFF0', .8 * flow); g.ctx.set_line_width(4); g.ctx.stroke()
        g.ctx.restore()


def open_book(g, cx, cy, w, h, t, left=None, right=None, glow=.3):
    """An open manuscript seen from above; left/right callbacks draw in page coords (0,0 top-left)."""
    g.glow(cx, cy, w * .7, GREEN, glow)
    g.shadow(cx, cy + h / 2 + 10, w * .52, 26, .45)
    g.rrect(cx - w / 2 - 14, cy - h / 2 - 8, w + 28, h + 24, 16); g.fill('#5A3020')
    for side, fn in ((-1, left), (1, right)):
        px = cx - w / 2 if side < 0 else cx
        g.ctx.save()
        g.rrect(px, cy - h / 2, w / 2, h, 8); g.ctx.clip()
        parchment(g, px, cy - h / 2, w / 2, h, 8)
        if fn:
            with g.at(px, cy - h / 2):
                fn(g)
        g.rrect(px, cy - h / 2, w / 2, h, 0)
        g.paint(g.lgrad(cx, 0, cx + 50 * side, 0, [(0, rgb('#5A3A22', .35)), (1, rgb('#5A3A22', 0))]))
        g.ctx.restore()
    g.ctx.move_to(cx, cy - h / 2); g.ctx.line_to(cx, cy + h / 2); g.stroke('#8A6A42', 3)


def candle(g, x, y, s, t):
    with g.at(x, y, S(s)):
        g.glow(0, -150, 150, '#FFC870', .35)
        g.ellipse(0, 0, 44, 12); g.fill('#8A7A6A')
        g.rrect(-22, -120, 44, 120, 8); g.fill('#F4E8D0')
        g.smooth([(-22, -108), (-14, -96), (-16, -80)]); g.stroke('#E8DCC0', 6)
        g.ctx.move_to(0, -120); g.ctx.line_to(0, -132); g.stroke('#2A1A1A', 3)
        g.flame(0, -128, .28, t)


def magnifier(g, x, y, s, rot=-.6, a=1.0):
    with g.at(x, y, S(s), rot=rot, alpha=a):
        g.rrect(70, -12, 130, 24, 10); g.fill('#7A4A30')
        g.circle(0, 0, 76); g.fill('#E8F4FF', .18)
        g.circle(0, 0, 76); g.stroke('#D8B060', 12)
        g.ctx.arc(0, 0, 58, math.pi * 1.1, math.pi * 1.45); g.stroke('#FFFFFF', 6, .6)


def man(g, x, y, h, a=1.0, face=1, arm=0.0, hat=True):
    """A faceless man silhouette (optional brimmed hat); lilac rim. arm lifts the front arm."""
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
            g.ellipse(0, -598, 96, 16); g.fill(SIL)
            g.rrect(-56, -660, 112, 66, 16); g.fill(SIL)
            g.ctx.move_to(-96, -598); g.ctx.line_to(96, -598); g.stroke(LILAC, 4, .55)
        else:
            g.ctx.arc(0, -550, 60, math.pi * 1.1, math.pi * 1.9); g.stroke(LILAC, 5, .55)
        g.ctx.arc(0, -470, 80, math.pi * 1.15, math.pi * 1.85); g.stroke(LILAC, 3, .35)


def closed_book(g, x, y, s, rot=0.0, a=1.0):
    with g.at(x, y, S(s), rot=rot, alpha=a):
        g.rrect(-70, -90, 140, 180, 10); g.fill('#E8D8B0')
        g.rrect(-76, -96, 140, 180, 10); g.fill('#B89A6A')
        g.rrect(-76, -96, 140, 180, 10); g.stroke(VINK, 4)
        glyph(g, -30, -10, 1.6, 3); glyph(g, 2, -10, 1.6, 1); glyph(g, 30, -10, 1.6, 2)


def headline(g, x, y, s, year, p=1.0, crossed=0.0, rot=0.0):
    if p <= 0:
        return
    with g.at(x, y, S(s * out_back(p)), rot=rot):
        g.shadow(0, 120, 150, 14, .3)
        g.rrect(-160, -110, 320, 220, 8); g.fill(PAPER)
        g.text(0, -70, 'DAILY NEWS', 22, INK)
        g.ctx.move_to(-140, -58); g.ctx.line_to(140, -58); g.stroke(INK, 2)
        g.text(0, -6, 'SOLVED!', 54, '#8A2A3A')
        g.text(0, 34, 'VOYNICH CODE', 26, INK)
        for k in range(2):
            g.rrect(-130, 52 + k * 18, 260, 7, 3); g.fill('#B8AC94')
        g.pill(0, 110, 120, 44, PLATE, str(year), '#FFFFFF', 24)
        if crossed > 0:
            c = ease(crossed)
            g.ctx.move_to(-150, -100); g.ctx.line_to(lerp(-150, 150, c), lerp(-100, 100, c)); g.stroke(RED, 12)
            if crossed > .5:
                c2 = ease(crossed * 2 - 1)
                g.ctx.move_to(150, -100); g.ctx.line_to(lerp(150, -150, c2), lerp(-100, 100, c2)); g.stroke(RED, 12)


# ------------------------------------------------------------------ shots
def poster_left(t):
    def f(g):
        weird_plant(g, 150, 230, .62, t)
        script_lines(g, 30, 290, 240, 2, 3, s=.8, gap=26)
        script_lines(g, 30, 30, 240, 2, 4, s=.8, gap=26)
    return f


def poster_right(t):
    def f(g):
        zodiac(g, 140, 170, 100, t, t * .08)
        script_lines(g, 24, 300, 250, 2, 5, s=.8, gap=26)
    return f


def s0(g, u, I):          # poster: the open manuscript glowing on a candlelit desk
    library_bg(g, I.t)
    g.rrect(90, 1040, 800, 140, 0); g.paint(g.vgrad(1040, 1180, [(0, '#5A3424'), (1, '#2E1A14')]))
    open_book(g, CX, 900, 600, 340, I.t, poster_left(I.t), poster_right(I.t), .28 + .06 * math.sin(I.t * 2))
    # glyphs drift up off the page like smoke
    R = random.Random(9)
    for k in range(16):
        ph = (I.t * .18 + R.random()) % 1
        gx = R.uniform(240, 740) + 30 * math.sin(I.t + k)
        gy = lerp(760, 600, ph)
        glyph(g, gx, gy, 1.6 + ph, R.randint(0, 6), GREEN, 3.5, .9 * math.sin(ph * math.pi))
    candle(g, 160, 1090, .85, I.t)
    magnifier(g, 640, 1110, .55, -.3)
    g.ctx.restore()
    label(g, CX, 640, 'THE VOYNICH MANUSCRIPT', prog(u, .1, .5), 470, PLATE, GREEN, 30, 62)
    hoot(g, 800, 1110, 100, I.t, 'wow', look=(-.5, .4))


def beinecke(g, x, y, s, t):
    """Yale's Beinecke Library: a box of glowing marble panes raised on corner piers; (x, y) = ground centre."""
    with g.at(x, y, S(s)):
        g.shadow(0, 4, 320, 20, .4)
        for px in (-270, 250):
            g.poly([(px, 0), (px + 20, 0), (px + 10, -60)]); g.fill('#C8C0D0')
        g.rrect(-290, -330, 580, 270, 6); g.fill('#D8D0DC')
        for r in range(4):
            for c in range(8):
                bx, by = -278 + c * 71, -320 + r * 64
                g.rrect(bx + 6, by + 6, 59, 52, 2)
                g.paint(g.rgrad(bx + 35, by + 32, 44, [(0, '#FFD890'), (1, '#E89A40')]))
                g.rrect(bx + 6, by + 6, 59, 52, 2); g.fill('#FFE8A8', .12 + .08 * math.sin(t * 1.3 + r + c))
        g.rrect(-200, -60, 400, 60, 0); g.fill('#3A2A40')
        g.rrect(-190, -54, 380, 48, 0); g.fill('#FFE0A0', .35)
        g.glow(0, -200, 340, '#FFC870', .2)


def s1(g, u, I):          # it's the Voynich manuscript, kept at Yale University
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#3A1C70'), (1, '#7A4A8A')]))
    clip_panel(g)
    g.moon(820, 780, 32, '#F4F1DE')
    for k in range(5):
        g.star(150 + k * 130, 620 + (k % 2) * 40, 5, '#FFFFFF', .7)
    g.rrect(90, 1060, 800, 120, 0); g.fill('#4A3A5A')
    for k in range(9):
        g.ctx.move_to(90 + k * 100, 1060); g.ctx.line_to(60 + k * 110, 1180); g.stroke('#5A4A6A', 3)
    beinecke(g, CX, 1060, .9 + .05 * ease(prog(u, 0, 1)), I.t)
    for x in (140, 840):
        g.circle(x, 960, 60); g.fill('#2A1E3A'); g.rrect(x - 8, 990, 16, 70, 3); g.fill('#2A1E3A')
    g.ctx.restore()
    vp = first(I, 'voynich', u)
    if vp > 0:
        with g.at(270, 690, S(out_back(vp))):
            closed_book(g, 0, 0, .55)
            g.pill(110, 0, 150, 50, PAPER, 'MS 408', PLATE, 24)
    label(g, CX, 1120, 'YALE UNIVERSITY', I.at('yale', .5), 320, GREEN, PLATE, 30, 62)
    label(g, 660, 690, 'BEINECKE LIBRARY', prog(u, .05, .45), 300, '#FFFFFF', PLATE, 26, 56)


def s2(g, u, I):          # its parchment was carbon dated to the early 1400s
    panel_card(g, '#241048')
    # a page with a tiny margin sample lifting out
    parchment(g, 150, 630, 250, 330)
    script_lines(g, 172, 680, 200, 7, 11, s=.75, gap=34)
    sp = ease(prog(I.t, I.start + .2, I.start + 1.2))
    g.rrect(372, 900, 16, 40, 2); g.fill('#241048')
    with g.at(lerp(380, 470, sp), lerp(920, 820, sp), 1 + .6 * sp, rot=.4 * sp):
        g.rrect(-8, -20, 16, 40, 2); g.fill(PARCH[0])
        g.rrect(-8, -20, 16, 40, 2); g.stroke('#B89A66', 2)
    # carbon atom
    cp = I.at('carbon', .6)
    with g.at(650, 790, S(.5 + .5 * out_back(cp)) if cp > 0 else .5, alpha=clamp(.35 + cp)):
        for k in range(3):
            with g.at(0, 0, 1, rot=k * math.pi / 3 + I.t * .4):
                g.ellipse(0, 0, 120, 40); g.stroke(LILAC, 4, .8)
                ang = I.t * 2.4 + k * 2
                g.circle(120 * math.cos(ang), 40 * math.sin(ang), 9); g.fill(GREEN)
        g.circle(0, 0, 44); g.fill(AMBER)
        g.text(0, 13, 'C14', 34, PLATE)
    g.arrow(420, 840, 530, 800, '#FFFFFF', 5, 18, .5 + .4 * sp)
    # timeline 1300-1600 with the dated band
    y = 1060
    g.ctx.move_to(150, y); g.ctx.line_to(830, y); g.stroke('#FFFFFF', 4, .7)
    for k, yr in enumerate((1300, 1400, 1500, 1600)):
        x = 150 + k * 680 / 3
        g.ctx.move_to(x, y - 12); g.ctx.line_to(x, y + 12); g.stroke('#FFFFFF', 4, .7)
        g.text(x, y + 50, str(yr), 26, '#E8E0F8', a=.8)
    bp = I.at('fourteen', .6)
    if bp > 0:
        x0 = 150 + (1404 - 1300) / 300 * 680
        x1 = 150 + (1438 - 1300) / 300 * 680
        g.rrect(x0, y - 20, max(1, (x1 - x0) * ease(bp)), 40, 8); g.fill(GREEN, .9)
        g.glow((x0 + x1) / 2, y, 80, GREEN, .4 * bp)
    g.ctx.restore()
    label(g, 275, 610, 'PARCHMENT', prog(u, 0, .4), 220, PAPER, PLATE, 26, 54)
    label(g, 640, 975, 'ABOUT 1404 TO 1438', bp, 360, GREEN, PLATE, 28, 58)


def s3(g, u, I):          # about 240 pages survive, in a flowing, unknown script
    library_bg(g, I.t)
    fan = ease(prog(I.t, I.start, I.word('forty') + .2))
    for k in range(9):
        ang = lerp(0, -.5 + k * .12, fan)
        with g.at(330, 1110, 1, rot=ang):
            parchment(g, -110, -380, 220, 360, 8)
            script_lines(g, -90, -340, 180, 8, 20 + k, s=.6, gap=40, a=.8)
    cp = clamp((I.t - I.start) / max(.3, I.word('forty') - I.start))
    with g.at(330, 650, S(out_back(prog(u, 0, .3)))):
        g.rrect(-150, -50, 300, 100, 26); g.fill(PLATE, .92)
        g.text(0, 28, f'~{int(round(lerp(0, 240, ease(cp))))}', 72, GREEN)
    # a big page writing itself
    parchment(g, 560, 680, 290, 420, 10)
    wp = prog(I.t, I.word('unknown') - .4, END(I) - .2)
    script_lines(g, 580, 730, 250, 10, 42, s=1.0, gap=38, p=max(.08, wp))
    g.ctx.restore()
    label(g, 330, 740, 'PAGES SURVIVE', I.at('survive', .5), 250, PAPER, PLATE, 26, 54)
    label(g, 705, 1130, 'UNKNOWN SCRIPT', I.at('unknown', .5), 300, GREEN, PLATE, 28, 58)


def s4(g, u, I):          # no one knows what language it is, or if it's one at all
    panel_card(g, '#2A1656')
    parchment(g, 150, 640, 680, 230, 16)
    R = random.Random(77)
    kinds = [3, 1, 6, 0, 2]
    for k, kind in enumerate(kinds):
        x = 230 + k * 130
        glyph(g, x, 810, 5.0, kind, VINK, 3.2)
        tp = prog(I.t, I.start + .3 + k * .25, I.start + .7 + k * .25)
        if tp > 0:
            with g.at(x, 950, S(out_back(tp))):
                g.rrect(-46, -46, 92, 92, 14); g.fill(PLATE)
                g.rrect(-46, -46, 92, 92, 14); g.stroke(LILAC, 3)
                g.qmark(0, 24, 64, AMBER)
    mp = clamp((I.t - I.start) / max(1, END(I) - I.start))
    magnifier(g, lerp(230, 750, ease(mp)), 760 + 10 * math.sin(I.t * 3), .75, -.5)
    g.ctx.restore()
    label(g, 300, 1080, 'WHAT LANGUAGE?', first(I, 'language', u), 290, '#FFFFFF', PLATE, 28, 58)
    label(g, 650, 1080, 'A LANGUAGE AT ALL?', I.at('all', .5), 340, GREEN, PLATE, 26, 58)


def mini_icon(g, kind, t):
    if kind == 0:
        weird_plant(g, 0, 60, .42, t)
    elif kind == 1:
        zodiac(g, 0, 0, 70, t, t * .2)
    else:
        tub(g, -70, -20, 140, 60, t, 2, 3)


def s5(g, u, I):          # and the pictures are even stranger
    library_bg(g, I.t)
    g.rrect(90, 1060, 800, 120, 0); g.paint(g.vgrad(1060, 1180, [(0, '#5A3424'), (1, '#2E1A14')]))
    open_book(g, CX, 990, 520, 170, I.t, lambda g: script_lines(g, 20, 40, 220, 4, 51, s=.6, gap=32),
              lambda g: script_lines(g, 20, 40, 220, 4, 52, s=.6, gap=32), .35)
    pp = I.at('pictures', .9)
    for k, (tx, ty) in enumerate(((230, 760), (CX, 700), (750, 760))):
        f = clamp(pp * 1.5 - k * .2)
        if f > 0:
            x = lerp(CX + (k - 1) * 60, tx, ease(f))
            yy = lerp(970, ty, ease(f)) + 8 * math.sin(I.t * 2 + k)
            with g.at(x, yy, S(out_back(f))):
                g.circle(0, 0, 105); g.fill(PARCH[0])
                g.circle(0, 0, 105); g.stroke(GREEN, 5)
                g.ctx.save(); g.circle(0, 0, 100); g.ctx.clip()
                mini_icon(g, k, I.t)
                g.ctx.restore()
    for k in range(8):
        ang = I.t * .8 + k
        g.sparkle(CX + 260 * math.cos(ang), 900 + 60 * math.sin(ang * 1.3), 10, GLOW, .6 * pp)
    g.ctx.restore()
    label(g, CX, 1120, 'EVEN STRANGER', I.at('stranger', .5), 300, GREEN, PLATE, 30, 60)


def s6(g, u, I):          # plants that no botanist can name for certain
    panel_card(g, '#2A1656')
    parchment(g, 420, 620, 420, 500, 14)
    weird_plant(g, 630, 1000, 1.15, I.t)
    script_lines(g, 440, 1080, 380, 1, 61, s=.8)
    man(g, 250, 1150, 330, 1.0, 1, arm=.6, hat=False)
    magnifier(g, 400, 820, .5, -.9)
    qp = first(I, 'botanist', u)
    g.qmark(280, 700, 90, AMBER, .9 * qp)
    g.ctx.restore()
    label(g, 250, 1110, 'BOTANIST', qp, 200, PAPER, PLATE, 26, 54)
    stamp(g, 630, 680, 'NO SURE MATCH', I.at('certain', .5), RED, 330, 34, rot=-.05)


def s7(g, u, I):          # star charts, and wheels of the zodiac
    library_bg(g, I.t)
    parchment(g, 150, 620, 680, 500, 16)
    zp = first(I, 'star', u, .5)
    zodiac(g, 380, 870, 200 * S(.6 + .4 * out_back(zp)), I.t, I.t * .12)
    # a star chart on the right: dots joined by ink lines
    sp = I.at('star', .8) if I.word('star') > I.start + .05 else prog(u, 0, .6)
    pts = [(650, 700), (720, 760), (690, 850), (770, 900), (700, 980), (630, 930)]
    for k, (x, y) in enumerate(pts):
        f = clamp(sp * 1.5 - k * .1)
        if f > 0:
            g.star(x, y, 18 * f, '#D8A030', 1, 5)
            if k:
                px, py = pts[k - 1]
                g.ctx.move_to(px, py); g.ctx.line_to(lerp(px, x, f), lerp(py, y, f)); g.stroke(VINK, 2.5, .7, dash=[6, 6])
    g.sun(720, 1050, 30, I.t, '#F2C04A')
    g.ctx.restore()
    label(g, 700, 650, 'STAR CHARTS', first(I, 'star', u), 250, PLATE, GREEN, 26, 54)
    label(g, 380, 1120, 'ZODIAC WHEELS', I.at('zodiac', .5), 290, GREEN, PLATE, 28, 58)


def s8(g, u, I):          # and tiny figures bathing in green pools, linked by odd pipes
    panel_card(g, '#2A1656')
    parchment(g, 130, 610, 720, 520, 16)
    fp = I.at('pipes', .8)
    pipe(g, [(300, 800), (360, 860), (430, 900), (500, 960)], I.t, max(.3, fp))
    pipe(g, [(620, 960), (680, 900), (720, 840), (720, 790)], I.t, max(.3, fp))
    pipe(g, [(560, 1040), (560, 1080), (840, 1080)], I.t, max(.3, fp))
    tub(g, 170, 740, 210, 80, I.t, 3, 1)
    tub(g, 470, 940, 200, 80, I.t, 2, 2)
    tub(g, 640, 730, 170, 70, I.t, 2, 3)
    g.ctx.restore()
    label(g, 270, 660, 'GREEN POOLS', first(I, 'green', u), 250, GREEN, PLATE, 28, 56)
    label(g, 720, 1130, 'ODD PIPES', I.at('pipes', .5), 220, PAPER, PLATE, 28, 56)


def villa(g, x, y, s):
    with g.at(x, y, S(s)):
        g.rrect(-260, -200, 520, 200, 4); g.fill('#5A4060')
        g.poly([(-280, -200), (0, -270), (280, -200)]); g.fill('#4A3050')
        for r in range(2):
            for c in range(7):
                g.rrect(-230 + c * 68, -170 + r * 80, 34, 50, 16); g.fill('#FFD890', .85)
        g.rrect(-30, -80, 60, 80, 28); g.fill('#2A1A30')
    for cx in (x - 330 * s, x + 330 * s):
        g.smooth([(cx - 26 * s, y), (cx, y - 230 * s), (cx + 26 * s, y)], close=True); g.fill('#1E3A2A')


def s9(g, u, I):          # it's named for Wilfrid Voynich, a dealer who bought it in 1912
    g.rrect(90, 560, 800, 620, 36); g.paint(g.vgrad(560, 1180, [(0, '#3A1C70'), (1, '#8A5A8A')]))
    clip_panel(g)
    g.sun(760, 960, 60, I.t, '#FFB070')
    villa(g, 600, 1080, .75)
    g.rrect(90, 1080, 800, 100, 0); g.fill('#3A2A40')
    man(g, 330, 1170, 360, 1.0, 1, arm=.45)
    closed_book(g, 435, 950, .5, -.2)
    g.ctx.restore()
    label(g, 330, 650, 'WILFRID VOYNICH', first(I, 'wilfrid', u), 320, PLATE, GREEN, 28, 58)
    label(g, 330, 720, 'BOOK DEALER', I.at('dealer', .5), 220, PAPER, PLATE, 26, 52)
    np_ = I.at('nineteen', .5)
    if np_ > 0:
        with g.at(690, 700, S(out_back(np_))):
            g.rrect(-110, -70, 220, 140, 20); g.fill(PLATE, .92)
            g.text(0, 30, '1912', 68, GREEN)
        label(g, 690, 820, 'NEAR ROME', np_, 200, '#FFFFFF', PLATE, 24, 50)


def cipher_wheel(g, x, y, r, t, spin):
    with g.at(x, y):
        g.circle(0, 0, r); g.fill('#E8D8B0'); g.circle(0, 0, r); g.stroke(VINK, 4)
        with g.at(0, 0, 1, rot=spin):
            for k in range(16):
                ang = k * math.tau / 16
                with g.at(math.cos(ang) * r * .82, math.sin(ang) * r * .82, 1, rot=ang + math.pi / 2):
                    glyph(g, 0, 8, r / 110, k % 7, VINK, 2.5)
        g.circle(0, 0, r * .62); g.fill('#C8B080'); g.circle(0, 0, r * .62); g.stroke(VINK, 3)
        with g.at(0, 0, 1, rot=-spin * 1.3):
            for k in range(12):
                ang = k * math.tau / 12
                g.text(math.cos(ang) * r * .45, math.sin(ang) * r * .45 + 8, 'ABCDEFGHIJKL'[k], r * .16, INK)
        g.circle(0, 0, r * .12); g.fill(VINK)


def s10(g, u, I):         # brilliant minds have tried to crack it
    panel_card(g, '#3A2266')
    g.rrect(110, 590, 760, 560, 0); g.paint(g.vgrad(590, 1150, [(0, '#6A4430'), (1, '#4A2E20')]))
    R = random.Random(4)
    for k in range(5):
        x, y, rot = 200 + k * 140, 700 + (k % 2) * 60, R.uniform(-.2, .2)
        with g.at(x, y, 1, rot=rot):
            g.rrect(-80, -100, 160, 200, 6); g.fill(PAPER)
            for j in range(5):
                g.rrect(-60, -76 + j * 30, R.uniform(70, 120), 8, 3); g.fill('#B8AC94')
            cp = prog(I.t, I.start + .5 + k * .3, I.start + .9 + k * .3)
            if cp > 0:
                g.cross(0, 0, 1.2 * ease(cp), RED)
    cipher_wheel(g, CX, 960, 170, I.t, I.t * .6)
    with g.at(760, 1020, 1, rot=-.7):
        g.rrect(-10, -120, 20, 200, 4); g.fill(AMBER)
        g.poly([(-10, 80), (10, 80), (0, 110)]); g.fill('#3A2A2A')
    g.ctx.restore()
    label(g, 300, 1100, 'CRACK IT?', I.at('crack', .5), 220, GREEN, PLATE, 30, 58)


def radio(g, x, y, s, t):
    with g.at(x, y, S(s)):
        g.rrect(-100, -70, 200, 140, 12); g.fill('#5A4A3A')
        g.circle(-50, 0, 34); g.fill('#2A2020'); g.circle(-50, 0, 34); g.stroke('#C8A878', 4)
        for k in range(3):
            g.circle(40, -30 + k * 30, 10); g.fill('#C8A878')
        g.rrect(-10, -110, 6, 40, 2); g.fill('#8A7A6A')
        for k in range(3):
            g.ctx.arc(-7, -110, 20 + k * 16 + 6 * math.sin(t * 4), math.pi * 1.25, math.pi * 1.75); g.stroke(GREEN, 3, .6)


def machine(g, x, y, s, t):
    with g.at(x, y, S(s)):
        g.rrect(-120, -40, 240, 100, 14); g.fill('#3A3A44')
        for r in range(3):
            for c in range(8):
                g.circle(-90 + c * 26 + r * 6, -10 + r * 22, 9); g.fill('#E8E0D0')
        g.rrect(-90, -100, 180, 60, 8); g.fill('#4A4A54')
        for k in range(3):
            g.rrect(-60 + k * 44, -92, 30, 44, 4); g.fill('#E8E0D0')
            g.text(-45 + k * 44, -60, 'QXZ'[int(t * 3 + k) % 3], 24, INK)


def s11(g, u, I):         # even codebreakers from both World Wars failed
    panel_card(g, '#241048')
    g.rrect(110, 590, 380, 560, 0); g.fill('#2E1A50')
    g.ctx.move_to(490, 590); g.ctx.line_to(490, 1150); g.stroke(LILAC, 4, .5)
    man(g, 230, 1150, 300, 1.0, 1, arm=.5, hat=False)
    radio(g, 380, 1000, .8, I.t)
    man(g, 610, 1150, 300, 1.0, 1, arm=.5, hat=False)
    machine(g, 770, 1010, .75, I.t)
    g.ctx.restore()
    label(g, 300, 650, 'WORLD WAR I', prog(u, 0, .4), 240, PAPER, PLATE, 26, 54)
    label(g, 680, 650, 'WORLD WAR II', prog(u, .1, .5), 250, PAPER, PLATE, 26, 54)
    stamp(g, CX, 800, 'FAILED', I.at('failed', .5), RED, 260, 50)


CLAIMS = ((235, 810, 2014, -.07), (CX, 930, 2017, .04), (745, 810, 2019, .08))


def s12(g, u, I):         # every few years, someone announces they've solved it
    library_bg(g, I.t)
    for k, (x, y, yr, rot) in enumerate(CLAIMS):
        p = prog(I.t, I.start + .1 + k * .55, I.start + .55 + k * .55)
        headline(g, x, y, .76, yr, p, 0, rot)
    g.ctx.restore()
    label(g, CX, 640, 'EVERY FEW YEARS', prog(u, 0, .4), 300, '#FFFFFF', PLATE, 28, 56)
    sp = I.at('solved', .6)
    if sp > 0:
        for k in range(10):
            ang = k * math.tau / 10 + I.t
            g.sparkle(CX + 300 * math.cos(ang) * ease(sp), 900 + 200 * math.sin(ang) * ease(sp), 12, AMBER, .8 * (1 - .5 * sp))
    label(g, CX, 1120, 'SOLVED?', sp, 200, AMBER, PLATE, 32, 60)


def s13(g, u, I):         # so far, experts have accepted none
    library_bg(g, I.t)
    for k, (x, y, yr, rot) in enumerate(CLAIMS):
        cp = prog(I.t, I.start + .3 + k * .45, I.start + .8 + k * .45)
        headline(g, x, y, .76, yr, 1.0, cp, rot)
    g.ctx.restore()
    label(g, CX, 640, 'EXPERTS SAY...', first(I, 'experts', u), 260, '#FFFFFF', PLATE, 28, 56)
    stamp(g, CX, 1110, 'NONE ACCEPTED', I.at('none', .5), RED, 360, 40, rot=-.04)


def s14(g, u, I):         # some think it's a clever hoax: pure gibberish
    panel_card(g, '#2A1656')
    # a table of glyph syllables, and a holed card sliding over it (a hoax-making method)
    parchment(g, 150, 640, 420, 360, 12)
    R = random.Random(31)
    for r in range(6):
        for c in range(4):
            x, y = 200 + c * 100, 690 + r * 55
            for j, kind in enumerate(word_glyphs(R, 2, 3)):
                glyph(g, x + j * 15, y, .9, kind)
    gp = (math.sin((I.t - I.start) * 1.4 - 1.5) + 1) / 2
    gx, gy = lerp(170, 360, gp), lerp(650, 760, gp)
    g.rrect(gx, gy, 200, 220, 10); g.fill('#5A6A8A', .85)
    for (hx, hy) in ((20, 20), (110, 80), (40, 150)):
        g.rrect(gx + hx, gy + hy, 70, 40, 6); g.fill(PARCH[0])
        glyph(g, gx + hx + 20, gy + hy + 30, 1.0, int(I.t * 2 + hx) % 7)
    # output: new gibberish words writing out on a page
    parchment(g, 610, 660, 220, 330, 12)
    op = prog(I.t, I.start + .3, END(I))
    script_lines(g, 630, 710, 180, 7, int(I.t * 2) % 3 + 90, s=.8, gap=40, p=max(.1, op))
    g.arrow(575, 820, 605, 820, '#FFFFFF', 5, 16, .7)
    g.ctx.restore()
    label(g, 300, 1080, 'A HOAX?', first(I, 'hoax', u), 200, AMBER, PLATE, 32, 60)
    label(g, 680, 1080, 'GIBBERISH?', I.at('gibberish', .5), 250, '#FFFFFF', PLATE, 30, 60)


def s15(g, u, I):         # others say its words follow patterns found in real languages
    panel_card(g, '#241048')
    base, x0 = 1030, 200
    g.ctx.move_to(170, base); g.ctx.line_to(820, base); g.stroke('#FFFFFF', 4, .7)
    gp = ease(prog(I.t, I.start, I.word('patterns') + .2))
    lp = I.at('languages', .6)
    for k in range(8):
        h = 330 / (k + 1)
        x = x0 + k * 76
        g.rrect(x, base - h * gp, 50, h * gp, 6); g.fill(GREEN, .9)
        if lp > 0:
            hh = 320 / (k + 1) + (6 if k % 2 else -4)
            g.rrect(x - 6, base - hh * ease(lp), 62, hh * ease(lp), 6); g.stroke(AMBER, 4, .9, dash=[10, 6])
        glyph(g, x + 18, base + 40, 1.0, k % 7, '#E8E0F8')
    g.arrow(x0 + 190, 720, x0 + 66, 720, '#E8E0F8', 4, 14, .8 * gp)
    g.text(x0 + 200, 730, 'MOST USED WORD', 26, '#E8E0F8', align='l', a=.85 * gp)
    g.text(x0 + 140, 850, 'HALF AS OFTEN', 22, '#E8E0F8', align='l', a=.7 * gp)
    g.ctx.restore()
    label(g, 330, 650, 'WORD COUNTS', first(I, 'words', u), 240, '#FFFFFF', PLATE, 26, 54)
    label(g, CX, 1110, 'LIKE REAL LANGUAGES', lp, 380, AMBER, PLATE, 28, 58)


def s16(g, u, I):         # today, anyone can flip through it online, free
    library_bg(g, I.t)
    with g.at(CX, 900):
        g.rrect(-300, -220, 600, 380, 24); g.fill('#2A2A3A')
        g.rrect(-280, -200, 560, 340, 10); g.fill('#E8E0F0')
        g.rrect(-340, 160, 680, 34, 12); g.fill('#4A4A5A')
        # pages flipping in the viewer
        n = int((I.t - I.start) * 1.6)
        fl = ((I.t - I.start) * 1.6) % 1
        for side in (-1, 1):
            parchment(g, -250 if side < 0 else 0, -180, 250, 300, 6)
        with g.at(-125, -30):
            if n % 3 == 0:
                weird_plant(g, 0, 70, .45, I.t)
            elif n % 3 == 1:
                zodiac(g, 0, 0, 90, I.t, I.t * .2)
            else:
                tub(g, -90, -20, 180, 70, I.t, 2, n)
        script_lines(g, 20, -150, 210, 6, n + 3, s=.7, gap=40)
        w = 250 * math.cos(fl * math.pi)
        g.rrect(min(0, w), -180, abs(w), 300, 6); g.fill(PARCH[0], .9 * math.sin(fl * math.pi))
        # cursor
        with g.at(180, 40 + 20 * math.sin(I.t * 2)):
            g.poly([(0, 0), (0, 40), (11, 30), (20, 48), (27, 44), (18, 27), (32, 27)]); g.fill('#FFFFFF')
            g.poly([(0, 0), (0, 40), (11, 30), (20, 48), (27, 44), (18, 27), (32, 27)]); g.stroke(INK, 2)
    g.ctx.restore()
    label(g, 300, 650, 'ANYONE', first(I, 'anyone', u), 180, '#FFFFFF', PLATE, 26, 54)
    label(g, 650, 650, 'FREE ONLINE', I.at('free', .5), 250, GREEN, PLATE, 30, 58)


def s17(g, u, I):         # so what is it: lost language, secret code, or an old prank?
    panel_card(g, '#241048')
    cards = [(250, 840, 'LOST LANGUAGE', 'lost'), (490, 840, 'SECRET CODE', 'secret'), (730, 840, 'OLD PRANK', 'old')]
    for k, (x, y, name, stem) in enumerate(cards):
        p = first(I, stem, u)
        if p < 1:
            g.rrect(x - 110, y - 160, 220, 320, 24); g.stroke(LILAC, 3, .35, dash=[12, 10])
        if p > 0:
            with g.at(x, y, S(out_back(p))):
                g.rrect(-110, -160, 220, 320, 24); g.paint(g.vgrad(-160, 160, [(0, PARCH[0]), (1, PARCH[1])]))
                g.rrect(-110, -160, 220, 320, 24); g.stroke(LILAC, 4, .8)
                if k == 0:
                    for j, kind in enumerate((3, 1, 2)):
                        glyph(g, -40 + j * 40, -20, 2.6, kind)
                elif k == 1:
                    g.rrect(-50, -40, 100, 80, 12); g.fill('#D8A030')
                    g.ctx.arc(0, -40, 34, math.pi, 0); g.stroke('#8A6A3A', 12)
                    g.circle(0, -4, 10); g.fill(VINK); g.rrect(-4, -4, 8, 24, 3); g.fill(VINK)
                else:
                    with g.at(0, -10, 1, rot=.5 + .1 * math.sin(I.t * 3)):
                        g.smooth([(0, -90), (24, -40), (14, 40), (0, 60), (-14, 40), (-24, -40)], close=True); g.fill('#F4F0F8')
                        g.ctx.move_to(0, -80); g.ctx.line_to(0, 80); g.stroke(VINK, 3)
                    g.sparkle(40, -70, 14, AMBER)
                    g.sparkle(-40, 50, 10, AMBER)
                g.pill(0, 118, 200, 50, PLATE, name, '#FFFFFF', 22)
    g.ctx.restore()
    hoot(g, 760, 1150, 96, I.t, 'think', look=(-.6, -.3))
    label(g, 330, 1090, 'YOUR GUESS?', first(I, 'what', u), 260, GREEN, PLATE, 30, 62)


SHOTS = {i: f for i, f in enumerate([s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17])}
