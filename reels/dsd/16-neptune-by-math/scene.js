// 16 · Neptune, found with a pen. Visual zone y 520-1170, centre (540, 850). Accent: Neptune blue, strongest at "one orbit".
const CX = 540, CY = 850;
const QUILL = '#f3e6c4';
function txt(parent, x, y, s, size, col, w, anchor) { const t = el('text', { x, y, 'text-anchor': anchor || 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function field(parent, n, op) { for (let k = 0; k < n; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (480 + rnd() * 720).toFixed(0), r: (.7 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: ((op || .6) * (.4 + rnd() * .6)).toFixed(2) }, parent); }
function neptune(parent, cx, cy, r) { const g = el('g', {}, parent); sphere(g, cx, cy, r, ['#2f6dff', '#4f8cff', '#1f4fcf', '#7fb0ff'], { bands: true, haloCol: '#3f8cff', haloOp: .5, night: .55 }); return g; }
function uranus(parent, cx, cy, r) { const g = el('g', {}, parent); sphere(g, cx, cy, r, ['#9fe6f0', '#bff2f7'], { spots: 0, haloCol: '#9fe6f0', haloOp: .35, night: .5 }); return g; }
function sun(parent, cx, cy, r) { const g = el('g', {}, parent); el('circle', { cx, cy, r: r * 3, fill: '#ffb347', opacity: .35, filter: 'url(#glowBig)' }, g); el('circle', { cx, cy, r, fill: '#ffd560' }, g); return g; }
const EQ = ['F = G m₁m₂ / r²', 'δλ = Σ ∂R/∂e', 'a = 36.15 AU ?', 'r̈ = −GM r / r³', 'λ ≈ 326° (1846)'];

// ------------------------------------------------ OPENING: Neptune wrapped in glowing hand-written equations
function OPENING(g) {
  field(g, 160, .7);
  rays(g, 640, 860, { col: '#7fb0ff', n: 10, len: 900, op: .16 });
  const N = neptune(g, 640, 860, 260);
  const eq = el('g', {}, g);
  [[300, 620, -10], [260, 760, -4], [250, 1060, 6], [640, 590, 8], [380, 1140, 3]].forEach(([x, y, r], k) => { const t = txt(eq, x, y, EQ[k], 46, QUILL, 500); t.setAttribute('font-style', 'italic'); t.setAttribute('transform', `rotate(${r} ${x} ${y})`); t.setAttribute('opacity', .8); });
  return { N, eq };
}
const s0 = scene(true);
let prev = s0;
(function () {
  const O = OPENING(s0);
  tl.fromTo(O.eq, { opacity: .3 }, { opacity: 1, duration: .8, yoyo: true, repeat: 2, ease: 'sine.inOut', immediateRender: false }, 0);
  zoom(s0, 640, 860, 0, S[1], 1, 1.08);
  const pl = label(640, 1150, 'NEPTUNE', '#0b1f50', ACCENT, 52); showAt(pl, at(0, 'pen') - .1); hideAt(pl, S[1] - .1);
})();

// ------------------------------------------------ beats 1-3: Uranus misbehaves: ahead, then behind; an unseen tug
(function () {
  const g = scene(); field(g, 110, .5);
  sun(g, 150, 1000, 22);
  const R = 760, cx = 150, cy = 1000;
  const arc = el('path', { d: `M${cx + R * Math.cos(-1.35)},${cy + R * Math.sin(-1.35)} A${R},${R} 0 0 1 ${cx + R * Math.cos(-.15)},${cy + R * Math.sin(-.15)}`, fill: 'none', stroke: '#cfd5e6', 'stroke-width': 4, 'stroke-dasharray': '10 12', opacity: .7 }, g);
  const pred = el('g', {}, g); el('circle', { cx: 0, cy: 0, r: 30, fill: 'none', stroke: GOLD, 'stroke-width': 5, 'stroke-dasharray': '8 6' }, pred);
  const real = el('g', {}, g); uranus(real, 0, 0, 24);
  const A = { p: -1.25, d: 0 }, f = () => { const a = A.p, b = A.p + A.d; pred.setAttribute('transform', `translate(${(cx + R * Math.cos(a)).toFixed(1)} ${(cy + R * Math.sin(a)).toFixed(1)})`); real.setAttribute('transform', `translate(${(cx + R * Math.cos(b)).toFixed(1)} ${(cy + R * Math.sin(b)).toFixed(1)})`); }; f();
  lensZoom(prev, g, S[1] - .05, 640, 860);
  tl.to(A, { p: -.45, duration: D[1] + D[2] + D[3] + .3, ease: 'none', onUpdate: f }, S[1]);
  const yr = label(CX, 1120, 'URANUS · 1781', '#0b2a30', '#9fe6f0', 52); showAt(yr, S[1] + .2); hideAt(yr, at(1, 'then') - .1);
  const pl = label(330, 600, 'PREDICTED', '#3b2a10', GOLD, 44); showAt(pl, at(1, 'then')); hideAt(pl, S[4] - .1);
  tl.to(A, { d: .1, duration: .8, ease: 'power2.out', onUpdate: f }, at(1, 'misbehaved') - .1);
  interrupt('freeze', at(1, 'misbehaved') + .35, .55);
  // beat 2: ahead, then behind
  const ah = label(CX, 1120, 'AHEAD', '#0b2a30', '#9fe6f0', 56); showAt(ah, at(2, 'ahead') - .1); hideAt(ah, at(2, 'behind') - .15);
  tl.to(A, { d: -.12, duration: 1.2, ease: 'power1.inOut', onUpdate: f }, at(2, 'then') - .2);
  const bh = label(CX, 1120, 'BEHIND', '#3b1010', '#ff8a7a', 56); showAt(bh, at(2, 'behind') - .1); hideAt(bh, S[3] - .1);
  // beat 3: a pull from the dark
  const tug = el('g', {}, g); gsap.set(tug, { opacity: 0 });
  el('circle', { cx: 850, cy: 590, r: 80, fill: '#0a0a2a', stroke: ACCENT, 'stroke-width': 3, 'stroke-dasharray': '6 8' }, tug);
  txt(tug, 850, 622, '?', 90, ACCENT);
  const arrow = el('line', { x1: 790, y1: 640, x2: 720, y2: 700, stroke: ACCENT, 'stroke-width': 10, 'stroke-linecap': 'round' }, tug);
  tl.to(tug, { opacity: 1, duration: .4 }, at(3, 'unseen') - .2);
  const ul = label(CX, 1120, 'SOMETHING PULLING', '#0b1f50', ACCENT, 52); showAt(ul, at(3, 'tug') - .1); hideAt(ul, S[4] - .1);
  prev = g;
})();

// ------------------------------------------------ beats 4-6: Le Verrier's pages; Berlin aims; found within 1°
(function () {
  const g = scene();
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#1a1020' }, g);
  el('ellipse', { cx: 300, cy: 600, rx: 260, ry: 160, fill: '#ffb347', opacity: .18, filter: 'url(#glowBig)' }, g);
  const page = el('g', {}, g);
  el('rect', { x: 120, y: 560, width: 560, height: 580, rx: 8, fill: '#efe3c2', transform: 'rotate(-4 400 850)' }, page);
  const rows = ['ΔL = 0″.18 (1830)', 'ΔL = −0″.36 (1838)', 'mass ≈ 1/9300 M☉', 'a ≈ 36.15 AU', 'λ ≈ 326° 32′', '→ look HERE'];
  const rt = rows.map((r, k) => { const t = txt(page, 160, 640 + k * 82, r, 44, '#2a1a10', 600, 'start'); t.setAttribute('font-style', 'italic'); t.setAttribute('transform', 'rotate(-4 400 850)'); gsap.set(t, { opacity: 0 }); return t; });
  const chart = el('g', {}, g);
  el('rect', { x: 720, y: 620, width: 300, height: 300, rx: 8, fill: '#0d1030', stroke: QUILL, 'stroke-width': 3 }, chart);
  for (let k = 0; k < 18; k++) el('circle', { cx: 740 + rnd() * 260, cy: 640 + rnd() * 260, r: 2 + rnd() * 2, fill: '#fff' }, chart);
  const xm = el('path', { d: 'M850,750 l40,40 M890,750 l-40,40', stroke: '#ff6a5a', 'stroke-width': 8, 'stroke-linecap': 'round' }, chart);
  collapse(prev, g, S[4] - .02, 850, 590);
  rt.forEach((t, k) => tl.to(t, { opacity: 1, duration: .2 }, S[4] + .2 + k * .55));
  draw(xm, at(4, 'must') - .2, .5);
  const lv = label(400, 1150, 'LE VERRIER, 1846', '#2a1a10', QUILL, 48); showAt(lv, at(4, 'verrier') - .1); hideAt(lv, S[5] - .1);
  interrupt('shift', at(4, 'calculated') + .35, .9);
  // beat 5: an observatory refractor swings to the mark; at "Berlin" the eyepiece view
  const t = scene(); field(t, 160, .7);
  el('path', { d: 'M0,1190 L0,1060 Q540,940 1080,1060 L1080,1190 Z', fill: '#140f30' }, t);
  el('path', { d: 'M420,1190 L440,1010 L640,1010 L660,1190 Z', fill: '#2a2550' }, t);
  const tube = el('g', {}, t), ti = el('g', {}, tube);
  el('rect', { x: 540, y: 975, width: 440, height: 54, rx: 14, fill: '#c9a46a', stroke: '#7a5a2a', 'stroke-width': 4 }, ti);
  el('rect', { x: 940, y: 965, width: 60, height: 74, rx: 10, fill: '#b08a4a' }, ti);
  el('rect', { x: 500, y: 988, width: 60, height: 28, rx: 6, fill: '#7a5a2a' }, ti);
  whip(g, t, S[5] - .02, 1);
  tl.fromTo(tube, { rotation: -8, svgOrigin: '540 1002' }, { rotation: -42, svgOrigin: '540 1002', duration: 2.2, ease: 'power2.inOut', immediateRender: false }, S[5] + .1);
  const bd = label(CX, 600, 'SEPTEMBER 1846', '#3b2a10', GOLD, 52); showAt(bd, at(5, 'september') - .1); hideAt(bd, at(5, 'berlin') - .1);
  const view = el('g', {}, t); gsap.set(view, { opacity: 0 });
  el('circle', { cx: CX, cy: 820, r: 270, fill: '#05061a', stroke: '#c9a46a', 'stroke-width': 14 }, view);
  for (let k = 0; k < 40; k++) { const a = rnd() * 6.28, r = rnd() * 250; el('circle', { cx: CX + r * Math.cos(a), cy: 820 + r * Math.sin(a), r: 1.5 + rnd() * 2.5, fill: '#fff', opacity: .9 }, view); }
  tl.to(view, { opacity: 1, duration: .3 }, at(5, 'berlin') - .1);
  const bl = label(CX, 1130, 'BERLIN OBSERVATORY', '#1d1440', '#cfd5e6', 48); showAt(bl, at(5, 'berlin')); hideAt(bl, S[6] - .1);
  // beat 6: the predicted cross, and a blue dot beside it
  const x2 = el('path', { d: `M${CX - 40},780 l50,50 M${CX + 10},780 l-50,50`, stroke: '#ff6a5a', 'stroke-width': 8, 'stroke-linecap': 'round', opacity: 0 }, view);
  const nd = el('g', {}, view); el('circle', { cx: CX + 90, cy: 760, r: 30, fill: ACCENT, opacity: .4, filter: 'url(#glow)' }, nd); el('circle', { cx: CX + 90, cy: 760, r: 10, fill: '#9fc4ff' }, nd);
  const deg = el('circle', { cx: CX - 15, cy: 805, r: 140, fill: 'none', stroke: GOLD, 'stroke-width': 4, 'stroke-dasharray': '10 8', opacity: 0 }, view);
  gsap.set(nd, { opacity: 0 });
  tl.to(x2, { opacity: 1, duration: .2 }, S[6]);
  interrupt('black', at(6, 'found') - .45, .42);
  tl.to(nd, { opacity: 1, duration: .1 }, at(6, 'found') - .03); pop(nd, CX + 90, 760, at(6, 'found'), 0);
  tl.to(deg, { opacity: 1, duration: .3 }, at(6, 'degree') - .1);
  const dl = label(CX, 1130, 'WITHIN 1°', '#3b2a10', GOLD, 60); showAt(dl, at(6, 'degree')); hideAt(dl, S[7] - .1);
  prev = t;
})();

// ------------------------------------------------ beats 7-8: Newton's gravity; subtract the known tugs
(function () {
  const g = scene(); field(g, 100, .5);
  const P = [[160, 860, 'S'], [380, 700, 'J'], [560, 1010, 'Sa'], [720, 760, 'U'], [930, 900, 'N']];
  const web = el('g', {}, g);
  P.forEach((a, i) => P.forEach((b, j) => { if (j > i) el('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: '#7fb0ff', 'stroke-width': 3, opacity: .35 }, web); }));
  sun(g, 160, 860, 30);
  const J = el('g', {}, g); sphere(J, 380, 700, 44, ['#e8c08a', '#c98a5a', '#f3e2c4'], { bands: true, night: .4 });
  const Sa = el('g', {}, g); sphere(Sa, 560, 1010, 36, ['#e8cf9a', '#c9a46a', '#f3e2bc'], { bands: true, ring: '#e6d3a8', night: .4 });
  const U = el('g', {}, g); uranus(U, 720, 760, 30);
  const N = el('g', {}, g); neptune(N, 930, 900, 32); gsap.set(N, { opacity: 0 });
  lensZoom(prev, g, S[7] - .05, CX, 760);
  tl.fromTo(web, { opacity: 0 }, { opacity: 1, duration: .9, immediateRender: false }, S[7] + .2);
  const nl = label(CX, 600, 'EVERYTHING PULLS EVERYTHING', '#0b1f50', '#cfe0ff', 44); showAt(nl, at(7, 'newton') - .1); hideAt(nl, S[8] - .1);
  // beat 8: arrows on Uranus from Sun, Jupiter, Saturn fade; the leftover arrow points to Neptune
  const arr = (x2, y2, col) => el('line', { x1: 720, y1: 760, x2, y2, stroke: col, 'stroke-width': 9, 'stroke-linecap': 'round', opacity: 0 }, g);
  const a1 = arr(600, 800, GOLD), a2 = arr(620, 720, GOLD), a3 = arr(680, 860, GOLD), left = arr(830, 840, ACCENT);
  tl.to(web, { opacity: .25, duration: .4 }, S[8]);
  [a1, a2, a3].forEach((a, k) => { tl.to(a, { opacity: 1, duration: .2 }, S[8] + .2 + k * .25); tl.to(a, { opacity: 0, duration: .3 }, at(8, 'uranus') + k * .1); });
  tl.to(left, { opacity: 1, duration: .3 }, at(8, 'leftover') - .1);
  interrupt('freeze', at(8, 'leftover') + .45, .5);
  tl.to(N, { opacity: 1, duration: .4 }, at(8, 'culprit') - .2); pulse(N, 930, 900, at(8, 'culprit'), .2);
  const cl = label(CX, 1130, 'THE LEFTOVER TUG', '#0b1f50', ACCENT, 52); showAt(cl, at(8, 'leftover')); hideAt(cl, S[9] - .1);
  prev = g;
})();

// ------------------------------------------------ beats 9-10: Galileo's notebook, 1612; one degree = a little finger
(function () {
  const g = scene();
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#1a1020' }, g);
  el('ellipse', { cx: 540, cy: 820, rx: 460, ry: 300, fill: '#ffb347', opacity: .14, filter: 'url(#glowBig)' }, g);
  const pg = el('g', {}, g);
  el('rect', { x: 140, y: 580, width: 800, height: 540, rx: 8, fill: '#e9dcb8', transform: 'rotate(2 540 850)' }, pg);
  for (let k = 0; k < 4; k++) { const y = 680 + k * 110; el('circle', { cx: 400, cy: y, r: 16, fill: 'none', stroke: '#3a2a1a', 'stroke-width': 4 }, pg); [-90, -50, 50, 110].slice(0, 2 + (k % 3)).forEach(dx => el('circle', { cx: 400 + dx, cy: y, r: 5, fill: '#3a2a1a' }, pg)); }
  const odd = el('circle', { cx: 720, cy: 900, r: 5, fill: '#3a2a1a' }, pg);
  const ring = el('circle', { cx: 720, cy: 900, r: 40, fill: 'none', stroke: ACCENT, 'stroke-width': 6, opacity: 0 }, pg);
  whip(prev, g, S[9] - .02, -1);
  tl.to(ring, { opacity: 1, duration: .2 }, at(9, 'neptune') - .1); pop(ring, 720, 900, at(9, 'neptune') - .1, 0);
  const gl = label(720, 1010, 'NEPTUNE, 1612', '#0b1f50', ACCENT, 48); showAt(gl, at(9, 'neptune')); hideAt(gl, S[10] - .1);
  const st = label(CX, 610, 'LOGGED AS A STAR', '#2a1a10', QUILL, 48); showAt(st, at(9, 'star') - .2); hideAt(st, S[10] - .1);
  // beat 10: an outstretched arm and little finger against the sky
  const a = scene(); field(a, 180, .8);
  const arm = el('g', {}, a);
  el('path', { d: 'M-40,1190 L-40,1060 Q200,1020 460,980 L520,972 L540,1010 L470,1060 Q220,1110 60,1190 Z', fill: '#0a0818' }, arm);
  el('rect', { x: 500, y: 840, width: 34, height: 150, rx: 17, fill: '#0a0818' }, arm);
  el('rect', { x: 470, y: 960, width: 90, height: 70, rx: 24, fill: '#0a0818' }, arm);
  const br = el('g', {}, a); gsap.set(br, { opacity: 0 });
  el('line', { x1: 494, y1: 800, x2: 540, y2: 800, stroke: GOLD, 'stroke-width': 5 }, br); [494, 540].forEach(x => el('line', { x1: x, y1: 785, x2: x, y2: 815, stroke: GOLD, 'stroke-width': 5 }, br));
  txt(br, 517, 770, '1°', 56, GOLD);
  collapse(g, a, S[10] - .02, 720, 900);
  tl.to(br, { opacity: 1, duration: .3 }, at(10, 'finger') - .1);
  interrupt('freeze', at(10, 'finger') + .35, .5);
  const fl = label(CX, 620, 'LITTLE FINGER, ARM’S LENGTH', '#3b2a10', GOLD, 44); showAt(fl, at(10, 'little') - .1); hideAt(fl, S[11] - .1);
  prev = a;
})();

// ------------------------------------------------ beats 11-12 (climax): 165-year lap; one orbit done in 2011
(function () {
  const g = scene(); field(g, 120, .6);
  sun(g, CX, 860, 16);
  const RX = 430, RY = 250;
  el('ellipse', { cx: CX, cy: 860, rx: RX, ry: RY, fill: 'none', stroke: '#7fb0ff', 'stroke-width': 3, opacity: .35, 'stroke-dasharray': '8 10' }, g);
  const done = el('path', { d: `M${CX + RX},860 A${RX},${RY} 0 1 1 ${CX + RX - .01},859.9`, fill: 'none', stroke: ACCENT, 'stroke-width': 8, filter: 'url(#glowSm)' }, g);
  gsap.set(done, { opacity: 0 });
  const nw = el('g', {}, g), ni = el('g', {}, nw); neptune(ni, 0, 0, 30);
  const start = el('circle', { cx: CX + RX, cy: 860, r: 14, fill: GOLD }, g);
  const O = { a: 0 }, f = () => nw.setAttribute('transform', `translate(${(CX + RX * Math.cos(-O.a)).toFixed(1)} ${(860 + RY * Math.sin(-O.a)).toFixed(1)})`); f();
  lensZoom(prev, g, S[11] - .05, 517, 800);
  tl.to(O, { a: Math.PI * .7, duration: D[11] + .2, ease: 'none', onUpdate: f }, S[11]);
  const c = counter(CX, 620, at(11, 'takes') - .2, 1.1, 0, 165, { suf: ' years', sub: 'per lap', size: 100, color: ACCENT });
  hideAt(c, S[12] - .1);
  const l46 = label(820, 960, '1846', '#3b2a10', GOLD, 48); showAt(l46, S[11] + .3);
  // beat 12: fast-forward to the closed loop
  tl.set(done, { opacity: 1 }, S[12]);
  draw(done, S[12], at(12, 'one') - S[12] + .1, 'power1.in');
  tl.to(O, { a: Math.PI * 2, duration: at(12, 'one') - S[12] + .1, ease: 'power1.in', onUpdate: f }, S[12]);
  pulse(start, CX + RX, 860, at(12, 'one') + .05, .3);
  interrupt('freeze', at(12, 'one') + .55, .55);
  hideAt(l46, at(12, 'one') - .1);
  const l11 = label(730, 960, '1846 → 2011', '#0b1f50', ACCENT, 52); showAt(l11, at(12, 'one') + .05); hideAt(l11, S[13] - .1);
  const ol = label(CX, 620, 'ONE ORBIT', '#0b1f50', ACCENT, 60); showAt(ol, at(12, 'one')); hideAt(ol, S[13] - .1);
  prev = g;
})();

// ------------------------------------------------ beat 13: the same trick hunts a possible Planet Nine
(function () {
  const g = scene(); field(g, 120, .6);
  sun(g, 260, 860, 10);
  el('ellipse', { cx: 260, cy: 860, rx: 110, ry: 60, fill: 'none', stroke: '#7fb0ff', 'stroke-width': 2, opacity: .4 }, g);
  const tno = el('g', {}, g);
  for (let k = 0; k < 6; k++) { const rx = 300 + k * 40, ry = 90 + k * 8, rot = -12 + k * 5; el('ellipse', { cx: 260 + rx - 140, cy: 860, rx, ry, fill: 'none', stroke: '#cfd5e6', 'stroke-width': 3, opacity: .55, transform: `rotate(${rot} 260 860)` }, tno); }
  const p9 = el('ellipse', { cx: 520, cy: 860, rx: 470, ry: 260, fill: 'none', stroke: ACCENT, 'stroke-width': 5, 'stroke-dasharray': '18 14', transform: 'rotate(160 520 860)' }, g);
  const qm = txt(g, 240, 640, '?', 110, ACCENT); gsap.set([p9, qm], { opacity: 0 });
  collapse(prev, g, S[13] - .02, CX, 860);
  tl.to(p9, { opacity: .95, duration: .5 }, at(13, 'ninth') - .2); draw(p9, at(13, 'ninth') - .2, 1);
  tl.to(qm, { opacity: 1, duration: .3 }, at(13, 'unproven') - .2);
  const ul = label(CX, 1130, 'PLANET NINE: UNPROVEN', '#0b1f50', ACCENT, 48); showAt(ul, at(13, 'unproven') - .1); hideAt(ul, S[14] - .1);
  prev = g;
})();

// ------------------------------------------------ beat 14: back to the planet of pen and paper
(function () {
  const g = scene();
  const O = OPENING(g);
  whip(prev, g, S[14] - .02, 1);
  zoom(g, 640, 860, S[14], D[14] + .4, 1.06, 1.14);
})();
