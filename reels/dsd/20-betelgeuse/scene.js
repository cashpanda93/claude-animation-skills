// 20 · Betelgeuse will explode, someday. Visual zone y 520-1170, centre (540, 850). Accent: supergiant red-orange.
const CX = 540, CY = 850;
const RED = '#ff5a3a';
function txt(parent, x, y, s, size, col, w) { const t = el('text', { x, y, 'text-anchor': 'middle', fill: col || '#fff', 'font-size': size, 'font-family': 'Inter Tight', 'font-weight': w || 800 }, parent); t.textContent = s; return t; }
function field(parent, n, op, y0, h) { for (let k = 0; k < n; k++) el('circle', { cx: (rnd() * 1080).toFixed(0), cy: ((y0 || 480) + rnd() * (h || 720)).toFixed(0), r: (.7 + rnd() * 1.6).toFixed(1), fill: '#fff', opacity: ((op || .6) * (.4 + rnd() * .6)).toFixed(2) }, parent); }
// Orion as seen from Earth: Betelgeuse upper left, Bellatrix upper right, Saiph lower left, Rigel lower right
const OR = { bet: [360, 640], mei: [540, 575], bel: [720, 665], b1: [480, 880], b2: [545, 868], b3: [610, 856], sai: [390, 1100], rig: [710, 1110] };
const OR_LINES = [['bet', 'mei'], ['mei', 'bel'], ['bet', 'b1'], ['bel', 'b3'], ['b1', 'b2'], ['b2', 'b3'], ['b1', 'sai'], ['b3', 'rig']];
function orion(parent, o) { // returns {w, bet, lines[], rest}
  o = o || {};
  const w = el('g', {}, parent), lines = [];
  OR_LINES.forEach(([a, b]) => lines.push(el('path', { d: `M${OR[a][0]},${OR[a][1]} L${OR[b][0]},${OR[b][1]}`, fill: 'none', stroke: '#9fb4ff', 'stroke-width': 3, opacity: o.lines === false ? 0 : .5 }, w)));
  const rest = el('g', {}, w);
  ['mei', 'bel', 'b1', 'b2', 'b3', 'sai', 'rig'].forEach(k => starPt(rest, OR[k][0], OR[k][1], k === 'rig' ? 11 : 8));
  const bet = el('g', {}, w);
  el('circle', { cx: OR.bet[0], cy: OR.bet[1], r: (o.betR || 22) * 3, fill: RED, opacity: .4, filter: 'url(#glowBig)' }, bet);
  el('circle', { cx: OR.bet[0], cy: OR.bet[1], r: o.betR || 22, fill: '#ff8a5a' }, bet);
  el('circle', { cx: OR.bet[0], cy: OR.bet[1], r: (o.betR || 22) * .45, fill: '#ffe0c8' }, bet);
  return { w, bet, lines, rest };
}
// a red supergiant disc with mottled surface; returns plain wrapper
function giant(parent, cx, cy, r) {
  const w = el('g', {}, parent);
  el('circle', { cx, cy, r: r * 1.25, fill: RED, opacity: .35, filter: 'url(#glowBig)' }, w);
  el('circle', { cx, cy, r, fill: '#d8432a' }, w);
  const id = 'gt' + Math.floor(rnd() * 1e9), cp = el('clipPath', { id }, w); el('circle', { cx, cy, r }, cp);
  const s = el('g', { 'clip-path': `url(#${id})` }, w);
  for (let k = 0; k < 14; k++) el('circle', { cx: cx + (rnd() - .5) * 1.8 * r, cy: cy + (rnd() - .5) * 1.8 * r, r: r * (.15 + rnd() * .25), fill: rnd() < .5 ? '#ff8a4a' : '#9a2a1a', opacity: .45, filter: 'url(#soft)' }, s);
  el('circle', { cx: cx + r * .3, cy: cy - r * .3, r: r * .4, fill: '#ffd0a0', opacity: .25, filter: 'url(#soft)' }, s);
  return w;
}
function ridge(parent) { el('path', { d: 'M0,1190 L0,1060 Q160,1010 300,1040 T620,1020 T880,1050 T1080,1030 L1080,1190 Z', fill: '#07051a' }, parent); }

// ------------------------------------------------ OPENING: Orion over a dark ridge, its red shoulder swollen and ringed
function OPENING(g) {
  field(g, 220, .8);
  el('ellipse', { cx: 600, cy: 820, rx: 520, ry: 260, fill: '#5a3ab0', opacity: .18, filter: 'url(#glowBig)' }, g);
  const o = orion(g, { betR: 34 });
  const rings = el('g', {}, g);
  [90, 140, 200].forEach((r, k) => el('circle', { cx: OR.bet[0], cy: OR.bet[1], r, fill: 'none', stroke: ACCENT, 'stroke-width': 4 - k, opacity: .55 - k * .15 }, rings));
  ridge(g);
  return { o, rings };
}
const s0 = scene(true);
let prev = s0;
(function () {
  const p = OPENING(s0);
  zoom(s0, OR.bet[0], OR.bet[1], 0, S[1], 1.0, 1.12);
  tl.fromTo(p.rings, { scale: .8, svgOrigin: `${OR.bet[0]} ${OR.bet[1]}` }, { scale: 1.25, svgOrigin: `${OR.bet[0]} ${OR.bet[1]}`, duration: 1.3, repeat: 2, ease: 'power1.out', immediateRender: false }, 0);
  pulse(p.o.bet, OR.bet[0], OR.bet[1], at(0, 'explode'), .3);
  const a = label(600, 1160, 'NOT ON YOUR SCHEDULE', '#3a120a', ACCENT, 48); showAt(a, at(0, 'schedule') - .3); hideAt(a, S[1] - .1);
})();

// ------------------------------------------------ beats 1-3: Betelgeuse; 550 ly; would swallow Mars
(function () {
  const g = scene(); field(g, 160, .6);
  const o = orion(g, { betR: 24 });
  o.lines.forEach(l => gsap.set(l, { opacity: 0 }));
  lensZoom(prev, g, S[1] - .05, OR.bet[0], OR.bet[1]);
  o.lines.forEach((l, k) => { tl.set(l, { opacity: .55 }, S[1] + .1 + k * .12); draw(l, S[1] + .1 + k * .12, .3); });
  const ring = el('circle', { cx: OR.bet[0], cy: OR.bet[1], r: 70, fill: 'none', stroke: ACCENT, 'stroke-width': 5, opacity: 0 }, g);
  tl.to(ring, { opacity: 1, duration: .25 }, at(1, 'shoulder') - .1);
  const bl = label(OR.bet[0] + 10, 760, 'BETELGEUSE', '#3a120a', ACCENT, 52); showAt(bl, at(1, 'Betelgeuse') + .2);
  const sl = label(540, 1170, 'RED SUPERGIANT', '#3a120a', '#ffb08a', 48); showAt(sl, at(1, 'supergiant') - .1);
  hideAt(bl, S[2] - .1); hideAt(sl, S[2] - .1);
  // beat 2: a light line from the star to a tiny Earth
  const b = scene(); field(b, 120, .5);
  const st = giant(b, 200, 640, 60);
  const earth = el('g', {}, b); sphere(earth, 860, 1060, 26, ['#2f7dff', '#3fd28f'], { spots: 2, halo: false, night: .4 });
  const beam = el('path', { d: 'M240,680 L840,1040', fill: 'none', stroke: ACCENT, 'stroke-width': 5, opacity: .9, filter: 'url(#glowSm)' }, b);
  whip(g, b, S[2] - .02, 1);
  draw(beam, S[2] + .1, D[2] - .2);
  const c = counter(CX, 790, at(2, 'five') - .2, 1.1, 0, 550, { pre: '~', suf: ' light-years', sub: 'estimates ~500–700', size: 84, color: ACCENT });
  hideAt(c, S[3] - .1);
  // beat 3: top-down inner solar system; the giant grows past Mars's orbit
  const t = scene(); field(t, 80, .4);
  const orbits = [[60, 'MERCURY', '#b0a8a0'], [95, 'VENUS', '#e8c080'], [130, 'EARTH', '#5aa8ff'], [200, 'MARS', '#ff7a5a'], [345, 'JUPITER', '#d8b890']];
  const disc = giant(t, CX, 850, 260); gsap.set(disc, { opacity: 0 });
  orbits.forEach(([r, n, col], k) => { el('circle', { cx: CX, cy: 850, r, fill: 'none', stroke: '#cfd5e6', 'stroke-width': 2, opacity: .45, 'stroke-dasharray': k > 3 ? '6 10' : null }, t); const a = -1 - k * .7; el('circle', { cx: CX + r * Math.cos(a), cy: 850 + r * Math.sin(a), r: k > 3 ? 16 : 9, fill: col }, t); });
  const sun = el('circle', { cx: CX, cy: 850, r: 12, fill: '#fff1c8', filter: 'url(#glowSm)' }, t);
  collapse(b, t, S[3] - .02, CX, 850);
  tl.set(disc, { opacity: 1 }, at(3, 'swallow') - .2);
  tl.fromTo(disc, { scale: .05, svgOrigin: `${CX} 850` }, { scale: 1, svgOrigin: `${CX} 850`, duration: 1.4, ease: 'power2.inOut', immediateRender: false }, at(3, 'swallow') - .2);
  const ml = label(CX, 1170, 'PAST MARS’S ORBIT', '#3a120a', ACCENT, 52); showAt(ml, at(3, 'Mars') - .1); hideAt(ml, S[4] - .1);
  const jl = label(CX, 520, 'JUPITER: STILL OUTSIDE', '#2a2233', '#d8b890', 48); showAt(jl, at(3, 'Mars') + .3); hideAt(jl, S[4] - .1);
  interrupt('freeze', at(3, 'Mars') + .05, .45);
  prev = t;
})();

// ------------------------------------------------ beats 4-5: onion-shell core collapse; darkness then supernova
(function () {
  const g = scene(); field(g, 60, .4);
  const cols = ['#d8432a', '#e86a30', '#f0a040', '#f8d060', '#fff0a0', '#ffffff'];
  const shells = [];
  cols.forEach((c, k) => shells.push(el('circle', { cx: CX, cy: 850, r: 300 - k * 50, fill: c, opacity: .9 }, g)));
  const core = shells[shells.length - 1];
  lensZoom(prev, g, S[4] - .05, CX, 850);
  const fl = label(CX, 1180, 'FUEL: RUNNING DOWN', '#3a120a', '#ffb08a', 48); showAt(fl, at(4, 'fuel') - .1); hideAt(fl, S[5] - .1);
  tl.to(core, { attr: { r: 8 }, duration: .6, ease: 'power4.in' }, at(4, 'collapse') - .3);
  shake(at(4, 'collapse') + .2, 10, .4);
  // beat 5: black, then the supernova
  interrupt('black', at(5, 'that') - .05, .9);
  const s = scene();
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#05030f' }, s);
  const shell = el('circle', { cx: CX, cy: 850, r: 40, fill: 'none', stroke: ACCENT, 'stroke-width': 30, opacity: .9, filter: 'url(#glow)' }, s);
  const blast = el('circle', { cx: CX, cy: 850, r: 60, fill: '#fff', filter: 'url(#glowBig)' }, s);
  rays(s, CX, 850, { n: 12, len: 800, col: '#ffd0a0', op: .3 });
  whip(g, s, S[5] - .02, 1);
  tl.fromTo(shell, { attr: { r: 40 } }, { attr: { r: 330 }, duration: 1.6, ease: 'power2.out', immediateRender: false }, at(5, 'supernova') - .1);
  tl.fromTo(blast, { scale: .3, svgOrigin: `${CX} 850` }, { scale: 2.2, svgOrigin: `${CX} 850`, duration: .5, ease: 'expo.out', immediateRender: false }, at(5, 'supernova') - .1);
  flash(at(5, 'supernova') - .1, '#fff', .8);
  prev = s;
})();

// ------------------------------------------------ beats 6-8: the Great Dimming; the dust cloud; ~100,000 years
(function () {
  const g = scene(); field(g, 80, .4);
  const st = giant(g, 330, 760, 150);
  const graph = el('g', {}, g);
  el('rect', { x: 560, y: 600, width: 380, height: 360, rx: 20, fill: '#0e0a2a', stroke: '#3a3060', 'stroke-width': 3 }, graph);
  const curve = el('path', { d: 'M590,690 L660,700 L720,690 L770,730 L810,820 L840,900 L870,880 L900,780 L920,700', fill: 'none', stroke: ACCENT, 'stroke-width': 7, 'stroke-linejoin': 'round' }, graph);
  txt(graph, 750, 1010, 'BRIGHTNESS', 48, '#d8dcf0');
  whip(prev, g, S[6] - .02, -1);
  const yl = label(330, 1000, '2019–2020', '#3a120a', ACCENT, 52); showAt(yl, at(6, '2019') - .1); hideAt(yl, S[7] - .1);
  draw(curve, at(6, 'dimmed') - .1, 1.6);
  tl.to(st, { opacity: .3, duration: 1.2 }, at(6, 'dimmed'));
  interrupt('freeze', at(6, 'this'), .45);
  // beat 7: a gas puff cools into dust over the star's lower half
  const d = scene(); field(d, 80, .4);
  const st2 = giant(d, CX, 820, 230);
  const puff = el('g', {}, d);
  for (let k = 0; k < 26; k++) el('circle', { cx: CX - 40 + (rnd() - .5) * 360, cy: 960 + (rnd() - .5) * 160, r: 40 + rnd() * 50, fill: '#1a0f14', opacity: .75, filter: 'url(#soft)' }, puff);
  gsap.set(puff, { opacity: 0 });
  lensZoom(g, d, S[7] - .05, CX, 820);
  const ql = label(CX, 520, 'HOW DO WE KNOW?', '#2a2233', '#fff', 48); showAt(ql, S[7] + .1); hideAt(ql, at(7, 'Telescopes') - .1);
  tl.fromTo(puff, { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 1.2, ease: 'power2.out', immediateRender: false }, at(7, 'dust') - .2);
  const dl = label(CX, 1180, 'A DUST CLOUD, NOT THE END', '#2a2233', '#ffb08a', 48); showAt(dl, at(7, 'dust') + .2); hideAt(dl, S[8] - .1);
  interrupt('shift', at(7, 'blocking') - .1, .7);
  // beat 8: the star pulses; ~100,000 years left
  const p = scene(); field(p, 100, .5);
  const st3 = giant(p, CX, 800, 200);
  const prings = el('g', {}, p); [250, 300].forEach(r => el('circle', { cx: CX, cy: 800, r, fill: 'none', stroke: ACCENT, 'stroke-width': 3, opacity: .4 }, prings));
  collapse(d, p, S[8] - .02, CX, 800);
  tl.fromTo(st3, { scale: .96, svgOrigin: `${CX} 800` }, { scale: 1.04, svgOrigin: `${CX} 800`, duration: .6, yoyo: true, repeat: 6, ease: 'sine.inOut', immediateRender: false }, S[8]);
  const c = counter(CX, 1110, at(8, 'hundred') - .3, 1, 0, 100000, { pre: '~', suf: ' years left', sub: 'model estimate', size: 80, color: ACCENT });
  interrupt('freeze', at(8, 'years'), .45);
  hideAt(c, S[9] - .1);
  prev = p;
})();

// ------------------------------------------------ beats 9-11 (climax): daylight half Moon; Earth is safe; marble vs house
(function () {
  const g = scene();
  el('rect', { x: 0, y: 470, width: 1080, height: 720, fill: '#3b78c8' }, g);
  el('rect', { x: 0, y: 860, width: 1080, height: 330, fill: '#7fb0e8', opacity: .6, filter: 'url(#soft)' }, g);
  const moon = el('g', {}, g);
  el('circle', { cx: 330, cy: 690, r: 70, fill: '#e8eef8', opacity: .9 }, moon);
  el('path', { d: 'M330,620 A70,70 0 0 0 330,760 Z', fill: '#3b78c8', opacity: .85 }, moon);
  const sn = el('g', {}, g);
  el('circle', { cx: 720, cy: 660, r: 90, fill: ACCENT, opacity: .55, filter: 'url(#glowBig)' }, sn);
  el('circle', { cx: 720, cy: 660, r: 18, fill: '#fff' }, sn);
  for (let k = 0; k < 4; k++) el('rect', { x: 718, y: 560, width: 4, height: 200, fill: '#fff', opacity: .8, transform: `rotate(${k * 45} 720 660)` }, sn);
  const city = el('g', {}, g);
  for (let k = 0; k < 18; k++) { const w = 40 + rnd() * 30, h = 90 + rnd() * 200, x = k * 62 - 20; el('rect', { x, y: 1190 - h, width: w, height: h, fill: '#1a2440' }, city); }
  whip(prev, g, S[9] - .02, 1);
  gsap.set(sn, { opacity: 0 });
  tl.to(sn, { opacity: 1, duration: .3 }, at(9, 'shine') - .1); pop(sn, 720, 660, at(9, 'shine') - .1, .1);
  const hl = label(330, 820, 'HALF MOON', '#1a2440', '#e8eef8', 48), dl = label(720, 820, 'IN DAYLIGHT', '#3a120a', ACCENT, 52);
  showAt(hl, at(9, 'half') - .1); showAt(dl, at(9, 'daylight') - .1);
  hideAt(hl, S[10] - .1); hideAt(dl, S[10] - .1);
  // beat 10: a danger bubble that ends far short of Earth
  const s = scene(); field(s, 120, .5);
  el('circle', { cx: 230, cy: 760, r: 190, fill: ACCENT, opacity: .2, stroke: ACCENT, 'stroke-width': 4 }, s);
  starPt(s, 230, 760, 16);
  const e = el('g', {}, s); sphere(e, 860, 1060, 30, ['#2f7dff', '#3fd28f'], { spots: 2, halo: false, night: .4 });
  el('path', { d: 'M420,760 L840,1040', fill: 'none', stroke: '#cfd5e6', 'stroke-width': 3, 'stroke-dasharray': '8 12', opacity: .7 }, s);
  collapse(g, s, S[10] - .02, CX, 850);
  const sl = label(230, 990, 'DANGER ~50 LY', '#3a120a', ACCENT, 48), el2 = label(760, 960, 'EARTH: ~550 LY', '#0e2244', '#9fd0ff', 48);
  showAt(sl, S[10] + .2); showAt(el2, at(10, 'distant') - .1);
  hideAt(sl, S[11] - .1); hideAt(el2, S[11] - .1);
  // beat 11: a marble on a lawn beside a red ball as tall as a two-story house
  const h = scene(); field(h, 80, .5, 480, 300);
  el('rect', { x: 0, y: 1090, width: 1080, height: 100, fill: '#123018' }, h);
  const house = el('g', {}, h);
  el('rect', { x: 120, y: 820, width: 260, height: 270, fill: '#1e2440' }, house);
  el('path', { d: 'M100,830 L250,700 L400,830 Z', fill: '#2a3058' }, house);
  [[160, 870], [280, 870], [160, 980], [280, 980]].forEach(([x, y]) => el('rect', { x, y, width: 60, height: 60, fill: '#ffd88a', opacity: .8 }, house));
  const ball = giant(h, 680, 860, 230);
  const marble = el('circle', { cx: 440, cy: 1084, r: 6, fill: '#fff1c8', filter: 'url(#glowSm)' }, h);
  gsap.set(ball, { opacity: 0 });
  whip(s, h, S[11] - .02, -1);
  pulse(marble, 440, 1084, at(11, 'marble') - .05, .3);
  const ml = label(440, 1150, 'SUN: 1 CM', '#2a2233', '#fff1c8', 48); showAt(ml, at(11, 'marble') - .05);
  tl.set(ball, { opacity: 1 }, at(11, 'Betelgeuse') - .1);
  tl.fromTo(ball, { scale: .05, svgOrigin: '680 1090' }, { scale: 1, svgOrigin: '680 1090', duration: .9, ease: 'back.out(1.4)', immediateRender: false }, at(11, 'Betelgeuse') - .1);
  const bl = label(700, 560, 'BETELGEUSE: ~7.6 M', '#3a120a', ACCENT, 52); showAt(bl, at(11, 'tall') - .1);
  interrupt('freeze', at(11, 'tall') + .2, .5);
  hideAt(ml, S[12] - .1); hideAt(bl, S[12] - .1);
  prev = h;
})();

// ------------------------------------------------ beats 12-14: old light; Orion loses a shoulder; back to opening
(function () {
  const g = scene(); field(g, 120, .5);
  const st = giant(g, 180, 620, 70);
  const e = el('g', {}, g); sphere(e, 880, 1080, 28, ['#2f7dff', '#3fd28f'], { spots: 2, halo: false, night: .4 });
  const beam = el('path', { d: 'M240,660 L850,1060', fill: 'none', stroke: ACCENT, 'stroke-width': 8, opacity: .85, filter: 'url(#glowSm)' }, g);
  const pkt = el('circle', { cx: 240, cy: 660, r: 16, fill: '#fff', filter: 'url(#glowSm)' }, g);
  lensZoom(prev, g, S[12] - .05, CX, 860);
  draw(beam, S[12] + .1, 1.6);
  tl.fromTo(pkt, { attr: { cx: 240, cy: 660 } }, { attr: { cx: 850, cy: 1060 }, duration: 1.8, ease: 'none', immediateRender: false }, S[12] + .1);
  const l1 = label(330, 800, 'LEFT ~1470s', '#3a120a', ACCENT, 48), l2 = label(700, 960, 'ARRIVES TODAY', '#0e2244', '#9fd0ff', 48);
  showAt(l1, at(12, 'left') - .1); showAt(l2, at(12, 'ago'));
  tl.to(st, { opacity: .35, duration: .3, yoyo: true, repeat: 3 }, at(12, 'gone') - .1);
  const pl = label(CX, 1180, 'PROBABLY STILL THERE', '#2a2233', '#fff', 48); showAt(pl, at(12, 'probably') - .1);
  hideAt(l1, S[13] - .1); hideAt(l2, S[13] - .1); hideAt(pl, S[13] - .1);
  // beat 13: Orion with its shoulder gone, a faint nebula in its place
  const o = scene(); field(o, 160, .6);
  const or = orion(o, { betR: 24 });
  const neb = el('circle', { cx: OR.bet[0], cy: OR.bet[1], r: 110, fill: ACCENT, opacity: 0, filter: 'url(#glowBig)' }, o);
  whip(g, o, S[13] - .02, 1);
  tl.to(or.bet, { opacity: 0, duration: .6 }, at(13, 'lose') - .1);
  tl.to(or.lines.slice(0, 1).concat(or.lines.slice(2, 3)), { opacity: .12, duration: .6 }, at(13, 'lose') - .1);
  tl.to(neb, { opacity: .45, duration: .8 }, at(13, 'shoulder') - .1);
  // beat 14: return to the opening
  const h = scene();
  const p = OPENING(h);
  collapse(o, h, S[14] - .02, OR.bet[0], OR.bet[1]);
  zoom(h, OR.bet[0], OR.bet[1], S[14], D[14] + .4, 1.0, 1.12);
  tl.fromTo(p.rings, { scale: .8, svgOrigin: `${OR.bet[0]} ${OR.bet[1]}` }, { scale: 1.25, svgOrigin: `${OR.bet[0]} ${OR.bet[1]}`, duration: 1.3, repeat: 1, ease: 'power1.out', immediateRender: false }, S[14]);
})();
