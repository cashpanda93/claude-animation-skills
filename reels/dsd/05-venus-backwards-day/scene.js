// 05 · Venus: a day longer than its year, spinning backwards. Visual zone y 520-1170, centre (540, 850).
const CX = 540, CY = 850;
const VENUS = ['#e9c57c', '#d6a75c', '#f4dfa6', '#c48f45'];
const EARTH = ['#2f7dff', '#3fd28f'];
function venus(parent, cx, cy, r) { return sphere(parent, cx, cy, r, VENUS, { bands: true, haloCol: '#ffd27a', haloOp: .4, night: .6 }); }
function sunAt(parent, cx, cy, r) { const g = el('g', {}, parent); el('circle', { cx, cy, r: r * 2.2, fill: '#ffb347', opacity: .35, filter: 'url(#glowBig)' }, g); el('circle', { cx, cy, r, fill: '#ffd560' }, g); return g; }
// a curved spin arrow around (cx,cy), radius r; dir 1 = counter-clockwise on screen (west→east, "normal"), -1 = backwards
function spinArrow(parent, cx, cy, r, dir, col) {
  const g = el('g', {}, parent), a0 = -2.6, a1 = -.5;
  const p = (a) => `${(cx + r * Math.cos(a)).toFixed(1)},${(cy + r * .32 * Math.sin(a)).toFixed(1)}`;
  el('path', { d: `M${p(a0)} A${r},${r * .32} 0 0 1 ${p(a1)}`, fill: 'none', stroke: col || GOLD, 'stroke-width': 12, 'stroke-linecap': 'round' }, g);
  const [tx, ty] = (dir > 0 ? p(a1) : p(a0)).split(',').map(Number), sgn = dir > 0 ? 1 : -1;
  el('path', { d: `M${tx - 4 * sgn},${ty - 26} L${tx + 34 * sgn},${ty + 6} L${tx - 4 * sgn},${ty + 34} Z`, fill: col || GOLD }, g);
  return g;
}
function holder(parent, x, y) { return el('g', { transform: `translate(${x} ${y})` }, parent); }

// ------------------------------------------------ OPENING: Venus filling the frame with a backwards arrow
function OPENING(g) {
  rays(g, CX, CY, { col: '#ffcf70', n: 12, len: 980, op: .28 });
  venus(g, CX, CY, 300);
  flare(g, CX + 250, CY - 250, { col: '#ffd9a0', w: 520 });
  spinArrow(g, CX, CY - 40, 380, -1, GOLD);
}

// ---------------------------------------------- beat 0
const s0 = scene(true);
(function () {
  OPENING(s0);
  const arrow = s0.children[s0.children.length - 2];
  tl.fromTo(arrow, { x: 0 }, { x: -30, duration: .6, yoyo: true, repeat: 3, ease: 'sine.inOut', immediateRender: false }, .2);
  zoom(s0, CX, CY, 0, D[0] + .3, 1, 1.1);
})();
let prev = s0;

// ---------------------------------------------- beats 1-2: year 225 days, one spin 243 days
(function () {
  const g = scene();
  rays(g, CX, 800, { col: '#ffcf70', n: 10, len: 700, op: .22 });
  sunAt(g, CX, 800, 56);
  flare(g, CX, 800, { col: '#ffd9a0', w: 460 });
  el('ellipse', { cx: CX, cy: 800, rx: 330, ry: 180, fill: 'none', stroke: '#ffe2a6', 'stroke-width': 3, opacity: .45, 'stroke-dasharray': '8 10' }, g);
  const v = holder(g, CX + 330, 800); venus(v, 0, 0, 44);
  const trail = el('path', { d: '', fill: 'none', stroke: GOLD, 'stroke-width': 6, 'stroke-linecap': 'round', opacity: .8 }, g);
  lensZoom(prev, g, S[1] - .05, CX, CY);
  const st = { a: 0 };
  const f = () => { const x = CX + 330 * Math.cos(-st.a), y = 800 + 180 * Math.sin(-st.a); v.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)})`);
    const n = 40, pts = []; for (let k = 0; k <= n; k++) { const a = -st.a * k / n; pts.push(`${(CX + 330 * Math.cos(a)).toFixed(1)},${(800 + 180 * Math.sin(a)).toFixed(1)}`); } trail.setAttribute('d', 'M' + pts.join(' L')); };
  f(); tl.to(st, { a: Math.PI * 2, duration: D[1] - .1, ease: 'power1.inOut', onUpdate: f }, S[1]);
  const n1 = counter(CX, 1100, at(1, 'two') - .1, 1.1, 0, 225, { suf: ' DAYS', sub: 'one year', size: 110 });
  hideAt(n1, S[2] - .1);
  // beat 2: zoom on Venus spinning once (axis line), counter 243
  const g2 = scene();
  const vb = el('g', {}, g2); venus(vb, CX, 830, 230);
  el('line', { x1: CX - 30, y1: 540, x2: CX + 30, y2: 1120, stroke: '#fff', 'stroke-width': 4, opacity: .6, 'stroke-dasharray': '10 8' }, g2);
  const mark = el('circle', { cx: CX + 120, cy: 830, r: 14, fill: '#ff4d4d', stroke: '#fff', 'stroke-width': 4 }, g2);
  whip(g, g2, S[2] - .02, 1);
  const ms = { a: 0 }; const fm = () => { const x = CX + 220 * Math.sin(ms.a) * .95; mark.setAttribute('cx', x.toFixed(1)); mark.setAttribute('opacity', Math.cos(ms.a) > -.05 ? 1 : 0); };
  fm(); tl.to(ms, { a: -Math.PI * 2, duration: D[2] + .1, ease: 'power1.inOut', onUpdate: fm }, S[2]);
  const n2 = counter(CX, 1120, at(2, 'two') - .1, 1.1, 0, 243, { suf: ' DAYS', sub: 'one spin', size: 110 });
  hideAt(n2, S[3] - .1);
  prev = g2;
})();

// ---------------------------------------------- beat 3: it spins backwards (Earth vs Venus)
(function () {
  const g = scene();
  const e = el('g', {}, g); sphere(e, 300, 850, 150, EARTH, { haloCol: '#3d8bff' }); spinArrow(e, 300, 820, 200, 1, '#5fe3ff');
  const v = el('g', {}, g); venus(v, 790, 850, 150); spinArrow(v, 790, 820, 200, -1, '#ff6b6b');
  const l1 = label(300, 1090, 'EARTH', '#2f7dff', '#fff', 44), l2 = label(790, 1090, 'VENUS', '#c48f45', '#fff', 44);
  collapse(prev, g, S[3] - .02, CX, 830);
  pop(e, 300, 850, S[3] + .1, .5); pop(v, 790, 850, at(3, 'backwards') - .15, .5);
  showAt(l1, S[3] + .1); showAt(l2, at(3, 'backwards') - .1);
  interrupt('freeze', at(3, 'backwards') + .05, .7);
  hideAt(l1, S[4] - .1); hideAt(l2, S[4] - .1);
  out(g, S[4] - .05, .12);
})();

// ---------------------------------------------- beat 4: sunrise in the west
(function () {
  const g = scene();
  const sky = el('rect', { x: 0, y: 520, width: 1080, height: 660, fill: '#c98a3c', opacity: .18 }, g);
  const sun = el('g', {}, g); rays(sun, 240, 1050, { col: '#ffcf70', n: 11, len: 820, op: .3, from: 180, spread: 180, spin: 8 }); el('circle', { cx: 240, cy: 1050, r: 140, fill: '#ffcf70', opacity: .45, filter: 'url(#glowBig)' }, sun); el('circle', { cx: 240, cy: 1050, r: 58, fill: '#ffe19a' }, sun);
  el('path', { d: 'M0,1060 Q270,1010 540,1040 T1080,1030 L1080,1180 L0,1180 Z', fill: '#7a4a24' }, g);
  el('path', { d: 'M0,1100 Q300,1070 600,1095 T1080,1085 L1080,1180 L0,1180 Z', fill: '#5c3519' }, g);
  const w = label(240, 1130, 'W', GOLD, INK, 44), e = label(860, 1130, 'E', '#3b2a66', '#cfc6ff', 44);
  cut(g, S[4] - .05, .12);
  showAt(w, S[4] + .1); showAt(e, S[4] + .1);
  tl.fromTo(sun, { y: 120 }, { y: -260, duration: D[4] + .2, ease: 'power1.out', immediateRender: false }, S[4]);
  gsap.set(sun, { y: 120 });
  tl.to(w, { scale: 1.35, duration: .15, yoyo: true, repeat: 1 }, at(4, 'west'));
  hideAt(w, S[5] - .1); hideAt(e, S[5] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 5-7: nobody sees the ground; acid clouds; how do we know?
(function () {
  const g = scene();
  const v = el('g', {}, g); venus(v, CX, 860, 260);
  const deck = el('g', {}, g); gsap.set(deck, { opacity: 0 });
  for (let k = 0; k < 9; k++) {
    const y = 560 + k * 70, c = VENUS[k % 4];
    el('path', { d: `M-100,${y} Q200,${y - 40} 540,${y} T1180,${y} L1180,${y + 90} L-100,${y + 90} Z`, fill: c, opacity: .55 }, deck);
  }
  const drops = []; for (let k = 0; k < 40; k++) drops.push(el('circle', { cx: 60 + rnd() * 960, cy: 560 + rnd() * 600, r: 3 + rnd() * 4, fill: '#fffbe0', opacity: 0 }, deck));
  lensZoom(prev, g, S[5] - .05, 240, 1050);
  zoom(v, CX, 860, S[5], D[5], 1, 3.2, 'power2.in');
  tl.to(deck, { opacity: 1, duration: .5 }, S[5] + D[5] - .5);
  tl.to(v, { opacity: 0, duration: .3 }, S[6]);
  tl.fromTo(deck, { x: 0 }, { x: -120, duration: D[6] + D[7], ease: 'none', immediateRender: false }, S[6]);
  drops.forEach((d, k) => tl.to(d, { opacity: .9, duration: .15 }, at(6, 'acid') - .2 + k * .03));
  const acid = label(CX, 1110, 'SULFURIC ACID', '#c48f45', '#fff', 44);
  showAt(acid, at(6, 'acid') - .1); hideAt(acid, S[7] - .1);
  // beat 7: a big question mark
  const q = el('text', { x: CX, y: 960, 'text-anchor': 'middle', fill: '#fff', 'font-size': 300, 'font-family': 'Inter Tight', 'font-weight': 800, opacity: 0 }, g); q.textContent = '?';
  tl.to(q, { opacity: .95, duration: .15 }, S[7]); pop(q, CX, 860, S[7], .3);
  out(g, S[8] - .05, .1);
})();

// ---------------------------------------------- beats 8-10: radar fires, waves through clouds, 1960s spin revealed
(function () {
  const g = scene();
  const dish = el('g', {}, g);
  el('path', { d: 'M150,1170 L200,1020 L250,1170 Z', fill: '#4b4f7c' }, dish);
  el('path', { d: 'M90,950 Q200,1110 330,960 Z', fill: '#e6e8f5', transform: 'rotate(-30 200 1020)' }, dish);
  const cloud = el('g', {}, g);
  for (let k = 0; k < 3; k++) el('rect', { x: 0, y: 720 + k * 50, width: 1080, height: 46, fill: VENUS[k], opacity: .55 }, cloud);
  const ground = el('path', { d: 'M0,600 L120,560 L260,590 L420,540 L600,585 L760,550 L900,590 L1080,560 L1080,520 L0,520 Z', fill: '#8a5a2b' }, g);
  gsap.set([cloud, ground], { opacity: 0 });
  interrupt('black', at(8, 'radar') - .42, .42);
  cut(g, at(8, 'radar') - .02, .01);
  pop(dish, 200, 1080, at(8, 'radar'), .4);
  const pulses = [];
  for (let k = 0; k < 4; k++) {
    const p = el('path', { d: 'M-40,0 q20,-24 40,0 t40,0', fill: 'none', stroke: CYAN, 'stroke-width': 8, 'stroke-linecap': 'round', opacity: 0 }, g);
    pulses.push(p);
  }
  tl.to([cloud, ground], { opacity: 1, duration: .3 }, S[9] - .1);
  pulses.forEach((p, k) => {
    const st = { u: 0 }, t0 = S[9] + k * .55;
    const f = () => { const u = st.u, up = u < .5 ? u / .5 : 1, dn = u < .5 ? 0 : (u - .5) / .5;
      const x = 260 + u * 560, y = u < .5 ? 980 - up * 380 : 600 + dn * 380;
      p.setAttribute('transform', `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${u < .5 ? -55 : 55})`); };
    f(); tl.set(p, { opacity: 1 }, t0);
    tl.to(st, { u: 1, duration: 1.6, ease: 'none', onUpdate: f }, t0);
    tl.set(p, { opacity: 0 }, t0 + 1.6);
  });
  const lab = label(CX, 670, 'BOUNCES OFF THE ROCKS', '#2a1f66', CYAN, 40);
  showAt(lab, at(9, 'bounce') - .1); hideAt(lab, S[10] - .1);
  tl.to([cloud, ground], { opacity: 0, duration: .3 }, S[10]);
  // beat 10: the echo comes back smeared by the spin; the arrow flips to "backwards"
  const v = el('g', {}, g); venus(v, 700, 800, 170); gsap.set(v, { opacity: 0 });
  const arr = spinArrow(g, 700, 770, 230, -1, '#ff6b6b'); gsap.set(arr, { opacity: 0 });
  const echo = el('path', { d: 'M300,1000 C380,960 440,1040 520,990 C600,950 650,1020 720,985', fill: 'none', stroke: CYAN, 'stroke-width': 8, opacity: 0 }, g);
  tl.to(v, { opacity: 1, duration: .3 }, S[10]);
  tl.set(echo, { opacity: 1 }, S[10] + .3); draw(echo, S[10] + .3, 1);
  tl.to(arr, { opacity: 1, duration: .2 }, at(10, 'backwards') - .15); pop(arr, 700, 770, at(10, 'backwards') - .15, .3);
  const yr = label(700, 580, '1960s', GOLD, INK, 44); showAt(yr, at(10, '1960s') - .1); hideAt(yr, S[11] - .1);
  out(g, S[11] - .05, .12);
})();

// ---------------------------------------------- beat 11: an orbiter radar-maps 98% of the planet
(function () {
  const g = scene();
  const R = 260, id = 'vm' + Math.floor(rnd() * 1e6);
  const cp = el('clipPath', { id }, g); el('circle', { cx: CX, cy: 850, r: R }, cp);
  const base = el('g', {}, g); venus(base, CX, 850, R);
  const map = el('g', { 'clip-path': `url(#${id})` }, g);
  const strips = [];
  for (let k = 0; k < 14; k++) {
    const s = el('g', {}, map); gsap.set(s, { opacity: 0 });
    el('rect', { x: CX - R + k * (2 * R / 14), y: 850 - R, width: 2 * R / 14 + 1, height: 2 * R, fill: k % 2 ? '#c46a2c' : '#d98a3f' }, s);
    for (let j = 0; j < 6; j++) el('ellipse', { cx: CX - R + k * (2 * R / 14) + rnd() * 37, cy: 850 - R + rnd() * 2 * R, rx: 6 + rnd() * 18, ry: 4 + rnd() * 10, fill: '#7a3a16', opacity: .7 }, s);
    strips.push(s);
  }
  el('circle', { cx: CX, cy: 850, r: R, fill: 'none', stroke: '#ffd27a', 'stroke-width': 4, opacity: .5 }, g);
  const orb = el('g', {}, g);
  el('rect', { x: -16, y: -12, width: 32, height: 24, rx: 4, fill: '#e2e4f0' }, orb);
  el('rect', { x: -60, y: -7, width: 40, height: 14, fill: '#2b4fb3' }, orb); el('rect', { x: 20, y: -7, width: 40, height: 14, fill: '#2b4fb3' }, orb);
  cut(g, S[11] - .05, .12);
  const st = { u: 0 }; const f = () => orb.setAttribute('transform', `translate(${CX - R + st.u * 2 * R} ${850 - R - 50 + Math.sin(st.u * 3.14) * -30})`);
  f(); tl.to(st, { u: 1, duration: D[11], ease: 'none', onUpdate: f }, S[11]);
  strips.forEach((s, k) => { if (k < 14) tl.to(s, { opacity: 1, duration: .1 }, S[11] + .1 + k * (D[11] - .3) / 14); });
  interrupt('shift', at(11, 'mapped') - .1, 1.2);
  const n = counter(CX, 1150, at(11, 'mapped') - .2, 1, 0, 98, { suf: '%', sub: 'of the surface mapped', size: 100 });
  hideAt(n, S[12] - .1);
  prev = g;
})();

// ---------------------------------------------- beats 12-14: walking speed; 6.5 km/h vs Earth's 1,670 km/h
(function () {
  const g = scene();
  const R = 900, cy = 850 + R - 60;
  const pl = el('g', {}, g);
  // the limb only: a glowing curved horizon that fades into dark below (no big flat fill, nothing in the bottom safe zone)
  const lg = el('linearGradient', { id: 'limbG', x1: 0, y1: 0, x2: 0, y2: 1, gradientUnits: 'userSpaceOnUse', y1: 790, y2: 1180 }, g);
  el('stop', { offset: 0, 'stop-color': '#d9a04f', 'stop-opacity': .95 }, lg); el('stop', { offset: .35, 'stop-color': '#8a5226', 'stop-opacity': .7 }, lg); el('stop', { offset: 1, 'stop-color': '#1a0d2e', 'stop-opacity': 0 }, lg);
  el('circle', { cx: CX, cy, r: R, fill: 'url(#limbG)' }, pl);
  for (let k = 0; k < 24; k++) { const a = -Math.PI / 2 + (k - 12) * .06; el('circle', { cx: CX + (R - 30) * Math.cos(a), cy: cy + (R - 30) * Math.sin(a), r: 6, fill: '#7a4a24' }, pl); }
  el('circle', { cx: CX, cy, r: R + 8, fill: 'none', stroke: '#ffe2a6', 'stroke-width': 10, opacity: .5, filter: 'url(#glowSm)' }, g);
  rays(g, CX, 790, { col: '#ffcf70', n: 9, len: 700, op: .2, from: 190, spread: 160, spin: 6 });
  const walker = el('g', {}, g);
  el('circle', { cx: 0, cy: -70, r: 14, fill: '#fff' }, walker);
  el('line', { x1: 0, y1: -56, x2: 0, y2: -22, stroke: '#fff', 'stroke-width': 10, 'stroke-linecap': 'round' }, walker);
  const legA = el('line', { x1: 0, y1: -22, x2: -12, y2: 0, stroke: '#fff', 'stroke-width': 10, 'stroke-linecap': 'round' }, walker);
  const legB = el('line', { x1: 0, y1: -22, x2: 12, y2: 0, stroke: '#fff', 'stroke-width': 10, 'stroke-linecap': 'round' }, walker);
  walker.setAttribute('transform', `translate(${CX} ${850 - 66})`);
  whip(prev, g, S[12] - .02, 1);
  tl.fromTo(pl, { rotation: 0, svgOrigin: `${CX} ${cy}` }, { rotation: 9, svgOrigin: `${CX} ${cy}`, duration: D[12] + D[13] + .3, ease: 'none', immediateRender: false }, S[12]);
  for (let k = 0; k < 10; k++) { tl.to(legA, { attr: { x2: k % 2 ? -12 : 12 }, duration: .3, ease: 'sine.inOut' }, S[12] + k * .3); tl.to(legB, { attr: { x2: k % 2 ? 12 : -12 }, duration: .3, ease: 'sine.inOut' }, S[12] + k * .3); }
  const n = counter(CX, 600, at(13, 'six') - .1, 1, 0, 6.5, { dec: 1, suf: ' KM/H', sub: "Venus's equator", size: 104 });
  hideAt(n, S[14] - .1);
  // beat 14: bar race
  tl.to(g, { opacity: 0, duration: .15 }, S[14] - .1);
  const b = scene();
  const rv = el('rect', { x: 120, y: 680, width: 14, height: 120, rx: 14, fill: '#ffb347' }, b);
  const re = el('rect', { x: 120, y: 900, width: 14, height: 120, rx: 14, fill: '#3d8bff' }, b);
  el('rect', { x: 120, y: 900, width: 840, height: 120, rx: 14, fill: '#3d8bff', opacity: .08 }, b);
  const lv = label(300, 630, 'VENUS: 6.5 KM/H', '#1b1650', '#ffd27a', 44), le = label(230, 850, 'EARTH', '#1b1650', '#9fc0ff', 44);
  cut(b, S[14] - .05, .1); showAt(lv, S[14]); showAt(le, S[14]);
  tl.to(re, { attr: { width: 840 }, duration: 1, ease: 'power3.out' }, at(14, 'sixteen') - .2);
  const ne = counter(CX, 1100, at(14, 'sixteen') - .2, 1, 0, 1670, { suf: ' KM/H', sub: "Earth's equator", size: 104 });
  hideAt(ne, S[15] - .1); hideAt(lv, S[15] - .1); hideAt(le, S[15] - .1);
  prev = b;
})();

// ---------------------------------------------- beats 15-17: why? not sure. impact or air? which do you think?
(function () {
  const g = scene();
  const v = el('g', {}, g); venus(v, CX, 860, 220);
  const q = el('text', { x: CX, y: 950, 'text-anchor': 'middle', fill: '#fff', 'font-size': 260, 'font-family': 'Inter Tight', 'font-weight': 800, opacity: 0 }, g); q.textContent = '?';
  collapse(prev, g, S[15] - .02, CX, 860);
  interrupt('black', at(15, 'honestly') - .42, .42);
  tl.to(q, { opacity: .9, duration: .2 }, at(15, 'honestly') - .1); pop(q, CX, 860, at(15, 'honestly') - .1, .3);
  out(g, S[16] - .05, .12);
  const sp = scene();
  el('line', { x1: CX, y1: 560, x2: CX, y2: 1160, stroke: '#cfc6ff', 'stroke-width': 4, opacity: .5 }, sp);
  const v1 = el('g', {}, sp); venus(v1, 300, 900, 130);
  const rock = el('g', {}, sp); el('circle', { cx: 0, cy: 0, r: 36, fill: '#8a7a6a' }, rock); el('path', { d: 'M20,-20 L120,-120', stroke: '#ffb347', 'stroke-width': 14, 'stroke-linecap': 'round', opacity: .7 }, rock);
  const v2 = el('g', {}, sp); venus(v2, 790, 900, 130);
  const swirl = []; for (let k = 0; k < 3; k++) swirl.push(el('ellipse', { cx: 790, cy: 900, rx: 160 + k * 26, ry: 60 + k * 12, fill: 'none', stroke: '#ffe2a6', 'stroke-width': 6, opacity: .6, 'stroke-dasharray': '30 18' }, sp));
  const l1 = label(300, 640, 'GIANT IMPACT', '#ff6b6b', '#fff', 40), l2 = label(790, 640, 'HEAVY AIR', '#c48f45', '#fff', 40);
  cut(sp, S[16] - .05, .12);
  showAt(l1, at(16, 'impact') - .2); showAt(l2, at(16, 'atmosphere') - .2);
  const st = { u: 0 }; const f = () => rock.setAttribute('transform', `translate(${420 - st.u * 90} ${720 + st.u * 120})`);
  f(); tl.to(st, { u: 1, duration: .6, ease: 'power2.in', onUpdate: f }, S[16]);
  tl.to(rock, { opacity: 0, duration: .05 }, S[16] + .6); flash(S[16] + .6, '#ffcf70', .3); shake(S[16] + .6, 12, .3);
  swirl.forEach((s, k) => tl.fromTo(s, { rotation: 0, svgOrigin: '790 900' }, { rotation: -60, svgOrigin: '790 900', duration: D[16] + D[17], ease: 'none', immediateRender: false }, S[16] + k * .1));
  hideAt(l1, S[17] - .1); hideAt(l2, S[17] - .1);
  // beat 17: they become choice cards
  out(sp, S[17] - .05, .12);
  const c = scene();
  const card = (x, title, col, draw) => { const k = el('g', {}, c); el('rect', { x: x - 200, y: 620, width: 400, height: 460, rx: 36, fill: '#15103f', stroke: col, 'stroke-width': 6 }, k); draw(k, x); const t = el('text', { x, y: 1030, 'text-anchor': 'middle', fill: '#fff', 'font-size': 56, 'font-family': 'Inter Tight', 'font-weight': 800 }, k); t.textContent = title; return k; };
  const a = card(300, 'IMPACT', '#ff6b6b', (k, x) => { venus(k, x, 820, 80); el('circle', { cx: x + 70, cy: 760, r: 22, fill: '#8a7a6a' }, k); el('circle', { cx: x + 60, cy: 770, r: 40, fill: '#ffcf70', opacity: .5, filter: 'url(#glowSm)' }, k); });
  const bb = card(780, 'AIR', '#ffd27a', (k, x) => { venus(k, x, 820, 80); el('ellipse', { cx: x, cy: 820, rx: 120, ry: 44, fill: 'none', stroke: '#ffe2a6', 'stroke-width': 6, 'stroke-dasharray': '22 14' }, k); });
  const vs = el('text', { x: CX, y: 880, 'text-anchor': 'middle', fill: GOLD, 'font-size': 64, 'font-family': 'Inter Tight', 'font-weight': 800 }, c); vs.textContent = 'VS';
  cut(c, S[17] - .05, .12);
  pop(a, 300, 850, at(17, 'collision') - .2, .3); pop(bb, 780, 850, at(17, 'air') - .2, .3);
})();
