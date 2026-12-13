// 01 · Gaia's dormant black holes. Visual zone: y 520-1180, centre (540, 850).
const CX = 540, CY = 850;

// a black hole: lensed photon ring + dark core (+ optional accretion disk, returned separately)
function blackHole(parent, cx, cy, r, withDisk) {
  const g = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 1.9, fill: PURPLE, opacity: .25, filter: 'url(#glowBig)' }, g);
  let back = null, front = null;
  if (withDisk) {
    back = el('g', {}, g);
    el('ellipse', { cx, cy, rx: r * 3.1, ry: r * .62, fill: 'none', stroke: '#ff9a3c', 'stroke-width': r * .5, opacity: .9, filter: 'url(#glowSm)' }, back);
    el('ellipse', { cx, cy, rx: r * 2.6, ry: r * .48, fill: 'none', stroke: GOLD, 'stroke-width': r * .22 }, back);
    el('circle', { cx, cy: cy - r * .05, r: r * 1.35, fill: 'none', stroke: '#ffd77a', 'stroke-width': r * .3, opacity: .8, filter: 'url(#glowSm)' }, back);
  }
  el('circle', { cx, cy, r: r * 1.12, fill: 'none', stroke: '#fff4cf', 'stroke-width': r * .1, filter: 'url(#glowSm)' }, g);
  el('circle', { cx, cy, r: r * 1.08, fill: 'none', stroke: '#ffe7a8', 'stroke-width': r * .05 }, g);
  el('circle', { cx, cy, r, fill: '#000' }, g);
  if (withDisk) front = el('path', { d: `M${cx - r * 2.6},${cy} A${r * 2.6},${r * .48} 0 0 0 ${cx + r * 2.6},${cy}`, fill: 'none', stroke: GOLD, 'stroke-width': r * .22 }, g);
  return { g, disk: withDisk ? [back, front] : null };
}
// a position-animated holder: outer <g> moved by attribute, inner free for gsap effects
function mover(parent, x, y) { const o = el('g', { transform: `translate(${x} ${y})` }, parent); return o; }
function orbitAnim(node, cx, cy, rx, ry, a0, a1, t, dur, trail) {
  const st = { a: a0 };
  const pos = () => [cx + rx * Math.cos(st.a), cy + ry * Math.sin(st.a)];
  const f = () => { const [x, y] = pos(); node.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)})`); };
  f(); tl.to(st, { a: a1, duration: dur, ease: 'none', onUpdate: f }, t);
}
function crosshair(parent, cx, cy, s, col) {
  const g = el('g', { stroke: col || '#c9bfff', 'stroke-width': 3, opacity: .8, fill: 'none' }, parent);
  el('circle', { cx, cy, r: s }, g);
  for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) el('line', { x1: cx + dx * s * .55, y1: cy + dy * s * .55, x2: cx + dx * s * 1.45, y2: cy + dy * s * 1.45 }, g);
  return g;
}
function sunIcon(parent, cx, cy, r) { const g = el('g', {}, parent); el('circle', { cx, cy, r: r * 2.4, fill: 'url(#starGlow)' }, g); el('circle', { cx, cy, r, fill: '#ffd560' }, g); return g; }

// ------------------------------------------------ OPENING (frame 0 and the loop frame): a star on an orbit around nothing
const ORX = 300, ORY = 120, A0 = -0.35;
function OPENING(g) {
  el('ellipse', { cx: CX, cy: CY, rx: ORX, ry: ORY, fill: 'none', stroke: GOLD, 'stroke-width': 3, opacity: .35, 'stroke-dasharray': '10 12' }, g);
  // a glowing trail behind the star
  const trail = []; for (let k = 0; k < 14; k++) { const a = A0 - k * .07; trail.push(`${(CX + ORX * Math.cos(a)).toFixed(1)},${(CY + ORY * Math.sin(a)).toFixed(1)}`); }
  el('polyline', { points: trail.join(' '), fill: 'none', stroke: GOLD, 'stroke-width': 10, 'stroke-linecap': 'round', opacity: .55, filter: 'url(#glowSm)' }, g);
  crosshair(g, CX, CY, 38);
  el('circle', { cx: CX, cy: CY, r: 90, fill: 'none', stroke: '#b7a6ff', 'stroke-width': 2, opacity: .3, filter: 'url(#soft)' }, g);
  starPt(g, CX + ORX * Math.cos(A0), CY + ORY * Math.sin(A0), 34);
}

// ---------------------------------------------- beat 0: the star swings around the empty point
const s0 = scene(true);
(function () {
  OPENING(s0);                                   // frame 0 is exactly the loop frame
  const still = [...s0.childNodes];
  const ch = still[2], trail = still[1], staticStar = still[still.length - 1];
  tl.set(staticStar, { opacity: 0 }, .04);
  tl.to(trail, { opacity: 0, duration: .5 }, .04);
  const halo = still[3];
  tl.to(halo, { attr: { r: 130 }, opacity: 0, duration: 1.4, repeat: 1, ease: 'power1.out' }, .3);
  const m = mover(s0, 0, 0);
  starPt(m, 0, 0, 34);
  gsap.set(m, { opacity: 0 }); tl.set(m, { opacity: 1 }, .04);
  orbitAnim(m, CX, CY, ORX, ORY, A0, A0 + 2.6, 0, D[0] + .3);
  tl.to(ch, { rotation: 90, svgOrigin: `${CX} ${CY}`, duration: D[0], ease: 'power1.inOut' }, .04);
  zoom(s0, CX, CY, 0, D[0] + .3, 1, 1.12);
  out(s0, S[1] - .05, .15);
})();

// ---------------------------------------------- beats 1-3: invisible, no food no glow, dormant
(function () {
  const g = scene();
  const { g: bh, disk } = blackHole(g, CX, CY, 95, true);
  cut(g, S[1] - .05, .1);
  pop(bh, CX, CY, S[1], .6);
  tl.fromTo(disk, { rotation: -6, svgOrigin: `${CX} ${CY}` }, { rotation: 6, svgOrigin: `${CX} ${CY}`, duration: D[1] + D[2], ease: 'sine.inOut', immediateRender: false }, S[1]);
  // "invisible": everything but the disk dims at the end of beat 1, flickers back for beat 2
  tl.to(bh, { opacity: .25, duration: .35 }, at(1, 'invisible'));
  tl.to(bh, { opacity: 1, duration: .25 }, S[2]);
  // beat 2: the disk drains away on "glow"
  tl.to(disk, { opacity: 0, duration: .9, ease: 'power2.in' }, at(2, 'glow') - .4);
  drift(g, S[2], D[2] + D[3], 40, 0);
  // beat 3: dormant, a slow lensing ripple
  const rip = el('circle', { cx: CX, cy: CY, r: 120, fill: 'none', stroke: '#cbbcff', 'stroke-width': 4, opacity: 0 }, g);
  tl.fromTo(rip, { attr: { r: 110 }, opacity: .7 }, { attr: { r: 300 }, opacity: 0, duration: 1.4, ease: 'power1.out', immediateRender: false }, S[3]);
  zoom(bh, CX, CY, S[3], D[3], 1, 1.15);
  const zz = label(CX, CY + 230, 'NOT FEEDING · NO LIGHT', '#2a1f66', '#d8ceff', 34);
  showAt(zz, at(3, 'dormant'));
  hideAt(zz, S[4] - .1);
  out(g, S[4] - .05, .15);
})();

// ---------------------------------------------- beats 4-5: how do you find one? watch the neighbours
(function () {
  const g = scene();
  const field = el('g', {}, g);
  const pts = [];
  for (let k = 0; k < 70; k++) { const x = 140 + rnd() * 800, y = 560 + rnd() * 580; pts.push([x, y]); el('circle', { cx: x, cy: y, r: 2 + rnd() * 4, fill: rnd() < .3 ? '#ffe2a6' : '#dcd6ff', opacity: .5 + rnd() * .5 }, field); }
  const target = [700, 760];
  const hero = starPt(g, target[0], target[1], 20);
  const ret = mover(g, 300, 980);
  const rr = el('g', {}, ret);
  el('circle', { cx: 0, cy: 0, r: 70, fill: 'none', stroke: CYAN, 'stroke-width': 4 }, rr);
  for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) el('line', { x1: dx * 50, y1: dy * 50, x2: dx * 95, y2: dy * 95, stroke: CYAN, 'stroke-width': 4 }, rr);
  cut(g, S[4] - .05, .12);
  // reticle sweeps a path, then snaps onto the hero star on "neighbors"
  const st = { p: 0 }; const path = [[300, 980], [820, 900], [380, 640], target];
  const f = () => { const seg = Math.min(2, Math.floor(st.p)), u = st.p - seg; const [a, b] = [path[seg], path[seg + 1]];
    ret.setAttribute('transform', `translate(${a[0] + (b[0] - a[0]) * u} ${a[1] + (b[1] - a[1]) * u})`); };
  f(); tl.to(st, { p: 2, duration: D[4] + .2, ease: 'sine.inOut', onUpdate: f }, S[4]);
  tl.to(st, { p: 3, duration: .35, ease: 'power3.out', onUpdate: f }, at(5, 'neighbors') - .3);
  tl.to(rr, { scale: .55, svgOrigin: '0 0', duration: .3, ease: 'back.out(3)' }, at(5, 'neighbors'));
  zoom(g, target[0], target[1], at(5, 'neighbors'), D[5], 1, 1.35, 'power2.inOut');
  tl.to(field, { opacity: .45, duration: .4 }, at(5, 'neighbors'));
  pulse(hero, target[0], target[1], at(5, 'neighbors') + .1, .3);
  out(g, S[6] - .05, .15);
})();

// ---------------------------------------------- beat 6: Gaia maps nearly two billion stars
(function () {
  const g = scene();
  const craft = el('g', {}, g);
  // generic star-mapper: a skirt-like sunshield disc with a central drum (no insignia)
  el('ellipse', { cx: CX, cy: 900, rx: 230, ry: 58, fill: '#c9a24a' }, craft);
  el('ellipse', { cx: CX, cy: 892, rx: 230, ry: 58, fill: '#ffd77a' }, craft);
  for (let k = 0; k < 12; k++) { const a = k / 12 * Math.PI * 2; el('line', { x1: CX, y1: 892, x2: CX + 230 * Math.cos(a), y2: 892 + 58 * Math.sin(a), stroke: '#b8892e', 'stroke-width': 2, opacity: .7 }, craft); }
  el('rect', { x: CX - 70, y: 790, width: 140, height: 100, rx: 14, fill: '#3b3f6e' }, craft);
  el('ellipse', { cx: CX, cy: 790, rx: 70, ry: 18, fill: '#5a5f9a' }, craft);
  el('ellipse', { cx: CX, cy: 890, rx: 70, ry: 18, fill: '#2a2d55' }, craft);
  // scanning beam sweeping the sky
  const beam = el('path', { d: `M${CX},790 L${CX - 160},540 L${CX + 160},540 Z`, fill: CYAN, opacity: .18 }, g);
  g.insertBefore(beam, craft);
  cut(g, S[6] - .05, .12);
  pop(craft, CX, 860, S[6], .5);
  tl.fromTo(beam, { rotation: -35, svgOrigin: `${CX} 790` }, { rotation: 35, svgOrigin: `${CX} 790`, duration: D[6], ease: 'sine.inOut', yoyo: false, immediateRender: false }, S[6]);
  // stars ticking on as the beam passes
  for (let k = 0; k < 40; k++) { const x = 130 + rnd() * 820, y = 560 + rnd() * 160; const c = el('circle', { cx: x, cy: y, r: 3 + rnd() * 3, fill: '#fff', opacity: 0 }, g);
    tl.to(c, { opacity: .9, duration: .15 }, S[6] + .2 + (x - 130) / 820 * (D[6] - .5)); }
  const n = counter(CX, 1080, S[6] + .3, D[6] - .5, 0, 1.8, { dec: 1, suf: ' BILLION', sub: 'stars mapped', size: 96 });
  hideAt(n, S[7] - .1);
  out(g, S[7] - .05, .15);
})();

// ---------------------------------------------- beat 7: a hair from 1,000 km
(function () {
  const g = scene();
  const line = el('path', { d: `M170,860 L910,860`, stroke: GOLD, 'stroke-width': 6, 'stroke-linecap': 'round' }, g);
  for (let k = 0; k <= 10; k++) el('line', { x1: 170 + k * 74, y1: 840, x2: 170 + k * 74, y2: 880, stroke: GOLD, 'stroke-width': k % 5 ? 2 : 4, opacity: .7 }, g);
  const hair = el('path', { d: 'M160,720 C150,780 175,820 160,900', stroke: '#fff', 'stroke-width': 3, fill: 'none' }, g);
  el('circle', { cx: 160, cy: 810, r: 60, fill: 'none', stroke: CYAN, 'stroke-width': 3, opacity: .8 }, g);
  const eye = el('g', {}, g);
  el('ellipse', { cx: 925, cy: 860, rx: 40, ry: 24, fill: '#fff' }, eye); el('circle', { cx: 915, cy: 860, r: 14, fill: '#1b1350' }, eye);
  cut(g, S[7] - .05, .12);
  draw(line, S[7], 1.2);
  const n = counter(CX, 1040, S[7] + .3, D[7] - .4, 0, 1000, { suf: ' KM', sub: 'away, and still visible', size: 104 });
  hideAt(n, S[8] - .1);
  zoom(g, 160, 860, S[7], D[7], 1.25, 1, 'power2.out');
  out(g, S[8] - .05, .15);
})();

// ---------------------------------------------- beats 8-10: a star loops around an empty point -> weigh it -> black hole
(function () {
  const g = scene();
  const lx = CX, ly = 820;
  const ch = crosshair(g, lx, ly, 26, '#cbbcff');
  const loop = el('ellipse', { cx: lx, cy: ly, rx: 210, ry: 150, fill: 'none', stroke: GOLD, 'stroke-width': 5, opacity: .8, filter: 'url(#soft)' }, g);
  const m = mover(g, 0, 0); starPt(m, 0, 0, 24);
  cut(g, S[8] - .05, .12);
  draw(loop, S[8], D[8] + D[9] - .2, 'none');
  orbitAnim(m, lx, ly, 210, 150, 0, Math.PI * 2 * 1.2, S[8], D[8] + D[9] + D[10]);
  zoom(g, lx, ly, S[8], D[8], .85, 1, 'power2.out');
  out(g, S[11] - .05, .15);
  // beat 9: a balance, dark "?" vs a stack of suns
  const bal = el('g', {}, stage); SCENES.push(bal); gsap.set(bal, { opacity: 0 });
  const beam = el('g', {}, bal);
  el('line', { x1: 280, y1: 1080, x2: 800, y2: 1080, stroke: '#cfc6ff', 'stroke-width': 6, 'stroke-linecap': 'round' }, beam);
  el('circle', { cx: 300, cy: 1040, r: 40, fill: '#000', stroke: '#cbbcff', 'stroke-width': 3 }, beam);
  const q = el('text', { x: 300, y: 1056, 'text-anchor': 'middle', fill: '#cbbcff', 'font-size': 46, 'font-family': 'Inter Tight', 'font-weight': 800 }, beam); q.textContent = '?';
  for (let k = 0; k < 3; k++) sunIcon(beam, 740 + (k - 1) * 34, 1050 - (k % 2) * 10, 13);
  el('path', { d: 'M540,1080 L515,1140 L565,1140 Z', fill: '#cfc6ff' }, bal);
  tl.to(bal, { opacity: 1, duration: .2 }, S[9]);
  tl.fromTo(beam, { rotation: 0, svgOrigin: '540 1080' }, { rotation: -14, svgOrigin: '540 1080', duration: .8, ease: 'bounce.out', immediateRender: false }, at(9, 'weight') - .3);
  tl.to(bal, { opacity: 0, duration: .2 }, S[10]);
  // beat 10: the reveal, a black hole appears in the empty centre on "dark"
  const { g: bh } = blackHole(g, lx, ly, 70, false);
  gsap.set(bh, { opacity: 0 });
  tl.to(ch, { opacity: 0, duration: .2 }, at(10, 'dark') - .2);
  tl.to(bh, { opacity: 1, duration: .1 }, at(10, 'dark') - .1);
  pop(bh, lx, ly, at(10, 'dark') - .1, .2, .6);
  pulse(g, lx, ly, at(10, 'dark'), .06);
  const flash = el('rect', { width: 1080, height: 1920, fill: '#fff', opacity: 0 }, stage);
  tl.to(flash, { opacity: .35, duration: .06 }, at(10, 'dark'));
  tl.to(flash, { opacity: 0, duration: .4 }, at(10, 'dark') + .06);
})();

// ---------------------------------------------- beats 11-12: the neighbourhood map, three confirmed, nearest 1,560 ly
(function () {
  const g = scene();
  const sx = CX, sy = 900, k = .11;                // px per light-year
  const map = el('g', {}, g);
  for (const r of [1000, 2000, 3000]) el('circle', { cx: sx, cy: sy, r: r * k, fill: 'none', stroke: '#6d5fd6', 'stroke-width': 2, opacity: .45, 'stroke-dasharray': '4 10' }, map);
  for (let i = 0; i < 90; i++) { const a = rnd() * 6.28, r = rnd() * 330; el('circle', { cx: sx + r * Math.cos(a), cy: sy + r * Math.sin(a), r: 1.5 + rnd() * 2.5, fill: '#bfb5ff', opacity: .5 }, map); }
  sunIcon(map, sx, sy, 14);
  const sunL = label(sx, sy + 50, 'SUN', '#ffd560', INK, 28);
  const BH = [['BH1', 1560, -2.2], ['BH3', 1930, -.7], ['BH2', 3800, 2.6]];
  const marks = BH.map(([name, ly, a], i) => {
    const x = sx + ly * k * Math.cos(a), y = sy + ly * k * Math.sin(a);
    const m = el('g', {}, map); gsap.set(m, { opacity: 0 });
    el('circle', { cx: x, cy: y, r: 26, fill: GOLD, opacity: .35, filter: 'url(#glowSm)' }, m);
    el('circle', { cx: x, cy: y, r: 12, fill: '#000', stroke: GOLD, 'stroke-width': 4 }, m);
    const lb = label(x, y - 44, name, '#2a1f66', GOLD, 28);
    return { m, x, y, lb };
  });
  cut(g, S[11] - .05, .15);
  pop(map, sx, sy, S[11], .7, .5);
  showAt(sunL, S[11] + .2);
  tl.fromTo(map, { rotation: -8, svgOrigin: `${sx} ${sy}` }, { rotation: 4, svgOrigin: `${sx} ${sy}`, duration: D[11] + D[12], ease: 'none', immediateRender: false }, S[11]);
  const n3 = counter(CX, 1120, S[11] + .2, .01, 0, 0, { size: 100, sub: 'confirmed so far' });
  const t3 = [at(11, 'three') - .3, at(11, 'these'), at(11, 'so')];
  marks.forEach((mk, i) => { tl.to(mk.m, { opacity: 1, duration: .15 }, t3[i]); showAt(mk.lb, t3[i]);
tl.set(n3, { innerHTML: `${i + 1}<small>confirmed so far</small>` }, t3[i]); });
  hideAt(n3, S[12] - .1);
  // beat 12: line to BH1 + distance counter
  const near = marks[0];
  const ln = el('path', { d: `M${sx},${sy} L${near.x},${near.y}`, stroke: GOLD, 'stroke-width': 5, 'stroke-linecap': 'round' }, map);
  gsap.set(ln, { opacity: 0 }); tl.set(ln, { opacity: 1 }, S[12]);
  draw(ln, S[12], .8);
  marks.slice(1).forEach(mk => { tl.to(mk.m, { opacity: .3, duration: .3 }, S[12]); hideAt(mk.lb, S[12]); });
  const nd = counter(CX, 1120, S[12] + .2, D[12] - .5, 0, 1560, { suf: ' LY', sub: 'nearest known: Gaia BH1', size: 100 });
  hideAt(nd, S[13] - .1);
  hideAt(sunL, S[13] - .1); hideAt(near.lb, S[13] - .1);
  zoom(g, (sx + near.x) / 2, (sy + near.y) / 2, S[12], D[12], 1, 1.25, 'power1.inOut');
  out(g, S[13] - .05, .15);
})();

// ---------------------------------------------- beats 13-15: BH3 = 33 suns, crushed to ~200 km, a 2-hour drive
(function () {
  const g = scene();
  const hx = CX, hy = 820;
  const { g: bh } = blackHole(g, hx, hy, 80, true);
  cut(g, S[13] - .05, .12);
  pop(bh, hx, hy, S[13], .5);
  // 33 suns stream into the hole
  for (let k = 0; k < 33; k++) {
    const a = rnd() * Math.PI * 2, r0 = 380 + rnd() * 120;
    const m = mover(g, hx + r0 * Math.cos(a), hy + r0 * .8 * Math.sin(a));
    sunIcon(m, 0, 0, 9 + rnd() * 5);
    gsap.set(m, { opacity: 0 });
    const t0 = at(13, 'weighs') - .6 + k * .045;
    tl.to(m, { opacity: 1, duration: .1 }, t0);
    const st = { u: 0 }, x0 = hx + r0 * Math.cos(a), y0 = hy + r0 * .8 * Math.sin(a);
    const f = () => { const e = st.u, rot = a + e * 1.8, rr = (1 - e); m.setAttribute('transform', `translate(${hx + r0 * rr * Math.cos(rot)} ${hy + r0 * .8 * rr * Math.sin(rot)}) scale(${1 - e * .8})`); };
    tl.to(st, { u: 1, duration: 1.1, ease: 'power2.in', onUpdate: f }, t0);
    tl.to(m, { opacity: 0, duration: .05 }, t0 + 1.08);
  }
  const n33 = counter(CX, 1110, at(13, 'weighs') - .5, 1.8, 0, 33, { suf: '×', sub: 'the mass of our Sun', size: 120 });
  pulse(bh, hx, hy, at(13, 'suns') + .2, .12);
  hideAt(n33, S[14] - .1);
  // beat 14: crushed small, ruler underneath
  tl.to(bh, { scale: .55, svgOrigin: `${hx} ${hy}`, duration: .5, ease: 'power3.in' }, at(14, 'crushed') - .2);
  const rul = el('g', {}, g); gsap.set(rul, { opacity: 0 });
  const rl = el('path', { d: `M${hx - 48},930 L${hx + 48},930`, stroke: GOLD, 'stroke-width': 5 }, rul);
  el('line', { x1: hx - 48, y1: 915, x2: hx - 48, y2: 945, stroke: GOLD, 'stroke-width': 5 }, rul);
  el('line', { x1: hx + 48, y1: 915, x2: hx + 48, y2: 945, stroke: GOLD, 'stroke-width': 5 }, rul);
  tl.to(rul, { opacity: 1, duration: .2 }, at(14, 'ball'));
  const n200 = counter(CX, 1080, at(14, 'ball'), 1.2, 0, 200, { pre: '~', suf: ' KM', sub: 'across the event horizon', size: 110 });
  hideAt(n200, S[15] - .1);
  // beat 15: a road across, a car crossing, clock to 2 hours
  const road = el('g', {}, g); gsap.set(road, { opacity: 0 });
  el('rect', { x: 120, y: 950, width: 840, height: 36, rx: 6, fill: '#2b2650' }, road);
  for (let k = 0; k < 14; k++) el('rect', { x: 140 + k * 60, y: 965, width: 30, height: 6, fill: GOLD, opacity: .8 }, road);
  const car = mover(road, 120, 945);
  el('rect', { x: 0, y: 0, width: 56, height: 26, rx: 8, fill: '#ff3d6e' }, car); el('circle', { cx: 52, cy: 13, r: 5, fill: '#fff6c8' }, car);
  tl.to(rul, { opacity: 0, duration: .2 }, S[15]);
  tl.to(road, { opacity: 1, duration: .2 }, S[15]);
  const st = { x: 120 }; const fc = () => car.setAttribute('transform', `translate(${st.x} 945)`);
  tl.to(st, { x: 900, duration: D[15], ease: 'none', onUpdate: fc }, S[15]);
  tl.to(bh, { scale: .9, svgOrigin: `${hx} ${hy}`, duration: .4 }, S[15]);
  const nh = counter(CX, 1110, S[15] + .2, D[15] - .3, 0, 2, { suf: ' HOURS', sub: 'at highway speed', size: 104 });
  hideAt(nh, S[16] - .1);
  out(g, S[16] - .05, .15);
})();

// ---------------------------------------------- beats 16-17: a hundred million hidden, galaxy turning
(function () {
  const g = scene();
  const gx = CX, gy = 850;
  const gal = el('g', {}, g);
  el('ellipse', { cx: gx, cy: gy, rx: 140, ry: 140, fill: '#ffd98a', opacity: .5, filter: 'url(#glowBig)' }, gal);
  for (let arm = 0; arm < 2; arm++) for (let k = 0; k < 260; k++) {
    const u = k / 260, th = arm * Math.PI + u * 3.6 * Math.PI / 2 * 2, r = 30 + u * 420 + (rnd() - .5) * 60;
    el('circle', { cx: gx + r * Math.cos(th), cy: gy + r * .72 * Math.sin(th), r: .8 + rnd() * 2.6, fill: rnd() < .25 ? '#ffe2a6' : (rnd() < .5 ? '#c9b8ff' : '#9ec2ff'), opacity: .45 + rnd() * .5 }, gal);
  }
  const holes = el('g', {}, gal);
  const hs = [];
  for (let k = 0; k < 70; k++) { const th = rnd() * 6.28, r = 40 + rnd() * 400; const c = el('circle', { cx: gx + r * Math.cos(th), cy: gy + r * .72 * Math.sin(th), r: 5, fill: '#000', stroke: GOLD, 'stroke-width': 2, opacity: 0 }, holes); hs.push(c); }
  cut(g, S[16] - .05, .15);
  zoom(gal, gx, gy, S[16], D[16] + D[17] + .3, 1.25, .95, 'power1.out');
  tl.fromTo(gal, { rotation: 0, svgOrigin: `${gx} ${gy}` }, { rotation: 18, svgOrigin: `${gx} ${gy}`, duration: D[16] + D[17] + .3, ease: 'none', immediateRender: false }, S[16]);
  hs.forEach((c, k) => tl.to(c, { opacity: .95, duration: .1 }, S[16] + .3 + k * (D[16] - .6) / hs.length));
  const nm = counter(CX, 1130, S[16] + .2, D[16] - .4, 0, 100000000, { pre: '~', sub: 'estimated · may hide in our galaxy', size: 96 });
  hideAt(nm, S[17] - .1);
  // beat 17: a nearby star bends around one hole
  const bend = el('path', { d: `M${gx + 120},${gy - 150} q60,40 10,90`, stroke: CYAN, 'stroke-width': 4, fill: 'none', opacity: 0 }, g);
  tl.to(bend, { opacity: .9, duration: .2 }, S[17]); draw(bend, S[17], .9);
  out(g, S[18] - .05, .15);
})();

// ---------------------------------------------- beat 18: how close is the nearest? ripples of question marks
(function () {
  const g = scene();
  sunIcon(g, CX, 860, 22);
  const qs = [];
  for (let k = 0; k < 3; k++) {
    const ring = el('circle', { cx: CX, cy: 860, r: 60, fill: 'none', stroke: [GOLD, PURPLE, CYAN][k], 'stroke-width': 4, opacity: 0 }, g);
    tl.fromTo(ring, { attr: { r: 60 }, opacity: .9 }, { attr: { r: 330 }, opacity: 0, duration: 1.6, ease: 'power1.out', immediateRender: false }, S[18] + k * .55);
  }
  for (let k = 0; k < 6; k++) {
    const a = k / 6 * 6.28 + .3, r = 200 + (k % 2) * 90;
    const q = el('text', { x: CX + r * Math.cos(a), y: 860 + r * Math.sin(a) * .9 + 20, 'text-anchor': 'middle', fill: GOLD, 'font-size': 64, 'font-family': 'Inter Tight', 'font-weight': 800, opacity: 0 }, g);
    q.textContent = '?'; qs.push(q);
    tl.to(q, { opacity: .9, duration: .2 }, S[18] + .2 + k * .2);
  }
  cut(g, S[18] - .05, .15);
  zoom(g, CX, 860, S[18], D[18] + .4, 1, 1.15);
})();
