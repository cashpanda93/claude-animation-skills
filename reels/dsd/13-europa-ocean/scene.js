// 13 · Europa's hidden ocean. Visual zone y 520-1170, centre (540, 850). Accent: Europa's rust-red cracks, warming to the vents.
const CX = 540, CY = 850;
const OCEAN = '#2a7bff';
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function field(parent, n, op) { for (let k = 0; k < n; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (480 + rnd() * 720).toFixed(0), r: (.7 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: ((op || .6) * (.4 + rnd() * .6)).toFixed(2) }, parent); }
function clip(parent, shape) { const id = 'k' + Math.floor(rnd() * 1e9), c = el('clipPath', { id }, parent); el(shape[0], shape[1], c); return el('g', { 'clip-path': `url(#${id})` }, parent); }
function jupiter(parent, cx, cy, r) {
  const g = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 1.08, fill: '#ffcf9a', opacity: .25, filter: 'url(#glowBig)' }, g);
  const b = clip(g, ['circle', { cx, cy, r }]);
  el('circle', { cx, cy, r, fill: '#e9c9a0' }, b);
  [['#c98a5a', -.62, .12], ['#f3e2c4', -.42, .1], ['#b8754a', -.22, .14], ['#f6ead6', 0, .12], ['#c4855a', .18, .16], ['#eedac0', .4, .1], ['#a96a44', .58, .1]].forEach(([c, y, h]) => el('rect', { x: cx - r, y: cy + y * r, width: 2 * r, height: h * r, fill: c, opacity: .85 }, b));
  el('ellipse', { cx: cx + r * .3, cy: cy + r * .3, rx: r * .16, ry: r * .09, fill: '#b5533a', opacity: .9 }, b);
  el('ellipse', { cx: cx - r * .55, cy: cy + r * .05, rx: r * .95, ry: r * 1.2, fill: '#0c0830', opacity: .6 }, b);
  return g;
}
function europa(parent, cx, cy, r, o) {
  o = o || {};
  const g = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 1.12, fill: '#e8f1ff', opacity: .35, filter: 'url(#glow)' }, g);
  const b = clip(g, ['circle', { cx, cy, r }]);
  el('circle', { cx, cy, r, fill: '#efe6d4' }, b);
  for (let k = 0; k < 7; k++) el('ellipse', { cx: cx + (rnd() - .5) * r * 1.4, cy: cy + (rnd() - .5) * r * 1.4, rx: r * (.2 + rnd() * .3), ry: r * (.1 + rnd() * .2), fill: '#cdb48e', opacity: .5 }, b);
  for (let k = 0; k < 14; k++) { const y0 = cy + (rnd() - .5) * 2 * r, a = (rnd() - .5) * .9; el('path', { d: `M${cx - r},${y0} Q${cx},${y0 + a * r} ${cx + r},${y0 - a * r * .6}`, fill: 'none', stroke: ACCENT, 'stroke-width': Math.max(1.5, r * (.008 + rnd() * .012)), opacity: .55 }, b); }
  el('ellipse', { cx: cx - r * .6, cy: cy + r * .1, rx: r * 1.02, ry: r * 1.3, fill: '#0c0830', opacity: o.night === undefined ? .55 : o.night }, b);
  if (o.cut) { // a wedge cut away to show ice / ocean / rock
    const w = el('g', {}, g), a0 = -.5, a1 = .45, P = (rr, a) => `${(cx + rr * Math.cos(a)).toFixed(1)},${(cy + rr * Math.sin(a)).toFixed(1)}`;
    const wedge = (rr, col, op) => el('path', { d: `M${cx},${cy} L${P(rr, a0)} A${rr},${rr} 0 0 1 ${P(rr, a1)} Z`, fill: col, opacity: op || 1 }, w);
    wedge(r, '#dff0ff'); wedge(r * .9, OCEAN); wedge(r * .9, '#7fd0ff', .25); wedge(r * .62, '#7a5a44'); wedge(r * .3, '#b0786a');
    el('path', { d: `M${cx},${cy} L${P(r * .9, a0)} A${r * .9},${r * .9} 0 0 1 ${P(r * .9, a1)} Z`, fill: '#5fb8ff', opacity: .35, filter: 'url(#glow)' }, w);
    return { g, w };
  }
  return { g };
}

// ------------------------------------------------ OPENING: Europa with its ocean exposed, Jupiter looming
function OPENING(g) {
  field(g, 120, .6);
  jupiter(g, 930, 640, 430);
  rays(g, 60, 560, { col: '#ffe9c4', n: 8, len: 900, op: .18, from: 0, spread: 90 });
  const E = europa(g, 480, 870, 250, { cut: true });
  flare(g, 60, 560, { col: '#ffe9c4', w: 420 });
  return E;
}
const s0 = scene(true);
let prev = s0;
(function () {
  const E = OPENING(s0);
  tl.fromTo(E.w, { opacity: .6 }, { opacity: 1, duration: .7, yoyo: true, repeat: 3, ease: 'sine.inOut', immediateRender: false }, .2);
  zoom(s0, 480, 870, 0, S[1], 1, 1.08);
  const tw = label(700, 1120, '2× THE WATER', '#0b2550', '#7fd0ff', 52); showAt(tw, at(0, 'twice') - .05); hideAt(tw, S[1] - .1);
})();

// ------------------------------------------------ beats 1-2: an ice moon crossing Jupiter; the layers inside
(function () {
  const g = scene(); field(g, 80, .5);
  jupiter(g, 540, 850, 360);
  const mw = el('g', {}, g); europa(mw, 0, 0, 70, { night: .3 });
  gsap.set(mw, { x: 160, y: 760 });
  lensZoom(prev, g, S[1] - .05, 480, 870);
  tl.to(mw, { x: 920, y: 800, duration: D[1] + .5, ease: 'none' }, S[1]);
  const sm = label(CX, 1150, 'SMALLER THAN OUR MOON', '#1d1440', '#efe6d4', 48); showAt(sm, at(1, 'ice') - .1); hideAt(sm, S[2] - .1);
  // beat 2: the cross-section
  const x = scene(); field(x, 70, .4);
  const R = 300, cy = 860;
  el('circle', { cx: CX, cy, r: R * 1.08, fill: '#dff0ff', opacity: .25, filter: 'url(#glow)' }, x);
  const ice = el('circle', { cx: CX, cy, r: R, fill: '#e6f2ff' }, x);
  const oc = el('circle', { cx: CX, cy, r: R * .9, fill: OCEAN }, x);
  const ocGlow = el('circle', { cx: CX, cy, r: R * .9, fill: '#5fb8ff', opacity: .3, filter: 'url(#glow)' }, x);
  el('circle', { cx: CX, cy, r: R * .62, fill: '#7a5a44' }, x); el('circle', { cx: CX, cy, r: R * .3, fill: '#b0786a' }, x);
  collapse(g, x, S[2] - .02, CX, cy);
  tl.fromTo(oc, { attr: { r: R * .62 } }, { attr: { r: R * .9 }, duration: .8, ease: 'power2.out', immediateRender: false }, at(2, 'global') - .3);
  tl.fromTo(ocGlow, { opacity: .1 }, { opacity: .6, duration: .5, yoyo: true, repeat: 3, immediateRender: false }, at(2, 'ocean') - .1);
  const l1 = label(CX, 560, 'ICE SHELL', '#1d1440', '#e6f2ff', 48), l2 = label(CX, 660, 'OCEAN', '#0b2550', '#7fd0ff', 52), l3 = label(CX, 860, 'ROCK', '#2a1a10', '#e0b090', 48);
  showAt(l1, S[2] + .2); showAt(l2, at(2, 'ocean') - .1); showAt(l3, S[2] + .5);
  [l1, l2, l3].forEach(l => hideAt(l, S[3] - .1));
  prev = x;
})();

// ------------------------------------------------ beats 3-4: down through 15-25 km of ice into ~100 km of water
(function () {
  const g = scene();
  const id = 'dg' + Math.floor(rnd() * 1e9), lg = el('linearGradient', { id, x1: 0, y1: 0, x2: 0, y2: 1 }, g);
  [[0, '#eaf6ff'], [.38, '#8fc8ff'], [.42, '#2a6fe0'], [1, '#06103a']].forEach(([o, c]) => el('stop', { offset: o, 'stop-color': c }, lg));
  const col = el('g', {}, g);
  el('rect', { x: 0, y: 470, width: 1080, height: 2200, fill: `url(#${id})` }, col);
  for (let k = 0; k < 26; k++) el('line', { x1: 0, y1: 520 + k * 34, x2: 1080, y2: 520 + k * 34 + (rnd() - .5) * 30, stroke: '#ffffff', 'stroke-width': 2, opacity: .18 }, col);
  for (let k = 0; k < 60; k++) el('circle', { cx: rnd() * 1080, cy: 1400 + rnd() * 1200, r: 2 + rnd() * 3, fill: '#9fd8ff', opacity: .5 }, col);
  lensZoom(prev, g, S[3] - .05, CX, 560);
  tl.fromTo(col, { y: 0 }, { y: -1200, duration: D[3] + D[4] + .2, ease: 'power1.inOut', immediateRender: false }, S[3]);
  const c = counter(CX, 700, at(3, 'fifteen') - .2, 1.2, 0, 25, { suf: ' km', sub: 'ice: 15–25 km (estimate)', size: 104, color: '#0b2550' });
  hideAt(c, S[4] - .1);
  // beat 4: depth bars, Earth's deepest trench vs Europa's ocean
  const bars = el('g', {}, g); gsap.set(bars, { opacity: 0 });
  el('rect', { x: 250, y: 560, width: 180, height: 600, rx: 16, fill: '#0b1a50', opacity: .7 }, bars); el('rect', { x: 650, y: 560, width: 180, height: 600, rx: 16, fill: '#0b1a50', opacity: .7 }, bars);
  const be = el('rect', { x: 250, y: 560, width: 180, height: 0, rx: 16, fill: '#3fd28f' }, bars), bu = el('rect', { x: 650, y: 560, width: 180, height: 0, rx: 16, fill: '#5fb8ff' }, bars);
  txt(bars, 340, 1140, 'EARTH 11 km', 40, '#fff'); txt(bars, 740, 1140, 'EUROPA ~100', 40, '#fff');
  tl.to(bars, { opacity: 1, duration: .2 }, S[4]);
  tl.to(be, { attr: { height: 110 }, duration: .6 }, S[4] + .2); tl.to(bu, { attr: { height: 520 }, duration: 1.1, ease: 'power2.out' }, at(4, 'hundred') - .2);
  interrupt('freeze', at(4, 'hundred') + .55, .6);
  prev = g;
})();

// ------------------------------------------------ beats 5-6: Jupiter's squeeze; flexing makes heat (paperclip)
(function () {
  const g = scene(); field(g, 90, .5);
  jupiter(g, 380, 860, 150);
  el('ellipse', { cx: 520, cy: 860, rx: 430, ry: 250, fill: 'none', stroke: '#9aa3d0', 'stroke-width': 3, opacity: .5, 'stroke-dasharray': '8 10' }, g);
  const mw = el('g', {}, g), mi = el('g', {}, mw); europa(mi, 0, 0, 56, { night: .2 });
  const heat = el('circle', { cx: 0, cy: 0, r: 40, fill: ACCENT, opacity: 0, filter: 'url(#glow)' }, mi);
  const o = { a: 0 }, f = () => { const x = 520 + 430 * Math.cos(o.a), y = 860 + 250 * Math.sin(o.a), d = Math.hypot(x - 380, y - 860), st = 1 + 90 / d; mw.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(Math.atan2(y - 860, x - 380) * 180 / Math.PI).toFixed(1)}) scale(${st.toFixed(3)} ${(1 / st).toFixed(3)})`); heat.setAttribute('opacity', (Math.max(0, st - 1.15) * 2.2).toFixed(2)); }; f();
  whip(prev, g, S[5] - .02, 1);
  tl.to(o, { a: Math.PI * 4, duration: D[5] + .2, ease: 'none', onUpdate: f }, S[5]);
  const sq = label(CX, 1130, 'STRETCH · RELAX · REPEAT', '#3b1d10', ACCENT, 48); showAt(sq, at(5, 'squeezes') - .1); hideAt(sq, S[6] - .1);
  // beat 6: paperclip bent back and forth, glowing at the bend
  const p = scene(); field(p, 60, .4);
  const clipG = el('g', {}, p);
  el('path', { d: 'M300,780 L740,780 A60,60 0 0 1 740,900 L360,900 A40,40 0 0 1 360,820 L700,820', fill: 'none', stroke: '#c9cfe0', 'stroke-width': 16, 'stroke-linecap': 'round' }, clipG);
  const arm = el('g', {}, p), armI = el('g', {}, arm);
  el('path', { d: 'M300,780 L300,1000', fill: 'none', stroke: '#c9cfe0', 'stroke-width': 16, 'stroke-linecap': 'round' }, armI);
  const glow = el('circle', { cx: 300, cy: 780, r: 46, fill: ACCENT, opacity: 0, filter: 'url(#glow)' }, p);
  const hot = el('circle', { cx: 300, cy: 780, r: 14, fill: '#ffd27a', opacity: 0 }, p);
  lensZoom(g, p, S[6] - .05, 520, 860);
  tl.fromTo(arm, { rotation: -35, svgOrigin: '300 780' }, { rotation: 35, svgOrigin: '300 780', duration: .32, repeat: 11, yoyo: true, ease: 'sine.inOut', immediateRender: false }, S[6] + .1);
  tl.to(glow, { opacity: .95, duration: 2.6 }, at(6, 'heat') - .2); tl.to(hot, { opacity: 1, duration: 2.2 }, at(6, 'bending'));
  const ht = label(CX, 1110, 'FLEX → HEAT', '#3b1d10', ACCENT, 56); showAt(ht, at(6, 'heat') - .05); hideAt(ht, S[7] - .1);
  interrupt('black', S[7] - .12, .4);
  prev = p;
})();

// ------------------------------------------------ beats 7-8: Galileo flies past; Europa bends Jupiter's magnetic field
(function () {
  const g = scene(); field(g, 110, .6);
  const E = europa(g, 700, 900, 180);
  const sc = el('g', {}, g), si = el('g', { transform: 'scale(.9)' }, sc);
  el('path', { d: 'M-90,-10 A90,40 0 0 1 90,-10 L0,10 Z', fill: '#eef1f8' }, si);
  el('rect', { x: -10, y: 0, width: 20, height: 70, fill: '#b9bfd6' }, si); el('rect', { x: -40, y: 60, width: 80, height: 40, rx: 6, fill: '#c5a25a' }, si);
  el('line', { x1: 40, y1: 80, x2: 150, y2: 110, stroke: '#b9bfd6', 'stroke-width': 4 }, si);
  gsap.set(sc, { x: 80, y: 640 });
  collapse(prev, g, S[7] - .02, CX, 850);
  tl.to(sc, { x: 960, y: 660, duration: D[7] + .4, ease: 'none' }, S[7]);
  const gl = label(400, 1130, 'GALILEO · 1995–2003', '#1d1440', '#cfd5e6', 48); showAt(gl, at(7, 'galileo') - .1); hideAt(gl, S[8] - .1);
  // beat 8: field lines bend around the moon; the ocean lights up on "salty"
  const m = scene(); field(m, 60, .4);
  const M = europa(m, CX, 860, 150, { night: .3 });
  const inner = el('circle', { cx: CX, cy: 860, r: 120, fill: '#5fb8ff', opacity: 0, filter: 'url(#glow)' }, m);
  const straight = el('g', {}, m), bent = el('g', {}, m);
  for (let k = -4; k <= 4; k++) {
    const y = 860 + k * 70;
    el('path', { d: `M0,${y} L1080,${y}`, fill: 'none', stroke: '#9b8cff', 'stroke-width': 4, opacity: .7 }, straight);
    const push = Math.abs(k) < 3 ? (k < 0 ? -1 : 1) * (230 - Math.abs(k) * 50) : 0;
    el('path', { d: `M0,${y} C320,${y} 380,${y + push} ${CX},${y + push} S760,${y} 1080,${y}`, fill: 'none', stroke: '#b8a8ff', 'stroke-width': 4, opacity: .85 }, bent);
  }
  gsap.set(bent, { opacity: 0 });
  whip(g, m, S[8] - .02, -1);
  tl.to(straight, { opacity: 0, duration: .8 }, at(8, 'disturbed')); tl.to(bent, { opacity: 1, duration: .8 }, at(8, 'disturbed'));
  interrupt('shift', at(8, 'field') + .05, .9);
  tl.to(inner, { opacity: .9, duration: .5 }, at(8, 'salty'));
  const sw = label(CX, 1130, 'SALTY WATER CONDUCTS', '#0b2550', '#7fd0ff', 48); showAt(sw, at(8, 'salty') + .05); hideAt(sw, S[9] - .1);
  prev = m;
})();

// ------------------------------------------------ beats 9-10: a young surface; CO2 rising from below
(function () {
  const g = scene(); field(g, 80, .5);
  const moon = el('g', {}, g); sphere(moon, 290, 860, 190, ['#b8b8c4', '#8e8ea0'], { spots: 0, night: .35, haloCol: '#cfd3e6', haloOp: .25 });
  const cr = clip(moon, ['circle', { cx: 290, cy: 860, r: 190 }]);
  for (let k = 0; k < 40; k++) { const r = 6 + rnd() * 22; el('circle', { cx: 290 + (rnd() - .5) * 360, cy: 860 + (rnd() - .5) * 360, r, fill: '#7d7d8e', stroke: '#d6d6e0', 'stroke-width': 2, opacity: .8 }, cr); }
  europa(g, 790, 860, 190, { night: .3 });
  lensZoom(prev, g, S[9] - .05, CX, 860);
  const a = label(290, 1120, 'OUR MOON', '#1d1440', '#cfd5e6', 48), b = label(790, 1120, 'EUROPA', '#3b1d10', ACCENT, 48);
  showAt(a, S[9] + .2); showAt(b, at(9, 'few') - .1); hideAt(a, S[10] - .1); hideAt(b, S[10] - .1);
  // beat 10: surface close-up; CO2 molecules rise from a chaos region
  const s = scene();
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#e9dfc9' }, s);
  for (let k = 0; k < 22; k++) { const y0 = 520 + rnd() * 640; el('path', { d: `M0,${y0} Q540,${y0 + (rnd() - .5) * 200} 1080,${y0 + (rnd() - .5) * 120}`, fill: 'none', stroke: ACCENT, 'stroke-width': 3 + rnd() * 5, opacity: .5 }, s); }
  const chaos = el('g', {}, s);
  for (let k = 0; k < 26; k++) el('rect', { x: 380 + rnd() * 320, y: 840 + rnd() * 220, width: 30 + rnd() * 50, height: 20 + rnd() * 40, fill: '#b98a6a', opacity: .75, transform: `rotate(${rnd() * 60 - 30} 540 950)` }, chaos);
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#0c0830', opacity: .25 }, s);
  const mols = [];
  for (let k = 0; k < 9; k++) { const m = el('g', {}, s), x = 420 + rnd() * 240, y = 980; el('circle', { cx: x, cy: y, r: 13, fill: '#3a3a3a' }, m); el('circle', { cx: x - 24, cy: y, r: 11, fill: '#ff5d5d' }, m); el('circle', { cx: x + 24, cy: y, r: 11, fill: '#ff5d5d' }, m); gsap.set(m, { opacity: 0 }); mols.push(m); }
  collapse(g, s, S[10] - .02, 540, 950);
  mols.forEach((m, k) => { const t0 = at(10, 'carbon') - .2 + k * .28; tl.set(m, { opacity: 1 }, t0); tl.fromTo(m, { y: 0 }, { y: -380, duration: 2, ease: 'power1.out', immediateRender: false }, t0); tl.to(m, { opacity: 0, duration: .4 }, t0 + 1.6); });
  const co = label(CX, 620, 'CO₂ · WEBB, 2023', '#1d1440', '#fff', 52); showAt(co, at(10, 'carbon') - .05); hideAt(co, S[11] - .1);
  prev = s;
})();

// ------------------------------------------------ beat 11: one bathtub vs two
(function () {
  const g = scene(); field(g, 80, .5);
  const tub = (x, w) => { const t = el('g', {}, g); el('path', { d: `M${x - w / 2},860 L${x + w / 2},860 Q${x + w / 2},1010 ${x + w / 2 - 50},1020 L${x - w / 2 + 50},1020 Q${x - w / 2},1010 ${x - w / 2},860 Z`, fill: '#f4f6fb', stroke: '#cfd5e6', 'stroke-width': 4 }, t); const wa = clip(t, ['path', { d: `M${x - w / 2 + 10},866 L${x + w / 2 - 10},866 Q${x + w / 2 - 10},1004 ${x + w / 2 - 54},1012 L${x - w / 2 + 54},1012 Q${x - w / 2 + 10},1004 ${x - w / 2 + 10},866 Z` }]); const water = el('rect', { x: x - w / 2, y: 1020, width: w, height: 160, fill: '#3d8bff' }, wa); [x - w / 2 + 40, x + w / 2 - 40].forEach(fx => el('rect', { x: fx - 8, y: 1018, width: 16, height: 40, rx: 6, fill: '#cfd5e6' }, t)); return water; };
  const w1 = tub(240, 300), w2 = tub(660, 300), w3 = tub(880, 300);
  whip(prev, g, S[11] - .02, 1);
  tl.to(w1, { attr: { y: 880 }, duration: .9, ease: 'power2.out' }, at(11, 'one') - .2);
  tl.to([w2, w3], { attr: { y: 880 }, duration: .9, ease: 'power2.out' }, at(11, 'europa') - .1);
  const e1 = label(240, 760, 'EARTH', '#0b2a20', '#3fd28f', 52), e2 = label(770, 760, 'EUROPA', '#3b1d10', ACCENT, 52);
  showAt(e1, at(11, 'one') - .1); showAt(e2, at(11, 'europa') - .05);
  hideAt(e1, S[12] - .1); hideAt(e2, S[12] - .1);
  interrupt('freeze', at(11, 'two') + .35, .55);
  prev = g;
})();

// ------------------------------------------------ beats 12-13 (climax): water, heat, chemistry; life unknown
(function () {
  const g = scene();
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#04102e' }, g);
  el('path', { d: 'M0,470 L1080,470 L1080,600 Q800,640 540,590 T0,610 Z', fill: '#cfe6ff', opacity: .85 }, g);
  for (let k = 0; k < 50; k++) el('circle', { cx: rnd() * 1080, cy: 640 + rnd() * 480, r: 1.5 + rnd() * 2.5, fill: '#7fd0ff', opacity: .35 }, g);
  el('path', { d: 'M0,1190 L0,1100 Q240,1060 420,1090 L470,1010 L520,1000 L570,1090 Q780,1050 1080,1100 L1080,1190 Z', fill: '#24180f' }, g);
  const vent = el('g', {}, g);
  el('ellipse', { cx: 520, cy: 980, rx: 160, ry: 300, fill: ACCENT, opacity: .3, filter: 'url(#glowBig)' }, vent);
  for (let k = 0; k < 6; k++) el('ellipse', { cx: 500 + k * 8, cy: 940 - k * 60, rx: 40 + k * 14, ry: 30 + k * 8, fill: '#9a7a6a', opacity: .18 - k * .02, filter: 'url(#soft)' }, vent);
  const icons = [['WATER', 220, '#5fb8ff'], ['HEAT', 540, ACCENT], ['CHEMISTRY', 860, '#c9a0ff']].map(([t, x, c]) => { const l = label(x, 760, t, '#0b0a2a', c, 48); return l; });
  collapse(prev, g, S[12] - .02, 520, 980);
  tl.fromTo(vent, { opacity: .4 }, { opacity: 1, duration: .5, yoyo: true, repeat: 5, immediateRender: false }, S[12]);
  showAt(icons[0], at(12, 'water') - .05); showAt(icons[1], at(12, 'heat') - .05); showAt(icons[2], at(12, 'chemistry') - .05);
  icons.forEach(l => hideAt(l, S[13] - .1));
  // beat 13: unknown
  const q = el('text', { x: 540, y: 960, 'text-anchor': 'middle', fill: '#fff', 'font-size': 300, 'font-family': 'Inter Tight', 'font-weight': 800, opacity: 0, filter: 'url(#glowSm)' }, g); q.textContent = '?';
  tl.to(vent, { opacity: .25, duration: .4 }, S[13]);
  tl.to(q, { opacity: .85, duration: .3 }, at(13, 'nobody') - .1); pop(q, 540, 860, at(13, 'nobody') - .1, .2);
  tl.to(q, { opacity: 0, duration: .2 }, S[14] - .15);
  prev = g;
})();

// ------------------------------------------------ beat 14: Europa Clipper inbound
(function () {
  const g = scene(); field(g, 110, .6);
  jupiter(g, 860, 760, 300);
  europa(g, 620, 1020, 70, { night: .3 });
  const sc = el('g', {}, g), si = el('g', { transform: 'rotate(-12)' }, sc);
  el('rect', { x: -330, y: -22, width: 270, height: 44, fill: '#2a4fae', stroke: '#ffd27a', 'stroke-width': 3 }, si);
  el('rect', { x: 60, y: -22, width: 270, height: 44, fill: '#2a4fae', stroke: '#ffd27a', 'stroke-width': 3 }, si);
  el('rect', { x: -60, y: -40, width: 120, height: 80, rx: 10, fill: '#e2e4f0' }, si); el('ellipse', { cx: 0, cy: -48, rx: 70, ry: 18, fill: '#eef1f8' }, si);
  for (let k = -300; k <= 300; k += 54) if (Math.abs(k) > 60) el('line', { x1: k, y1: -22, x2: k, y2: 22, stroke: '#ffd27a', 'stroke-width': 2, opacity: .6 }, si);
  gsap.set(sc, { x: 220, y: 640, scale: .55 });
  whip(prev, g, S[14] - .02, -1);
  tl.to(sc, { x: 460, y: 760, scale: .8, duration: D[14] + .3, ease: 'power1.in' }, S[14]);
  const c = label(380, 1080, 'ARRIVES 2030', '#3b2a10', GOLD, 60); showAt(c, at(14, 'arrives') - .1);
  hideAt(c, S[15] - .1);
  prev = g;
})();

// ------------------------------------------------ beat 15: back to the open moon
(function () {
  const g = scene();
  const E = OPENING(g);
  lensZoom(prev, g, S[15] - .05, 620, 1020);
  zoom(g, 480, 870, S[15], D[15] + .4, 1.06, 1.16);
  tl.fromTo(E.w, { opacity: .7 }, { opacity: 1, duration: .5, yoyo: true, repeat: 3, immediateRender: false }, S[15]);
})();
