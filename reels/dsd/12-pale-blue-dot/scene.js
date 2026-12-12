// 12 · The Pale Blue Dot. Visual zone y 520-1170, centre (540, 850). Accent: pale blue, strongest at "that's us".
const CX = 540, CY = 850;
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function field(parent, n, op) { for (let k = 0; k < n; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (480 + rnd() * 720).toFixed(0), r: (.7 + rnd() * 1.7).toFixed(1), fill: '#fff', opacity: ((op || .6) * (.4 + rnd() * .6)).toFixed(2) }, parent); }
// the scattered-sunlight band of the real frame, with its faint colour streaks
function beam(parent, cx, cy, w) {
  const g = el('g', { transform: `rotate(-62 ${cx} ${cy})` }, parent), id = 'bm' + Math.floor(rnd() * 1e9);
  const lg = el('linearGradient', { id, x1: 0, y1: 0, x2: 1, y2: 0 }, g);
  [[0, 0], [.35, .22], [.5, .42], [.65, .22], [1, 0]].forEach(([o, a]) => el('stop', { offset: o, 'stop-color': '#ffd9a0', 'stop-opacity': a }, lg));
  el('rect', { x: cx - w / 2, y: cy - 1100, width: w, height: 2200, fill: `url(#${id})`, filter: 'url(#soft)' }, g);
  [[-.3, '#ff9ec7'], [-.1, '#ffe6a8'], [.12, '#9fd8ff'], [.3, '#d0b0ff']].forEach(([f, c]) => el('rect', { x: cx + f * w - 5, y: cy - 1100, width: 10, height: 2200, fill: c, opacity: .14, filter: 'url(#soft)' }, g));
  return g;
}
function dot(parent, cx, cy, r) {
  const g = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 7, fill: ACCENT, opacity: .22, filter: 'url(#glowBig)' }, g);
  el('circle', { cx, cy, r: r * 2.2, fill: ACCENT, opacity: .55, filter: 'url(#glow)' }, g);
  el('circle', { cx, cy, r, fill: '#cdeeff' }, g);
  return g;
}
// a small Voyager-style probe: dish, bus, booms, camera platform (returned for animation)
function probe(parent, x, y, s) {
  const g = el('g', {}, parent), body = el('g', { transform: `translate(${x} ${y}) scale(${s})` }, g);
  el('line', { x1: -10, y1: 0, x2: -230, y2: 60, stroke: '#b9bfd6', 'stroke-width': 5 }, body);
  el('line', { x1: 10, y1: 10, x2: 200, y2: 110, stroke: '#b9bfd6', 'stroke-width': 5 }, body);
  el('rect', { x: -250, y: 50, width: 40, height: 26, rx: 5, fill: '#8e94ad' }, body);
  el('rect', { x: -40, y: -10, width: 80, height: 50, rx: 6, fill: '#c5a25a' }, body);
  el('ellipse', { cx: 0, cy: -60, rx: 150, ry: 46, fill: '#eef1f8' }, body);
  el('ellipse', { cx: 0, cy: -66, rx: 128, ry: 34, fill: '#cfd5e6' }, body);
  el('line', { x1: 0, y1: -66, x2: 0, y2: -120, stroke: '#eef1f8', 'stroke-width': 4 }, body);
  const camW = el('g', { transform: 'translate(200 110)' }, body), cam = el('g', {}, camW);
  el('rect', { x: -22, y: -16, width: 60, height: 32, rx: 5, fill: '#5a6080' }, cam);
  const lens = el('circle', { cx: 44, cy: 0, r: 10, fill: ACCENT, filter: 'url(#glowSm)' }, cam);
  return { g, cam, lens };
}

// ------------------------------------------------ beat 0: poster: one pale blue dot in a band of sunlight
const s0 = scene(true);
let prev = s0;
function OPENING(g) { field(g, 170, .7); beam(g, 600, 840, 300); beam(g, 600, 840, 120); flare(g, 600, 830, { col: '#cdeeff', w: 360 }); return dot(g, 600, 830, 9); }
(function () {
  const d = OPENING(s0);
  const ring = el('circle', { cx: 600, cy: 830, r: 30, fill: 'none', stroke: ACCENT, 'stroke-width': 3, opacity: 0 }, s0);
  tl.fromTo(ring, { attr: { r: 120 }, opacity: 0 }, { attr: { r: 26 }, opacity: .9, duration: 1.1, ease: 'power2.in', immediateRender: false }, .4);
  tl.to(ring, { opacity: 0, duration: .5 }, 2.6);
  zoom(s0, 600, 830, 0, S[1], 1, 1.12);
  const lb = label(600, 1080, 'EARTH', '#0a2a40', ACCENT, 52); showAt(lb, at(0, 'pixel') - .1); hideAt(lb, S[1] - .1);
})();

// ------------------------------------------------ beats 1-2: Voyager 1 beyond the planets; the camera turns back
(function () {
  const g = scene();
  field(g, 120, .6);
  const sun = el('g', {}, g); el('circle', { cx: 110, cy: 1000, r: 90, fill: '#ffb347', opacity: .35, filter: 'url(#glowBig)' }, sun); el('circle', { cx: 110, cy: 1000, r: 14, fill: '#fff4d0' }, sun);
  [180, 300, 430, 560].forEach((r, k) => el('ellipse', { cx: 110, cy: 1000, rx: r, ry: r * .42, fill: 'none', stroke: '#9aa3d0', 'stroke-width': 2, opacity: .35 - k * .05, 'stroke-dasharray': '6 10' }, g));
  const P = probe(g, 760, 760, .95);
  const trail = el('line', { x1: 200, y1: 960, x2: 700, y2: 800, stroke: ACCENT, 'stroke-width': 3, opacity: .35, 'stroke-dasharray': '4 12' }, g);
  lensZoom(prev, g, S[1] - .05, 600, 830);
  tl.fromTo(P.g, { x: -120, y: 40 }, { x: 40, y: -10, duration: D[1] + D[2] + .3, ease: 'none', immediateRender: false }, S[1]);
  const yr = label(760, 1080, '1990', '#0a2a40', ACCENT, 56); showAt(yr, S[1] + .1); hideAt(yr, S[2] - .1);
  // beat 2: the camera platform swings back toward the Sun; a sightline draws home
  tl.fromTo(P.cam, { rotation: 0, svgOrigin: '0 0' }, { rotation: 155, svgOrigin: '0 0', duration: 1.2, ease: 'power2.inOut', immediateRender: false }, at(2, 'turn') - .1);
  const sight = el('line', { x1: 880, y1: 850, x2: 120, y2: 995, stroke: GOLD, 'stroke-width': 4, 'stroke-dasharray': '10 10', opacity: 0 }, g);
  tl.set(sight, { opacity: .9 }, at(2, 'last') - .2); draw(sight, at(2, 'last') - .2, .8);
  const lk = label(500, 640, 'ONE LAST LOOK', '#3b2a10', GOLD, 52); showAt(lk, at(2, 'last')); hideAt(lk, S[3] - .1);
  prev = g;
})();

// ------------------------------------------------ beat 3: 60 frames assemble into a mosaic
(function () {
  const g = scene(); field(g, 80, .5);
  const frames = [];
  for (let k = 0; k < 60; k++) {
    const col = k % 10, row = Math.floor(k / 10), x = 80 + col * 92, y = 600 + row * 76 + Math.sin(col * .6) * 30;
    const f = el('g', {}, g);
    el('rect', { x, y, width: 84, height: 68, rx: 6, fill: '#0f1240', stroke: '#6f7bd0', 'stroke-width': 2, opacity: .9 }, f);
    if (k % 9 === 4) el('circle', { cx: x + 42, cy: y + 34, r: 5, fill: k === 22 ? ACCENT : '#ffe2b0' }, f);
    gsap.set(f, { opacity: 0 }); frames.push(f);
  }
  whip(prev, g, S[3] - .02, -1);
  frames.forEach((f, k) => tl.to(f, { opacity: 1, duration: .12 }, S[3] + .2 + k * .045));
  const c = counter(CX, 1120, at(3, 'sixty') - .25, .8, 0, 60, { suf: ' frames', sub: '14 Feb 1990', size: 96, color: GOLD });
  interrupt('freeze', at(3, 'sixty') + .55, .6);
  hideAt(c, S[4] - .1);
  // beat 4: crash into one frame → a pixel grid with one faint blue cell
  const px = scene();
  const grid = el('g', {}, px);
  for (let i = 0; i < 9; i++) for (let j = 0; j < 5; j++) el('rect', { x: 180 + i * 80, y: 640 + j * 80, width: 78, height: 78, fill: `rgb(${30 + rnd() * 25 | 0},${26 + rnd() * 20 | 0},${60 + rnd() * 40 | 0})` }, grid);
  const cell = el('rect', { x: 500, y: 800, width: 78, height: 78, fill: '#233a66', stroke: ACCENT, 'stroke-width': 4 }, px);
  const speck = el('circle', { cx: 539, cy: 839, r: 12, fill: ACCENT, filter: 'url(#glowSm)', opacity: 0 }, px);
  collapse(g, px, S[4] - .02, 539, 839);
  zoom(px, 539, 839, S[4], D[4] + .2, 1.3, 1);
  const km = counter(CX, 1100, at(4, 'six') - .2, 1, 0, 6, { suf: ' billion km', sub: 'from the Sun', size: 92, color: '#cfe8ff' });
  hideAt(km, at(4, 'earth') + .2);
  tl.to(speck, { opacity: 1, duration: .3 }, at(4, 'pixel') - .1); pulse(cell, 539, 839, at(4, 'pixel'), .2);
  const pl = label(CX, 1110, '≈ 0.12 OF A PIXEL', '#0a2a40', ACCENT, 52); showAt(pl, at(4, 'pixel') + .05); hideAt(pl, S[5] - .1);
  prev = px;
})();

// ------------------------------------------------ beats 5-6: the dot in its beam; the beam is glare inside the optics
(function () {
  const g = scene(); field(g, 150, .7);
  const b = beam(g, 560, 850, 340);
  const d = dot(g, 560, 860, 7);
  lensZoom(prev, g, S[5] - .05, 539, 839);
  tl.fromTo(b, { opacity: .3 }, { opacity: 1, duration: 1.2, immediateRender: false }, S[5]);
  zoom(g, 560, 860, S[5], D[5] + .3, 1.15, 1);
  const pb = label(560, 1100, 'PALE BLUE', '#0a2a40', ACCENT, 52); showAt(pb, at(5, 'pale')); hideAt(pb, S[6] - .1);
  // beat 6: optics cutaway with light ricocheting between lens elements
  const o = scene();
  el('rect', { x: 120, y: 700, width: 840, height: 300, rx: 40, fill: '#151a3e', stroke: '#5a6080', 'stroke-width': 4 }, o);
  [260, 420, 600, 780].forEach((x, k) => el('ellipse', { cx: x, cy: 850, rx: 22 + k * 3, ry: 130, fill: '#8fd3ff', opacity: .22, stroke: '#cfe8ff', 'stroke-width': 3 }, o));
  const zig = el('path', { d: 'M40,620 L260,760 L420,940 L600,760 L780,930 L900,820 L1040,860', fill: 'none', stroke: GOLD, 'stroke-width': 6, 'stroke-linejoin': 'round', filter: 'url(#glowSm)' }, o);
  const zig2 = el('path', { d: 'M40,660 L260,900 L420,780 L600,930 L780,780 L900,880 L1040,840', fill: 'none', stroke: '#ffd9a0', 'stroke-width': 4, opacity: .7, filter: 'url(#glowSm)' }, o);
  const sunIn = el('circle', { cx: 40, cy: 640, r: 50, fill: '#ffd27a', filter: 'url(#glowBig)' }, o);
  whip(g, o, S[6] - .02, 1);
  draw(zig, at(6, 'sunlight') - .2, 1.1, 'none'); draw(zig2, at(6, 'bouncing') - .1, 1, 'none');
  const gl = label(CX, 1100, 'GLARE, NOT A SPOTLIGHT', '#3b2a10', GOLD, 48); showAt(gl, at(6, 'spotlight') - .05); hideAt(gl, S[7] - .1);
  interrupt('shift', at(6, 'bouncing') + .1, 1);
  prev = o;
})();

// ------------------------------------------------ beat 7: navigators knew where to point
(function () {
  const g = scene(); field(g, 90, .5);
  const SX = 380, SY = 900;
  el('circle', { cx: SX, cy: SY, r: 60, fill: '#ffb347', opacity: .35, filter: 'url(#glowBig)' }, g); el('circle', { cx: SX, cy: SY, r: 18, fill: '#ffd560' }, g);
  const pl = [[70, 0.8, '#c9a27a', 6], [110, 2.4, ACCENT, 9], [160, 4.1, '#ff7a5a', 7], [240, 1.6, '#e8c08a', 14], [320, 3.3, '#f0d7a0', 12]];
  let earthXY;
  pl.forEach(([r, a, c, pr]) => { el('ellipse', { cx: SX, cy: SY, rx: r, ry: r * .55, fill: 'none', stroke: '#8a93c8', 'stroke-width': 2, opacity: .4 }, g); const x = SX + r * Math.cos(a), y = SY + r * .55 * Math.sin(a); el('circle', { cx: x, cy: y, r: pr, fill: c }, g); if (c === ACCENT) earthXY = [x, y]; });
  const P = probe(g, 800, 640, .42);
  const aim = el('line', { x1: 780, y1: 660, x2: earthXY[0], y2: earthXY[1], stroke: GOLD, 'stroke-width': 4, 'stroke-dasharray': '10 8' }, g);
  const ret = el('circle', { cx: earthXY[0], cy: earthXY[1], r: 34, fill: 'none', stroke: GOLD, 'stroke-width': 4 }, g); gsap.set(ret, { opacity: 0 });
  collapse(prev, g, S[7] - .02, CX, 850);
  draw(aim, at(7, 'navigators') - .1, 1.1);
  tl.set(ret, { opacity: 1 }, at(7, 'exactly')); pop(ret, earthXY[0], earthXY[1], at(7, 'exactly'), 0);
  const lb = label(CX, 1120, 'PLANNED TO THE PIXEL', '#3b2a10', GOLD, 48); showAt(lb, at(7, 'exactly')); hideAt(lb, S[8] - .1);
  prev = g;
})();

// ------------------------------------------------ beat 8: tape recorder → months of downlink
(function () {
  const g = scene(); field(g, 80, .5);
  const deck = el('g', {}, g);
  el('rect', { x: 100, y: 660, width: 470, height: 290, rx: 30, fill: '#1b1f4a', stroke: '#5a6080', 'stroke-width': 4 }, deck);
  const reels = [[220, 800], [450, 800]].map(([x, y]) => { const r = el('g', {}, deck); el('circle', { cx: x, cy: y, r: 84, fill: '#2b3168', stroke: '#9aa3d0', 'stroke-width': 4 }, r); for (let k = 0; k < 3; k++) el('rect', { x: x - 5, y: y - 74, width: 10, height: 60, fill: '#9aa3d0', transform: `rotate(${k * 120} ${x} ${y})` }, r); el('circle', { cx: x, cy: y, r: 12, fill: '#9aa3d0' }, r); return [r, x, y]; });
  el('path', { d: 'M220,884 L450,884', stroke: '#6b4a2a', 'stroke-width': 7 }, deck);
  const e = el('g', {}, g); sphere(e, 840, 900, 64, ['#2f7dff', '#3fd28f'], { haloCol: '#3d8bff', haloOp: .45, spots: 3, night: .4 });
  const line = el('line', { x1: 570, y1: 820, x2: 770, y2: 885, stroke: ACCENT, 'stroke-width': 3, opacity: .4, 'stroke-dasharray': '6 10' }, g);
  const pk = []; for (let k = 0; k < 6; k++) pk.push(el('rect', { x: 570, y: 812, width: 24, height: 18, rx: 4, fill: ACCENT, opacity: 0 }, g));
  lensZoom(prev, g, S[8] - .05, 335, 800);
  reels.forEach(([r, x, y]) => tl.fromTo(r, { rotation: 0, svgOrigin: `${x} ${y}` }, { rotation: 720, svgOrigin: `${x} ${y}`, duration: D[8] + .3, ease: 'none', immediateRender: false }, S[8]));
  pk.forEach((p, k) => { tl.set(p, { opacity: 1 }, at(8, 'trickled') - .3 + k * .32); tl.fromTo(p, { x: 0, y: 0 }, { x: 200, y: 66, duration: .9, ease: 'none', immediateRender: false }, at(8, 'trickled') - .3 + k * .32); tl.set(p, { opacity: 0 }, at(8, 'trickled') + .8 + k * .32); });
  const mo = label(CX, 1110, 'MARCH → MAY 1990', '#0a2a40', ACCENT, 52); showAt(mo, at(8, 'months') - .1); hideAt(mo, S[9] - .1);
  prev = g;
})();

// ------------------------------------------------ beat 9: cameras off; the last photos
(function () {
  const g = scene(); field(g, 120, .5);
  const P = probe(g, 540, 820, 1.1);
  whip(prev, g, S[9] - .02, -1);
  tl.fromTo(P.g, { x: 0 }, { x: -40, duration: D[9], ease: 'none', immediateRender: false }, S[9]);
  tl.to(P.lens, { opacity: 0, duration: .25 }, at(9, 'off') - .1);
  interrupt('black', at(9, 'off') - .05, .9);
  const lp = label(CX, 1110, 'NO PHOTOS SINCE', '#2a1030', '#ffb3c8', 52); showAt(lp, at(9, 'never') - .1); hideAt(lp, S[10] - .1);
  prev = g;
})();

// ------------------------------------------------ beat 10: a grain of sand half a kilometre away
(function () {
  const g = scene(); field(g, 60, .4);
  const ground = el('path', { d: 'M-20,1190 L520,760 L560,760 L1100,1190 Z', fill: '#1a1645', opacity: .9 }, g);
  const tape = el('line', { x1: 540, y1: 1180, x2: 540, y2: 770, stroke: GOLD, 'stroke-width': 5, 'stroke-dasharray': '18 12' }, g);
  [1100, 1000, 920, 860, 815, 785].forEach(y => el('line', { x1: 520, y1: y, x2: 560, y2: y, stroke: GOLD, 'stroke-width': 3 }, g));
  const grain = el('g', {}, g); el('circle', { cx: 540, cy: 758, r: 16, fill: '#ffe2b0', opacity: .4, filter: 'url(#glow)' }, grain); el('circle', { cx: 540, cy: 758, r: 3.5, fill: '#fff3d6' }, grain);
  lensZoom(prev, g, S[10] - .05, 540, 820);
  draw(tape, S[10] + .2, 1.6, 'power1.inOut');
  const c = counter(CX, 640, at(10, 'half') - .3, 1, 0, 500, { suf: ' m', sub: 'grain of sand ≈ 1 mm', size: 100, color: GOLD });
  pulse(grain, 540, 758, at(10, 'sand'), .3);
  hideAt(c, S[11] - .1);
  prev = g;
})();

// ------------------------------------------------ beats 11-12 (climax): that's us; then the endless pull-back
(function () {
  const g = scene(); field(g, 200, .8);
  const b = beam(g, 540, 860, 320);
  const hold = el('g', {}, g);
  const motes = [];
  for (let k = 0; k < 46; k++) { const a = rnd() * Math.PI * 2, r = 220 + rnd() * 260; motes.push([el('circle', { cx: 540 + r * Math.cos(a), cy: 860 + r * Math.sin(a) * .8, r: 3 + rnd() * 4, fill: rnd() < .6 ? GOLD : '#ffb3c8', opacity: 0, filter: 'url(#glowSm)' }, hold), r, a]); }
  const d = dot(hold, 540, 860, 9);
  collapse(prev, g, S[11] - .02, 540, 860);
  tl.fromTo(d, { scale: 1, svgOrigin: '540 860' }, { scale: 1.6, svgOrigin: '540 860', duration: .5, ease: 'back.out(2)', immediateRender: false }, at(11, 'us') - .05);
  motes.forEach(([m, r, a], k) => { const t0 = at(11, 'every') - .3 + (k % 12) * .16; tl.set(m, { opacity: .95 }, t0); tl.to(m, { attr: { cx: 540, cy: 860 }, opacity: 0, duration: 1.3, ease: 'power2.in' }, t0); });
  const ev = label(CX, 1110, 'EVERYONE, EVER', '#0a2a40', ACCENT, 52); showAt(ev, at(11, 'everyone') - .1); hideAt(ev, S[12] - .1);
  interrupt('freeze', at(11, 'love') + .1, .55);
  // beat 12: pull back until the dot is nearly lost
  tl.fromTo(hold, { scale: 1, svgOrigin: '540 860' }, { scale: .35, svgOrigin: '540 860', duration: D[12] + .2, ease: 'power1.inOut', immediateRender: false }, S[12]);
  tl.to(b, { opacity: .35, duration: D[12] }, S[12]);
  const far = el('g', {}, g); field(far, 160, 1); gsap.set(far, { opacity: 0 }); tl.to(far, { opacity: 1, duration: 2 }, S[12] + .4);
  prev = g;
})();

// ------------------------------------------------ beat 13: the photo, with room for your sentence
(function () {
  const g = scene(); field(g, 120, .6);
  const ph = el('g', {}, g);
  el('rect', { x: 230, y: 560, width: 620, height: 600, rx: 18, fill: '#f4f1ea' }, ph);
  el('rect', { x: 260, y: 590, width: 560, height: 440, fill: '#07061a' }, ph);
  const cp = el('clipPath', { id: 'photoWin' }, ph); el('rect', { x: 260, y: 590, width: 560, height: 440 }, cp);
  const inner = el('g', { 'clip-path': 'url(#photoWin)' }, ph);
  const b = beam(inner, 540, 810, 170); b.setAttribute('opacity', .8);
  dot(ph, 560, 800, 5);
  const cap = el('rect', { x: 300, y: 1068, width: 480, height: 6, rx: 3, fill: '#b9b4a8' }, ph);
  const cur = el('rect', { x: 300, y: 1050, width: 6, height: 42, fill: '#4a4fd0' }, ph);
  whip(prev, g, S[13] - .02, 1);
  zoom(ph, 540, 860, S[13], D[13] + .2, .92, 1);
  tl.fromTo(cur, { opacity: 1 }, { opacity: 0, duration: .35, repeat: 7, yoyo: true, ease: 'steps(1)', immediateRender: false }, S[13] + .3);
})();
