// 17 · How far is a light-year? Visual zone y 520-1170, centre (540, 850). Accent: light cyan, brightest at the cherry.
const CX = 540, CY = 850;
const EARTH = ['#2f7dff', '#3fd28f'];
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function field(parent, n, op) { for (let k = 0; k < n; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (480 + rnd() * 720).toFixed(0), r: (.7 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: ((op || .6) * (.4 + rnd() * .6)).toFixed(2) }, parent); }
function earth(parent, cx, cy, r, o) { return sphere(parent, cx, cy, r, EARTH, Object.assign({ haloCol: '#3d8bff', haloOp: .45, spots: 5, night: .45 }, o || {})); }
function sun(parent, cx, cy, r) { const g = el('g', {}, parent); el('circle', { cx, cy, r: r * 2.6, fill: '#ffb347', opacity: .35, filter: 'url(#glowBig)' }, g); el('circle', { cx, cy, r, fill: '#ffd560' }, g); return g; }
// a glowing loop of light around a centre, with a moving dash for the "head"
function loop(parent, cx, cy, rx, ry, rot) {
  const g = el('g', { transform: `rotate(${rot} ${cx} ${cy})` }, parent);
  const d = `M${cx - rx},${cy} a${rx},${ry} 0 1 0 ${2 * rx},0 a${rx},${ry} 0 1 0 ${-2 * rx},0`;
  el('path', { d, fill: 'none', stroke: ACCENT, 'stroke-width': 3, opacity: .35 }, g);
  const head = el('path', { d, fill: 'none', stroke: '#e8fdff', 'stroke-width': 9, 'stroke-linecap': 'round', filter: 'url(#glowSm)', 'stroke-dasharray': '140 2000' }, g);
  return { g, head, len: Math.PI * (3 * (rx + ry) - Math.sqrt((3 * rx + ry) * (rx + 3 * ry))) };
}

// ------------------------------------------------ OPENING: light whipping around Earth in loops
function OPENING(g) {
  field(g, 170, .7);
  earth(g, CX, 860, 170);
  return [loop(g, CX, 860, 300, 110, -18), loop(g, CX, 860, 280, 95, 24), loop(g, CX, 860, 320, 130, 4)];
}
const s0 = scene(true);
let prev = s0;
(function () {
  const L = OPENING(s0);
  L.forEach((l, k) => tl.fromTo(l.head, { attr: { 'stroke-dashoffset': 0 } }, { attr: { 'stroke-dashoffset': -l.len }, duration: .55 + k * .07, repeat: Math.ceil(S[1] / .55), ease: 'none', immediateRender: false }, k * .1));
  zoom(s0, CX, 860, 0, S[1], 1, 1.08);
  const c = counter(CX, 1120, at(0, 'seven') - .2, 1, 0, 7.5, { dec: 1, suf: ' laps', sub: 'every second', size: 92, color: ACCENT });
  hideAt(c, S[1] - .1);
})();

// ------------------------------------------------ beats 1-3: 300,000 km/s; Sun to Earth in 8:20; run for a year
(function () {
  const g = scene(); field(g, 60, .4);
  const lines = el('g', {}, g); for (let k = 0; k < 24; k++) el('rect', { x: rnd() * 1080, y: 560 + rnd() * 600, width: 120 + rnd() * 200, height: 3, fill: '#e8fdff', opacity: .5 }, lines);
  const streak = el('rect', { x: -400, y: 846, width: 400, height: 10, rx: 5, fill: ACCENT, filter: 'url(#glowSm)' }, g);
  whip(prev, g, S[1] - .02, 1);
  tl.fromTo(lines, { x: 0 }, { x: -600, duration: D[1] + .2, ease: 'none', immediateRender: false }, S[1]);
  tl.fromTo(streak, { x: 0 }, { x: 1500, duration: .7, repeat: 3, ease: 'none', immediateRender: false }, S[1]);
  const c = counter(CX, 700, at(1, 'three') - .25, 1, 0, 300000, { suf: ' km/s', size: 96, color: '#e8fdff' });
  hideAt(c, S[2] - .1);
  // beat 2: Sun → Earth pulse with a clock
  const s = scene(); field(s, 80, .5);
  sun(s, 140, 860, 60);
  const e = el('g', {}, s); earth(e, 900, 860, 36);
  el('line', { x1: 200, y1: 860, x2: 860, y2: 860, stroke: '#ffd560', 'stroke-width': 3, opacity: .3, 'stroke-dasharray': '6 10' }, s);
  const p = el('circle', { cx: 200, cy: 860, r: 14, fill: '#fff3c0', filter: 'url(#glowSm)' }, s);
  collapse(g, s, S[2] - .02, CX, 860);
  tl.to(p, { attr: { cx: 862 }, duration: D[2], ease: 'none' }, S[2]);
  const ck = label(CX, 680, '8 MIN 20 S', '#3b2a10', '#ffd560', 64); showAt(ck, at(2, 'eight') - .1); hideAt(ck, S[3] - .1);
  // beat 3: keep going past the planets
  const r = scene(); field(r, 80, .5);
  const pls = el('g', {}, r); [['#ff7a5a', 10], ['#e8c08a', 28], ['#e8cf9a', 24], ['#9fe6f0', 18], ['#3f8cff', 18]].forEach(([c, rr], k) => el('circle', { cx: 300 + k * 260, cy: 760 + (k % 2) * 180, r: rr, fill: c }, pls));
  const beam = el('rect', { x: 0, y: 852, width: 1080, height: 12, fill: ACCENT, filter: 'url(#glowSm)' }, r);
  lensZoom(s, r, S[3] - .05, 862, 860);
  tl.fromTo(pls, { x: 0 }, { x: -1600, duration: D[3] + .2, ease: 'power2.in', immediateRender: false }, S[3]);
  const yr = label(CX, 1120, 'FOR A WHOLE YEAR', '#0a2a30', ACCENT, 52); showAt(yr, at(3, 'year') - .1); hideAt(yr, S[4] - .1);
  prev = r;
})();

// ------------------------------------------------ beats 4-6: one light-year; Proxima at 4.24; Voyager would need 75,000 years
(function () {
  const g = scene(); field(g, 120, .6);
  const bar = el('g', {}, g);
  el('rect', { x: 90, y: 820, width: 840, height: 60, rx: 12, fill: '#0a2a30', stroke: ACCENT, 'stroke-width': 4 }, bar);
  const fill = el('rect', { x: 90, y: 820, width: 0, height: 60, rx: 12, fill: ACCENT, opacity: .8 }, bar);
  for (let k = 0; k <= 12; k++) el('rect', { x: 90 + k * 70 - 2, y: 880, width: 4, height: k % 6 ? 20 : 40, fill: '#cfe8ff' }, bar);
  collapse(prev, g, S[4] - .02, CX, 850);
  tl.to(fill, { attr: { width: 840 }, duration: 1.6, ease: 'power1.inOut' }, S[4] + .1);
  const c = counter(CX, 680, at(4, 'trillion') - .5, 1, 0, 9.46, { dec: 2, suf: ' trillion km', size: 88, color: ACCENT });
  interrupt('freeze', at(4, 'trillion') + .5, .55);
  const ly = label(CX, 1010, '= 1 LIGHT-YEAR', '#0a2a30', ACCENT, 56); showAt(ly, at(4, 'light') - .1);
  hideAt(c, S[5] - .1); hideAt(ly, S[5] - .1);
  // beat 5: four-and-a-bit rulers to Proxima
  const p = scene(); field(p, 120, .6);
  const segs = []; for (let k = 0; k < 5; k++) { const w = k < 4 ? 180 : 43; segs.push(el('rect', { x: 80 + k * 190, y: 940, width: w, height: 30, rx: 6, fill: ACCENT, opacity: 0 }, p)); }
  const px = el('g', {}, p); el('circle', { cx: 900, cy: 860, r: 70, fill: '#ff5a4d', opacity: .4, filter: 'url(#glowBig)' }, px); el('circle', { cx: 900, cy: 860, r: 24, fill: '#ff8a6b' }, px);
  sun(p, 80, 860, 18);
  whip(g, p, S[5] - .02, 1);
  segs.forEach((s, k) => tl.to(s, { opacity: .9, duration: .15 }, S[5] + .3 + k * .35));
  const pl = label(800, 760, 'PROXIMA', '#3b1010', '#ffb3a8', 48); showAt(pl, at(5, 'proxima') - .1); hideAt(pl, S[6] - .1);
  const c2 = counter(CX, 1080, at(5, 'light') - .6, .8, 0, 4.24, { dec: 2, suf: ' light-years', size: 88, color: '#e8fdff' });
  hideAt(c2, S[6] - .1);
  // beat 6: a probe crawling along the path
  const vg = scene(); field(vg, 160, .7);
  el('line', { x1: 60, y1: 860, x2: 960, y2: 860, stroke: ACCENT, 'stroke-width': 3, opacity: .4, 'stroke-dasharray': '6 10' }, vg);
  el('circle', { cx: 930, cy: 860, r: 20, fill: '#ff8a6b', filter: 'url(#glowSm)' }, vg);
  const pr = el('g', {}, vg); el('ellipse', { cx: 0, cy: -16, rx: 34, ry: 11, fill: '#eef1f8' }, pr); el('rect', { x: -9, y: -8, width: 18, height: 14, fill: '#c5a25a' }, pr); el('line', { x1: 6, y1: 4, x2: 44, y2: 24, stroke: '#b9bfd6', 'stroke-width': 3 }, pr);
  gsap.set(pr, { x: 120, y: 860 });
  lensZoom(p, vg, S[6] - .05, 80, 860);
  tl.to(pr, { x: 150, duration: D[6], ease: 'none' }, S[6]);
  const vl = label(170, 760, 'VOYAGER 1 · 17 km/s', '#1d1440', '#cfd5e6', 44); showAt(vl, at(6, 'voyager') - .1); hideAt(vl, S[7] - .1);
  interrupt('shift', at(6, 'voyager') + .4, .9);
  const c3 = counter(CX, 1060, at(6, 'seventy') - .2, 1.1, 0, 75000, { suf: ' years', sub: 'to reach Proxima', size: 96, color: GOLD });
  hideAt(c3, S[7] - .1);
  prev = vg;
})();

// ------------------------------------------------ beats 7-9: Rømer and Io's late eclipses; the longer path
(function () {
  const g = scene(); field(g, 100, .5);
  const J = el('g', {}, g); sphere(J, 620, 860, 220, ['#e8c08a', '#c98a5a', '#f3e2c4', '#b8754a'], { bands: true, night: .45 });
  const shadow = el('path', { d: 'M620,640 L60,700 L60,1020 L620,1080 Z', fill: '#000', opacity: .55, filter: 'url(#soft)' }, g);
  const io = el('g', {}, g); sphere(io, 0, 0, 26, ['#f2e27a', '#e0a040'], { spots: 3, night: .2, halo: false });
  gsap.set(io, { x: 360, y: 760 });
  lensZoom(prev, g, S[7] - .05, CX, 860);
  tl.to(io, { x: 210, y: 820, duration: D[7] + D[8] + .3, ease: 'none' }, S[7]);
  const ro = label(CX, 600, 'RØMER, 1676', '#3b2a10', '#ffd27a', 52); showAt(ro, at(8, 'ole') - .3); hideAt(ro, at(8, 'io') - .1);
  const il = label(240, 960, 'IO', '#3b2a10', '#f2e27a', 48); showAt(il, at(8, 'io') - .1); hideAt(il, S[9] - .1);
  const late = label(CX, 1120, 'ECLIPSES RUNNING LATE', '#3b1010', '#ffb3a8', 48); showAt(late, at(8, 'running') - .1); hideAt(late, S[9] - .1);
  interrupt('freeze', at(8, 'io') + .4, .55);
  // beat 9: top-down: Earth near vs far from Jupiter
  const t = scene(); field(t, 80, .5);
  sun(t, 440, 860, 20);
  el('circle', { cx: 440, cy: 860, r: 170, fill: 'none', stroke: '#7fb0ff', 'stroke-width': 3, opacity: .5, 'stroke-dasharray': '6 10' }, t);
  const jj = el('g', {}, t); sphere(jj, 900, 860, 34, ['#e8c08a', '#c98a5a', '#f3e2c4'], { bands: true, night: .3 });
  const eN = el('g', {}, t); earth(eN, 610, 860, 16); const eF = el('g', {}, t); earth(eF, 270, 860, 16);
  const pN = el('line', { x1: 866, y1: 850, x2: 628, y2: 850, stroke: ACCENT, 'stroke-width': 6, opacity: 0 }, t);
  const pF = el('path', { d: 'M866,880 Q440,1110 288,876', fill: 'none', stroke: '#ffb3a8', 'stroke-width': 6, opacity: 0 }, t);
  whip(g, t, S[9] - .02, 1);
  tl.set(pN, { opacity: 1 }, S[9] + .2); draw(pN, S[9] + .2, .4);
  tl.set(pF, { opacity: 1 }, at(9, 'farther') - .1); draw(pF, at(9, 'farther') - .1, .9);
  const nl = label(640, 640, 'NEAR: ON TIME', '#0a2a30', ACCENT, 44), fl = label(330, 1120, 'FAR: LATE', '#3b1010', '#ffb3a8', 48);
  showAt(nl, S[9] + .4); showAt(fl, at(9, 'farther') + .2); hideAt(nl, S[10] - .1); hideAt(fl, S[10] - .1);
  prev = t;
})();

// ------------------------------------------------ beat 10: the metre is defined by light
(function () {
  const g = scene(); field(g, 50, .3);
  const bar = el('g', {}, g);
  el('rect', { x: 140, y: 820, width: 800, height: 70, rx: 10, fill: '#c9cfe0' }, bar);
  el('rect', { x: 140, y: 820, width: 800, height: 16, rx: 6, fill: '#eef1f8' }, bar);
  for (let k = 0; k <= 20; k++) el('rect', { x: 140 + k * 40 - 2, y: 836, width: 4, height: k % 5 ? 20 : 36, fill: '#4a4f6a' }, bar);
  const laser = el('rect', { x: 140, y: 790, width: 0, height: 8, fill: ACCENT, filter: 'url(#glowSm)' }, g);
  collapse(prev, g, S[10] - .02, CX, 860);
  tl.to(laser, { attr: { width: 800 }, duration: .8, ease: 'power2.out' }, at(10, 'defined') - .2);
  const ml = label(CX, 660, '1 METRE', '#1d1440', '#fff', 60); showAt(ml, at(10, 'metre') - .1);
  const dl = label(CX, 1030, 'SET BY LIGHT’S SPEED', '#0a2a30', ACCENT, 52); showAt(dl, at(10, 'defined')); hideAt(ml, S[11] - .1); hideAt(dl, S[11] - .1);
  prev = g;
})();

// ------------------------------------------------ beats 11-12 (climax): grapefruit Sun, salt-grain Earth 16 m; cherry 4,000 km
(function () {
  const g = scene(); field(g, 100, .5);
  el('path', { d: 'M0,1190 L0,1020 L1080,980 L1080,1190 Z', fill: '#120f30' }, g);
  const gf = el('g', {}, g); el('circle', { cx: 170, cy: 960, r: 90, fill: '#ffb347', opacity: .35, filter: 'url(#glowBig)' }, gf); el('circle', { cx: 170, cy: 960, r: 50, fill: '#ffa64d' }, gf); for (let k = 0; k < 14; k++) el('circle', { cx: 150 + rnd() * 44, cy: 940 + rnd() * 44, r: 2, fill: '#ffcf8a', opacity: .7 }, gf);
  const line = el('line', { x1: 230, y1: 960, x2: 880, y2: 960, stroke: GOLD, 'stroke-width': 4, 'stroke-dasharray': '12 10' }, g);
  const salt = el('g', {}, g); el('circle', { cx: 890, cy: 960, r: 14, fill: '#cfe8ff', opacity: .5, filter: 'url(#glow)' }, salt); el('rect', { x: 887, y: 957, width: 6, height: 6, fill: '#fff' }, salt);
  whip(prev, g, S[11] - .02, -1);
  const gl = label(170, 820, 'SUN', '#3b2a10', '#ffd27a', 48); showAt(gl, at(11, 'grapefruit') - .1);
  draw(line, at(11, 'earth') - .1, .9);
  const el_ = label(820, 860, 'EARTH', '#0a2a40', '#7fd0ff', 48); showAt(el_, at(11, 'salt') - .1);
  const c = counter(CX, 640, at(11, 'sixteen') - .25, .8, 0, 16, { suf: ' m', size: 100, color: GOLD });
  interrupt('freeze', at(11, 'sixteen') + .45, .5);
  [gl, el_, c].forEach(x => hideAt(x, S[12] - .1));
  // beat 12: pull back to a night globe: an arc across a continent to a cherry
  const w = scene(); field(w, 140, .7);
  const globe = el('g', {}, w); earth(globe, CX, 1080, 470, { night: .62, spots: 7 });
  const cityA = el('circle', { cx: 330, cy: 760, r: 10, fill: '#ffd27a', filter: 'url(#glowSm)' }, w);
  const arc = el('path', { d: 'M330,760 Q560,520 790,740', fill: 'none', stroke: ACCENT, 'stroke-width': 7, filter: 'url(#glowSm)' }, w);
  const cherry = el('g', {}, w); el('circle', { cx: 790, cy: 750, r: 40, fill: '#ff3d5a', opacity: .45, filter: 'url(#glow)' }, cherry); el('circle', { cx: 790, cy: 750, r: 18, fill: '#ff3d5a' }, cherry); el('path', { d: 'M790,732 q10,-30 30,-36', fill: 'none', stroke: '#3fd28f', 'stroke-width': 4 }, cherry);
  gsap.set(cherry, { opacity: 0 }); gsap.set(arc, { opacity: 0 });
  collapse(g, w, S[12] - .02, 890, 960);
  tl.set(arc, { opacity: 1 }, S[12] + .3); draw(arc, S[12] + .3, at(12, 'cherry') - S[12] - .3);
  tl.set(cherry, { opacity: 1 }, at(12, 'cherry') - .05); pop(cherry, 790, 750, at(12, 'cherry'), 0);
  const cl = label(700, 860, 'NEAREST STAR', '#3b1020', '#ffb3c0', 48); showAt(cl, at(12, 'cherry') + .1); hideAt(cl, S[13] - .1);
  const c2 = counter(CX, 1100, at(12, 'four') - .2, .9, 0, 4000, { suf: ' km', sub: 'away', size: 96, color: ACCENT });
  hideAt(c2, S[13] - .1);
  prev = w;
})();

// ------------------------------------------------ beat 13: almost perfectly empty
(function () {
  const g = scene();
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#020210' }, g);
  const atom = el('circle', { cx: 380, cy: 820, r: 5, fill: '#cfe8ff', filter: 'url(#glowSm)' }, g);
  whip(prev, g, S[13] - .02, 1);
  tl.to(atom, { attr: { cx: 700, cy: 900 }, duration: D[13] + .3, ease: 'none' }, S[13]);
  interrupt('black', at(13, 'empty') - .05, .9);
  const al = label(CX, 1100, '~1 ATOM PER SUGAR CUBE', '#1d1440', '#cfe8ff', 48); showAt(al, at(13, 'empty') + .85); hideAt(al, S[14] - .1);
  prev = g;
})();

// ------------------------------------------------ beat 14: the loops of light again
(function () {
  const g = scene();
  const L = OPENING(g);
  lensZoom(prev, g, S[14] - .05, 700, 900);
  L.forEach((l, k) => tl.fromTo(l.head, { attr: { 'stroke-dashoffset': 0 } }, { attr: { 'stroke-dashoffset': -l.len }, duration: .55 + k * .07, repeat: Math.ceil(D[14] / .55) + 1, ease: 'none', immediateRender: false }, S[14] + k * .1));
  zoom(g, CX, 860, S[14], D[14] + .4, 1.06, 1.14);
})();
