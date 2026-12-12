// 14 · The star that could swallow Saturn's orbit. Visual zone y 520-1170, centre (540, 850). Accent: supergiant red.
const CX = 540, CY = 850;
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function field(parent, n, op) { for (let k = 0; k < n; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (480 + rnd() * 720).toFixed(0), r: (.7 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: ((op || .6) * (.4 + rnd() * .6)).toFixed(2) }, parent); }
function clipC(parent, cx, cy, r) { const id = 'k' + Math.floor(rnd() * 1e9), c = el('clipPath', { id }, parent); el('circle', { cx, cy, r }, c); return el('g', { 'clip-path': `url(#${id})` }, parent); }
// a boiling red supergiant: radial gradient body, convection cells, soft fuzzy limb
function giant(parent, cx, cy, r) {
  const g = el('g', {}, parent), id = 'rg' + Math.floor(rnd() * 1e9);
  const rg = el('radialGradient', { id, cx: .45, cy: .42, r: .6 }, g);
  [[0, '#ffd27a'], [.35, '#ff8a4d'], [.75, '#e0362e'], [1, '#7a1020']].forEach(([o, c]) => el('stop', { offset: o, 'stop-color': c }, rg));
  el('circle', { cx, cy, r: r * 1.12, fill: ACCENT, opacity: .35, filter: 'url(#glowBig)' }, g);
  el('circle', { cx, cy, r: r * 1.03, fill: '#ff6a4d', opacity: .35, filter: 'url(#soft)' }, g);
  el('circle', { cx, cy, r, fill: `url(#${id})` }, g);
  const cells = clipC(g, cx, cy, r);
  for (let k = 0; k < 34; k++) el('circle', { cx: cx + (rnd() - .5) * 2 * r, cy: cy + (rnd() - .5) * 2 * r, r: r * (.08 + rnd() * .14), fill: rnd() < .5 ? '#ffb070' : '#a01e28', opacity: .28, filter: 'url(#soft)' }, cells);
  return g;
}
function saturn(parent, cx, cy, r) { const g = el('g', {}, parent); sphere(g, cx, cy, r, ['#e8cf9a', '#c9a46a', '#f3e2bc'], { bands: true, ring: '#e6d3a8', night: .4 }); return g; }

// ------------------------------------------------ OPENING: the giant's limb reaching past ringed Saturn
function OPENING(g) {
  field(g, 140, .7);
  const G = giant(g, 300, 980, 560);
  saturn(g, 900, 640, 46);
  el('path', { d: 'M640,1190 Q760,820 1080,560', fill: 'none', stroke: '#ffd9a0', 'stroke-width': 3, opacity: .45, 'stroke-dasharray': '6 12' }, g);
  rays(g, 300, 980, { col: '#ffb070', n: 10, len: 1100, op: .2, from: -80, spread: 120 });
  return G;
}
const s0 = scene(true);
let prev = s0;
(function () {
  const G = OPENING(s0);
  tl.fromTo(G, { scale: .97, svgOrigin: '300 980' }, { scale: 1.03, svgOrigin: '300 980', duration: 1.4, yoyo: true, repeat: 1, ease: 'sine.inOut', immediateRender: false }, 0);
  zoom(s0, 700, 800, 0, S[1], 1, 1.07);
  const sl = label(880, 760, 'SATURN', '#2a1a10', '#e8cf9a', 48); showAt(sl, at(0, 'saturn') - .1); hideAt(sl, S[1] - .1);
})();

// ------------------------------------------------ beats 1-2: name it; 19,000 light-years away in a red cluster
(function () {
  const g = scene(); field(g, 160, .7);
  const hold = el('g', {}, g); giant(hold, CX, 840, 230);
  lensZoom(prev, g, S[1] - .05, 300, 980);
  tl.fromTo(hold, { scale: .05, svgOrigin: `${CX} 840` }, { scale: 1, svgOrigin: `${CX} 840`, duration: 1.6, ease: 'expo.inOut', immediateRender: false }, S[1]);
  const rs = label(CX, 1130, 'RED SUPERGIANT', '#3b1010', ACCENT, 52); showAt(rs, at(1, 'red') - .1); hideAt(rs, S[2] - .1);
  // beat 2: Milky Way band with dust; the cluster glows red
  const m = scene(); field(m, 220, .8);
  const band = el('g', { transform: 'rotate(-24 540 850)' }, m);
  el('ellipse', { cx: 540, cy: 850, rx: 900, ry: 150, fill: '#c9b8ff', opacity: .2, filter: 'url(#glowBig)' }, band);
  for (let k = 0; k < 12; k++) el('ellipse', { cx: rnd() * 1080, cy: 850 + (rnd() - .5) * 90, rx: 60 + rnd() * 140, ry: 14 + rnd() * 20, fill: '#0a0620', opacity: .6, filter: 'url(#soft)' }, band);
  const cl = el('g', {}, m);
  for (let k = 0; k < 26; k++) { const a = rnd() * 6.28, rr = rnd() * 70; el('circle', { cx: 700 + rr * Math.cos(a), cy: 760 + rr * Math.sin(a), r: 3 + rnd() * 5, fill: rnd() < .8 ? ACCENT : '#ffd27a', filter: 'url(#glowSm)' }, cl); }
  const ring = el('circle', { cx: 700, cy: 760, r: 110, fill: 'none', stroke: ACCENT, 'stroke-width': 4 }, m);
  whip(g, m, S[2] - .02, 1);
  pop(ring, 700, 760, at(2, 'nineteen') - .2, 0);
  const c = counter(CX, 1080, at(2, 'nineteen') - .25, 1, 0, 19000, { suf: ' ly', sub: 'away, in a cluster of red giants', size: 96, color: '#ffb3a8' });
  hideAt(c, S[3] - .1);
  prev = m;
})();

// ------------------------------------------------ beats 3-4: swap it for the Sun; the planets vanish inside
(function () {
  const g = scene(); field(g, 120, .6);
  const AU = 49, K = .45;
  const orbits = [['MERCURY', .39, '#b9a58f', 7], ['VENUS', .72, '#f0d7a0', 10], ['EARTH', 1, '#3d8bff', 10], ['MARS', 1.52, '#ff7a5a', 8], ['JUPITER', 5.2, '#e8c08a', 22], ['SATURN', 9.54, '#e8cf9a', 18]];
  const star = el('g', {}, g);
  const body = el('circle', { cx: CX, cy: CY, r: 8, fill: '#ffd560' }, star);
  const glow = el('circle', { cx: CX, cy: CY, r: 16, fill: ACCENT, opacity: .5, filter: 'url(#glowBig)' }, star);
  star.insertBefore(glow, body);
  const pl = orbits.map(([n, au, col, pr], k) => { const rx = au * AU, a = [2.2, .6, 4.1, 1.4, 5.2, .35][k]; el('ellipse', { cx: CX, cy: CY, rx, ry: rx * K, fill: 'none', stroke: '#b5bde6', 'stroke-width': 2.5, opacity: .55 }, g); const p = el('circle', { cx: CX + rx * Math.cos(a), cy: CY + rx * K * Math.sin(a), r: pr, fill: col }, g); return { rx, p, n }; });
  g.appendChild(star);   // the star draws over the inner orbits as it grows
  const satRing = el('ellipse', { cx: CX, cy: CY, rx: 9.54 * AU, ry: 9.54 * AU * K, fill: 'none', stroke: GOLD, 'stroke-width': 5, opacity: 0 }, g);
  const R = { v: 8 }, up = () => { body.setAttribute('r', R.v.toFixed(1)); glow.setAttribute('r', (R.v * 1.25 + 10).toFixed(1)); const t = Math.min(1, R.v / 40); body.setAttribute('fill', t < 1 ? '#ffb347' : ACCENT); pl.forEach(o => o.p.setAttribute('opacity', R.v > o.rx * .98 ? 0 : 1)); }; up();
  collapse(prev, g, S[3] - .02, CX, CY);
  tl.to(R, { v: 14, duration: 1, onUpdate: up }, at(3, 'put'));
  tl.to(satRing, { opacity: .95, duration: .3, yoyo: true, repeat: 3 }, at(3, 'saturn') - .1);
  const steps = [['mercury', 24], ['venus', 40], ['earth', 54], ['mars', 82], ['jupiter', 270], ['inside', 492]];
  steps.forEach(([w, v], k) => tl.to(R, { v, duration: k < 5 ? .35 : .7, ease: 'power2.out', onUpdate: up }, at(4, w) - .05));
  const lbl = []; steps.slice(0, 5).forEach(([w], k) => { const l = label(CX, 1130, orbits[k][0] + ' · GONE', '#3b1010', '#ffb3a8', 48); showAt(l, at(4, w)); hideAt(l, (k < 4 ? at(4, steps[k + 1][0]) : at(4, 'inside')) - .08); });
  const ins = label(CX, 600, 'ALL INSIDE', '#3b1010', ACCENT, 60); showAt(ins, at(4, 'inside') + .1); hideAt(ins, S[5] - .1);
  interrupt('freeze', at(4, 'inside') + .55, .6);
  prev = g;
})();

// ------------------------------------------------ beats 5-6: light needs ~3 hours to cross; 10 billion Suns
(function () {
  const g = scene();
  const G = el('g', {}, g); giant(G, CX, 850, 380);
  const pulse_ = el('circle', { cx: CX - 380, cy: 850, r: 16, fill: '#fff', filter: 'url(#glowSm)' }, g);
  const trail = el('line', { x1: CX - 380, y1: 850, x2: CX - 380, y2: 850, stroke: '#fff', 'stroke-width': 5, opacity: .8 }, g);
  whip(prev, g, S[5] - .02, -1);
  tl.to(pulse_, { attr: { cx: CX + 380 }, duration: D[5] + .1, ease: 'none' }, S[5]);
  tl.to(trail, { attr: { x2: CX + 380 }, duration: D[5] + .1, ease: 'none' }, S[5]);
  const c = counter(CX, 620, at(5, 'three') - .4, 1, 0, 2.8, { dec: 1, suf: ' hours', sub: 'for light to cross', size: 96, color: '#fff' });
  hideAt(c, S[6] - .1);
  // beat 6: suns pour in
  const v = scene(); field(v, 90, .5);
  const V = el('g', {}, v); giant(V, CX, 900, 260);
  const suns = []; for (let k = 0; k < 60; k++) { const a = rnd() * 6.28, r0 = 420 + rnd() * 200; suns.push([el('circle', { cx: CX + r0 * Math.cos(a), cy: 900 + r0 * Math.sin(a) * .75, r: 5, fill: '#ffd560', filter: 'url(#glowSm)', opacity: 0 }, v), k]); }
  lensZoom(g, v, S[6] - .05, CX, 850);
  suns.forEach(([s, k]) => { const t0 = S[6] + .1 + (k % 20) * .1; tl.set(s, { opacity: 1 }, t0); tl.to(s, { attr: { cx: CX, cy: 900 }, opacity: 0, duration: .9, ease: 'power2.in' }, t0); });
  const c2 = counter(CX, 600, at(6, 'ten') - .2, 1, 0, 10, { suf: ' billion', sub: 'Suns would fit inside', size: 100, color: '#ffd560' });
  hideAt(c2, S[7] - .1);
  prev = v;
})();

// ------------------------------------------------ beats 7-9: not with a ruler; brightness + colour; cool + bright = huge
(function () {
  const g = scene();
  const G = el('g', {}, g); giant(G, CX, 1900, 1150);
  const rul = el('g', {}, g);
  el('rect', { x: 240, y: 640, width: 600, height: 70, rx: 8, fill: '#ffd27a' }, rul);
  for (let k = 0; k <= 20; k++) el('rect', { x: 250 + k * 29, y: 640, width: 4, height: k % 5 ? 24 : 44, fill: '#3b2a10' }, rul);
  lensZoom(prev, g, S[7] - .05, CX, 900);
  tl.to(rul, { scale: .06, svgOrigin: '540 675', duration: .9, ease: 'power2.in' }, at(7, 'not') - .1);
  tl.to(rul, { opacity: 0, duration: .2 }, at(7, 'ruler') + .2);
  // beat 8: two gauges
  const m = scene(); field(m, 60, .4);
  const gauge = (x, name, col, frac) => { el('rect', { x: x - 70, y: 620, width: 140, height: 440, rx: 22, fill: '#140f3c', stroke: '#5a6080', 'stroke-width': 3 }, m); const f = el('rect', { x: x - 70, y: 1060, width: 140, height: 0, rx: 22, fill: col }, m); txt(m, x, 1120, name, 44, '#fff'); return [f, frac]; };
  const [b, bf] = gauge(330, 'BRIGHTNESS', '#ffd560', .95), [t, tf] = gauge(750, 'TEMPERATURE', ACCENT, .3);
  whip(g, m, S[8] - .02, 1);
  tl.to(b, { attr: { y: 1060 - 440 * bf, height: 440 * bf }, duration: .8, ease: 'power2.out' }, at(8, 'brightness') - .3);
  tl.to(t, { attr: { y: 1060 - 440 * tf, height: 440 * tf }, duration: .8, ease: 'power2.out' }, at(8, 'cool') - .2);
  const hi = label(330, 580, 'HUGE', '#3b2a10', '#ffd560', 48), lo = label(750, 900, 'COOL ~3,200 °C', '#3b1010', '#ffb3a8', 44);
  showAt(hi, at(8, 'brightness')); showAt(lo, at(8, 'cool') + .3); hideAt(hi, S[9] - .1); hideAt(lo, S[9] - .1);
  interrupt('shift', at(8, 'glows') - .1, .9);
  // beat 9: same brightness: small hot star vs huge cool one
  const s = scene(); field(s, 80, .5);
  el('circle', { cx: 230, cy: 860, r: 70, fill: '#bcd4ff', opacity: .5, filter: 'url(#glowBig)' }, s); el('circle', { cx: 230, cy: 860, r: 34, fill: '#eaf2ff' }, s);
  const big = el('g', {}, s); giant(big, 700, 860, 300);
  collapse(m, s, S[9] - .02, CX, 860);
  tl.fromTo(big, { scale: .2, svgOrigin: '700 860' }, { scale: 1, svgOrigin: '700 860', duration: .9, ease: 'back.out(1.4)', immediateRender: false }, at(9, 'enormous') - .4);
  const sb = label(CX, 1130, 'SAME LIGHT OUTPUT', '#1d1440', '#fff', 48); showAt(sb, at(9, 'bright') - .1); hideAt(sb, S[10] - .1);
  prev = s;
})();

// ------------------------------------------------ beats 10-11: the catch; no sharp edge
(function () {
  const g = scene(); field(g, 100, .5);
  const G = el('g', {}, g); giant(G, CX, 860, 250);
  const rings = [210, 280, 330].map((r, k) => el('circle', { cx: CX, cy: 860, r, fill: 'none', stroke: k === 2 ? ACCENT : '#ffd9a0', 'stroke-width': 4, 'stroke-dasharray': '14 12', opacity: 0 }, g));
  lensZoom(prev, g, S[10] - .05, 700, 860);
  rings.forEach((r, k) => tl.to(r, { opacity: .9, duration: .1, yoyo: true, repeat: 5, ease: 'steps(1)' }, at(10, 'distance') + k * .25));
  tl.to(G, { scale: 1.2, svgOrigin: `${CX} 860`, duration: .1, yoyo: true, repeat: 5, ease: 'steps(1)' }, at(10, 'uncertain') - .2);
  interrupt('freeze', at(10, 'uncertain') + .45, .55);
  const un = label(CX, 600, 'SIZE: UNCERTAIN', '#3b1010', ACCENT, 52); showAt(un, at(10, 'catch')); hideAt(un, S[11] - .1);
  // beat 11: the fuzzy, shedding limb
  const f = scene();
  const L = el('g', {}, f); giant(L, -200, 860, 760);
  const puffs = []; for (let k = 0; k < 40; k++) { const y = 540 + rnd() * 620, x = 540 + rnd() * 80; puffs.push([el('circle', { cx: x, cy: y, r: 14 + rnd() * 30, fill: rnd() < .5 ? '#ff8a6b' : '#c0483e', opacity: .3, filter: 'url(#soft)' }, f), k]); }
  whip(g, f, S[11] - .02, 1);
  puffs.forEach(([p, k]) => tl.fromTo(p, { x: 0, opacity: .45 }, { x: 260 + (k % 7) * 40, opacity: 0, duration: 2.6, ease: 'power1.out', immediateRender: false }, S[11] + (k % 10) * .12));
  const ne = label(780, 1120, 'NO SHARP EDGE', '#3b1010', '#ffb3a8', 52); showAt(ne, at(11, 'edge') - .2); hideAt(ne, S[12] - .1);
  prev = f;
})();

// ------------------------------------------------ beats 12-13 (climax): bead vs a 20 m ball; Earth a speck
(function () {
  const g = scene(); field(g, 100, .6);
  el('rect', { x: 0, y: 1110, width: 1080, height: 80, fill: '#140f3c' }, g);
  const bld = el('g', {}, g);
  el('rect', { x: 70, y: 760, width: 150, height: 350, fill: '#1e1a4a', stroke: '#5a6080', 'stroke-width': 3 }, bld);
  for (let r = 0; r < 6; r++) for (let c = 0; c < 3; c++) el('rect', { x: 88 + c * 44, y: 780 + r * 55, width: 26, height: 30, fill: '#ffd27a', opacity: rnd() < .6 ? .8 : .2 }, bld);
  txt(g, 145, 740, '6 FLOORS', 36, '#cfd5e6', 700);
  const bead = el('g', {}, g); el('circle', { cx: 300, cy: 1100, r: 22, fill: '#ffd560', opacity: .5, filter: 'url(#glow)' }, bead); el('circle', { cx: 300, cy: 1100, r: 6, fill: '#fff3c0' }, bead);
  const bl = label(300, 1040, 'SUN · 1 cm', '#3b2a10', '#ffd560', 40);
  const ball = el('g', {}, g); giant(ball, 720, 860, 300);
  gsap.set(ball, { opacity: 0 });
  collapse(prev, g, S[12] - .02, 300, 1100);
  showAt(bl, at(12, 'bead') - .1); pulse(bead, 300, 1100, at(12, 'bead'), .3);
  tl.set(ball, { opacity: 1 }, at(12, 'twenty') - .1);
  tl.fromTo(ball, { scale: .02, svgOrigin: '720 1160' }, { scale: 1, svgOrigin: '720 1160', duration: .9, ease: 'back.out(1.3)', immediateRender: false }, at(12, 'twenty') - .1);
  interrupt('black', at(12, 'twenty') - .5, .42);
  const c = counter(720, 620, at(12, 'twenty') - .05, .8, 0, 20, { suf: ' m', sub: 'wide', size: 100, color: '#ffb3a8' });
  hideAt(c, S[13] - .1); hideAt(bl, S[13] - .1);
  // beat 13: Earth, a speck of dust
  const d = scene();
  const beam = el('path', { d: 'M1080,470 L1080,620 L300,1190 L120,1190 Z', fill: ACCENT, opacity: .14, filter: 'url(#soft)' }, d);
  for (let k = 0; k < 40; k++) el('circle', { cx: 300 + rnd() * 700, cy: 560 + rnd() * 600, r: 1 + rnd() * 2, fill: '#ffd9c0', opacity: .5 }, d);
  const sp = el('g', {}, d); el('circle', { cx: 560, cy: 860, r: 18, fill: '#7fbfff', opacity: .4, filter: 'url(#glow)' }, sp); el('circle', { cx: 560, cy: 860, r: 4, fill: '#cfe8ff' }, sp);
  lensZoom(g, d, S[13] - .05, 720, 860);
  const el_ = label(560, 960, 'EARTH · 0.09 mm', '#0a2a40', '#7fd0ff', 48); showAt(el_, at(13, 'speck') - .1); hideAt(el_, S[14] - .1);
  prev = d;
})();

// ------------------------------------------------ beat 14: live fast, die bright
(function () {
  const g = scene(); field(g, 140, .6);
  const G = el('g', {}, g); giant(G, CX, 860, 260);
  const core = el('circle', { cx: CX, cy: 860, r: 20, fill: '#fff', opacity: 0, filter: 'url(#glow)' }, g);
  const shock = el('circle', { cx: CX, cy: 860, r: 20, fill: 'none', stroke: '#fff3d6', 'stroke-width': 14, opacity: 0, filter: 'url(#glowSm)' }, g);
  whip(prev, g, S[14] - .02, 1);
  tl.to(G, { scale: .08, svgOrigin: `${CX} 860`, duration: .5, ease: 'power3.in' }, at(14, 'supernova') - .55);
  tl.set(core, { opacity: 1 }, at(14, 'supernova') - .05);
  flash(at(14, 'supernova'), '#fff', .8);
  tl.fromTo(shock, { attr: { r: 20 }, opacity: 1 }, { attr: { r: 520 }, opacity: 0, duration: 1.6, ease: 'power2.out', immediateRender: false }, at(14, 'supernova'));
  const sn = label(CX, 1130, 'SUPERNOVA (LIKELY)', '#3b2a10', '#fff3d6', 48); showAt(sn, at(14, 'supernova') + .15); hideAt(sn, S[15] - .1);
  prev = g;
})();

// ------------------------------------------------ beat 15: back to the giant beside Saturn
(function () {
  const g = scene();
  OPENING(g);
  collapse(prev, g, S[15] - .02, CX, 860);
  zoom(g, 700, 800, S[15], D[15] + .4, 1.07, 1.14);
})();
