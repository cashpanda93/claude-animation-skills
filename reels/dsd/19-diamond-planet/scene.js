// 19 · 55 Cancri e: the 'diamond planet', model vs measurement. Visual zone y 520-1170, centre (540, 850). Accent: diamond cyan.
const CX = 540, CY = 850;
const LAVA = '#ff7a2a', ROCK = '#3a2a2a', CARB = '#4a4a5a';
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function field(parent, n, op, y0, h) { for (let k = 0; k < n; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: ((y0 || 480) + rnd() * (h || 720)).toFixed(0), r: (.7 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: ((op || .6) * (.4 + rnd() * .6)).toFixed(2) }, parent); }
// a cut gem centred at (cx, cy), width 2s; returns a plain wrapper
function gem(parent, cx, cy, s, col) {
  const w = el('g', {}, parent);
  el('ellipse', { cx, cy, rx: s * 1.3, ry: s * 1.1, fill: col, opacity: .3, filter: 'url(#glowBig)' }, w);
  const top = cy - s * .45, mid = cy - s * .1, bot = cy + s * .95;
  el('path', { d: `M${cx - s * .55},${top} L${cx + s * .55},${top} L${cx + s},${mid} L${cx},${bot} L${cx - s},${mid} Z`, fill: col, opacity: .85 }, w);
  el('path', { d: `M${cx - s * .55},${top} L${cx + s * .55},${top} L${cx + s},${mid} L${cx - s},${mid} Z`, fill: '#ffffff', opacity: .35 }, w);
  [[-s * .3, mid, 0, bot], [s * .3, mid, 0, bot], [-s * .55, top, -s * .3, mid], [s * .55, top, s * .3, mid], [0, top, 0, mid]].forEach(([x1, y1, x2, y2]) =>
    el('line', { x1: cx + x1, y1, x2: cx + x2, y2, stroke: '#ffffff', 'stroke-width': Math.max(2, s * .03), opacity: .6 }, w));
  el('line', { x1: cx - s, y1: mid, x2: cx + s, y2: mid, stroke: '#fff', 'stroke-width': Math.max(2, s * .03), opacity: .7 }, w);
  return w;
}
// lava planet: sphere with molten cracks on the dayside (right), returns wrapper
function lavaPlanet(parent, cx, cy, r) {
  const w = el('g', {}, parent);
  sphere(w, cx, cy, r, ['#2a1a1a', '#55302a'], { spots: 7, night: .78, haloCol: LAVA, haloOp: .35 });
  const id = 'lp' + Math.floor(rnd() * 1e9), cp = el('clipPath', { id }, w); el('circle', { cx, cy, r }, cp);
  const cr = el('g', { 'clip-path': `url(#${id})` }, w);
  el('circle', { cx: cx + r * .55, cy: cy - r * .1, r: r * .8, fill: LAVA, opacity: .35, filter: 'url(#soft)' }, cr);
  for (let k = 0; k < 9; k++) { const x = cx + r * (.05 + rnd() * .9), y = cy + (rnd() - .5) * r * 1.6; el('path', { d: `M${x},${y} q${r * .15},${r * .08} ${r * .28},${-r * .05} t${r * .25},${r * .1}`, fill: 'none', stroke: '#ffb35a', 'stroke-width': Math.max(2, r * .025), opacity: .8 }, cr); }
  return w;
}
// the hook planet: lava planet with a wedge cut away to show a crystalline core
function cutPlanet(parent, cx, cy, r) {
  const w = lavaPlanet(parent, cx, cy, r);
  const core = el('g', {}, w);
  el('path', { d: `M${cx},${cy} L${cx - r * .95},${cy - r * .3} A${r * .99},${r * .99} 0 0 0 ${cx - r * .3},${cy - r * .95} Z`, fill: '#06121a' }, core);
  for (let k = 0; k < 26; k++) { const a = Math.PI + .3 + rnd() * 1.0, rr = r * (.2 + rnd() * .7); el('path', { d: `M${cx + rr * Math.cos(a)},${cy + rr * Math.sin(a) - 9} l9,9 l-9,9 l-9,-9 Z`, fill: rnd() < .6 ? ACCENT : '#ffffff', opacity: (.5 + rnd() * .5).toFixed(2) }, core); }
  el('circle', { cx: cx - r * .35, cy: cy - r * .35, r: r * .35, fill: ACCENT, opacity: .35, filter: 'url(#glowBig)' }, core);
  return { w, core };
}

// ------------------------------------------------ OPENING: a lava world split open to a glittering core, its star blazing behind
function OPENING(g) {
  field(g, 160, .7);
  const star = el('g', {}, g);
  el('circle', { cx: 860, cy: 600, r: 260, fill: '#ffcf7a', opacity: .3, filter: 'url(#glowBig)' }, star);
  el('circle', { cx: 860, cy: 600, r: 120, fill: '#fff1c8' }, star);
  rays(g, 860, 600, { n: 9, len: 900, col: '#ffd58a', op: .2 });
  const p = cutPlanet(g, 470, 900, 250);
  return p;
}
const s0 = scene(true);
let prev = s0;
(function () {
  const p = OPENING(s0);
  zoom(s0, 470, 900, 0, S[1], 1.0, 1.1);
  tl.fromTo(p.core, { opacity: .7 }, { opacity: 1, duration: .4, yoyo: true, repeat: 7, ease: 'sine.inOut', immediateRender: false }, 0);
  const a = label(470, 1170, '1/3 DIAMOND? (2012 MODEL)', '#0b2a33', ACCENT, 48); showAt(a, at(0, 'third') - .1); hideAt(a, S[1] - .1);
})();

// ------------------------------------------------ beats 1-4: 41 ly; 2x size 8x mass; 18-hour year; lava dayside
(function () {
  const g = scene(); field(g, 260, .8);
  const st = starPt(g, CX, 840, 22);
  const pl = el('circle', { cx: CX + 70, cy: 840, r: 7, fill: '#ffb35a' }, g);
  lensZoom(prev, g, S[1] - .05, CX, 840);
  const ring = el('circle', { cx: CX, cy: 840, r: 120, fill: 'none', stroke: ACCENT, 'stroke-width': 4, opacity: 0 }, g);
  tl.to(ring, { opacity: 1, duration: .3 }, at(1, 'Cancri') - .1);
  const c = counter(CX, 1120, at(1, 'forty') - .2, 1, 0, 41, { suf: ' light-years', sub: 'from Earth', size: 84, color: ACCENT });
  hideAt(c, S[2] - .1);
  // beat 2: Earth vs the planet, then 8 Earths on a scale
  const b = scene(); field(b, 80, .5);
  const e = el('g', {}, b); sphere(e, 290, 780, 90, ['#2f7dff', '#3fd28f'], { spots: 5, night: .5, haloCol: '#3d8bff', haloOp: .35 });
  const big = lavaPlanet(b, 720, 780, 175);
  const le = label(290, 960, 'EARTH', '#0e2244', '#9fd0ff', 48), lb = label(720, 1010, '~2× WIDER', '#3a1a0a', LAVA, 48);
  whip(g, b, S[2] - .02, 1);
  showAt(le, S[2] + .2); showAt(lb, at(2, 'twice') - .1);
  const earths = el('g', {}, b);
  for (let k = 0; k < 8; k++) { const x = 180 + (k % 4) * 100, y = 1080 + Math.floor(k / 4) * 0; const d = el('g', {}, earths); sphere(d, x + (k >= 4 ? 0 : 0), y - (k >= 4 ? 90 : 0), 38, ['#2f7dff', '#3fd28f'], { spots: 2, halo: false, night: .4 }); gsap.set(d, { opacity: 0 }); tl.to(d, { opacity: 1, duration: .1 }, at(2, 'eight') + k * .07); }
  const lm = label(800, 1150, '8× MASS', '#3a1a0a', LAVA, 52); showAt(lm, at(2, 'mass') - .1);
  hideAt(le, S[3] - .1); hideAt(lb, S[3] - .1); hideAt(lm, S[3] - .1);
  // beat 3: top-down orbit whipping around a huge star; clock
  const o = scene(); field(o, 80, .5);
  el('circle', { cx: CX, cy: 850, r: 170, fill: '#ffcf7a', opacity: .35, filter: 'url(#glowBig)' }, o);
  el('circle', { cx: CX, cy: 850, r: 110, fill: '#fff1c8' }, o);
  el('circle', { cx: CX, cy: 850, r: 230, fill: 'none', stroke: '#cfd5e6', 'stroke-width': 2, 'stroke-dasharray': '6 10', opacity: .6 }, o);
  const arm = el('g', {}, o); el('circle', { cx: CX + 230, cy: 850, r: 22, fill: LAVA }, arm); el('circle', { cx: CX + 230, cy: 850, r: 40, fill: LAVA, opacity: .3, filter: 'url(#glow)' }, arm);
  collapse(b, o, S[3] - .02, CX, 850);
  tl.fromTo(arm, { rotation: 0, svgOrigin: `${CX} 850` }, { rotation: 1080, svgOrigin: `${CX} 850`, duration: D[3] + .3, ease: 'power1.in', immediateRender: false }, S[3]);
  const yl = label(CX, 1160, '1 YEAR = 18 HOURS', '#0b2a33', ACCENT, 56); showAt(yl, at(3, 'eighteen') - .1); hideAt(yl, S[4] - .1);
  interrupt('freeze', at(3, 'hours') + .35, .5);
  // beat 4: low flyover of a molten dayside
  const l = scene();
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#1a0905' }, l);
  el('circle', { cx: 780, cy: 560, r: 300, fill: '#ffcf7a', opacity: .5, filter: 'url(#glowBig)' }, l);
  el('circle', { cx: 780, cy: 560, r: 170, fill: '#fff1c8' }, l);
  const ground = el('g', {}, l);
  el('path', { d: 'M-200,900 Q300,860 700,890 T1400,880 L1400,1200 L-200,1200 Z', fill: '#2a120a' }, ground);
  for (let k = 0; k < 22; k++) { const y = 920 + rnd() * 260, x = -200 + rnd() * 1500; el('path', { d: `M${x},${y} q60,-14 120,0 t120,6`, fill: 'none', stroke: rnd() < .5 ? '#ffb35a' : LAVA, 'stroke-width': 4 + rnd() * 6, opacity: .85, filter: 'url(#glowSm)' }, ground); }
  whip(o, l, S[4] - .02, -1);
  tl.fromTo(ground, { x: 0 }, { x: -260, duration: D[4] + .3, ease: 'none', immediateRender: false }, S[4]);
  const c2 = counter(CX, 760, at(4, 'two') - .2, .9, 0, 2000, { pre: '', suf: ' °C+', sub: 'dayside', size: 100, color: '#ffd28a' });
  hideAt(c2, S[5] - .1);
  prev = l;
})();

// ------------------------------------------------ beats 5-9: why diamonds; carbon model; pressure; less carbon; maybe
(function () {
  interrupt('black', S[5] - .3, .4);
  const g = scene(); field(g, 60, .4);
  const d = gem(g, CX, 820, 150, ACCENT);
  whip(prev, g, S[5] - .02, 1);
  pop(d, CX, 820, S[5] + .05, .1);
  const q = txt(g, CX, 1140, '?', 140, GOLD); gsap.set(q, { opacity: 0 }); tl.to(q, { opacity: 1, duration: .2 }, at(5, 'come') - .1);
  // beat 6: cross-section filling with carbon
  const m = scene(); field(m, 60, .4);
  const sec = el('g', {}, m);
  el('circle', { cx: CX, cy: 850, r: 280, fill: '#2a1a1a', stroke: LAVA, 'stroke-width': 6 }, sec);
  el('circle', { cx: CX, cy: 850, r: 200, fill: '#1c1420' }, sec);
  el('circle', { cx: CX, cy: 850, r: 110, fill: '#3a2030' }, sec);
  const atoms = [];
  for (let k = 0; k < 70; k++) { const a = rnd() * 6.283, rr = 20 + rnd() * 250, at0 = el('circle', { cx: CX + rr * Math.cos(a), cy: 850 + rr * Math.sin(a), r: 9, fill: CARB, stroke: '#9aa0b8', 'stroke-width': 2, opacity: 0 }, sec); atoms.push(at0); }
  lensZoom(g, m, S[6] - .05, CX, 850);
  atoms.forEach((a, k) => tl.to(a, { opacity: 1, duration: .15 }, at(6, 'rich') - .2 + k * .02));
  const ml = label(CX, 1170, '2012 MODEL: CARBON-RICH', '#1d1d2a', '#d8dcf0', 48); showAt(ml, at(6, 'model') - .1); hideAt(ml, S[7] - .1);
  // beat 7: a carbon lattice crushed into a diamond
  const p = scene(); field(p, 60, .4);
  const lat = el('g', {}, p);
  for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) { const x = 290 + i * 100, y = 600 + j * 100; if (i < 5) el('line', { x1: x, y1: y, x2: x + 100, y2: y, stroke: '#9aa0b8', 'stroke-width': 3 }, lat); if (j < 5) el('line', { x1: x, y1: y, x2: x, y2: y + 100, stroke: '#9aa0b8', 'stroke-width': 3 }, lat); el('circle', { cx: x, cy: y, r: 14, fill: CARB, stroke: '#cfd5e6', 'stroke-width': 2 }, lat); }
  const arrows = el('g', {}, p);
  [[CX, 520, 0], [CX, 1180, 180], [200, 850, -90], [880, 850, 90]].forEach(([x, y, r]) => el('path', { d: `M${x - 30},${y - 30} L${x + 30},${y - 30} L${x},${y + 20} Z`, fill: GOLD, transform: `rotate(${r} ${x} ${y})` }, arrows));
  const dg = gem(p, CX, 830, 130, ACCENT); gsap.set(dg, { opacity: 0 });
  whip(m, p, S[7] - .02, -1);
  tl.fromTo(lat, { scale: 1, svgOrigin: `${CX} 850` }, { scale: .3, svgOrigin: `${CX} 850`, duration: 1.4, ease: 'power3.in', immediateRender: false }, at(7, 'Squeeze'));
  tl.to(lat, { opacity: 0, duration: .2 }, at(7, 'diamond') - .1);
  tl.to(arrows, { opacity: 0, duration: .2 }, at(7, 'diamond') - .1);
  tl.set(dg, { opacity: 1 }, at(7, 'diamond') - .1); pop(dg, CX, 830, at(7, 'diamond') - .1, .1);
  flash(at(7, 'diamond') - .1, ACCENT, .35);
  // beat 8: a gauge needle drops and the diamond dims
  const ga = scene(); field(ga, 60, .4);
  const d2 = gem(ga, 760, 900, 110, ACCENT);
  const dial = el('g', {}, ga);
  el('path', { d: 'M110,900 A190,190 0 0 1 490,900', fill: 'none', stroke: '#2a2f4a', 'stroke-width': 34 }, dial);
  el('path', { d: 'M110,900 A190,190 0 0 1 300,710', fill: 'none', stroke: '#9aa0b8', 'stroke-width': 34, opacity: .6 }, dial);
  const needle = el('rect', { x: 296, y: 730, width: 8, height: 170, rx: 4, fill: GOLD }, dial);
  el('circle', { cx: 300, cy: 900, r: 16, fill: GOLD }, dial);
  txt(ga, 300, 990, 'CARBON', 48, '#d8dcf0');
  collapse(p, ga, S[8] - .02, CX, 850);
  tl.fromTo(needle, { rotation: 60, svgOrigin: '300 900' }, { rotation: -55, svgOrigin: '300 900', duration: .9, ease: 'back.out(1.6)', immediateRender: false }, at(8, 'less') - .15);
  tl.to(d2, { opacity: .25, duration: .8 }, at(8, 'less'));
  const ll = label(CX, 1160, 'LESS THAN THE MODEL NEEDED', '#2a1a0a', GOLD, 48); showAt(ll, at(8, 'needed') - .3); hideAt(ll, S[9] - .1);
  interrupt('freeze', at(8, 'less') + .45, .5);
  // beat 9: the diamond turns to rock with a glitch
  const r = scene(); field(r, 60, .4);
  const d3 = gem(r, CX, 840, 150, ACCENT);
  const rock = el('g', {}, r);
  el('path', { d: `M${CX - 150},860 L${CX - 100},720 L${CX + 20},690 L${CX + 140},760 L${CX + 160},900 L${CX + 60},990 L${CX - 110},970 Z`, fill: ROCK, stroke: '#6a5a5a', 'stroke-width': 4 }, rock);
  gsap.set(rock, { opacity: 0 });
  whip(ga, r, S[9] - .02, 1);
  tl.fromTo(d3, { x: -14 }, { x: 14, duration: .06, repeat: 9, yoyo: true, ease: 'steps(1)', immediateRender: false }, at(9, 'headline'));
  tl.to(d3, { opacity: 0, duration: .15 }, at(9, 'maybe') - .15);
  tl.to(rock, { opacity: 1, duration: .15 }, at(9, 'maybe') - .15);
  const mb = label(CX, 1150, 'DIAMOND? MAYBE', '#2a2a33', '#fff', 56); showAt(mb, at(9, 'maybe') - .1); hideAt(mb, S[10] - .1);
  interrupt('shift', at(9, 'maybe') + .2, .7);
  prev = r;
})();

// ------------------------------------------------ beats 10-12: what's measured; Webb atmosphere; 100 m vs 1.5 m
(function () {
  const g = scene(); field(g, 60, .4);
  const cards = [['SIZE', '~1.9× EARTH'], ['MASS', '~8× EARTH'], ['ORBIT', '17.7 HOURS'], ['HEAT', '2,000 °C+']];
  const cw = [];
  cards.forEach(([h, v], k) => { const x = 70 + (k % 2) * 450, y = 620 + Math.floor(k / 2) * 280; const c = el('g', {}, g); el('rect', { x, y, width: 420, height: 230, rx: 26, fill: '#11213a', stroke: ACCENT, 'stroke-width': 4 }, c); txt(c, x + 210, y + 80, h, 52, ACCENT); txt(c, x + 210, y + 160, v, 48, '#fff', 700); el('circle', { cx: x + 380, cy: y + 40, r: 22, fill: '#3fd28f' }, c); el('path', { d: `M${x + 369},${y + 40} l8,8 l14,-16`, fill: 'none', stroke: '#fff', 'stroke-width': 5 }, c); gsap.set(c, { opacity: 0 }); cw.push([c, x + 210, y + 115]); });
  lensZoom(prev, g, S[10] - .05, CX, 850);
  ['size', 'mass', 'orbit', 'heat'].forEach((w, k) => { tl.set(cw[k][0], { opacity: 1 }, at(10, w) - .1); pop(cw[k][0], cw[k][1], cw[k][2], at(10, w) - .1, 0); });
  // beat 11: the planet in a faint glowing envelope; a telescope far off
  const a = scene(); field(a, 140, .6);
  const env = el('circle', { cx: CX, cy: 860, r: 290, fill: ACCENT, opacity: 0, filter: 'url(#glowBig)' }, a);
  const pl = lavaPlanet(a, CX, 860, 230);
  const scope = el('g', {}, a);
  for (let k = 0; k < 6; k++) { const ang = k * 60 * Math.PI / 180; el('path', { d: `M${180 + 34 * Math.cos(ang)},${600 + 34 * Math.sin(ang)} l${20 * Math.cos(ang + 1)},${20 * Math.sin(ang + 1)} l${20 * Math.cos(ang)},${20 * Math.sin(ang)} Z`, fill: GOLD }, scope); }
  el('circle', { cx: 180, cy: 600, r: 30, fill: GOLD, opacity: .85 }, scope); el('rect', { x: 120, y: 650, width: 120, height: 12, fill: '#8a6f9f' }, scope);
  whip(g, a, S[11] - .02, -1);
  tl.fromTo(pl, { rotation: 0, svgOrigin: `${CX} 860` }, { rotation: 12, svgOrigin: `${CX} 860`, duration: D[11] + .3, ease: 'none', immediateRender: false }, S[11]);
  tl.to(env, { opacity: .55, duration: 1 }, at(11, 'hints') - .2);
  const wl = label(CX, 1190, 'WEBB 2024: ATMOSPHERE?', '#0b2a33', ACCENT, 52); showAt(wl, at(11, 'atmosphere') - .1); hideAt(wl, S[12] - .1);
  interrupt('freeze', at(11, 'atmosphere') + .55, .5);
  // beat 12: a 100 m track, Earth at the far end, the planet at 1.5 m
  const t = scene(); field(t, 80, .5, 480, 300);
  el('path', { d: 'M-100,1190 L470,760 L610,760 L1180,1190 Z', fill: '#141a3a' }, t);
  for (let k = 0; k < 10; k++) { const y = 770 + k * k * 4.3, w = 70 + k * k * 6.3; el('rect', { x: CX - w / 2, y, width: w, height: 3, fill: '#2e3a70' }, t); }
  const sun = el('circle', { cx: CX, cy: 1130, r: 36, fill: '#fff1c8', filter: 'url(#glowSm)' }, t);
  const pm = el('circle', { cx: CX + 70, cy: 1110, r: 12, fill: LAVA }, t);
  const em = el('circle', { cx: CX, cy: 770, r: 8, fill: '#5aa8ff' }, t);
  collapse(a, t, S[12] - .02, CX, 900);
  const l1 = label(CX, 700, 'EARTH: 100 M', '#0e2244', '#9fd0ff', 52), l2 = label(320, 1060, '55 CNC E: 1.5 M', '#3a1a0a', LAVA, 48);
  showAt(l1, at(12, 'hundred') - .1); showAt(l2, at(12, 'one') - .1);
  pulse(pm, CX + 70, 1110, at(12, 'half'), .3);
  interrupt('freeze', at(12, 'half') + .3, .5);
  hideAt(l1, S[13] - .1); hideAt(l2, S[13] - .1);
  prev = t;
})();

// ------------------------------------------------ beat 13 (climax): split model | measurement; beat 14 back to opening
(function () {
  const g = scene(); field(g, 100, .5);
  const left = el('g', {}, g), right = el('g', {}, g);
  gem(left, 290, 840, 120, ACCENT);
  lavaPlanet(right, 790, 840, 150);
  el('rect', { x: 536, y: 560, width: 8, height: 580, fill: '#cfd5e6', opacity: .7 }, g);
  const lm = label(290, 1080, 'MODEL', '#0b2a33', ACCENT, 52), lr = label(790, 1080, 'MEASURED', '#3a1a0a', LAVA, 52);
  gsap.set([left, right], { opacity: 0 });
  whip(prev, g, S[13] - .02, 1);
  tl.to(left, { opacity: 1, duration: .25 }, at(13, 'Models') - .1); showAt(lm, at(13, 'Models'));
  tl.to(right, { opacity: 1, duration: .25 }, at(13, 'measurements') - .1); showAt(lr, at(13, 'measurements'));
  flash(at(13, 'measurements') - .05, ACCENT, .3);
  hideAt(lm, S[14] - .1); hideAt(lr, S[14] - .1);
  const h = scene();
  const p = OPENING(h);
  collapse(g, h, S[14] - .02, 470, 900);
  zoom(h, 470, 900, S[14], D[14] + .4, 1.0, 1.1);
  tl.fromTo(p.core, { opacity: .7 }, { opacity: 1, duration: .4, yoyo: true, repeat: 7, ease: 'sine.inOut', immediateRender: false }, S[14]);
})();
