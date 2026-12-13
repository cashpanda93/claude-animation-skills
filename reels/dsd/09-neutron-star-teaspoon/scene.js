// 09 · A teaspoon of neutron star. Visual zone y 520-1170, centre (540, 850). Accent: pulsar magenta.
const CX = 540, CY = 850;
const NCOL = '#e6f0ff';
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
// a neutron star: tiny blazing core, blue glow, magnetic field loops; beams optional (returns {g, beams})
function nstar(parent, cx, cy, r, o) {
  o = o || {}; const g = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 5, fill: '#7d9bff', opacity: .25, filter: 'url(#glowBig)' }, g);
  el('circle', { cx, cy, r: r * 2.2, fill: '#bcd0ff', opacity: .55, filter: 'url(#glow)' }, g);
  for (let k = 0; k < 4; k++) el('ellipse', { cx, cy, rx: r * (1.6 + k * .7), ry: r * (3.2 + k * 1.3), fill: 'none', stroke: '#9cc4ff', 'stroke-width': 2, opacity: .35 - k * .06, transform: `rotate(${-20} ${cx} ${cy})` }, g);
  let beams = null;
  if (o.beams) {
    beams = el('g', {}, g);
    const bid = 'bm' + Math.floor(rnd() * 1e9), bg = el('linearGradient', { id: bid, x1: 0, y1: 0, x2: 0, y2: 1 }, g);
    el('stop', { offset: 0, 'stop-color': ACCENT, 'stop-opacity': 0 }, bg); el('stop', { offset: .5, 'stop-color': '#ffd6f6', 'stop-opacity': .85 }, bg); el('stop', { offset: 1, 'stop-color': ACCENT, 'stop-opacity': 0 }, bg);
    el('path', { d: `M${cx - 10},${cy} L${cx - 70},${cy - o.beams} L${cx + 70},${cy - o.beams} L${cx + 10},${cy} L${cx + 70},${cy + o.beams} L${cx - 70},${cy + o.beams} Z`, fill: `url(#${bid})`, filter: 'url(#soft)' }, beams);
    el('line', { x1: cx, y1: cy - o.beams, x2: cx, y2: cy + o.beams, stroke: '#fff', 'stroke-width': 3, opacity: .7 }, beams);
  }
  el('circle', { cx, cy, r, fill: NCOL }, g);
  el('circle', { cx: cx - r * .3, cy: cy - r * .3, r: r * .45, fill: '#fff' }, g);
  return { g, beams };
}
// a teaspoon (tilted) with a glowing speck of star matter
function spoon(parent, x, y, s, glow) {
  const g = el('g', { transform: `translate(${x} ${y}) rotate(-18) scale(${s})` }, parent);
  const sg = el('linearGradient', { id: 'spG' + Math.floor(rnd() * 1e9), x1: 0, y1: 0, x2: 1, y2: 1 }, g);
  el('stop', { offset: 0, 'stop-color': '#f4f6ff' }, sg); el('stop', { offset: 1, 'stop-color': '#8d94b5' }, sg);
  el('rect', { x: 60, y: -12, width: 260, height: 24, rx: 12, fill: `url(#${sg.id})` }, g);
  el('ellipse', { cx: 0, cy: 0, rx: 90, ry: 58, fill: `url(#${sg.id})` }, g);
  el('ellipse', { cx: 0, cy: -2, rx: 72, ry: 42, fill: '#5d6488' }, g);
  if (glow !== false) { el('circle', { cx: 0, cy: -4, r: 60, fill: '#9cc4ff', opacity: .55, filter: 'url(#glow)' }, g); el('ellipse', { cx: 0, cy: -4, rx: 50, ry: 28, fill: '#cfe0ff' }, g); el('ellipse', { cx: -8, cy: -10, rx: 22, ry: 10, fill: '#fff' }, g); }
  return g;
}

// ------------------------------------------------ OPENING: a teaspoon of blazing star matter; the pulsar behind
let OPEN_BEAMS = null;
function OPENING(g) {
  rays(g, 640, 720, { col: '#cfe0ff', n: 12, len: 1000, op: .2 });
  const ns = nstar(g, 640, 720, 34, { beams: 520 });
  gsap.set(ns.beams, { rotation: 28, svgOrigin: '640 720' });
  flare(g, 640, 720, { col: '#e0d8ff', w: 560 });
  spoon(g, 360, 1000, 1.45);
  return ns;
}

// ---------------------------------------------- beat 0
const s0 = scene(true);
let prev = s0;
(function () {
  const ns = OPENING(s0);
  tl.fromTo(ns.beams, { rotation: 28, svgOrigin: '640 720' }, { rotation: 28 + 540, svgOrigin: '640 720', duration: S[1], ease: 'none', immediateRender: false }, 0);
  zoom(s0, 520, 900, 0, S[1], 1, 1.09);
})();

// ---------------------------------------------- beats 1-2: a supergiant explodes; the core collapses, protons + electrons → neutrons
(function () {
  const g = scene();
  const star = el('g', {}, g);
  el('circle', { cx: CX, cy: 850, r: 330, fill: '#ff5a36', opacity: .35, filter: 'url(#glowBig)' }, star);
  el('circle', { cx: CX, cy: 850, r: 250, fill: '#ff7a3d' }, star);
  for (let k = 0; k < 10; k++) el('circle', { cx: CX + (rnd() - .5) * 360, cy: 850 + (rnd() - .5) * 360, r: 30 + rnd() * 40, fill: '#ffb347', opacity: .35, filter: 'url(#soft)' }, star);
  const shell = el('circle', { cx: CX, cy: 850, r: 60, fill: 'none', stroke: '#ffd9a0', 'stroke-width': 30, opacity: 0, filter: 'url(#glowSm)' }, g);
  const core = el('g', {}, g); nstar(core, CX, 850, 22); gsap.set(core, { opacity: 0 });
  collapse(prev, g, S[1] - .02, 640, 720);
  const tB = at(1, 'explodes') - .05;
  pulse(star, CX, 850, S[1] + .3, .05);
  tl.to(star, { scale: 1.25, opacity: 0, svgOrigin: `${CX} 850`, duration: .6, ease: 'power2.out' }, tB);
  tl.set(shell, { opacity: .9 }, tB); tl.to(shell, { attr: { r: 560 }, opacity: 0, 'stroke-width': 4, duration: 1.6, ease: 'power2.out' }, tB);
  flash(tB, '#fff1d6', .7); shake(tB, 14, .4);
  interrupt('freeze', tB + .12, .6);
  tl.to(core, { opacity: 1, duration: .4 }, tB + .4);
  // beat 2: inside the collapse
  const p = scene(); const pairs = [];
  for (let k = 0; k < 9; k++) {
    const a = k / 9 * 6.283, R = 330, x = CX + R * Math.cos(a), y = 850 + R * .8 * Math.sin(a);
    const pr = el('g', {}, p); el('circle', { cx: 0, cy: 0, r: 26, fill: '#ff5d73' }, pr); txt(pr, 0, 11, '+', 32, '#fff');
    const e = el('g', {}, p); el('circle', { cx: 0, cy: 0, r: 13, fill: '#5fe3ff' }, e); txt(e, 0, 8, '−', 22, INK);
    const n = el('g', {}, p); el('circle', { cx: 0, cy: 0, r: 26, fill: '#9aa3c7' }, n); txt(n, 0, 10, 'n', 30, INK); gsap.set(n, { opacity: 0 });
    gsap.set(pr, { x, y }); gsap.set(e, { x: x + 60 * Math.cos(a + 1.5), y: y + 60 * Math.sin(a + 1.5) });
    pairs.push([pr, e, n, x, y, a]);
  }
  lensZoom(g, p, S[2] - .02, CX, 850);
  pairs.forEach(([pr, e, n, x, y, a], k) => {
    const tm = at(2, 'merge') - .3 + k * .05, mx = CX + 140 * Math.cos(a), my = 850 + 110 * Math.sin(a);
    tl.to(pr, { x: mx, y: my, duration: tm - S[2], ease: 'power2.in' }, S[2]);
    tl.to(e, { x: mx, y: my, duration: tm - S[2], ease: 'power2.in' }, S[2]);
    tl.set([pr, e], { opacity: 0 }, tm); tl.set(n, { x: mx, y: my, opacity: 1 }, tm); pop(n, 0, 0, tm, .3);
    tl.to(n, { x: CX + 46 * Math.cos(a), y: 850 + 46 * Math.sin(a), duration: .9, ease: 'power3.in' }, at(2, 'neutrons'));
  });
  const lp = label(250, 600, 'PROTON +', '#3b1020', '#ff8fa0', 48), le = label(820, 600, 'ELECTRON −', '#0c2a3a', '#7ff0ff', 48), ln = label(CX, 1110, '= NEUTRON', '#1b1650', '#dfe4ff', 52);
  showAt(lp, at(2, 'protons') - .1); showAt(le, at(2, 'electrons') - .1); showAt(ln, at(2, 'neutrons') - .1);
  [lp, le, ln].forEach(d => hideAt(d, S[3] - .1));
  prev = p;
})();

// ---------------------------------------------- beats 3-4: more than a Sun's mass in a 20 km ball; as long as Manhattan
(function () {
  const g = scene();
  const sunG = el('g', {}, g);
  el('circle', { cx: CX, cy: 850, r: 330, fill: '#ffb347', opacity: .35, filter: 'url(#glowBig)' }, sunG);
  el('circle', { cx: CX, cy: 850, r: 240, fill: '#ffd560' }, sunG);
  const ghost = el('circle', { cx: CX, cy: 850, r: 240, fill: 'none', stroke: '#ffd560', 'stroke-width': 4, 'stroke-dasharray': '10 10', opacity: 0 }, g);
  const ns = el('g', {}, g); nstar(ns, CX, 850, 14); gsap.set(ns, { opacity: 0 });
  collapse(prev, g, S[3] - .02, CX, 850);
  const tS = at(3, 'ball') - .3;
  tl.to(sunG, { scale: .02, svgOrigin: `${CX} 850`, duration: .9, ease: 'power3.in' }, tS);
  tl.set(ghost, { opacity: .6 }, tS); tl.set(ns, { opacity: 1 }, tS + .85); tl.set(sunG, { opacity: 0 }, tS + .9); flash(tS + .85, '#e6f0ff', .5);
  const m = counter(CX, 620, at(3, 'mass') - .2, .9, 0, 1.4, { dec: 1, suf: ' Suns', sub: 'typical mass', size: 96, color: GOLD });
  hideAt(m, at(3, 'twenty') - .2);
  const w = counter(CX, 620, at(3, 'twenty') - .1, 1, 0, 20, { suf: ' km', sub: 'wide', size: 110, color: '#cfe0ff' });
  hideAt(w, S[4] - .1);
  // beat 4: Manhattan for scale (island ~21.6 km); the star drawn at the same scale
  const isl = el('g', {}, g); gsap.set(isl, { opacity: 0 });
  el('path', { d: 'M150,1000 C220,960 330,930 470,880 C610,830 760,770 900,690 C940,670 960,700 930,730 C800,820 650,900 500,960 C360,1010 240,1050 170,1050 C140,1045 135,1015 150,1000 Z', fill: '#2a3f6e', stroke: '#9cc4ff', 'stroke-width': 3 }, isl);
  for (let k = 0; k < 90; k++) { const u = rnd(), x = 170 + u * 740, y = 1030 - u * 320 + (rnd() - .5) * 40; el('circle', { cx: x.toFixed(0), cy: y.toFixed(0), r: 2.5, fill: '#ffe2a6', opacity: .8 }, isl); }
  tl.to(ghost, { opacity: 0, duration: .2 }, S[4] - .1);
  tl.to(isl, { opacity: 1, duration: .35 }, S[4] - .05);
  // the star at the island's scale: ~20 km ≈ 800 px here
  const ball = el('circle', { cx: CX, cy: 860, r: 0, fill: '#dfe8ff', opacity: .55, stroke: '#fff', 'stroke-width': 6 }, g);
  tl.to(ns, { opacity: 0, duration: .3 }, S[4]);
  tl.to(ball, { attr: { r: 380 }, duration: .8, ease: 'power2.out' }, S[4] + .1);
  const lab20 = label(CX, 860, 'NEUTRON STAR · 20 km', '#1b1650', '#dfe4ff', 48); showAt(lab20, S[4] + .5); hideAt(lab20, S[5] - .1);
  const mh = label(CX, 1120, 'MANHATTAN ≈ 21.6 km', '#1b1650', '#ffe2a6', 48); showAt(mh, at(4, 'manhattan') - .1); hideAt(mh, S[5] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 5-6: one teaspoon = billions of tons; all 8 billion people ≈ 0.5 billion tons
(function () {
  const g = scene();
  const sp = el('g', {}, g); spoon(sp, 430, 860, 2.1);
  interrupt('black', at(5, 'billions') - .42, .42);
  cut(g, at(5, 'billions') - .02, .01); tl.to(prev, { opacity: 0, duration: .01 }, at(5, 'billions') - .42);
  zoom(g, 430, 860, S[5], D[5] + .3, 1, 1.12);
  const c = counter(CX, 620, at(5, 'billions') - .02, 1, 0, 3, { suf: ' billion tons', sub: 'roughly 2 to 3.5 billion', size: 92, color: '#cfe0ff' });
  hideAt(c, S[6] - .1);
  // beat 6: the balance
  const b = scene();
  el('path', { d: 'M510,1110 L540,760 L570,1110 Z', fill: '#4b4f7c' }, b);
  const beam = el('g', {}, b);
  el('rect', { x: 150, y: 752, width: 780, height: 16, rx: 8, fill: '#cfd3f0' }, beam); el('circle', { cx: CX, cy: 760, r: 18, fill: GOLD }, beam);
  const L = el('g', {}, beam), R = el('g', {}, beam);
  el('line', { x1: 220, y1: 760, x2: 220, y2: 840, stroke: '#cfd3f0', 'stroke-width': 4 }, L); el('path', { d: 'M100,840 L340,840 L310,870 L130,870 Z', fill: '#cfd3f0' }, L);
  spoon(L, 200, 812, .55);
  el('line', { x1: 860, y1: 760, x2: 860, y2: 840, stroke: '#cfd3f0', 'stroke-width': 4 }, R); el('path', { d: 'M740,840 L980,840 L950,870 L770,870 Z', fill: '#cfd3f0' }, R);
  for (let row = 0; row < 6; row++) for (let k = 0; k < 13 - row * 2; k++) { const x = 860 - (13 - row * 2) * 8 + k * 16 + 8, y = 826 - row * 22; el('circle', { cx: x, cy: y - 8, r: 5, fill: '#ffe2a6' }, R); el('rect', { x: x - 5, y: y - 3, width: 10, height: 12, rx: 4, fill: '#ffe2a6' }, R); }
  whip(g, b, S[6] - .02, 1);
  tl.fromTo(beam, { rotation: 0, svgOrigin: `${CX} 760` }, { rotation: -14, svgOrigin: `${CX} 760`, duration: 1.2, ease: 'elastic.out(1, .5)', immediateRender: true }, at(6, 'half') - .2);
  [[L, '220 760'], [R, '860 760']].forEach(([p, o]) => tl.fromTo(p, { rotation: 0, svgOrigin: o }, { rotation: 14, svgOrigin: o, duration: 1.2, ease: 'elastic.out(1, .5)', immediateRender: true }, at(6, 'half') - .2));
  const ppl = counter(860, 1030, at(6, 'eight') - .1, .9, 0, 8, { suf: ' billion people', size: 56, color: '#ffe2a6' });
  const wt = counter(CX, 620, at(6, 'half') - .2, .9, 0, .5, { dec: 1, suf: ' billion tons', sub: 'all of humanity', size: 88, color: GOLD });
  hideAt(ppl, S[7] - .1); hideAt(wt, S[7] - .1);
  prev = b;
})();

// ---------------------------------------------- beats 7-10: how do we know? pulsars sweep like lighthouses; 1967; 716 spins a second
(function () {
  const g = scene();
  const neb = el('g', {}, g); for (let k = 0; k < 5; k++) el('ellipse', { cx: CX + (rnd() - .5) * 500, cy: 850 + (rnd() - .5) * 400, rx: 220, ry: 90, fill: ['#7d4fff', '#ff4fd8', '#3d8bff'][k % 3], opacity: .14, filter: 'url(#glowBig)', transform: `rotate(${rnd() * 180} ${CX} 850)` }, neb);
  const ns = nstar(g, CX, 850, 30, { beams: 620 });
  gsap.set(ns.beams, { rotation: 60, svgOrigin: `${CX} 850` });
  lensZoom(prev, g, S[7] - .05, CX, 850);
  const spinEnd = S[11] - .1;
  // slow lighthouse sweeps, then a blur for "fastest"
  tl.fromTo(ns.beams, { rotation: 60, svgOrigin: `${CX} 850` }, { rotation: 60 + 360 * 3, svgOrigin: `${CX} 850`, duration: S[10] - S[7], ease: 'none', immediateRender: false }, S[7]);
  tl.to(ns.beams, { rotation: '+=4000', svgOrigin: `${CX} 850`, duration: spinEnd - S[10], ease: 'power2.in' }, S[10]);
  // a pulse flash each time a beam faces us (beam vertical = facing)
  for (let k = 0; k < 6; k++) flash(S[8] + .35 + k * ((S[10] - S[8]) / 6.5), '#ffd6f6', .18);
  interrupt('shift', at(8, 'lighthouses') - .05, 1.1);
  const lh = label(CX, 1110, 'LIKE A LIGHTHOUSE', '#3b1036', '#ffd6f6', 48); showAt(lh, at(8, 'lighthouses') - .1); hideAt(lh, S[9] - .1);
  // beat 9: 1967 and a pulse trace
  const tr = el('polyline', { points: '', fill: 'none', stroke: '#7dff9a', 'stroke-width': 6, opacity: .9 }, g);
  const pts = []; for (let x = 80; x <= 1000; x += 10) { const ph = ((x - 80) % 130); pts.push(`${x},${ph > 58 && ph < 72 ? 610 - (ph < 65 ? (ph - 58) * 12 : (72 - ph) * 12) : 640}`); }
  tr.setAttribute('points', pts.join(' ')); gsap.set(tr, { opacity: 0 });
  tl.to(tr, { opacity: .9, duration: .1 }, S[9]); draw(tr, S[9], 1.2, 'none'); tl.to(tr, { opacity: 0, duration: .2 }, S[10] - .1);
  const yr = counter(CX, 1100, at(9, '1967') - .25, .9, 1900, 1967, { sub: 'first pulsar spotted', size: 104, color: '#7dff9a' });
  hideAt(yr, S[10] - .1);
  const c = counter(CX, 1100, at(10, 'seven') - .1, 1.1, 0, 716, { sub: 'spins every second', size: 110, color: ACCENT });
  hideAt(c, S[11] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 11: pulsar pairs: timing pulses weighs them
(function () {
  const g = scene();
  const a = el('g', {}, g), b = el('g', {}, g); nstar(a, 0, 0, 18); nstar(b, 0, 0, 14);
  el('ellipse', { cx: CX, cy: 800, rx: 250, ry: 110, fill: 'none', stroke: '#9cc4ff', 'stroke-width': 3, opacity: .4, 'stroke-dasharray': '8 8' }, g);
  const st = { u: 0 }; const f = () => { const t = st.u * 6.283; a.setAttribute('transform', `translate(${(CX + 120 * Math.cos(t)).toFixed(1)} ${(800 + 52 * Math.sin(t)).toFixed(1)})`); b.setAttribute('transform', `translate(${(CX - 250 * Math.cos(t)).toFixed(1)} ${(800 - 110 * Math.sin(t)).toFixed(1)})`); }; f();
  tl.to(st, { u: 2.2, duration: D[11] + .3, ease: 'none', onUpdate: f }, S[11]);
  el('line', { x1: 80, y1: 1060, x2: 1000, y2: 1060, stroke: '#cfd3f0', 'stroke-width': 3, opacity: .6 }, g);
  const ticks = []; for (let k = 0; k < 18; k++) ticks.push(el('line', { x1: 80 + k * 52 + Math.sin(k * .7) * 10, y1: 1060, x2: 80 + k * 52 + Math.sin(k * .7) * 10, y2: 1000, stroke: ACCENT, 'stroke-width': 7, 'stroke-linecap': 'round', opacity: 0 }, g));
  collapse(prev, g, S[11] - .02, CX, 850);
  ticks.forEach((t, k) => tl.set(t, { opacity: 1 }, S[11] + .2 + k * (D[11] - .4) / 18));
  interrupt('freeze', at(11, 'weigh') + .05, .65);
  const w = label(CX, 1130, 'TIMING → MASS', '#3b1036', '#ffd6f6', 48); showAt(w, at(11, 'weigh') - .1); hideAt(w, S[12] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 12: an X-ray telescope on a space station measures the size
(function () {
  const g = scene();
  const eg = el('radialGradient', { id: 'limbE', cx: .5, cy: .15, r: .7 }, g); el('stop', { offset: 0, 'stop-color': '#3d8bff', 'stop-opacity': .9 }, eg); el('stop', { offset: .55, 'stop-color': '#1d3f8a', 'stop-opacity': .5 }, eg); el('stop', { offset: 1, 'stop-color': '#0a0730', 'stop-opacity': 0 }, eg);
  el('circle', { cx: CX, cy: 1700, r: 760, fill: 'url(#limbE)' }, g);
  el('circle', { cx: CX, cy: 1700, r: 762, fill: 'none', stroke: '#9cc4ff', 'stroke-width': 8, opacity: .55, filter: 'url(#glowSm)' }, g);
  const iss = el('g', {}, g);
  el('rect', { x: -170, y: -6, width: 340, height: 12, fill: '#cfd3e6' }, iss);
  [-150, -95, 95, 150].forEach(x => { el('rect', { x: x - 22, y: -90, width: 44, height: 78, fill: '#2b4fb3', stroke: '#9cc4ff', 'stroke-width': 2 }, iss); el('rect', { x: x - 22, y: 12, width: 44, height: 78, fill: '#2b4fb3', stroke: '#9cc4ff', 'stroke-width': 2 }, iss); });
  el('rect', { x: -40, y: -20, width: 80, height: 40, rx: 8, fill: '#e2e4f0' }, iss);
  el('rect', { x: 30, y: -48, width: 46, height: 30, rx: 4, fill: '#ffd27a', transform: 'rotate(-30 53 -33)' }, iss);
  const st = { x: 260 }; const f = () => iss.setAttribute('transform', `translate(${st.x.toFixed(1)} 930)`); f();
  const ns = el('g', {}, g); nstar(ns, 900, 620, 16);
  const xr = el('line', { x1: 880, y1: 640, x2: 320, y2: 905, stroke: '#b6a6ff', 'stroke-width': 6, 'stroke-dasharray': '4 14', 'stroke-linecap': 'round', opacity: 0 }, g);
  whip(prev, g, S[12] - .02, 1);
  tl.to(st, { x: 380, duration: D[12] + .2, ease: 'none', onUpdate: f }, S[12]);
  tl.to(xr, { opacity: .9, duration: .2 }, at(12, 'x') - .1);
  tl.fromTo(xr, { strokeDashoffset: 0 }, { strokeDashoffset: -180, duration: D[12], ease: 'none', immediateRender: false }, S[12]);
  const lx = label(700, 1080, 'X-RAY TELESCOPE', '#1b1650', '#cfc6ff', 48); showAt(lx, at(12, 'x') - .1);
  const sz = label(CX, 600, 'SIZE: ~25 km ACROSS', '#1b1650', '#dfe4ff', 48); showAt(sz, at(12, 'size') - .1);
  hideAt(lx, S[13] - .1); hideAt(sz, S[13] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 13: mass ÷ size → the teaspoon again
(function () {
  const g = scene();
  const m = el('g', {}, g); el('path', { d: 'M110,780 L250,780 L280,920 L80,920 Z', fill: '#5a5fa0' }, m); txt(m, 180, 880, 'MASS', 40);
  txt(g, 345, 880, '÷', 90, GOLD);
  const v = el('g', {}, g); el('circle', { cx: 520, cy: 850, r: 85, fill: 'none', stroke: '#cfc6ff', 'stroke-width': 6, 'stroke-dasharray': '12 8' }, v); txt(v, 520, 865, 'SIZE', 40);
  txt(g, 670, 880, '=', 90, GOLD);
  const sp = el('g', {}, g); spoon(sp, 860, 860, .75);
  collapse(prev, g, S[13] - .02, CX, 850);
  pop(m, 180, 850, at(13, 'mass') - .1, 0); pop(v, 520, 850, at(13, 'size') - .1, 0); pop(sp, 860, 850, at(13, 'density') - .2, 0);
  const d = label(860, 1060, 'WILD DENSITY', '#3b1036', '#ffd6f6', 48); showAt(d, at(13, 'wild') - .1); hideAt(d, S[14] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 14: the core is unsolved (cutaway)
(function () {
  const g = scene();
  const R = 300, cols = ['#9aa3c7', '#6b74a8', '#4a3f8f', '#2a1f66'];
  el('circle', { cx: CX, cy: 860, r: R * 1.25, fill: '#7d9bff', opacity: .22, filter: 'url(#glowBig)' }, g);
  const cid = 'cw' + Math.floor(rnd() * 1e6), cp = el('clipPath', { id: cid }, g);
  el('path', { d: `M${CX},860 L${CX + R},860 A${R},${R} 0 1 1 ${CX},${860 - R} Z`, transform: `rotate(0 ${CX} 860)` }, cp);
  el('circle', { cx: CX, cy: 860, r: R, fill: NCOL }, g);
  const cut_ = el('g', {}, g);
  el('path', { d: `M${CX},860 L${CX},${860 - R} A${R},${R} 0 0 1 ${CX + R},860 Z`, fill: '#140f3c' }, cut_);
  cols.forEach((c, k) => { const r = R * (1 - k * .22); el('path', { d: `M${CX},860 L${CX},${860 - r} A${r},${r} 0 0 1 ${CX + r},860 Z`, fill: c }, cut_); });
  const q = txt(g, CX + 70, 830, '?', 110, GOLD);
  ['CRUST', 'NEUTRON FLUID', 'CORE: ???'].forEach((n, k) => { const l = label(860, 600 + k * 70, n, '#1b1650', k === 2 ? GOLD : '#dfe4ff', 44); showAt(l, at(14, 'deep') + k * .25); hideAt(l, S[15] - .1); });
  interrupt('black', at(14, 'unsolved') - .42, .42);
  cut(g, at(14, 'unsolved') - .02, .01); tl.to(prev, { opacity: 0, duration: .01 }, at(14, 'unsolved') - .42);
  // at "unsolved": the cutaway opens (it appears from the dark), the question mark pulses
  pop(cut_, CX, 860, S[14], .2);
  pulse(q, CX + 70, 800, at(14, 'unsolved'), .3);
  prev = g;
})();

// ---------------------------------------------- beat 15: what would you put on the scale?
(function () {
  const g = scene();
  el('path', { d: 'M510,1110 L540,760 L570,1110 Z', fill: '#4b4f7c' }, g);
  const beam = el('g', {}, g);
  el('rect', { x: 150, y: 752, width: 780, height: 16, rx: 8, fill: '#cfd3f0' }, beam); el('circle', { cx: CX, cy: 760, r: 18, fill: GOLD }, beam);
  const L = el('g', {}, beam), R = el('g', {}, beam);
  el('line', { x1: 220, y1: 760, x2: 220, y2: 840, stroke: '#cfd3f0', 'stroke-width': 4 }, L); el('path', { d: 'M100,840 L340,840 L310,870 L130,870 Z', fill: '#cfd3f0' }, L);
  spoon(L, 200, 812, .55);
  el('line', { x1: 860, y1: 760, x2: 860, y2: 840, stroke: '#cfd3f0', 'stroke-width': 4 }, R); el('path', { d: 'M740,840 L980,840 L950,870 L770,870 Z', fill: '#cfd3f0' }, R);
  const q = txt(R, 860, 820, '?', 120, GOLD);
  gsap.set(beam, { rotation: -14, svgOrigin: `${CX} 760` }); gsap.set(L, { rotation: 14, svgOrigin: '220 760' }); gsap.set(R, { rotation: 14, svgOrigin: '860 760' });
  whip(prev, g, S[15] - .02, -1);
  pulse(q, 860, 780, at(15, 'scale'), .25);
  tl.to(beam, { rotation: -10, svgOrigin: `${CX} 760`, duration: .6, yoyo: true, repeat: 3, ease: 'sine.inOut' }, S[15] + .4);
})();
