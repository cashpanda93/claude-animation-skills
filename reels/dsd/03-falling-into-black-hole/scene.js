// 03 · Falling into a black hole. Visual zone y 520-1180, centre (540, 855).
const CX = 540, CY = 855;

function blackHole(parent, cx, cy, r, withDisk) {
  const g = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 1.9, fill: PURPLE, opacity: .28, filter: 'url(#glowBig)' }, g);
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
// a generic spacesuit silhouette (no face: dark visor), ~130 px tall, centred on (0,0); colour = suit colour
function suit(parent, col) {
  const g = el('g', {}, parent), c = col || '#e9e6ff';
  el('rect', { x: -30, y: -34, width: 22, height: 46, rx: 8, fill: '#b9b4dc' }, g);            // backpack
  el('rect', { x: -22, y: -36, width: 44, height: 56, rx: 16, fill: c }, g);                    // torso
  el('rect', { x: -38, y: -30, width: 16, height: 44, rx: 8, fill: c, transform: 'rotate(18 -30 -30)' }, g);
  el('rect', { x: 22, y: -30, width: 16, height: 44, rx: 8, fill: c, transform: 'rotate(-18 30 -30)' }, g);
  el('rect', { x: -20, y: 14, width: 17, height: 52, rx: 8, fill: c }, g);
  el('rect', { x: 3, y: 14, width: 17, height: 52, rx: 8, fill: c }, g);
  el('circle', { cx: 0, cy: -56, r: 25, fill: c }, g);
  el('ellipse', { cx: 2, cy: -56, rx: 18, ry: 14, fill: '#120d36' }, g);                       // dark visor
  el('path', { d: 'M-8,-64 q8,-6 18,-2', stroke: GOLD, 'stroke-width': 3, fill: 'none', opacity: .9 }, g);
  return g;
}
// a holder positioned by attribute; inner content scaled/rotated by GSAP
function at2(parent, x, y) { return el('g', { transform: `translate(${x} ${y})` }, parent); }
function clockFace(parent, cx, cy, r, col) {
  const g = el('g', {}, parent);
  el('circle', { cx, cy, r, fill: '#15103f', stroke: col || GOLD, 'stroke-width': 8 }, g);
  for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283; el('line', { x1: cx + r * .78 * Math.cos(a), y1: cy + r * .78 * Math.sin(a), x2: cx + r * .9 * Math.cos(a), y2: cy + r * .9 * Math.sin(a), stroke: '#cfc6ff', 'stroke-width': k % 3 ? 3 : 6 }, g); }
  const hand = el('line', { x1: cx, y1: cy, x2: cx, y2: cy - r * .72, stroke: col || GOLD, 'stroke-width': 8, 'stroke-linecap': 'round' }, g);
  el('circle', { cx, cy, r: 10, fill: col || GOLD }, g);
  return { g, hand };
}

// ------------------------------------------------ OPENING: huge black hole, a suit falling in, already stretched
function OPENING(g) {
  blackHole(g, CX, 930, 150, true);
  const h = at2(g, 760, 640);
  const s = suit(h);
  s.setAttribute('transform', 'rotate(-35) scale(.95 1.5)');
  el('path', { d: 'M700,560 L760,640', stroke: '#fff', 'stroke-width': 3, opacity: .25 }, g);
  return h;
}

// ---------------------------------------------- beat 0
const s0 = scene(true);
(function () {
  const h = OPENING(s0);
  const st = { u: 0 };
  const f = () => { const x = 760 - st.u * 130, y = 640 + st.u * 150; h.setAttribute('transform', `translate(${x} ${y})`); h.firstChild.setAttribute('transform', `rotate(${-35 - st.u * 10}) scale(${.95 - st.u * .3} ${1.5 + st.u * .9})`); };
  f(); tl.to(st, { u: 1, duration: D[0] + .3, ease: 'power1.in', onUpdate: f }, 0);
  zoom(s0, CX, 900, 0, D[0] + .3, 1, 1.12);
  out(s0, S[1] - .05, .15);
})();

// ---------------------------------------------- beat 1: split, you vs your friend
(function () {
  const g = scene();
  el('line', { x1: CX, y1: 560, x2: CX, y2: 1160, stroke: '#cfc6ff', 'stroke-width': 4, opacity: .6 }, g);
  blackHole(g, 290, 1010, 60, true);
  const h = at2(g, 290, 760); suit(h);
  const ship = el('g', {}, g);
  el('path', { d: 'M640,860 L900,830 Q960,860 900,890 Z', fill: '#c9cde0' }, ship);
  el('rect', { x: 830, y: 848, width: 34, height: 22, rx: 6, fill: GOLD }, ship);
  el('circle', { cx: 846, cy: 855, r: 6, fill: '#3a2f7a' }, ship);
  const l1 = label(290, 600, 'YOU', PURPLE, '#fff', 40), l2 = label(790, 600, 'YOUR FRIEND', '#2f8cff', '#fff', 40);
  cut(g, S[1] - .05, .12);
  pop(h, 290, 760, S[1], .3); showAt(l1, S[1] + .1); showAt(l2, at(1, 'watching') - .2);
  pop(ship, 790, 860, at(1, 'watching') - .2, .3);
  hideAt(l1, S[2] - .1); hideAt(l2, S[2] - .1);
  out(g, S[2] - .05, .1);
})();

// ---------------------------------------------- beats 2-5: first, you. Feet pulled harder, stretched, spaghettified
(function () {
  const g = scene();
  const spot = el('circle', { cx: CX, cy: 800, r: 260, fill: GOLD, opacity: .12, filter: 'url(#glowBig)' }, g);
  const hole = el('g', {}, g); blackHole(hole, CX, 1110, 80, true); gsap.set(hole, { opacity: 0 });
  const h = at2(g, CX, 780);
  const pw = el('g', {}, h); const sw = el('g', {}, pw); suit(sw);
  gsap.set(sw, { scale: 2.2, svgOrigin: '0 0' });
  cut(g, S[2] - .05, .1);
  pop(pw, 0, 0, S[2], .6);
  // beat 3: the hole appears below; arrows long at the feet, short at the head
  tl.to(hole, { opacity: 1, duration: .3 }, S[3]);
  const aFeet = el('path', { d: `M${CX + 150},900 L${CX + 150},1040`, stroke: '#ff5a5a', 'stroke-width': 14, 'stroke-linecap': 'round', 'marker-end': '' }, g);
  const aHead = el('path', { d: `M${CX + 150},640 L${CX + 150},700`, stroke: '#ffd27a', 'stroke-width': 14, 'stroke-linecap': 'round' }, g);
  const tipF = el('path', { d: `M${CX + 126},1035 L${CX + 150},1080 L${CX + 174},1035 Z`, fill: '#ff5a5a' }, g);
  const tipH = el('path', { d: `M${CX + 126},695 L${CX + 150},735 L${CX + 174},695 Z`, fill: '#ffd27a' }, g);
  [aFeet, aHead, tipF, tipH].forEach(a => gsap.set(a, { opacity: 0 }));
  tl.to([aHead, tipH], { opacity: 1, duration: .15 }, at(3, 'head') - .1); draw(aHead, at(3, 'head') - .1, .4);
  tl.to([aFeet, tipF], { opacity: 1, duration: .15 }, at(3, 'feet') - .1); draw(aFeet, at(3, 'feet') - .1, .5);
  const lf = label(CX + 290, 990, 'STRONGER', '#ff5a5a', '#fff', 30), lh = label(CX + 290, 670, 'WEAKER', '#2a1f66', '#ffd27a', 30);
  showAt(lh, at(3, 'head')); showAt(lf, at(3, 'feet'));
  // beat 4: stretch
  [aFeet, aHead, tipF, tipH].forEach(a => tl.to(a, { opacity: 0, duration: .2 }, S[4]));
  hideAt(lf, S[4]); hideAt(lh, S[4]);
  tl.to(sw, { scaleX: 2.2 * .45, scaleY: 2.2 * 1.75, svgOrigin: '0 0', duration: .9, ease: 'power2.in' }, at(4, 'stretched') - .1);
  shake(at(4, 'thin'), 10, .3);
  // beat 5: becomes a noodle of light spiralling into the hole
  const spiral = []; for (let k = 0; k <= 80; k++) { const u = k / 80, a = u * 9.5, r = 380 * (1 - u) + 20; spiral.push(`${(CX + r * Math.cos(a)).toFixed(1)},${(1110 + r * .5 * Math.sin(a) - 300 * (1 - u)).toFixed(1)}`); }
  const noodle = el('polyline', { points: spiral.join(' '), fill: 'none', stroke: GOLD, 'stroke-width': 16, 'stroke-linecap': 'round', opacity: 0, filter: '' }, g);
  tl.to(sw, { opacity: 0, duration: .3 }, S[5] + .1);
  tl.to(spot, { opacity: 0, duration: .3 }, S[5]);
  tl.set(noodle, { opacity: 1 }, S[5] + .1); draw(noodle, S[5] + .1, D[5] - .2, 'power1.out');
  out(g, S[6] - .05, .15);
})();

// ---------------------------------------------- beat 6: near a small hole, thousands of km before the edge
(function () {
  const g = scene();
  blackHole(g, CX, 1100, 22, true);
  const h = at2(g, CX, 600); const sw = el('g', {}, h); suit(sw); gsap.set(sw, { scaleY: 1.6, scaleX: .7, svgOrigin: '0 0' });
  const ln = el('path', { d: `M${CX},680 L${CX},1070`, stroke: GOLD, 'stroke-width': 5, 'stroke-dasharray': '10 10' }, g);
  cut(g, S[6] - .05, .12);
  draw(ln, S[6] + .2, 1.2);
  const n = counter(CX + 230, 880, at(6, 'thousands') - .1, 1.1, 0, 3000, { pre: '~', suf: ' KM', sub: 'before the edge*', size: 90 });
  const note = label(CX, 1160, '*10-SUN BLACK HOLE · ESTIMATE', '#1b1650', '#cfc6ff', 26);
  showAt(note, at(6, 'edge'));
  zoom(g, CX, 880, S[6], D[6], 1.15, 1, 'power2.out');
  hideAt(n, S[7] - .1); hideAt(note, S[7] - .1);
  out(g, S[7] - .05, .15);
})();

// ---------------------------------------------- beat 7: your friend, far away in a ship
(function () {
  const g = scene();
  blackHole(g, 210, 700, 40, true);
  const ship = el('g', {}, g);
  el('path', { d: 'M360,900 L860,850 Q990,900 860,950 Z', fill: '#c9cde0' }, ship);
  el('path', { d: 'M560,880 L640,800 L700,870 Z', fill: '#8d93b8' }, ship);
  el('rect', { x: 760, y: 878, width: 70, height: 44, rx: 10, fill: GOLD }, ship);
  const fr = at2(ship, 795, 912); const fs = el('g', {}, fr); suit(fs, '#3a2f7a'); gsap.set(fs, { scale: .32, svgOrigin: '0 0' });
  cut(g, S[7] - .05, .12);
  pop(ship, 660, 900, S[7], .6);
  zoom(g, 795, 900, S[7] + .3, D[7], 1, 1.25, 'power1.inOut');
  out(g, S[8] - .05, .15);
})();

// ---------------------------------------------- beat 8: gravity slows time (two clocks)
(function () {
  const g = scene();
  blackHole(g, 250, 1080, 50, true);
  const near = clockFace(g, 300, 800, 130, '#ff5a5a'), far = clockFace(g, 790, 800, 130, CYAN);
  const l1 = label(300, 1000, 'NEAR: SLOW', '#ff5a5a', '#fff', 30), l2 = label(790, 1000, 'FAR: NORMAL', '#2f8cff', '#fff', 30);
  cut(g, S[8] - .05, .12);
  tl.fromTo(far.hand, { rotation: 0, svgOrigin: '790 800' }, { rotation: 720, svgOrigin: '790 800', duration: D[8] + .3, ease: 'none', immediateRender: false }, S[8]);
  tl.fromTo(near.hand, { rotation: 0, svgOrigin: '300 800' }, { rotation: 60, svgOrigin: '300 800', duration: D[8] + .3, ease: 'none', immediateRender: false }, S[8]);
  showAt(l1, S[8] + .2); showAt(l2, S[8] + .3);
  hideAt(l1, S[9] - .1); hideAt(l2, S[9] - .1);
  out(g, S[9] - .05, .15);
})();

// ---------------------------------------------- beat 9: GPS satellites correct for it (+45 microseconds a day)
(function () {
  const g = scene();
  const e = sphere(g, CX, 840, 150, ['#2f7dff', '#3fd28f'], { haloCol: '#3d8bff' });
  el('ellipse', { cx: CX, cy: 840, rx: 330, ry: 120, fill: 'none', stroke: '#9fc0ff', 'stroke-width': 3, opacity: .5, 'stroke-dasharray': '8 10' }, g);
  const sat = el('g', {}, g);
  el('rect', { x: -18, y: -14, width: 36, height: 28, rx: 5, fill: '#e2e4f0' }, sat);
  el('rect', { x: -70, y: -9, width: 46, height: 18, fill: '#2b4fb3', stroke: '#9fb5ff', 'stroke-width': 2 }, sat);
  el('rect', { x: 24, y: -9, width: 46, height: 18, fill: '#2b4fb3', stroke: '#9fb5ff', 'stroke-width': 2 }, sat);
  const ein = label(CX, 600, 'PREDICTED: EINSTEIN, 1915', '#2a1f66', GOLD, 32);
  cut(g, S[9] - .05, .12);
  showAt(ein, S[9] + .1);
  const st = { a: -2.2 }; const f = () => sat.setAttribute('transform', `translate(${CX + 330 * Math.cos(st.a)} ${840 + 120 * Math.sin(st.a)})`);
  f(); tl.to(st, { a: .8, duration: D[9] + .2, ease: 'none', onUpdate: f }, S[9]);
  hideAt(ein, at(9, 'GPS') - .1);
  const n = counter(CX, 1110, at(9, 'GPS'), 1, 0, 45, { pre: '+', suf: ' μs', sub: 'per day: orbit clocks run fast', size: 104 });
  hideAt(n, S[10] - .1);
  out(g, S[10] - .05, .15);
})();

// ---------------------------------------------- beats 10-13: friend's view, clock slows, red & dim, frozen, gone
(function () {
  const g = scene();
  const { g: bh } = blackHole(g, CX, 980, 170, true);
  const h = at2(g, CX, 720); const sw = el('g', {}, h); suit(sw); gsap.set(sw, { scale: 1.2, svgOrigin: '0 0' });
  const ck = clockFace(g, 860, 620, 80, GOLD);
  cut(g, S[10] - .05, .12);
  tl.fromTo(ck.hand, { rotation: 0, svgOrigin: '860 620' }, { rotation: 300, svgOrigin: '860 620', duration: D[10] + D[11] + D[12], ease: 'expo.out', immediateRender: false }, S[10]);
  // drifting toward the ring, slowing
  const st = { y: 720 }; const f = () => h.setAttribute('transform', `translate(${CX} ${st.y})`);
  f(); tl.to(st, { y: 800, duration: D[10] + D[11] + D[12], ease: 'expo.out', onUpdate: f }, S[10]);
  // beat 11: redder and dimmer
  const kids = [...sw.querySelectorAll('rect,circle')];
  tl.to(kids, { attr: { fill: '#ff3b3b' }, duration: .8 }, at(11, 'redder') - .1);
  tl.to(sw, { opacity: .45, duration: .8 }, at(11, 'dimmer') - .1);
  // beat 12: frozen... then fade
  tl.to(ck.g, { opacity: 0, duration: .3 }, at(12, 'freeze'));
  tl.to(sw, { opacity: 0, duration: 1.2, ease: 'power1.in' }, at(12, 'fade') - .2);
  // beat 13: never seen crossing
  pulse(bh, CX, 980, at(13, 'cross'), .05);
  zoom(g, CX, 900, S[10], D[10] + D[11] + D[12] + D[13], 1, 1.12);
  out(g, S[14] - .05, .12);
})();

// ---------------------------------------------- beats 14-16: how big is the edge? 60 km, a city wide
(function () {
  const g = scene();
  const R = 230;
  const { g: bh } = blackHole(g, CX, 860, R, false);
  cut(g, S[14] - .05, .12);
  zoom(bh, CX, 860, S[14], D[14], .6, 1, 'power2.out');
  const rul = el('g', {}, g); gsap.set(rul, { opacity: 0 });
  el('line', { x1: CX - R, y1: 860, x2: CX + R, y2: 860, stroke: GOLD, 'stroke-width': 6 }, rul);
  el('line', { x1: CX - R, y1: 835, x2: CX - R, y2: 885, stroke: GOLD, 'stroke-width': 6 }, rul);
  el('line', { x1: CX + R, y1: 835, x2: CX + R, y2: 885, stroke: GOLD, 'stroke-width': 6 }, rul);
  tl.to(rul, { opacity: 1, duration: .2 }, S[15]);
  const mass = label(CX, 580, '10 × THE SUN\'S MASS', '#2a1f66', GOLD, 34);
  showAt(mass, at(15, 'ten'));
  const n = counter(CX, 1150, at(15, 'sixty') - .1, 1, 0, 60, { pre: '~', suf: ' KM', sub: 'across', size: 110 });
  hideAt(n, S[16] - .1); hideAt(mass, S[16] - .1);
  // beat 16: a city grid under a same-size dark circle
  const city = el('g', {}, g); gsap.set(city, { opacity: 0 }); g.insertBefore(city, g.firstChild);
  for (let k = 0; k < 13; k++) { el('line', { x1: 160, y1: 560 + k * 50, x2: 920, y2: 560 + k * 50, stroke: '#3a3480', 'stroke-width': 3 }, city); el('line', { x1: 160 + k * 63, y1: 540, x2: 160 + k * 63, y2: 1180, stroke: '#3a3480', 'stroke-width': 3 }, city); }
  for (let k = 0; k < 160; k++) el('circle', { cx: 170 + rnd() * 740, cy: 550 + rnd() * 620, r: 2 + rnd() * 3, fill: rnd() < .6 ? '#ffd27a' : '#9fc0ff', opacity: .8 }, city);
  tl.to(city, { opacity: 1, duration: .3 }, S[16]);
  tl.to(rul, { opacity: 0, duration: .2 }, S[16]);
  tl.to(bh, { opacity: .82, duration: .3 }, S[16]);
  const cl = label(CX, 1150, 'ABOUT THE WIDTH OF A BIG CITY', '#1b1650', '#fff', 32);
  showAt(cl, S[16] + .2); hideAt(cl, S[17] - .1);
  out(g, S[17] - .05, .15);
})();

// ---------------------------------------------- beat 17: a giant one, you drift across unstretched
(function () {
  const g = scene();
  el('circle', { cx: CX, cy: 1900, r: 1150, fill: PURPLE, opacity: .3, filter: 'url(#glowBig)' }, g);
  el('circle', { cx: CX, cy: 1900, r: 1010, fill: 'none', stroke: '#fff4cf', 'stroke-width': 26, filter: 'url(#glowSm)' }, g);
  el('circle', { cx: CX, cy: 1900, r: 1000, fill: '#000' }, g);
  const h = at2(g, 250, 760); const sw = el('g', {}, h); suit(sw); gsap.set(sw, { scale: .8, svgOrigin: '0 0' });
  const ok = label(CX, 600, 'NO STRETCH AT THE EDGE', '#2a1f66', '#5fe3ff', 32);
  cut(g, S[17] - .05, .15);
  const st = { u: 0 }; const f = () => h.setAttribute('transform', `translate(${250 + st.u * 520} ${760 + st.u * 220}) rotate(${st.u * 40})`);
  f(); tl.to(st, { u: 1, duration: D[17] + .3, ease: 'none', onUpdate: f }, S[17]);
  showAt(ok, at(17, 'noticing') - .3);
  hideAt(ok, S[18] - .1);
  zoom(g, CX, 900, S[17], D[17], 1.1, 1);
  out(g, S[18] - .05, .15);
})();

// ---------------------------------------------- beat 18: tiny or giant?
(function () {
  const g = scene();
  const card = (x, title, col, r) => {
    const c = el('g', {}, g);
    el('rect', { x: x - 200, y: 620, width: 400, height: 460, rx: 36, fill: '#15103f', stroke: col, 'stroke-width': 6 }, c);
    blackHole(c, x, 820, r, true);
    const t = el('text', { x, y: 1030, 'text-anchor': 'middle', fill: '#fff', 'font-size': 56, 'font-family': 'Inter Tight', 'font-weight': 800 }, c); t.textContent = title;
    return c;
  };
  const a = card(300, 'TINY', '#ff5a5a', 22), b = card(780, 'GIANT', CYAN, 58);
  const vs = el('text', { x: CX, y: 880, 'text-anchor': 'middle', fill: GOLD, 'font-size': 64, 'font-family': 'Inter Tight', 'font-weight': 800 }, g); vs.textContent = 'VS';
  cut(g, S[18] - .05, .12);
  pop(a, 300, 850, at(18, 'tiny') - .1, .3); pop(b, 780, 850, at(18, 'giant') - .1, .3);
  pulse(a, 300, 850, at(18, 'which'), .07); pulse(b, 780, 850, at(18, 'fall'), .07);
})();
