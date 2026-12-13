// 07 · If the Moon disappeared. Visual zone y 520-1170, centre (540, 850). Accent: icy moonlight cyan.
const CX = 540, CY = 850;
const MOON = ['#cfd2dc', '#9ea3b5', '#e8eaf2'];
const EARTH = ['#2f7dff', '#3fd28f'];
const SEA = '#3fa8e0';
function moon(parent, cx, cy, r, o) {
  const g = sphere(parent, cx, cy, r, MOON, Object.assign({ haloCol: '#dfe8ff', haloOp: .45, spots: 0, night: .55 }, o || {}));
  for (let k = 0; k < 7; k++) el('circle', { cx: cx + (rnd() - .5) * r * 1.2, cy: cy + (rnd() - .5) * r * 1.2, r: r * (.06 + rnd() * .1), fill: '#8b90a3', opacity: .5 }, g);
  return g;
}
function earth(parent, cx, cy, r) { return sphere(parent, cx, cy, r, EARTH, { haloCol: '#3d8bff', haloOp: .45, spots: 4, night: .5 }); }
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function ocean(parent, y0) {
  const g = el('g', {}, parent), id = 'oc' + Math.floor(rnd() * 1e6);
  const lg = el('linearGradient', { id, x1: 0, y1: y0, x2: 0, y2: 1180, gradientUnits: 'userSpaceOnUse' }, g);
  el('stop', { offset: 0, 'stop-color': '#7fd8ff', 'stop-opacity': .5 }, lg); el('stop', { offset: .4, 'stop-color': '#1d5fb0', 'stop-opacity': .3 }, lg); el('stop', { offset: 1, 'stop-color': '#0a0730', 'stop-opacity': 0 }, lg);
  el('rect', { x: -60, y: y0, width: 1200, height: 1180 - y0, fill: `url(#${id})` }, g);
  el('rect', { x: -60, y: y0 - 3, width: 1200, height: 6, fill: '#dff4ff', opacity: .8, filter: 'url(#glowSm)' }, g);
  const waves = el('g', {}, g);
  for (let k = 0; k < 6; k++) { const y = y0 + 18 + k * 26; el('path', { d: `M-80,${y} q45,-10 90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0 t90,0`, fill: 'none', stroke: '#dff4ff', 'stroke-width': 3 - k * .4, opacity: .4 - k * .06 }, waves); }
  tl.fromTo(waves, { x: 0 }, { x: -90, duration: 3, repeat: Math.floor(LOOP / 3) - 1, ease: 'none', immediateRender: true }, 0);
  // moonlight path on the water
  el('ellipse', { cx: CX, cy: y0 + 70, rx: 70, ry: 90, fill: '#e6f4ff', opacity: .18, filter: 'url(#glow)' }, g);
  return g;
}

// ------------------------------------------------ OPENING: the Moon over a night ocean, already crumbling into dust at one edge
let DUST = null;
function OPENING(g) {
  rays(g, CX, 760, { col: '#dff0ff', n: 12, len: 1000, op: .24 });
  flare(g, 860, 580, { col: '#d8ecff', w: 520 });
  ocean(g, 1000);
  const m = el('g', {}, g); moon(m, CX, 760, 210);
  const d = el('g', {}, g);
  for (let k = 0; k < 70; k++) { const a = -.9 + rnd() * 1.6, rr = 200 + rnd() * 60; el('circle', { cx: (CX + rr * Math.cos(a)).toFixed(1), cy: (760 + rr * Math.sin(a)).toFixed(1), r: (2 + rnd() * 5).toFixed(1), fill: rnd() < .6 ? '#e8eaf2' : '#9be7ff', opacity: (.5 + rnd() * .5).toFixed(2) }, d); }
  return [m, d];
}

// ---------------------------------------------- beats 0-1: the Moon dissolves ("imagine it")
const s0 = scene(true);
let prev = s0;
(function () {
  const [m, d] = OPENING(s0);
  zoom(s0, CX, 800, 0, S[2], 1, 1.1);
  tl.to(d, { x: 70, y: -40, duration: S[2], ease: 'power1.in' }, 0);
  // the whole Moon breaks into particles on "imagine"
  const burst = el('g', {}, s0), parts = [];
  for (let k = 0; k < 140; k++) { const a = rnd() * 6.283, rr = Math.sqrt(rnd()) * 200; parts.push([el('circle', { cx: (CX + rr * Math.cos(a)).toFixed(1), cy: (760 + rr * Math.sin(a)).toFixed(1), r: (2.5 + rnd() * 5).toFixed(1), fill: rnd() < .7 ? '#e8eaf2' : '#9be7ff', opacity: 0 }, burst), a]); }
  const t0 = at(1, 'imagine') - .1;
  tl.to(m, { opacity: 0, duration: .6, ease: 'power2.in' }, t0);
  parts.forEach(([p, a]) => { tl.set(p, { opacity: .9 }, t0 + .2); tl.to(p, { x: Math.cos(a) * (180 + rnd() * 260) + 120, y: Math.sin(a) * (180 + rnd() * 260) - 80, opacity: 0, duration: 1.3, ease: 'power2.out' }, t0 + .2); });
})();

// ---------------------------------------------- beats 2-4: tides. Earth from above, the ocean bulge follows the Moon; the Sun's smaller pull; no Moon: tides shrink
(function () {
  const g = scene();
  const sunG = el('g', {}, g); gsap.set(sunG, { opacity: 0 });
  rays(sunG, -40, 860, { col: '#ffcf70', n: 9, len: 700, op: .25, from: -60, spread: 120, spin: 6 });
  el('circle', { cx: -40, cy: 860, r: 200, fill: '#ffb347', opacity: .4, filter: 'url(#glowBig)' }, sunG); el('circle', { cx: -40, cy: 860, r: 120, fill: '#ffd560' }, sunG);
  el('ellipse', { cx: CX, cy: 860, rx: 410, ry: 250, fill: 'none', stroke: '#cfd6ff', 'stroke-width': 3, opacity: .35, 'stroke-dasharray': '8 10' }, g);
  const bulge = el('ellipse', { cx: CX, cy: 860, rx: 225, ry: 160, fill: SEA, opacity: .55, filter: 'url(#soft)' }, g);
  earth(g, CX, 860, 150);
  const mh = el('g', {}, g); moon(mh, 0, 0, 44);
  const st = { a: 2.6 };
  const place = () => { const x = CX + 410 * Math.cos(st.a), y = 860 + 250 * Math.sin(st.a); mh.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)})`);
    gsap.set(bulge, { rotation: Math.atan2(250 * Math.sin(st.a), 410 * Math.cos(st.a)) * 180 / Math.PI, svgOrigin: `${CX} 860` }); };
  place();
  collapse(prev, g, S[2] - .02, CX, 820);
  tl.to(st, { a: Math.PI * 2, duration: S[3] - S[2] + .2, ease: 'power1.inOut', onUpdate: place }, S[2]);
  const pull = label(CX + 250, 620, 'MOON PULLS THE SEA', '#1b2a66', '#9be7ff', 40); showAt(pull, at(2, 'tides') - .3); hideAt(pull, S[3] - .1);
  // beat 3: the Sun's tide, less than half
  tl.to(sunG, { opacity: 1, duration: .4 }, S[3]);
  const bar = (y, col, name) => { const b = el('g', {}, g); el('rect', { x: 140, y, width: 800, height: 46, rx: 23, fill: '#1b1650', opacity: .8 }, b); const f = el('rect', { x: 140, y, width: 0, height: 46, rx: 23, fill: col }, b); txt(b, 210, y + 35, name, 30, INK); gsap.set(b, { opacity: 0 }); return [b, f]; };
  const [bm, fm] = bar(560, '#dfe8ff', 'MOON'), [bs, fs] = bar(625, '#ffc93b', 'SUN');
  tl.to([bm, bs], { opacity: 1, duration: .2 }, S[3] + .1);
  tl.to(fm, { attr: { width: 800 }, duration: .7, ease: 'power2.out' }, S[3] + .2);
  tl.to(fs, { attr: { width: 368 }, duration: .8, ease: 'power2.out' }, at(3, 'half') - .3);
  const pct = counter(820, 648, at(3, 'half') - .3, .8, 0, 46, { suf: '%', size: 64, color: GOLD });
  hideAt(pct, S[4] - .1); tl.to([bm, bs], { opacity: 0, duration: .2 }, S[4] - .1);
  // beat 4: the Moon is gone; the bulge relaxes toward the Sun and shrinks
  tl.to(mh, { opacity: 0, scale: 1.6, duration: .35 }, S[4]);
  tl.to(bulge, { attr: { rx: 172, ry: 158 }, duration: 1.2, ease: 'power2.inOut' }, at(4, 'shrink') - .4);
  const gauge = el('g', {}, g); el('rect', { x: 950, y: 680, width: 60, height: 360, rx: 14, fill: '#1b1650', stroke: '#9be7ff', 'stroke-width': 3 }, gauge);
  const lvl = el('rect', { x: 956, y: 760, width: 48, height: 274, rx: 10, fill: SEA }, gauge); gsap.set(gauge, { opacity: 0 });
  tl.to(gauge, { opacity: 1, duration: .2 }, S[4]); tl.to(lvl, { attr: { y: 920, height: 114 }, duration: 1.2, ease: 'power2.inOut' }, at(4, 'shrink') - .4);
  const tide = label(980, 620, 'TIDE', '#1b2a66', '#9be7ff', 40); showAt(tide, S[4] + .05); hideAt(tide, S[5] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 5-6: nights go dark (black beat), every night a new moon
(function () {
  const g = scene();
  el('ellipse', { cx: 600, cy: 760, rx: 620, ry: 90, fill: '#c9b8ff', opacity: .14, filter: 'url(#glowBig)', transform: 'rotate(-28 600 760)' }, g);   // Milky Way band
  for (let k = 0; k < 120; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: (540 + rnd() * 460).toFixed(0), r: (.8 + rnd() * 1.8).toFixed(1), fill: '#fff', opacity: (.4 + rnd() * .5).toFixed(2) }, g);
  const hid = 'hl' + Math.floor(rnd() * 1e6), hg = el('linearGradient', { id: hid, x1: 0, y1: 960, x2: 0, y2: 1180, gradientUnits: 'userSpaceOnUse' }, g);
  el('stop', { offset: 0, 'stop-color': '#05031a', 'stop-opacity': 1 }, hg); el('stop', { offset: 1, 'stop-color': '#05031a', 'stop-opacity': 0 }, hg);
  el('path', { d: 'M-20,1010 Q160,930 330,990 T700,960 T1100,990 L1100,1180 L-20,1180 Z', fill: `url(#${hid})` }, g);
  [[160, 990], [210, 975], [820, 965]].forEach(([x, y]) => { el('path', { d: `M${x},${y} l-26,0 l26,-70 l26,70 Z`, fill: '#05031a' }, g); el('path', { d: `M${x},${y - 40} l-20,0 l20,-56 l20,56 Z`, fill: '#05031a' }, g); });
  interrupt('black', at(5, 'dark') - .42, .42);
  cut(g, at(5, 'dark') - .02, .01);
  tl.to(prev, { opacity: 0, duration: .01 }, at(5, 'dark') - .42);
  zoom(g, CX, 850, S[5], D[5] + .3, 1.04, 1.1);
  // beat 6: phases strip, each fading to a new moon
  const ph = scene(); const mk = [];
  for (let k = 0; k < 5; k++) {
    const x = 140 + k * 200, h = el('g', {}, ph); moon(h, x, 850, 74, { halo: true, night: [.05, .3, .55, .75, .9][k] });
    mk.push([h, x]);
  }
  whip(g, ph, S[6] - .02, 1);
  mk.forEach(([h, x], k) => tl.to(h, { opacity: .07, duration: .35 }, S[6] + .4 + k * .25));
  const nm = label(CX, 1030, 'ALL NEW MOON', '#1b1650', '#9be7ff', 44); showAt(nm, at(6, 'new') - .1); hideAt(nm, S[7] - .1);
  prev = ph;
})();

// ---------------------------------------------- beat 7: corals spawn by the full moon; the moon fades, the spawn hangs
(function () {
  const g = scene();
  const wid = 'uw' + Math.floor(rnd() * 1e6), wg = el('linearGradient', { id: wid, x1: 0, y1: 540, x2: 0, y2: 1180, gradientUnits: 'userSpaceOnUse' }, g);
  el('stop', { offset: 0, 'stop-color': '#1d7fb0', 'stop-opacity': .45 }, wg); el('stop', { offset: 1, 'stop-color': '#0a0730', 'stop-opacity': 0 }, wg);
  el('rect', { x: 0, y: 540, width: 1080, height: 640, fill: `url(#${wid})` }, g);
  const fm = el('g', {}, g); el('circle', { cx: CX, cy: 560, r: 60, fill: '#eaf4ff', opacity: .9, filter: 'url(#soft)' }, fm); rays(fm, CX, 560, { col: '#dff4ff', n: 10, len: 640, op: .22, from: 40, spread: 100, spin: 4 });
  const cols = ['#ff7a9a', '#ffb347', '#c77dff', '#ff8fb8'];
  for (let k = 0; k < 7; k++) { const x = 90 + k * 150, hgt = 120 + rnd() * 90, c = cols[k % 4];
    el('path', { d: `M${x},1120 C${x - 10},${1120 - hgt * .5} ${x - 40},${1120 - hgt * .7} ${x - 30},${1120 - hgt} M${x},1090 C${x + 20},${1060 - hgt * .4} ${x + 40},${1060 - hgt * .6} ${x + 34},${1080 - hgt}`, fill: 'none', stroke: c, 'stroke-width': 16, 'stroke-linecap': 'round', opacity: .85 }, g); }
  const spawn = [];
  for (let k = 0; k < 60; k++) spawn.push(el('circle', { cx: (80 + rnd() * 920).toFixed(0), cy: (980 + rnd() * 120).toFixed(0), r: (3 + rnd() * 4).toFixed(1), fill: rnd() < .5 ? '#ffd6e4' : '#fff1c9', opacity: 0 }, g));
  lensZoom(prev, g, S[7] - .05, CX, 850);
  spawn.forEach((p, k) => { tl.to(p, { opacity: .95, duration: .2 }, S[7] + .2 + k * .02); tl.to(p, { y: -(200 + rnd() * 220), duration: 2.6, ease: 'sine.out' }, S[7] + .2 + k * .02); });
  tl.to(fm, { opacity: 0, duration: .8 }, at(7, 'lose') - .2);
  tl.to(spawn, { opacity: .2, duration: .8 }, at(7, 'lose'));
  const cal = label(CX, 700, '? CALENDAR LOST', '#3b1650', '#ffd6e4', 40); showAt(cal, at(7, 'calendar') - .1); hideAt(cal, S[8] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 8-12: Earth's tilt 23.5°, the Moon steadies it, ~2° wobble, without it: drift; old vs new models
(function () {
  const g = scene();
  const sunRays = rays(g, -200, 860, { col: '#ffcf70', n: 8, len: 1100, op: .18, from: -25, spread: 50, spin: 3 });
  el('line', { x1: CX, y1: 560, x2: CX, y2: 1160, stroke: '#cfd6ff', 'stroke-width': 3, 'stroke-dasharray': '10 10', opacity: .5 }, g);
  const tilt = el('g', {}, g);
  const ringBack = el('ellipse', { cx: CX, cy: 860, rx: 360, ry: 90, fill: 'none', stroke: '#dfe8ff', 'stroke-width': 4, opacity: 0 }, tilt);
  earth(tilt, CX, 860, 170);
  el('line', { x1: CX, y1: 620, x2: CX, y2: 1100, stroke: GOLD, 'stroke-width': 8, 'stroke-linecap': 'round' }, tilt);
  const mDot = el('g', {}, tilt); moon(mDot, 0, 0, 26, { halo: false }); gsap.set(mDot, { opacity: 0 });
  gsap.set(tilt, { rotation: 0, svgOrigin: `${CX} 860` });
  const arcR = 300, A = (deg) => `${(CX + arcR * Math.sin(deg * Math.PI / 180)).toFixed(1)},${(860 - arcR * Math.cos(deg * Math.PI / 180)).toFixed(1)}`;
  const arc = el('path', { d: `M${A(0)} A${arcR},${arcR} 0 0 1 ${A(23.5)}`, fill: 'none', stroke: ACCENT, 'stroke-width': 8 }, g);
  collapse(prev, g, S[8] - .02, CX, 860);
  tl.to(tilt, { rotation: 23.5, svgOrigin: `${CX} 860`, duration: 1, ease: 'back.out(1.4)' }, at(8, 'tilt') - .1);
  draw(arc, at(8, 'tilt'), .9);
  const deg = counter(CX + 250, 600, at(8, 'twenty') - .1, 1, 0, 23.5, { dec: 1, suf: '°', size: 100, color: ACCENT });
  hideAt(deg, S[9] - .1);
  // beat 9: seasons + the Moon's orbit ring steadying it like a gyroscope
  const sea = label(170, 640, 'SEASONS', '#3b2a10', GOLD, 40); showAt(sea, at(9, 'seasons') - .1); hideAt(sea, S[10] - .1);
  tl.to(ringBack, { opacity: .55, duration: .3 }, at(9, 'moon') - .2); tl.to(mDot, { opacity: 1, duration: .2 }, at(9, 'moon') - .2);
  const mo = { a: 0 }; const fmo = () => mDot.setAttribute('transform', `translate(${(CX + 360 * Math.cos(mo.a)).toFixed(1)} ${(860 + 90 * Math.sin(mo.a)).toFixed(1)})`); fmo();
  tl.to(mo, { a: Math.PI * 4, duration: S[11] - S[9], ease: 'none', onUpdate: fmo }, S[9]);
  const st = label(CX, 1110, 'MOON = STABILISER', '#1b2a66', '#9be7ff', 40); showAt(st, at(9, 'steadies') - .1); hideAt(st, S[10] - .1);
  // beat 10: the gentle wobble (~2°), freeze on it
  const wedge = el('path', { d: `M${CX},860 L${A(22.3)} A${arcR},${arcR} 0 0 1 ${A(24.5)} Z`, fill: GOLD, opacity: 0 }, g);
  tl.to(wedge, { opacity: .55, duration: .3 }, S[10]);
  for (let k = 0; k < 4; k++) tl.to(tilt, { rotation: k % 2 ? 22.4 : 24.4, svgOrigin: `${CX} 860`, duration: .7, ease: 'sine.inOut' }, S[10] + .1 + k * .7);
  interrupt('freeze', at(10, 'wobbles') + .05, .65);
  const w2 = label(CX + 250, 600, '~2°', GOLD, INK, 56); showAt(w2, at(10, 'couple') - .1); hideAt(w2, S[11] - .1);
  // beat 11: the Moon vanishes; the axis swings wider (red wedge grows)
  tl.to([ringBack, mDot], { opacity: 0, duration: .3 }, S[11]);
  const wide = el('path', { d: `M${CX},860 L${A(8)} A${arcR},${arcR} 0 0 1 ${A(40)} Z`, fill: '#ff5d73', opacity: 0 }, g);
  tl.to(wedge, { opacity: 0, duration: .3 }, S[11]); tl.to(wide, { opacity: .4, duration: .6 }, at(11, 'drift') - .2);
  for (let k = 0; k < 3; k++) tl.to(tilt, { rotation: k % 2 ? 38 : 10, svgOrigin: `${CX} 860`, duration: .85, ease: 'sine.inOut' }, S[11] + .2 + k * .85);
  // beat 12: black beat, then old vs new models
  interrupt('black', at(12, 'newer') - .42, .42);
  tl.to(g, { opacity: .25, duration: .2 }, S[12] + .1);
  const card = (x, title, big, col, sub) => { const d = ov('pill', `<div style="display:block;text-align:center"><div style="font-size:30px;opacity:.85">${title}</div><div style="font-size:84px;line-height:1.05;color:${col}">${big}</div><div style="font-size:26px;opacity:.8">${sub}</div></div>`, `background:#140f3c;border:4px solid ${col};border-radius:34px;padding:30px 34px;width:420px;justify-content:center;white-space:normal`); return place(d, x, 850); };
  const c1 = card(290, 'OLDER MODELS', 'WILD', '#ff5d73', 'up to ~85° swings'), c2 = card(790, 'NEWER MODELS', '10–20°', ACCENT, 'over billions of years');
  showAt(c1, at(12, 'older') - .1); showAt(c2, at(12, 'newer') - .02);
  tl.to(c1, { opacity: .45, duration: .3 }, at(12, 'newer'));
  hideAt(c1, S[13] - .12); hideAt(c2, S[13] - .12);
  prev = g;
})();

// ---------------------------------------------- beats 13-14: dive to the Moon's surface; the mirror
(function () {
  const g = scene();
  const sid = 'ms' + Math.floor(rnd() * 1e6), sg = el('radialGradient', { id: sid, cx: .5, cy: .2, r: .7 }, g);
  el('stop', { offset: 0, 'stop-color': '#c9ccd8', 'stop-opacity': .95 }, sg); el('stop', { offset: .55, 'stop-color': '#6f7488', 'stop-opacity': .6 }, sg); el('stop', { offset: 1, 'stop-color': '#0a0730', 'stop-opacity': 0 }, sg);
  el('ellipse', { cx: CX, cy: 1240, rx: 1000, ry: 600, fill: `url(#${sid})` }, g);
  for (let k = 0; k < 16; k++) { const x = rnd() * 1080, y = 700 + rnd() * 380, r = 14 + rnd() * 50; el('ellipse', { cx: x, cy: y, rx: r, ry: r * .35, fill: '#4f5468', opacity: .55 }, g); el('ellipse', { cx: x, cy: y - r * .08, rx: r * .8, ry: r * .22, fill: '#e3e6ef', opacity: .25 }, g); }
  const earthUp = el('g', {}, g); earth(earthUp, 860, 610, 54);
  lensZoom(prev, g, S[13] - .05, CX, 860);
  zoom(g, CX, 950, S[13], D[13] + D[14], 1, 1.12);
  const pan = el('g', {}, g); gsap.set(pan, { opacity: 0 });
  el('path', { d: 'M370,980 L700,980 L760,1060 L430,1060 Z', fill: '#2b2f45', stroke: '#c8ccda', 'stroke-width': 4 }, pan);
  for (let i = 0; i < 4; i++) for (let j = 0; j < 9; j++) { const x = 395 + j * 34 + i * 15, y = 990 + i * 18; el('rect', { x, y, width: 26, height: 14, fill: '#8fb7ff', opacity: .7 }, pan); }
  const glint = el('circle', { cx: 600, cy: 1010, r: 30, fill: '#fff', opacity: 0, filter: 'url(#glowSm)' }, pan);
  tl.to(pan, { opacity: 1, duration: .25 }, at(14, 'mirrors') - .2); pop(pan, 560, 1020, at(14, 'mirrors') - .2, .5);
  tl.to(glint, { opacity: 1, duration: .1, yoyo: true, repeat: 3 }, at(14, 'mirrors') + .3);
  const lab = label(560, 1140, 'LASER MIRROR · APOLLO', '#1b1650', '#dfe8ff', 40); showAt(lab, at(14, 'mirrors')); hideAt(lab, S[15] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 15: a laser bounces Earth → Moon → Earth; the Moon edges away 3.8 cm a year
(function () {
  const g = scene();
  earth(g, 190, 1050, 80);
  const mh = el('g', {}, g); moon(mh, 880, 640, 40);
  const beam = el('line', { x1: 240, y1: 1000, x2: 850, y2: 665, stroke: '#7dff9a', 'stroke-width': 6, 'stroke-linecap': 'round', filter: 'url(#glowSm)' }, g);
  el('line', { x1: 240, y1: 1000, x2: 850, y2: 665, stroke: '#eaffef', 'stroke-width': 2 }, g);
  const pulse = el('circle', { cx: 240, cy: 1000, r: 14, fill: '#eaffef', filter: 'url(#glowSm)' }, g);
  whip(prev, g, S[15] - .02, 1);
  draw(beam, S[15] + .05, .5, 'power1.in');
  for (let k = 0; k < 3; k++) { tl.to(pulse, { attr: { cx: 850, cy: 665 }, duration: .55, ease: 'none' }, S[15] + .1 + k * 1.1); tl.to(pulse, { attr: { cx: 240, cy: 1000 }, duration: .55, ease: 'none' }, S[15] + .65 + k * 1.1); }
  tl.to(mh, { x: 40, y: -22, duration: D[15], ease: 'none' }, S[15]);
  interrupt('shift', at(15, 'centimeters') - .1, 1.1);
  const c = counter(560, 1100, at(15, 'four') - .2, 1, 0, 3.8, { dec: 1, suf: ' cm', sub: 'farther every year', size: 100, color: '#7dff9a' });
  hideAt(c, S[16] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 16-17: true scale. Basketball Earth; pan 7 m to the tennis-ball Moon
(function () {
  const g = scene();
  const world = el('g', {}, g);
  const PX = 3600 / 7.2;   // pixels per metre: 30 Earth diameters (120 px each) = 7.2 m
  const eh = el('g', {}, world); earth(eh, 200, 850, 60);
  el('path', { d: 'M140,850 Q200,820 260,850 M200,790 Q170,850 200,910', fill: 'none', stroke: '#1b1650', 'stroke-width': 3, opacity: .5 }, eh);
  el('line', { x1: 260, y1: 960, x2: 200 + 3600, y2: 960, stroke: '#ffe2a6', 'stroke-width': 5, opacity: .7 }, world);
  for (let m = 0; m <= 7; m++) { const x = 200 + m * PX; el('line', { x1: x, y1: 940, x2: x, y2: 985, stroke: '#ffe2a6', 'stroke-width': 5 }, world); txt(world, x, 1035, m + ' m', 38, '#ffe2a6', 700); }
  const mo = el('g', {}, world); moon(mo, 200 + 3600, 850, 16.4, { halo: true });
  el('path', { d: `M${3800 - 14},${842} Q3800,856 ${3800 + 14},${842}`, fill: 'none', stroke: '#e9ffb0', 'stroke-width': 2.5 }, mo);
  collapse(prev, g, S[16] - .02, CX, 850);
  tl.fromTo(eh, { scale: 3.4, x: 340, svgOrigin: '200 850' }, { scale: 1, x: 0, svgOrigin: '200 850', duration: 1.1, ease: 'power3.inOut', immediateRender: false }, at(16, 'basketball') - .3);
  gsap.set(eh, { scale: 3.4, x: 340, svgOrigin: '200 850' });
  const bb = label(200, 700, 'BASKETBALL · 24 cm', '#3b2a10', GOLD, 40); showAt(bb, at(16, 'basketball')); hideAt(bb, S[17] + .3);
  // beat 17: pan the whole tape at true scale
  const panT = S[17] + .1, panD = D[17] - .2;
  tl.to(world, { x: -(3800 - 640), duration: panD, ease: 'power1.inOut' }, panT);
  const m = counter(CX, 640, panT, panD, 0, 7.2, { dec: 1, suf: ' m', sub: 'Earth to Moon, at this scale', size: 100, max: panD, ease: 'power1.inOut' });
  const tb = label(640, 760, 'TENNIS BALL', '#2a3a10', '#e9ffb0', 40); showAt(tb, at(17, 'tennis') + .4); hideAt(tb, S[18] - .1);
  hideAt(m, S[18] - .1);
  prev = g;
})();

// ---------------------------------------------- beat 18: which would you miss most?
(function () {
  const g = scene();
  const card = (x, title, col, art) => { const k = el('g', {}, g); el('rect', { x: x - 155, y: 640, width: 310, height: 420, rx: 30, fill: '#140f3c', stroke: col, 'stroke-width': 6 }, k); art(k, x); txt(k, x, 1020, title, title.length > 7 ? 40 : 46, '#fff'); return k; };
  const a = card(195, 'TIDES', SEA, (k, x) => { for (let i = 0; i < 3; i++) el('path', { d: `M${x - 100},${800 + i * 50} q25,-24 50,0 t50,0 t50,0 t50,0`, fill: 'none', stroke: SEA, 'stroke-width': 10, 'stroke-linecap': 'round' }, k); });
  const b = card(540, 'MOONLIGHT', '#dfe8ff', (k, x) => { moon(k, x, 820, 80); });
  const c = card(885, 'SEASONS', GOLD, (k, x) => { const t = el('g', { transform: `rotate(23.5 ${x} 820)` }, k); earth(t, x, 820, 72); el('line', { x1: x, y1: 720, x2: x, y2: 920, stroke: GOLD, 'stroke-width': 6 }, t); });
  whip(prev, g, S[18] - .02, -1);
  pop(a, 195, 850, at(18, 'tides') - .15, 0); pop(b, 540, 850, at(18, 'moonlight') - .15, 0); pop(c, 885, 850, at(18, 'seasons') - .15, 0);
})();
