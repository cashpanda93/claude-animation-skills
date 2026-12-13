// 08 · If the Sun vanished. Visual zone y 520-1170, centre (540, 850). Accent: dying-sun red-orange.
const CX = 540, CY = 850;
const EARTH = ['#2f7dff', '#3fd28f'];
const SAT = ['#e8c98a', '#d4a85f', '#f3e0b0', '#b98d4c'];
function earth(parent, cx, cy, r, o) { return sphere(parent, cx, cy, r, EARTH, Object.assign({ haloCol: '#3d8bff', haloOp: .45, spots: 4, night: .5 }, o || {})); }
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function sun(parent, cx, cy, r) {
  const g = el('g', {}, parent);
  rays(g, cx, cy, { col: '#ffcf70', n: 14, len: r * 5.2, op: .3 });
  el('circle', { cx, cy, r: r * 1.9, fill: '#ff8a3d', opacity: .35, filter: 'url(#glowBig)' }, g);
  el('circle', { cx, cy, r: r * 1.25, fill: '#ffb347', opacity: .55, filter: 'url(#glow)' }, g);
  el('circle', { cx, cy, r, fill: '#ffd560' }, g);
  el('circle', { cx: cx + r * .25, cy: cy - r * .25, r: r * .55, fill: '#fff4c2', opacity: .6, filter: 'url(#soft)' }, g);
  for (let k = 0; k < 5; k++) { const a = rnd() * 6.28; el('path', { d: `M${cx + r * .95 * Math.cos(a)},${cy + r * .95 * Math.sin(a)} q${30 * Math.cos(a + 1)},${30 * Math.sin(a + 1)} ${60 * Math.cos(a)},${60 * Math.sin(a)}`, fill: 'none', stroke: '#ffcf70', 'stroke-width': 8, opacity: .6, 'stroke-linecap': 'round' }, g); }
  return g;
}
// a running mm:ss clock overlay
function clock(cx, cy, t, dur, s0, s1, o) {
  o = o || {}; const d = ov('num ink', '', `${o.size ? `font-size:${o.size}px;` : ''}color:${o.color || GOLD}`);
  const st = { v: s1 }, f = () => { const v = Math.round(st.v); d.innerHTML = `${Math.floor(v / 60)}:${String(v % 60).padStart(2, '0')}${o.sub ? `<small>${o.sub}</small>` : ''}`; };
  f(); place(d, cx, cy); st.v = s0; f(); showAt(d, t);
  tl.to(st, { v: s1, duration: dur, ease: o.ease || 'none', onUpdate: f }, t); return d;
}

// ------------------------------------------------ OPENING: the Sun, light racing to a small Earth
function OPENING(g) {
  const s = sun(g, 470, 760, 190);
  flare(g, 560, 690, { col: '#ffe2b0', w: 560 });
  const bg = el('linearGradient', { id: 'beamG', x1: 470, y1: 760, x2: 900, y2: 1090, gradientUnits: 'userSpaceOnUse' }, g);
  el('stop', { offset: 0, 'stop-color': '#ffd560', 'stop-opacity': .0 }, bg); el('stop', { offset: .4, 'stop-color': '#ffd560', 'stop-opacity': .45 }, bg); el('stop', { offset: 1, 'stop-color': '#fff2c0', 'stop-opacity': .7 }, bg);
  el('path', { d: 'M560,800 L880,1050 L860,1110 L540,830 Z', fill: 'url(#beamG)', filter: 'url(#soft)' }, g);
  const ph = el('line', { x1: 560, y1: 815, x2: 880, y2: 1075, stroke: '#fffbe6', 'stroke-width': 6, 'stroke-dasharray': '10 40', 'stroke-linecap': 'round' }, g);
  const e = el('g', {}, g); earth(e, 905, 1090, 58, { night: .35 });
  return [s, ph, e];
}

// ---------------------------------------------- beats 0-1
const s0 = scene(true);
let prev = s0;
(function () {
  const [s, ph] = OPENING(s0);
  tl.fromTo(ph, { strokeDashoffset: 0 }, { strokeDashoffset: -500, duration: S[2], ease: 'none', immediateRender: false }, 0);
  zoom(s0, 600, 880, 0, S[2], 1, 1.1);
  pulse(s, 470, 760, at(1, 'timing'), .06);
  const sw = el('g', {}, s0); gsap.set(sw, { opacity: 0 });
  el('circle', { cx: 860, cy: 640, r: 70, fill: '#140f3c', stroke: GOLD, 'stroke-width': 8 }, sw); el('rect', { x: 848, y: 552, width: 24, height: 22, rx: 4, fill: GOLD }, sw);
  const hand = el('line', { x1: 860, y1: 640, x2: 860, y2: 588, stroke: '#fff', 'stroke-width': 7, 'stroke-linecap': 'round' }, sw);
  tl.to(sw, { opacity: 1, duration: .2 }, at(1, 'timing') - .2); pop(sw, 860, 640, at(1, 'timing') - .2, .2);
  tl.fromTo(hand, { rotation: 0, svgOrigin: '860 640' }, { rotation: 360, svgOrigin: '860 640', duration: 1.4, ease: 'power1.inOut', immediateRender: false }, at(1, 'real'));
  const te = label(470, 1080, 'THOUGHT EXPERIMENT', '#3b1a10', '#ffcf9a', 48); showAt(te, at(1, 'actually') - .1); hideAt(te, S[2] - .1);
})();

// ---------------------------------------------- beats 2-3: the Sun is gone; the last light crosses to Earth; clock to 8:20; darkness
(function () {
  const g = scene();
  el('circle', { cx: 110, cy: 850, r: 70, fill: 'none', stroke: '#ffcf9a', 'stroke-width': 4, 'stroke-dasharray': '10 10', opacity: .6 }, g);
  const e = el('g', {}, g); earth(e, 960, 850, 62, { night: .3 });
  const dayGlow = el('circle', { cx: 960, cy: 850, r: 95, fill: '#ffd560', opacity: .25, filter: 'url(#glow)' }, g);
  const bid = 'lb' + Math.floor(rnd() * 1e6), lg = el('linearGradient', { id: bid }, g);
  el('stop', { offset: 0, 'stop-color': '#ffd560', 'stop-opacity': 0 }, lg); el('stop', { offset: .7, 'stop-color': '#ffe9a0', 'stop-opacity': .75 }, lg); el('stop', { offset: 1, 'stop-color': '#fffbe6', 'stop-opacity': .95 }, lg);
  const band = el('rect', { x: 0, y: 760, width: 1080, height: 180, fill: `url(#${bid})`, filter: 'url(#soft)' }, g);
  collapse(prev, g, S[2] - .02, 470, 760);
  const tEnd = at(3, 'darkness');
  // the light's trailing edge sweeps from the Sun's empty spot past Earth
  tl.fromTo(band, { attr: { x: -900 } }, { attr: { x: 1000 }, duration: tEnd - S[2], ease: 'none', immediateRender: false }, S[2]);
  gsap.set(band, { attr: { x: -900 } });
  const c = clock(CX, 620, S[2] + .1, tEnd - S[2] - .15, 0, 500, { sub: 'light travel time', size: 120 });
  hideAt(c, S[4] - .1);
  interrupt('black', tEnd - .05, .9);
  tl.set(dayGlow, { opacity: 0 }, tEnd);
  prev = g;
})();

// ---------------------------------------------- beats 4-5: the Moon goes dark; Saturn shines on for two more hours
(function () {
  const g = scene();
  for (let k = 0; k < 140; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (540 + rnd() * 600).toFixed(0), r: (.8 + rnd() * 1.8).toFixed(1), fill: '#fff', opacity: (.35 + rnd() * .5).toFixed(2) }, g);
  const m = el('g', {}, g); sphere(m, 780, 680, 80, ['#d8dbe6', '#a3a8b8'], { haloCol: '#e6ecff', haloOp: .5, spots: 4, night: .1 });
  const sh = el('g', {}, g); sphere(sh, 290, 900, 40, SAT, { bands: true, ring: '#f0d9a0', haloCol: '#ffd27a', haloOp: .7, night: .4 });
  el('circle', { cx: 290, cy: 900, r: 120, fill: '#ffd27a', opacity: .18, filter: 'url(#glowBig)' }, sh);
  whip(prev, g, S[4] - .02, 1);
  tl.to(m, { opacity: 0, duration: .9, ease: 'power2.in' }, at(4, 'dark') - .1);
  const rl = label(780, 820, 'ONLY REFLECTED LIGHT', '#1b1650', '#dfe8ff', 48); showAt(rl, at(4, 'reflects') - .15); hideAt(rl, S[5] - .1);
  // beat 5: push to Saturn
  zoom(g, 290, 900, S[5], D[5] + .2, 1, 1.9, 'power2.inOut');
  const hrs = counter(CX, 1100, at(5, 'two') - .1, 1, 0, 2, { suf: '+ hours', sub: 'Saturn still lit by old sunlight', size: 104, color: GOLD });
  hideAt(hrs, S[6] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 6-7: gravity ripples at light speed; Earth circles an empty point
(function () {
  const g = scene();
  const rings = []; for (let k = 0; k < 6; k++) rings.push(el('circle', { cx: CX, cy: 850, r: 30, fill: 'none', stroke: ACCENT, 'stroke-width': 6, opacity: 0 }, g));
  el('circle', { cx: CX, cy: 850, r: 10, fill: 'none', stroke: '#ffcf9a', 'stroke-width': 3, 'stroke-dasharray': '4 4' }, g);
  lensZoom(prev, g, S[6] - .05, 290, 900);
  rings.forEach((r, k) => { const t0 = S[6] + k * .35; tl.set(r, { opacity: .8 }, t0); tl.to(r, { attr: { r: 520 }, opacity: 0, duration: 1.6, ease: 'power1.out' }, t0); });
  const orb = el('ellipse', { cx: CX, cy: 850, rx: 380, ry: 230, fill: 'none', stroke: '#9cc4ff', 'stroke-width': 4, opacity: 0, 'stroke-dasharray': '10 10' }, g);
  const eh = el('g', {}, g); earth(eh, 0, 0, 52, { night: .7 }); gsap.set(eh, { opacity: 0 });
  const st = { a: 3.6 }; const f = () => eh.setAttribute('transform', `translate(${(CX + 380 * Math.cos(st.a)).toFixed(1)} ${(850 + 230 * Math.sin(st.a)).toFixed(1)})`); f();
  tl.to([orb, eh], { opacity: 1, duration: .3 }, S[7] - .1);
  tl.to(st, { a: 3.6 + 2.4, duration: D[7] + .3, ease: 'none', onUpdate: f }, S[7]);
  const em = label(CX, 850, 'EMPTY', '#2a1020', '#ffcf9a', 48); showAt(em, at(7, 'empty') - .1); hideAt(em, S[8] - .1);
  interrupt('freeze', at(7, 'empty') + .1, .7);
  const c = clock(CX, 600, at(7, 'eight') - .1, .9, 0, 500, { sub: 'still orbiting', size: 96, color: '#9cc4ff', ease: 'power2.out' });
  hideAt(c, S[8] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 8-10: how do we know? a galaxy; two neutron stars merge; waves and light arrive ~2 s apart
(function () {
  const g = scene();
  const gal = el('g', {}, g);
  el('ellipse', { cx: CX, cy: 850, rx: 330, ry: 120, fill: '#b9a8ff', opacity: .16, filter: 'url(#glowBig)' }, gal);
  el('ellipse', { cx: CX, cy: 850, rx: 90, ry: 40, fill: '#ffe7b0', opacity: .55, filter: 'url(#glow)' }, gal);
  for (let k = 0; k < 220; k++) { const arm = k % 2, t = rnd() * 3.2, rr = 40 + t * 90, a = t * 1.15 + arm * Math.PI; el('circle', { cx: (CX + rr * Math.cos(a)).toFixed(1), cy: (850 + rr * .36 * Math.sin(a)).toFixed(1), r: (1 + rnd() * 2.4).toFixed(1), fill: rnd() < .7 ? '#dcd2ff' : '#9cc4ff', opacity: (.5 + rnd() * .5).toFixed(2) }, gal); }
  tl.fromTo(gal, { rotation: 0, svgOrigin: `${CX} 850` }, { rotation: -8, svgOrigin: `${CX} 850`, duration: D[8] + .4, ease: 'none', immediateRender: false }, S[8]);
  lensZoom(prev, g, S[8] - .05, CX, 850);
  // beat 9: dive into the merger
  const m = scene();
  const a = el('g', {}, m), b = el('g', {}, m);
  [a, b].forEach(h => { el('circle', { cx: 0, cy: 0, r: 48, fill: '#9cc4ff', opacity: .5, filter: 'url(#glow)' }, h); el('circle', { cx: 0, cy: 0, r: 20, fill: '#f2f7ff' }, h); });
  const trail = el('path', { d: '', fill: 'none', stroke: '#9cc4ff', 'stroke-width': 3, opacity: .5 }, m);
  const tMerge = S[9] + D[9] * .55, st = { u: 0 };
  const f = () => { const r = 260 * (1 - st.u) + 2, ang = st.u * 22; a.setAttribute('transform', `translate(${(CX + r * Math.cos(ang)).toFixed(1)} ${(850 + r * .5 * Math.sin(ang)).toFixed(1)})`); b.setAttribute('transform', `translate(${(CX - r * Math.cos(ang)).toFixed(1)} ${(850 - r * .5 * Math.sin(ang)).toFixed(1)})`); };
  f(); tl.to(st, { u: 1, duration: tMerge - S[9], ease: 'power2.in', onUpdate: f }, S[9]);
  lensZoom(g, m, S[9] - .02, CX, 850);
  const boom = el('circle', { cx: CX, cy: 850, r: 30, fill: '#fff', opacity: 0, filter: 'url(#glowSm)' }, m);
  tl.set(boom, { opacity: 1 }, tMerge); tl.to(boom, { attr: { r: 140 }, opacity: 0, duration: .9, ease: 'power2.out' }, tMerge);
  tl.set([a, b], { opacity: 0 }, tMerge); flash(tMerge, '#e6f0ff', .55); shake(tMerge, 10, .3);
  for (let k = 0; k < 5; k++) { const r = el('ellipse', { cx: CX, cy: 850, rx: 30, ry: 15, fill: 'none', stroke: ACCENT, 'stroke-width': 5, opacity: 0 }, m); const t0 = tMerge + k * .3; tl.set(r, { opacity: .8 }, t0); tl.to(r, { attr: { rx: 520, ry: 260 }, opacity: 0, duration: 1.5 }, t0); }
  const yr = label(CX, 620, '2017', GOLD, INK, 56); showAt(yr, S[9] + .1); hideAt(yr, at(9, 'hundred') - .3);
  const ly = counter(CX, 1100, at(9, 'hundred') - .2, 1.1, 0, 130, { suf: 'M', sub: 'light-years away', size: 104, color: '#9cc4ff' });
  hideAt(ly, S[10] - .1);
  // beat 10: the race. Two lanes reach Earth ~2 s apart after 130 million years
  const r = scene();
  const lane = (y, name, col) => { el('rect', { x: 70, y: y - 40, width: 820, height: 80, rx: 40, fill: '#140f3c', stroke: col, 'stroke-width': 3, opacity: .9 }, r); txt(r, 190, y + 14, name, 38, col); const d = el('g', {}, r); el('ellipse', { cx: 0, cy: y, rx: 70, ry: 22, fill: col, opacity: .5, filter: 'url(#soft)' }, d); el('circle', { cx: 0, cy: y, r: 16, fill: '#fff' }, d); return d; };
  const dw = lane(740, 'GRAVITY WAVES', ACCENT), dl = lane(920, 'LIGHT', GOLD);
  const eh = el('g', {}, r); earth(eh, 960, 830, 70);
  whip(m, r, S[10] - .02, 1);
  const tA = at(10, 'arriv') - .1;
  tl.fromTo(dw, { x: 280 }, { x: 880, duration: tA - S[10], ease: 'power1.in', immediateRender: false }, S[10]);
  tl.fromTo(dl, { x: 250 }, { x: 880, duration: tA - S[10] + .45, ease: 'power1.in', immediateRender: false }, S[10]);
  gsap.set(dw, { x: 280 }); gsap.set(dl, { x: 250 });
  const gap = label(CX, 1080, '1.7 SECONDS APART', '#3b1a10', '#ffcf9a', 52); showAt(gap, at(10, 'two') - .1); hideAt(gap, S[11] - .1);
  interrupt('shift', at(10, 'seconds') - .05, 1.1);
  prev = r;
})();

// ---------------------------------------------- beats 11-12: Earth flies off along a straight line at ~30 km/s
(function () {
  const g = scene();
  el('ellipse', { cx: 420, cy: 900, rx: 340, ry: 210, fill: 'none', stroke: '#9cc4ff', 'stroke-width': 4, opacity: .35, 'stroke-dasharray': '10 10' }, g);
  el('circle', { cx: 420, cy: 900, r: 8, fill: 'none', stroke: '#ffcf9a', 'stroke-width': 3 }, g);
  const tan = el('line', { x1: 420, y1: 690, x2: 1200, y2: 690, stroke: GOLD, 'stroke-width': 6, 'stroke-dasharray': '18 12', opacity: .8 }, g);
  const eh = el('g', {}, g); earth(eh, 0, 0, 56, { night: .6 });
  const st = { x: 420 }; const f = () => eh.setAttribute('transform', `translate(${st.x.toFixed(1)} 690)`); f();
  collapse(prev, g, S[11] - .02, CX, 850);
  draw(tan, at(11, 'straight') - .2, .8);
  tl.to(st, { x: 1180, duration: D[11] + .2, ease: 'power2.in', onUpdate: f }, at(11, 'flies') - .1);
  // beat 12: speed streaks
  const sp = scene(); const streaks = [];
  for (let k = 0; k < 40; k++) streaks.push(el('line', { x1: 0, y1: 0, x2: 120 + rnd() * 160, y2: 0, stroke: rnd() < .6 ? '#e6e0ff' : '#9cc4ff', 'stroke-width': 2 + rnd() * 3, opacity: .6, transform: `translate(${(rnd() * 1300).toFixed(0)} ${(540 + rnd() * 620).toFixed(0)})` }, sp));
  const e2 = el('g', {}, sp); earth(e2, CX, 860, 130, { night: .6 });
  whip(g, sp, S[12] - .02, 1);
  streaks.forEach(s => tl.fromTo(s, { x: 0 }, { x: -1500, duration: .7, repeat: 2, ease: 'none', immediateRender: false }, S[12]));
  const v = counter(CX, 1100, at(12, 'thirty') - .1, 1, 0, 30, { suf: ' km/s', sub: 'about 107,000 km/h', size: 108, color: GOLD });
  hideAt(v, S[13] - .1);
  prev = sp;
})();

// ---------------------------------------------- beat 13: New York → London in ~3 minutes
(function () {
  const g = scene();
  const gid = 'gl' + Math.floor(rnd() * 1e6), gg = el('radialGradient', { id: gid, cx: .5, cy: .3, r: .6 }, g);
  el('stop', { offset: 0, 'stop-color': '#2a63c8', 'stop-opacity': .9 }, gg); el('stop', { offset: .6, 'stop-color': '#173a8a', 'stop-opacity': .55 }, gg); el('stop', { offset: 1, 'stop-color': '#0a0730', 'stop-opacity': 0 }, gg);
  el('circle', { cx: CX, cy: 1500, r: 820, fill: `url(#${gid})` }, g);
  el('circle', { cx: CX, cy: 1500, r: 822, fill: 'none', stroke: '#9cc4ff', 'stroke-width': 8, opacity: .5, filter: 'url(#glowSm)' }, g);
  el('path', { d: 'M90,840 q60,-40 130,-20 q40,40 10,90 q-60,40 -140,10 Z', fill: '#2f6b3a', opacity: .8 }, g);
  el('path', { d: 'M800,800 q70,-30 140,0 q30,50 -10,90 q-70,30 -140,-10 Z', fill: '#2f6b3a', opacity: .8 }, g);
  const arc = el('path', { d: 'M190,860 Q540,560 880,830', fill: 'none', stroke: GOLD, 'stroke-width': 7, 'stroke-linecap': 'round' }, g);
  const ny = label(190, 930, 'NEW YORK', '#1b1650', '#fff', 48), lo = label(880, 900, 'LONDON', '#1b1650', '#fff', 48);
  lensZoom(prev, g, S[13] - .05, CX, 860);
  showAt(ny, at(13, 'york') - .2); draw(arc, at(13, 'york'), at(13, 'london') - at(13, 'york') + .3);
  showAt(lo, at(13, 'london') - .1);
  const c = clock(CX, 640, at(13, 'three') - .5, .8, 0, 180, { sub: 'at Earth’s orbital speed', size: 110, ease: 'power2.out' });
  hideAt(c, S[14] - .1); hideAt(ny, S[14] - .1); hideAt(lo, S[14] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 14-16: the surface freezes; the deep ocean stays liquid; life at the vents
(function () {
  const g = scene();
  const e = el('g', {}, g); earth(e, CX, 850, 240, { night: .45 });
  const ice = el('g', {}, g); gsap.set(ice, { opacity: 0 });
  el('circle', { cx: CX, cy: 850, r: 240, fill: '#e6f4ff', opacity: .85 }, ice);
  for (let k = 0; k < 14; k++) { const a = rnd() * 6.28, r1 = rnd() * 200; el('path', { d: `M${CX + r1 * Math.cos(a)},${850 + r1 * Math.sin(a)} l${(rnd() - .5) * 120},${(rnd() - .5) * 120} l${(rnd() - .5) * 90},${(rnd() - .5) * 90}`, fill: 'none', stroke: '#9cc4ff', 'stroke-width': 3, opacity: .7 }, ice); }
  el('circle', { cx: CX, cy: 850, r: 250, fill: 'none', stroke: '#dff4ff', 'stroke-width': 10, filter: 'url(#glowSm)' }, ice);
  whip(prev, g, S[14] - .02, -1);
  tl.to(ice, { opacity: 1, duration: .9, ease: 'power2.inOut' }, at(14, 'surface') - .1);
  interrupt('freeze', at(14, 'freeze') + .05, .7);
  // beat 15: cutaway descent through the ice into the dark ocean, warm glow below
  const c = scene(); const world = el('g', {}, c);
  const ig = el('linearGradient', { id: 'iceG', x1: 0, y1: 0, x2: 0, y2: 1 }, world); el('stop', { offset: 0, 'stop-color': '#eaf6ff' }, ig); el('stop', { offset: 1, 'stop-color': '#7fb8e6' }, ig);
  el('rect', { x: 0, y: 540, width: 1080, height: 150, fill: 'url(#iceG)', opacity: .9 }, world);
  for (let k = 0; k < 10; k++) el('path', { d: `M${k * 120},690 l40,-40 l30,30 l50,-60`, fill: 'none', stroke: '#ffffff', 'stroke-width': 3, opacity: .5 }, world);
  const og = el('linearGradient', { id: 'ocG', x1: 0, y1: 690, x2: 0, y2: 1700, gradientUnits: 'userSpaceOnUse' }, world);
  el('stop', { offset: 0, 'stop-color': '#174a8a', 'stop-opacity': .8 }, og); el('stop', { offset: .7, 'stop-color': '#0a1a40', 'stop-opacity': .8 }, og); el('stop', { offset: 1, 'stop-color': '#3a1a10', 'stop-opacity': .9 }, og);
  el('rect', { x: 0, y: 690, width: 1080, height: 1010, fill: 'url(#ocG)' }, world);
  el('ellipse', { cx: CX, cy: 1720, rx: 700, ry: 260, fill: '#ff7a3d', opacity: .55, filter: 'url(#glowBig)' }, world);
  el('path', { d: 'M0,1690 Q270,1650 540,1680 T1080,1670 L1080,1760 L0,1760 Z', fill: '#2a140c' }, world);
  // the vent and life (bottom of the world)
  el('path', { d: 'M480,1690 L505,1560 L575,1560 L600,1690 Z', fill: '#3a2418' }, world);
  const plume = []; for (let k = 0; k < 8; k++) plume.push(el('ellipse', { cx: 540, cy: 1540, rx: 26 + k * 4, ry: 18, fill: '#ffb27a', opacity: 0, filter: 'url(#soft)' }, world));
  [[420, 1690, 90], [450, 1690, 70], [650, 1690, 85], [690, 1690, 60], [380, 1690, 55]].forEach(([x, y, h]) => { el('line', { x1: x, y1: y, x2: x + (rnd() - .5) * 20, y2: y - h, stroke: '#f2e6d6', 'stroke-width': 9, 'stroke-linecap': 'round' }, world); el('circle', { cx: x, cy: y - h, r: 10, fill: '#ff3d5e' }, world); });
  for (let k = 0; k < 20; k++) el('circle', { cx: 300 + rnd() * 480, cy: 1440 + rnd() * 220, r: 3 + rnd() * 3, fill: '#7dfff0', opacity: .8 }, world);
  lensZoom(g, c, S[15] - .05, CX, 650);
  tl.fromTo(world, { y: 0 }, { y: -560, duration: D[15] + D[16] - .2, ease: 'power1.inOut', immediateRender: false }, S[15] + .3);
  const lq = label(CX, 1110, 'STILL LIQUID', '#0c2a4a', '#9be7ff', 48); showAt(lq, at(15, 'liquid') - .1); hideAt(lq, S[16] - .1);
  const ht = label(CX, 620, "EARTH'S OWN HEAT", '#3b1a10', '#ffb27a', 48); showAt(ht, at(15, 'heat') - .1); hideAt(ht, at(15, 'liquid') - .2);
  plume.forEach((p, k) => { tl.set(p, { opacity: .55 }, S[16] + k * .15); tl.to(p, { attr: { cy: 1300 }, opacity: 0, duration: 1.6, repeat: 1, ease: 'power1.out' }, S[16] + k * .15); });
  const lf = label(CX, 620, 'LIFE AT THE VENTS', '#3b1a10', '#7dfff0', 48); showAt(lf, at(16, 'vents') - .1); hideAt(lf, S[17] - .1);
  prev = c;
})();

// ---------------------------------------------- beat 17: look up, or call someone?
(function () {
  const g = scene();
  const card = (x, title, col, art) => { const k = el('g', {}, g); el('rect', { x: x - 210, y: 640, width: 420, height: 430, rx: 34, fill: '#140f3c', stroke: col, 'stroke-width': 6 }, k); art(k, x); txt(k, x, 1030, title, 48, '#fff'); return k; };
  const a = card(300, 'LOOK UP', GOLD, (k, x) => { el('circle', { cx: x, cy: 810, r: 90, fill: '#ffd560', opacity: .35, filter: 'url(#glow)' }, k); el('circle', { cx: x, cy: 810, r: 52, fill: '#ffd560' }, k); });
  const b = card(780, 'CALL SOMEONE', ACCENT, (k, x) => { el('rect', { x: x - 55, y: 720, width: 110, height: 190, rx: 20, fill: 'none', stroke: '#fff', 'stroke-width': 8 }, k); el('rect', { x: x - 40, y: 745, width: 80, height: 130, rx: 6, fill: ACCENT, opacity: .6 }, k); });
  const vs = txt(g, CX, 880, 'OR', 56, GOLD);
  whip(prev, g, S[17] - .02, 1);
  pop(a, 300, 850, at(17, 'looking') - .15, 0); pop(b, 780, 850, at(17, 'calling') - .15, 0);
})();
