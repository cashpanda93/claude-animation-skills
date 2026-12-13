"""Drawing helpers on top of pycairo for 1080x1920 reels.

Everything is drawn as vectors (gradients, soft glows, rounded shapes), so there is no stick-figure look and
no browser is needed. Scenes get a `G` object: g.ctx is the raw cairo context, the rest are helpers.
"""
import math
import random
from contextlib import contextmanager

import cairo

W, H = 1080, 1920
SAFE_BOTTOM = int(H * .8)      # nothing important below y=1536 (Facebook UI)
SAFE_RIGHT = 955               # right-hand button column starts here
ZONES = {'head': (250, 500), 'vis': (520, 1180), 'cap': (1210, 1410)}


# ------------------------------------------------------------------ maths
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, a, b):
    """0..1 progress of t through [a, b]."""
    return clamp((t - a) / (b - a)) if b > a else float(t >= a)


def ease(x):          # smooth in-out
    x = clamp(x); return x * x * (3 - 2 * x)


def ease_out(x):      # cubic out
    x = clamp(x); return 1 - (1 - x) ** 3


def ease_in(x):
    x = clamp(x); return x ** 3


def out_back(x, s=1.70158):
    x = clamp(x); x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def lerp(a, b, x):
    return a + (b - a) * x


def wobble(t, f=1.0, a=1.0, ph=0.0):
    return math.sin((t * f + ph) * math.tau) * a


def rgb(c, a=1.0):
    if isinstance(c, (tuple, list)):
        return (*c[:3], c[3] if len(c) > 3 else a)
    c = c.lstrip('#')
    return (int(c[0:2], 16) / 255, int(c[2:4], 16) / 255, int(c[4:6], 16) / 255, a)


def mix(c1, c2, x):
    a, b = rgb(c1), rgb(c2)
    return tuple(lerp(a[i], b[i], x) for i in range(4))


def shade(c, k):
    """k>0 lighter toward white, k<0 darker toward black."""
    return mix(c, '#FFFFFF' if k > 0 else '#000000', abs(k))


# ------------------------------------------------------------------ the drawing object
class G:
    def __init__(self, ctx, page, t=0.0):
        self.ctx = ctx
        self.page = page
        self.pal = page['palette']
        self.t = t
        self.fonts = page.get('fonts', {})

    # ---- colour shortcuts
    def c(self, name, a=1.0):
        v = self.pal.get(name, name)
        if isinstance(v, list):
            v = v[0]
        return rgb(v, a)

    def set(self, col, a=None):
        r = rgb(col) if not isinstance(col, str) or col.startswith('#') else self.c(col)
        self.ctx.set_source_rgba(r[0], r[1], r[2], r[3] if a is None else r[3] * a)

    # ---- transforms
    @contextmanager
    def at(self, x=0, y=0, s=1.0, rot=0.0, alpha=1.0, sx=None, sy=None):
        cx = self.ctx
        cx.save()
        grouped = alpha < .999
        if grouped:
            cx.push_group()
        cx.translate(x, y)
        if rot:
            cx.rotate(rot)
        cx.scale(sx if sx is not None else s, sy if sy is not None else s)
        try:
            yield self
        finally:
            if grouped:
                cx.identity_matrix()
                cx.pop_group_to_source()
                cx.paint_with_alpha(clamp(alpha))
            cx.restore()

    @contextmanager
    def clip_rect(self, x, y, w, h, r=0):
        self.ctx.save()
        self.rrect(x, y, w, h, r)
        self.ctx.clip()
        try:
            yield self
        finally:
            self.ctx.restore()

    # ---- paths
    def rrect(self, x, y, w, h, r):
        cx = self.ctx
        r = min(r, w / 2, h / 2)
        cx.new_sub_path()
        cx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
        cx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        cx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
        cx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
        cx.close_path()

    def circle(self, x, y, r):
        self.ctx.new_sub_path(); self.ctx.arc(x, y, max(r, .01), 0, math.tau)

    def ellipse(self, x, y, rx, ry):
        cx = self.ctx
        cx.save(); cx.translate(x, y); cx.scale(max(rx, .01), max(ry, .01))
        cx.new_sub_path(); cx.arc(0, 0, 1, 0, math.tau); cx.restore()

    def poly(self, pts, close=True):
        cx = self.ctx
        cx.move_to(*pts[0])
        for p in pts[1:]:
            cx.line_to(*p)
        if close:
            cx.close_path()

    def smooth(self, pts, close=False):
        """Catmull-Rom through points."""
        cx = self.ctx
        n = len(pts)
        P = pts + pts[:2] if close else [pts[0]] + pts + [pts[-1]]
        cx.move_to(*(P[1] if not close else pts[0]))
        rng = range(n) if close else range(1, n)
        for i in rng:
            p0, p1, p2, p3 = (P[i - 1], P[i], P[i + 1], P[i + 2]) if not close else (pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n])
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            cx.curve_to(*c1, *c2, *p2)
        if close:
            cx.close_path()

    # ---- painting
    def fill(self, col, a=None, keep=False):
        self.set(col, a)
        (self.ctx.fill_preserve if keep else self.ctx.fill)()

    def stroke(self, col, w=4, a=None, cap=cairo.LINE_CAP_ROUND, keep=False, dash=None):
        cx = self.ctx
        self.set(col, a)
        cx.set_line_width(w); cx.set_line_cap(cap); cx.set_line_join(cairo.LINE_JOIN_ROUND)
        cx.set_dash(dash or [])
        (cx.stroke_preserve if keep else cx.stroke)()
        cx.set_dash([])

    def vgrad(self, y0, y1, stops):
        g = cairo.LinearGradient(0, y0, 0, y1)
        for o, col in stops:
            g.add_color_stop_rgba(o, *rgb(col) if isinstance(col, str) else col)
        return g

    def lgrad(self, x0, y0, x1, y1, stops):
        g = cairo.LinearGradient(x0, y0, x1, y1)
        for o, col in stops:
            g.add_color_stop_rgba(o, *(rgb(col) if isinstance(col, str) else col))
        return g

    def rgrad(self, x, y, r, stops, r0=0):
        g = cairo.RadialGradient(x, y, r0, x, y, r)
        for o, col in stops:
            g.add_color_stop_rgba(o, *(rgb(col) if isinstance(col, str) else col))
        return g

    def paint(self, src, keep=False):
        self.ctx.set_source(src)
        (self.ctx.fill_preserve if keep else self.ctx.fill)()

    def glow(self, x, y, r, col, a=.6):
        c = rgb(col) if isinstance(col, str) else col
        self.ctx.set_source(self.rgrad(x, y, r, [(0, (*c[:3], a)), (.35, (*c[:3], a * .45)), (1, (*c[:3], 0))]))
        self.circle(x, y, r); self.ctx.fill()

    def shadow(self, x, y, rx, ry, a=.35):
        cx = self.ctx
        cx.save(); cx.translate(x, y); cx.scale(rx, ry)
        cx.set_source(self.rgrad(0, 0, 1, [(0, (0, 0, 0, a)), (1, (0, 0, 0, 0))]))
        cx.arc(0, 0, 1, 0, math.tau); cx.fill(); cx.restore()

    def blob(self, x, y, r, col, grad=True, outline=None, ow=6):
        """A rounded, softly shaded disc: the basic 'illustrated' fill."""
        self.circle(x, y, r)
        if grad:
            self.paint(self.rgrad(x - r * .35, y - r * .4, r * 1.5, [(0, shade(col, .35)), (.55, rgb(col)), (1, shade(col, -.25))]), keep=True)
        else:
            self.fill(col, keep=True)
        if outline:
            self.stroke(outline, ow)
        else:
            self.ctx.new_path()

    # ---- text
    def font(self, size, which='head', italic=False):
        fam = self.fonts.get(which, 'Poppins')
        weight = cairo.FONT_WEIGHT_BOLD if which in ('head', 'cap') or fam == 'Poppins' else cairo.FONT_WEIGHT_NORMAL
        self.ctx.select_font_face(fam, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL, weight)
        self.ctx.set_font_size(size)

    def tw(self, s, size, which='head'):
        self.font(size, which)
        return self.ctx.text_extents(s).x_advance

    def text(self, x, y, s, size, col='ink', which='head', align='c', a=1.0, outline=None, ow=0, accent=None, shadow=0):
        """Draw text (baseline y). '*word*' segments use the accent colour. Returns width."""
        parts, on = [], False
        for chunk in s.split('*'):
            if chunk:
                parts.append((chunk, on))
            on = not on
        self.font(size, which)
        cx = self.ctx
        widths = [cx.text_extents(p).x_advance for p, _ in parts]
        tot = sum(widths)
        x0 = x - (tot / 2 if align == 'c' else tot if align == 'r' else 0)
        acc = accent or 'accent'
        for pass_ in ('shadow', 'outline', 'fill'):
            xx = x0
            for (p, hi), w in zip(parts, widths):
                cx.move_to(xx, y + (shadow if pass_ == 'shadow' else 0))
                cx.text_path(p)
                if pass_ == 'shadow':
                    if shadow:
                        self.set('#000000', .35 * a); cx.fill()
                    else:
                        cx.new_path()
                elif pass_ == 'outline':
                    if outline:
                        self.stroke(outline, ow, a=a)
                    else:
                        cx.new_path()
                else:
                    self.set(acc if hi else col, a); cx.fill()
                xx += w
        return tot

    def wrap(self, s, size, maxw, which='head'):
        words, lines, cur = s.split(), [], ''
        for w in words:
            test = (cur + ' ' + w).strip()
            if self.tw(test.replace('*', ''), size, which) > maxw and cur:
                lines.append(cur); cur = w
            else:
                cur = test
        if cur:
            lines.append(cur)
        # keep accent markers balanced per line
        out, open_ = [], False
        for ln in lines:
            if open_:
                ln = '*' + ln
            n = ln.count('*')
            if n % 2:
                ln += '*'; open_ = True
            else:
                open_ = False
            out.append(ln)
        return out

    def pill(self, x, y, w, h, col, text=None, tcol='#FFFFFF', size=None, a=1.0, glow=None):
        if glow:
            self.glow(x, y, w * .7, glow, .35 * a)
        self.rrect(x - w / 2, y - h / 2, w, h, h / 2)
        self.paint(self.lgrad(0, y - h / 2, 0, y + h / 2, [(0, shade(col, .18)), (1, shade(col, -.12))]))
        if text:
            self.text(x, y + (size or h * .42) * .36, text, size or h * .42, tcol, a=a)

    def counter(self, x, y, v0, v1, p, fmt='{:.0f}', size=150, col='accent', **kw):
        v = lerp(v0, v1, ease_out(p))
        return self.text(x, y, fmt.format(v), size, col, **kw)

    # ---- small icons (all centred on x, y)
    def arrow(self, x0, y0, x1, y1, col, w=10, head=30, a=1.0):
        cx = self.ctx
        ang = math.atan2(y1 - y0, x1 - x0)
        cx.move_to(x0, y0); cx.line_to(x1 - math.cos(ang) * head * .6, y1 - math.sin(ang) * head * .6)
        self.stroke(col, w, a)
        self.poly([(x1, y1), (x1 - math.cos(ang - .45) * head, y1 - math.sin(ang - .45) * head),
                   (x1 - math.cos(ang + .45) * head, y1 - math.sin(ang + .45) * head)])
        self.fill(col, a)

    def droplet(self, x, y, r, col='#5CC8FF', a=1.0):
        cx = self.ctx
        cx.move_to(x, y - r * 1.6)
        cx.curve_to(x + r * .4, y - r * .9, x + r, y - r * .3, x + r, y + r * .15)
        cx.arc(x, y + r * .15, r, 0, math.pi)
        cx.curve_to(x - r, y - r * .3, x - r * .4, y - r * .9, x, y - r * 1.6)
        self.paint(self.rgrad(x - r * .3, y - r * .2, r * 1.6, [(0, (1, 1, 1, a)), (.3, rgb(col, a)), (1, shade(col, -.3)[:3] + (a,))]))

    def star(self, x, y, r, col, a=1.0, n=5, inner=.45, rot=0):
        pts = []
        for i in range(n * 2):
            rr = r if i % 2 == 0 else r * inner
            ang = rot - math.pi / 2 + i * math.pi / n
            pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
        self.poly(pts); self.fill(col, a)

    def sparkle(self, x, y, r, col='#FFFFFF', a=1.0):
        self.glow(x, y, r * 1.6, col, .5 * a)
        self.star(x, y, r, col, a, n=4, inner=.22)

    def cloud(self, x, y, s, col='#FFFFFF', a=1.0):
        for dx, dy, r in ((-60, 10, 50), (-10, -20, 65), (50, 5, 52), (0, 25, 55)):
            self.circle(x + dx * s, y + dy * s, r * s)
        self.fill(col, a)

    def sun(self, x, y, r, t=0.0, col='#FFD24A'):
        self.glow(x, y, r * 2.6, col, .45)
        cx = self.ctx
        for i in range(12):
            ang = i * math.tau / 12 + t * .4
            cx.move_to(x + math.cos(ang) * r * 1.25, y + math.sin(ang) * r * 1.25)
            cx.line_to(x + math.cos(ang) * r * 1.6, y + math.sin(ang) * r * 1.6)
        self.stroke(col, r * .14)
        self.blob(x, y, r, col)

    def moon(self, x, y, r, col='#F4F1DE', bg=None):
        self.glow(x, y, r * 2.4, col, .3)
        cx = self.ctx
        cx.push_group()
        self.blob(x, y, r, col)
        cx.set_operator(cairo.OPERATOR_DEST_OUT)
        self.circle(x + r * .45, y - r * .25, r * .85); cx.set_source_rgba(0, 0, 0, 1); cx.fill()
        cx.set_operator(cairo.OPERATOR_OVER)
        cx.pop_group_to_source(); cx.paint()

    def flame(self, x, y, s, t, a=1.0):
        """Flickering flame, base at (x, y)."""
        cx = self.ctx
        for k, (col, sc) in enumerate((('#FF4D1A', 1.0), ('#FF9A1F', .72), ('#FFE066', .42))):
            f = 1 + .08 * math.sin(t * 13 + k * 2) + .05 * math.sin(t * 21 + k)
            hgt = 120 * s * sc * f
            wid = 52 * s * sc
            sway = 10 * s * sc * math.sin(t * 7 + k)
            cx.move_to(x - wid, y)
            cx.curve_to(x - wid * 1.1, y - hgt * .5, x - wid * .2 + sway, y - hgt * .7, x + sway * 1.6, y - hgt)
            cx.curve_to(x + wid * .3 + sway, y - hgt * .6, x + wid * 1.15, y - hgt * .45, x + wid, y)
            cx.curve_to(x + wid * .6, y + wid * .45, x - wid * .6, y + wid * .45, x - wid, y)
            self.fill(col, a * (.95 if k == 0 else 1))
        self.glow(x, y - 40 * s, 170 * s, '#FF7A1A', .35 * a)

    def smoke(self, x, y, t, s=1.0, col='#BBBBBB', a=.5, n=6, seed=1):
        R = random.Random(seed)
        for i in range(n):
            ph = (t * .35 + i / n) % 1
            px = x + R.uniform(-30, 30) * s + math.sin(ph * 5 + i) * 25 * s
            py = y - ph * 320 * s
            self.glow(px, py, (40 + ph * 110) * s, col, a * math.sin(ph * math.pi) * .8)

    def check(self, x, y, s, col):
        self.poly([(x - 30 * s, y), (x - 8 * s, y + 24 * s), (x + 34 * s, y - 26 * s)], close=False)
        self.stroke(col, 14 * s)

    def cross(self, x, y, s, col):
        cx = self.ctx
        cx.move_to(x - 28 * s, y - 28 * s); cx.line_to(x + 28 * s, y + 28 * s)
        cx.move_to(x + 28 * s, y - 28 * s); cx.line_to(x - 28 * s, y + 28 * s)
        self.stroke(col, 14 * s)

    def qmark(self, x, y, size, col, a=1.0):
        self.text(x, y + size * .35, '?', size, col, a=a)

    def card(self, x, y, w, h, col='#FFFFFF', r=36, a=1.0, border=None):
        self.shadow(x + w / 2, y + h + 6, w * .48, 26, .3 * a)
        self.rrect(x, y, w, h, r)
        self.paint(self.lgrad(0, y, 0, y + h, [(0, rgb(col, a)), (1, shade(col, -.06)[:3] + (a,))]), keep=bool(border))
        if border:
            self.stroke(border, 6, a)

    def person(self, x, y, h, col, skin='#F2C9A0', t=0.0, pose='stand', hair='#3B2A20', a=1.0):
        """A rounded, flat-illustration person (not a stick figure). (x, y) = feet centre, h = height."""
        s = h / 600
        with self.at(x, y, s, alpha=a):
            if pose == 'lie':
                with self.at(0, 0, 1, rot=-math.pi / 2):
                    self._person_body(col, skin, hair, t)
            else:
                self._person_body(col, skin, hair, t, float_=pose == 'float')

    def _person_body(self, col, skin, hair, t, float_=False):
        sway = math.sin(t * 2) * (6 if float_ else 0)
        self.shadow(0, 0, 110, 18, 0 if float_ else .25)
        # legs
        for side in (-1, 1):
            self.rrect(side * 38 - 26, -270, 52, 270, 26); self.fill(shade(col, -.35))
        # torso
        self.rrect(-95, -470 + sway, 190, 240, 70)
        self.paint(self.lgrad(-95, 0, 95, 0, [(0, shade(col, .1)), (1, shade(col, -.15))]))
        # arms
        for side in (-1, 1):
            ang = side * (.18 + (.5 + .2 * math.sin(t * 2 + side) if float_ else 0))
            with self.at(side * 92, -440 + sway, 1, rot=ang):
                self.rrect(-22, 0, 44, 200, 22); self.fill(shade(col, -.05))
                self.circle(0, 205, 26); self.fill(skin)
        # head
        self.rrect(-22, -500 + sway, 44, 50, 10); self.fill(skin)
        self.blob(0, -560 + sway, 72, skin)
        self.ctx.arc(0, -572 + sway, 74, math.pi * 1.05, math.pi * 1.95)
        self.ctx.close_path(); self.fill(hair)
        for side in (-1, 1):
            self.circle(side * 24, -555 + sway, 7); self.fill('#2A2A2A')
        self.ctx.arc(0, -535 + sway, 20, .2 * math.pi, .8 * math.pi); self.stroke('#2A2A2A', 5)


def particles(seed, n, w=W, h=H):
    R = random.Random(seed)
    return [(R.uniform(0, w), R.uniform(0, h), R.uniform(.3, 1), R.uniform(0, 1)) for _ in range(n)]
