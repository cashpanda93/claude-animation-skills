// 06 · Saturn would float. Visual zone y 520-1170, centre (540, 850). Accent: water teal.
const CX = 540, CY = 850;
const SAT = ['#e8c98a', '#d4a85f', '#f3e0b0', '#b98d4c'];
const JUP = ['#d9b38c', '#b5835a', '#efd9b8', '#9c6b48'];
const EARTH = ['#2f7dff', '#3fd28f'];
const WATER = '#3fe0d0';
function saturn(parent, cx, cy, r, o) { return sphere(parent, cx, cy, r, SAT, Object.assign({ bands: true, ring: '#f0d9a0', haloCol: '#ffd27a', haloOp: .35, night: .55 }, o || {})); }
function jupiter(parent, cx, cy, r) { const g = sphere(parent, cx, cy, r, JUP, { bands: true, haloCol: '#ffcf9a', haloOp: .35, night: .55 }); el('ellipse', { cx: cx + r * .3, cy: cy + r * .3, rx: r * .2, ry: r * .12, fill: '#c0503a', opacity: .85 }, g); return g; }
function earth(parent, cx, cy, r) { return sphere(parent, cx, cy, r, EARTH, { haloCol: '#3d8bff', haloOp: .4, spots: 3, night: .5 }); }
function holder(parent, x, y) { return el('g', { transform: `translate(${x} ${y})` }, parent); }
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
// a glowing ocean whose surface is at y0; fades to dark well above the captions (no flat fill)
function ocean(parent, y0) {
  const g = el('g', {}, parent), id = 'oc' + Math.floor(rnd() * 1e6);
  const lg = el('linearGradient', { id, x1: 0, y1: y0, x2: 0, y2: 1180, gradientUnits: 'userSpaceOnUse' }, g);
  el('stop', { offset: 0, 'stop-color': WATER, 'stop-opacity': .55 }, lg); el('stop', { offset: .4, 'stop-color': '#1d5fb0', 'stop-opacity': .35 }, lg); el('stop', { offset: 1, 'stop-color': '#0a0730', 'stop-opacity': 0 }, lg);
  el('rect', { x: -60, y: y0, width: 1200, height: 1180 - y0, fill: `url(#${id})` }, g);
  el('rect', { x: -60, y: y0 - 3, width: 1200, height: 6, fill: '#bff8f2', opacity: .8, filter: 'url(#glowSm)' }, g);
  const waves = el('g', {}, g);
  for (let k = 0; k < 6; k++) { const y = y0 + 18 + k * 26; el('path', { d: `M-80,${y} q45,-10 90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0`, fill: 'none', stroke: '#bff8f2', 'stroke-width': 3 - k * .4, opacity: .4 - k * .06 }, waves); }
  tl.fromTo(waves, { x: 0 }, { x: -90, duration: 3, repeat: Math.floor(LOOP / 3) - 1, ease: 'none', immediateRender: true }, 0);
  return g;
}

// ------------------------------------------------ OPENING: Saturn afloat on a glowing ocean
function OPENING(g) {
  rays(g, CX, 800, { col: '#ffd98a', n: 12, len: 1000, op: .26 });
  flare(g, 880, 600, { col: '#cfe8ff', w: 520 });
  ocean(g, 960);
  const s = el('g', {}, g);
  el('ellipse', { cx: CX, cy: 1010, rx: 260, ry: 40, fill: '#ffe2a6', opacity: .25, filter: 'url(#glow)' }, s);   // reflection glow
  saturn(s, CX, 860, 200);
  return s;
}

// ---------------------------------------------- beat 0
const s0 = scene(true);
(function () {
  const sat = OPENING(s0);
  tl.fromTo(sat, { y: -8 }, { y: 10, duration: .9, yoyo: true, repeat: 3, ease: 'sine.inOut', immediateRender: false }, 0);
  zoom(s0, CX, 900, 0, S[1], 1, 1.08);
})();
let prev = s0;

// ---------------------------------------------- beat 1: the line-up, Saturn steps forward at #2
(function () {
  const g = scene();
  const row = [['J', 0, 140], ['S', 0, 117], ['U', 0, 50], ['N', 0, 48], ['E', 0, 13]];
  let x = 96; const ps = [];
  row.forEach(([k, , r]) => {
    const cx = x + r; x += 2 * r + (k === 'S' ? 64 : 26);
    const h = el('g', {}, g);
    if (k === 'J') jupiter(h, cx, 850, r);
    else if (k === 'S') saturn(h, cx + 30, 850, r * .82, { ring: '#f0d9a0' });
    else if (k === 'E') earth(h, cx, 850, r);
    else sphere(h, cx, 850, r, k === 'U' ? ['#8fe3e8', '#b8f1f2'] : ['#3b62e0', '#6e8cf5'], { haloCol: k === 'U' ? '#8fe3e8' : '#3b62e0', spots: 2 });
    ps.push([h, cx, r]);
  });
  lensZoom(prev, g, S[1] - .05, CX, 860);
  ps.forEach(([h, cx], k) => pop(h, cx, 850, S[1] + .1 + k * .12, 0));
  const [sh, scx] = ps[1];
  tl.to(sh, { scale: 1.22, svgOrigin: `${scx + 30} 850`, duration: .45, ease: 'back.out(2)' }, at(1, 'second') - .1);
  const two = label(scx + 30, 610, '#2', GOLD, INK, 72); showAt(two, at(1, 'second') - .05); hideAt(two, S[2] - .1);
  drift(g, S[1], D[1], -30, 0);
  prev = g;
})();

// ---------------------------------------------- beat 2: over 700 Earths fit inside
(function () {
  const g = scene();
  const R = 230, id = 'sc' + Math.floor(rnd() * 1e6);
  el('ellipse', { cx: CX, cy: 820, rx: R * 2.05, ry: R * .42, fill: 'none', stroke: '#f0d9a0', 'stroke-width': R * .16, opacity: .3 }, g);
  el('circle', { cx: CX, cy: 820, r: R, fill: '#1a1240', stroke: '#ffd27a', 'stroke-width': 6, opacity: .9 }, g);
  const cp = el('clipPath', { id }, g); el('circle', { cx: CX, cy: 820, r: R - 6 }, cp);
  const dots = el('g', { 'clip-path': `url(#${id})` }, g);
  const list = [];
  for (let yy = 820 + R; yy > 820 - R; yy -= 17) for (let xx = CX - R; xx < CX + R; xx += 17) if ((xx - CX) ** 2 + (yy - 820) ** 2 < (R - 10) ** 2) list.push(el('circle', { cx: xx + (rnd() - .5) * 3, cy: yy, r: 7, fill: rnd() < .7 ? '#3d8bff' : '#3fd28f', opacity: 0 }, dots));
  whip(prev, g, S[2] - .02, 1);
  list.forEach((d, k) => tl.set(d, { opacity: .95 }, S[2] + .15 + (k / list.length) * (D[2] + .1)));
  const n = counter(CX, 1110, at(2, 'seven') - .1, 1.1, 0, 700, { suf: '+', sub: 'Earths fit inside', size: 108 });
  hideAt(n, S[3] - .1);
  zoom(g, CX, 820, S[2], D[2], .94, 1.04);
  prev = g;
})();

// ---------------------------------------------- beat 3: but it weighs only 95 Earths (balance scale)
(function () {
  const g = scene();
  el('path', { d: 'M510,1100 L540,740 L570,1100 Z', fill: '#4b4f7c' }, g);
  el('rect', { x: 420, y: 1090, width: 240, height: 22, rx: 10, fill: '#4b4f7c' }, g);
  const beam = el('g', {}, g);
  el('rect', { x: 170, y: 732, width: 740, height: 16, rx: 8, fill: '#cfd3f0' }, beam);
  el('circle', { cx: 540, cy: 740, r: 18, fill: GOLD }, beam);
  const left = el('g', {}, beam), right = el('g', {}, beam);
  el('line', { x1: 220, y1: 740, x2: 220, y2: 800, stroke: '#cfd3f0', 'stroke-width': 4 }, left);
  el('path', { d: 'M110,800 L330,800 L300,830 L140,830 Z', fill: '#cfd3f0' }, left);
  saturn(left, 220, 720, 70, { ring: '#f0d9a0', halo: false });
  el('line', { x1: 860, y1: 740, x2: 860, y2: 800, stroke: '#cfd3f0', 'stroke-width': 4 }, right);
  el('path', { d: 'M750,800 L970,800 L940,830 L780,830 Z', fill: '#cfd3f0' }, right);
  const pile = el('g', {}, right); const pd = [];
  for (let row = 0; row < 9; row++) for (let k = 0; k < 11 - row && pd.length < 95; k++) pd.push(el('circle', { cx: 860 - (11 - row) * 9 + k * 18 + 9, cy: 790 - row * 15, r: 8, fill: k % 3 ? '#3d8bff' : '#3fd28f', opacity: 0 }, pile));
  collapse(prev, g, S[3] - .02, CX, 820);
  // beam starts tipped toward Saturn and levels as the Earths pile on
  tl.fromTo(beam, { rotation: -12, svgOrigin: '540 740' }, { rotation: 0, svgOrigin: '540 740', duration: 1.4, ease: 'elastic.out(1, .5)', immediateRender: true }, at(3, 'ninety') + .2);
  [left, right].forEach(p => tl.fromTo(p, { rotation: 12, svgOrigin: p === left ? '220 740' : '860 740' }, { rotation: 0, svgOrigin: p === left ? '220 740' : '860 740', duration: 1.4, ease: 'elastic.out(1, .5)', immediateRender: true }, at(3, 'ninety') + .2));
  pd.forEach((d, k) => tl.set(d, { opacity: 1 }, S[3] + .1 + k * .012));
  const n = counter(CX, 1150, at(3, 'ninety') - .1, 1, 0, 95, { sub: 'Earths of mass', size: 96 });
  hideAt(n, S[4] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 4-5: the water tank: Saturn floats, every other planet sinks
(function () {
  const g = scene();
  const top = 700, bot = 1160, L0 = 170, R0 = 910;
  const wg = el('linearGradient', { id: 'tankW', x1: 0, y1: top, x2: 0, y2: bot, gradientUnits: 'userSpaceOnUse' }, g);
  el('stop', { offset: 0, 'stop-color': WATER, 'stop-opacity': .42 }, wg); el('stop', { offset: 1, 'stop-color': '#1d3fb0', 'stop-opacity': .18 }, wg);
  el('rect', { x: L0, y: top, width: R0 - L0, height: bot - top, fill: 'url(#tankW)' }, g);
  el('rect', { x: L0, y: top - 2, width: R0 - L0, height: 5, fill: '#bff8f2', filter: 'url(#glowSm)' }, g);
  el('path', { d: `M${L0},560 L${L0},${bot} L${R0},${bot} L${R0},560`, fill: 'none', stroke: '#dff7ff', 'stroke-width': 6, opacity: .6 }, g);
  const wl = label(R0 - 90, top + 34, 'WATER', '#0c3a4a', WATER, 30);
  // Saturn drops in and floats at the surface
  const sh = el('g', {}, g); saturn(sh, 0, 0, 72, { ring: '#f0d9a0' });
  const sp = { y: 540 }; const fs = () => sh.setAttribute('transform', `translate(${CX} ${sp.y.toFixed(1)})`); fs();
  collapse(prev, g, S[4] - .02, CX, 820);
  showAt(wl, S[4] + .1); hideAt(wl, S[6] - .1);
  tl.to(sp, { y: top - 18, duration: .8, ease: 'bounce.out', onUpdate: fs }, S[4] + .1);
  tl.to(sp, { y: top - 6, duration: 1.1, yoyo: true, repeat: 4, ease: 'sine.inOut', onUpdate: fs }, S[4] + 1);
  interrupt('freeze', at(4, 'water') + .02, .7);
  const fl = label(CX, 590, 'FLOATS', GOLD, INK, 44); showAt(fl, at(4, 'water') - .05); hideAt(fl, S[6] - .1);
  // beat 5: the others sink
  const others = [['Earth', 280, 30, 'e'], ['Jupiter', 400, 52, 'j'], ['Mars', 680, 20, 'm'], ['Neptune', 800, 34, 'n']];
  others.forEach(([name, x, r, k], i) => {
    const h = el('g', {}, g);
    if (k === 'e') earth(h, 0, 0, r); else if (k === 'j') jupiter(h, 0, 0, r);
    else sphere(h, 0, 0, r, k === 'm' ? ['#d0623a', '#a8452a'] : ['#3b62e0', '#6e8cf5'], { haloCol: k === 'm' ? '#d0623a' : '#3b62e0', spots: 2 });
    const st = { y: 540 }; const f = () => h.setAttribute('transform', `translate(${x} ${st.y.toFixed(1)})`); f();
    const t0 = S[5] + .2 + i * .7;
    gsap.set(h, { opacity: 0 }); tl.to(h, { opacity: 1, duration: .1 }, t0 - .1);
    tl.to(st, { y: top + 20, duration: .35, ease: 'power2.in', onUpdate: f }, t0);
    tl.to(st, { y: bot - r - 8, duration: .9, ease: 'power1.in', onUpdate: f }, t0 + .35);
  });
  prev = g;
})();

// ---------------------------------------------- beat 6: how do you weigh a planet? (a giant bathroom scale)
(function () {
  const g = scene();
  el('rect', { x: 210, y: 990, width: 660, height: 120, rx: 40, fill: '#2a2366', stroke: '#8f86d8', 'stroke-width': 5 }, g);
  el('circle', { cx: CX, cy: 1050, r: 46, fill: '#0f0b33', stroke: '#cfc6ff', 'stroke-width': 4 }, g);
  const needle = el('line', { x1: CX, y1: 1050, x2: CX, y2: 1014, stroke: '#ff5d73', 'stroke-width': 6, 'stroke-linecap': 'round' }, g);
  const s = el('g', {}, g); saturn(s, CX, 830, 150, { ring: '#f0d9a0' });
  whip(prev, g, S[6] - .02, -1);
  tl.fromTo(needle, { rotation: 0, svgOrigin: `${CX} 1050` }, { rotation: 1080, svgOrigin: `${CX} 1050`, duration: D[6] + .3, ease: 'power2.inOut', immediateRender: true }, S[6]);
  const q = txt(g, 880, 700, '?', 170, '#fff'); gsap.set(q, { opacity: 0 }); tl.to(q, { opacity: 1, duration: .1 }, at(6, 'weigh')); pop(q, 880, 650, at(6, 'weigh'), .3);
  out(g, at(7, 'moons') - .45, .05);
  prev = g;
})();

// ---------------------------------------------- beats 7-8: watch its moons (orbits draw themselves); Titan's speed + distance give the mass
(function () {
  const g = scene();
  const sat = el('g', {}, g); saturn(sat, CX, 850, 95, { ring: '#f0d9a0' });
  const orbits = [[180, 70, 3.2], [250, 96, 4.5], [330, 128, 6.2], [440, 170, 8.5]];
  const paths = [], moons = [];
  orbits.forEach(([rx, ry, per], k) => {
    const p = el('ellipse', { cx: CX, cy: 850, rx, ry, fill: 'none', stroke: k === 3 ? GOLD : '#cfc6ff', 'stroke-width': k === 3 ? 4 : 3, opacity: k === 3 ? .8 : .45 }, g);
    paths.push(p);
    const m = el('circle', { cx: 0, cy: 0, r: k === 3 ? 20 : 11, fill: k === 3 ? '#e8b25a' : '#e6e0ff' }, g);
    const st = { a: k * 1.3 }; const f = () => m.setAttribute('transform', `translate(${(CX + rx * Math.cos(st.a)).toFixed(1)} ${(850 + ry * Math.sin(st.a)).toFixed(1)})`); f();
    gsap.set(m, { opacity: 0 });
    tl.to(m, { opacity: 1, duration: .15 }, at(7, 'moons') + .1 + k * .1);
    tl.to(st, { a: k * 1.3 + Math.PI * 2 * (D[7] + D[8] + .4) / per, duration: D[7] + D[8] + .4, ease: 'none', onUpdate: f }, S[7]);
    moons.push([m, st, rx, ry]);
  });
  interrupt('black', at(7, 'moons') - .42, .42);
  cut(g, at(7, 'moons') - .02, .01);
  paths.forEach((p, k) => {           // ellipses draw themselves (as stroke dash)
    const L = 2 * Math.PI * Math.sqrt((orbits[k][0] ** 2 + orbits[k][1] ** 2) / 2);
    gsap.set(p, { strokeDasharray: L, strokeDashoffset: L });
    tl.to(p, { strokeDashoffset: 0, duration: .8, ease: 'power2.out' }, at(7, 'moons') + k * .12);
  });
  // beat 8: Titan labels
  const sp = label(980, 640, 'SPEED', '#3b2a66', GOLD, 40), di = label(CX + 220, 1080, 'DISTANCE', '#3b2a66', CYAN, 40);
  const dl = el('line', { x1: CX, y1: 850, x2: CX + 440, y2: 850, stroke: CYAN, 'stroke-width': 5, 'stroke-dasharray': '14 10', opacity: 0 }, g);
  showAt(sp, at(8, 'speed') - .1); tl.to(dl, { opacity: .9, duration: .2 }, at(8, 'distance') - .1); showAt(di, at(8, 'distance') - .1);
  const ms = label(CX, 600, 'MASS', GOLD, INK, 48); showAt(ms, at(8, 'mass') - .05);
  hideAt(sp, S[9] - .1); hideAt(di, S[9] - .1); hideAt(ms, S[9] - .1);
  tl.to(sat, { scale: 1.08, svgOrigin: `${CX} 850`, duration: .2, yoyo: true, repeat: 1 }, at(8, 'mass'));
  prev = g;
})();

// ---------------------------------------------- beat 9: a probe threads the rings, its path bending in Saturn's pull
(function () {
  const g = scene();
  const s = el('g', {}, g); saturn(s, 380, 880, 210, { ring: '#f0d9a0' });
  const path = el('path', { d: 'M1100,560 C860,640 700,760 640,900 C600,1000 700,1110 980,1150', fill: 'none', stroke: GOLD, 'stroke-width': 5, 'stroke-dasharray': '2 0', opacity: .85 }, g);
  const probe = el('g', {}, g);
  el('rect', { x: -14, y: -10, width: 28, height: 20, rx: 3, fill: '#d8dbe8' }, probe);
  el('path', { d: 'M-30,-14 Q0,-44 30,-14 Z', fill: '#f2f3fa' }, probe);
  el('line', { x1: 14, y1: 0, x2: 60, y2: 14, stroke: '#d8dbe8', 'stroke-width': 4 }, probe);
  el('circle', { cx: 0, cy: 0, r: 40, fill: '#9cc4ff', opacity: .25, filter: 'url(#glowSm)' }, probe);
  lensZoom(prev, g, S[9] - .05, CX + 440, 850);
  draw(path, S[9] + .1, D[9] - .2, 'none');
  const L = path.getTotalLength(), st = { u: 0 };
  const f = () => { const p = path.getPointAtLength(st.u * L); probe.setAttribute('transform', `translate(${p.x.toFixed(1)} ${p.y.toFixed(1)})`); }; f();
  tl.to(st, { u: 1, duration: D[9] - .2, ease: 'none', onUpdate: f }, S[9] + .1);
  zoom(s, 380, 880, S[9], D[9], 1, 1.12);
  const pl = label(820, 640, 'PULL MEASURED', '#3b2a66', '#fff', 40); showAt(pl, at(9, 'pull') - .1); hideAt(pl, S[10] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 10-12: mass ÷ size = density; the gauge: Saturn 0.7, water 1, Earth 5.5
(function () {
  const g = scene();
  const eq = el('g', {}, g);
  const w = el('g', {}, eq); el('path', { d: 'M110,760 L250,760 L280,900 L80,900 Z', fill: '#5a5fa0' }, w); el('rect', { x: 150, y: 730, width: 60, height: 34, rx: 12, fill: 'none', stroke: '#5a5fa0', 'stroke-width': 10 }, w);
  txt(w, 180, 860, 'MASS', 40, '#fff');
  txt(eq, 345, 860, '÷', 90, GOLD);
  const v = el('g', {}, eq); el('circle', { cx: 520, cy: 830, r: 85, fill: 'none', stroke: '#cfc6ff', 'stroke-width': 6, 'stroke-dasharray': '12 8' }, v); txt(v, 520, 845, 'SIZE', 40, '#fff');
  txt(eq, 670, 860, '=', 90, GOLD);
  const dg = el('g', {}, eq); el('circle', { cx: 840, cy: 830, r: 95, fill: '#1a1250', stroke: ACCENT, 'stroke-width': 6 }, dg); txt(dg, 840, 845, 'DENSITY', 32, ACCENT);
  collapse(prev, g, S[10] - .02, CX, 850);
  pop(w, 180, 830, at(10, 'mass') - .1, 0); pop(v, 520, 830, at(10, 'size') - .1, 0); pop(dg, 840, 830, at(10, 'density') - .1, 0);
  tl.to(eq, { opacity: 0, duration: .2 }, S[11] - .15);
  // the gauge
  const G = el('g', {}, g); gsap.set(G, { opacity: 0 });
  const gx = CX, gy = 1090, gr = 290, ang = v => Math.PI + (v / 6) * Math.PI;
  el('path', { d: `M${gx - gr},${gy} A${gr},${gr} 0 0 1 ${gx + gr},${gy}`, fill: 'none', stroke: '#2a2366', 'stroke-width': 54 }, G);
  el('path', { d: `M${gx - gr},${gy} A${gr},${gr} 0 0 1 ${gx + gr * Math.cos(ang(1))},${gy + gr * Math.sin(ang(1))}`, fill: 'none', stroke: ACCENT, 'stroke-width': 54, opacity: .5 }, G);
  for (let k = 0; k <= 6; k++) { const a = ang(k); el('line', { x1: gx + (gr - 40) * Math.cos(a), y1: gy + (gr - 40) * Math.sin(a), x2: gx + (gr + 40) * Math.cos(a), y2: gy + (gr + 40) * Math.sin(a), stroke: '#cfc6ff', 'stroke-width': 4 }, G); txt(G, gx + (gr + 64) * Math.cos(a), gy + (gr + 64) * Math.sin(a) + 14, String(k), 40, '#cfc6ff', 700); }
  const wa = ang(1); el('line', { x1: gx + (gr - 60) * Math.cos(wa), y1: gy + (gr - 60) * Math.sin(wa), x2: gx + (gr + 60) * Math.cos(wa), y2: gy + (gr + 60) * Math.sin(wa), stroke: WATER, 'stroke-width': 10 }, G);
  const wlab = label(gx + (gr - 150) * Math.cos(wa) + 40, gy + (gr - 150) * Math.sin(wa) + 10, 'WATER 1.0', '#0c3a4a', WATER, 34);
  const nS = el('line', { x1: gx, y1: gy, x2: gx - gr + 70, y2: gy, stroke: GOLD, 'stroke-width': 12, 'stroke-linecap': 'round' }, G);
  const nE = el('line', { x1: gx, y1: gy, x2: gx - gr + 70, y2: gy, stroke: '#3d8bff', 'stroke-width': 12, 'stroke-linecap': 'round', opacity: 0 }, G);
  el('circle', { cx: gx, cy: gy, r: 26, fill: '#fff' }, G);
  tl.to(G, { opacity: 1, duration: .25 }, S[11] - .1); showAt(wlab, S[11]);
  tl.fromTo(nS, { rotation: 0, svgOrigin: `${gx} ${gy}` }, { rotation: (0.69 / 6) * 180, svgOrigin: `${gx} ${gy}`, duration: .9, ease: 'back.out(1.6)', immediateRender: true }, at(11, 'zero') - .1);
  const c1 = counter(gx, 620, at(11, 'zero') - .1, .9, 0, 0.7, { dec: 1, suf: ' g/cm³', sub: 'Saturn, on average', size: 100, color: GOLD });
  interrupt('shift', at(11, 'grams') - .05, 1.1);
  hideAt(c1, S[12] - .1);
  tl.set(nE, { opacity: 1 }, S[12]);
  tl.fromTo(nE, { rotation: 0, svgOrigin: `${gx} ${gy}` }, { rotation: (5.5 / 6) * 180, svgOrigin: `${gx} ${gy}`, duration: 1, ease: 'back.out(1.4)', immediateRender: true }, at(12, 'five') - .1);
  const c2 = counter(gx, 620, at(12, 'five') - .1, 1, 0, 5.5, { dec: 1, suf: ' g/cm³', sub: 'Earth: rock and iron', size: 100, color: '#7fb2ff' });
  hideAt(c2, S[13] - .1); hideAt(wlab, S[13] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 13-15: a cup of average Saturn vs a cup of water
(function () {
  const g = scene();
  const band = el('g', {}, g);
  for (let k = 0; k < 7; k++) el('rect', { x: -400, y: 560 + k * 62, width: 1900, height: 60, fill: SAT[k % 4], opacity: .5 - k * .05 }, band);
  tl.fromTo(band, { x: 0 }, { x: -300, duration: D[13] + .4, ease: 'none', immediateRender: false }, S[13]);
  const cup = (parent, fill) => { const c = el('g', {}, parent); el('path', { d: 'M-80,-90 L80,-90 L62,90 L-62,90 Z', fill: fill, opacity: .9 }, c); el('path', { d: 'M-80,-90 L80,-90 L62,90 L-62,90 Z', fill: 'none', stroke: '#e6f4ff', 'stroke-width': 6 }, c); el('path', { d: 'M80,-60 q50,10 40,60 q-8,30 -46,30', fill: 'none', stroke: '#e6f4ff', 'stroke-width': 8 }, c); return c; };
  const cs = el('g', {}, g), cpos = holder(cs, 300, 700); const c1 = cup(cpos, '#e8c98a');
  const gas = []; for (let k = 0; k < 16; k++) gas.push(el('circle', { cx: (rnd() - .5) * 110, cy: -60 + rnd() * 140, r: 6 + rnd() * 10, fill: '#fff3c9', opacity: .5 }, c1));
  whip(prev, g, S[13] - .02, 1);
  tl.fromTo(cpos, { attr: { transform: 'translate(160 600) rotate(-35)' } }, { attr: { transform: 'translate(300 700) rotate(0)' }, duration: D[13] - .2, ease: 'power2.inOut', immediateRender: false }, S[13]);
  tl.to(band, { opacity: 0, duration: .3 }, S[14] - .15);
  // scales
  const scale = (x, col) => { const s = el('g', {}, g); el('rect', { x: x - 150, y: 820, width: 300, height: 40, rx: 12, fill: '#cfd3f0' }, s); el('rect', { x: x - 170, y: 860, width: 340, height: 130, rx: 24, fill: '#2a2366', stroke: col, 'stroke-width': 5 }, s); return s; };
  const sc1 = scale(300, GOLD); gsap.set(sc1, { opacity: 0 });
  tl.to(sc1, { opacity: 1, duration: .2 }, S[14] - .1);
  tl.to(cpos, { attr: { transform: 'translate(300 720) rotate(0)' }, duration: .3 }, S[14] - .1);
  const n1 = counter(300, 925, at(14, 'hundred') - .2, 1, 0, 160, { suf: ' g', size: 84, color: GOLD });
  const ws = el('g', {}, g); cup(holder(ws, 780, 720), '#3fa8e0'); gsap.set(ws, { opacity: 0 });
  const sc2 = scale(780, WATER); gsap.set(sc2, { opacity: 0 });
  tl.to([sc2, ws], { opacity: 1, duration: .2 }, S[15] - .05); pop(ws, 780, 720, S[15], .4);
  const n2 = counter(780, 925, at(15, 'two') - .2, 1, 0, 240, { suf: ' g', size: 84, color: WATER });
  tl.to(sc1, { y: -14, duration: .5, ease: 'power2.out' }, at(15, 'two') + .6); tl.to(cs, { y: -14, duration: .5, ease: 'power2.out' }, at(15, 'two') + .6);
  tl.to(sc2, { y: 14, duration: .5, ease: 'power2.out' }, at(15, 'two') + .6); tl.to(ws, { y: 14, duration: .5, ease: 'power2.out' }, at(15, 'two') + .6);
  const lt = label(300, 1090, 'LIGHTER', GOLD, INK, 40); showAt(lt, at(15, 'two') + .7);
  hideAt(n1, S[16] - .1); hideAt(n2, S[16] - .1); hideAt(lt, S[16] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 16: inside the cup: hydrogen and helium
(function () {
  const g = scene();
  el('circle', { cx: CX, cy: 850, r: 300, fill: '#e8c98a', opacity: .12 }, g);
  el('circle', { cx: CX, cy: 850, r: 300, fill: 'none', stroke: '#ffe2a6', 'stroke-width': 4, opacity: .5 }, g);
  const atoms = [];
  for (let k = 0; k < 14; k++) {
    const he = k % 5 === 4, a = el('g', {}, g);
    el('circle', { cx: 0, cy: 0, r: he ? 46 : 34, fill: he ? '#ff8fb8' : '#9cc4ff', opacity: .9 }, a);
    txt(a, 0, he ? 13 : 12, he ? 'He' : 'H', he ? 36 : 34, INK);
    const ang = rnd() * 6.28, rr = rnd() * 220, x0 = CX + rr * Math.cos(ang), y0 = 850 + rr * Math.sin(ang);
    gsap.set(a, { x: x0, y: y0, opacity: 0 }); atoms.push(a);
    tl.to(a, { opacity: 1, duration: .15 }, S[16] + .1 + k * .05);
    for (let j = 0; j < 4; j++) { const a2 = rnd() * 6.28, r2 = rnd() * 230; tl.to(a, { x: CX + r2 * Math.cos(a2), y: 850 + r2 * Math.sin(a2), duration: .75, ease: 'sine.inOut' }, S[16] + .2 + j * .75); }
  }
  lensZoom(prev, g, S[16] - .05, 300, 720);
  interrupt('black', at(16, 'hydrogen') - .42, .42);
  const h = label(330, 600, 'HYDROGEN', '#2f5fd0', '#fff', 44), he = label(780, 1110, 'HELIUM', '#c0407a', '#fff', 44);
  showAt(h, at(16, 'hydrogen') - .05); showAt(he, at(16, 'helium') - .05);
  hideAt(h, S[17] - .1); hideAt(he, S[17] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 17: on paper only: the gas ball wouldn't really bob
(function () {
  const g = scene();
  ocean(g, 990);
  const s = el('g', {}, g); saturn(s, CX, 860, 170, { ring: '#f0d9a0' });
  const wisps = []; for (let k = 0; k < 10; k++) wisps.push(el('ellipse', { cx: CX + (rnd() - .5) * 300, cy: 860 + (rnd() - .5) * 260, rx: 60 + rnd() * 90, ry: 20 + rnd() * 30, fill: '#ffe7b0', opacity: 0, filter: 'url(#glowSm)' }, g));
  whip(prev, g, S[17] - .02, -1);
  tl.fromTo(s, { y: -6 }, { y: 8, duration: .7, yoyo: true, repeat: 1, ease: 'sine.inOut', immediateRender: false }, S[17]);
  tl.to(s, { opacity: 0, scale: 1.25, svgOrigin: `${CX} 860`, duration: 1, ease: 'power2.in' }, at(17, 'gas') + .4);
  wisps.forEach((w, k) => { tl.to(w, { opacity: .55, duration: .4 }, at(17, 'gas') + .5 + k * .04); tl.to(w, { x: (rnd() - .5) * 300, y: -60 - rnd() * 120, opacity: 0, duration: 1.6, ease: 'power1.out' }, at(17, 'gas') + .9 + k * .04); });
  const stamp = el('g', {}, g), stampR = el('g', { transform: 'rotate(-10 540 760)' }, stamp);
  el('rect', { x: 230, y: 700, width: 620, height: 120, rx: 16, fill: 'none', stroke: '#ff5d73', 'stroke-width': 10 }, stampR);
  txt(stampR, CX, 785, 'THOUGHT EXPERIMENT', 50, '#ff5d73');
  gsap.set(stamp, { opacity: 0 });
  tl.set(stamp, { opacity: 1 }, at(17, 'toy') - .1); pop(stamp, CX, 760, at(17, 'toy') - .1, 2.2, .3);
  prev = g;
})();

// ---------------------------------------------- beat 18: would Jupiter sink or float?
(function () {
  const g = scene();
  ocean(g, 1000);
  const j = el('g', {}, g); jupiter(j, CX, 780, 170);
  rays(g, CX, 780, { col: '#ffcf9a', n: 10, len: 600, op: .16 });
  collapse(prev, g, S[18] - .02, CX, 860);
  tl.fromTo(j, { y: -10 }, { y: 10, duration: .8, yoyo: true, repeat: 2, ease: 'sine.inOut', immediateRender: false }, S[18]);
  const sk = label(300, 1100, 'SINK', '#2f5fd0', '#fff', 52), fl = label(780, 1100, 'FLOAT', GOLD, INK, 52);
  showAt(sk, at(18, 'sink') - .1); showAt(fl, at(18, 'float') - .1);
  const q = txt(g, 900, 640, '?', 160, '#fff'); gsap.set(q, { opacity: 0 }); tl.to(q, { opacity: 1, duration: .1 }, at(18, 'float') + .1); pop(q, 900, 590, at(18, 'float') + .1, .3);
})();
