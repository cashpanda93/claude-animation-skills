// 02 · HD 189733 b. Visual zone y 520-1180, centre (540, 855).
const CX = 540, CY = 855;
const COBALT = ['#1f4fd6', '#2f6bff', '#163aa6', '#5a95ff'];
const EARTH = ['#2f7dff', '#3fd28f'];
const ORANGE = '#ff8a3c';

function glassPlanet(parent, cx, cy, r) { return sphere(parent, cx, cy, r, COBALT, { bands: true, haloCol: '#3d7bff', haloOp: .55, night: .62 }); }
function clipCircle(parent, cx, cy, r) { const id = 'cc' + Math.floor(rnd() * 1e9); const cp = el('clipPath', { id }, parent); el('circle', { cx, cy, r }, cp); return el('g', { 'clip-path': `url(#${id})` }, parent); }
// horizontal glass streaks inside a planet's disc
function streaks(parent, cx, cy, r, n) {
  const g = clipCircle(parent, cx, cy, r), lines = [];
  for (let k = 0; k < n; k++) {
    const y = cy - r * .85 + rnd() * r * 1.7, x = cx - r + rnd() * r * 2, len = 40 + rnd() * 110;
    const l = el('line', { x1: x, y1: y, x2: x + len, y2: y + len * .06, stroke: rnd() < .7 ? '#dff6ff' : GOLD, 'stroke-width': 2 + rnd() * 3, 'stroke-linecap': 'round', opacity: .55 + rnd() * .4 }, g);
    lines.push(l);
  }
  return { g, lines };
}
function animateStreaks(lines, t, dur, speed) {
  lines.forEach(l => { const d = .5 + rnd() * .6; tl.fromTo(l, { x: -300 }, { x: 500, duration: d / (speed || 1), ease: 'none', repeat: Math.max(0, Math.floor(dur / d) - 1), immediateRender: false }, t + rnd() * .3); });
}
function starDisc(parent, cx, cy, r) {
  const g = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 1.6, fill: ORANGE, opacity: .35, filter: 'url(#glowBig)' }, g);
  el('circle', { cx, cy, r, fill: '#ffb347' }, g);
  el('circle', { cx: cx - r * .2, cy: cy - r * .2, r: r * .7, fill: '#ffd27a', opacity: .7, filter: 'url(#glow)' }, g);
  return g;
}

// ------------------------------------------------ OPENING: the cobalt planet with glass streaking across it
function OPENING(g) {
  el('circle', { cx: 1040, cy: 560, r: 200, fill: ORANGE, opacity: .3, filter: 'url(#glowBig)' }, g);
  glassPlanet(g, CX, CY, 330);
  return streaks(g, CX, CY, 330, 46);
}

// ---------------------------------------------- beat 0: streaks race across
const s0 = scene(true);
(function () {
  const { lines } = OPENING(s0);
  animateStreaks(lines, .04, D[0] + .4, 1);
  zoom(s0, CX, CY, 0, D[0] + .3, 1, 1.1);
  out(s0, S[1] - .05, .15);
})();

// ---------------------------------------------- beats 1-2: looks calm... it's not
(function () {
  const g = scene();
  const p = glassPlanet(g, CX, CY, 280);
  const { g: sg, lines } = streaks(g, CX, CY, 280, 40); gsap.set(sg, { opacity: 0 });
  cut(g, S[1] - .05, .15);
  zoom(g, CX, CY, S[1], D[1], .9, 1, 'power1.out');
  tl.fromTo(p, { rotation: -4, svgOrigin: `${CX} ${CY}` }, { rotation: 3, svgOrigin: `${CX} ${CY}`, duration: D[1], ease: 'sine.inOut', immediateRender: false }, S[1]);
  // "It's not." glitch: streaks slam on, shake, colour flash
  const tn = at(2, 'not');
  tl.set(sg, { opacity: 1 }, tn - .05);
  animateStreaks(lines, tn - .05, D[2] + .4, 1.6);
  shake(tn, 22, .4); flash(tn, '#5fe3ff', .3);
  out(g, S[3] - .05, .12);
})();

// ---------------------------------------------- beat 3: 64 light-years
(function () {
  const g = scene();
  const e = sphere(g, 190, CY, 70, EARTH, { haloCol: '#3d8bff' });
  const p = glassPlanet(g, 860, CY, 120);
  const beam = el('path', { d: `M270,${CY} L730,${CY}`, stroke: GOLD, 'stroke-width': 6, 'stroke-dasharray': '2 16', 'stroke-linecap': 'round' }, g);
  const el1 = label(190, CY + 120, 'EARTH', '#2f7dff', '#fff', 30);
  cut(g, S[3] - .05, .12);
  pop(e, 190, CY, S[3], .4); pop(p, 860, CY, S[3] + .25, .4);
  showAt(el1, S[3] + .1);
  draw(beam, S[3] + .2, D[3] - .4, 'none');
  tl.fromTo(beam, { strokeDashoffset: 0 }, { strokeDashoffset: -180, duration: D[3], ease: 'none', immediateRender: false }, S[3] + D[3] - .2);
  const n = counter(CX, 1090, at(3, 'sixty') - .1, 1, 0, 64, { sub: 'light-years away', size: 130 });
  hideAt(n, S[4] - .1); hideAt(el1, S[4] - .1);
  out(g, S[4] - .05, .15);
})();

// ---------------------------------------------- beat 4: a year = two days (tight fast orbit)
(function () {
  const g = scene();
  starDisc(g, CX, CY, 165);
  const orbit = el('ellipse', { cx: CX, cy: CY, rx: 330, ry: 95, fill: 'none', stroke: '#9fc0ff', 'stroke-width': 3, opacity: .5, 'stroke-dasharray': '8 10' }, g);
  const m = el('g', {}, g); glassPlanet(m, 0, 0, 46);
  cut(g, S[4] - .05, .12);
  const st = { a: 0 };
  const f = () => { const x = CX + 330 * Math.cos(st.a), y = CY + 95 * Math.sin(st.a); m.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)})`);
    // behind the star on the far half of the orbit
    if (Math.sin(st.a) < 0 && m.previousSibling !== orbit) g.insertBefore(m, g.firstChild.nextSibling ? g.children[0] : null);
    else if (Math.sin(st.a) >= 0 && g.lastChild !== m) g.appendChild(m); };
  f(); tl.to(st, { a: Math.PI * 4.5, duration: D[4] + .1, ease: 'none', onUpdate: f }, S[4]);
  const n = counter(CX, 1110, at(4, 'year'), 1, 0, 2.2, { dec: 1, suf: ' DAYS', sub: 'one full orbit = one year', size: 110 });
  hideAt(n, S[5] - .1);
  out(g, S[5] - .05, .15);
})();

// ---------------------------------------------- beat 5: about 1,000 °C (thermometer)
(function () {
  const g = scene();
  const p = glassPlanet(g, 400, CY, 230);
  el('circle', { cx: 400 + 250, cy: CY - 80, r: 180, fill: ORANGE, opacity: .35, filter: 'url(#glowBig)' }, g);
  const th = el('g', {}, g);
  el('rect', { x: 800, y: 600, width: 64, height: 440, rx: 32, fill: '#1b1650', stroke: '#cfc6ff', 'stroke-width': 4 }, th);
  el('circle', { cx: 832, cy: 1060, r: 56, fill: '#ff3d3d', stroke: '#cfc6ff', 'stroke-width': 4 }, th);
  const fill = el('rect', { x: 816, y: 620, width: 32, height: 420, rx: 16, fill: '#ff3d3d' }, th);
  gsap.set(fill, { scaleY: 0, svgOrigin: '832 1040' });
  cut(g, S[5] - .05, .12);
  tl.to(fill, { scaleY: 1, svgOrigin: '832 1040', duration: 1.1, ease: 'power2.out' }, at(5, 'thousand') - .2);
  const n = counter(400, 1110, at(5, 'thousand') - .2, 1.1, 0, 1000, { pre: '~', suf: '°C', size: 110, color: '#ff8a5c' });
  hideAt(n, S[6] - .1);
  zoom(g, CX, CY, S[5], D[5], 1, 1.08);
  out(g, S[6] - .05, .15);
})();

// ---------------------------------------------- beat 6: how do we know? a generic space telescope turns
(function () {
  const g = scene();
  const sc = el('g', {}, g);
  el('rect', { x: 380, y: 800, width: 300, height: 110, rx: 18, fill: '#c9cde0' }, sc);
  el('rect', { x: 660, y: 790, width: 60, height: 130, rx: 10, fill: '#8d93b8' }, sc);
  el('ellipse', { cx: 380, cy: 855, rx: 22, ry: 55, fill: '#1b1650', stroke: '#8d93b8', 'stroke-width': 6 }, sc);
  for (const y of [720, 940]) { const p = el('rect', { x: 470, y, width: 150, height: 50, fill: '#2b4fb3', stroke: '#9fb5ff', 'stroke-width': 3 }, sc); for (let k = 1; k < 5; k++) el('line', { x1: 470 + k * 30, y1: y, x2: 470 + k * 30, y2: y + 50, stroke: '#9fb5ff', 'stroke-width': 2 }, sc); }
  starPt(g, 150, 640, 20);
  cut(g, S[6] - .05, .12);
  tl.fromTo(sc, { rotation: 20, svgOrigin: '540 855' }, { rotation: -14, svgOrigin: '540 855', duration: D[6] + .2, ease: 'power2.out', immediateRender: false }, S[6]);
  out(g, S[7] - .05, .15);
})();

// ---------------------------------------------- beats 7-8: it slips behind its star; the blue light dips
(function () {
  const g = scene();
  const sx = CX, sy = 800;
  const pl = el('g', {}, g); glassPlanet(pl, 0, 0, 52);
  const star = starDisc(g, sx, sy, 210);
  const tag = label(CX, 560, 'HUBBLE · 2013', '#2a1f66', GOLD, 34);
  cut(g, S[7] - .05, .12);
  showAt(tag, at(7, '2013'));
  const st = { x: 960 }; const f = () => pl.setAttribute('transform', `translate(${st.x} ${sy - 10})`);
  f(); tl.to(st, { x: 520, duration: D[7] - .2, ease: 'power1.inOut', onUpdate: f }, S[7]);
  hideAt(tag, S[8] - .1);
  // beat 8: light bars, the blue bar drops on "vanished"
  const bars = el('g', {}, g); gsap.set(bars, { opacity: 0 });
  const blue = el('rect', { x: 330, y: 1060 - 120, width: 150, height: 120, rx: 10, fill: '#3d8bff' }, bars);
  el('rect', { x: 600, y: 1060 - 120, width: 150, height: 120, rx: 10, fill: '#ff5a5a' }, bars);
  el('line', { x1: 300, y1: 1060, x2: 780, y2: 1060, stroke: '#cfc6ff', 'stroke-width': 4 }, bars);
  const lb = label(405, 1110, 'BLUE', '#3d8bff', '#fff', 30), lr = label(675, 1110, 'RED', '#ff5a5a', '#fff', 30);
  tl.to(star, { y: -120, scale: .55, svgOrigin: `${sx} ${sy}`, duration: .35, ease: 'power2.inOut' }, S[8] - .1);
  tl.to(pl, { opacity: 0, duration: .1 }, S[8] - .1);
  tl.to(bars, { opacity: 1, duration: .2 }, S[8]); showAt(lb, S[8]); showAt(lr, S[8]);
  tl.to(blue, { scaleY: .55, svgOrigin: '405 1060', duration: .45, ease: 'power3.in' }, at(8, 'vanished') + .1);
  const dip = label(405, 900, '▼ DIPS', '#ffffff', '#1f4fd6', 30);
  showAt(dip, at(8, 'vanished') + .4);
  hideAt(lb, S[9] - .1); hideAt(lr, S[9] - .1); hideAt(dip, S[9] - .1);
  out(g, S[9] - .05, .15);
})();

// ---------------------------------------------- beat 9: blue light bounces off the planet
(function () {
  const g = scene();
  starDisc(g, 1000, 600, 120);
  glassPlanet(g, 470, 930, 200);
  const rays = [];
  for (let k = 0; k < 5; k++) { const r = el('path', { d: `M940,${640 + k * 14} L${560 + k * 10},${820 + k * 26}`, stroke: '#ffd27a', 'stroke-width': 5, 'stroke-linecap': 'round', opacity: .9 }, g); rays.push(r); }
  const bounce = [];
  for (let k = 0; k < 5; k++) { const b = el('path', { d: `M${400 + k * 26},${760 + k * 10} L${120 + k * 40},${560 + k * 18}`, stroke: '#5fb3ff', 'stroke-width': 6, 'stroke-linecap': 'round' }, g); bounce.push(b); }
  cut(g, S[9] - .05, .12);
  rays.forEach((r, k) => draw(r, S[9] + k * .08, .5));
  bounce.forEach((b, k) => { gsap.set(b, { opacity: 0 }); tl.set(b, { opacity: 1 }, at(9, 'reflected') - .3 + k * .08); draw(b, at(9, 'reflected') - .3 + k * .08, .5); });
  out(g, S[10] - .05, .15);
})();

// ---------------------------------------------- beats 10-11: silicate haze, then molten glass droplets
(function () {
  const g = scene();
  const limb = clipCircle(g, CX, 1700, 1000);
  el('circle', { cx: CX, cy: 1700, r: 1000, fill: '#0f2a78' }, limb);
  el('rect', { x: 0, y: 1150, width: 1080, height: 800, fill: '#07051c', opacity: .55 }, limb);
  for (let k = 0; k < 7; k++) el('rect', { x: -400, y: 700 + k * 90, width: 1900, height: 34 + rnd() * 30, fill: COBALT[k % 4], opacity: .35 }, limb);
  el('circle', { cx: CX, cy: 1700, r: 1010, fill: 'none', stroke: '#8ec2ff', 'stroke-width': 18, opacity: .5, filter: 'url(#glowSm)' }, g);
  const parts = [];
  for (let k = 0; k < 70; k++) {
    const x = 80 + rnd() * 920, y = 540 + rnd() * 480, s = 8 + rnd() * 10;
    const p = el('path', { d: `M${x},${y - s} L${x + s * .7},${y} L${x},${y + s} L${x - s * .7},${y} Z`, fill: '#dff6ff', opacity: 0 }, g);
    parts.push([p, x, y]);
  }
  cut(g, S[10] - .05, .12);
  zoom(g, CX, 900, S[10], D[10] + D[11], 1, 1.15);
  parts.forEach(([p], k) => { tl.to(p, { opacity: .9, duration: .2 }, at(10, 'silicate') - .3 + k * .02); tl.to(p, { opacity: .35, duration: .3, yoyo: true, repeat: 3 }, S[10] + 1.6 + rnd()); });
  // beat 11: they glow orange and swell into droplets
  parts.forEach(([p, x, y], k) => {
    if (k % 3) { tl.to(p, { opacity: 0, duration: .3 }, S[11] + .2); return; }
    const drop = el('g', { opacity: 0 }, g);
    el('circle', { cx: x, cy: y, r: 16, fill: '#ff9a3c', opacity: .5, filter: 'url(#glowSm)' }, drop);
    el('circle', { cx: x, cy: y, r: 11, fill: '#ffb85c' }, drop);
    el('circle', { cx: x - 3, cy: y - 4, r: 3.5, fill: '#fff', opacity: .9 }, drop);
    tl.to(p, { opacity: 0, duration: .15 }, at(11, 'drops') - .2 + k * .01);
    tl.to(drop, { opacity: 1, duration: .15 }, at(11, 'drops') - .2 + k * .01);
    pop(drop, x, y, at(11, 'drops') - .2 + k * .01, .1, .4);
  });
  out(g, S[12] - .05, .15);
})();

// ---------------------------------------------- beat 12: brutal winds, streaks across the whole frame
(function () {
  const g = scene();
  const ls = [];
  for (let k = 0; k < 60; k++) { const y = 540 + rnd() * 640, len = 120 + rnd() * 320; ls.push(el('line', { x1: 0, y1: y, x2: len, y2: y, stroke: rnd() < .7 ? '#bfe3ff' : GOLD, 'stroke-width': 2 + rnd() * 5, 'stroke-linecap': 'round', opacity: .4 + rnd() * .5 }, g)); }
  cut(g, S[12] - .05, .08);
  ls.forEach(l => tl.fromTo(l, { x: -500 - rnd() * 400 }, { x: 1400, duration: .45 + rnd() * .3, ease: 'none', repeat: 3, immediateRender: false }, S[12] + rnd() * .3));
  shake(at(12, 'brutal'), 16, .5);
  out(g, S[13] - .05, .12);
})();

// ---------------------------------------------- beat 13: speedometer to 8,700 km/h
(function () {
  const g = scene();
  const dx = CX, dy = 960, R = 300;
  el('path', { d: `M${dx - R},${dy} A${R},${R} 0 0 1 ${dx + R},${dy}`, fill: 'none', stroke: '#2a2560', 'stroke-width': 46, 'stroke-linecap': 'round' }, g);
  const arc = el('path', { d: `M${dx - R},${dy} A${R},${R} 0 0 1 ${dx + R},${dy}`, fill: 'none', stroke: '#ff5a3c', 'stroke-width': 46, 'stroke-linecap': 'round' }, g);
  for (let k = 0; k <= 10; k++) { const a = Math.PI + k / 10 * Math.PI; el('line', { x1: dx + (R - 50) * Math.cos(a), y1: dy + (R - 50) * Math.sin(a), x2: dx + (R - 80) * Math.cos(a), y2: dy + (R - 80) * Math.sin(a), stroke: '#cfc6ff', 'stroke-width': k % 5 ? 3 : 6 }, g); }
  const needle = el('g', {}, g);
  el('path', { d: `M${dx - 14},${dy} L${dx},${dy - R + 70} L${dx + 14},${dy} Z`, fill: GOLD }, needle);
  el('circle', { cx: dx, cy: dy, r: 26, fill: GOLD }, g);
  cut(g, S[13] - .05, .12);
  draw(arc, at(13, 'eight') - .1, 1.1, 'power2.out');
  tl.fromTo(needle, { rotation: -90, svgOrigin: `${dx} ${dy}` }, { rotation: 78, svgOrigin: `${dx} ${dy}`, duration: 1.1, ease: 'back.out(1.4)', immediateRender: false }, at(13, 'eight') - .1);
  gsap.set(needle, { rotation: -90, svgOrigin: `${dx} ${dy}` });
  const n = counter(CX, 1090, at(13, 'eight') - .1, 1.1, 0, 8700, { suf: ' KM/H', size: 116 });
  shake(at(13, 'eight') + 1.0, 10, .3);
  hideAt(n, S[14] - .1);
  out(g, S[14] - .05, .12);
})();

// ---------------------------------------------- beats 14-15: comparison bars, sound (x7) then jet (x10)
(function () {
  const g = scene();
  const x0 = 150, unit = 74;
  const row = (y, col, name) => { const r = el('rect', { x: x0, y, width: unit, height: 70, rx: 12, fill: col }, g); const l = label(x0 + 80, y - 40, name, '#1b1650', '#fff', 30); return [r, l]; };
  const [rs, ls] = row(640, '#8d93b8', 'SOUND');
  const [rw, lw] = row(820, '#3d8bff', 'WIND ON HD 189733 b');
  gsap.set(ls, {}); gsap.set(lw, {});
  cut(g, S[14] - .05, .12);
  showAt(ls, S[14]); showAt(lw, S[14] + .1);
  tl.fromTo(rw, { attr: { width: unit } }, { attr: { width: unit * 7 }, duration: .9, ease: 'power3.out', immediateRender: false }, at(14, 'seven') - .1);
  const n7 = counter(CX, 1060, at(14, 'seven') - .1, .9, 1, 7, { suf: '×', sub: 'the speed of sound', size: 120 });
  hideAt(n7, S[15] - .1); hideAt(ls, S[15] - .1);
  // beat 15: the jet row replaces sound, wind stretches to 10x
  const jet = el('g', {}, g); gsap.set(jet, { opacity: 0 });
  el('path', { d: 'M0,0 L60,-5 L82,-34 L94,-34 L86,-5 L122,-4 Q134,0 122,4 L86,5 L94,34 L82,34 L60,5 L0,4 Z', fill: '#fff' }, jet);
  const jx = { x: x0 }; const fj = () => jet.setAttribute('transform', `translate(${jx.x} 675)`); fj();
  tl.to(rs, { opacity: 0, duration: .15 }, S[15]);
  tl.to(jet, { opacity: 1, duration: .15 }, S[15]);
  const lj = label(x0 + 80, 600, 'PASSENGER JET', '#1b1650', '#fff', 30);
  showAt(lj, S[15]);
  tl.to(jx, { x: x0 + 70, duration: D[15], ease: 'none', onUpdate: fj }, S[15]);
  tl.to(rw, { attr: { width: unit * 10 }, duration: .8, ease: 'power3.out' }, at(15, 'ten') - .1);
  const n10 = counter(CX, 1060, at(15, 'ten') - .1, .8, 1, 10, { suf: '×', sub: 'faster than a passenger jet', size: 120 });
  hideAt(n10, S[16] - .1); hideAt(lj, S[16] - .1); hideAt(lw, S[16] - .1);
  out(g, S[16] - .05, .12);
})();

// ---------------------------------------------- beat 16: droplets fall, then whip sideways
(function () {
  const g = scene();
  glassPlanet(g, CX, CY, 300);
  const drops = [];
  for (let k = 0; k < 28; k++) {
    const x = 260 + rnd() * 560, y = 580 + rnd() * 300;
    const d = el('g', {}, g);
    el('circle', { cx: 0, cy: 0, r: 13, fill: '#ff9a3c', opacity: .45, filter: 'url(#glowSm)' }, d);
    el('ellipse', { cx: 0, cy: 0, rx: 8, ry: 10, fill: '#ffc078' }, d);
    d.setAttribute('transform', `translate(${x} ${y})`); drops.push([d, x, y]);
  }
  cut(g, S[16] - .05, .12);
  const ts = at(16, 'sideways');
  drops.forEach(([d, x, y]) => {
    const st = { u: 0, v: 0 };
    const f = () => d.setAttribute('transform', `translate(${x + st.v * 900} ${y + st.u * 120}) scale(${1 + st.v * 1.6} ${1 - st.v * .4})`);
    tl.to(st, { u: 1, duration: ts - S[16], ease: 'power1.in', onUpdate: f }, S[16]);
    tl.to(st, { v: 1, duration: .5 + rnd() * .3, ease: 'power2.in', onUpdate: f }, ts - .15 + rnd() * .15);
  });
  shake(ts, 14, .4);
  out(g, S[17] - .05, .12);
})();

// ---------------------------------------------- beat 17: blue doesn't mean water (split)
(function () {
  const g = scene();
  const e = sphere(g, 290, CY, 190, EARTH, { haloCol: '#3d8bff' });
  const p = glassPlanet(g, 790, CY, 190);
  const { lines } = streaks(g, 790, CY, 190, 22);
  const neq = el('text', { x: CX, y: CY + 40, 'text-anchor': 'middle', fill: GOLD, 'font-size': 120, 'font-family': 'Inter Tight', 'font-weight': 800 }, g); neq.textContent = '≠';
  const l1 = label(290, CY + 240, 'WATER', '#2f7dff', '#fff', 34), l2 = label(790, CY + 240, 'GLASS + WIND', '#1f4fd6', '#fff', 34);
  cut(g, S[17] - .05, .12);
  pop(e, 290, CY, S[17], .5); pop(p, 790, CY, S[17] + .15, .5);
  showAt(l1, S[17] + .2); showAt(l2, S[17] + .35);
  animateStreaks(lines, S[17], D[17] + .4, 1.2);
  pulse(neq, CX, CY, at(17, 'water'), .25);
  hideAt(l1, S[18] - .1); hideAt(l2, S[18] - .1);
  out(g, S[18] - .05, .12);
})();

// ---------------------------------------------- beat 18: which is worse? two choice cards
(function () {
  const g = scene();
  const card = (x, title, col, icon) => {
    const c = el('g', {}, g);
    el('rect', { x: x - 200, y: 640, width: 400, height: 440, rx: 36, fill: '#15103f', stroke: col, 'stroke-width': 6 }, c);
    icon(c, x, 800);
    const t = el('text', { x, y: 1020, 'text-anchor': 'middle', fill: '#fff', 'font-size': 52, 'font-family': 'Inter Tight', 'font-weight': 800 }, c); t.textContent = title;
    return c;
  };
  const a = card(300, 'GLASS RAIN', '#ff9a3c', (c, x, y) => { for (let k = 0; k < 7; k++) { const dx = x - 100 + k * 34, dy = y - 60 + (k % 3) * 40; el('line', { x1: dx, y1: dy, x2: dx + 40, y2: dy + 8, stroke: '#ffc078', 'stroke-width': 7, 'stroke-linecap': 'round' }, c); } });
  const b = card(780, 'THE WIND', '#5fb3ff', (c, x, y) => { for (let k = 0; k < 4; k++) el('path', { d: `M${x - 120},${y - 60 + k * 40} q120,-30 220,0`, stroke: '#9fd0ff', 'stroke-width': 8, fill: 'none', 'stroke-linecap': 'round' }, c); });
  const vs = el('text', { x: CX, y: 880, 'text-anchor': 'middle', fill: GOLD, 'font-size': 64, 'font-family': 'Inter Tight', 'font-weight': 800 }, g); vs.textContent = 'VS';
  cut(g, S[18] - .05, .12);
  pop(a, 300, 860, at(18, 'glass') - .1, .3); pop(b, 780, 860, at(18, 'wind') - .1, .3);
  pulse(a, 300, 860, at(18, 'wind') + .6, .07); pulse(b, 780, 860, at(18, 'wind') + 1.1, .07);
})();
