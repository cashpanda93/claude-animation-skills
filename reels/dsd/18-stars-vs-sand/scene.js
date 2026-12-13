// 18 · More stars than grains of sand? Visual zone y 520-1170, centre (540, 850). Accent: starlight violet.
const CX = 540, CY = 850;
const SAND = '#e8c48a';
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function field(parent, n, op, y0, h) { for (let k = 0; k < n; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: ((y0 || 480) + rnd() * (h || 720)).toFixed(0), r: (.7 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: ((op || .6) * (.4 + rnd() * .6)).toFixed(2) }, parent); }
function spiral(parent, cx, cy, s, n) {
  const g = el('g', {}, parent);
  el('ellipse', { cx, cy, rx: 90 * s, ry: 90 * s, fill: '#fff0c8', opacity: .55, filter: 'url(#glowBig)' }, g);
  for (let k = 0; k < (n || 500); k++) { const arm = k % 2, t = rnd() * 3.6, rr = (30 + t * 95) * s, a = t * 1.25 + arm * Math.PI; el('circle', { cx: (cx + rr * Math.cos(a) + (rnd() - .5) * 26 * s).toFixed(1), cy: (cy + rr * .8 * Math.sin(a) + (rnd() - .5) * 20 * s).toFixed(1), r: (.7 + rnd() * 1.8).toFixed(1), fill: rnd() < .7 ? '#dcd2ff' : '#ffe2b0', opacity: .75 }, g); }
  return g;
}
function minigal(parent, x, y, s) { const t = rnd(), col = t < .4 ? '#ffd9a0' : t < .7 ? '#c9b8ff' : '#9fd0ff'; const g = el('g', { transform: `rotate(${(rnd() * 180).toFixed(0)} ${x} ${y})` }, parent); el('ellipse', { cx: x, cy: y, rx: s * (1 + rnd()), ry: s * (.35 + rnd() * .5), fill: col, opacity: .8, filter: 'url(#soft)' }, g); el('circle', { cx: x, cy: y, r: s * .3, fill: '#fff', opacity: .9 }, g); return g; }
function hand(parent) { // silhouette arm from bottom-left, fingertip at ~(560, 860)
  const g = el('g', {}, parent);
  el('path', { d: 'M-40,1190 L-40,1080 Q220,1010 480,920 L540,890 L572,912 L520,960 Q260,1090 80,1190 Z', fill: '#0a0818' }, g);
  el('ellipse', { cx: 556, cy: 884, rx: 22, ry: 16, fill: '#0a0818' }, g);
  return g;
}

// ------------------------------------------------ OPENING: a night beach glittering up into the Milky Way
function OPENING(g) {
  const band = el('g', { transform: 'rotate(-28 540 760)' }, g);
  el('ellipse', { cx: 540, cy: 760, rx: 820, ry: 120, fill: '#c9b8ff', opacity: .28, filter: 'url(#glowBig)' }, band);
  for (let k = 0; k < 360; k++) el('circle', { cx: (rnd() * 1600 - 260).toFixed(0), cy: (760 + (rnd() - .5) * 220 * rnd()).toFixed(0), r: (.6 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: (.4 + rnd() * .6).toFixed(2) }, band);
  field(g, 220, .8, 480, 520);
  el('path', { d: 'M0,1190 L0,1010 Q300,980 560,1000 T1080,990 L1080,1190 Z', fill: '#3a2c22' }, g);
  const grains = el('g', {}, g);
  for (let k = 0; k < 420; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (1010 + rnd() * 180).toFixed(0), r: (.8 + rnd() * 1.8).toFixed(1), fill: rnd() < .8 ? SAND : '#fff3d6', opacity: (.4 + rnd() * .6).toFixed(2) }, grains);
  el('path', { d: 'M0,1010 Q300,980 560,1000 T1080,990', fill: 'none', stroke: '#9fd0ff', 'stroke-width': 3, opacity: .35 }, g);
  return grains;
}
const s0 = scene(true);
let prev = s0;
(function () {
  const gr = OPENING(s0);
  tl.fromTo(gr, { opacity: .6 }, { opacity: 1, duration: .45, yoyo: true, repeat: 5, ease: 'sine.inOut', immediateRender: false }, 0);
  zoom(s0, CX, 900, 0, S[1], 1.08, 1);
  const a = label(300, 940, 'GRAINS', '#3b2a10', SAND, 48), b = label(760, 620, 'STARS', '#241a40', ACCENT, 48);
  showAt(a, at(0, 'grains') - .1); showAt(b, at(0, 'stars') - .1); hideAt(a, S[1] - .1); hideAt(b, S[1] - .1);
})();

// ------------------------------------------------ beats 1-3: let's count; the Milky Way; one per second
(function () {
  const g = scene(); field(g, 120, .6);
  const box = el('g', {}, g);
  el('rect', { x: 290, y: 720, width: 500, height: 220, rx: 40, fill: '#1d1650', stroke: ACCENT, 'stroke-width': 5 }, box);
  el('circle', { cx: 540, cy: 690, r: 34, fill: ACCENT }, box);
  lensZoom(prev, g, S[1] - .05, CX, 1000);
  const c = counter(CX, 830, S[1] + .1, 1.6, 0, 9999, { size: 120, color: '#fff' });
  pop(box, CX, 830, S[1] + .02, .1);
  hideAt(c, S[2] - .1);
  // beat 2: the Milky Way from above
  const m = scene(); field(m, 80, .5);
  const sp = spiral(m, CX, 860, 1.05, 700);
  whip(g, m, S[2] - .02, 1);
  tl.fromTo(sp, { rotation: 0, svgOrigin: `${CX} 860` }, { rotation: 16, svgOrigin: `${CX} 860`, duration: D[2] + D[3] + .3, ease: 'none', immediateRender: false }, S[2]);
  const ml = label(CX, 1130, '100–400 BILLION STARS', '#241a40', ACCENT, 52); showAt(ml, at(2, 'billion') - .2); hideAt(ml, S[3] - .1);
  interrupt('freeze', at(2, 'billion') + .45, .55);
  // beat 3: a clock spins while stars tick off
  const clock = el('g', {}, m); gsap.set(clock, { opacity: 0 });
  el('circle', { cx: CX, cy: 860, r: 170, fill: '#0e0a2a', opacity: .85, stroke: '#cfd5e6', 'stroke-width': 6 }, clock);
  for (let k = 0; k < 12; k++) el('rect', { x: CX - 4, y: 700, width: 8, height: 24, fill: '#cfd5e6', transform: `rotate(${k * 30} ${CX} 860)` }, clock);
  const hand1 = el('rect', { x: CX - 5, y: 740, width: 10, height: 122, rx: 5, fill: GOLD }, clock), hand2 = el('rect', { x: CX - 7, y: 780, width: 14, height: 82, rx: 7, fill: '#fff' }, clock);
  tl.to(clock, { opacity: 1, duration: .25 }, S[3]);
  tl.fromTo(hand1, { rotation: 0, svgOrigin: `${CX} 860` }, { rotation: 2160, svgOrigin: `${CX} 860`, duration: D[3] + .2, ease: 'none', immediateRender: false }, S[3]);
  tl.fromTo(hand2, { rotation: 0, svgOrigin: `${CX} 860` }, { rotation: 300, svgOrigin: `${CX} 860`, duration: D[3] + .2, ease: 'none', immediateRender: false }, S[3]);
  const yl = label(CX, 1130, '~3,000–13,000 YEARS', '#3b2a10', GOLD, 52); showAt(yl, at(3, 'thousands') - .1); hideAt(yl, S[4] - .1);
  prev = m;
})();

// ------------------------------------------------ beats 4-7: how many galaxies? a sand grain of sky; 10,000; hundreds of billions
(function () {
  const g = scene(); field(g, 80, .5);
  const many = el('g', {}, g); for (let k = 0; k < 70; k++) minigal(many, rnd() * 1080, 520 + rnd() * 660, 6 + rnd() * 14);
  const mw = spiral(g, CX, 860, .25, 180);
  collapse(prev, g, S[4] - .02, CX, 860);
  tl.fromTo(many, { opacity: 0 }, { opacity: 1, duration: 1, immediateRender: false }, S[4] + .2);
  tl.fromTo(mw, { scale: 3.5, svgOrigin: `${CX} 860` }, { scale: 1, svgOrigin: `${CX} 860`, duration: D[4] + .2, ease: 'power2.out', immediateRender: false }, S[4]);
  // beat 5: a hand holds a grain up to the sky
  const h = scene(); field(h, 220, .8);
  hand(h);
  const grain = el('g', {}, h); el('circle', { cx: 566, cy: 866, r: 18, fill: SAND, opacity: .45, filter: 'url(#glow)' }, grain); el('circle', { cx: 566, cy: 866, r: 5, fill: '#fff3d6' }, grain);
  const ring = el('rect', { x: 536, y: 806, width: 60, height: 44, fill: 'none', stroke: ACCENT, 'stroke-width': 4, opacity: 0 }, h);
  whip(g, h, S[5] - .02, -1);
  tl.to(ring, { opacity: 1, duration: .2 }, at(5, 'patch') - .1);
  pulse(grain, 566, 866, at(5, 'grain'), .25);
  const al = label(CX, 640, 'ONE SAND GRAIN, ARM’S LENGTH', '#3b2a10', SAND, 44); showAt(al, at(5, 'sand') - .1); hideAt(al, S[6] - .1);
  interrupt('shift', at(5, 'arm') - .1, .8);
  // beat 6: lens into the patch: a deep field packed with galaxies
  const d = scene();
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#03020c' }, d);
  const deep = el('g', {}, d); for (let k = 0; k < 260; k++) minigal(deep, rnd() * 1080, 500 + rnd() * 680, 3 + rnd() * rnd() * 22);
  lensZoom(h, d, S[6] - .05, 566, 828);
  const c = counter(CX, 640, at(6, 'ten') - .2, 1, 0, 10000, { suf: ' galaxies', sub: 'Hubble Ultra Deep Field', size: 92, color: ACCENT });
  hideAt(c, S[7] - .1);
  // beat 7: tile the whole sky
  const t = scene(); field(t, 60, .4);
  const sky = el('g', {}, t);
  el('circle', { cx: CX, cy: 860, r: 300, fill: '#0b0830', stroke: ACCENT, 'stroke-width': 3, opacity: .9 }, sky);
  const tiles = [];
  for (let i = -6; i <= 6; i++) for (let j = -6; j <= 6; j++) { const x = CX + i * 44, y = 860 + j * 44; if ((x - CX) ** 2 + (y - 860) ** 2 > 280 * 280) continue; const tile = el('g', {}, sky); el('rect', { x: x - 19, y: y - 19, width: 38, height: 38, fill: '#1b1450', stroke: '#6f5bd0', 'stroke-width': 1.5 }, tile); for (let q = 0; q < 4; q++) el('circle', { cx: x - 14 + rnd() * 28, cy: y - 14 + rnd() * 28, r: 1.5, fill: '#ffe2b0' }, tile); gsap.set(tile, { opacity: 0 }); tiles.push(tile); }
  collapse(d, t, S[7] - .02, CX, 860);
  tiles.forEach((tile, k) => tl.to(tile, { opacity: 1, duration: .1 }, S[7] + .1 + (k / tiles.length) * 1.8));
  const c2 = counter(CX, 1150, at(7, 'hundreds') - .2, 1, 0, 200, { suf: ' billion+', sub: 'galaxies (estimate)', size: 80, color: '#fff' });
  interrupt('freeze', at(7, 'billions') + .4, .5);
  hideAt(c2, S[8] - .1);
  prev = t;
})();

// ------------------------------------------------ beats 8-9: multiply; a 1 and twenty-two zeros
(function () {
  const g = scene(); field(g, 80, .5);
  const a = el('g', {}, g); spiral(a, 250, 860, .55, 220);
  const x1 = txt(g, 470, 890, '×', 120, '#fff');
  const b = el('g', {}, g); for (let k = 0; k < 40; k++) el('circle', { cx: 690 + (rnd() - .5) * 220, cy: 860 + (rnd() - .5) * 220, r: 2 + rnd() * 3, fill: '#fff', filter: rnd() < .3 ? 'url(#glowSm)' : null }, b);
  const l1 = label(250, 1120, 'GALAXIES', '#241a40', ACCENT, 48), l2 = label(690, 1120, 'STARS EACH', '#3b2a10', '#ffe2b0', 48);
  gsap.set([a, x1, b], { opacity: 0 });
  lensZoom(prev, g, S[8] - .05, CX, 860);
  tl.to(a, { opacity: 1, duration: .3 }, at(8, 'galaxies') - .2); showAt(l1, at(8, 'galaxies') - .1);
  tl.to(x1, { opacity: 1, duration: .2 }, at(8, 'times') - .1);
  tl.to(b, { opacity: 1, duration: .3 }, at(8, 'stars') - .1); showAt(l2, at(8, 'stars'));
  hideAt(l1, S[9] - .1); hideAt(l2, S[9] - .1);
  // beat 9: digit tiles: a 1 and 22 zeros
  const z = scene(); field(z, 60, .4);
  const tiles = [];
  for (let k = 0; k < 23; k++) { const col = k % 8, row = Math.floor(k / 8), x = 140 + col * 104, y = 660 + row * 150; const t = el('g', {}, z); el('rect', { x: x - 44, y: y - 62, width: 88, height: 118, rx: 14, fill: k ? '#1d1650' : ACCENT }, t); txt(t, x, y + 32, k ? '0' : '1', 96, k ? '#fff' : '#120a30'); gsap.set(t, { opacity: 0 }); tiles.push(t); }
  interrupt('black', at(9, 'twenty') - .45, .42);
  whip(g, z, S[9] - .02, 1);
  tl.set(tiles[0], { opacity: 1 }, at(9, 'one') - .05); pop(tiles[0], 140, 658, at(9, 'one') - .05, 0);
  tiles.slice(1).forEach((t, k) => tl.set(t, { opacity: 1 }, at(9, 'twenty') + k * .05));
  const zl = label(CX, 1150, '≈ 10 SEXTILLION STARS', '#241a40', ACCENT, 48); showAt(zl, at(9, 'zeros') + .1); hideAt(zl, S[10] - .1);
  prev = z;
})();

// ------------------------------------------------ beats 10-11 (climax): beach sand 7.5 quintillion; stars win 1,000 : 1
(function () {
  const g = scene(); field(g, 120, .6);
  const glb = el('g', {}, g); sphere(glb, CX, 880, 270, ['#2f7dff', '#3fd28f'], { spots: 6, night: .5, haloCol: '#3d8bff', haloOp: .4 });
  const coast = el('g', {}, g);
  for (let k = 0; k < 8; k++) { const a = rnd() * 6.28, r = 60 + rnd() * 170; el('ellipse', { cx: CX + r * Math.cos(a), cy: 880 + r * Math.sin(a), rx: 40 + rnd() * 60, ry: 20 + rnd() * 40, fill: 'none', stroke: SAND, 'stroke-width': 5, opacity: .9, 'stroke-dasharray': '4 6' }, coast); }
  gsap.set(coast, { opacity: 0 });
  collapse(prev, g, S[10] - .02, CX, 880);
  tl.to(coast, { opacity: 1, duration: .6 }, at(10, 'beach') - .1);
  const c = counter(CX, 600, at(10, 'seven') - .25, 1, 0, 7.5, { dec: 1, suf: ' quintillion', sub: 'grains of beach sand', size: 84, color: SAND });
  hideAt(c, S[11] - .1);
  // beat 11: a balance: one grain vs a thousand stars
  const b = scene(); field(b, 80, .5);
  el('path', { d: `M${CX - 40},1150 L${CX + 40},1150 L${CX},760 Z`, fill: '#3a3550' }, b);
  const beam = el('g', {}, b);
  el('rect', { x: CX - 360, y: 750, width: 720, height: 16, rx: 8, fill: '#cfd5e6' }, beam);
  const panL = el('g', {}, beam), panR = el('g', {}, beam);
  el('path', { d: `M${CX - 430},880 L${CX - 290},880 L${CX - 320},920 L${CX - 400},920 Z`, fill: '#cfd5e6' }, panL); el('line', { x1: CX - 360, y1: 758, x2: CX - 360, y2: 880, stroke: '#cfd5e6', 'stroke-width': 3 }, panL);
  el('circle', { cx: CX - 360, cy: 872, r: 6, fill: SAND }, panL);
  el('path', { d: `M${CX + 290},880 L${CX + 430},880 L${CX + 400},920 L${CX + 320},920 Z`, fill: '#cfd5e6' }, panR); el('line', { x1: CX + 360, y1: 758, x2: CX + 360, y2: 880, stroke: '#cfd5e6', 'stroke-width': 3 }, panR);
  const heap = el('g', {}, panR); for (let k = 0; k < 120; k++) el('circle', { cx: CX + 360 + (rnd() - .5) * 120 * (1 - rnd() * .5), cy: 874 - rnd() * rnd() * 90, r: 1.5 + rnd() * 2, fill: rnd() < .5 ? '#fff' : ACCENT }, heap);
  whip(g, b, S[11] - .02, -1);
  tl.fromTo(beam, { rotation: 0, svgOrigin: `${CX} 758` }, { rotation: 14, svgOrigin: `${CX} 758`, duration: .8, ease: 'back.out(2)', immediateRender: false }, at(11, 'thousand') - .1);
  const r1 = label(CX - 300, 640, '1 GRAIN', '#3b2a10', SAND, 48), r2 = label(CX + 250, 1100, '1,000+ STARS', '#241a40', ACCENT, 52);
  showAt(r1, S[11] + .3); showAt(r2, at(11, 'thousand'));
  interrupt('freeze', at(11, 'thousand') + .45, .55);
  hideAt(r1, S[12] - .1); hideAt(r2, S[12] - .1);
  prev = b;
})();

// ------------------------------------------------ beats 12-13: rough estimates; sand into stars
(function () {
  const g = scene(); field(g, 100, .5);
  const n1 = txt(g, CX, 760, '~10²² STARS', 96, ACCENT), n2 = txt(g, CX, 920, '~7.5×10¹⁸ GRAINS', 80, SAND);
  lensZoom(prev, g, S[12] - .05, CX, 860);
  [n1, n2].forEach((n, k) => tl.fromTo(n, { x: -12 }, { x: 12, duration: .08, repeat: 13, yoyo: true, ease: 'steps(1)', immediateRender: false }, at(12, 'rough') - .1 + k * .1));
  const rl = label(CX, 1100, 'EITHER COULD BE 10× OFF', '#1d1440', '#fff', 48); showAt(rl, at(12, 'possibly') - .1); hideAt(rl, S[13] - .1);
  // beat 13: grains fall from a hand and become stars
  const h = scene(); field(h, 120, .6);
  const arm = el('g', { transform: 'translate(260 -260)' }, h); hand(arm);
  const ps = [];
  for (let k = 0; k < 60; k++) { const p = el('circle', { cx: 790 + (rnd() - .5) * 30, cy: 620, r: 3, fill: SAND, opacity: 0 }, h); ps.push(p); }
  collapse(g, h, S[13] - .02, CX, 860);
  ps.forEach((p, k) => { const t0 = S[13] + .2 + (k % 30) * .1, x = 680 + rnd() * 260, y = 760 + rnd() * 380; tl.set(p, { opacity: 1 }, t0); tl.to(p, { attr: { cx: x, cy: y }, duration: .9, ease: 'power2.in' }, t0); tl.to(p, { attr: { r: 4.5 }, fill: '#fff', duration: .3 }, t0 + .9); });
  const sl = label(330, 1100, 'THE SKY HAS MORE', '#241a40', ACCENT, 52); showAt(sl, at(13, 'sky') - .1); hideAt(sl, S[14] - .1);
  prev = h;
})();

// ------------------------------------------------ beat 14: back to the beach and the stars
(function () {
  const g = scene();
  const gr = OPENING(g);
  whip(prev, g, S[14] - .02, 1);
  zoom(g, CX, 900, S[14], D[14] + .4, 1.0, 1.08);
  tl.fromTo(gr, { opacity: .6 }, { opacity: 1, duration: .45, yoyo: true, repeat: 5, ease: 'sine.inOut', immediateRender: false }, S[14]);
})();
