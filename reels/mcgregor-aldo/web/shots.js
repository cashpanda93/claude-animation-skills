// ===== MMA in 30 Seconds: series scene library. A reel is spec.json -> scenes below. =====
const nz = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
const wt = (w, n = 0) => { const k = WORDS.filter(x => nz(x.w) === nz(w)); if (!k.length) throw new Error('no word ' + w); return k[Math.min(n, k.length - 1)].s; };
const LS = i => WORDS.find(x => x.line === i).s;
const END = WORDS[WORDS.length - 1].e + .6;
// cue: number = seconds, ['w',word,nth,off], ['l',line,off], 'end'
const CUE = c => c === 'end' ? END : c[0] === 'e' ? END + c[1] : typeof c === 'number' ? c : c[0] === 'w' ? wt(c[1], c[2] || 0) + (c[3] || 0) : LS(c[1]) + (c[2] || 0);
const CX = 480, FCOL = ['#e0392f', '#2f63c9', '#f2b52a', '#3fa35b', '#7a4bc4', '#ef7d3a', '#27a9a3', '#d95aa0'];
const mkF = (c, extra) => Object.assign({ cols: [c, c], belt: false, hat: 'none', prop: glovesProp('#2a2733') }, extra);
const suit = (c, extra) => Object.assign({ cols: [c, c], belt: false, hat: 'none' }, extra);
const guardArms = (t, ph = 0) => ({ L: { ik: [-.02, -.64 + Math.sin(t * 6 + ph) * .02], bend: -1 }, R: { ik: [.15, -.68 + Math.sin(t * 6 + ph + 1) * .02], bend: 1 } });
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);
const scr = ctx => { ctx.setTransform(1, 0, 0, 1, 0, 0); };
const flash = (ctx, a) => { if (a <= 0) return; ctx.save(); scr(ctx); ctx.fillStyle = `rgba(255,255,255,${clamp(a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
const SHOTS = [];
const THEMES = { red: ['#e0392f', '#b92a22'], blue: ['#2f63c9', '#2552a8'], gold: ['#ffd23a', '#ffbf1f'], green: ['#3fcf6d', '#32bd5f'], purple: ['#a94bd6', '#8a35b8'], orange: ['#ff8a3d', '#ee7425'], teal: ['#27c4bd', '#1fa8a2'], pink: ['#ff5db1', '#e0449a'] };
const grad = (ctx, a, b) => { const g = ctx.createLinearGradient(0, -200, 0, 1700); g.addColorStop(0, a); g.addColorStop(1, b); ctx.fillStyle = g; ctx.fillRect(-300, -300, 1700, 2500); };
const bgTheme = (ctx, name, t, y = 900) => { const [a, b] = THEMES[name] || THEMES.gold; sunburst(ctx, CX, y, t, a, b, 20); };

function cageScene(ctx, cam, t, doorK, o = {}) {
  applyCam(ctx, cam, .3); arenaBG(ctx, t, { glowY: 1000 });
  applyCam(ctx, cam, .6); drawCrowd(ctx, t, 560, 2, { dim: !o.lit, excite: o.lit ? 1.4 : .5, seed: 5, sc: 1.1, armsP: o.lit ? .4 : .1, dy: 70 });
  applyCam(ctx, cam, 1);
  drawOctagon(ctx, 540, 1230, 580, 210, 620, 'back');
  const ca = o.a || '#2f63c9', cb = o.b || '#e0392f';
  drawStick(ctx, mkF(ca, { x: 400, y: 1250, s: 520, legs: { L: [.25, -.1], R: [.25, -.1] }, arms: guardArms(t), face: { eyes: 'squint', mouth: 'teeth', browAng: .3 }, bob: Math.sin(t * 7) * .004 }));
  drawStick(ctx, mkF(cb, { x: 700, y: 1250, s: 560, legs: { L: [.25, -.1], R: [.25, -.1] }, arms: guardArms(t, 2), face: { eyes: 'squint', mouth: 'teeth', browAng: .3 }, bob: Math.sin(t * 7 + 1) * .004 }));
  drawOctagon(ctx, 540, 1230, 580, 210, 620, 'front', { rail: false });
  drawCageDoor(ctx, 285, 640, 500, 640, doorK);
}
function arena(ctx, cam, t, o = {}) {
  ctx.save(); if (o.blur !== 0) ctx.filter = 'blur(6px)';
  applyCam(ctx, cam, .3); arenaBG(ctx, t, { glowY: 1000 }); applyCam(ctx, cam, .6); drawCrowd(ctx, t, 560, 3, { excite: o.ex || .9, seed: o.seed || 8, sc: 1.2, armsP: o.armsP == null ? .2 : o.armsP, dy: 70 }); ctx.restore();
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
    const slam = .18, st = p.stamp ? CUE(p.stamp.cue) - S.start : 9;
    const sk = lt > slam && lt < slam + .5 ? shake(t * 3, 34 * Math.exp(-(lt - slam) * 7), 1, 1) : [0, 0];
    const cam = { x: 540 + sk[0], y: 1000 + sk[1], z: 1 + lt * .05, r: 0 };
    cageScene(ctx, cam, t, lt < slam ? lerp(.12, 1, easeIn(clamp(lt / slam))) : 1, { a: p.a, b: p.b });
    scr(ctx); const pulse = 1 + Math.sin(t * 5) * .012, ys = p.ys || [330, 490, 650];
    p.lines.forEach(([s, c], i) => { ctx.save(); ctx.translate(CX, ys[i]); ctx.scale(pulse, pulse); text(ctx, s, 0, 0, (p.sizes || [])[i] || 150, c || '#fff', '#000', 26, 'Poppins', 700); ctx.restore(); });
    if (p.stamp) { const k = kf(lt, [[st, 0], [st + .14, 1]]); if (k > 0) drawStamp(ctx, p.stamp.text, CX, 1020, p.stamp.size || 230, -.12, p.stamp.col || '#d8312b', k); }
    flash(ctx, lt > slam && lt < slam + .07 ? .6 : p.stamp && lt > st + .12 && lt < st + .2 ? .5 : 0);
  },
  // one fighter huge, name banners
  closeup(ctx, lt, t, p) {
    const cam = { x: 540, y: 1000, z: 1 + lt * .05, r: 0 };
    arena(ctx, cam, t, { ex: p.ex }); applyCam(ctx, cam, 1); drawOctagon(ctx, 540, 1560, 1000, 330, 800, 'back');
    const side = p.side || 1, x = CX + side * 130;
    const arms = p.pose === 'victory' ? { L: [2.6 + Math.sin(t * 8) * .1, .3], R: [2.6, .3] } : p.pose === 'point' ? { L: guardArms(t).L, R: [2.2, .1] } : guardArms(t);
    drawStick(ctx, mkF(p.col || '#e0392f', { x, y: 1900, s: p.s || 1150, armLen: 1.2, shades: p.shades, bob: Math.sin(t * 7) * .004, legs: { L: [.22, -.08], R: [.22, -.08] }, arms,
      face: p.face || { eyes: p.pose === 'victory' ? 'happy' : 'normal', mouth: p.pose === 'victory' ? 'grin' : 'teeth', browAng: .4, look: [-.7 * side, 0] } }));
    scr(ctx); labelsIn(ctx, lt, p.labels);
  },
  // two fighters, one finishes the other. kind: punch | knee | kick | sub
  fight(ctx, lt, t, p, S) {
    const hit = CUE(p.hit) - S.start, k = p.kind || 'punch', since = lt - hit, FY = 1440;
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
    drawStick(ctx, mkF(p.a || '#e0392f', { x: ax, y: FY + 6 - air, s: p.as || 740, lean: lt < hit ? (k === 'knee' ? .22 : .12) : (since < .3 ? .2 : 0), armLen: 1.2, legs: win ? { L: [.35, -.1], R: [.35, -.1] } : { L: [.3, -.1], R: [.2, -.1] },
      arms: win ? { L: [2.7 + Math.sin(t * 9) * .1, .3], R: [2.7, .3] } : punch && k !== 'knee' ? { L: guardArms(t).L, R: { ik: [.82, -.6], bend: 1 } } : guardArms(t),
      face: win ? { eyes: 'happy', mouth: 'grin', browUp: 1 } : { eyes: 'squint', mouth: 'teeth', browAng: .3 } }));
    drawOctagon(ctx, 640, 1460, 900, 290, 700, 'front', { frontA: .3, rail: false });
    if (down) { const kk = since, hx = bx + 600; puff(ctx, hx - 100, FY - 20, 150 * (1 + kk * 1.2), t, '#efe3cf', 4, clamp(1 - kk * 1.1)); if (kk < .4) burst(ctx, bx - 30, FY - 300, 260 * easeOut(kk / .4) + 50, 12, '#ffd23a', 5);
      if (bdizzy) for (let i = 0; i < 3; i++) star5(ctx, bx + 340 + Math.cos(t * 5 + i * 2.1) * 110, FY - 360 + Math.sin(t * 5 + i * 2.1) * 36, 34, t * 3 + i); }
    flash(ctx, since > 0 && since < .08 ? .75 : 0);
    scr(ctx); labelsIn(ctx, lt, p.labels);
    if (p.pop) { const kk = pk(lt, hit + .05, .25); if (kk > 0) { ctx.save(); ctx.translate(CX, p.popY || 560); ctx.scale(kk, kk); ctx.rotate(-.05); text(ctx, p.pop, 0, 0, p.popSize || 150, p.popCol || '#ffd23a', '#000', 26, 'Poppins', 700); ctx.restore(); } }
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
    text(ctx, run.toFixed(p.dec == null ? 0 : p.dec) + (p.unit || 's'), CX, 1140, 170, lt >= end ? (p.col || '#ffd23a') : '#fff', '#000', 30, 'Poppins', 700); ctx.restore();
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
  // cage door swings open: loops into the hook
  loop(ctx, lt, t, p) {
    const cam = { x: 540, y: 1000, z: 1.04, r: 0 }, k = lerp(1, .12, easeOut(clamp(lt / .5)));
    cageScene(ctx, cam, t, k, { lit: true, a: p.a, b: p.b }); scr(ctx); confetti(ctx, t, 40, 9, -100, 2200);
  },
};
function buildShot(sh, i) {
  const start = CUE(sh.at == null ? 0 : sh.at), nxt = SPEC.shots[i + 1], end = nxt ? CUE(nxt.at) : END, S = { start, end };
  return { start, end, tr: sh.tr || 'whip', draw(ctx, lt, t) { SCENE[sh.scene](ctx, lt, t, sh, S); } };
}

const SPEC={"keys": {"13": "r", "18": "y", "10": "y", "thirteen": "r", "seconds": "r", "aldo": "y", "mcgregor": "y", "eighteen": "y", "ten": "y", "record": "y", "over": "r", "fell": "r", "knockout": "r", "champion": "y", "fastest": "y"}, "pulse": ["l", 5, -0.1], "resolve": ["l", 8, -0.1], "root": 38, "shots": [{"at": 0, "scene": "hook", "tr": "cut", "lines": [["13", "#ff4d4d"], ["SECONDS", "#fff"], ["TITLE FIGHT", "#ffd23a"]], "sizes": [360, 170, 120], "ys": [330, 560, 740], "a": "#3fa35b", "b": "#f2b52a"}, {"at": ["l", 1, -0.1], "scene": "closeup", "col": "#f2b52a", "side": 1, "labels": [["JOSE ALDO", 480, 430, 62, "#ffd23a", "#221c22", 0.15], ["CHAMPION", 480, 310, 52, "#fff", "#221c22", 0.05]]}, {"at": ["w", "18", 0, -0.1], "scene": "stat", "theme": "gold", "lines": [["18", 620, 420, "#fff", 0.0], ["WINS IN A ROW", 930, 92, "#fff", 0.2]], "icon": "belt", "iconAt": [480, 1630, 1]}, {"at": ["l", 2, -0.1], "scene": "stat", "theme": "blue", "lines": [["10", 600, 420, "#fff", 0.0], ["YEARS WITHOUT", 900, 84, "#fff", 0.2], ["A LOSS", 1010, 110, "#ffd23a", 0.35]], "icon": "trophy", "iconAt": [480, 1600, 1]}, {"at": ["l", 3, -0.1], "scene": "closeup", "col": "#3fa35b", "side": -1, "pose": "point", "shades": false, "labels": [["CONOR MCGREGOR", 480, 430, 56, "#ffd23a", "#221c22", 0.15], ["CHALLENGER", 480, 310, 52, "#fff", "#221c22", 0.05]]}, {"at": ["l", 4, -0.1], "scene": "versus", "a": "#3fa35b", "b": "#f2b52a", "labels": [["UFC 194", 480, 300, 64, "#fff", "#221c22", 0.4], ["LAS VEGAS \u00b7 DEC 2015", 480, 410, 48, "#ffd23a", "#221c22", 0.55]]}, {"at": ["l", 5, -0.1], "scene": "fight", "kind": "punch", "a": "#3fa35b", "b": "#f2b52a", "hit": ["w", "hand", 0, 0.0], "labels": [["MCGREGOR", 250, 300, 56, "#ffd23a", "#221c22", 0.1], ["ALDO", 800, 300, 56, "#fff", "#221c22", 0.2]]}, {"at": ["l", 6, -0.1], "scene": "stat", "theme": "red", "lines": [["KO!", 800, 420, "#fff", 0.0]], "flash": 0.9}, {"at": ["l", 7, -0.1], "scene": "clock", "value": 13, "stop": ["w", "seconds", 1, 0.0], "title": "UFC 194", "sub": "FASTEST TITLE FIGHT EVER"}, {"at": ["w", "broke", 0, -0.1], "scene": "stat", "theme": "green", "lines": [["RECORD", 560, 190, "#fff", 0.0], ["13 SECONDS", 780, 130, "#ffd23a", 0.2], ["FASTEST TITLE FIGHT", 960, 64, "#fff", 0.4]], "icon": "trophy", "iconAt": [480, 1600, 1]}, {"at": ["l", 8, -0.1], "scene": "crowd", "col": "#3fa35b", "labels": [["NEW CHAMPION", 480, 360, 68, "#ffd23a", "#221c22", 0.2]]}, {"at": ["e", -0.95], "scene": "loop", "tr": "cut", "a": "#3fa35b", "b": "#f2b52a"}], "sfx": [["door_slam", 0.18, 1.0], ["impact", ["w", "hand", 0, 0.02], 1.0], ["stamp", ["l", 6, -0.05], 0.8], ["ticks", ["l", 7, -0.05], 0.7], ["bell", ["w", "seconds", 1, 0.0], 0.7], ["stamp", ["w", "broke", 0, 0.0], 0.7], ["roar", ["l", 8, -0.1], 0.75], ["whoosh", ["e", -1.05], 0.6], ["whoosh2", ["e", -0.9], 0.4]]};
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
