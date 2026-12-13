"""Frame composition shared by every studio page.

Layers, back to front:
  background (per page style) -> visual shot (scene) with transitions and slow camera drift ->
  brand tag + headline (y 250-500) -> word-by-word captions (y 1210-1410) -> end card (CTA) -> loop to poster.
Nothing is placed below y 1536 (Facebook UI) or right of x 955 (button column).
"""
import math
import re

import cairo

import mascots
from core.gfx import G, W, H, ease, ease_out, out_back, prog, clamp, lerp, particles, rgb, shade, wobble

CX = 490                 # horizontal centre of the usable area (0..955 minus margins)
VIS = (520, 1180)
TR = .38                 # shot transition length (s)


def norm(w):
    return re.sub(r'[^a-z0-9%$]', '', w.lower())


class Info:
    """What a shot draw function gets besides g: timing helpers for syncing to the voice."""

    def __init__(self, spec, k, t, start):
        self.spec, self.k, self.t, self.start = spec, k, t, start
        self.u = t - start
        st = spec['starts']
        self.line = max(i for i in range(len(st)) if st[i] - .15 <= t) if t >= st[0] - .15 else 0
        self.lt = t - st[self.line]

    def word(self, stem, line=None, default=None):
        """Absolute time of the first word starting with stem in line (default: this shot's first line)."""
        li = self.k if line is None else line
        for w in self.spec['words']:
            if w['l'] == li and norm(w['w']).startswith(stem.lower()):
                return w['s']
        return self.spec['starts'][li] if default is None else default

    def since(self, stem, line=None):
        return self.t - self.word(stem, line)

    def at(self, stem, dur=.45, line=None):
        """0..1 ease-out progress starting at that word."""
        return ease_out(prog(self.t, self.word(stem, line), self.word(stem, line) + dur))

    def line_t(self, li):
        return self.t - self.spec['starts'][li]


class Look:
    def __init__(self, page, spec, scene):
        self.page, self.spec, self.scene = page, spec, scene
        self.shots = sorted(scene.SHOTS.items())
        self.starts = spec['starts']
        self.mascot = page.get('mascot', {}).get('kind')
        self.parts = particles(page.get('seed', 5), 70)
        self.cta = spec['cta']
        # shot start times: a shot appears a little before its line
        self.shot_t = [(max(0, self.starts[k] - .15) if k else 0.0, k, fn) for k, fn in self.shots]
        self.transitions = [s for s, _, _ in self.shot_t[1:]]
        self.chunks = self._chunks(spec['words'])

    # ------------------------------------------------------------ captions
    def _chunks(self, words):
        """Group words into 1-3 word caption chunks that never cross a line boundary."""
        out, cur = [], []
        for w in words:
            if cur and (cur[-1]['l'] != w['l'] or len(cur) == 3 or sum(len(x['w']) for x in cur) + len(w['w']) > 16
                        or cur[-1]['w'][-1:] in '.,?!:;'):
                out.append(cur); cur = []
            cur.append(w)
        if cur:
            out.append(cur)
        return out

    def captions(self, g, t):
        cur = None
        for ch in self.chunks:
            if ch[0]['s'] - .02 <= t <= ch[-1]['e'] + .25:
                cur = ch
        if not cur:
            return
        size = 82
        toks = [w['w'] for w in cur]
        g.font(size, 'cap')
        ws = [g.ctx.text_extents(x).x_advance for x in toks]
        space = size * .28
        tot = sum(ws) + space * (len(ws) - 1)
        while tot > 840 and size > 56:
            size -= 4; g.font(size, 'cap'); ws = [g.ctx.text_extents(x).x_advance for x in toks]; space = size * .28
            tot = sum(ws) + space * (len(ws) - 1)
        y = 1330
        pop = out_back(prog(t, cur[0]['s'] - .02, cur[0]['s'] + .16))
        with g.at(CX, y - size * .3, lerp(.86, 1, pop)):
            g.rrect(-tot / 2 - 34, -size * .78, tot + 68, size * 1.5, size * .45)
            g.fill(g.pal.get('plate', '#000000'), .62)
            x = -tot / 2
            for w, wd in zip(cur, ws):
                active = w['s'] - .02 <= t
                now = w['s'] - .02 <= t <= w['e'] + .05
                col = g.pal.get('cap_active', g.pal['accent']) if now else '#FFFFFF'
                a = 1.0 if active else .45
                g.font(size, 'cap')
                g.ctx.move_to(x, size * .3)
                g.ctx.text_path(w['w'])
                g.set(col, a); g.ctx.fill()
                x += wd + space

    # ------------------------------------------------------------ headline
    def headline(self, g, t):
        heads = self.spec['heads']
        st = self.starts
        li = 0
        for i in range(len(heads)):
            if st[i] - .15 <= t:
                li = i
        h = heads[li]
        if not h:
            return
        first = li
        while first > 0 and heads[first - 1] == h:
            first -= 1
        t0 = 0 if first == 0 else st[first] - .15
        p = 1.0 if first == 0 else prog(t, t0, t0 + .4)
        size = 112 if len(h.replace('*', '')) <= 16 else 98
        lines = g.wrap(h, size, 860)
        if len(lines) > 2:
            size = 88; lines = g.wrap(h, size, 880)
        ink = g.pal.get('head_ink', g.pal.get('ink', '#FFFFFF'))
        y0 = 395 - (len(lines) - 1) * size * .55
        with g.at(CX, y0, lerp(.82, 1, out_back(p)), alpha=clamp(p * 1.6)):
            for i, ln in enumerate(lines):
                g.text(0, i * size * 1.08, ln, size, ink, outline=g.pal.get('outline'), ow=10, shadow=6 if g.pal.get('shadow', True) else 0)

    def brand(self, g, t, a=1.0):
        name = self.page['name'].upper()
        g.font(32, 'head')
        w = g.ctx.text_extents(name).x_advance
        g.rrect(CX - w / 2 - 22, 196 - 24, w + 44, 46, 23)
        g.fill(g.pal.get('plate', '#000000'), .35 * a)
        g.text(CX, 196 + 11, name, 32, g.pal['accent'], a=a)

    # ------------------------------------------------------------ backgrounds
    def background(self, g, t):
        style = self.page.get('background', 'plain')
        cx = g.ctx
        bg = self.page['palette']['bg']
        cx.rectangle(0, 0, W, H)
        g.paint(g.vgrad(0, H, [(0, bg[0]), (1, bg[1])]))
        if style == 'sparks':
            g.glow(CX + 160 * math.sin(t * .2), 760, 760, '#3DA0FF', .35)
            g.glow(200, 1500, 600, '#FFD700', .08)
            for (px, py, z, ph) in self.parts:
                y = (py - t * 40 * z) % H
                a = .25 + .5 * (.5 + .5 * math.sin(t * 2 + ph * 9))
                g.sparkle(px, y, 5 + 7 * z, '#FFE680', a * z)
        elif style == 'fog':
            for i in range(6):
                fx = (i * 260 + t * 22 * (1 + i % 3)) % (W + 600) - 300
                g.glow(fx, 650 + i * 170, 420, '#7A4BD0', .16)
            for (px, py, z, ph) in self.parts[:40]:
                x = px + 30 * math.sin(t * .7 + ph * 6)
                y = py + 40 * math.sin(t * .5 + ph * 4)
                a = clamp(.5 + .5 * math.sin(t * 1.8 + ph * 11))
                g.glow(x, y, 16 * z + 6, '#39FF88', .55 * a * z)
                g.circle(x, y, 3 * z + 1); g.fill('#B6FFD6', a)
            cx.rectangle(0, 0, W, H)
            g.paint(g.rgrad(CX, 860, 1250, [(0, (0, 0, 0, 0)), (.6, (0, 0, 0, 0)), (1, (0, 0, 0, .65))]))
        elif style == 'sky':
            g.sun(150, 230, 70, t)
            for i, (px, py, z, ph) in enumerate(self.parts[:7]):
                x = (px + t * 18 * z) % (W + 400) - 200
                g.cloud(x, 560 + i * 170 + 40 * math.sin(ph * 6), .7 + .6 * z, '#FFFFFF', .55)
            g.ctx.rectangle(0, 1470, W, H - 1470)
            g.paint(g.vgrad(1470, H, [(0, '#8EE6B5'), (1, '#5DC98F')]))
        elif style == 'kitchen':
            g.glow(CX, 820, 820, '#FFB25E', .35)
            for i in range(0, W + 120, 120):
                for j in range(0, H + 120, 120):
                    if (i // 120 + j // 120) % 2 == 0:
                        g.circle(i + 30 * math.sin(t * .2), j, 9); g.fill('#E6392B', .06)
            g.ctx.rectangle(0, 1470, W, H - 1470)
            g.paint(g.vgrad(1470, H, [(0, '#C9783A'), (1, '#8A4B22')]))
        elif style == 'pulse':
            g.glow(CX + 120 * math.sin(t * .25), 820, 760, '#2EF2D0', .16)
            for i in range(0, W + 90, 90):
                cx.move_to(i, 0); cx.line_to(i, H)
            for j in range(0, H + 90, 90):
                cx.move_to(0, j); cx.line_to(W, j)
            g.stroke('#2EF2D0', 1.5, .07)
            y0 = 1430
            for k in range(2):
                ph = (t * .35 + k * .5) % 1
                x0 = -200 + ph * (W + 400)
                pts = []
                for xx in range(0, W + 20, 20):
                    d = (xx - x0) / 40.0
                    bump = 90 * math.exp(-d * d) * math.sin(d * 3)
                    pts.append((xx, y0 - 260 * k + bump))
                g.poly(pts, close=False); g.stroke('#2EF2D0', 3, .18)
            for (px, py, z, ph) in self.parts[:30]:
                y = (py - t * 25 * z) % H
                g.circle(px, y, 2 + 3 * z); g.fill('#2EF2D0', .25 * z)
        elif style == 'atlas':
            cx.rectangle(0, 0, W, H)
            g.paint(g.vgrad(0, H, [(0, '#0E3E63'), (1, '#071F33')]))
            for lon in range(0, W + 1, 120):
                xx = (lon + t * 6) % (W + 120)
                cx.move_to(xx, 0); cx.line_to(xx, H)
            for lat in range(0, H + 1, 140):
                cx.move_to(0, lat); cx.line_to(W, lat)
            g.stroke('#5CC8FF', 1.5, .1)
            for i, (px, py, z, ph) in enumerate(self.parts[:16]):
                x = (px + t * 24 * z) % (W + 300) - 150
                g.ellipse(x, 260 + i * 95, 46 + 30 * z, 20 + 14 * z); g.fill('#E8D7A8', .14 * z)
            g.ctx.rectangle(0, 1440, W, H - 1440)
            g.paint(g.vgrad(1440, H, [(0, rgb('#0E3E63', 0)), (1, rgb('#071F33', .8))]))
            for (px, py, z, ph) in self.parts[16:40]:
                y = (py - t * 30 * z) % H
                g.circle(px, y, 2 + 2 * z); g.fill('#E8D7A8', .25 * z)
        elif style == 'cage':
            g.glow(CX + 100 * math.sin(t * .2), 700, 820, '#E10600', .22)
            step = 70
            off = (t * 10) % step
            for i in range(-3, 20):
                x0 = i * step - off
                cx.move_to(x0, 0); cx.line_to(x0 + 900, H)
                cx.move_to(x0 + 900, 0); cx.line_to(x0, H)
            g.stroke('#5A1010', 2, .14)
            g.ctx.rectangle(0, 1440, W, H - 1440)
            g.paint(g.vgrad(1440, H, [(0, rgb('#1A0000', 0)), (1, rgb('#000000', .85))]))
            for (px, py, z, ph) in self.parts[:30]:
                y = (py - t * 35 * z) % H
                g.circle(px, y, 2 + 3 * z); g.fill('#E10600', .22 * z)
        elif style == 'circuit':
            g.glow(CX + 140 * math.sin(t * .2), 780, 780, '#3DE8FF', .14)
            g.glow(220, 1450, 520, '#FF8A1F', .08)
            for k, (px, py, z, ph) in enumerate(self.parts[:24]):
                x = round(px / 60) * 60; y = round(py / 60) * 60
                L = 120 + 180 * z
                cx.move_to(x, y); cx.line_to(x + (L if k % 2 else 0), y + (0 if k % 2 else L))
                cx.line_to(x + (L if k % 2 else 60), y + (60 if k % 2 else L))
                g.stroke('#8FA6BF', 2.5, .12)
                g.circle(x, y, 6); g.fill('#8FA6BF', .18)
                f = (t * .5 + ph) % 1
                g.circle(x + (L * f if k % 2 else 0), y + (0 if k % 2 else L * f), 4); g.fill('#3DE8FF', .5 * z)
        else:
            g.glow(CX, 800, 800, '#FFFFFF', .1)

    # ------------------------------------------------------------ shots
    def shot_at(self, t):
        cur = 0
        for i, (s, k, fn) in enumerate(self.shot_t):
            if s <= t:
                cur = i
        return cur

    def draw_shot(self, g, i, t, alpha=1.0, scale=1.0):
        s0, k, fn = self.shot_t[i]
        nxt = self.shot_t[i + 1][0] if i + 1 < len(self.shot_t) else self.cta['start']
        u = t - s0
        drift = lerp(1.0, 1.035, ease(prog(t, s0, nxt + TR)))
        info = Info(self.spec, k, t, s0)
        with g.at(CX, 850, scale * drift, alpha=alpha):
            with g.at(-CX, -850):
                fn(g, u, info)

    def stage(self, g, t):
        i = self.shot_at(t)
        s0 = self.shot_t[i][0]
        if i > 0 and t < s0 + TR:
            p = ease(prog(t, s0, s0 + TR))
            self.draw_shot(g, i - 1, t, alpha=1 - p, scale=lerp(1, 1.08, p))
            self.draw_shot(g, i, t, alpha=p, scale=lerp(.92, 1, p))
        else:
            self.draw_shot(g, i, t)

    # ------------------------------------------------------------ end card
    def endcard(self, g, t, a):
        c = self.cta
        u = t - c['start']
        mascots.draw(g, self.mascot, CX, 830, 420 * lerp(.6, 1, out_back(prog(u, 0, .5))), t, 'wave', alpha=a)
        title = self.page.get('end_title', 'NEW REEL TOMORROW')
        pt = prog(t, c.get('tomorrow', c['start'] + 3) - .1, c.get('tomorrow', c['start'] + 3) + .35)
        with g.at(CX, 1150, lerp(.7, 1, out_back(pt)), alpha=pt * a):
            g.text(0, 0, title, 66, g.pal['accent'], outline=g.pal.get('plate', '#000000'), ow=10)
            nxt = self.spec.get('next')
            if nxt:
                g.text(0, 62, 'Next: ' + nxt, 42, g.pal.get('head_ink', g.pal.get('ink', '#FFFFFF')), which='body', outline=g.pal.get('plate'), ow=6)
        labels = [('like', 'LIKE', 250, 330), ('follow', 'FOLLOW', 730, 330), ('share', 'SHARE', 250, 460), ('comment', 'COMMENT', 730, 460)]
        for key, lab, x, y in labels:
            p = prog(t, c[key] - .05, c[key] + .3)
            if p <= 0:
                continue
            with g.at(x, y, out_back(p), alpha=a):
                g.pill(0, 0, 400, 96, g.pal['accent'], lab, g.pal.get('accent_ink', '#1B1B1B'), 46, glow=g.pal['accent'])

    # ------------------------------------------------------------ the frame
    def frame(self, ctx, t, poster=False):
        g = G(ctx, self.page, t)
        c = self.cta
        self.background(g, t)
        if t < c['start'] + .35 or poster:
            p = 1 - prog(t, c['start'], c['start'] + .35) if not poster else 1
            if p < 1:
                with g.at(0, 0, 1, alpha=p):
                    self.stage(g, t)
                    self.headline(g, t)
            else:
                self.stage(g, t)
                self.headline(g, t)
        if t >= c['start'] and not poster:
            self.endcard(g, t, prog(t, c['start'], c['start'] + .3))
        self.brand(g, t)
        if not poster:
            self.captions(g, t)


def render_frame(look, t, total):
    """Returns an ImageSurface for time t, blending into the poster frame for the loop."""
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    look.frame(ctx, t)
    loop = look.cta['loopAt']
    if t > loop:
        p = ease(prog(t, loop, total - .08))
        ctx.push_group()
        look.frame(ctx, 0.0, poster=True)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(p)
    return surf
