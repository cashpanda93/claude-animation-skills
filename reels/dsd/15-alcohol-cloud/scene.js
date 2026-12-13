// 15 · Sagittarius B2, the cloud full of alcohol. Visual zone y 520-1170, centre (540, 850). Accent: chemical green.
// Tone: wonder at the chemistry. No drinking jokes, no glasses, no bottles of drink.
const CX = 540, CY = 850;
const ATOM = { C: ['#9aa0b5', 22], O: ['#ff5d5d', 20], H: ['#f4f6ff', 13] };
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function field(parent, n, op) { for (let k = 0; k < n; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (480 + rnd() * 720).toFixed(0), r: (.7 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: ((op || .6) * (.4 + rnd() * .6)).toFixed(2) }, parent); }
// ball-and-stick molecule; returns { g (plain wrapper), atoms: [elements], bonds: [elements] }
const ETHANOL = { a: [['C', 0, 0], ['C', 84, 0], ['O', 140, -48], ['H', 196, -30], ['H', -36, -54], ['H', -54, 28], ['H', 0, 62], ['H', 84, -64], ['H', 106, 58]], b: [[0, 1], [1, 2], [2, 3], [0, 4], [0, 5], [0, 6], [1, 7], [1, 8]] };
const SUGAR = { a: [['O', -60, -40], ['C', 0, 0], ['C', 84, 0], ['O', 130, -50], ['H', -110, -30], ['H', -10, 60], ['H', 30, -60], ['H', 110, 56]], b: [[0, 1], [1, 2], [2, 3], [0, 4], [1, 5], [1, 6], [2, 7]] };
function mol(parent, cx, cy, M, s) {
  const g = el('g', {}, parent), spin = el('g', {}, g), inner = el('g', { transform: `translate(${cx} ${cy}) scale(${s || 1})` }, spin);
  const bonds = M.b.map(([i, j]) => el('line', { x1: M.a[i][1], y1: M.a[i][2], x2: M.a[j][1], y2: M.a[j][2], stroke: '#d8dcef', 'stroke-width': 8, 'stroke-linecap': 'round' }, inner));
  const atoms = M.a.map(([t, x, y]) => { const a = el('g', {}, inner); el('circle', { cx: x, cy: y, r: ATOM[t][1] * 1.6, fill: ATOM[t][0], opacity: .25, filter: 'url(#soft)' }, a); el('circle', { cx: x, cy: y, r: ATOM[t][1], fill: ATOM[t][0] }, a); el('circle', { cx: x - ATOM[t][1] * .35, cy: y - ATOM[t][1] * .35, r: ATOM[t][1] * .3, fill: '#fff', opacity: .5 }, a); return a; });
  return { g, atoms, bonds, spin };
}
function cloud(parent, cx, cy, w, h, n, cols) {
  const g = el('g', {}, parent);
  for (let k = 0; k < n; k++) el('ellipse', { cx: cx + (rnd() - .5) * w, cy: cy + (rnd() - .5) * h, rx: 60 + rnd() * 160, ry: 40 + rnd() * 100, fill: cols[k % cols.length], opacity: .12 + rnd() * .16, filter: 'url(#glowBig)' }, g);
  for (let k = 0; k < 10; k++) el('path', { d: `M${cx - w / 2 + rnd() * 200},${cy + (rnd() - .5) * h} q${120 + rnd() * 200},${(rnd() - .5) * 160} ${300 + rnd() * 300},${(rnd() - .5) * 120}`, fill: 'none', stroke: '#07051a', 'stroke-width': 18 + rnd() * 30, opacity: .45, 'stroke-linecap': 'round', filter: 'url(#soft)' }, g);
  return g;
}
function sparks(parent, cx, cy, w, h, n) { const g = el('g', {}, parent); for (let k = 0; k < n; k++) el('circle', { cx: cx + (rnd() - .5) * w, cy: cy + (rnd() - .5) * h, r: 2 + rnd() * 3, fill: rnd() < .6 ? ACCENT : '#fff', opacity: .8, filter: 'url(#glowSm)' }, g); return g; }

// ------------------------------------------------ OPENING: the cloud glowing beside the galactic core, molecules sparkling
function OPENING(g) {
  field(g, 200, .8);
  el('ellipse', { cx: 900, cy: 600, rx: 360, ry: 220, fill: '#fff0c8', opacity: .45, filter: 'url(#glowBig)' }, g);
  for (let k = 0; k < 90; k++) el('circle', { cx: 900 + (rnd() - .5) * 420, cy: 600 + (rnd() - .5) * 240, r: 1 + rnd() * 2.2, fill: '#fff6dc', opacity: .9 }, g);
  rays(g, 900, 600, { col: '#fff0c8', n: 10, len: 1000, op: .2 });
  cloud(g, 480, 900, 820, 460, 22, ['#7a3cff', '#2fbf8f', '#c23cff', '#3c6bff']);
  const sp = sparks(g, 480, 900, 760, 420, 46);
  const M = mol(g, 470, 900, ETHANOL, 1.25);
  return { sp, M };
}
const s0 = scene(true);
let prev = s0;
(function () {
  const O = OPENING(s0);
  tl.fromTo(O.sp, { opacity: .4 }, { opacity: 1, duration: .5, yoyo: true, repeat: 5, ease: 'sine.inOut', immediateRender: false }, 0);
  tl.fromTo(O.M.spin, { rotation: -8, svgOrigin: '470 900' }, { rotation: 8, svgOrigin: '470 900', duration: S[1], ease: 'sine.inOut', immediateRender: false }, 0);
  zoom(s0, 480, 900, 0, S[1], 1, 1.08);
  const al = label(480, 1110, 'ALCOHOL MOLECULES', '#14301a', ACCENT, 48); showAt(al, at(0, 'alcohol') - .15); hideAt(al, S[1] - .1);
})();

// ------------------------------------------------ beats 1-3: where it is; a star nursery; ~150 light-years wide
(function () {
  const g = scene(); field(g, 120, .6);
  const gal = el('g', {}, g);
  el('ellipse', { cx: CX, cy: 850, rx: 90, ry: 90, fill: '#fff0c8', opacity: .7, filter: 'url(#glowBig)' }, gal);
  for (let k = 0; k < 420; k++) { const arm = k % 2, t = rnd() * 3.6, rr = 40 + t * 90, a = t * 1.2 + arm * Math.PI; el('circle', { cx: CX + rr * Math.cos(a) + (rnd() - .5) * 26, cy: 850 + rr * .62 * Math.sin(a) + (rnd() - .5) * 20, r: .8 + rnd() * 2, fill: rnd() < .7 ? '#cfd8ff' : '#ffe2b0', opacity: .7 }, gal); }
  const sunX = CX + 270, sunY = 850 + 150;
  const you = el('circle', { cx: sunX, cy: sunY, r: 10, fill: GOLD }, g);
  const path = el('line', { x1: sunX, y1: sunY, x2: CX + 18, y2: 850 + 8, stroke: ACCENT, 'stroke-width': 5, 'stroke-dasharray': '10 10' }, g);
  const tgt = el('circle', { cx: CX + 18, cy: 858, r: 30, fill: 'none', stroke: ACCENT, 'stroke-width': 5 }, g);
  gsap.set(tgt, { opacity: 0 });
  lensZoom(prev, g, S[1] - .05, 480, 900);
  tl.fromTo(gal, { rotation: 0, svgOrigin: `${CX} 850` }, { rotation: 10, svgOrigin: `${CX} 850`, duration: D[1] + .4, ease: 'none', immediateRender: false }, S[1]);
  const yl = label(sunX - 20, sunY + 70, 'US', '#3b2a10', GOLD, 48); showAt(yl, S[1] + .2); hideAt(yl, S[2] - .1);
  draw(path, at(1, 'sagittarius'), 1); tl.set(tgt, { opacity: 1 }, at(1, 'sagittarius') + .9); pop(tgt, CX + 18, 858, at(1, 'sagittarius') + .9, 0);
  const c = counter(CX, 620, at(1, 'twenty') - .3, 1, 0, 26000, { suf: ' ly', sub: 'from Earth', size: 96, color: ACCENT });
  hideAt(c, S[2] - .1);
  // beat 2: nursery: filaments, young stars ignite
  const n = scene(); field(n, 120, .6);
  cloud(n, CX, 860, 1000, 600, 18, ['#7a3cff', '#c23cff', '#3c6bff', '#2fbf8f']);
  const ys = []; [[300, 760], [620, 700], [760, 980], [420, 1020], [880, 800]].forEach(([x, y]) => { const s = el('g', {}, n); el('circle', { cx: x, cy: y, r: 40, fill: '#bfe0ff', opacity: .5, filter: 'url(#glowBig)' }, s); el('circle', { cx: x, cy: y, r: 7, fill: '#fff' }, s); gsap.set(s, { opacity: 0 }); ys.push(s); });
  whip(g, n, S[2] - .02, 1);
  ys.forEach((s, k) => { tl.to(s, { opacity: 1, duration: .15 }, at(2, 'forming') - .2 + k * .16); });
  const nl = label(CX, 1120, 'NEW STARS FORMING', '#1d1440', '#bfe0ff', 48); showAt(nl, at(2, 'stars') - .3); hideAt(nl, S[3] - .1);
  // beat 3: a scale bar across the cloud
  const bar = el('g', {}, n); gsap.set(bar, { opacity: 0 });
  const bl = el('line', { x1: 110, y1: 640, x2: 930, y2: 640, stroke: GOLD, 'stroke-width': 6 }, bar);
  [110, 930].forEach(x => el('line', { x1: x, y1: 610, x2: x, y2: 670, stroke: GOLD, 'stroke-width': 6 }, bar));
  tl.set(bar, { opacity: 1 }, S[3]); draw(bl, S[3], .9);
  zoom(n, CX, 860, S[3], D[3] + .2, 1, .9);
  const c2 = counter(CX, 1060, at(3, 'hundred') - .3, 1, 0, 150, { pre: '~', suf: ' light-years', sub: 'across', size: 96, color: GOLD });
  hideAt(c2, S[4] - .1);
  prev = n;
})();

// ------------------------------------------------ beats 4-5: ethanol assembles; dozens more, even a sugar
(function () {
  const g = scene(); field(g, 80, .5);
  cloud(g, CX, 860, 1000, 600, 10, ['#7a3cff', '#2fbf8f']);
  const M = mol(g, 470, 880, ETHANOL, 1.9);
  lensZoom(prev, g, S[4] - .05, CX, 860);
  M.atoms.forEach((a, k) => tl.fromTo(a, { x: (rnd() - .5) * 600, y: (rnd() - .5) * 500, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: .6, ease: 'power3.out', immediateRender: false }, at(4, 'ethanol') - .75 + k * .04));
  M.bonds.forEach(b => { gsap.set(b, { opacity: 0 }); tl.to(b, { opacity: 1, duration: .2 }, at(4, 'ethanol') - .05); });
  tl.fromTo(M.spin, { rotation: 0, svgOrigin: '470 880' }, { rotation: 14, svgOrigin: '470 880', duration: D[4] + .2, ease: 'none', immediateRender: false }, S[4]);
  const f = label(CX, 600, 'C₂H₅OH · ETHANOL', '#14301a', ACCENT, 52); showAt(f, at(4, 'ethanol')); hideAt(f, S[5] - .1);
  const hs = label(CX, 1120, 'SAME AS IN HAND SANITISER', '#1d1440', '#fff', 48); showAt(hs, at(4, 'hand') - .2); hideAt(hs, S[5] - .1);
  interrupt('freeze', at(4, 'ethanol') + .6, .6);
  // beat 5: many small molecules swirl; a sugar is picked out
  const s = scene(); field(s, 80, .5);
  cloud(s, CX, 860, 1000, 600, 10, ['#3c6bff', '#c23cff']);
  const swirl = el('g', {}, s);
  for (let k = 0; k < 26; k++) { const a = k / 26 * Math.PI * 2, r = 170 + (k % 3) * 90; const m = mol(swirl, CX + r * Math.cos(a), 860 + r * .7 * Math.sin(a), k % 2 ? ETHANOL : SUGAR, .32); }
  const sug = mol(s, CX, 860, SUGAR, 1.3);
  const ring = el('circle', { cx: CX, cy: 860, r: 170, fill: 'none', stroke: ACCENT, 'stroke-width': 5, opacity: 0 }, s);
  whip(g, s, S[5] - .02, 1);
  tl.fromTo(swirl, { rotation: 0, svgOrigin: `${CX} 860` }, { rotation: 50, svgOrigin: `${CX} 860`, duration: D[5] + .3, ease: 'none', immediateRender: false }, S[5]);
  tl.to(ring, { opacity: 1, duration: .2 }, at(5, 'sugar') - .1); pop(ring, CX, 860, at(5, 'sugar') - .1, 0);
  const sl = label(CX, 1120, 'A SIMPLE SUGAR', '#14301a', ACCENT, 52); showAt(sl, at(5, 'sugar') - .05); hideAt(sl, S[6] - .1);
  prev = s;
})();

// ------------------------------------------------ beats 6-9: no test tube; spinning molecules broadcast; barcodes; 1975 match
(function () {
  const g = scene(); field(g, 160, .7);
  el('ellipse', { cx: 760, cy: 700, rx: 300, ry: 180, fill: '#fff0c8', opacity: .35, filter: 'url(#glowBig)' }, g);
  const tube = el('g', {}, g);
  el('path', { d: 'M500,620 L500,1000 A40,40 0 0 0 580,1000 L580,620 Z', fill: '#cfe8ff', opacity: .18, stroke: '#e6f2ff', 'stroke-width': 5 }, tube);
  el('rect', { x: 488, y: 608, width: 104, height: 18, rx: 6, fill: '#e6f2ff', opacity: .8 }, tube);
  el('path', { d: 'M504,900 L504,1000 A36,36 0 0 0 576,1000 L576,900 Z', fill: ACCENT, opacity: .5 }, tube);
  lensZoom(prev, g, S[6] - .05, CX, 860);
  tl.to(tube, { scale: .04, svgOrigin: '540 860', duration: .9, ease: 'power2.in' }, at(6, 'nobody') + .2);
  tl.to(tube, { opacity: 0, duration: .2 }, at(6, 'tube') + .2);
  const nl = label(CX, 1120, '~26,000 LIGHT-YEARS AWAY', '#1d1440', '#fff', 48); showAt(nl, at(6, 'nobody')); hideAt(nl, S[7] - .1);
  // beat 7: spinning molecule emits radio rings
  const r = scene(); field(r, 80, .5);
  const M = mol(r, CX, 860, ETHANOL, 1.2);
  const rings = []; for (let k = 0; k < 4; k++) rings.push(el('circle', { cx: CX + 40, cy: 860, r: 60, fill: 'none', stroke: ACCENT, 'stroke-width': 5, opacity: 0 }, r));
  collapse(g, r, S[7] - .02, CX, 860);
  tl.fromTo(M.spin, { rotation: 0, svgOrigin: `${CX + 50} 850` }, { rotation: 540, svgOrigin: `${CX + 50} 850`, duration: D[7] + .3, ease: 'none', immediateRender: false }, S[7]);
  rings.forEach((c, k) => tl.fromTo(c, { attr: { r: 80 }, opacity: .9 }, { attr: { r: 420 }, opacity: 0, duration: 1.2, ease: 'power1.out', immediateRender: false }, at(7, 'radio') - .3 + k * .35));
  const rw = label(CX, 600, 'RADIO WAVES', '#14301a', ACCENT, 52); showAt(rw, at(7, 'radio')); hideAt(rw, S[8] - .1);
  // beat 8: the spectrum as a barcode
  const b = scene(); field(b, 60, .4);
  el('line', { x1: 90, y1: 1040, x2: 930, y2: 1040, stroke: '#cfd5e6', 'stroke-width': 4 }, b);
  txt(b, CX, 1110, 'FREQUENCY →', 48, '#cfd5e6');
  const xs = [140, 175, 260, 300, 312, 420, 455, 530, 610, 640, 700, 790, 820, 880];
  const lines = xs.map((x, k) => el('rect', { x: x - 5, y: 640 + (k % 3) * 40, width: 10, height: 400 - (k % 3) * 40, fill: '#e6f2ff' }, b));
  lines.forEach(l => gsap.set(l, { scaleY: 0, svgOrigin: '0 1040' }));
  whip(r, b, S[8] - .02, 1);
  lines.forEach((l, k) => tl.to(l, { scaleY: 1, svgOrigin: '0 1040', duration: .25, ease: 'power2.out' }, S[8] + .2 + k * .12));
  const bc = label(CX, 590, 'ETHANOL’S BARCODE', '#1d1440', '#fff', 48); showAt(bc, at(8, 'barcode') - .1); hideAt(bc, S[9] - .1);
  interrupt('shift', at(8, 'barcode') + .25, .9);
  // beat 9: lab barcode vs sky barcode under a radio dish: they match
  const d = scene(); field(d, 140, .7);
  el('path', { d: 'M0,1190 L0,1120 Q540,1080 1080,1120 L1080,1190 Z', fill: '#0c0a26' }, d);
  const dish = el('g', {}, d);
  el('path', { d: 'M300,1000 Q440,1100 580,1000 Z', fill: '#d6d9e8' }, dish); el('rect', { x: 430, y: 1040, width: 20, height: 90, fill: '#9aa0b5' }, dish); el('line', { x1: 440, y1: 1045, x2: 470, y2: 930, stroke: '#9aa0b5', 'stroke-width': 4 }, dish);
  const row = (y, col) => { const g2 = el('g', {}, d); xs.forEach(x => el('rect', { x: x - 5, y, width: 10, height: 70, fill: col }, g2)); return g2; };
  const lab = row(600, '#cfd5e6'), sky = row(720, ACCENT);
  const tl1 = label(250, 560, 'LAB', '#1d1440', '#cfd5e6', 48), tl2 = label(250, 830, 'SKY', '#14301a', ACCENT, 48);
  lensZoom(b, d, S[9] - .05, CX, 860);
  tl.fromTo(sky, { x: 140 }, { x: 0, duration: 1.2, ease: 'power2.inOut', immediateRender: false }, S[9] + .2);
  showAt(tl1, S[9] + .1); showAt(tl2, S[9] + .1); hideAt(tl1, S[10] - .1); hideAt(tl2, S[10] - .1);
  const mt = label(760, 960, 'MATCH · 1975', '#14301a', ACCENT, 52); showAt(mt, at(9, 'barcode') - .05); hideAt(mt, S[10] - .1);
  pulse(sky, CX, 755, at(9, 'barcode'), .1);
  interrupt('black', S[10] - .12, .4);
  prev = d;
})();

// ------------------------------------------------ beats 10-11: freezing space; icy dust grains are the kitchens
(function () {
  const g = scene(); field(g, 100, .5);
  const grains = [];
  for (let k = 0; k < 9; k++) { const x = 120 + (k % 3) * 300 + rnd() * 80, y = 620 + Math.floor(k / 3) * 190 + rnd() * 40, s = 20 + rnd() * 24; const gr = el('g', {}, g); let d = ''; for (let i = 0; i < 7; i++) { const a = i / 7 * 6.28, rr = s * (.75 + rnd() * .5); d += (i ? 'L' : 'M') + (x + rr * Math.cos(a)).toFixed(1) + ',' + (y + rr * Math.sin(a)).toFixed(1); } el('path', { d: d + 'Z', fill: '#3a3550', stroke: '#e6f2ff', 'stroke-width': 4 }, gr); grains.push(gr); }
  collapse(prev, g, S[10] - .02, CX, 860);
  grains.forEach((gr, k) => tl.fromTo(gr, { x: 0, y: 0 }, { x: 30 + k * 4, y: -20 + k * 3, duration: D[10] + .3, ease: 'none', immediateRender: false }, S[10]));
  const fr = label(CX, 1130, 'COLDER THAN −230 °C', '#1d1440', '#cfe8ff', 52); showAt(fr, at(10, 'freezing') - .1); hideAt(fr, S[11] - .1);
  // beat 11: one grain close up: atoms land, bond, warm, and float free
  const k2 = scene(); field(k2, 60, .4);
  el('path', { d: 'M160,1080 L260,940 L480,900 L700,930 L900,1000 L940,1120 L600,1170 L240,1160 Z', fill: '#2e2a48', stroke: '#e6f2ff', 'stroke-width': 8 }, k2);
  const warm = el('ellipse', { cx: 560, cy: 1020, rx: 360, ry: 140, fill: ACCENT, opacity: 0, filter: 'url(#glowBig)' }, k2);
  const pts = [[380, 900], [460, 882], [540, 880], [610, 892]];
  const at_ = pts.map(([x, y], k) => el('circle', { cx: x, cy: y, r: k === 3 ? 20 : 22, fill: k === 3 ? '#ff5d5d' : '#9aa0b5' }, k2));
  const bd = pts.slice(1).map(([x, y], k) => el('line', { x1: pts[k][0], y1: pts[k][1], x2: x, y2: y, stroke: '#d8dcef', 'stroke-width': 8, opacity: 0 }, k2));
  const grp = el('g', {}, k2); at_.forEach(a => grp.appendChild(a)); bd.forEach(b => grp.insertBefore(b, grp.firstChild));
  lensZoom(g, k2, S[11] - .05, CX, 860);
  at_.forEach((a, k) => tl.fromTo(a, { y: -340 - k * 30, opacity: 0 }, { y: 0, opacity: 1, duration: .5, ease: 'bounce.out', immediateRender: false }, at(11, 'atoms') - .1 + k * .2));
  bd.forEach(b => tl.to(b, { opacity: 1, duration: .2 }, at(11, 'link') - .05));
  tl.to(warm, { opacity: .6, duration: .4 }, at(11, 'warmed') - .2);
  tl.to(grp, { y: -260, duration: 1, ease: 'power2.out' }, at(11, 'warmed'));
  const kl = label(CX, 600, 'ICE GRAINS: CHEMISTRY LABS', '#1d1440', '#cfe8ff', 48); showAt(kl, at(11, 'icy') - .1); hideAt(kl, at(11, 'warmed'));
  prev = k2;
})();

// ------------------------------------------------ beat 12: a coin vs a 4 km cloud
(function () {
  const g = scene(); field(g, 120, .6);
  const sky = cloud(g, CX, 760, 1100, 300, 14, ['#7a3cff', '#2fbf8f', '#c23cff']);
  const city = el('g', {}, g);
  let x = 0; while (x < 1080) { const w = 40 + rnd() * 70, h = 60 + rnd() * 170; el('rect', { x, y: 1120 - h, width: w, height: h, fill: '#120f30' }, city); for (let i = 0; i < 4; i++) el('rect', { x: x + 8 + rnd() * (w - 20), y: 1120 - h + 10 + rnd() * (h - 20), width: 8, height: 10, fill: '#ffd27a', opacity: .7 }, city); x += w + 4; }
  el('rect', { x: 0, y: 1120, width: 1080, height: 70, fill: '#0a0820' }, g);
  const coin = el('g', {}, g); el('ellipse', { cx: 160, cy: 1150, rx: 36, ry: 14, fill: GOLD }, coin); el('ellipse', { cx: 160, cy: 1146, rx: 36, ry: 14, fill: '#ffe08a' }, coin);
  const span = el('line', { x1: 40, y1: 640, x2: 920, y2: 640, stroke: GOLD, 'stroke-width': 5, 'stroke-dasharray': '14 10' }, g);
  gsap.set(sky, { opacity: 0 });
  whip(prev, g, S[12] - .02, -1);
  const cl = label(260, 1060, 'SOLAR SYSTEM', '#3b2a10', GOLD, 48); showAt(cl, at(12, 'coin') - .1); pulse(coin, 160, 1150, at(12, 'coin'), .2);
  tl.to(sky, { opacity: 1, duration: .8 }, at(12, 'cloud') - .2); draw(span, at(12, 'span') - .2, .9);
  const c = counter(CX, 760, at(12, 'four') - .3, .9, 0, 4, { suf: ' km', sub: 'of cloud', size: 104, color: GOLD });
  interrupt('freeze', at(12, 'four') + .45, .55);
  hideAt(c, S[13] - .1); hideAt(cl, S[13] - .1);
  prev = g;
})();

// ------------------------------------------------ beats 13-14 (climax): steps toward life; how far? unknown
(function () {
  const g = scene(); field(g, 100, .6);
  cloud(g, CX, 900, 1000, 500, 10, ['#2fbf8f', '#7a3cff']);
  const chain = el('g', {}, g), nodes = [], links = [];
  for (let k = 0; k < 11; k++) { const x = 200 + k * 64, y = 1100 - k * 44 + Math.sin(k) * 18; nodes.push([x, y]); }
  nodes.forEach(([x, y], k) => { if (k) links.push(el('line', { x1: nodes[k - 1][0], y1: nodes[k - 1][1], x2: x, y2: y, stroke: ACCENT, 'stroke-width': 7, opacity: 0 }, chain)); });
  const dots = nodes.map(([x, y], k) => { const d = el('circle', { cx: x, cy: y, r: k % 3 === 2 ? 18 : 15, fill: k % 3 === 2 ? '#ff5d5d' : '#cfd5e6', opacity: 0 }, chain); return d; });
  const halo = el('path', { d: 'M' + nodes.map(p => p.join(',')).join(' L'), fill: 'none', stroke: ACCENT, 'stroke-width': 30, opacity: 0, filter: 'url(#glow)' }, chain);
  collapse(prev, g, S[13] - .02, CX, 900);
  dots.forEach((d, k) => tl.to(d, { opacity: 1, duration: .15 }, S[13] + .1 + k * .2));
  links.forEach((l, k) => tl.to(l, { opacity: 1, duration: .15 }, S[13] + .25 + k * .2));
  tl.to(halo, { opacity: .5, duration: .5 }, at(13, 'chemistry'));
  const lf = label(CX, 600, 'STEPS TOWARD LIFE', '#14301a', ACCENT, 52); showAt(lf, at(13, 'chemistry') - .05); hideAt(lf, S[14] - .1);
  // beat 14: the chain fades into the dark; unknown
  tl.to(chain, { opacity: .15, duration: 1.2 }, S[14]);
  const q = el('text', { x: 820, y: 800, 'text-anchor': 'middle', fill: '#fff', 'font-size': 260, 'font-family': 'Inter Tight', 'font-weight': 800, opacity: 0, filter: 'url(#glowSm)' }, g); q.textContent = '?';
  tl.to(q, { opacity: .85, duration: .3 }, at(14, 'no') - .1); pop(q, 820, 720, at(14, 'no') - .1, .2);
  tl.to(q, { opacity: 0, duration: .2 }, S[15] - .15);
  prev = g;
})();

// ------------------------------------------------ beat 15: back to the cloud
(function () {
  const g = scene();
  const O = OPENING(g);
  lensZoom(prev, g, S[15] - .05, 820, 720);
  zoom(g, 480, 900, S[15], D[15] + .4, 1.08, 1.16);
  tl.fromTo(O.sp, { opacity: .5 }, { opacity: 1, duration: .5, yoyo: true, repeat: 4, immediateRender: false }, S[15]);
})();
