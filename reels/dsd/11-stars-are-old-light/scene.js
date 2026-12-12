// 11 · Stars are old light. Visual zone y 520-1170, centre (540, 850). Accent: ghost-light mint.
const CX = 540, CY = 850;
const EARTH = ['#2f7dff', '#3fd28f'];
function earth(parent, cx, cy, r, o) { return sphere(parent, cx, cy, r, EARTH, Object.assign({ haloCol: '#3d8bff', haloOp: .45, spots: 4, night: .45 }, o || {})); }
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
// a bright star with diffraction spikes
function bright(parent, cx, cy, r, col) {
  const g = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 6, fill: col || '#bcd4ff', opacity: .25, filter: 'url(#glowBig)' }, g);
  el('circle', { cx, cy, r: r * 2.4, fill: col || '#bcd4ff', opacity: .6, filter: 'url(#glow)' }, g);
  [0, 90, 45, 135].forEach((a, k) => el('rect', { x: cx - (k < 2 ? r * 9 : r * 5), y: cy - (k < 2 ? 2.5 : 1.5), width: (k < 2 ? r * 18 : r * 10), height: k < 2 ? 5 : 3, fill: '#fff', opacity: k < 2 ? .8 : .5, transform: `rotate(${a} ${cx} ${cy})`, filter: 'url(#soft)' }, g));
  el('circle', { cx, cy, r, fill: '#fff' }, g);
  return g;
}
function galaxy(parent, cx, cy, s, tilt) {
  const w = el('g', {}, parent), g = el('g', { transform: `rotate(${tilt || -32} ${cx} ${cy})` }, w);
  el('ellipse', { cx, cy, rx: 420 * s, ry: 140 * s, fill: '#9cb8ff', opacity: .18, filter: 'url(#glowBig)' }, g);
  el('ellipse', { cx, cy, rx: 300 * s, ry: 90 * s, fill: '#c9b8ff', opacity: .22, filter: 'url(#glow)' }, g);
  el('ellipse', { cx, cy, rx: 90 * s, ry: 40 * s, fill: '#ffe7b0', opacity: .85, filter: 'url(#glow)' }, g);
  el('ellipse', { cx, cy, rx: 34 * s, ry: 16 * s, fill: '#fff6dc' }, g);
  for (let k = 0; k < 260; k++) { const arm = k % 2, t = rnd() * 3.4, rr = (50 + t * 105) * s, a = t * 1.1 + arm * Math.PI; el('circle', { cx: (cx + rr * Math.cos(a)).toFixed(1), cy: (cy + rr * .32 * Math.sin(a)).toFixed(1), r: (.8 + rnd() * 2.2).toFixed(1), fill: rnd() < .65 ? '#cfd8ff' : '#ffe2b0', opacity: (.4 + rnd() * .6).toFixed(2) }, g); }
  return w;
}

// ------------------------------------------------ OPENING: a hill under a sky of streaming starlight
function OPENING(g) {
  el('ellipse', { cx: 600, cy: 760, rx: 640, ry: 110, fill: '#c9b8ff', opacity: .16, filter: 'url(#glowBig)', transform: 'rotate(-30 600 760)' }, g);
  for (let k = 0; k < 160; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (520 + rnd() * 520).toFixed(0), r: (.8 + rnd() * 2).toFixed(1), fill: '#fff', opacity: (.35 + rnd() * .6).toFixed(2) }, g);
  const beams = el('g', {}, g);
  [[220, 560], [520, 600], [860, 580], [700, 640]].forEach(([x, y], k) => {
    const id = 'sb' + k + Math.floor(rnd() * 1e6), lg = el('linearGradient', { id, x1: x, y1: y, x2: 540, y2: 1080, gradientUnits: 'userSpaceOnUse' }, beams);
    el('stop', { offset: 0, 'stop-color': ACCENT, 'stop-opacity': .6 }, lg); el('stop', { offset: 1, 'stop-color': ACCENT, 'stop-opacity': 0 }, lg);
    el('path', { d: `M${x - 6},${y} L${x + 6},${y} L${560},1080 L${520},1080 Z`, fill: `url(#${id})` }, beams);
    bright(beams, x, y, k === 2 ? 7 : 4.5, k === 2 ? '#bcd4ff' : '#e6ffe9');
  });
  flare(g, 860, 580, { col: '#d8ecff', w: 480 });
  const hid = 'hl' + Math.floor(rnd() * 1e6), hg = el('linearGradient', { id: hid, x1: 0, y1: 1000, x2: 0, y2: 1190, gradientUnits: 'userSpaceOnUse' }, g);
  el('stop', { offset: 0, 'stop-color': '#05031a', 'stop-opacity': 1 }, hg); el('stop', { offset: 1, 'stop-color': '#05031a', 'stop-opacity': .2 }, hg);
  el('path', { d: 'M-20,1080 Q260,990 540,1040 T1100,1030 L1100,1200 L-20,1200 Z', fill: `url(#${hid})` }, g);
  return beams;
}

// ---------------------------------------------- beats 0-2: old light; light takes years; then vs now
const s0 = scene(true);
let prev = s0;
(function () {
  const beams = OPENING(s0);
  tl.fromTo(beams, { opacity: .75 }, { opacity: 1, duration: .8, yoyo: true, repeat: 3, ease: 'sine.inOut', immediateRender: false }, 0);
  zoom(s0, CX, 900, 0, S[1], 1, 1.08);
  // beat 1: a pulse crossing the gulf
  const g = scene();
  const st = el('g', {}, g); bright(st, 140, 760, 9, '#e6ffe9');
  const e = el('g', {}, g); earth(e, 950, 960, 50);
  const path = el('line', { x1: 160, y1: 770, x2: 920, y2: 945, stroke: ACCENT, 'stroke-width': 3, opacity: .45, 'stroke-dasharray': '6 10' }, g);
  const pul = []; for (let k = 0; k < 3; k++) pul.push(el('circle', { cx: 160, cy: 770, r: 16, fill: ACCENT, filter: 'url(#soft)' }, g));
  lensZoom(s0, g, S[1] - .05, 520, 600);
  pul.forEach((p, k) => tl.to(p, { attr: { cx: 920, cy: 945 }, duration: 1.6, ease: 'none' }, S[1] + k * .55));
  const yr = label(CX, 640, 'YEARS IN TRANSIT', '#0c3a2a', ACCENT, 48); showAt(yr, at(1, 'years') - .1); hideAt(yr, S[2] - .1);
  // beat 2: then vs now
  const v = scene();
  const a = el('g', {}, v); bright(a, 300, 830, 12, '#e6ffe9'); txt(v, 300, 1060, 'WHAT WE SEE', 40, ACCENT);
  const b = el('g', {}, v); bright(b, 780, 830, 12, '#bcd4ff'); txt(v, 780, 1060, 'RIGHT NOW', 40, '#bcd4ff');
  el('line', { x1: CX, y1: 620, x2: CX, y2: 1100, stroke: '#cfd3e6', 'stroke-width': 3, opacity: .35, 'stroke-dasharray': '8 10' }, v);
  const q = txt(v, 780, 700, '?', 90, '#bcd4ff'); gsap.set(b, { opacity: .25 });
  whip(g, v, S[2] - .02, 1);
  tl.to(b, { opacity: .8, duration: .4, yoyo: true, repeat: 1 }, at(2, 'is') - .2);
  prev = v;
})();

// ---------------------------------------------- beats 3-4: Sirius (8.6 years), Polaris (400+ years, a timeline)
(function () {
  const g = scene();
  const s = el('g', {}, g); bright(s, CX, 820, 16, '#bcd4ff');
  for (let k = 0; k < 80; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (520 + rnd() * 640).toFixed(0), r: (.8 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: (.3 + rnd() * .5).toFixed(2) }, g);
  collapse(prev, g, S[3] - .02, CX, 820);
  zoom(s, CX, 820, S[3], D[3], .8, 1.15);
  const c = counter(CX, 1080, at(3, 'eight') - .15, .9, 0, 8.6, { dec: 1, suf: ' years', sub: 'old, Sirius light', size: 104, color: '#bcd4ff' });
  interrupt('freeze', at(3, 'eight') + .5, .65);
  hideAt(c, S[4] - .1);
  // beat 4: Polaris + a timeline back 430 years
  const p = scene();
  const pol = el('g', {}, p); bright(pol, 820, 640, 10, '#fff3d6');
  el('line', { x1: 90, y1: 930, x2: 990, y2: 930, stroke: '#cfd3e6', 'stroke-width': 4 }, p);
  [['1590s', 150], ['1700', 360], ['1800', 570], ['1900', 780], ['NOW', 960]].forEach(([t, x]) => { el('line', { x1: x, y1: 912, x2: x, y2: 948, stroke: '#cfd3e6', 'stroke-width': 4 }, p); txt(p, x, 1000, t, 36, t === 'NOW' ? ACCENT : '#cfd3e6', 700); });
  const ray = el('line', { x1: 150, y1: 870, x2: 960, y2: 870, stroke: '#fff3d6', 'stroke-width': 8, 'stroke-linecap': 'round', filter: 'url(#glowSm)' }, p);
  whip(g, p, S[4] - .02, -1);
  draw(ray, at(4, 'left') - .1, 1.4, 'power1.inOut');
  const c2 = counter(CX, 1100, at(4, 'four') - .15, 1, 0, 430, { pre: '~', suf: ' years', sub: 'Polaris light', size: 100, color: '#fff3d6' });
  hideAt(c2, S[5] - .1);
  prev = p;
})();

// ---------------------------------------------- beats 5-6: Andromeda: 2.5 million years; before modern humans
(function () {
  const g = scene();
  const gal = galaxy(g, CX, 840, 1.15);
  lensZoom(prev, g, S[5] - .05, 820, 640);
  tl.fromTo(gal, { scale: .9, svgOrigin: `${CX} 840` }, { scale: 1.08, svgOrigin: `${CX} 840`, duration: D[5] + D[6] + .3, ease: 'none', immediateRender: false }, S[5]);
  const c = counter(CX, 1100, at(5, 'two') - .15, 1.1, 0, 2.5, { dec: 1, suf: ' million years', sub: 'Andromeda light', size: 92, color: '#ffe2b0' });
  hideAt(c, S[6] - .1);
  // beat 6: timeline: the light leaves; humans appear at the very end
  const t = el('g', {}, g); gsap.set(t, { opacity: 0 });
  el('rect', { x: 80, y: 1050, width: 920, height: 14, rx: 7, fill: '#2a2366' }, t);
  const fill = el('rect', { x: 80, y: 1050, width: 0, height: 14, rx: 7, fill: ACCENT }, t);
  const hum = el('rect', { x: 890, y: 1040, width: 110, height: 34, rx: 8, fill: GOLD }, t);
  txt(t, 160, 1120, 'LIGHT LEAVES', 32, ACCENT); txt(t, 930, 1120, 'HUMANS', 32, GOLD);
  tl.to(gal, { opacity: .35, duration: .3 }, S[6]);
  tl.to(t, { opacity: 1, duration: .2 }, S[6]);
  tl.to(fill, { attr: { width: 810 }, duration: 1.4, ease: 'power1.inOut' }, S[6] + .1);
  interrupt('black', at(6, 'humans') - .42, .42);
  pulse(hum, 945, 1057, at(6, 'humans'), .3);
  const lbl = label(CX, 640, '~300,000 YEARS OF US', '#3b2a10', GOLD, 48); showAt(lbl, at(6, 'humans') - .02); hideAt(lbl, S[7] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 7-9: dead stars? almost certainly not; lifetimes vs light age
(function () {
  const g = scene(); const stars = [];
  for (let k = 0; k < 24; k++) { const s = el('g', {}, g); bright(s, 120 + (k % 6) * 168, 600 + Math.floor(k / 6) * 150, 3 + rnd() * 3, rnd() < .5 ? '#e6ffe9' : '#bcd4ff'); stars.push(s); }
  collapse(prev, g, S[7] - .02, CX, 850);
  stars.forEach((s, k) => { tl.to(s, { opacity: .1, duration: .12, yoyo: true, repeat: 3, ease: 'steps(1)' }, S[7] + .3 + (k % 7) * .12); });
  const no = label(CX, 1110, 'ALMOST CERTAINLY NOT', '#0c3a2a', ACCENT, 52); showAt(no, at(7, 'almost') - .05); hideAt(no, S[8] - .1);
  tl.to(stars, { opacity: 1, duration: .2 }, at(7, 'almost'));
  // beat 8-9: lifetime bar vs light age sliver
  const b = scene();
  el('rect', { x: 80, y: 760, width: 920, height: 90, rx: 45, fill: '#1b1650' }, b);
  const life = el('rect', { x: 80, y: 760, width: 0, height: 90, rx: 45, fill: '#7d4fff' }, b);
  txt(b, CX, 730, "A STAR'S LIFE: BILLIONS OF YEARS", 40, '#cfc6ff');
  const sl = el('rect', { x: 80, y: 880, width: 3, height: 70, fill: ACCENT }, b);
  const zoomBox = el('g', {}, b); gsap.set(zoomBox, { opacity: 0 });
  el('rect', { x: 260, y: 960, width: 560, height: 140, rx: 20, fill: '#0f0b33', stroke: ACCENT, 'stroke-width': 4 }, zoomBox);
  txt(zoomBox, CX, 1048, 'THE LIGHT: A FEW THOUSAND YEARS', 34, ACCENT);
  whip(g, b, S[8] - .02, 1);
  tl.to(life, { attr: { width: 920 }, duration: 1.2, ease: 'power2.out' }, at(8, 'millions') - .2);
  pop(sl, 82, 915, at(9, 'naked') - .1, 0);
  tl.to(zoomBox, { opacity: 1, duration: .2 }, at(9, 'thousand') - .3); pop(zoomBox, CX, 1030, at(9, 'thousand') - .3, .3);
  interrupt('shift', at(9, 'thousand') + .1, 1.1);
  prev = b;
})();

// ---------------------------------------------- beats 10-12: how do we know? parallax: the near star shifts; geometry gives the distance
(function () {
  const g = scene();
  const sun = el('g', {}, g); el('circle', { cx: CX, cy: 1000, r: 70, fill: '#ffb347', opacity: .4, filter: 'url(#glowBig)' }, sun); el('circle', { cx: CX, cy: 1000, r: 36, fill: '#ffd560' }, sun);
  el('ellipse', { cx: CX, cy: 1000, rx: 330, ry: 110, fill: 'none', stroke: '#cfd3e6', 'stroke-width': 3, opacity: .5, 'stroke-dasharray': '8 10' }, g);
  const e = el('g', {}, g); earth(e, 0, 0, 24);
  const bg = el('g', {}, g); for (let k = 0; k < 30; k++) el('circle', { cx: 80 + rnd() * 920, cy: 540 + rnd() * 100, r: 2 + rnd() * 1.5, fill: '#cfd3e6', opacity: .7 }, bg);
  const near = el('g', {}, g); bright(near, CX, 700, 7, '#e6ffe9');
  const o = { a: Math.PI }; const f = () => { const x = CX + 330 * Math.cos(o.a), y = 1000 + 110 * Math.sin(o.a); e.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)})`); gsap.set(near, { x: -(x - CX) * .28 }); }; f();
  lensZoom(prev, g, S[10] - .05, CX, 900);
  tl.to(o, { a: Math.PI * 2, duration: D[10] + D[11], ease: 'sine.inOut', onUpdate: f }, S[10] + .2);
  const sh = label(CX, 600, 'THE SHIFT', '#0c3a2a', ACCENT, 48); showAt(sh, at(11, 'shift') - .1); hideAt(sh, S[12] - .1);
  // beat 12: the triangle
  const tri = el('path', { d: `M${CX - 330},1000 L${CX},700 L${CX + 330},1000`, fill: 'none', stroke: GOLD, 'stroke-width': 5 }, g);
  const base = el('line', { x1: CX - 330, y1: 1000, x2: CX + 330, y2: 1000, stroke: GOLD, 'stroke-width': 5, 'stroke-dasharray': '10 8' }, g);
  gsap.set([tri, base], { opacity: 0 });
  tl.set([tri, base], { opacity: 1 }, S[12]); draw(tri, S[12], .9); draw(base, S[12] + .3, .6);
  const ds = label(CX + 190, 820, 'DISTANCE', '#3b2a10', GOLD, 48); showAt(ds, at(12, 'distance') - .1); hideAt(ds, S[13] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 13: Gaia: over a billion stars
(function () {
  const g = scene();
  const map = el('g', {}, g); const pts = [];
  for (let k = 0; k < 420; k++) { const x = 80 + rnd() * 920, band = Math.exp(-(((x - 540) / 520) ** 2)), y = 850 + (rnd() - .5) * (80 + 380 * (1 - band)) * (rnd() < .6 ? .4 : 1); pts.push(el('circle', { cx: x.toFixed(0), cy: y.toFixed(0), r: (.8 + rnd() * 1.8).toFixed(1), fill: rnd() < .75 ? '#e6ffe9' : '#ffe2b0', opacity: 0 }, map)); }
  el('ellipse', { cx: CX, cy: 850, rx: 520, ry: 70, fill: '#c9b8ff', opacity: .14, filter: 'url(#glowBig)' }, g);
  const sc = el('g', {}, g); el('rect', { x: -40, y: -20, width: 80, height: 40, rx: 8, fill: '#e2e4f0' }, sc); el('ellipse', { cx: 0, cy: 28, rx: 90, ry: 16, fill: '#2a4fae', stroke: '#ffd27a', 'stroke-width': 2 }, sc);
  gsap.set(sc, { x: 180, y: 620 });
  collapse(prev, g, S[13] - .02, CX, 850);
  tl.to(sc, { x: 900, y: 600, duration: D[13] + .3, ease: 'none' }, S[13]);
  pts.forEach((p, k) => tl.set(p, { opacity: .9 }, S[13] + .1 + (k / pts.length) * (D[13] - .2)));
  const c = counter(CX, 1100, at(13, 'billion') - .2, 1, 0, 1.46, { dec: 2, suf: ' billion', sub: 'stars measured by Gaia', size: 100, color: ACCENT });
  interrupt('freeze', at(13, 'billion') + .5, .6);
  hideAt(c, S[14] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 14: one light-year by car: ~11 million years
(function () {
  const g = scene();
  const road = el('path', { d: 'M200,1190 L520,640 L560,640 L880,1190 Z', fill: '#1b1650', opacity: .85 }, g);
  const lines = el('g', {}, g); for (let k = 0; k < 10; k++) el('rect', { x: 536, y: 660 + k * 56, width: 8, height: 28, fill: GOLD, opacity: .8 }, lines);
  const car = el('g', {}, g); el('rect', { x: 470, y: 1060, width: 140, height: 60, rx: 18, fill: '#ff5d73' }, car); el('rect', { x: 490, y: 1030, width: 100, height: 40, rx: 12, fill: '#ff8fa0' }, car);
  el('ellipse', { cx: 490, cy: 1090, rx: 12, ry: 8, fill: '#fff6c9' }, car); el('ellipse', { cx: 590, cy: 1090, rx: 12, ry: 8, fill: '#fff6c9' }, car);
  const hb = el('path', { d: 'M490,1080 L440,660 L640,660 L590,1080 Z', fill: '#fff6c9', opacity: .08 }, car);
  lensZoom(prev, g, S[14] - .05, CX, 850);
  tl.fromTo(lines, { y: 0 }, { y: 56, duration: .3, repeat: Math.floor((D[14] + .4) / .3), ease: 'none', immediateRender: false }, S[14]);
  tl.to(car, { y: -12, duration: .2, yoyo: true, repeat: 9, ease: 'sine.inOut' }, S[14]);
  const kmh = label(CX, 620, 'AT 100 km/h', '#3b1020', '#ff8fa0', 48); showAt(kmh, at(14, 'highway') - .1); hideAt(kmh, S[15] - .1);
  const c = counter(CX, 880, at(14, 'eleven') - .2, 1.1, 0, 10.8, { dec: 1, suf: ' million yrs', sub: 'to drive one light-year', size: 92, color: GOLD });
  hideAt(c, S[15] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 15: your oldest light? three picks on the sky
(function () {
  const g = scene();
  for (let k = 0; k < 140; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (520 + rnd() * 640).toFixed(0), r: (.8 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: (.3 + rnd() * .5).toFixed(2) }, g);
  const a = el('g', {}, g); bright(a, 250, 980, 9, '#bcd4ff');
  const b = el('g', {}, g); bright(b, 560, 640, 7, '#fff3d6');
  const c = el('g', {}, g); galaxy(c, 840, 900, .38, -30);
  whip(prev, g, S[15] - .02, -1);
  const l1 = label(250, 1100, 'SIRIUS · 8.6', '#1b1650', '#bcd4ff', 44), l2 = label(560, 760, 'POLARIS · ~430', '#1b1650', '#fff3d6', 44), l3 = label(840, 1040, 'ANDROMEDA · 2.5M', '#1b1650', '#ffe2b0', 44);
  showAt(l1, S[15] + .3); showAt(l2, S[15] + .7); showAt(l3, S[15] + 1.1);
  pulse(c, 840, 900, at(15, 'eyes'), .15);
})();
