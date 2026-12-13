// 04 · Voyager 1. Visual zone y 520-1180, centre (540, 855).
const CX = 540, CY = 855;
const EARTH = ['#2f7dff', '#3fd28f'];

// a generic 1970s-style probe: big white dish, instrument bus, two booms (no insignia). Centred on (0,0), ~260 px wide.
function probe(parent) {
  const g = el('g', {}, parent);
  el('line', { x1: -20, y1: 20, x2: -150, y2: 110, stroke: '#9a9fc4', 'stroke-width': 5 }, g);       // RTG boom
  el('rect', { x: -175, y: 100, width: 40, height: 22, rx: 4, fill: '#6f749e' }, g);
  el('line', { x1: 20, y1: 20, x2: 170, y2: 70, stroke: '#9a9fc4', 'stroke-width': 4 }, g);          // science boom
  el('rect', { x: 160, y: 58, width: 26, height: 26, rx: 4, fill: '#8d93b8' }, g);
  el('line', { x1: 0, y1: 0, x2: 30, y2: -190, stroke: '#cfd3ea', 'stroke-width': 3 }, g);          // magnetometer
  el('rect', { x: -38, y: 8, width: 76, height: 40, rx: 6, fill: '#8d93b8' }, g);                   // bus
  el('ellipse', { cx: 0, cy: 0, rx: 110, ry: 92, fill: '#eef0fa' }, g);                              // dish
  el('ellipse', { cx: 6, cy: -2, rx: 88, ry: 72, fill: '#d6d9ee' }, g);
  el('circle', { cx: 0, cy: 0, r: 12, fill: '#b9bed9' }, g);
  el('ellipse', { cx: 40, cy: -40, rx: 30, ry: 14, fill: '#fff', opacity: .6, transform: 'rotate(-30 40 -40)' }, g);
  const rec = el('circle', { cx: 52, cy: 34, r: 12, fill: GOLD, stroke: '#a07818', 'stroke-width': 2 }, g); // golden record
  return g;
}
function holder(parent, x, y, s, rot) { return el('g', { transform: `translate(${x} ${y}) rotate(${rot || 0}) scale(${s || 1})` }, parent); }
function rings(parent, cx, cy, n, col) {
  const out = [];
  for (let k = 0; k < n; k++) out.push(el('circle', { cx, cy, r: 60, fill: 'none', stroke: col || CYAN, 'stroke-width': 5, opacity: 0 }, parent));
  return out;
}
function pulseRings(rs, cx, cy, t, dur, maxR, every) {
  rs.forEach((r, k) => {
    const n = Math.max(1, Math.floor(dur / (every * rs.length)));
    tl.fromTo(r, { attr: { r: 60 }, opacity: .8 }, { attr: { r: maxR }, opacity: 0, duration: every * rs.length, ease: 'power1.out', repeat: n - 1, immediateRender: false }, t + k * every);
  });
}

// ------------------------------------------------ OPENING: the probe with its signal rings
function OPENING(g) {
  for (let k = 0; k < 3; k++) el('circle', { cx: 470, cy: 820, r: 160 + k * 90, fill: 'none', stroke: CYAN, 'stroke-width': 5, opacity: .55 - k * .17 }, g);
  const h = holder(g, 560, 860, 1.45, -12); probe(h);
  return h;
}

// ---------------------------------------------- beat 0
const s0 = scene(true);
(function () {
  const h = OPENING(s0);
  const st = [...s0.childNodes].slice(0, 3);
  st.forEach(c => tl.to(c, { opacity: 0, duration: .4 }, .3));
  const rs = rings(s0, 470, 820, 4);
  pulseRings(rs, 470, 820, .3, D[0], 520, .45);
  const p = { r: -12 }; const f = () => h.setAttribute('transform', `translate(560 860) rotate(${p.r}) scale(1.45)`);
  tl.to(p, { r: -4, duration: D[0] + .3, ease: 'sine.inOut', onUpdate: f }, 0);
  zoom(s0, CX, CY, 0, D[0] + .3, 1, 1.1);
  out(s0, S[1] - .05, .15);
})();

// ---------------------------------------------- beats 1-2: launched 1977, Jupiter, Saturn, never stopped
(function () {
  const g = scene();
  const jup = sphere(g, 230, 880, 230, ['#d9a066', '#b5784a', '#f1d1a5', '#8e5a3a'], { bands: true, haloCol: '#e8a86a', haloOp: .3 });
  const sat = sphere(g, 860, 700, 80, ['#e6cf94', '#c9a96b', '#f3e2b6'], { bands: true, ring: '#e9d9a8', haloOp: .25 });
  gsap.set(sat, { opacity: 0 });
  const h = holder(g, 900, 1100, .55, 20); probe(h);
  const tag = label(CX, 580, 'LAUNCHED 1977', '#2a1f66', GOLD, 36);
  cut(g, S[1] - .05, .12);
  showAt(tag, S[1] + .1);
  const st = { u: 0 };
  const f = () => { const u = st.u; h.setAttribute('transform', `translate(${900 - u * 520} ${1100 - u * 420 + Math.sin(u * 3.1) * -60}) rotate(${20 - u * 30}) scale(${.55 - u * .2})`); };
  f(); tl.to(st, { u: 1, duration: D[1] + D[2], ease: 'power1.inOut', onUpdate: f }, S[1]);
  tl.to(sat, { opacity: 1, duration: .3 }, at(1, 'saturn') - .2);
  pop(sat, 860, 700, at(1, 'saturn') - .2, .4);
  hideAt(tag, S[2] - .1);
  tl.to(jup, { x: -160, duration: D[1] + D[2], ease: 'power1.in' }, S[1]);
  zoom(g, CX, 850, S[2], D[2] + .1, 1, .7, 'power2.in');
  out(g, S[3] - .05, .12);
})();

// ---------------------------------------------- beat 3: the Sun's bubble, crossed in 2012
(function () {
  const g = scene();
  const sun = el('g', {}, g);
  el('circle', { cx: 330, cy: 900, r: 70, fill: '#ffb347', opacity: .5, filter: 'url(#glowBig)' }, sun);
  el('circle', { cx: 330, cy: 900, r: 26, fill: '#ffd560' }, sun);
  const bub = el('path', { d: 'M330,610 C620,600 790,760 820,900 C790,1040 620,1200 330,1190 C120,1180 60,1050 60,900 C60,750 120,620 330,610 Z', fill: '#5a8cff', opacity: .12, stroke: '#9fc0ff', 'stroke-width': 5 }, g);
  const lab = label(330, 1160, "THE SUN'S BUBBLE", '#1b1650', '#9fc0ff', 30);
  const h = holder(g, 560, 860, .3, -10); probe(h);
  const yr = label(880, 700, '2012', GOLD, INK, 46);
  cut(g, S[3] - .05, .12);
  showAt(lab, S[3] + .2);
  const st = { x: 560 }; const f = () => h.setAttribute('transform', `translate(${st.x} ${860 - (st.x - 560) * .25}) rotate(-10) scale(.3)`);
  f(); tl.to(st, { x: 960, duration: D[3], ease: 'power1.inOut', onUpdate: f }, S[3]);
  showAt(yr, at(3, '2012'));
  tl.to(bub, { attr: { 'stroke-width': 10 }, duration: .15, yoyo: true, repeat: 1 }, at(3, 'interstellar') - .2);
  flash(at(3, 'interstellar'), '#9fc0ff', .2);
  hideAt(lab, S[4] - .1); hideAt(yr, S[4] - .1);
  out(g, S[4] - .05, .12);
})();

// ---------------------------------------------- beats 4-6: how do we hear it? 23 watts, a faint signal
(function () {
  const g = scene();
  const h = holder(g, 760, 820, 1.1, -20); probe(h);
  const rs = rings(g, 640, 800, 4);
  cut(g, S[4] - .05, .12);
  pulseRings(rs, 640, 800, S[4], D[4] + D[5], 420, .4);
  zoom(g, 700, 820, S[4], D[4], 1, 1.15);
  // beat 5: a fridge bulb and the 23 W counter
  const bulb = el('g', {}, g); gsap.set(bulb, { opacity: 0 });
  el('circle', { cx: 270, cy: 760, r: 110, fill: '#ffe7a8', opacity: .4, filter: 'url(#glowBig)' }, bulb);
  el('path', { d: 'M270,660 C340,660 370,710 370,760 C370,810 330,830 320,870 L220,870 C210,830 170,810 170,760 C170,710 200,660 270,660 Z', fill: '#fff6cf' }, bulb);
  el('rect', { x: 222, y: 872, width: 96, height: 46, rx: 8, fill: '#a7abc9' }, bulb);
  tl.to(bulb, { opacity: 1, duration: .25 }, at(5, 'transmitter'));
  pop(bulb, 270, 790, at(5, 'transmitter'), .4);
  const n = counter(270, 1080, at(5, 'twenty') - .1, .9, 0, 23, { suf: ' W', sub: 'about a fridge bulb', size: 110 });
  hideAt(n, S[6] - .1);
  // beat 6: the signal stretches out across the dark and thins away
  tl.to(bulb, { opacity: 0, duration: .2 }, S[6]);
  tl.to(g, { x: 330, duration: .5, ease: 'power2.inOut' }, S[6]);
  const wave = []; for (let k = 0; k <= 140; k++) { const x = 900 - k * 6.4, a = 60 * Math.exp(-k / 30); wave.push(`${x.toFixed(1)},${(820 + a * Math.sin(k * .5)).toFixed(1)}`); }
  const w = el('polyline', { points: wave.join(' '), fill: 'none', stroke: CYAN, 'stroke-width': 5, opacity: 0 }, stage); SCENES.push(w);
  tl.set(w, { opacity: 1 }, S[6] + .2); draw(w, S[6] + .2, D[6] - .3, 'none');
  const ear = sphere(stage, 70, 820, 34, EARTH, { haloCol: '#3d8bff' }); SCENES.push(ear); gsap.set(ear, { opacity: 0 }); tl.to(ear, { opacity: 1, duration: .2 }, S[6] + .2);
  out(w, S[7] - .05, .1); out(ear, S[7] - .05, .1);
  out(g, S[7] - .05, .12);
})();

// ---------------------------------------------- beat 7: 70-metre dishes
(function () {
  const g = scene();
  const dish = el('g', {}, g);
  el('path', { d: 'M500,1170 L540,930 L580,1170 Z', fill: '#4b4f7c' }, dish);
  el('rect', { x: 420, y: 1160, width: 240, height: 24, rx: 6, fill: '#3a3e66' }, dish);
  const bowl = el('g', {}, dish);
  el('path', { d: 'M260,760 Q540,1080 820,760 Z', fill: '#e6e8f5' }, bowl);
  el('path', { d: 'M300,775 Q540,1030 780,775', fill: 'none', stroke: '#b9bed9', 'stroke-width': 6 }, bowl);
  el('line', { x1: 540, y1: 910, x2: 540, y2: 640, stroke: '#cfd3ea', 'stroke-width': 6 }, bowl);
  el('circle', { cx: 540, cy: 640, r: 16, fill: '#cfd3ea' }, bowl);
  const person = el('g', {}, g); el('circle', { cx: 720, cy: 1126, r: 7, fill: '#fff' }, person); el('rect', { x: 715, y: 1134, width: 10, height: 26, rx: 4, fill: '#fff' }, person);
  const pl = label(760, 1090, 'YOU', '#1b1650', '#fff', 24);
  cut(g, S[7] - .05, .12);
  tl.fromTo(bowl, { rotation: 18, svgOrigin: '540 930' }, { rotation: -6, svgOrigin: '540 930', duration: D[7], ease: 'power2.out', immediateRender: false }, S[7]);
  showAt(pl, S[7] + .3);
  const n = counter(CX, 560, at(7, 'seventy') - .1, .8, 0, 70, { suf: ' M', sub: 'wide', size: 96 });
  hideAt(n, S[8] - .1); hideAt(pl, S[8] - .1);
  out(g, S[8] - .05, .12);
})();

// ---------------------------------------------- beat 8: fixed a broken chip in 2024
(function () {
  const g = scene();
  const chip = el('g', {}, g);
  el('rect', { x: 400, y: 720, width: 280, height: 280, rx: 26, fill: '#1e1a4f', stroke: '#8d93b8', 'stroke-width': 6 }, chip);
  for (let k = 0; k < 6; k++) for (const [x1, y1, x2, y2] of [[430 + k * 45, 720, 430 + k * 45, 680], [430 + k * 45, 1000, 430 + k * 45, 1040], [400, 750 + k * 45, 360, 750 + k * 45], [680, 750 + k * 45, 720, 750 + k * 45]]) el('line', { x1, y1, x2, y2, stroke: '#8d93b8', 'stroke-width': 8 }, chip);
  const bad = el('g', {}, g);
  el('line', { x1: 480, y1: 800, x2: 600, y2: 920, stroke: '#ff4d4d', 'stroke-width': 18, 'stroke-linecap': 'round' }, bad);
  el('line', { x1: 600, y1: 800, x2: 480, y2: 920, stroke: '#ff4d4d', 'stroke-width': 18, 'stroke-linecap': 'round' }, bad);
  const good = el('path', { d: 'M470,865 L520,915 L615,800', fill: 'none', stroke: '#3cf2a0', 'stroke-width': 20, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: 0 }, g);
  const beam = el('path', { d: 'M100,560 L400,760', stroke: GOLD, 'stroke-width': 6, 'stroke-dasharray': '4 14', opacity: 0 }, g);
  const yr = label(CX, 1110, 'FIXED REMOTELY · 2024', '#2a1f66', GOLD, 36);
  cut(g, S[8] - .05, .12);
  pop(chip, CX, 860, S[8], .5);
  tl.set(beam, { opacity: 1 }, at(8, 'fixed') - .2); draw(beam, at(8, 'fixed') - .2, .5);
  tl.to(bad, { opacity: 0, duration: .2 }, at(8, 'chip'));
  tl.set(good, { opacity: 1 }, at(8, 'chip')); draw(good, at(8, 'chip'), .4);
  showAt(yr, at(8, '2024') - .1);
  hideAt(yr, S[9] - .1);
  out(g, S[9] - .05, .12);
})();

// ---------------------------------------------- beats 9-10: a light pulse, a full day to arrive
(function () {
  const g = scene();
  const ear = sphere(g, 150, 700, 60, EARTH, { haloCol: '#3d8bff' });
  const h = holder(g, 930, 700, .3, -10); probe(h);
  el('line', { x1: 220, y1: 700, x2: 880, y2: 700, stroke: '#4d4890', 'stroke-width': 4, 'stroke-dasharray': '6 10' }, g);
  const pulseDot = el('g', {}, g); el('circle', { cx: 0, cy: 0, r: 34, fill: 'url(#blueGlow)' }, pulseDot); el('circle', { cx: 0, cy: 0, r: 9, fill: '#fff' }, pulseDot);
  cut(g, S[9] - .05, .12);
  const st = { x: 220 }; const f = () => pulseDot.setAttribute('transform', `translate(${st.x} 700)`);
  f(); tl.to(st, { x: 450, duration: D[9], ease: 'power1.out', onUpdate: f }, S[9]);
  // beat 10: a 24-hour clock sweeps as the pulse crawls on
  const ck = el('g', {}, g); gsap.set(ck, { opacity: 0 });
  el('circle', { cx: CX, cy: 960, r: 150, fill: '#15103f', stroke: GOLD, 'stroke-width': 8 }, ck);
  const sweep = el('path', { d: `M${CX},810 A150,150 0 1 1 ${CX - .01},810`, fill: 'none', stroke: GOLD, 'stroke-width': 26, opacity: .5 }, ck);
  const hand = el('line', { x1: CX, y1: 960, x2: CX, y2: 830, stroke: '#fff', 'stroke-width': 8, 'stroke-linecap': 'round' }, ck);
  tl.to(ck, { opacity: 1, duration: .2 }, S[10] - .05);
  tl.to(st, { x: 880, duration: D[10] + .3, ease: 'none', onUpdate: f }, S[10]);
  draw(sweep, S[10], D[10], 'none');
  tl.fromTo(hand, { rotation: 0, svgOrigin: `${CX} 960` }, { rotation: 360, svgOrigin: `${CX} 960`, duration: D[10], ease: 'none', immediateRender: false }, S[10]);
  const n = counter(CX, 1160, S[10] + .1, D[10] - .3, 0, 24, { pre: '~', suf: ' HOURS', sub: 'one way, at light speed', size: 88 });
  hideAt(n, S[11] - .1);
  out(g, S[11] - .05, .12);
})();

// ---------------------------------------------- beats 11-13: Earth → a marble → Voyager 30 km away
(function () {
  const g = scene();
  const e = el('g', {}, g); sphere(e, CX, 840, 230, EARTH, { haloCol: '#3d8bff' });
  cut(g, S[11] - .05, .12);
  pop(e, CX, 840, S[11], .3);
  // beat 12: shrink to a marble with a 1.5 cm ruler
  tl.to(e, { scale: .14, svgOrigin: `${CX} 840`, duration: .6, ease: 'power3.inOut' }, at(12, 'marble') - .5);
  const rul = el('g', {}, g); gsap.set(rul, { opacity: 0 });
  el('line', { x1: CX - 34, y1: 900, x2: CX + 34, y2: 900, stroke: GOLD, 'stroke-width': 5 }, rul);
  el('line', { x1: CX - 34, y1: 885, x2: CX - 34, y2: 915, stroke: GOLD, 'stroke-width': 5 }, rul);
  el('line', { x1: CX + 34, y1: 885, x2: CX + 34, y2: 915, stroke: GOLD, 'stroke-width': 5 }, rul);
  tl.to(rul, { opacity: 1, duration: .2 }, at(12, 'marble'));
  const cm = label(CX, 960, '1.5 CM', GOLD, INK, 36); showAt(cm, at(12, 'marble'));
  hideAt(cm, S[13] - .1);
  // beat 13: the marble slides left; a 30 km road runs to a dot on the right
  tl.to([e, rul], { x: -380, duration: .5, ease: 'power2.inOut' }, S[13] - .1);
  const road = el('path', { d: 'M200,860 C400,760 650,960 920,840', fill: 'none', stroke: GOLD, 'stroke-width': 6, 'stroke-dasharray': '14 12' }, g);
  gsap.set(road, { opacity: 0 }); tl.set(road, { opacity: 1 }, S[13] + .2); draw(road, S[13] + .2, D[13] - .4, 'power1.inOut');
  const vdot = starPt(g, 920, 840, 14); gsap.set(vdot, { opacity: 0 }); tl.to(vdot, { opacity: 1, duration: .2 }, S[13] + D[13] - .3);
  const n = counter(CX, 1080, S[13] + .2, D[13] - .4, 0, 30, { pre: '~', suf: ' KM', sub: 'from the marble to Voyager', size: 110 });
  hideAt(n, S[14] - .1);
  out(g, S[14] - .05, .12);
})();

// ---------------------------------------------- beat 14: racing outward at 61,000 km/h
(function () {
  const g = scene();
  const streak = [];
  for (let k = 0; k < 50; k++) { const y = 560 + rnd() * 600, len = 100 + rnd() * 260; streak.push(el('line', { x1: 0, y1: y, x2: len, y2: y, stroke: '#cfc6ff', 'stroke-width': 2 + rnd() * 3, opacity: .5 + rnd() * .4, 'stroke-linecap': 'round' }, g)); }
  const h = holder(g, CX, 820, .9, -8); probe(h);
  cut(g, S[14] - .05, .12);
  streak.forEach(l => tl.fromTo(l, { x: 1200 }, { x: -400, duration: .5 + rnd() * .4, ease: 'none', repeat: 5, immediateRender: false }, S[14] + rnd() * .4));
  const n = counter(CX, 1100, at(14, 'sixty') - .1, 1, 0, 61000, { suf: ' KM/H', size: 108 });
  hideAt(n, S[15] - .1);
  out(g, S[15] - .05, .12);
})();

// ---------------------------------------------- beat 15: power fading, silent in the 2030s?
(function () {
  const g = scene();
  const h = holder(g, CX, 800, 1, -8); probe(h);
  const rs = rings(g, 470, 780, 3);
  const bat = el('g', {}, g);
  el('rect', { x: 340, y: 1030, width: 360, height: 90, rx: 16, fill: 'none', stroke: '#cfc6ff', 'stroke-width': 6 }, bat);
  el('rect', { x: 700, y: 1058, width: 18, height: 34, rx: 4, fill: '#cfc6ff' }, bat);
  const lvl = el('rect', { x: 352, y: 1042, width: 336, height: 66, rx: 10, fill: '#3cf2a0' }, bat);
  cut(g, S[15] - .05, .12);
  pulseRings(rs, 470, 780, S[15], D[15], 300, .5);
  tl.to(lvl, { attr: { width: 40 }, fill: '#ff4d4d', duration: D[15] - .5, ease: 'power1.in' }, S[15] + .2);
  tl.to(h, { opacity: .5, duration: D[15] }, S[15]);
  const yr = label(CX, 600, '2030s?', '#2a1f66', '#ff8a8a', 40);
  showAt(yr, at(15, '2030s') - .2); hideAt(yr, S[16] - .1);
  out(g, S[16] - .05, .12);
})();

// ---------------------------------------------- beats 16-17: the golden record, drifting on
function record(parent, cx, cy, r) {
  const g = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 1.25, fill: GOLD, opacity: .35, filter: 'url(#glowBig)' }, g);
  el('circle', { cx, cy, r, fill: '#e0a92a' }, g);
  for (let k = 1; k < 9; k++) el('circle', { cx, cy, r: r * (.25 + k * .085), fill: 'none', stroke: '#b8861c', 'stroke-width': 2, opacity: .7 }, g);
  el('circle', { cx, cy, r: r * .22, fill: '#f6d27a' }, g);
  el('path', { d: `M${cx - r * .7},${cy - r * .55} A${r * .9},${r * .9} 0 0 1 ${cx + r * .1},${cy - r * .88}`, stroke: '#fff6d6', 'stroke-width': 10, fill: 'none', opacity: .55, 'stroke-linecap': 'round' }, g);
  return g;
}
(function () {
  const g = scene();
  const rec = record(g, CX, 850, 250);
  cut(g, S[16] - .05, .15);
  pop(rec, CX, 850, at(16, 'golden') - .2, .3, .6);
  tl.fromTo(rec, { rotation: 0, svgOrigin: `${CX} 850` }, { rotation: 140, svgOrigin: `${CX} 850`, duration: D[16] + D[17] + .5, ease: 'none', immediateRender: false }, S[16]);
  const yrs = label(CX, 1160, 'DRIFTING FOR BILLIONS OF YEARS', '#2a1f66', GOLD, 30);
  showAt(yrs, at(16, 'billions') - .1); hideAt(yrs, S[17] - .1);
  // beat 17: sound waves ripple out from the record
  const rs = rings(g, CX, 850, 4, GOLD);
  pulseRings(rs, CX, 850, S[17], D[17] + .4, 420, .35);
  zoom(g, CX, 850, S[17], D[17] + .4, 1, 1.12);
})();
