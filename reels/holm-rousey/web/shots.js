// ===== MMA in 30 Seconds: series scene library. A reel is spec.json -> scenes below. =====
const nz = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
const wt = (w, n = 0) => { const k = WORDS.filter(x => nz(x.w) === nz(w)); if (!k.length) throw new Error('no word ' + w); return k[n < 0 ? k.length + n : Math.min(n, k.length - 1)].s; };
const LS = i => WORDS.find(x => x.line === i).s;
const END = WORDS[WORDS.length - 1].e + 1.4;
// cue: number = seconds, ['w',word,nth,off], ['l',line,off], 'end'
const CUE = c => c === 'end' ? END : c[0] === 'e' ? END + c[1] : typeof c === 'number' ? c : c[0] === 'w' ? wt(c[1], c[2] || 0) + (c[3] || 0) : LS(c[1]) + (c[2] || 0);
const CX = 480, FCOL = ['#e0392f', '#2f63c9', '#f2b52a', '#3fa35b', '#7a4bc4', '#ef7d3a', '#27a9a3', '#d95aa0'];
const mkF = (c, extra) => Object.assign({ cols: [c, c], belt: false, hat: 'none', prop: glovesProp('#2a2733') }, extra);
const suit = (c, extra) => Object.assign({ cols: [c, c], belt: false, hat: 'none' }, extra);
const guardArms = (t, ph = 0) => ({ L: { ik: [-.02, -.64 + Math.sin(t * 6 + ph) * .02], bend: -1 }, R: { ik: [.15, -.68 + Math.sin(t * 6 + ph + 1) * .02], bend: 1 } });
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);
let SHOTZ = { z: 1, x: 0, y: 0 }, ORB = 0;
const scr = ctx => { const z = SHOTZ.z; ctx.setTransform(z, 0, 0, z, (1 - z) * CX + SHOTZ.x, (1 - z) * 900 + SHOTZ.y); };
const ident = ctx => ctx.setTransform(1, 0, 0, 1, 0, 0);
const _applyCam = applyCam;
applyCam = function (ctx, cam, depth = 1) { _applyCam(ctx, Object.assign({}, cam, { x: cam.x + ORB * (depth - .6) * 2, z: cam.z * (1 + (SHOTZ.z - 1) * depth) }), depth); };
const flash = (ctx, a) => { if (a <= 0) return; ctx.save(); ident(ctx); ctx.fillStyle = `rgba(255,255,255,${clamp(a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
const SHOTS = [];
const THEMES = { red: ['#e0392f', '#b92a22'], blue: ['#2f63c9', '#2552a8'], gold: ['#ffd23a', '#ffbf1f'], green: ['#3fcf6d', '#32bd5f'], purple: ['#a94bd6', '#8a35b8'], orange: ['#ff8a3d', '#ee7425'], teal: ['#27c4bd', '#1fa8a2'], pink: ['#ff5db1', '#e0449a'] };
const grad = (ctx, a, b) => { ctx.save(); ident(ctx); const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#070405'); g.addColorStop(.55, mix(a, '#000000', .72)); g.addColorStop(1, mix(b, '#000000', .8)); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore(); };
const bgTheme = (ctx, name, t, y = 900) => {
  const [a, b] = THEMES[name] || THEMES.gold; ctx.save(); ident(ctx);
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#060304'); g.addColorStop(.5, mix(a, '#000000', .78)); g.addColorStop(1, '#080405'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ctx.globalAlpha = .16; sunburst(ctx, CX, y, t, a, mix(b, '#000000', .5), 22); ctx.globalAlpha = 1;
  const rg = ctx.createRadialGradient(CX, y, 30, CX, y, 900); rg.addColorStop(0, mix(a, '#000000', .2).replace('rgb', 'rgba').replace(')', ',.45)')); rg.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = rg; ctx.fillRect(0, 0, W, H);
  ctx.globalAlpha = .55; drawCrowd(ctx, t, 1580, 2, { sil: true, dim: true, seed: 6, sc: 1.1, armsP: .3, excite: 1 }); ctx.globalAlpha = 1;
  ctx.restore(); };
const ARENA = { top: '#060304', mid: '#2a0a0d', bot: '#5c1616' };
function atmo(ctx, t, k = 1) {
  ctx.save(); ident(ctx); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 3; i++) { const x0 = 160 + i * 380 + Math.sin(t * .4 + i * 2) * 60, x1 = x0 + Math.sin(t * .3 + i) * 260; const g = ctx.createLinearGradient(0, 0, 0, 1750);
    g.addColorStop(0, `rgba(255,214,140,${.13 * k})`); g.addColorStop(1, 'rgba(255,214,140,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x0 - 26, -20); ctx.lineTo(x0 + 26, -20); ctx.lineTo(x1 + 210, 1750); ctx.lineTo(x1 - 210, 1750); ctx.closePath(); ctx.fill(); }
  for (let i = 0; i < 2; i++) { const hx = CX + Math.sin(t * .17 + i * 3) * 300, hy = 700 + i * 600 + Math.cos(t * .21 + i) * 120; const hg = ctx.createRadialGradient(hx, hy, 10, hx, hy, 700); hg.addColorStop(0, `rgba(255,170,120,${.07 * k})`); hg.addColorStop(1, 'rgba(255,170,120,0)'); ctx.fillStyle = hg; ctx.fillRect(0, 0, W, H); }
  const Rn = rng(77); for (let i = 0; i < 70; i++) { const sp = 12 + Rn() * 40, x = ((Rn() * W + Math.sin(t * .7 + i) * 30) % W + W) % W, y = ((Rn() * H - t * sp) % H + H) % H, r = 1.4 + Rn() * 3.2, a = (.2 + .4 * (.5 + .5 * Math.sin(t * 2.3 + i))) * k;
    circle(ctx, x, y, r); ctx.fillStyle = `rgba(255,230,180,${a})`; ctx.fill(); }
  ctx.restore();
}

function cageScene(ctx, cam, t, doorK, o = {}) {
  applyCam(ctx, cam, .3); arenaBG(ctx, t, Object.assign({ glowY: 1000 }, ARENA));
  applyCam(ctx, cam, .6); flashes(ctx, t, 10, 5, .8); drawCrowd(ctx, t, 560, 2, { dim: !o.lit, excite: o.lit ? 1.4 : .5, seed: 5, sc: 1.1, armsP: o.lit ? .4 : .1, dy: 70 });
  applyCam(ctx, cam, 1);
  drawOctagon(ctx, 540, 1230, 580, 210, 620, 'back');
  const ca = o.a || '#2f63c9', cb = o.b || '#e0392f';
  drawStick(ctx, mkF(ca, { x: 400, y: 1250, s: 520, legs: { L: [.25, -.1], R: [.25, -.1] }, arms: guardArms(t), face: { eyes: 'squint', mouth: 'teeth', browAng: .3 }, bob: Math.sin(t * 7) * .004 }));
  drawStick(ctx, mkF(cb, { x: 700, y: 1250, s: 560, legs: { L: [.25, -.1], R: [.25, -.1] }, arms: guardArms(t, 2), face: { eyes: 'squint', mouth: 'teeth', browAng: .3 }, bob: Math.sin(t * 7 + 1) * .004 }));
  drawOctagon(ctx, 540, 1230, 580, 210, 620, 'front', { rail: false });
  drawCageDoor(ctx, 285, 640, 500, 640, doorK);
}
// the crowd layer is drawn sharp to an offscreen canvas and blurred ONCE (a filter set on the main context
// blurs every crowd shape separately: ~10 s a frame in software rendering)
function arena(ctx, cam, t, o = {}) {
  const paint = c => { applyCam(c, cam, .3); arenaBG(c, t, Object.assign({ glowY: 1000 }, ARENA)); applyCam(c, cam, .6); flashes(c, t, 12, 4, .9); drawCrowd(c, t, 560, 3, { excite: o.ex || .9, seed: o.seed || 8, sc: 1.2, armsP: o.armsP == null ? .2 : o.armsP, dy: 70 }); };
  if (o.blur === 0) { ctx.save(); paint(ctx); ctx.restore(); return; }
  const oc = arena._c || (arena._c = Object.assign(document.createElement('canvas'), { width: W, height: H })), c2 = oc.getContext('2d');
  c2.setTransform(1, 0, 0, 1, 0, 0); c2.clearRect(0, 0, W, H); c2.save(); paint(c2); c2.restore();
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.filter = 'blur(6px)'; ctx.drawImage(oc, 0, 0); ctx.restore();
}
function stopwatch(ctx, x, y, r, frac, col = '#fff') {
  rrect(ctx, x - 26, y - r - 52, 52, 40, 8); fillStroke(ctx, '#8a8f99', 6);
  circle(ctx, x, y, r); fillStroke(ctx, col, 12);
  for (let i = 0; i < 12; i++) { const a = i / 12 * TAU - Math.PI / 2; line(ctx, x + Math.cos(a) * r * .8, y + Math.sin(a) * r * .8, x + Math.cos(a) * r * .93, y + Math.sin(a) * r * .93, i % 3 ? 5 : 9, '#221c22'); }
  const a = frac * TAU - Math.PI / 2; line(ctx, x, y, x + Math.cos(a) * r * .72, y + Math.sin(a) * r * .72, 12, '#e0392f'); circle(ctx, x, y, 16); ctx.fillStyle = '#221c22'; ctx.fill();
}
function trophy(ctx, x, y, s) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.beginPath(); ctx.moveTo(-90, -120); ctx.lineTo(90, -120); ctx.quadraticCurveTo(90, 20, 0, 50); ctx.quadraticCurveTo(-90, 20, -90, -120); ctx.closePath(); fillStroke(ctx, '#ffd23a', 9);
  rrect(ctx, -20, 48, 40, 60, 6); fillStroke(ctx, '#ffd23a', 8); rrect(ctx, -70, 104, 140, 36, 10); fillStroke(ctx, '#e0a91a', 8);
  ctx.beginPath(); ctx.arc(-92, -70, 38, Math.PI * .5, Math.PI * 1.5); fillStroke(ctx, null, 9, '#e0a91a'); ctx.beginPath(); ctx.arc(92, -70, 38, -Math.PI * .5, Math.PI * .5); fillStroke(ctx, null, 9, '#e0a91a'); ctx.restore();
}
function beltIcon(ctx, x, y, s, col = '#ffd23a') {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rrect(ctx, -380, -60, 760, 120, 30); fillStroke(ctx, '#2a2733', 9);
  ctx.beginPath(); ctx.ellipse(0, 0, 190, 110, 0, 0, TAU); fillStroke(ctx, col, 10); ctx.beginPath(); ctx.ellipse(0, 0, 130, 70, 0, 0, TAU); fillStroke(ctx, '#e0a91a', 6); star5(ctx, 0, 0, 44, 0, '#fff'); ctx.restore();
}
const pk = (lt, t0, d = .3) => kf(lt, [[t0, 0], [t0 + d, 1, backOut]]);
const glow = (ctx, y, col = 'rgba(255,255,255,.25)') => { const g = ctx.createRadialGradient(CX, y, 40, CX, y, 800); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); };
const labelsIn = (ctx, lt, arr) => (arr || []).forEach(([s, x, y, sz, c1, c2, at]) => banner(ctx, s, x, y, sz, kf(lt, [[at || .15, 0], [(at || .15) + .28, 1]]), c1, c2));

const SCENE = {
  // stakes on frame 1: big text + cage door slam (+ optional stamp)
  hook(ctx, lt, t, p, S) {
    if (p.loopEnd) lt = lt + .6;
    const slam = .18, st = p.stamp ? (p.loopEnd ? .2 : CUE(p.stamp.cue) - S.start) : 9;
    const sk = lt > slam && lt < slam + .5 ? shake(t * 3, 34 * Math.exp(-(lt - slam) * 7), 1, 1) : [0, 0];
    const cam = { x: 540 + sk[0], y: 1000 + sk[1], z: 1 + lt * .05, r: 0 };
    cageScene(ctx, cam, t, lt < slam ? lerp(.12, 1, easeIn(clamp(lt / slam))) : 1, { a: p.a, b: p.b });
    scr(ctx); const pulse = 1 + Math.sin(t * 5) * .012, ys = p.ys || [330, 490, 650];
    p.lines.forEach(([s, c], i) => { ctx.save(); ctx.translate(CX, ys[i]); ctx.scale(pulse, pulse); text(ctx, s, 0, 0, (p.sizes || [])[i] || 150, c || '#fff', '#000', 26, 'Poppins', 700); ctx.restore(); });
    if (p.stamp) { const k = kf(lt, [[st, 0], [st + .14, 1]]); if (k > 0) drawStamp(ctx, p.stamp.text, CX, 1020, p.stamp.size || 230, -.12, p.stamp.col || '#d8312b', k); }
    if (!p.loopEnd) flash(ctx, lt > slam && lt < slam + .07 ? .6 : p.stamp && lt > st + .12 && lt < st + .2 ? .5 : 0);
  },
  // one fighter huge, name banners
  closeup(ctx, lt, t, p) {
    const cam = { x: 540, y: 1000, z: 1 + lt * .05, r: 0 };
    arena(ctx, cam, t, { ex: p.ex }); applyCam(ctx, cam, 1); drawOctagon(ctx, 540, 1560, 1000, 330, 800, 'back');
    const side = p.side || 1, x = CX + side * 130;
    const arms = p.pose === 'victory' ? { L: [2.6 + Math.sin(t * 8) * .1, .3], R: [2.6, .3] } : p.pose === 'point' ? { L: guardArms(t).L, R: [2.2, .1] } : guardArms(t);
    drawStick(ctx, mkF(p.col || '#e0392f', { x, y: 1900, s: p.s || 1150, armLen: 1.2, shades: p.shades, bob: Math.sin(t * 7) * .004, legs: { L: [.22, -.08], R: [.22, -.08] }, arms,
      face: p.face || { eyes: p.pose === 'victory' ? 'happy' : 'normal', mouth: p.pose === 'victory' ? 'grin' : 'teeth', browAng: .4, look: [-.7 * side, 0] } }));
    if (p.iris !== false) { const r = kf(lt, [[0, 1500], [1.2, 620, easeOut]]); ctx.save(); ident(ctx); ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.arc(x, 980, r, 0, TAU, true); ctx.fillStyle = 'rgba(4,2,3,.78)'; ctx.fill('evenodd'); ctx.restore(); }
    scr(ctx); labelsIn(ctx, lt, p.labels);
  },
  // two fighters, one finishes the other. kind: punch | knee | kick | sub
  fight(ctx, lt, t, p, S) {
    let hit = CUE(p.hit) - S.start; if (p.poster) { hit = 0; lt = .3 + lt * .04; }   // poster: the impact frozen in slow motion (frame one)
    const k = p.kind || 'punch', sr = lt - hit, FY = 1440;
    const since = sr < 0 ? sr : sr < .7 ? sr * .35 : .245 + (sr - .7);   // slow motion just after the hit
    const sk = since > 0 && since < .6 ? shake(t * 3, 30 * Math.exp(-since * 6), 1, 1) : [0, 0];
    const run = clamp(lt / Math.max(hit, .3)), cam = { x: lerp(560, 660, run) + sk[0], y: 1060 + sk[1], z: lerp(1.0, .93, run), r: 0 };
    arena(ctx, cam, t, { ex: 1.2, armsP: .3 }); applyCam(ctx, cam, 1); drawOctagon(ctx, 640, 1460, 900, 290, 700, 'back');
    const down = since > 0, throwP = clamp(since / .35);
    const lean = down ? 1.45 * Math.pow(throwP, 1.5) : -.06 * Math.sin(t * 3), lift = down ? Math.sin(Math.min(1, throwP) * Math.PI) * (k === 'sub' ? 0 : 170) : 0;
    const bx = 780, bdizzy = since > .2;
    const bFace = bdizzy ? { eyes: 'spiral', mouth: 'o', brow: false } : lt > hit - .35 ? { eyes: 'wide', mouth: 'o', browAng: -.35, browUp: 1 } : { eyes: 'normal', mouth: 'teeth', browAng: .4, look: [-.7, 0] };
    drawStick(ctx, mkF(p.b || '#2f63c9', { x: bx + (down ? throwP * 90 : 0), y: FY + (down ? 60 : 0) - lift, s: p.bs || 700, lean, armLen: 1.2, legs: { L: [.22, -.08], R: [.22, -.08] },
      arms: down ? { L: [1.6 + Math.sin(t * 16) * .4, -.1], R: [.9, -.2] } : guardArms(t, 1), face: bFace, t }));
    const ax = lt < hit ? lerp(250, 540, easeIn(run)) : 540 + Math.min(1, since * 2) * 20;
    const air = k === 'knee' ? Math.sin(clamp(lt / hit) * Math.PI * .5) * 150 * (since > 0 ? Math.max(0, 1 - since * 4) : 1) : 0;
    const win = since > .45, punch = since > -.12 && since < .2;
    drawStick(ctx, mkF(p.a || '#e0392f', { x: ax, y: FY + 6 - air, s: p.as || 740, lean: k === 'kick' && since > -.25 && since < .5 ? -.42 * clamp((since + .25) / .2) : lt < hit ? (k === 'knee' ? .22 : .12) : (since < .3 ? .2 : 0), armLen: 1.2, legs: win ? { L: [.35, -.1], R: [.35, -.1] } : k === 'kick' && since > -.25 && since < .7 ? { L: [.12, -.05], R: [lerp(.3, 2.75, clamp((since + .25) / .25)) - (since > .35 ? (since - .35) * 4 : 0), -.15] } : { L: [.3, -.1], R: [.2, -.1] },
      arms: win ? { L: [2.7 + Math.sin(t * 9) * .1, .3], R: [2.7, .3] } : punch && k !== 'knee' && k !== 'kick' ? { L: guardArms(t).L, R: { ik: [.82, -.6], bend: 1 } } : guardArms(t),
      face: win ? { eyes: 'happy', mouth: 'grin', browUp: 1 } : { eyes: 'squint', mouth: 'teeth', browAng: .3 } }));
    drawOctagon(ctx, 640, 1460, 900, 290, 700, 'front', { frontA: .3, rail: false });
    if (down) { const kk = since, hx = bx + 600; puff(ctx, hx - 100, FY - 20, 150 * (1 + kk * 1.2), t, '#efe3cf', 4, clamp(1 - kk * 1.1)); if (kk < .4) burst(ctx, bx - 30 + (k === 'kick' ? 60 : 0), FY - (k === 'kick' ? 560 : 300), (k === 'kick' ? 170 : 260) * easeOut(kk / .4) + 50, 12, '#ffd23a', 5);
      if (bdizzy) for (let i = 0; i < 3; i++) star5(ctx, bx + 340 + Math.cos(t * 5 + i * 2.1) * 110, FY - 360 + Math.sin(t * 5 + i * 2.1) * 36, 34, t * 3 + i); }
    if (sr > -.5 && sr < 0) { applyCam(ctx, cam, 1); motionLines(ctx, ax + 60, FY - 420, 260, 7, -1, 3); }
    if (sr >= 0 && sr < .1) { ctx.save(); ident(ctx); ctx.globalCompositeOperation = 'difference'; ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, W, H); ctx.restore(); }
    flash(ctx, sr > .1 && sr < .2 ? .6 : 0);
    if (sr > 0 && sr < .7) { ctx.save(); ident(ctx); ctx.fillStyle = 'rgba(0,0,0,.35)'; ctx.fillRect(0, 0, W, 150); ctx.fillRect(0, H - 150, W, 150); ctx.restore(); }
    scr(ctx); labelsIn(ctx, lt, p.labels);
    if (p.pop) { const kk = pk(lt, hit + .05, .25); if (kk > 0) { ctx.save(); ctx.translate(CX, p.popY || 560); ctx.scale(kk, kk); ctx.rotate(-.05); text(ctx, p.pop, 0, 0, p.popSize || 150, p.popCol || '#ffd23a', '#000', 26, 'Poppins', 700); ctx.restore(); } }
    if (p.lines) { const ys = p.ys || [330, 520, 680]; p.lines.forEach(([s2, c], i) => { ctx.save(); ctx.translate(CX, ys[i]); text(ctx, s2, 0, 0, (p.sizes || [])[i] || 150, c || '#fff', '#000', 26, 'Poppins', 700); ctx.restore(); }); }
    if (k === 'sub' && since > .5) [0, .35].forEach((d, i) => { const q = since - .5 - d; if (q > 0 && q < .5) { ctx.save(); ctx.globalAlpha = 1 - q / .5; text(ctx, 'tap', 800 + i * 40, 900 - q * 90, 80, '#fff', '#000', 12, 'Poppins', 700); ctx.restore(); } });
  },
  // big number / words on a burst, optional icon + character
  stat(ctx, lt, t, p) {
    scr(ctx); bgTheme(ctx, p.theme, t, p.cy || 900);
    (p.lines || []).forEach(([s, y, sz, c, o], i) => { const k = pk(lt, (o != null ? o : .05 + i * .18), .28); if (k > 0) { ctx.save(); ctx.translate(CX, y); ctx.scale(k, k); text(ctx, s, 0, 0, sz, c || '#fff', '#000', sz * .18, 'Poppins', 700); ctx.restore(); } });
    if (p.icon) { const k = pk(lt, .1, .35), [ix, iy, is] = p.iconAt || [CX, 1200, 1]; if (k > 0) { ctx.save(); ctx.translate(ix, iy); ctx.scale(k, k); ctx.translate(-ix, -iy); if (p.icon === 'trophy') trophy(ctx, ix, iy, 2.2 * is); else if (p.icon === 'belt') beltIcon(ctx, ix, iy, 1.1 * is); else if (p.icon === 'glove') drawGloveIcon(ctx, ix, iy, 3 * is); else if (p.icon === 'globe') drawGlobe(ctx, ix, iy, 300 * is, t); ctx.restore(); } }
    if (p.char) { const c = p.char, w = c.at != null && lt > c.at; drawStick(ctx, mkF(c.col || '#e0392f', { x: c.x || 140, y: c.y || 1820, s: c.s || 700, shades: c.shades, shadow: false, arms: w ? { L: [2.6, .3], R: [2.6, .3] } : POSE.idle.arms, face: { eyes: w ? 'happy' : (c.eyes || 'wide'), mouth: w ? 'grin' : (c.mouth || 'o'), look: [.9, -.4] } })); }
    flash(ctx, clamp(1 - lt * 8) * (p.flash == null ? .5 : p.flash));
  },
  // stopwatch runs and freezes on a number of seconds
  clock(ctx, lt, t, p, S) {
    const end = CUE(p.stop) - S.start, v = p.value, run = lt >= end ? v : kf(lt, [[.05, 0], [end, v, easeIn]]);
    scr(ctx); grad(ctx, p.bg1 || '#14123a', p.bg2 || '#3a1f6e'); drawStars(ctx, t, 60, 4);
    const sh = lt > end && lt < end + .5 ? shake(t * 3, 22 * Math.exp(-(lt - end) * 8), 1, 1) : [0, 0];
    ctx.save(); ctx.translate(sh[0], sh[1]); stopwatch(ctx, CX, 720, 280, (run % 60) / 60);
    text(ctx, p.mmss ? Math.floor(run / 60) + ':' + String(Math.floor(run % 60)).padStart(2, '0') : run.toFixed(p.dec == null ? 0 : p.dec) + (p.unit || 's'), CX, 1140, 170, lt >= end ? (p.col || '#ffd23a') : '#fff', '#000', 30, 'Poppins', 700); ctx.restore();
    if (p.title) banner(ctx, p.title, CX, 250, 66, kf(lt, [[.1, 0], [.4, 1]]), '#fff', '#221c22');
    if (p.sub) banner(ctx, p.sub, CX, 1480, 54, kf(lt, [[end, 0], [end + .3, 1]]), '#ffd23a', '#221c22');
    flash(ctx, lt > end && lt < end + .08 ? .7 : 0);
  },
  // counting number
  counter(ctx, lt, t, p, S) {
    const b = CUE(p.land) - S.start, a = .1, n = p.value, fmt = p.fmt || (x => Math.round(x).toLocaleString('en-US'));
    scr(ctx); bgTheme(ctx, p.theme || 'green', t, 900);
    const cnt = lt >= b ? n : kf(lt, [[a, 0], [b, n, easeOut]]), k = pk(lt, 0, .25);
    ctx.save(); ctx.translate(CX, 440); ctx.scale(k, k); rrect(ctx, -430, -110, 860, 220, 46); fillStroke(ctx, '#fff', 12, p.dark || '#1f7a3d'); text(ctx, (p.prefix || '') + fmt(cnt) + (p.suffix || ''), 0, 6, p.size || 100, p.dark || '#1f7a3d', p.dark || '#1f7a3d', 0, 'Poppins', 700); ctx.restore();
    if (p.icon === 'cash') { const m = Math.floor(clamp((lt - a) / (b - a)) * 15); for (let i = 0; i < m; i++) { const q = clamp((lt - a - i * (b - a) / 15) / .12); drawCashStack(ctx, CX + (i % 2 ? 8 : -8), 1560 - i * 70 - (1 - q) * 110, 420, 66); } }
    else { const bars = 7; for (let i = 0; i < bars; i++) { const h = 120 + i * 130 * clamp((lt - a) / (b - a)), x = 190 + i * 100; rrect(ctx, x - 36, 1640 - h, 72, h, 12); fillStroke(ctx, i % 2 ? '#ffd23a' : '#fff', 8); } }
    banner(ctx, p.label, CX, 640, 58, kf(lt, [[b - .05, 0], [b + .15, 1]]), '#ffd23a', '#221c22');
    drawStick(ctx, suit(p.col || '#f2b52a', { x: 130, y: 1800, s: 640, shadow: false, arms: lt > b ? { L: [2.6, .3], R: [2.6, .3] } : POSE.idle.arms, face: { eyes: lt > b ? 'happy' : 'wide', mouth: lt > b ? 'grin' : 'o', look: [.9, -.5] } }));
    if (lt > b) { for (let i = 0; i < 10; i++) { const q = lt - b - i * .04; if (q > 0) drawCoin(ctx, 90 + (i * 83) % 800, -40 + q * 1100 * (.7 + (i % 3) * .2), 34, t * 6 + i); } flash(ctx, clamp(1 - (lt - b) * 9) * .5); }
  },
  // calendar card + two reacting suits or fighters
  calendar(ctx, lt, t, p) {
    scr(ctx); bgTheme(ctx, p.theme || 'gold', t, 900);
    drawCalendar(ctx, CX, p.y || 520, p.cs || 1.7, p.year, kf(lt, [[0, 0], [.35, 1]]), p.sub || '');
    const hi = kf(lt, [[.3, 0], [.7, 1]]);
    (p.chars || []).forEach((c, i) => drawStick(ctx, (c.suit ? suit : mkF)(c.col, { tie: c.tie || '#fff', x: c.x, y: 1760, s: c.s || 800, shadow: false, shades: c.shades, armLen: 1.15, arms: i % 2 ? { L: { ik: [-.3 * hi - .1, -.6], bend: -1 }, R: [.3, -.2] } : { R: { ik: [.3 * hi + .1, -.6], bend: 1 }, L: [.3, -.2] }, face: { eyes: hi > .5 ? 'happy' : 'normal', mouth: 'grin' } })));
    scr(ctx); labelsIn(ctx, lt, p.labels);
  },
  // TV with cheering crowd / any fighters inside
  tv(ctx, lt, t, p) {
    const cam = { x: 540, y: 960, z: 1 + lt * .05, r: 0 }; applyCam(ctx, cam, .4); grad(ctx, THEMES[p.theme || 'purple'][0], THEMES[p.theme || 'purple'][1]); applyCam(ctx, cam, 1);
    const inside = (c, w, h) => { c.fillStyle = '#ffe9c8'; c.fillRect(-w / 2, -h / 2, w, h); c.fillStyle = '#b08968'; c.fillRect(-w / 2, 150, w, 200);
      (p.inside || [['#2f63c9', -200], ['#f2b52a', 30], ['#3fa35b', 230]]).forEach(([col, x], i) => drawStick(c, mkF(col, { x, y: 300, s: 380, shadow: false, arms: { L: [1.4 + Math.sin(t * 7 + i) * .8, -.2], R: [1.4 - Math.sin(t * 7 + i) * .8, -.2] }, legs: { L: [.25, -.1], R: [.25, -.1] }, face: { eyes: 'happy', mouth: 'grin' } }))); };
    drawTV(ctx, CX, 860, 800, 620, inside);
    const on = Math.floor(t * 2) % 2; rrect(ctx, 100, 450, 190, 66, 33); fillStroke(ctx, '#fff', 6); circle(ctx, 142, 483, 14); ctx.fillStyle = on ? '#e0192f' : '#8a1020'; ctx.fill(); text(ctx, p.tag || 'LIVE', 224, 486, 38, '#e0192f', '#e0192f', 0, 'Poppins', 700);
    scr(ctx); if (p.year) drawCalendar(ctx, CX, 270, .7, p.year, kf(lt, [[.1, 0], [.45, 1]])); labelsIn(ctx, lt, p.labels || [[p.text || '', CX, 1190, 72, '#fff', '#7a2cc8', .2]]);
  },
  // winner celebrates in a lit arena
  crowd(ctx, lt, t, p) {
    const cam = { x: 540 + handheld(t, 3)[0], y: 1000, z: 1.02 + lt * .04, r: 0 };
    arena(ctx, cam, t, { blur: 0, ex: 1.6, armsP: .5 }); applyCam(ctx, cam, 1); drawOctagon(ctx, 540, 1560, 1000, 330, 800, 'back');
    drawStick(ctx, mkF(p.col || '#e0392f', { x: CX + 80, y: 1850, s: p.s || 1000, shades: p.shades, armLen: 1.15, bob: Math.sin(t * 6) * .01, arms: { L: [2.7 + Math.sin(t * 9) * .12, .3], R: [2.7 - Math.sin(t * 9) * .12, .3] }, legs: { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: 'happy', mouth: 'grin', browUp: 1 } }));
    scr(ctx); flashes(ctx, t, 16, 3, 1); confetti(ctx, t, 50, 6, -100, 2200); labelsIn(ctx, lt, p.labels); flash(ctx, clamp(1 - lt * 8) * .4);
  },
  // two fighters facing off, VS in the middle
  versus(ctx, lt, t, p) {
    const cam = { x: 540, y: 1000, z: 1 + lt * .04, r: 0 }; arena(ctx, cam, t, { ex: .8 }); applyCam(ctx, cam, 1); drawOctagon(ctx, 540, 1560, 1000, 330, 800, 'back');
    const slide = easeOut(clamp(lt / .3));
    drawStick(ctx, mkF(p.a || '#2f63c9', { x: lerp(-200, 250, slide), y: 1560, s: 720, armLen: 1.15, arms: guardArms(t), legs: { L: [.25, -.1], R: [.25, -.1] }, face: { eyes: 'squint', mouth: 'teeth', browAng: .4, look: [1, 0] } }));
    drawStick(ctx, mkF(p.b || '#e0392f', { x: lerp(1300, 730, slide), y: 1560, s: 720, armLen: 1.15, arms: guardArms(t, 2), legs: { L: [.25, -.1], R: [.25, -.1] }, face: { eyes: 'squint', mouth: 'teeth', browAng: .4, look: [-1, 0] } }));
    scr(ctx); const v = pk(lt, .2, .25); if (v > 0) { ctx.save(); ctx.translate(CX, 780); ctx.scale(v, v); text(ctx, 'VS', 0, 0, 170, '#ffd23a', '#000', 34, 'Poppins', 700); ctx.restore(); }
    labelsIn(ctx, lt, p.labels);
  },
  // headline facts popping in on cue (pill rows)
  list(ctx, lt, t, p, S) {
    scr(ctx); bgTheme(ctx, p.theme || 'blue', t, 800);
    if (p.title) banner(ctx, p.title, CX, 250, 66, kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    (p.rows || []).forEach(([s, cue, col], i) => { const at = cue == null ? .25 + i * .5 : CUE(cue) - S.start - .05, k = kf(lt, [[at, 0], [at + .3, 1, backOut]]); if (k > 0) { ctx.save(); ctx.translate(CX + (1 - k) * 600, 560 + i * 260); rrect(ctx, -400, -90, 800, 180, 50); fillStroke(ctx, '#fff', 12, col || '#221c22'); text(ctx, s, 0, 6, 74, col || '#221c22', col || '#221c22', 0, 'Poppins', 700); ctx.restore(); } });
    if (p.char) drawStick(ctx, mkF(p.char.col, { x: p.char.x || 150, y: 1860, s: p.char.s || 700, shades: p.char.shades, shadow: false, arms: POSE.idle.arms, face: { eyes: 'happy', mouth: 'grin' } }));
    flash(ctx, clamp(1 - lt * 8) * .4);
  },
  // speech bubble from a suited / fighter character
  quote(ctx, lt, t, p) {
    const cam = { x: 540, y: 960, z: 1 + lt * .05, r: 0 }; applyCam(ctx, cam, .4); grad(ctx, THEMES[p.theme || 'blue'][0], THEMES[p.theme || 'blue'][1]); applyCam(ctx, cam, 1);
    const c = p.char || {}; drawStick(ctx, (c.suit ? suit : mkF)(c.col || '#e0392f', { tie: c.tie || '#fff', x: CX, y: 1850, s: 1000, shades: c.shades, armLen: 1.1, bob: Math.sin(t * 8) * .006, arms: { L: [.3, -.2], R: [2.3 + Math.sin(t * 8) * .1, .1] }, face: { eyes: 'normal', mouth: 'teeth', browAng: .3 } }));
    scr(ctx); const k = pk(lt, .2, .3); if (k > 0) { ctx.save(); ctx.translate(CX, 560); ctx.scale(k, k); rrect(ctx, -420, -190, 840, 380, 60); fillStroke(ctx, '#fff', 12); (p.quote || []).forEach((s, i, a) => text(ctx, s, 0, (i - (a.length - 1) / 2) * 120, p.qsize || 92, '#221c22', '#221c22', 0, 'Poppins', 700)); ctx.restore(); }
    labelsIn(ctx, lt, p.labels);
  },

  // end card: the debate question, then LIKE / FOLLOW / SHARE / COMMENT on their spoken words, then TOMORROW
  cta(ctx, lt, t, p, S) {
    scr(ctx); bgTheme(ctx, 'red', t, 700); scr(ctx);
    const pg = pk(lt, 0, .3); if (pg > 0) { ctx.save(); ctx.translate(CX, 150); ctx.scale(pg, pg); rrect(ctx, -330, -58, 660, 116, 30); fillStroke(ctx, '#d8312b', 8, '#ffd23a'); text(ctx, 'MMA IN 30 SECONDS', 0, 4, 52, '#fff', '#fff', 0, 'Poppins', 700); ctx.restore(); }
    if (p.q) { const k = pk(lt, .1, .3); if (k > 0) { ctx.save(); ctx.translate(CX, 340); ctx.scale(k, k); rrect(ctx, -420, -100, 840, 200, 36); fillStroke(ctx, '#fff', 8, '#ffd23a'); p.q.forEach((s2, i, arr) => text(ctx, s2, 0, (i - (arr.length - 1) / 2) * 72, 58, '#221c22', '#221c22', 0, 'Poppins', 700)); ctx.restore(); } }
    const items = [['LIKE', 'like', '#2f63c9'], ['FOLLOW', 'follow', '#d8312b'], ['SHARE', 'share', '#ef7d3a'], ['COMMENT', 'comment', '#3fa35b']];
    items.forEach(([lab, w, col], i) => {
      let at; try { at = wt(w, -1) - S.start - .05; } catch (e) { at = .6 + i * .4; }
      const k = kf(lt, [[at, 0], [at + .25, 1, backOut]]); if (k <= 0) return;
      const y = 580 + i * 165, on = lt > at + .3;
      ctx.save(); ctx.translate(CX, y); ctx.scale(k, k);
      rrect(ctx, -320, -64, 640, 128, 64); fillStroke(ctx, on ? col : '#fff', 9, '#0b0607');
      circle(ctx, -245, 0, 46); fillStroke(ctx, on ? '#fff' : col, 7, '#0b0607');
      const ic = on ? col : '#fff';
      if (lab === 'LIKE') { rrect(ctx, -268, -8, 44, 38, 8); fillStroke(ctx, ic, 5, '#0b0607'); rrect(ctx, -256, -34, 20, 32, 8); fillStroke(ctx, ic, 5, '#0b0607'); }
      else if (lab === 'FOLLOW') { line(ctx, -245, -24, -245, 24, 11, '#0b0607'); line(ctx, -269, 0, -221, 0, 11, '#0b0607'); }
      else if (lab === 'SHARE') { line(ctx, -268, 16, -224, -18, 9, '#0b0607'); line(ctx, -224, -18, -246, -22, 9, '#0b0607'); line(ctx, -224, -18, -228, 4, 9, '#0b0607'); }
      else { rrect(ctx, -275, -22, 60, 40, 12); fillStroke(ctx, ic, 5, '#0b0607'); }
      text(ctx, lab, 40, 5, 66, on ? '#fff' : '#221c22', '#221c22', 0, 'Poppins', 700);
      ctx.restore();
      if (lt > at + .25 && lt < at + .8) { const q = (lt - at - .25) / .55; ctx.save(); ctx.globalAlpha = 1 - q; circle(ctx, CX + 220, y + 18, 36 + q * 100); ctx.lineWidth = 7; ctx.strokeStyle = '#ffd23a'; ctx.stroke(); ctx.restore(); }
    });
    { let at; try { at = wt('tomorrow', -1) - S.start - .05; } catch (e) { at = 2.5; } banner(ctx, 'NEW REEL TOMORROW', CX, 1450, 54, kf(lt, [[at, 0], [at + .3, 1]]), '#ffd23a', '#221c22'); }
    drawStick(ctx, mkF('#d8312b', { x: 880, y: 1800, s: 340, shadow: false, arms: { L: POSE.idle.arms.L, R: [2.6 + Math.sin(t * 9) * .35, .2] }, face: { eyes: 'happy', mouth: 'grin' } }));
  },
  // win-streak / record counter races up, then shatters on cue
  streak(ctx, lt, t, p, S) {
    const b = CUE(p.land) - S.start, br = p.break ? CUE(p.break) - S.start : 99;
    scr(ctx); bgTheme(ctx, p.theme || 'gold', t, 760); scr(ctx);
    const v = lt >= b ? p.value : kf(lt, [[.05, 0], [b, p.value, easeIn]]), str = (p.prefix || '') + Math.round(v) + (p.suffix || ''), sz = p.size || 330, col = p.col || '#ffd23a';
    const drawNum = () => text(ctx, str, 0, 0, sz, col, '#000', sz * .12, 'Poppins', 700);
    if (lt < br) {
      const sk = lt > b && lt < b + .4 ? shake(t * 3, 18 * Math.exp(-(lt - b) * 8), 1, 2) : [0, 0];
      ctx.save(); ctx.translate(CX + sk[0], 720 + sk[1]); const pu = 1 + .06 * Math.exp(-Math.max(0, lt - b) * 6) * (lt > b ? 1 : 0); ctx.scale(pu, pu); drawNum(); ctx.restore();
      if (lt > br - .5 && br < 99) { const q = (lt - (br - .5)) / .5; ctx.save(); ctx.translate(CX, 720); ctx.strokeStyle = '#fff'; ctx.lineWidth = 6; ctx.globalAlpha = q; const Rn = rng(9); for (let i = 0; i < 6; i++) { ctx.beginPath(); let x = 0, y = 0; ctx.moveTo(x, y); for (let j = 0; j < 4; j++) { x += (Rn() - .5) * 260 * q; y += (Rn() - .5) * 200 * q; ctx.lineTo(x, y); } ctx.stroke(); } ctx.restore(); }
    } else {
      const q = lt - br, Rn = rng(31), cols = 5, rows = 3, w = sz * 1.6, h = sz * 1.1;
      for (let i = 0; i < cols; i++) for (let j = 0; j < rows; j++) for (let tri = 0; tri < 2; tri++) {
        const x0 = -w / 2 + i * w / cols, y0 = -h / 2 + j * h / rows, cw = w / cols, ch = h / rows;
        const pts = tri ? [[x0, y0], [x0 + cw, y0], [x0, y0 + ch]] : [[x0 + cw, y0], [x0 + cw, y0 + ch], [x0, y0 + ch]];
        const cx = (pts[0][0] + pts[1][0] + pts[2][0]) / 3, cy = (pts[0][1] + pts[1][1] + pts[2][1]) / 3, sp = 700 + Rn() * 900, rot = (Rn() - .5) * 8;
        ctx.save(); ctx.translate(CX + cx + cx / w * sp * q * 2, 720 + cy + cy / h * sp * q - 300 * q + 1800 * q * q); ctx.rotate(rot * q); ctx.translate(-cx, -cy);
        ctx.beginPath(); pts.forEach(([x, y], k2) => k2 ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath(); ctx.clip(); drawNum(); ctx.restore();
      }
      flash(ctx, q < .08 ? .8 : 0);
      if (p.after) { const k = pk(lt, br + .1, .3); if (k > 0) { ctx.save(); ctx.translate(CX, 720); ctx.scale(k, k); ctx.rotate(-.06); text(ctx, p.after, 0, 0, 190, '#ff3b30', '#000', 28, 'Poppins', 700); ctx.restore(); } }
    }
    if (p.label) banner(ctx, p.label, CX, 1020, 60, kf(lt, [[.15, 0], [.45, 1]]), '#ffd23a', '#221c22');
    if (p.title) banner(ctx, p.title, CX, 300, 60, kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
  },
  // split-screen tale of the tape
  tape(ctx, lt, t, p) {
    ident(ctx); const split = CX + Math.sin(lt * 2.2) * 30 * Math.exp(-lt * .6), sl = 120;
    const ga = ctx.createLinearGradient(0, 0, 0, H); ga.addColorStop(0, '#0a0304'); ga.addColorStop(1, mix(p.a || '#e0392f', '#000000', .55)); ctx.fillStyle = ga; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(split + sl, 0); ctx.lineTo(split - sl, H); ctx.lineTo(0, H); ctx.fill();
    const gb = ctx.createLinearGradient(0, 0, 0, H); gb.addColorStop(0, '#0a0704'); gb.addColorStop(1, mix(p.b || '#ffd23a', '#000000', .6)); ctx.fillStyle = gb; ctx.beginPath(); ctx.moveTo(W, 0); ctx.lineTo(split + sl, 0); ctx.lineTo(split - sl, H); ctx.lineTo(W, H); ctx.fill();
    line(ctx, split + sl, 0, split - sl, H, 14, '#ffd23a');
    scr(ctx); const inA = easeOut(clamp(lt / .35));
    drawStick(ctx, mkF(p.a || '#e0392f', { x: lerp(-200, 250, inA), y: 1000, s: 520, shadow: false, arms: guardArms(t), face: { eyes: 'squint', mouth: 'teeth', browAng: .4, look: [1, 0] } }));
    drawStick(ctx, mkF(p.b || '#ffd23a', { x: lerp(1300, 720, inA), y: 1000, s: 520, shadow: false, arms: guardArms(t, 2), face: { eyes: 'squint', mouth: 'teeth', browAng: .4, look: [-1, 0] } }));
    if (p.names) { banner(ctx, p.names[0], 250, 300, 50, kf(lt, [[.1, 0], [.4, 1]]), '#ffd23a', '#221c22'); banner(ctx, p.names[1], 720, 300, 50, kf(lt, [[.2, 0], [.5, 1]]), '#fff', '#221c22'); }
    const vs = pk(lt, .3, .25); if (vs > 0) { ctx.save(); ctx.translate(CX, 620); ctx.scale(vs, vs); text(ctx, 'VS', 0, 0, 130, '#ffd23a', '#000', 24, 'Poppins', 700); ctx.restore(); }
    (p.rows || []).forEach(([lab, va, vb], i) => { const k = kf(lt, [[.45 + i * .3, 0], [.75 + i * .3, 1, backOut]]); if (k <= 0) return; const y = 1080 + i * 0; ctx.save(); ctx.translate(CX, (p.rowY || 990) + i * 90); ctx.scale(k, k);
      rrect(ctx, -420, -40, 840, 80, 20); fillStroke(ctx, 'rgba(10,6,8,.85)', 5, '#ffd23a'); text(ctx, va, -270, 4, 44, '#fff', '#fff', 0); text(ctx, lab, 0, 4, 32, '#ffd23a', '#ffd23a', 0); text(ctx, vb, 270, 4, 44, '#fff', '#fff', 0); ctx.restore(); });
  },
  // NEW v2.1: gloves left on the canvas, the cage shrinks to one spotlight (optional hook text = poster frame)
  gloves(ctx, lt, t, p, S) {
    if (p.loopEnd) lt += .6;
    const cam = { x: 540, y: 1000, z: 1.06 + lt * .035, r: 0 };
    arena(ctx, cam, t, { ex: .7 }); applyCam(ctx, cam, 1); drawOctagon(ctx, 540, 1560, 1000, 330, 800, 'back');
    const drop = p.drop ? kf(lt, [[.15, 0], [.7, 1, easeOut]]) : 1, gy = 1420 - (1 - drop) * 520, gc = p.col || '#d8312b';
    ctx.save(); ctx.globalAlpha = .45; ellipse(ctx, 540, 1475, 230, 40, 0); ctx.fillStyle = '#000'; ctx.fill(); ctx.restore();
    drawGloveIcon(ctx, 450, gy, 1.9, -.5, gc); drawGloveIcon(ctx, 640, gy + 18, 1.9, .45, gc);
    if (p.drop && lt > .7 && lt < 1.3) puff(ctx, 540, 1470, 160 * (1 + (lt - .7) * 2), t, '#efe3cf', 4, clamp(1 - (lt - .7) * 1.7));
    drawOctagon(ctx, 540, 1560, 1000, 330, 800, 'front', { frontA: .3, rail: false });
    // the cage shrinks to a spotlight
    const r = p.lines ? (p.r || 470) : kf(lt, [[0, 1500], [p.irisT || 1.4, p.r || 470, easeOut]]), cx = 540 - (cam.z - 1) * 0, cy = 1330;
    ident(ctx); ctx.save(); ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.ellipse(cx - 60, cy, r, r * .82, 0, 0, TAU, true); ctx.fillStyle = 'rgba(3,1,2,.86)'; ctx.fill('evenodd'); ctx.restore();
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createLinearGradient(0, 0, 0, cy); g.addColorStop(0, 'rgba(255,225,160,.0)'); g.addColorStop(1, 'rgba(255,225,160,.16)');
    ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(cx - 140, 0); ctx.lineTo(cx + 20, 0); ctx.lineTo(cx - 60 + r * .9, cy); ctx.lineTo(cx - 60 - r * .9, cy); ctx.closePath(); ctx.fill(); ctx.restore();
    scr(ctx); const ys = p.ys || [330, 520, 680], pulse = 1 + Math.sin(t * 5) * .012;
    (p.lines || []).forEach(([s2, c], i) => { const k = 1; ctx.save(); ctx.translate(CX, ys[i]); ctx.scale(k * pulse, k * pulse); text(ctx, s2, 0, 0, (p.sizes || [])[i] || 150, c || '#fff', '#000', 26, 'Poppins', 700); ctx.restore(); });
    labelsIn(ctx, lt, p.labels);
  },
  // NEW v2.2: fight-time timeline. playhead races p.from -> p.to (seconds) landing on cue; marks + coloured segments
  timeline(ctx, lt, t, p, S) {
    scr(ctx); bgTheme(ctx, p.theme || 'red', t, 760);
    const b = CUE(p.land) - S.start, tot = p.total, v = lt >= b ? p.to : kf(lt, [[.1, p.from || 0], [b, p.to, easeIn]]);
    const x0 = 110, x1 = 850, y = 860, X = s => x0 + (x1 - x0) * s / tot;
    const mm = s => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0');
    if (p.title) banner(ctx, p.title, CX, 300, 60, kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    const sk = lt > b && lt < b + .45 ? shake(t * 3, 20 * Math.exp(-(lt - b) * 8), 1, 2) : [0, 0];
    ctx.save(); ctx.translate(sk[0], sk[1]);
    text(ctx, mm(v), CX, 600, 210, lt >= b ? (p.col || '#ffd23a') : '#fff', '#000', 30, 'Poppins', 700);
    rrect(ctx, x0 - 10, y - 34, x1 - x0 + 20, 68, 34); fillStroke(ctx, 'rgba(10,6,8,.9)', 6, '#ffd23a');
    (p.segs || [[0, tot, '#ffd23a']]).forEach(([a, c, col]) => { const e = Math.min(c, v); if (e > a) { rrect(ctx, X(a), y - 22, Math.max(4, X(e) - X(a)), 44, 22); ctx.fillStyle = col; ctx.fill(); } });
    (p.marks || []).forEach(([sec, lab, col], i) => { const on = v >= sec - .5; line(ctx, X(sec), y - 60, X(sec), y + 60, 6, on ? (col || '#fff') : 'rgba(255,255,255,.35)');
      const k = on ? 1 : .45; ctx.save(); ctx.globalAlpha = k; text(ctx, lab, Math.min(800, Math.max(160, X(sec))), y + (i % 2 ? -100 : 105), 40, col || '#fff', '#000', 8, 'Poppins', 700); ctx.restore(); });
    const px = X(v); circle(ctx, px, y, 30); fillStroke(ctx, '#fff', 7, '#0b0607');
    ctx.restore();
    if (lt > b && lt < b + .5) { ctx.save(); ctx.globalAlpha = 1 - (lt - b) / .5; circle(ctx, X(p.to), y, 30 + (lt - b) * 260); ctx.lineWidth = 8; ctx.strokeStyle = p.col || '#ffd23a'; ctx.stroke(); ctx.restore(); }
    if (p.after) { const k = pk(lt, b + .1, .3); if (k > 0) { ctx.save(); ctx.translate(CX, 1130); ctx.scale(k, k); ctx.rotate(-.05); text(ctx, p.after, 0, 0, p.afterSize || 110, p.afterCol || '#ff4d4d', '#000', 20, 'Poppins', 700); ctx.restore(); } }
    flash(ctx, lt > b && lt < b + .07 ? .6 : 0);
  },
  // NEW v2.4: flight route. dashed arc draws from A to B, jet with contrail, destination pin pulses on arrival
  route(ctx, lt, t, p, S) {
    scr(ctx); bgTheme(ctx, p.theme || 'blue', t, 900);
    ctx.save(); ctx.strokeStyle = 'rgba(255,210,58,.10)'; ctx.lineWidth = 2; for (let x = 60; x < 900; x += 90) { ctx.beginPath(); ctx.moveTo(x, 380); ctx.lineTo(x, 1480); ctx.stroke(); } for (let y = 380; y < 1500; y += 90) { ctx.beginPath(); ctx.moveTo(40, y); ctx.lineTo(900, y); ctx.stroke(); } ctx.restore();
    const A = p.from, B = p.to, C = [(A[0] + B[0]) / 2 + (p.bend || 260), (A[1] + B[1]) / 2], b = CUE(p.land) - S.start;
    const q = lt >= b ? 1 : kf(lt, [[.25, 0], [b, 1, ease]]), P = u => [(1 - u) * (1 - u) * A[0] + 2 * (1 - u) * u * C[0] + u * u * B[0], (1 - u) * (1 - u) * A[1] + 2 * (1 - u) * u * C[1] + u * u * B[1]];
    ctx.save(); ctx.setLineDash([22, 16]); ctx.lineDashOffset = -t * 60; ctx.lineWidth = 9; ctx.strokeStyle = '#ffd23a'; ctx.beginPath(); for (let i = 0; i <= 60; i++) { const u = q * i / 60, [x, y] = P(u); i ? ctx.lineTo(x, y) : ctx.moveTo(x, y); } ctx.stroke(); ctx.restore();
    const pin = (x, y, col, lab, k, pulse) => { if (pulse > 0) { ctx.save(); ctx.globalAlpha = 1 - pulse; circle(ctx, x, y, 30 + pulse * 140); ctx.lineWidth = 8; ctx.strokeStyle = col; ctx.stroke(); ctx.restore(); }
      circle(ctx, x, y, 30); fillStroke(ctx, col, 8, '#0b0607'); banner(ctx, lab, Math.min(760, Math.max(200, x)), y + (y > 1000 ? 90 : -90), 44, k, '#fff', '#221c22'); };
    pin(A[0], A[1], '#ff4d4d', p.fromLab, kf(lt, [[.05, 0], [.3, 1]]), 0);
    pin(B[0], B[1], '#ffd23a', p.toLab, kf(lt, [[b - .2, 0], [b + .1, 1]]), lt > b ? ((lt - b) % 1) : 0);
    if (q < 1) { const [x, y] = P(q), [x2, y2] = P(Math.min(1, q + .01)), ang = Math.atan2(y2 - y, x2 - x);
      for (let i = 1; i < 14; i++) { const [cx, cy] = P(Math.max(0, q - i * .012)); ctx.save(); ctx.globalAlpha = .5 * (1 - i / 14); circle(ctx, cx, cy, 14 - i * .6); ctx.fillStyle = '#fff'; ctx.fill(); ctx.restore(); }
      ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(2.4, 2.4); ctx.beginPath(); ctx.moveTo(44, 0); ctx.lineTo(-30, -9); ctx.lineTo(-30, 9); ctx.closePath(); fillStroke(ctx, '#fff', 5, '#0b0607');
      ctx.beginPath(); ctx.moveTo(8, 0); ctx.lineTo(-12, -40); ctx.lineTo(-22, -40); ctx.lineTo(-12, 0); ctx.lineTo(-22, 40); ctx.lineTo(-12, 40); ctx.closePath(); fillStroke(ctx, '#fff', 5, '#0b0607'); ctx.restore(); }
    if (p.title) banner(ctx, p.title, CX, 270, 60, kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.after) { const k = pk(lt, b + .1, .3); if (k > 0) { ctx.save(); ctx.translate(CX, p.afterY || 820); ctx.scale(k, k); ctx.rotate(-.05); text(ctx, p.after, 0, 0, p.afterSize || 120, p.afterCol || '#ffd23a', '#000', 22, 'Poppins', 700); ctx.restore(); } }
    flash(ctx, lt > b && lt < b + .07 ? .5 : 0);
  },
  // NEW v2.5: pay-per-view city. a night grid of houses switches on (TV glow) as the counter races to p.value
  homes(ctx, lt, t, p, S) {
    scr(ctx); const g0 = ctx.createLinearGradient(0, 0, 0, H); g0.addColorStop(0, '#05030a'); g0.addColorStop(1, '#1a0b12'); ctx.fillStyle = g0; ctx.fillRect(0, 0, W, H);
    for (let i = 0; i < 70; i++) { const x = (i * 137) % W, y = (i * 271) % 520; ctx.fillStyle = `rgba(255,255,255,${.25 + .25 * Math.sin(t * 2 + i)})`; ctx.fillRect(x, y, 3, 3); }
    const b = CUE(p.land) - S.start, q = lt >= b ? 1 : kf(lt, [[.1, 0], [b, 1, easeIn]]), v = Math.round(q * p.value);
    const cols = 6, rows = 6, R = rng(7), order = []; for (let i = 0; i < cols * rows; i++) order.push([R(), i]); order.sort((a, c) => a[0] - c[0]);
    const lit = new Set(order.slice(0, Math.floor(q * cols * rows)).map(o => o[1]));
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) { const i = r * cols + c, x = 130 + c * 138 + (r % 2) * 24, y = 640 + r * 110, on = lit.has(i), s = 1.25 + (r / rows) * .3;
      ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
      if (on) { const gl = ctx.createRadialGradient(0, 10, 4, 0, 10, 70); gl.addColorStop(0, 'rgba(255,200,90,.45)'); gl.addColorStop(1, 'rgba(255,200,90,0)'); ctx.fillStyle = gl; ctx.fillRect(-70, -60, 140, 140); }
      ctx.beginPath(); ctx.moveTo(-36, -6); ctx.lineTo(0, -38); ctx.lineTo(36, -6); ctx.closePath(); fillStroke(ctx, on ? '#d8312b' : '#2a1a20', 4, '#0b0607');
      rrect(ctx, -30, -8, 60, 46, 4); fillStroke(ctx, on ? '#3a2a30' : '#1c1218', 4, '#0b0607');
      rrect(ctx, -18, 2, 36, 24, 3); ctx.fillStyle = on ? (Math.sin(t * 9 + i) > -.6 ? '#ffd23a' : '#9fd0ff') : '#0e0a0c'; ctx.fill(); ctx.restore(); }
    const sk = lt > b && lt < b + .45 ? shake(t * 3, 18 * Math.exp(-(lt - b) * 8), 1, 2) : [0, 0];
    ctx.save(); ctx.translate(CX + sk[0], 440 + sk[1]); const pu = lt > b ? 1 + .08 * Math.exp(-(lt - b) * 6) : 1; ctx.scale(pu, pu);
    text(ctx, (p.prefix || '') + v.toLocaleString('en-US') + (p.suffix || ''), 0, 0, p.size || 140, lt >= b ? '#ffd23a' : '#fff', '#000', 24, 'Poppins', 700); ctx.restore();
    const im = b < .05; if (p.title) banner(ctx, p.title, CX, 270, 56, im ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.after) banner(ctx, p.after, CX, 560, 50, im ? 1 : kf(lt, [[b + .05, 0], [b + .35, 1]]), '#ffd23a', '#221c22');
    if (lt > b) flashes(ctx, t, 10, 4, 1);
    flash(ctx, b > .05 && lt > b && lt < b + .07 ? .55 : 0);
  },
  // NEW v2.6: slugfest. both fighters trade punches nonstop, impact bursts alternate heads, round tag ticks 1..n
  brawl(ctx, lt, t, p, S) {
    const per = p.per || .4, ph = Math.floor(lt / per), who = ph % 2, u = (lt % per) / per, dur = S.end - S.start;
    const sk = u < .3 ? shake(t * 3, 16 * (1 - u / .3), 1, 1) : [0, 0];
    const cam = { x: 540 + Math.sin(lt * 1.3) * 40 + sk[0], y: 1060 + sk[1], z: 1.02 + lt * .03, r: 0 };
    arena(ctx, cam, t, { ex: 1.4, armsP: .6 }); applyCam(ctx, cam, 1); drawOctagon(ctx, 540, 1460, 900, 290, 700, 'back');
    const FY = 1440, A = { x: 340, col: p.a || '#e0392f' }, B = { x: 700, col: p.b || '#2f63c9' };
    [A, B].forEach((f, i) => { const atk = i === who, hitme = !atk && u < .45, fl = i ? -1 : 1;
      drawStick(ctx, mkF(f.col, { x: f.x + (atk ? fl * 30 * Math.sin(u * Math.PI) : hitme ? -fl * 26 * (1 - u / .45) : 0), y: FY, s: 720, flip: fl, armLen: 1.2,
        lean: hitme ? -.12 * (1 - u / .45) : atk ? .1 : 0, legs: { L: [.3, -.1], R: [.2, -.1] },
        arms: atk && u < .45 ? { L: guardArms(t).L, R: { ik: [.82, -.6], bend: 1 } } : guardArms(t, i),
        face: hitme ? { eyes: 'squint', mouth: 'o', browAng: -.3 } : { eyes: 'squint', mouth: 'teeth', browAng: .4 } })); });
    drawOctagon(ctx, 540, 1460, 900, 290, 700, 'front', { frontA: .3, rail: false });
    if (u < .35) { const hx = who ? A.x + 20 : B.x - 20; burst(ctx, hx, FY - 560, 70 + 130 * easeOut(u / .35), 10, '#ffd23a', 4); }
    scr(ctx); if (p.rounds) { const r = Math.min(p.rounds, 1 + Math.floor(p.rounds * lt / Math.max(.5, dur))); banner(ctx, 'ROUND ' + r, CX, 300, 60, 1, r === p.rounds ? '#ff4d4d' : '#fff', '#221c22'); }
    labelsIn(ctx, lt, p.labels);
    if (p.pop) { const k = pk(lt, .1, .25); if (k > 0) { ctx.save(); ctx.translate(CX, p.popY || 520); ctx.scale(k, k); ctx.rotate(-.05); text(ctx, p.pop, 0, 0, p.popSize || 130, '#ffd23a', '#000', 24, 'Poppins', 700); ctx.restore(); } }
    if (p.lines) { const ys = p.ys || [330, 520]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 150, c || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // NEW v2.7: booking-room height chart. two fighters drawn to true scale against ruler lines, a scan line
  // measures each head, height + age tags pop with a camera flash (poster: everything already measured)
  lineup(ctx, lt, t, p, S) {
    if (p.poster) lt = 9;
    scr(ctx); const g0 = ctx.createLinearGradient(0, 0, 0, H); g0.addColorStop(0, '#0c0709'); g0.addColorStop(.6, '#1d0c10'); g0.addColorStop(1, '#2c0f12'); ctx.fillStyle = g0; ctx.fillRect(0, 0, W, H);
    const PPI = p.ppi || 11, FY = p.fy || 1480, Y = inch => FY - inch * PPI;
    const cone = ctx.createRadialGradient(CX, 300, 20, CX, 700, 900); cone.addColorStop(0, 'rgba(255,235,200,.22)'); cone.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = cone; ctx.fillRect(0, 0, W, H);
    for (let i = 48; i <= 90; i += 2) { const y = Y(i), major = i % 6 === 0; line(ctx, 0, y, W, y, major ? 4 : 2, major ? 'rgba(255,210,58,.38)' : 'rgba(255,255,255,.12)');
      if (major) text(ctx, Math.floor(i / 12) + "'" + (i % 12) + '"', 62, y - 20, 38, 'rgba(255,210,58,.75)', '#000', 6, 'Poppins', 700); }
    ctx.fillStyle = 'rgba(0,0,0,.55)'; ctx.fillRect(0, FY, W, H - FY);
    const F = p.fighters || [{ col: '#e0392f', h: 74, x: 270, tag: "6'2\"", age: 'AGE 43' }, { col: '#2f63c9', h: 80, x: 690, tag: "6'8\"", age: 'AGE 30' }];
    const scan = kf(lt, [[.35, 0], [1.25, 1]]), scanY = lerp(FY, Y(F.reduce((m, f) => Math.max(m, f.h), 0)) - 20, scan);
    F.forEach((f, i) => { const s = f.h * PPI / .955, inK = easeOut(clamp(lt / .4)), x = lerp(i ? W + 300 : -300, f.x, inK);
      drawStick(ctx, mkF(f.col, { x, y: FY, s, flip: i ? -1 : 1, shadow: false, legs: { L: [.05, -.02], R: [.05, -.02] }, arms: { L: [.15, -.05], R: [.15, -.05] },
        face: { eyes: i ? 'normal' : 'squint', mouth: i ? 'flat' : 'teeth', browAng: i ? 0 : .45, look: [i ? -1 : 1, 0] } })); });
    if (scan > 0 && scan < 1) { line(ctx, 0, scanY, W, scanY, 8, '#ff4d4d'); ctx.save(); ctx.globalAlpha = .25; ctx.fillStyle = '#ff4d4d'; ctx.fillRect(0, scanY, W, 40); ctx.restore(); }
    let fl = 0;
    F.forEach((f, i) => { const top = Y(f.h), hitT = .35 + .9 * (FY - top) / (FY - Y(Math.max(...F.map(q => q.h))) + 20), k = pk(lt, hitT, .25);
      if (lt > hitT) { line(ctx, f.x - 230, top, f.x + 230, top, 7, '#ffd23a'); if (lt < hitT + .12) fl = .35; }
      if (k > 0) { ctx.save(); ctx.translate(f.x, top - 62); ctx.scale(k, k); banner(ctx, f.tag, 0, 0, 58, 1, i ? '#fff' : '#ffd23a', '#221c22'); ctx.restore(); }
      const ka = pk(lt, (p.ageAt || 1.45) + i * .25, .28); if (ka > 0 && f.age) { ctx.save(); ctx.translate(f.x, FY - f.h * PPI * .42); ctx.scale(ka, ka); ctx.rotate(i ? .05 : -.05); banner(ctx, f.age, 0, 0, 62, 1, i ? '#fff' : '#ff4d4d', '#221c22'); ctx.restore(); } });
    if (p.after) { const k = pk(lt, p.afterAt || 2.0, .3); if (k > 0) { ctx.save(); ctx.translate(CX, p.afterY || 300); ctx.scale(k, k); ctx.rotate(-.04); text(ctx, p.after, 0, 0, p.afterSize || 110, p.afterCol || '#ffd23a', '#000', 22, 'Poppins', 700); ctx.restore(); } }
    if (p.title) banner(ctx, p.title, CX, 200, 56, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.lines) { const ys = p.ys || [220, 370]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, c || '#fff', '#000', 26, 'Poppins', 700)); }
    if (!p.poster) flash(ctx, fl);
  },
  // NEW v2.8: split-flap odds board. every character cell flips through random glyphs and settles left to right,
  // row by row; an optional rubber stamp slams across the board on a cue (poster: settled + stamped)
  board(ctx, lt, t, p, S) {
    if (p.poster) lt = 9;
    scr(ctx); const g0 = ctx.createLinearGradient(0, 0, 0, H); g0.addColorStop(0, '#07050a'); g0.addColorStop(1, '#2a0d10'); ctx.fillStyle = g0; ctx.fillRect(0, 0, W, H); atmo(ctx, t, .6);
    const rows = p.rows || [], cw = p.cw || 72, ch = cw * 1.45, gap = 8, y0 = p.y || 760, GL = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+-';
    const n = Math.max(...rows.map(r => r[0].length)), bw = n * (cw + gap) + 60, bh = rows.length * (ch + 26) + 40;
    rrect(ctx, CX - bw / 2, y0 - 40, bw, bh, 26); fillStroke(ctx, '#141118', 10, '#ffd23a');
    rows.forEach(([s, col], r) => { const sx = CX - (n * (cw + gap) - gap) / 2, y = y0 + r * (ch + 26);
      for (let i = 0; i < n; i++) { const c = s[i] || ' ', x = sx + i * (cw + gap), ts = (p.at0 != null ? p.at0 : .15) + r * (p.rowDelay || .45) + i * .06, done = lt >= ts;
        rrect(ctx, x, y, cw, ch, 8); ctx.fillStyle = '#231e27'; ctx.fill(); line(ctx, x, y + ch / 2, x + cw, y + ch / 2, 3, '#0a080c');
        if (lt < ts - .6) continue;
        const g = done ? c : GL[Math.floor(t * 20 + i * 7 + r * 13) % GL.length], sq = done ? 1 : Math.abs(Math.cos(t * 31 + i));
        if (g === ' ') continue; ctx.save(); ctx.translate(x + cw / 2, y + ch / 2 + 4); ctx.scale(1, Math.max(.15, sq));
        text(ctx, g, 0, 0, ch * .72, done ? (col || '#fff') : '#8d8794', '#000', 0, 'Poppins', 700); ctx.restore(); } });
    if (p.title) banner(ctx, p.title, CX, y0 - 120, 58, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.stamp) { const sa = p.poster ? 0 : CUE(p.stampAt) - S.start, q = clamp((lt - sa) / .18); if (lt >= sa) {
      const sk = lt - sa < .4 ? shake(t * 3, 22 * Math.exp(-(lt - sa) * 9), 1, 1) : [0, 0];
      ctx.save(); ctx.translate(CX + sk[0], (p.stampY || y0 + bh / 2 - 40) + sk[1]); ctx.rotate(-.18); const z = lerp(2.2, 1, easeOut(q)); ctx.scale(z, z); ctx.globalAlpha = Math.min(1, q * 1.5);
      rrect(ctx, -330, -95, 660, 190, 26); ctx.lineWidth = 16; ctx.strokeStyle = '#ff3b30'; ctx.stroke(); text(ctx, p.stamp, 0, 6, 120, '#ff3b30', 'rgba(0,0,0,.6)', 10, 'Poppins', 700); ctx.restore();
      if (!p.poster) flash(ctx, lt - sa < .07 ? .5 : 0); } }
    if (p.lines) { const ys = p.ys || [230, 380]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, c || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // NEW v2.9: the forbidden door. a riveted door with a red sign + padlock in a dark corridor; on p.open the lock
  // snaps off, the door swings toward camera in perspective, gold light floods out and a fighter walks through
  door(ctx, lt, t, p, S) {
    scr(ctx); ctx.fillStyle = '#060405'; ctx.fillRect(0, 0, W, H);
    const dx = CX - 270, dy = 520, dw = 540, dh = 920, ot = p.open ? CUE(p.open) - S.start : 1e9, o = p.poster ? 0 : easeOut(clamp((lt - ot) / .7));
    for (let i = 0; i < 9; i++) { const u = i / 8; line(ctx, lerp(-300, dx, u * 0) + 0, H - u * 260 + 0, dx + u * dw, dy + dh, 3, 'rgba(255,210,58,.08)'); line(ctx, W - (W - dx - dw) * 0 + 300 - 300 * u, H, dx + u * dw, dy + dh, 3, 'rgba(255,210,58,.08)'); }
    if (o > 0) { const g = ctx.createRadialGradient(CX, dy + dh * .5, 30, CX, dy + dh * .5, 1100); g.addColorStop(0, `rgba(255,214,110,${.85 * o})`); g.addColorStop(.35, `rgba(255,170,60,${.35 * o})`); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
      ctx.save(); ctx.globalAlpha = .25 * o; for (let i = 0; i < 9; i++) { const a = -Math.PI / 2 + (i - 4) * .22 + Math.sin(t + i) * .02; ctx.beginPath(); ctx.moveTo(CX, dy + dh); ctx.lineTo(CX + Math.cos(a - .05) * 2200, dy + dh + Math.sin(a - .05) * 2200); ctx.lineTo(CX + Math.cos(a + .05) * 2200, dy + dh + Math.sin(a + .05) * 2200); ctx.fillStyle = '#ffe9a8'; ctx.fill(); } ctx.restore();
      rrect(ctx, dx, dy, dw, dh, 4); ctx.fillStyle = `rgba(255,236,180,${o})`; ctx.fill(); }
    else { rrect(ctx, dx, dy, dw, dh, 4); ctx.fillStyle = '#120a0c'; ctx.fill(); }
    if (o > .3 && p.walk) { const wk = clamp((lt - ot - .35) / 1.6), s = lerp(300, 760, easeOut(wk));
      drawStick(ctx, mkF(p.walk, { x: CX, y: lerp(dy + dh - 20, 1560, easeOut(wk)), s, sil: wk < .5 ? '#2a1418' : undefined, shadow: false, legs: { L: [.12 + Math.sin(lt * 9) * .25, -.05], R: [.12 - Math.sin(lt * 9) * .25, -.05] }, arms: wk > .85 ? { L: [2.6, .3], R: [2.6, .3] } : guardArms(t), face: { eyes: 'squint', mouth: 'grin', browAng: .4 } })); }
    const a = o * 1.35, pw = dw * Math.cos(a), fl = Math.sin(a) * 120;
    ctx.beginPath(); ctx.moveTo(dx, dy); ctx.lineTo(dx + pw, dy - fl); ctx.lineTo(dx + pw, dy + dh + fl); ctx.lineTo(dx, dy + dh); ctx.closePath(); fillStroke(ctx, mix('#4a1418', '#000000', o * .5), 10, '#0b0607');
    if (pw > 60) { ctx.save(); ctx.transform(pw / dw, -fl / dw, 0, 1 + (2 * fl / dh) * 0, dx, dy); [[.5, .5]].forEach(() => {});
      for (let i = 0; i < 4; i++) for (let j = 0; j < 7; j++) { circle(ctx, 50 + i * 147, 50 + j * 136, 10); ctx.fillStyle = '#2a0a0d'; ctx.fill(); }
      if (p.sign) { rrect(ctx, 50, 230, dw - 100, 150, 20); fillStroke(ctx, '#d8312b', 10, '#0b0607'); text(ctx, p.sign, dw / 2, 310, 110, '#fff', '#0b0607', 12, 'Poppins', 700); }
      ctx.restore(); }
    const lk = p.poster ? 0 : clamp((lt - ot + .15) / .6), lx = dx + dw - 90, ly = dy + dh * .55 + lk * lk * 900;
    if (ly < H + 100) { ctx.save(); ctx.translate(lx, ly); ctx.rotate(lk * 2.5); ctx.beginPath(); ctx.arc(0, -40 - lk * 30, 38, Math.PI, 0); ctx.lineWidth = 16; ctx.strokeStyle = '#c9c2b8'; ctx.stroke(); rrect(ctx, -55, -40, 110, 95, 14); fillStroke(ctx, '#ffd23a', 8, '#0b0607'); circle(ctx, 0, 0, 10); ctx.fillStyle = '#0b0607'; ctx.fill(); ctx.restore(); }
    rrect(ctx, dx - 24, dy - 24, dw + 48, dh + 24, 8); ctx.lineWidth = 22; ctx.strokeStyle = '#ffd23a'; ctx.stroke();
    if (!p.poster && lt > ot && lt < ot + .08) flash(ctx, .6);
    labelsIn(ctx, lt, p.labels);
    if (p.after) { const k = pk(lt, ot + .5, .3); if (k > 0) { ctx.save(); ctx.translate(CX, p.afterY || 300); ctx.scale(k, k); ctx.rotate(-.04); text(ctx, p.after, 0, 0, p.afterSize || 100, p.afterCol || '#ffd23a', '#000', 22, 'Poppins', 700); ctx.restore(); } }
    if (p.lines) { const ys = p.ys || [230, 400]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, c || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // NEW v2.10: city skyline under a giant padlock. on p.crack the lock shatters into tumbling shards and
  // fireworks open over the towers; a round arena with a lit marquee sits in front (poster: lock intact)
  skyline(ctx, lt, t, p, S) {
    scr(ctx); const g0 = ctx.createLinearGradient(0, 0, 0, H); g0.addColorStop(0, '#05030a'); g0.addColorStop(.7, '#1f0a12'); g0.addColorStop(1, '#3a0f14'); ctx.fillStyle = g0; ctx.fillRect(0, 0, W, H);
    for (let i = 0; i < 80; i++) { const x = (i * 157) % W, y = (i * 293) % 700; ctx.fillStyle = `rgba(255,255,255,${.2 + .25 * Math.sin(t * 2 + i)})`; ctx.fillRect(x, y, 3, 3); }
    const ct = p.crack ? CUE(p.crack) - S.start : 1e9, c = p.poster ? 0 : clamp((lt - ct) / 1.2), open = lt >= ct && !p.poster;
    for (let i = 0; i < 3; i++) { const a = -Math.PI / 2 + Math.sin(t * .7 + i * 2) * .5; ctx.save(); ctx.globalAlpha = .12; ctx.beginPath(); ctx.moveTo(200 + i * 300, 1300); ctx.lineTo(200 + i * 300 + Math.cos(a - .06) * 1500, 1300 + Math.sin(a - .06) * 1500); ctx.lineTo(200 + i * 300 + Math.cos(a + .06) * 1500, 1300 + Math.sin(a + .06) * 1500); ctx.fillStyle = '#ffe9a8'; ctx.fill(); ctx.restore(); }
    if (open) for (let k = 0; k < 7; k++) { const tt = lt - ct - k * .35, cyc = ((tt % 1.6) + 1.6) % 1.6; if (tt < 0) continue; const R = rng(k * 31 + Math.floor(tt / 1.6) * 7), fx = 120 + R() * 760, fy = 250 + R() * 450, col = ['#ffd23a', '#ff4d4d', '#ffffff', '#ff8a3d'][k % 4];
      if (cyc < .3) { line(ctx, fx, 1100 - (1100 - fy) * cyc / .3, fx, 1100 - (1100 - fy) * cyc / .3 + 40, 5, col); continue; }
      const q = (cyc - .3) / 1.3; ctx.save(); ctx.globalAlpha = 1 - q; for (let s = 0; s < 18; s++) { const a = s / 18 * Math.PI * 2, r = 40 + 190 * easeOut(q); circle(ctx, fx + Math.cos(a) * r, fy + Math.sin(a) * r + q * q * 60, 7); ctx.fillStyle = col; ctx.fill(); } ctx.restore(); }
    const R = rng(5); let x = -20; while (x < W + 40) { const bw = 60 + R() * 90, bh = 260 + R() * 420 + (Math.abs(x - 470) < 90 ? 260 : 0), top = 1300 - bh;
      ctx.fillStyle = '#0d080c'; ctx.fillRect(x, top, bw - 6, bh + 400);
      if (Math.abs(x - 470) < 90) { ctx.beginPath(); ctx.moveTo(x + bw / 2 - 30, top); ctx.lineTo(x + bw / 2, top - 160); ctx.lineTo(x + bw / 2 + 30 - 6, top); ctx.fill(); }
      for (let wy = top + 24; wy < 1290; wy += 34) for (let wx = x + 12; wx < x + bw - 20; wx += 22) { const on = R() > (open ? .25 : .62); if (on) { ctx.fillStyle = open ? '#ffd23a' : 'rgba(255,210,120,.55)'; ctx.fillRect(wx, wy, 9, 14); } }
      x += bw; }
    const ay = p.arenaY || 1450; ctx.beginPath(); ctx.ellipse(CX, ay, 420, 70, 0, 0, Math.PI * 2); ctx.fillStyle = '#1a0d12'; ctx.fill(); ctx.fillStyle = '#1a0d12'; ctx.fillRect(CX - 420, ay, 840, 260); ctx.beginPath(); ctx.ellipse(CX, ay + 260, 420, 70, 0, 0, Math.PI); ctx.fill();
    ctx.beginPath(); ctx.ellipse(CX, ay, 420, 70, 0, 0, Math.PI * 2); ctx.lineWidth = 8; ctx.strokeStyle = open ? '#ffd23a' : '#5a2a30'; ctx.stroke();
    if (p.marquee) { rrect(ctx, CX - 300, ay + 70, 600, 110, 16); fillStroke(ctx, '#0b0607', 8, open ? '#ffd23a' : '#7a3a40');
      for (let i = 0; i < 24; i++) { circle(ctx, CX - 290 + i * 25.2, ay + 70, 6); ctx.fillStyle = open && Math.sin(t * 12 + i) > 0 ? '#ffd23a' : '#4a2a2e'; ctx.fill(); }
      text(ctx, p.marquee, CX, ay + 128, 56, open || p.poster ? '#ffd23a' : '#a77', '#000', 6, 'Poppins', 700); }
    const lx = CX, ly = p.lockY || 640, ls = p.lockS || 1.6;
    if (!open || c < 1) { ctx.save(); ctx.translate(lx, ly); ctx.scale(ls, ls);
      if (!open) { ctx.beginPath(); ctx.arc(0, -90, 75, Math.PI, 0); ctx.lineWidth = 34; ctx.strokeStyle = '#c9c2b8'; ctx.stroke(); rrect(ctx, -120, -95, 240, 200, 28); fillStroke(ctx, '#ffd23a', 10, '#0b0607'); circle(ctx, 0, -10, 20); ctx.fillStyle = '#0b0607'; ctx.fill(); ctx.fillRect(-7, -5, 14, 50);
        if (p.lockText) text(ctx, p.lockText, 0, 70, 44, '#0b0607', '#ffd23a', 0, 'Poppins', 700); }
      else { const Rs = rng(11); for (let s = 0; s < 14; s++) { const a = Rs() * Math.PI * 2, v = 300 + Rs() * 500, sx = Math.cos(a) * v * c, sy = Math.sin(a) * v * c + 900 * c * c; ctx.save(); ctx.translate(sx, sy); ctx.rotate(c * (Rs() * 10 - 5)); ctx.globalAlpha = 1 - c;
          ctx.beginPath(); ctx.moveTo(-30, -20); ctx.lineTo(25 + Rs() * 20, -25); ctx.lineTo(10, 30); ctx.closePath(); fillStroke(ctx, s % 3 ? '#ffd23a' : '#c9c2b8', 5, '#0b0607'); ctx.restore(); } }
      ctx.restore(); }
    if (open && lt - ct < .08) flash(ctx, .7);
    if (open && lt - ct < .5) { const sk = shake(t * 3, 20 * Math.exp(-(lt - ct) * 8), 1, 1); ctx.translate(sk[0], sk[1]); }
    labelsIn(ctx, lt, p.labels);
    if (p.after) { const k = pk(lt, ct + .2, .3); if (k > 0 && open) { ctx.save(); ctx.translate(CX, p.afterY || 640); ctx.scale(k, k); ctx.rotate(-.04); text(ctx, p.after, 0, 0, p.afterSize || 150, p.afterCol || '#ffd23a', '#000', 26, 'Poppins', 700); ctx.restore(); } }
    if (p.title) banner(ctx, p.title, CX, 200, 58, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.lines) { const ys = p.ys || [220, 380]; p.lines.forEach(([s2, cc], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, cc || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // NEW v2.11: journey map with camera follow. a tall world (land / strait / land), pins pop as the traveller
  // arrives on each cue, the dashed path draws behind him, he walks on land and rides a bobbing boat at sea;
  // the camera pans to keep him framed (poster: zoomed out, whole route drawn)
  journey(ctx, lt, t, p, S) {
    const st = p.stops, WH = 2900, SEA = p.sea || [1470, 1640];
    const arr = st.map(s => s[3] == null ? -1 : (s[3] === 0 ? 0 : CUE(s[3]) - S.start));
    let seg = st.length - 2, u = 1;
    if (!p.poster) { seg = 0; u = 0; for (let i = 1; i < st.length; i++) { if (lt < arr[i]) { seg = i - 1; const a0 = Math.max(arr[i - 1], arr[i] - (p.travel || 2.2)); u = clamp((lt - a0) / (arr[i] - a0)); break; } seg = i - 1; u = 1; } }
    const P = (i, q) => { const [x0, y0] = st[i], [x1, y1] = st[i + 1]; return [lerp(x0, x1, q), lerp(y0, y1, q)]; };
    const [hx, hy] = P(seg, ease(u));
    ident(ctx); ctx.fillStyle = '#07050a'; ctx.fillRect(0, 0, W, H);
    let z = 1, camY = clamp(hy - 980, 0, WH - H); if (p.poster) { z = p.pz || .58; camY = 0; }
    scr(ctx); ctx.save(); if (p.poster) { ctx.translate(CX - CX * z, p.py || 250); ctx.scale(z, z); } else ctx.translate(0, -camY);
    const land = (y0, y1, seed) => { const R = rng(seed); ctx.beginPath(); ctx.moveTo(-1300, y0); for (let x = -1300; x <= W + 1300; x += 60) ctx.lineTo(x, y0 + (R() - .5) * 50); ctx.lineTo(W + 1300, y1); ctx.lineTo(-1300, y1); ctx.closePath(); };
    land(SEA[0], -200, 3); ctx.fillStyle = '#2a1418'; ctx.fill(); land(SEA[1], WH + 200, 9); ctx.fillStyle = '#3a1a12'; ctx.fill();
    ctx.fillStyle = '#0c1d2b'; ctx.fillRect(-1300, SEA[0] + 20, W + 2600, SEA[1] - SEA[0] - 20);
    for (let r = 0; r < 4; r++) { ctx.beginPath(); for (let x = -1300; x <= W + 1300; x += 20) ctx.lineTo(x, SEA[0] + 50 + r * 38 + Math.sin(x * .03 + t * 3 + r) * 8); ctx.lineWidth = 4; ctx.strokeStyle = 'rgba(120,190,220,.35)'; ctx.stroke(); }
    const R2 = rng(4); for (let i = 0; i < 60; i++) { const x = R2() * W, y = R2() * WH; if (y > SEA[0] - 10 && y < SEA[1] + 10) continue; circle(ctx, x, y, 3 + R2() * 4); ctx.fillStyle = 'rgba(255,210,58,.08)'; ctx.fill(); }
    if (p.regions) p.regions.forEach(([s2, x, y]) => text(ctx, s2, x, y, 70, 'rgba(255,255,255,.14)', 'rgba(0,0,0,0)', 0, 'Poppins', 700));
    ctx.setLineDash([26, 20]); ctx.beginPath(); ctx.moveTo(st[0][0], st[0][1]); for (let i = 0; i < seg; i++) ctx.lineTo(st[i + 1][0], st[i + 1][1]); ctx.lineTo(hx, hy); ctx.lineWidth = 12; ctx.strokeStyle = '#ffd23a'; ctx.stroke(); ctx.setLineDash([]);
    st.forEach(([x, y, lab], i) => { const reached = i <= seg || (i === seg + 1 && u >= 1); if (!reached) return; const k = p.poster ? 1 : (i === 0 ? 1 : pk(lt, arr[i], .3)), pulse = i === seg + (u >= 1 ? 1 : 0) && !p.poster ? 1 + .25 * Math.sin(t * 8) : 1;
      circle(ctx, x, y, 22 * pulse); fillStroke(ctx, i === st.length - 1 ? '#ffd23a' : '#ff4d4d', 7, '#0b0607');
      if (k > 0) { ctx.save(); ctx.translate(x, y + (p.poster ? 60 / z : 78)); ctx.scale(k / (p.poster ? z * 1.25 : 1), k / (p.poster ? z * 1.25 : 1)); banner(ctx, lab, 0, 0, 54, 1, i === st.length - 1 ? '#ffd23a' : '#fff', '#221c22'); ctx.restore(); } });
    if (!p.poster) { const boat = st[seg + 1] && st[seg + 1][4] === 'boat' && u < 1 && u > 0;
      if (boat) { ctx.save(); ctx.translate(hx, hy + Math.sin(t * 5) * 8); ctx.rotate(Math.sin(t * 4) * .08); ctx.beginPath(); ctx.moveTo(-80, -10); ctx.lineTo(80, -10); ctx.lineTo(55, 30); ctx.lineTo(-55, 30); ctx.closePath(); fillStroke(ctx, '#e0392f', 7, '#0b0607'); ctx.restore();
        drawStick(ctx, mkF(p.col || '#2f63c9', { x: hx, y: hy - 8 + Math.sin(t * 5) * 8, s: 220, shadow: false, legs: { L: [.1, -.05], R: [.1, -.05] }, arms: { L: [.6, -.3], R: [.6, -.3] }, face: { eyes: 'squint', mouth: 'flat', browAng: .3 } })); }
      else drawStick(ctx, mkF(p.col || '#2f63c9', { x: hx, y: hy + 10, s: 240, shadow: false, flip: st[seg + 1] && st[seg + 1][0] < st[seg][0] ? -1 : 1, legs: u > 0 && u < 1 ? { L: [.12 + Math.sin(lt * 12) * .35, -.05], R: [.12 - Math.sin(lt * 12) * .35, -.05] } : { L: [.12, -.05], R: [.12, -.05] }, arms: guardArms(t), face: { eyes: 'squint', mouth: 'teeth', browAng: .4 } })); }
    ctx.restore();
    labelsIn(ctx, lt, p.labels);
    if (p.title) banner(ctx, p.title, CX, 200, 58, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.lines) { const ys = p.ys || [220, 380]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, c || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // NEW v2.12: mechanical odometer. groups of digit wheels roll (with motion smear) and lock onto a value,
  // left group first; brass housing, unit labels under each group, a gold lock-in flash per group
  odometer(ctx, lt, t, p, S) {
    if (p.poster) lt = 9;
    scr(ctx); bgTheme(ctx, p.theme || 'red', t, 860);
    const parts = p.parts || [[23, 2, 'YEARS'], [243, 3, 'DAYS']], cw = p.cw || 120, ch = cw * 1.5, gap = 10, ggap = 70, y = p.y || 820;
    const nd = parts.reduce((a, q) => a + q[1], 0), tw = nd * (cw + gap) + (parts.length - 1) * ggap - gap; let x = CX - tw / 2;
    rrect(ctx, CX - tw / 2 - 40, y - ch / 2 - 40, tw + 80, ch + 80, 30); fillStroke(ctx, '#2a2024', 12, '#ffd23a');
    const land = p.land ? CUE(p.land) - S.start : 1.6;
    parts.forEach(([val, dg, lab], gi) => { const gEnd = land - (parts.length - 1 - gi) * .35, gx = x;
      const str = String(val).padStart(dg, '0');
      for (let d = 0; d < dg; d++) { const target = +str[d], spins = 3 + (dg - d), q = clamp((lt - .1) / Math.max(.2, gEnd - .1)), e = 1 - Math.pow(1 - q, 3), pos = (target + spins * 10) * e, frac = pos % 1, cur = Math.floor(pos) % 10, nxt = (cur + 1) % 10, moving = q < 1;
        ctx.save(); rrect(ctx, x, y - ch / 2, cw, ch, 12); ctx.fillStyle = '#f4efe6'; ctx.fill(); ctx.clip();
        const off = moving ? frac * ch : 0; ctx.save(); if (moving && (1 - e) > .05) ctx.filter = `blur(${Math.min(6, 14 * (1 - e))}px)`;
        text(ctx, String(cur), x + cw / 2, y + 8 - off, ch * .78, '#1a1216', '#1a1216', 0, 'Poppins', 700); text(ctx, String(nxt), x + cw / 2, y + 8 - off + ch, ch * .78, '#1a1216', '#1a1216', 0, 'Poppins', 700); ctx.restore();
        const sh = ctx.createLinearGradient(0, y - ch / 2, 0, y + ch / 2); sh.addColorStop(0, 'rgba(0,0,0,.45)'); sh.addColorStop(.25, 'rgba(0,0,0,0)'); sh.addColorStop(.75, 'rgba(0,0,0,0)'); sh.addColorStop(1, 'rgba(0,0,0,.45)'); ctx.fillStyle = sh; ctx.fillRect(x, y - ch / 2, cw, ch);
        ctx.restore(); rrect(ctx, x, y - ch / 2, cw, ch, 12); ctx.lineWidth = 6; ctx.strokeStyle = '#0b0607'; ctx.stroke(); x += cw + gap; }
      const gw = dg * (cw + gap) - gap, k = pk(lt, gEnd, .3);
      if (k > 0) { ctx.save(); ctx.translate(gx + gw / 2, y + ch / 2 + 90); ctx.scale(k, k); banner(ctx, lab, 0, 0, 52, 1, '#ffd23a', '#221c22'); ctx.restore(); }
      if (lt > gEnd && lt < gEnd + .3) { ctx.save(); ctx.globalAlpha = 1 - (lt - gEnd) / .3; rrect(ctx, gx - 8, y - ch / 2 - 8, gw + 16, ch + 16, 16); ctx.lineWidth = 14; ctx.strokeStyle = '#ffd23a'; ctx.stroke(); ctx.restore(); }
      x += ggap - gap; });
    if (p.title) banner(ctx, p.title, CX, p.titleY || 520, 60, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.after) { const k = pk(lt, land + .15, .3); if (k > 0) { ctx.save(); ctx.translate(CX, p.afterY || 1140); ctx.scale(k, k); ctx.rotate(-.04); text(ctx, p.after, 0, 0, p.afterSize || 90, p.afterCol || '#ffd23a', '#000', 18, 'Poppins', 700); ctx.restore(); } }
    if (p.lines) { const ys = p.ys || [230, 380]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, c || '#fff', '#000', 26, 'Poppins', 700)); }
    if (!p.poster && lt > land && lt < land + .07) flash(ctx, .5);
  },
  // NEW v2.13: hot mic. a stage microphone in a spotlight, equalizer bars pumping either side, a speech
  // bubble whose words are censor bars, a BLEEP stamp on cue and BOOs drifting up (poster: all shown)
  mic(ctx, lt, t, p, S) {
    if (p.poster) lt = 9;
    scr(ctx); const g0 = ctx.createLinearGradient(0, 0, 0, H); g0.addColorStop(0, '#08040a'); g0.addColorStop(1, '#2a0b0f'); ctx.fillStyle = g0; ctx.fillRect(0, 0, W, H);
    const sp = ctx.createRadialGradient(CX, 1000, 40, CX, 1000, 700); sp.addColorStop(0, 'rgba(255,236,190,.28)'); sp.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = sp; ctx.fillRect(0, 0, W, H);
    const bt = p.bleep != null ? (p.poster ? 0 : CUE(p.bleep) - S.start) : 1e9, loud = lt > bt ? 1 : .55;
    for (let side = -1; side <= 1; side += 2) for (let i = 0; i < 7; i++) { const h = 40 + (90 + i * 22) * loud * (.5 + .5 * Math.abs(Math.sin(t * (7 + i) + i * 1.7))), x = CX + side * (230 + i * 52);
      rrect(ctx, x - 18, 1000 - h, 36, h * 2, 14); ctx.fillStyle = i < 3 ? '#ffd23a' : i < 5 ? '#ff8a3d' : '#ff3b30'; ctx.fill(); }
    ctx.save(); ctx.translate(CX, 1060); ctx.rotate(Math.sin(t * 1.6) * .04);
    rrect(ctx, -34, 40, 68, 380, 30); fillStroke(ctx, '#1d1a20', 8, '#0b0607'); rrect(ctx, -46, 10, 92, 50, 12); fillStroke(ctx, '#3a3540', 8, '#0b0607');
    circle(ctx, 0, -90, 120); fillStroke(ctx, '#bdb7c4', 10, '#0b0607');
    ctx.save(); circle(ctx, 0, -90, 112); ctx.clip(); for (let k = -130; k < 130; k += 22) { line(ctx, k, -220, k + 60, 40, 4, 'rgba(40,36,48,.55)'); line(ctx, k, -220, k - 60, 40, 4, 'rgba(40,36,48,.55)'); } ctx.restore();
    ctx.beginPath(); ctx.arc(-40, -140, 30, Math.PI * 1.1, Math.PI * 1.6); ctx.lineWidth = 10; ctx.strokeStyle = 'rgba(255,255,255,.6)'; ctx.stroke(); ctx.restore();
    const kb = p.poster ? 1 : pk(lt, .15, .3);
    if (kb > 0) { ctx.save(); ctx.translate(CX, 560); ctx.scale(kb, kb); rrect(ctx, -400, -130, 800, 260, 50); fillStroke(ctx, '#fff', 12, '#0b0607');
      ctx.beginPath(); ctx.moveTo(-40, 125); ctx.lineTo(10, 210); ctx.lineTo(60, 125); ctx.closePath(); ctx.fillStyle = '#fff'; ctx.fill();
      const words = p.words || [3, 2, 4, 3, 2, 3], R = rng(9); let x = -350, y = -60, n = 0;
      words.forEach((len, i) => { const w = len * 38, shown = p.poster || lt > .3 + i * .22; if (x + w > 350) { x = -350; y += 90; } if (shown) { rrect(ctx, x, y - 30, w, 60, 12); ctx.fillStyle = '#0b0607'; ctx.fill(); if (R() > .55) text(ctx, '#@!', x + w / 2, y + 4, 40, '#ff4d4d', '#ff4d4d', 0, 'Poppins', 700); } x += w + 22; n++; });
      ctx.restore(); }
    if (lt >= bt) { const q = clamp((lt - bt) / .18), sk = lt - bt < .4 ? shake(t * 3, 20 * Math.exp(-(lt - bt) * 9), 1, 1) : [0, 0];
      ctx.save(); ctx.translate(CX + 10 + sk[0], 620 + sk[1]); ctx.rotate(-.14); const z = lerp(2.2, 1, easeOut(q)); ctx.scale(z, z); ctx.globalAlpha = Math.min(1, q * 1.5);
      rrect(ctx, -300, -90, 600, 180, 26); ctx.lineWidth = 16; ctx.strokeStyle = '#ff3b30'; ctx.stroke(); ctx.fillStyle = 'rgba(255,59,48,.15)'; ctx.fill(); text(ctx, p.stamp || 'BLEEP!', 0, 8, 120, '#ff3b30', 'rgba(0,0,0,.6)', 10, 'Poppins', 700); ctx.restore();
      if (!p.poster && lt - bt < .07) flash(ctx, .5); }
    if (lt > bt) for (let i = 0; i < 8; i++) { const q = ((lt - bt) * .6 + i * .13) % 1, x = 120 + (i * 137) % 760, y = 1700 - q * 900; ctx.save(); ctx.globalAlpha = Math.sin(q * Math.PI); text(ctx, 'BOO', x, y, 56 + (i % 3) * 14, '#ff8a3d', '#000', 10, 'Poppins', 700); ctx.restore(); }
    labelsIn(ctx, lt, p.labels);
    if (p.title) banner(ctx, p.title, CX, 300, 58, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.lines) { const ys = p.ys || [200, 340]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 130, c || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // NEW v2.14: the unbeaten wall. a grid of result tiles lights up one by one; on p.smash a jagged crack
  // runs through it and every tile drops with gravity and spin (poster: full wall with the crack already in it)
  wall(ctx, lt, t, p, S) {
    scr(ctx); bgTheme(ctx, p.theme || 'red', t, 860);
    const tiles = p.tiles || [], cols = p.cols || 5, TS = p.ts || 1, tw = 150 * TS, th = 120 * TS, gx = 18 * TS, gy = 18 * TS, rows = Math.ceil(tiles.length / cols);
    const x0 = CX - (cols * tw + (cols - 1) * gx) / 2, y0 = p.y || 600, fe = p.fill ? CUE(p.fill) - S.start : -1, sm = p.smash ? CUE(p.smash) - S.start : 1e9;
    const R = rng(21), drops = tiles.map(() => [R() * .35, (R() - .5) * 500, (R() - .5) * 8]);
    tiles.forEach((lab, i) => { const c = i % cols, r = Math.floor(i / cols), x = x0 + c * (tw + gx), y = y0 + r * (th + gy);
      const on = p.poster || fe < 0 || lt > .1 + (fe - .1) * i / tiles.length; let dx = 0, dy = 0, rot = 0;
      const q = lt - sm - drops[i][0]; if (q > 0 && !p.poster) { dx = drops[i][1] * q; dy = 2400 * q * q - 200 * q; rot = drops[i][2] * q; }
      ctx.save(); ctx.translate(x + tw / 2 + dx, y + th / 2 + dy); ctx.rotate(rot);
      rrect(ctx, -tw / 2, -th / 2, tw, th, 16); fillStroke(ctx, on ? (lab === 'W' ? '#ffd23a' : '#9a8f9e') : '#2a2024', 8, '#0b0607');
      if (on) text(ctx, lab, 0, 6 * TS, (lab.length > 1 ? 52 : 74) * TS, '#1a1216', '#1a1216', 0, 'Poppins', 700); ctx.restore(); });
    if (p.poster || (lt > sm - .05 && lt < sm + .35)) { const k = p.poster ? 1 : clamp((lt - sm + .05) / .12), H2 = rows * (th + gy), Rc = rng(3);
      ctx.save(); ctx.globalAlpha = p.poster ? 1 : 1 - clamp((lt - sm - .15) / .2); ctx.beginPath(); let cx = CX + 40, cy = y0 - 30; ctx.moveTo(cx, cy);
      for (let i = 0; i < 9; i++) { cx += (Rc() - .5) * 160; cy += (H2 + 60) / 9; if (i / 9 > k) break; ctx.lineTo(cx, cy); }
      ctx.lineWidth = 16; ctx.strokeStyle = '#0b0607'; ctx.stroke(); ctx.lineWidth = 6; ctx.strokeStyle = '#ff3b30'; ctx.stroke(); ctx.restore(); }
    if (!p.poster && lt > sm && lt < sm + .07) flash(ctx, .6);
    if (!p.poster && lt > sm && lt < sm + .5) { const sk = shake(t * 3, 22 * Math.exp(-(lt - sm) * 8), 1, 1); ctx.translate(sk[0], sk[1]); }
    if (p.title) banner(ctx, p.title, CX, y0 - 110, 58, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.after) { const k = pk(lt, sm + .3, .3); if (k > 0) { ctx.save(); ctx.translate(CX, p.afterY || 860); ctx.scale(k, k); ctx.rotate(-.05); text(ctx, p.after, 0, 0, p.afterSize || 150, p.afterCol || '#ffd23a', '#000', 26, 'Poppins', 700); ctx.restore(); } }
    if (p.lines) { const ys = p.ys || [220, 370]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, c || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // NEW v2.15: the blueprint. black drafting paper with a faint gold grid; ideas draw themselves as hand-inked
  // line art (stroke progress by path length). p.sketches = [{kind:'moat'|'fence'|'ring'|'oct', x, y, s, at, x2 (cross cue), label}]
  // a red X strikes out rejected ideas with a SCRAPPED stamp; p.build (cue) turns the octagon solid: mat, mesh, gold glow
  blueprint(ctx, lt, t, p, S) {
    scr(ctx); const g = ctx.createRadialGradient(CX, 700, 80, CX, 800, 1100); g.addColorStop(0, '#231a12'); g.addColorStop(1, '#070506');
    ctx.fillStyle = g; ctx.fillRect(-400, -400, W + 800, H + 800);
    ctx.save(); ctx.strokeStyle = 'rgba(255,210,58,.07)'; ctx.lineWidth = 2; for (let x = -400; x < W + 400; x += 48) { ctx.beginPath(); ctx.moveTo(x, -400); ctx.lineTo(x, H + 400); ctx.stroke(); }
    for (let y = -400; y < H + 400; y += 48) { ctx.beginPath(); ctx.moveTo(-400, y); ctx.lineTo(W + 400, y); ctx.stroke(); } ctx.restore();
    const z = 1 + .035 * lt; ctx.translate(CX, 760); ctx.scale(z, z); ctx.translate(-CX, -760);
    const R = rng(7), J = () => (R() - .5) * 5;
    const poly = (pts, close) => { const o = pts.map(([x, y]) => [x + J(), y + J()]); if (close) o.push(o[0]); return o; };
    const plat = (w1, w2, d, y0 = 0) => [poly([[-w1, y0 - d], [w1, y0 - d], [w2, y0 + d], [-w2, y0 + d]], 1)];
    const wave = (rx, ry, n, amp) => { const o = []; for (let i = 0; i <= 96; i++) { const a = i / 96 * Math.PI * 2, r = 1 + amp * Math.sin(a * n); o.push([Math.cos(a) * rx * r, Math.sin(a) * ry * r]); } return [o]; };
    const gator = (x, y, f) => [poly([[x - 70 * f, y], [x - 20 * f, y - 16], [x + 50 * f, y - 10], [x + 80 * f, y - 2], [x + 50 * f, y + 4], [x - 20 * f, y + 10], [x - 70 * f, y]]),
      poly([[x + 10 * f, y - 4], [x + 18 * f, y + 4], [x + 26 * f, y - 4], [x + 34 * f, y + 4], [x + 42 * f, y - 4], [x + 50 * f, y + 4]]), poly([[x - 6 * f, y - 22], [x + 2 * f, y - 22]])];
    const posts = (pts, h) => pts.map(([x, y]) => poly([[x, y], [x, y - h]]));
    const octPts = (rx, ry) => Array.from({ length: 8 }, (_, i) => { const a = (i + .5) * Math.PI / 4; return [Math.cos(a) * rx, Math.sin(a) * ry]; });
    const SH = {
      moat: () => [...plat(90, 120, 40), ...posts([[-90, -40], [90, -40], [-120, 40], [120, 40]], 70), ...wave(250, 125, 9, .04), ...wave(200, 100, 7, .03), ...gator(-150, 95, 1), ...gator(140, -88, -1), ...gator(185, 70, -.8)],
      fence: () => { const b = [[-170, -50], [170, -50], [220, 60], [-220, 60]], o = [...plat(170, 220, 55, 5), ...posts(b, 150)];
        [50, 100, 150].forEach(h => o.push(poly([[-220, 60 - h], [220, 60 - h]]), poly([[-170, -50 - h], [-220, 60 - h]]), poly([[170, -50 - h], [220, 60 - h]])));
        [[-120, -130], [40, -150], [180, -120]].forEach(([x, y]) => o.push(poly([[x, y - 70], [x - 22, y - 20], [x + 10, y - 22], [x - 14, y + 30]]))); return o; },
      ring: () => { const b = [[-170, -50], [170, -50], [220, 60], [-220, 60]], o = [...plat(170, 220, 55, 5), ...posts(b, 160)];
        [55, 105, 150].forEach(h => o.push(poly([[-220, 60 - h], [220, 60 - h]], 0), poly([[-170, -50 - h], [170, -50 - h]]), poly([[-170, -50 - h], [-220, 60 - h]]), poly([[170, -50 - h], [220, 60 - h]]))); return o; },
      oct: () => { const f = octPts(250, 120), o = [poly(f, 1), ...posts(f, 170), poly(f.map(([x, y]) => [x, y - 170]), 1), poly(octPts(150, 72), 1)]; return o; }
    };
    const draw = (polys, k, w, col) => { let tot = 0; const L = polys.map(pl => { let s = 0; for (let i = 1; i < pl.length; i++) s += Math.hypot(pl[i][0] - pl[i - 1][0], pl[i][1] - pl[i - 1][1]); tot += s; return s; });
      let rem = k * tot; ctx.lineCap = ctx.lineJoin = 'round';
      polys.forEach((pl, j) => { if (rem <= 0) return; ctx.beginPath(); ctx.moveTo(pl[0][0], pl[0][1]); let left = Math.min(rem, L[j]);
        for (let i = 1; i < pl.length && left > 0; i++) { const d = Math.hypot(pl[i][0] - pl[i - 1][0], pl[i][1] - pl[i - 1][1]); if (d <= left) { ctx.lineTo(pl[i][0], pl[i][1]); left -= d; } else { const f = left / d; ctx.lineTo(pl[i - 1][0] + (pl[i][0] - pl[i - 1][0]) * f, pl[i - 1][1] + (pl[i][1] - pl[i - 1][1]) * f); left = 0; } }
        rem -= L[j]; ctx.lineWidth = w + 8; ctx.strokeStyle = 'rgba(0,0,0,.55)'; ctx.stroke(); ctx.lineWidth = w; ctx.strokeStyle = col; ctx.stroke(); }); };
    const bt = p.build != null ? CUE(p.build) - S.start : 1e9, bk = p.poster ? 0 : clamp((lt - bt) / .45);
    (p.sketches || []).forEach(sk => {
      const t0 = sk.at != null ? CUE(sk.at) - S.start : 0, k = p.poster ? 1 : clamp((lt - t0) / (sk.dur || 1.1)), polys = SH[sk.kind]();
      ctx.save(); ctx.translate(sk.x || CX, sk.y || 700); ctx.scale(sk.s || 1, sk.s || 1);
      if (sk.kind === 'oct' && bk > 0) { const f = octPts(250, 120); ctx.save(); ctx.globalAlpha = bk;
        ctx.beginPath(); f.forEach(([x, y], i) => i ? ctx.lineTo(x, y) : ctx.moveTo(x, y)); ctx.closePath(); const mg = ctx.createRadialGradient(0, 0, 10, 0, 0, 260); mg.addColorStop(0, '#3a2a1e'); mg.addColorStop(1, '#140d0a'); ctx.fillStyle = mg; ctx.fill();
        ctx.beginPath(); ctx.ellipse(0, 0, 110, 52, 0, 0, Math.PI * 2); ctx.strokeStyle = '#e0392f'; ctx.lineWidth = 6; ctx.stroke();
        for (let i = 0; i < 8; i++) { if (f[i][1] > 0) continue; const a = f[i], b = f[(i + 1) % 8]; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.lineTo(b[0], b[1] - 170); ctx.lineTo(a[0], a[1] - 170); ctx.closePath();
          ctx.save(); ctx.clip(); ctx.strokeStyle = 'rgba(255,210,58,.35)'; ctx.lineWidth = 2; for (let d = -400; d < 400; d += 16) { ctx.beginPath(); ctx.moveTo(d, -260); ctx.lineTo(d + 200, 60); ctx.stroke(); ctx.beginPath(); ctx.moveTo(d + 200, -260); ctx.lineTo(d, 60); ctx.stroke(); } ctx.restore(); }
        ctx.restore(); ctx.save(); ctx.globalAlpha = .5 * bk * (1 + .3 * Math.sin(t * 5)); ctx.shadowColor = '#ffd23a'; ctx.shadowBlur = 50; draw(polys, 1, 9, '#ffd23a'); ctx.restore(); }
      if (k > 0) { ctx.save(); ctx.globalAlpha = .9; draw(polys, k, 10, sk.kind === 'oct' ? '#ffd23a' : '#f3ead8'); ctx.restore(); }
      if (sk.label) { const lk = p.poster ? 1 : kf(lt - t0, [[.2, 0], [.5, 1]]); if (lk > 0) { ctx.save(); ctx.globalAlpha = lk; text(ctx, sk.label, 0, { moat: 175, fence: 115, ring: 115, oct: 120 }[sk.kind], 50, sk.kind === 'oct' ? '#ffd23a' : '#f3ead8', '#000', 12, 'Poppins', 700); ctx.restore(); } }
      if (sk.x2 != null) { const x0 = CUE(sk.x2) - S.start, xk = p.poster ? 1 : clamp((lt - x0) / .3);
        if (xk > 0) { draw([[[-250, -230], [250, 180]], [[250, -230], [-250, 180]]], xk, 22, '#ff3b30');
          const sp = p.poster ? 1 : pk(lt, x0 + .25, .25); if (sp > 0) { ctx.save(); ctx.translate(0, -20); ctx.rotate(-.12); ctx.scale(sp, sp); rrect(ctx, -170, -50, 340, 100, 14); ctx.fillStyle = 'rgba(10,6,6,.85)'; ctx.fill(); ctx.lineWidth = 8; ctx.strokeStyle = '#ff3b30'; ctx.stroke(); text(ctx, sk.stamp || 'SCRAPPED', 0, 4, 60, '#ff3b30', '#000', 0, 'Poppins', 700); ctx.restore(); } }
        if (!p.poster && lt > x0 + .25 && lt < x0 + .32) flash(ctx, .25); }
      ctx.restore(); });
    if (!p.poster && lt > bt && lt < bt + .08) flash(ctx, .55);
    ident(ctx);
    if (p.title) banner(ctx, p.title, CX, p.titleY || 150, 52, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.after) { const k = pk(lt, (p.afterAt != null ? CUE(p.afterAt) - S.start : bt + .3), .3); if (k > 0) { ctx.save(); ctx.translate(CX, p.afterY || 300); ctx.scale(k, k); text(ctx, p.after, 0, 0, p.afterSize || 120, '#ffd23a', '#000', 24, 'Poppins', 700); ctx.restore(); } }
    if (p.lines) { const ys = p.ys || [220, 370]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, c || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // NEW v2.16: the scale reveal. bars rise at their cues and the camera ZOOMS OUT to fit each new max, so earlier bars
  // shrink to specks (a pointer keeps tiny ones readable). gridlines squeeze together as the scale grows. p.bars=[[label,value,cue,year]]
  scale(ctx, lt, t, p, S) {
    scr(ctx); bgTheme(ctx, p.theme || 'red', t, 860);
    const bars = p.bars || [], base = p.base || 1000, HMAX = p.hmax || 600, n = bars.length, bw = p.bw || 170, gap = (W - 160 - n * bw) / Math.max(1, n - 1);
    const ts = bars.map(b => p.poster ? -1 : CUE(b[2]) - S.start);
    let mx = bars[0][1]; bars.forEach((b, i) => { if (lt >= ts[i]) { const k = ease(clamp((lt - ts[i]) / .7)); mx = Math.max(mx, mx + (b[1] - mx) * k); } });
    const nice = v => { const e = Math.pow(10, Math.floor(Math.log10(v))); return [1, 2, 5, 10].map(m => m * e).find(s => v / s <= 4.5); }, st = nice(mx);
    ctx.save(); ctx.font = '700 30px Poppins';
    for (let k = 1; k * st <= mx * 1.15; k++) { const y = base - k * st / mx * HMAX; ctx.strokeStyle = 'rgba(255,255,255,.12)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(70, y); ctx.lineTo(W - 40, y); ctx.stroke();
      text(ctx, p.fmt ? p.fmt.replace('#', +(k * st / (p.div || 1)).toFixed(1).replace(/\.0$/, '')) : String(k * st), 74, y - 22, 30, 'rgba(255,255,255,.55)', '#000', 0, 'Poppins', 700, 'left'); }
    ctx.restore(); ctx.fillStyle = '#ffd23a'; ctx.fillRect(60, base, W - 100, 8);
    bars.forEach(([lab, v, , yr], i) => { const k = p.poster ? 1 : backOut(clamp((lt - ts[i]) / .45)); if (k <= 0) return;
      const x = 80 + i * (bw + gap), h = Math.max(3, v / mx * HMAX * k), top = base - h, last = v === Math.max(...bars.filter((b, j) => p.poster || lt >= ts[j]).map(b => b[1]));
      const g = ctx.createLinearGradient(0, top, 0, base); g.addColorStop(0, last ? '#ffe680' : '#ff6a5c'); g.addColorStop(1, last ? '#e0a400' : '#b92a22');
      ctx.save(); if (last) { ctx.shadowColor = '#ffd23a'; ctx.shadowBlur = 40 * (.6 + .4 * Math.sin(t * 4)); } rrect(ctx, x, top, bw, h, Math.min(16, h / 2)); fillStroke(ctx, g, 6, '#0b0607'); ctx.restore();
      if (yr) text(ctx, yr, x + bw / 2, base + 52, 40, '#fff', '#000', 10, 'Poppins', 700);
      const tiny = h < 70, ly = tiny ? base - 190 : top - 42;
      if (tiny) { ctx.save(); ctx.strokeStyle = '#fff'; ctx.lineWidth = 5; ctx.beginPath(); ctx.moveTo(x + bw / 2, ly + 34); ctx.lineTo(x + bw / 2, base - 18); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(x + bw / 2 - 14, base - 34); ctx.lineTo(x + bw / 2, base - 14); ctx.lineTo(x + bw / 2 + 14, base - 34); ctx.stroke(); ctx.restore(); }
      text(ctx, lab, x + bw / 2, ly, last ? 54 : 46, last ? '#ffd23a' : '#fff', '#000', 12, 'Poppins', 700); });
    bars.forEach((b, i) => { if (!p.poster && lt > ts[i] && lt < ts[i] + .06 && i) flash(ctx, .3); });
    if (p.mult) { const mk = p.poster ? 1 : pk(lt, CUE(p.mult) - S.start, .3); if (mk > 0) { ctx.save(); ctx.translate(p.multX || 330, p.multY || 360); ctx.rotate(-.08); ctx.scale(mk, mk);
      rrect(ctx, -170, -75, 340, 150, 24); fillStroke(ctx, '#e0392f', 10, '#0b0607'); text(ctx, p.multText || 'x6000', 0, 6, 92, '#fff', '#000', 0, 'Poppins', 700); ctx.restore(); } }
    if (p.title) banner(ctx, p.title, CX, p.titleY || 150, 54, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.lines) { const ys = p.ys || [220, 370]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, c || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // NEW v2.16b: the merger. a gold cage emblem and a red ring emblem bob on either side, slide together on p.join and
  // fuse with a flash, shake and shockwave rings into one badge carrying p.name. p.labels = [left, right]
  merge(ctx, lt, t, p, S) {
    scr(ctx); bgTheme(ctx, p.theme || 'purple', t, 760);
    const jt = p.join != null ? CUE(p.join) - S.start : (p.poster ? -1 : 1e9), cy = p.y || 700, q = p.poster ? 1 : ease(clamp((lt - jt + .35) / .35)), fused = p.poster || lt >= jt;
    if (!p.poster && lt > jt && lt < jt + .5) { const sk = shake(t * 3, 24 * Math.exp(-(lt - jt) * 7), 1, 1); ctx.translate(sk[0], sk[1]); }
    const cage = (x, y, s) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.beginPath(); for (let i = 0; i < 8; i++) { const a = (i + .5) * Math.PI / 4; ctx[i ? 'lineTo' : 'moveTo'](Math.cos(a) * 120, Math.sin(a) * 120); } ctx.closePath();
      ctx.fillStyle = '#1b1418'; ctx.fill(); ctx.save(); ctx.clip(); ctx.strokeStyle = 'rgba(255,210,58,.45)'; ctx.lineWidth = 4; for (let d = -260; d < 260; d += 26) { ctx.beginPath(); ctx.moveTo(d, -130); ctx.lineTo(d + 130, 130); ctx.stroke(); ctx.beginPath(); ctx.moveTo(d + 130, -130); ctx.lineTo(d, 130); ctx.stroke(); } ctx.restore();
      ctx.lineWidth = 14; ctx.strokeStyle = '#ffd23a'; ctx.stroke(); ctx.restore(); };
    const ring = (x, y, s) => { ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rrect(ctx, -110, -110, 220, 220, 10); ctx.fillStyle = '#1b1418'; ctx.fill(); ctx.lineWidth = 10; ctx.strokeStyle = '#0b0607'; ctx.stroke();
      [-55, 0, 55].forEach(o => { ctx.strokeStyle = '#e0392f'; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(-110, o); ctx.lineTo(110, o); ctx.stroke(); });
      [[-110, -110], [110, -110], [-110, 110], [110, 110]].forEach(([a, b]) => { ctx.beginPath(); ctx.arc(a, b, 18, 0, 7); ctx.fillStyle = '#fff'; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = '#0b0607'; ctx.stroke(); }); ctx.restore(); };
    const lb = p.labels || ['UFC', 'WWE'];
    if (!fused || q < 1) { const bob = Math.sin(t * 3) * 10, lx = 235 + (CX - 70 - 235) * q, rx = 725 + (CX + 70 - 725) * q;
      cage(lx, cy + bob, 1.3); ring(rx, cy - bob, 1.3); if (q < .3) { text(ctx, lb[0], 235, cy + 230, 70, '#ffd23a', '#000', 14, 'Poppins', 700); text(ctx, lb[1], 725, cy + 230, 70, '#ff4d4d', '#000', 14, 'Poppins', 700); }
      if (!p.poster && lt < jt) { ctx.save(); ctx.globalAlpha = .6 + .4 * Math.sin(t * 10); text(ctx, '+', CX, cy + 10, 120, '#fff', '#000', 16, 'Poppins', 700); ctx.restore(); } }
    if (fused) { const fk = p.poster ? 1 : backOut(clamp((lt - jt) / .45)), age = p.poster ? 2 : lt - jt;
      for (let r = 0; r < 3; r++) { const a = age - r * .12; if (a > 0 && a < .9) { ctx.save(); ctx.globalAlpha = (1 - a / .9) * .8; ctx.strokeStyle = r % 2 ? '#e0392f' : '#ffd23a'; ctx.lineWidth = 14; ctx.beginPath(); ctx.arc(CX, cy, 160 + a * 700, 0, 7); ctx.stroke(); ctx.restore(); } }
      ctx.save(); ctx.translate(CX, cy); ctx.scale(fk, fk); ctx.save(); ctx.shadowColor = '#ffd23a'; ctx.shadowBlur = 60; ctx.beginPath(); ctx.arc(0, 0, 230, 0, 7); const g = ctx.createRadialGradient(-60, -80, 20, 0, 0, 240); g.addColorStop(0, '#ffe680'); g.addColorStop(1, '#d99a00'); ctx.fillStyle = g; ctx.fill(); ctx.restore();
      ctx.lineWidth = 14; ctx.strokeStyle = '#0b0607'; ctx.stroke(); ctx.beginPath(); ctx.arc(0, 0, 195, 0, 7); ctx.lineWidth = 8; ctx.strokeStyle = '#e0392f'; ctx.stroke();
      text(ctx, p.name || 'TKO', 0, 20, 170, '#1a1216', '#1a1216', 0, 'Poppins', 700); text(ctx, p.sub || 'UFC + WWE', 0, 120, 40, '#e0392f', '#e0392f', 0, 'Poppins', 700); ctx.restore();
      if (!p.poster && age < .07) flash(ctx, .7); }
    if (p.title) banner(ctx, p.title, CX, p.titleY || 150, 54, p.poster ? 1 : kf(lt, [[.05, 0], [.35, 1]]), '#fff', '#221c22');
    if (p.after) { const k = pk(lt, jt + .4, .3); if (k > 0) { ctx.save(); ctx.translate(CX, p.afterY || 1010); ctx.scale(k, k); text(ctx, p.after, 0, 0, p.afterSize || 64, '#fff', '#000', 16, 'Poppins', 700); ctx.restore(); } }
    if (p.lines) { const ys = p.ys || [220, 370]; p.lines.forEach(([s2, c], i) => text(ctx, s2, CX, ys[i], (p.sizes || [])[i] || 140, c || '#fff', '#000', 26, 'Poppins', 700)); }
  },
  // cage door swings open: loops into the hook
  loop(ctx, lt, t, p) {
    const cam = { x: 540, y: 1000, z: 1.04, r: 0 }, k = lerp(1, .12, easeOut(clamp(lt / .5)));
    cageScene(ctx, cam, t, k, { lit: true, a: p.a, b: p.b }); scr(ctx); confetti(ctx, t, 40, 9, -100, 2200);
  },
};
// NEW v2.3: period VHS treatment for 80s/90s stories (scanlines, colour fringe, tracking band, timestamp)
function vhs(ctx, t, stamp) {
  ident(ctx); ctx.save();
  ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = .1; ctx.drawImage(ctx.canvas, 5, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  ctx.fillStyle = 'rgba(0,0,0,.13)'; for (let y = 0; y < H; y += 4) ctx.fillRect(0, y, W, 2);
  const by = ((t * 260) % (H + 300)) - 150; const g = ctx.createLinearGradient(0, by - 40, 0, by + 40); g.addColorStop(0, 'rgba(255,255,255,0)'); g.addColorStop(.5, 'rgba(255,255,255,.08)'); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(0, by - 40, W, 80);
  const v = ctx.createRadialGradient(W / 2, H / 2, H * .35, W / 2, H / 2, H * .75); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.45)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  if (stamp) { ctx.font = '700 40px Poppins'; ctx.textAlign = 'left'; ctx.fillStyle = Math.floor(t * 2) % 2 ? '#fff' : 'rgba(255,255,255,.75)'; ctx.fillText('▶ PLAY  ' + stamp, 60, 120); }
  ctx.restore();
}
function buildShot(sh, i) {
  const start = CUE(sh.at == null ? 0 : sh.at), nxt = SPEC.shots[i + 1], end = nxt ? CUE(nxt.at) : END, S = { start, end };
  const dur = Math.max(.3, end - start), ph = i * 1.7;
  return { start, end, tr: sh.tr || 'whip', draw(ctx, lt, t) {
    SHOTZ = { z: 1 + (sh.push == null ? .07 : sh.push) * clamp(lt / dur), x: Math.sin(lt * .8 + ph) * 10, y: 0 }; ORB = Math.sin(lt * .9 + ph) * (sh.orbit == null ? 60 : sh.orbit);
    SCENE[sh.scene](ctx, lt, t, sh, S);
    if (sh.atmo !== false) atmo(ctx, t, sh.scene === 'cta' ? .5 : 1);
    if (SPEC.vhs && sh.scene !== 'cta') vhs(ctx, t, SPEC.vhs === true ? '' : SPEC.vhs);
  } };
}

const SPEC={"keys": {"12": "y", "unbeatable": "y", "kick": "r", "rousey": "y", "holm": "y", "64": "y", "56,000": "y", "melbourne": "y", "underdog": "r", "left": "r", "leg": "r", "lights": "r", "out": "r", "shatters": "r", "1": "r", "upset": "y", "overrated": "r", "like": "y", "comment": "y", "share": "y", "follow": "r", "tomorrow": "y", "2015": "y", "2": "r"}, "pulse": ["l", 5, -0.1], "resolve": ["l", 8, -0.1], "root": 37, "hush": [["w", "kick", 1, 0.0]], "shots": [{"scene": "fight", "kind": "kick", "poster": true, "hit": 0, "a": "#2f63c9", "b": "#e0392f", "lines": [["12-0", "#ffd23a"], ["ONE KICK", "#ff4d4d"]], "sizes": [250, 170], "ys": [330, 540], "orbit": 20, "push": 0.08, "at": 0, "tr": "punch"}, {"at": ["l", 1, -0.1], "scene": "closeup", "col": "#e0392f", "side": 1, "labels": [["RONDA ROUSEY", 480, 430, 60, "#ffd23a", "#221c22", 0.15], ["CHAMPION \u00b7 12-0", 480, 310, 50, "#fff", "#221c22", 0.05]], "tr": "whip"}, {"at": ["l", 2, -0.1], "scene": "closeup", "col": "#2f63c9", "side": -1, "labels": [["WATCH THE LEFT LEG", 480, 330, 60, "#ffd23a", "#221c22", 0.15]], "push": 0.16, "tr": "whip"}, {"at": ["l", 3, -0.1], "scene": "list", "theme": "red", "title": "LAST 3 FIGHTS", "rows": [["14 SECONDS", null, "#d8312b"], ["16 SECONDS", null, "#d8312b"], ["34 SECONDS", null, "#d8312b"]], "tr": "whip"}, {"at": ["l", 4, -0.1], "scene": "counter", "value": 56214, "land": ["w", "stadium", 0, 0.0], "label": "UFC RECORD CROWD", "theme": "gold", "dark": "#221c22", "size": 110, "col": "#e0392f", "tr": "punch"}, {"at": ["l", 5, -0.1], "scene": "closeup", "col": "#2f63c9", "side": -1, "labels": [["HOLLY HOLM", 480, 430, 60, "#ffd23a", "#221c22", 0.15], ["THE CHALLENGER", 480, 310, 50, "#fff", "#221c22", 0.05]], "tr": "whip"}, {"at": ["w", "boxing", 0, -0.1], "scene": "tape", "a": "#e0392f", "b": "#2f63c9", "names": ["ROUSEY", "HOLM"], "rows": [["RECORD", "12-0", "9-0"], ["BASE", "JUDO", "BOXING"], ["ODDS", "FAVORITE", "UNDERDOG"]], "tr": "whip"}, {"at": ["l", 6, -0.1], "scene": "fight", "kind": "punch", "a": "#2f63c9", "b": "#e0392f", "hit": ["w", "left", 1, 0.05], "labels": [["HOLM", 250, 300, 56, "#ffd23a", "#221c22", 0.1], ["ROUSEY", 800, 300, 56, "#fff", "#221c22", 0.2]], "pop": "STRAIGHT LEFT", "popSize": 110, "popY": 560, "orbit": 70, "tr": "cut"}, {"at": ["l", 7, -0.1], "scene": "fight", "kind": "kick", "a": "#2f63c9", "b": "#e0392f", "hit": ["w", "kick", 1, 0.0], "labels": [["HOLM", 250, 300, 56, "#ffd23a", "#221c22", 0.1]], "pop": "HEAD KICK", "popSize": 130, "popY": 560, "orbit": 40, "tr": "cut"}, {"at": ["w", "Lights", 0, 0.0], "scene": "stat", "theme": "red", "lines": [["KO!", 640, 380, "#fff", 0.0], ["R2 \u00b7 0:59", 920, 100, "#ffd23a", 0.2]], "flash": 0.9, "tr": "whip"}, {"at": ["l", 8, -0.1], "scene": "streak", "theme": "red", "value": 12, "suffix": "-0", "land": ["l", 8, 0.25], "break": ["w", "shatters", 0, 0.15], "after": "12-1", "title": "THE STREAK", "tr": "whip"}, {"at": ["l", 9, -0.1], "scene": "stat", "theme": "gold", "lines": [["BIGGEST UPSET", 560, 102, "#fff", 0.0], ["IN UFC HISTORY?", 740, 88, "#ffd23a", 0.25]], "icon": "trophy", "iconAt": [480, 1150, 1], "tr": "punch"}, {"at": ["l", 10, -0.1], "scene": "cta", "q": ["BIGGEST UPSET EVER", "OR OVERRATED?"], "tr": "cut"}, {"scene": "fight", "kind": "kick", "poster": true, "hit": 0, "a": "#2f63c9", "b": "#e0392f", "lines": [["12-0", "#ffd23a"], ["ONE KICK", "#ff4d4d"]], "sizes": [250, 170], "ys": [330, 540], "orbit": 20, "push": 0.08, "at": ["e", -0.55], "tr": "cut", "loopEnd": true}], "sfx": [["impact", 0.0, 1.0], ["rattle", 0.05, 0.6], ["crash", 0.1, 0.5], ["whoosh", ["l", 1, -0.25], 0.5], ["ticks", ["l", 3, 0.2], 0.4], ["swell", ["l", 4, -0.1], 0.5], ["roar", ["w", "stadium", 0, 0.0], 0.6], ["whoosh2", ["l", 5, -0.2], 0.45], ["whoosh", ["l", 2, -0.2], 0.45], ["impact", ["w", "left", 1, 0.05], 0.7], ["swell", ["w", "kick", 1, -1.9], 0.6], ["impact", ["w", "kick", 1, 0.0], 1.0], ["crash", ["w", "kick", 1, 0.05], 0.5], ["stamp", ["w", "Lights", 0, 0.0], 0.85], ["bell", ["w", "out", 0, 0.0], 0.5], ["impact", ["w", "shatters", 0, 0.15], 0.8], ["crash", ["w", "shatters", 0, 0.15], 0.6], ["whoosh", ["l", 9, -0.2], 0.45], ["whoosh", ["l", 10, -0.2], 0.5], ["chime", ["w", "like", -1, 0.0], 0.35], ["chime", ["w", "follow", -1, 0.0], 0.35], ["chime", ["w", "share", -1, 0.0], 0.35], ["chime", ["w", "comment", -1, 0.0], 0.35], ["chime", ["w", "tomorrow", -1, 0.0], 0.4], ["impact", ["e", -0.55], 0.7]]};
SHOTS.push(buildShot(SPEC.shots[0], 0));
SHOTS.push(buildShot(SPEC.shots[1], 1));
SHOTS.push(buildShot(SPEC.shots[2], 2));
SHOTS.push(buildShot(SPEC.shots[3], 3));
SHOTS.push(buildShot(SPEC.shots[4], 4));
SHOTS.push(buildShot(SPEC.shots[5], 5));
SHOTS.push(buildShot(SPEC.shots[6], 6));
SHOTS.push(buildShot(SPEC.shots[7], 7));
SHOTS.push(buildShot(SPEC.shots[8], 8));
SHOTS.push(buildShot(SPEC.shots[9], 9));
SHOTS.push(buildShot(SPEC.shots[10], 10));
SHOTS.push(buildShot(SPEC.shots[11], 11));
SHOTS.push(buildShot(SPEC.shots[12], 12));
SHOTS.push(buildShot(SPEC.shots[13], 13));
