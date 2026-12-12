// 10 · Why astronauts float. Visual zone y 520-1170, centre (540, 850). Accent: orbital-sunrise orange.
const CX = 540, CY = 850;
const EARTH = ['#2f7dff', '#3fd28f'];
function earth(parent, cx, cy, r, o) { return sphere(parent, cx, cy, r, EARTH, Object.assign({ haloCol: '#3d8bff', haloOp: .45, spots: 4, night: .45 }, o || {})); }
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
// a generic space station silhouette centred on (0,0); scale with a wrapper
function station(parent, x, y, s) {
  const w = el('g', {}, parent), o = el('g', { transform: `translate(${x} ${y})` }, w), g = el('g', { transform: `scale(${s || 1})` }, o);
  el('rect', { x: -230, y: -7, width: 460, height: 14, fill: '#cfd3e6' }, g);
  [-205, -150, 150, 205].forEach(px => { [-1, 1].forEach(sy => { el('rect', { x: px - 24, y: sy < 0 ? -110 : 12, width: 48, height: 98, fill: '#2a4fae', stroke: '#ffcf8a', 'stroke-width': 2 }, g); for (let k = 1; k < 4; k++) el('line', { x1: px - 24, y1: (sy < 0 ? -110 : 12) + k * 24.5, x2: px + 24, y2: (sy < 0 ? -110 : 12) + k * 24.5, stroke: '#6f8fe0', 'stroke-width': 1.5 }, g); }); });
  el('rect', { x: -70, y: -22, width: 140, height: 44, rx: 18, fill: '#e2e4f0' }, g);
  el('rect', { x: -22, y: -60, width: 44, height: 120, rx: 14, fill: '#d6d9e8' }, g);
  el('rect', { x: 60, y: -14, width: 70, height: 28, rx: 12, fill: '#c8cbdc' }, g);
  el('rect', { x: -60, y: -22, width: 50, height: 44, fill: '#ffcf8a', opacity: .25 }, g);
  return w;
}
// Earth's limb: a huge glowing arc at the bottom of the zone, fading downward
function limb(parent, cy, r, sunX) {
  const g = el('g', {}, parent), id = 'lb' + Math.floor(rnd() * 1e6), gg = el('radialGradient', { id, cx: .5, cy: 0, r: .55 }, g);
  el('stop', { offset: 0, 'stop-color': '#3d8bff', 'stop-opacity': .95 }, gg); el('stop', { offset: .35, 'stop-color': '#1b4aa8', 'stop-opacity': .7 }, gg); el('stop', { offset: 1, 'stop-color': '#0a0730', 'stop-opacity': 0 }, gg);
  el('circle', { cx: CX, cy, r, fill: `url(#${id})` }, g);
  el('circle', { cx: CX, cy, r: r + 6, fill: 'none', stroke: '#9cdcff', 'stroke-width': 14, opacity: .55, filter: 'url(#glowSm)' }, g);
  if (sunX !== undefined) { const sy = cy - Math.sqrt(r * r - (sunX - CX) ** 2) - 4; el('ellipse', { cx: sunX, cy: sy, rx: 240, ry: 18, fill: ACCENT, opacity: .7, filter: 'url(#glow)' }, g); el('circle', { cx: sunX, cy: sy, r: 26, fill: '#fff2d0', filter: 'url(#soft)' }, g); }
  return g;
}

// ------------------------------------------------ OPENING: the station over Earth's limb at orbital sunrise
function OPENING(g) {
  rays(g, 800, 1000, { col: '#ffd9a0', n: 12, len: 1000, op: .22, from: 180, spread: 180 });
  limb(g, 2050, 1150, 800);
  flare(g, 800, 905, { col: '#ffe2b0', w: 600 });
  return station(g, 500, 720, 1.25);
}

// ---------------------------------------------- beats 0-1: 90% gravity
const s0 = scene(true);
let prev = s0;
(function () {
  const st = OPENING(s0);
  tl.fromTo(st, { x: 0, y: 0 }, { x: -40, y: 12, duration: S[2], ease: 'none', immediateRender: false }, 0);
  zoom(s0, 540, 900, 0, S[1], 1, 1.06);
  // beat 1: two gravity bars over the scene
  const bars = el('g', {}, s0); gsap.set(bars, { opacity: 0 });
  const bar = (x, h, col, name) => { el('rect', { x: x - 60, y: 1120 - 440, width: 120, height: 440, rx: 20, fill: '#140f3c', opacity: .8 }, bars); const f = el('rect', { x: x - 60, y: 1120, width: 120, height: 0, rx: 20, fill: col }, bars); txt(bars, x, 1160, name, 34, '#fff'); return [f, h]; };
  const [fg, hg] = bar(330, 440, '#3fd28f', 'GROUND'), [fs, hs] = bar(750, 396, ACCENT, 'STATION');
  tl.to(bars, { opacity: 1, duration: .25 }, S[1] - .1);
  tl.to(st, { opacity: .3, duration: .25 }, S[1] - .1);
  tl.to(fg, { attr: { y: 1120 - hg, height: hg }, duration: .7, ease: 'power2.out' }, S[1]);
  tl.to(fs, { attr: { y: 1120 - hs, height: hs }, duration: .9, ease: 'power2.out' }, at(1, 'ninety') - .15);
  const c = counter(750, 620, at(1, 'ninety') - .15, .9, 0, 90, { suf: '%', size: 100, color: ACCENT });
  const c0 = label(330, 620, '100%', '#0c2a1a', '#9ff0c0', 56); showAt(c0, S[1] + .2);
  hideAt(c, S[2] - .1); hideAt(c0, S[2] - .1);
})();

// ---------------------------------------------- beats 2-3: inside the module things float; because the station is falling
(function () {
  const g = scene();
  for (let k = 0; k < 6; k++) el('ellipse', { cx: CX, cy: 850, rx: 520 - k * 70, ry: 330 - k * 45, fill: 'none', stroke: '#cfd3e6', 'stroke-width': 3, opacity: .12 + k * .03 }, g);
  el('circle', { cx: CX, cy: 850, r: 120, fill: '#ffcf8a', opacity: .12, filter: 'url(#glowBig)' }, g);
  const items = [];
  const wrench = el('g', {}, g); el('rect', { x: -70, y: -9, width: 140, height: 18, rx: 9, fill: '#c8cbdc' }, wrench); el('circle', { cx: 74, cy: 0, r: 24, fill: 'none', stroke: '#c8cbdc', 'stroke-width': 14 }, wrench); items.push([wrench, 300, 740]);
  const pen = el('g', {}, g); el('rect', { x: -60, y: -6, width: 120, height: 12, rx: 6, fill: ACCENT }, pen); el('path', { d: 'M60,-6 L80,0 L60,6 Z', fill: '#fff' }, pen); items.push([pen, 760, 700]);
  for (let k = 0; k < 6; k++) { const d = el('g', {}, g); el('circle', { cx: 0, cy: 0, r: 14 + rnd() * 18, fill: '#9cdcff', opacity: .75 }, d); el('circle', { cx: -5, cy: -6, r: 5, fill: '#fff', opacity: .9 }, d); items.push([d, 200 + rnd() * 680, 620 + rnd() * 480]); }
  const book = el('g', {}, g); el('rect', { x: -50, y: -36, width: 100, height: 72, rx: 6, fill: '#7d4fff' }, book); el('rect', { x: -44, y: -30, width: 88, height: 60, fill: '#efeaff', opacity: .8 }, book); items.push([book, 640, 1030]);
  items.forEach(([it, x, y], k) => { gsap.set(it, { x, y, rotation: rnd() * 60 - 30 }); tl.to(it, { x: x + (rnd() - .5) * 120, y: y + (rnd() - .5) * 100, rotation: '+=' + (rnd() * 120 - 60), duration: D[2] + D[3] + .4, ease: 'sine.inOut' }, S[2]); });
  lensZoom(prev, g, S[2] - .05, 500, 720);
  // beat 3: cut to the station with a falling arrow
  const f = scene(); limb(f, 2050, 1150);
  const st = station(f, CX, 760, 1);
  const arr = el('g', {}, f); el('rect', { x: CX - 16, y: 860, width: 32, height: 170, rx: 8, fill: ACCENT }, arr); el('path', { d: `M${CX - 50},1020 L${CX + 50},1020 L${CX},1090 Z`, fill: ACCENT }, arr);
  whip(g, f, S[3] - .02, 1);
  pop(arr, CX, 900, at(3, 'falling') - .2, 0);
  tl.fromTo(st, { y: 0 }, { y: 30, duration: D[3], ease: 'power2.in', immediateRender: false }, S[3]);
  const k = label(CX, 600, 'CONSTANTLY', '#3b2210', '#ffd9a0', 56); showAt(k, at(3, 'constantly') - .1); hideAt(k, S[4] - .1);
  prev = f;
})();

// ---------------------------------------------- beats 4-5: the elevator: cable snaps, everything falls together and floats
(function () {
  const g = scene();
  const shaft = el('g', {}, g);
  for (let k = 0; k < 14; k++) el('rect', { x: 330, y: 300 + k * 120, width: 420, height: 6, fill: '#4b4f7c' }, shaft);
  el('rect', { x: 320, y: 0, width: 10, height: 2400, fill: '#4b4f7c' }, shaft); el('rect', { x: 750, y: 0, width: 10, height: 2400, fill: '#4b4f7c' }, shaft);
  const cable = el('line', { x1: CX, y1: 470, x2: CX, y2: 660, stroke: '#cfd3e6', 'stroke-width': 6 }, g);
  const car = el('g', {}, g);
  el('rect', { x: 370, y: 660, width: 340, height: 420, rx: 10, fill: '#1b1650', stroke: '#cfd3e6', 'stroke-width': 6 }, car);
  el('rect', { x: 370, y: 660, width: 340, height: 420, rx: 10, fill: '#ffcf8a', opacity: .06 }, car);
  const inside = [];
  const bag = el('g', {}, car); el('rect', { x: -40, y: -34, width: 80, height: 68, rx: 10, fill: ACCENT }, bag); el('path', { d: 'M-22,-34 Q0,-64 22,-34', fill: 'none', stroke: ACCENT, 'stroke-width': 8 }, bag); inside.push([bag, 470, 1030]);
  const cup = el('g', {}, car); el('path', { d: 'M-24,-30 L24,-30 L18,30 L-18,30 Z', fill: '#e2e4f0' }, cup); el('rect', { x: -26, y: -36, width: 52, height: 10, rx: 4, fill: '#5a3a2a' }, cup); inside.push([cup, 610, 1050]);
  const keys = el('g', {}, car); el('circle', { cx: 0, cy: 0, r: 16, fill: 'none', stroke: GOLD, 'stroke-width': 6 }, keys); el('rect', { x: 12, y: -4, width: 40, height: 8, fill: GOLD }, keys); inside.push([keys, 540, 1060]);
  inside.forEach(([it, x, y]) => gsap.set(it, { x, y }));
  interrupt('black', at(4, 'snapped') - .42, .42);
  cut(g, at(4, 'snapped') - .02, .01); tl.to(prev, { opacity: 0, duration: .01 }, at(4, 'snapped') - .42);
  const tS = at(4, 'snapped');
  tl.set(cable, { attr: { y1: 470, y2: 560 } }, tS); flash(tS, '#ffe2b0', .4);
  // falling: the shaft streams upward (camera locked to the car); things inside lift off the floor and float
  tl.fromTo(shaft, { y: 0 }, { y: -1600, duration: S[6] - tS, ease: 'power2.in', immediateRender: false }, tS);
  tl.to(cable, { opacity: 0, duration: .3 }, tS + .3);
  inside.forEach(([it, x, y], k) => tl.to(it, { y: y - 140 - k * 70, rotation: (k - 1) * 40, duration: 2.4, ease: 'sine.out' }, S[5] - .2));
  const fl = label(CX, 600, 'EVERYTHING FLOATS', '#3b2210', '#ffd9a0', 52); showAt(fl, at(5, 'float') - .1); hideAt(fl, S[6] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 6-8: never lands: sideways 28,000 km/h; Earth curves away
(function () {
  const g = scene();
  const e = el('g', {}, g); earth(e, CX, 1500, 620, { halo: false, night: .35 });
  el('circle', { cx: CX, cy: 1500, r: 626, fill: 'none', stroke: '#9cdcff', 'stroke-width': 10, opacity: .55, filter: 'url(#glowSm)' }, g);
  const st = station(g, CX, 720, .55);
  const down = el('g', {}, g); el('rect', { x: CX - 10, y: 760, width: 20, height: 90, fill: ACCENT }, down); el('path', { d: `M${CX - 32},850 L${CX + 32},850 L${CX},895 Z`, fill: ACCENT }, down);
  const side = el('g', {}, g); el('rect', { x: CX + 140, y: 710, width: 200, height: 20, fill: '#9cdcff' }, side); el('path', { d: `M${CX + 340},688 L${CX + 340},752 L${CX + 390},720 Z`, fill: '#9cdcff' }, side);
  gsap.set(side, { opacity: 0 });
  collapse(prev, g, S[6] - .02, CX, 850);
  pop(down, CX, 800, S[6] + .2, 0);
  // beat 7: sideways speed
  tl.to(side, { opacity: 1, duration: .2 }, S[7]); pop(side, CX + 200, 720, S[7], 0);
  interrupt('shift', at(7, 'twenty') - .05, 1.1);
  const v = counter(CX, 1080, at(7, 'twenty') - .1, 1.1, 0, 28000, { suf: ' km/h', sub: 'sideways', size: 100, color: '#9cdcff' });
  const streaks = el('g', {}, g); for (let k = 0; k < 18; k++) el('line', { x1: 0, y1: 560 + rnd() * 300, x2: 120 + rnd() * 120, y2: 0, stroke: '#e6e0ff', 'stroke-width': 2, opacity: .45 }, streaks);
  streaks.querySelectorAll('line').forEach(l => l.setAttribute('y2', l.getAttribute('y1')));
  gsap.set(streaks, { opacity: 0 }); tl.set(streaks, { opacity: 1 }, S[7]);
  tl.fromTo(streaks, { x: 1100 }, { x: -300, duration: .6, repeat: 6, ease: 'none', immediateRender: false }, S[7]);
  tl.set(streaks, { opacity: 0 }, S[8]);
  hideAt(v, S[8] - .1);
  // beat 8: the path bends with the curve; the planet rotates beneath
  const path = el('path', { d: `M${CX},720 A780,780 0 0 1 ${CX + 520},1030`, fill: 'none', stroke: GOLD, 'stroke-width': 6, 'stroke-dasharray': '16 10' }, g);
  gsap.set(path, { opacity: 0 }); tl.set(path, { opacity: 1 }, S[8]); draw(path, S[8], D[8]);
  tl.to([down, side], { opacity: 0, duration: .2 }, S[8]);
  tl.fromTo(e, { rotation: 0, svgOrigin: `${CX} 1500` }, { rotation: -12, svgOrigin: `${CX} 1500`, duration: D[8] + .3, ease: 'none', immediateRender: false }, S[8]);
  const cv = label(CX + 260, 620, 'GROUND CURVES AWAY', '#0c2a4a', '#9cdcff', 48); showAt(cv, at(8, 'curves') - .1); hideAt(cv, S[9] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 9-10: Newton's cannon: faster shots land farther, then one goes all the way round
(function () {
  const g = scene();
  const R = 210, ex = CX, ey = 900;
  earth(g, ex, ey, R, { night: .3 });
  el('path', { d: `M${ex - 40},${ey - R + 10} L${ex},${ey - R - 110} L${ex + 40},${ey - R + 10} Z`, fill: '#6b5a4a', stroke: '#ffe2b0', 'stroke-width': 3 }, g);
  const can = el('g', {}, g); el('rect', { x: ex - 6, y: ey - R - 132, width: 60, height: 22, rx: 8, fill: '#3a3f5c', stroke: GOLD, 'stroke-width': 3 }, can); el('circle', { cx: ex + 4, cy: ey - R - 112, r: 12, fill: '#3a3f5c' }, can);
  const top = ey - R - 121, sh = [];
  const arcs = [[`M${ex + 54},${top} Q${ex + 150},${top} ${ex + 150},${ey - 180}`, .9], [`M${ex + 54},${top} Q${ex + 300},${top + 20} ${ex + 205},${ey + 30}`, 1.1], [`M${ex + 54},${top} C${ex + 360},${top} ${ex + 360},${ey + 260} ${ex + 60},${ey + R + 20}`, 1.2]];
  arcs.forEach(([d]) => sh.push(el('path', { d, fill: 'none', stroke: '#ffd9a0', 'stroke-width': 5, 'stroke-dasharray': '10 8', opacity: .85 }, g)));
  const orbit = el('circle', { cx: ex, cy: ey, r: R + 121, fill: 'none', stroke: ACCENT, 'stroke-width': 7, transform: `rotate(-90 ${ex} ${ey})` }, g);
  const ball = el('circle', { cx: 0, cy: 0, r: 13, fill: '#fff', filter: 'url(#soft)' }, g); gsap.set(ball, { opacity: 0 });
  lensZoom(prev, g, S[9] - .05, CX, 850);
  pop(can, ex + 20, ey - R - 120, at(9, 'cannon') - .2, 0);
  sh.forEach((p, k) => { gsap.set(p, { opacity: 0 }); const t0 = S[10] - .8 + k * .55; if (t0 < S[9] + .4) return; tl.set(p, { opacity: .85 }, t0); draw(p, t0, .45, 'power1.in'); });
  gsap.set(orbit, { opacity: 0 });
  const tO = at(10, 'around') - .3; tl.set(orbit, { opacity: 1 }, tO); draw(orbit, tO, 1.3, 'none');
  const st = { a: -Math.PI / 2 }; const f = () => { ball.setAttribute('cx', (ex + (R + 121) * Math.cos(st.a)).toFixed(1)); ball.setAttribute('cy', (ey + (R + 121) * Math.sin(st.a)).toFixed(1)); }; f();
  tl.set(ball, { opacity: 1 }, tO); tl.to(st, { a: Math.PI * 1.5 + Math.PI * 2, duration: 2.6, ease: 'none', onUpdate: f }, tO);
  interrupt('freeze', at(10, 'forever') + .05, .65);
  const nl = label(CX, 600, 'NEWTON, 1680s', '#3b2210', '#ffd9a0', 48); showAt(nl, at(9, 'newton') - .1); hideAt(nl, S[10] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 11-13: how do we know? gravity fades with distance²; at 400 km, ~10% weaker
(function () {
  const g = scene();
  earth(g, 200, 1130, 150, { night: .3 });
  const rings = []; for (let k = 1; k <= 6; k++) rings.push(el('circle', { cx: 200, cy: 1130, r: 150 + k * 95, fill: 'none', stroke: '#9cdcff', 'stroke-width': 9 - k, opacity: .55 - k * .07 }, g));
  lensZoom(prev, g, S[11] - .05, 200, 1100);
  rings.forEach((r, k) => pop(r, 200, 1130, S[11] + .2 + k * .1, .6));
  // beat 12: the curve
  const ax = el('g', {}, g); gsap.set(ax, { opacity: 0 });
  el('line', { x1: 420, y1: 1080, x2: 1000, y2: 1080, stroke: '#cfd3e6', 'stroke-width': 3 }, ax); el('line', { x1: 420, y1: 1080, x2: 420, y2: 600, stroke: '#cfd3e6', 'stroke-width': 3 }, ax);
  txt(ax, 720, 1130, 'HEIGHT', 34, '#cfd3e6'); txt(ax, 470, 590, 'GRAVITY', 30, '#cfd3e6');
  const pts = []; for (let x = 0; x <= 560; x += 10) { const h = x * 30; const gr = (6371 / (6371 + h)) ** 2; pts.push(`${(430 + x).toFixed(0)},${(1080 - 440 * gr).toFixed(1)}`); }
  const curve = el('polyline', { points: pts.join(' '), fill: 'none', stroke: ACCENT, 'stroke-width': 7 }, ax);
  tl.to(ax, { opacity: 1, duration: .2 }, S[12] - .1); draw(curve, S[12], D[12] + .2);
  // beat 13: the station's dot at 400 km
  const x4 = 430 + 400 / 30, y4 = 1080 - 440 * (6371 / 6771) ** 2;
  const dot = el('g', {}, ax); el('circle', { cx: x4, cy: y4, r: 16, fill: '#fff' }, dot); el('circle', { cx: x4, cy: y4, r: 34, fill: 'none', stroke: '#fff', 'stroke-width': 4 }, dot);
  gsap.set(dot, { opacity: 0 }); tl.set(dot, { opacity: 1 }, at(13, 'four') - .1); pop(dot, x4, y4, at(13, 'four') - .1, 0);
  const lh = label(x4 + 150, y4 - 60, 'STATION · 400 km', '#3b2210', '#ffd9a0', 44); showAt(lh, at(13, 'four'));
  const c = counter(760, 860, at(13, 'ten') - .2, .9, 0, 10, { pre: '−', suf: '%', sub: 'only a little weaker', size: 100, color: ACCENT });
  hideAt(lh, S[14] - .1); hideAt(c, S[14] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 14: basketball Earth: the orbit is a hair above the surface
(function () {
  const g = scene();
  earth(g, 380, 860, 260, { night: .35 });
  el('path', { d: 'M120,860 Q380,800 640,860 M380,600 Q320,860 380,1120', fill: 'none', stroke: '#140f3c', 'stroke-width': 4, opacity: .45 }, g);
  const ring = el('circle', { cx: 380, cy: 860, r: 268, fill: 'none', stroke: ACCENT, 'stroke-width': 3 }, g);
  const zoomC = el('g', {}, g); gsap.set(zoomC, { opacity: 0 });
  el('circle', { cx: 830, cy: 760, r: 170, fill: '#0f0b33', stroke: '#fff', 'stroke-width': 5 }, zoomC);
  const zid = 'zc' + Math.floor(rnd() * 1e6), zcp = el('clipPath', { id: zid }, zoomC); el('circle', { cx: 830, cy: 760, r: 165 }, zcp);
  const zin = el('g', { 'clip-path': `url(#${zid})` }, zoomC);
  el('rect', { x: 660, y: 830, width: 340, height: 120, fill: '#2f7dff' }, zin); el('rect', { x: 660, y: 826, width: 340, height: 6, fill: '#9cdcff' }, zin);
  el('line', { x1: 660, y1: 770, x2: 1000, y2: 770, stroke: ACCENT, 'stroke-width': 6 }, zin);
  txt(zin, 830, 812, '< 1 cm', 44, '#fff');
  el('line', { x1: 640, y1: 860, x2: 690, y2: 820, stroke: '#fff', 'stroke-width': 3, opacity: .6 }, zoomC);
  collapse(prev, g, S[14] - .02, CX, 850);
  const bb = label(380, 600, 'BASKETBALL · 24 cm', '#3b2210', '#ffd9a0', 48); showAt(bb, at(14, 'basketball') - .1); hideAt(bb, S[15] - .1);
  tl.to(zoomC, { opacity: 1, duration: .2 }, at(14, 'centimeter') - .4); pop(zoomC, 830, 760, at(14, 'centimeter') - .4, .2);
  interrupt('freeze', at(14, 'centimeter') + .15, .6);
  prev = g;
})();

// ---------------------------------------------- beat 15: a lap every 90 minutes, ~16 sunrises a day
(function () {
  const g = scene();
  earth(g, CX, 860, 190, { night: .5 });
  el('circle', { cx: CX, cy: 860, r: 300, fill: 'none', stroke: '#cfd3e6', 'stroke-width': 3, opacity: .4, 'stroke-dasharray': '8 10' }, g);
  rays(g, -120, 860, { col: '#ffd9a0', n: 7, len: 900, op: .16, from: -20, spread: 40, spin: 2 });
  const st = el('g', {}, g); station(st, 0, 0, .28);
  const o = { a: Math.PI }; const f = () => st.setAttribute('transform', `translate(${(CX + 300 * Math.cos(o.a)).toFixed(1)} ${(860 + 300 * Math.sin(o.a)).toFixed(1)})`); f();
  whip(prev, g, S[15] - .02, 1);
  tl.to(o, { a: Math.PI + Math.PI * 2 * 1.5, duration: D[15] + .3, ease: 'none', onUpdate: f }, S[15]);
  const t90 = counter(CX, 860, at(15, 'ninety') - .2, .9, 0, 90, { suf: ' min', sub: 'one lap', size: 78, color: '#fff' });
  hideAt(t90, at(15, 'sixteen') - .25);
  const s16 = counter(CX, 860, at(15, 'sixteen') - .15, 1.1, 0, 16, { sub: 'sunrises a day', size: 120, color: ACCENT });
  for (let k = 0; k < 5; k++) flash(at(15, 'sixteen') + k * .3, '#ffd9a0', .15);
  hideAt(s16, S[16] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 16: not beyond gravity: falling, and missing
(function () {
  const g = scene();
  earth(g, CX, 870, 170, { night: .4 });
  const orb = el('circle', { cx: CX, cy: 870, r: 300, fill: 'none', stroke: ACCENT, 'stroke-width': 6 }, g);
  const st = el('g', {}, g); station(st, 0, 0, .3);
  const arrows = el('g', {}, g);
  const o = { a: -Math.PI / 2 };
  const f = () => { const x = CX + 300 * Math.cos(o.a), y = 870 + 300 * Math.sin(o.a); st.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)})`); };
  f();
  const dn = el('line', { x1: CX, y1: 600, x2: CX, y2: 700, stroke: '#ff8fa0', 'stroke-width': 10, 'stroke-linecap': 'round' }, arrows);
  const sd = el('line', { x1: CX + 30, y1: 570, x2: CX + 170, y2: 570, stroke: '#9cdcff', 'stroke-width': 10, 'stroke-linecap': 'round' }, arrows);
  collapse(prev, g, S[16] - .02, CX, 870);
  draw(orb, S[16] + .2, 1.2);
  tl.to(o, { a: -Math.PI / 2 + Math.PI * 2, duration: D[16] + .2, ease: 'none', onUpdate: f }, S[16]);
  tl.to(arrows, { opacity: 0, duration: .3 }, S[16] + 1.2);
  const a1 = label(260, 620, 'FALLING', '#3b1020', '#ff8fa0', 52); showAt(a1, at(16, 'falling') - .1);
  interrupt('black', at(16, 'missing') - .42, .42);
  const a2 = label(820, 620, 'AND MISSING', '#0c2a4a', '#9cdcff', 52); showAt(a2, at(16, 'missing') - .02);
  hideAt(a1, S[17] - .1); hideAt(a2, S[17] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 17: would you ride a zero-g flight?
(function () {
  const g = scene();
  const arc = el('path', { d: 'M100,1050 C260,1050 330,650 540,640 C750,650 820,1050 980,1050', fill: 'none', stroke: GOLD, 'stroke-width': 6, 'stroke-dasharray': '14 10' }, g);
  const zg = el('path', { d: 'M380,760 C430,660 650,660 700,760', fill: 'none', stroke: ACCENT, 'stroke-width': 14, 'stroke-linecap': 'round' }, g);
  const plane = el('g', {}, g); el('path', { d: 'M-60,0 L50,-8 Q70,0 50,8 Z', fill: '#e2e4f0' }, plane); el('path', { d: 'M-10,0 L-30,-40 L0,-40 L15,0 Z', fill: '#c8cbdc' }, plane); el('path', { d: 'M-50,0 L-62,-22 L-46,-22 L-38,0 Z', fill: '#c8cbdc' }, plane);
  whip(prev, g, S[17] - .02, -1);
  draw(arc, S[17], 1.3);
  const L = arc.getTotalLength(), st = { u: 0 };
  const f = () => { const p = arc.getPointAtLength(st.u * L), q = arc.getPointAtLength(Math.min(L, st.u * L + 2)); plane.setAttribute('transform', `translate(${p.x.toFixed(1)} ${p.y.toFixed(1)}) rotate(${(Math.atan2(q.y - p.y, q.x - p.x) * 180 / Math.PI).toFixed(1)})`); };
  f(); tl.to(st, { u: 1, duration: D[17] + .3, ease: 'none', onUpdate: f }, S[17]);
  gsap.set(zg, { opacity: 0 }); tl.set(zg, { opacity: .8 }, at(17, 'zero') - .1); draw(zg, at(17, 'zero') - .1, .6);
  const z = label(CX, 600, '~25 s OF ZERO-G', '#3b2210', '#ffd9a0', 48); showAt(z, at(17, 'zero'));
  const y1 = label(330, 1110, 'YES', '#0c3a1a', '#9ff0c0', 56), n1 = label(750, 1110, 'NO', '#3b1020', '#ff8fa0', 56);
  showAt(y1, at(17, 'flight') - .1); showAt(n1, at(17, 'flight'));
})();
