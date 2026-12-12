// ===== MMA in 30 Seconds: how the UFC went from nearly banned to a $4 billion sale =====
const nz = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
const wt = (w, n = 0) => { const k = WORDS.filter(x => nz(x.w) === nz(w)); return k[Math.min(n, k.length - 1)].s; };
const LS = i => WORDS.find(x => x.line === i).s;
const END = WORDS[WORDS.length - 1].e + .6;
const BND = [0, LS(1) - .1, wt('bigger') - .1, LS(2) - .1, wt('human') - .1, LS(3) - .1, LS(4) - .1, wt('bought') - .1, LS(5) - .1, LS(6) - .1, wt('ultimate') - .15, wt('made') - .1, LS(7) - .1, wt('sold') - .1, LS(8) - .1, wt('became') - .1, END - .95, END];
const FCOL = ['#e0392f', '#2f63c9', '#f2b52a', '#3fa35b', '#7a4bc4', '#ef7d3a', '#27a9a3', '#d95aa0'];
const mkF = (c, extra) => Object.assign({ cols: [c, c], belt: false, hat: 'none', prop: glovesProp('#2a2733') }, extra);
const suit = (c, extra) => Object.assign({ cols: [c, c], belt: false, hat: 'none' }, extra);
const guardArms = (t, ph = 0) => ({ L: { ik: [-.02, -.64 + Math.sin(t * 6 + ph) * .02], bend: -1 }, R: { ik: [.15, -.68 + Math.sin(t * 6 + ph + 1) * .02], bend: 1 } });
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);
const scr = ctx => { ctx.setTransform(1, 0, 0, 1, 0, 0); };
const flash = (ctx, a) => { if (a <= 0) return; ctx.save(); scr(ctx); ctx.fillStyle = `rgba(255,255,255,${clamp(a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
const CX = 480;            // content centre, shifted left of the right-hand button column
const SHOTS = [];
const SH = i => BND[i + 1] - BND[i];

// ---- shared cage view for the hook and the loop ending ----
function cageScene(ctx, cam, t, doorK, o = {}) {
  applyCam(ctx, cam, .3); arenaBG(ctx, t, { glowY: 1000 });
  applyCam(ctx, cam, .6); drawCrowd(ctx, t, 560, 2, { dim: !o.lit, excite: o.lit ? 1.4 : .5, seed: 5, sc: 1.1, armsP: o.lit ? .4 : .1, dy: 70 });
  applyCam(ctx, cam, 1);
  drawOctagon(ctx, 540, 1230, 580, 210, 620, 'back');
  drawStick(ctx, mkF('#2f63c9', { x: 400, y: 1250, s: 520, legs: { L: [.25, -.1], R: [.25, -.1] }, arms: guardArms(t), face: { eyes: 'squint', mouth: 'teeth', browAng: .3 }, bob: Math.sin(t * 7) * .004 }));
  drawStick(ctx, mkF('#e0392f', { x: 700, y: 1250, s: 560, legs: { L: [.25, -.1], R: [.25, -.1] }, arms: guardArms(t, 2), face: { eyes: 'squint', mouth: 'teeth', browAng: .3 }, bob: Math.sin(t * 7 + 1) * .004 }));
  drawOctagon(ctx, 540, 1230, 580, 210, 620, 'front', { rail: false });
  drawCageDoor(ctx, 285, 640, 500, 640, doorK);
}

// 0: hook. Stakes on frame 1, door slams, BANNED stamp
SHOTS.push({ start: BND[0], end: BND[1], tr: 'cut', draw(ctx, lt, t) {
  const slam = .18, st = wt('banned') - BND[0];
  const sk = lt > slam && lt < slam + .5 ? shake(t * 3, 34 * Math.exp(-(lt - slam) * 7), 1, 1) : [0, 0];
  const cam = { x: 540 + sk[0], y: 1000 + sk[1], z: 1 + lt * .05, r: 0 };
  const doorK = lt < slam ? lerp(.12, 1, easeIn(clamp(lt / slam))) : 1;
  cageScene(ctx, cam, t, doorK);
  scr(ctx);
  const pulse = 1 + Math.sin(t * 5) * .012;
  [['ALMOST', 330, '#fff'], ['BANNED', 490, '#ff4d4d'], ['FOREVER', 650, '#fff']].forEach(([s, y, c]) => { ctx.save(); ctx.translate(CX, y); ctx.scale(pulse, pulse); text(ctx, s, 0, 0, 150, c, '#000', 26, 'Poppins', 700); ctx.restore(); });
  const sk2 = kf(lt, [[st, 0], [st + .14, 1]]);
  if (sk2 > 0) drawStamp(ctx, 'BANNED', CX, 1020, 230, -.12, '#d8312b', sk2);
  flash(ctx, lt > slam && lt < slam + .07 ? .6 : lt > st + .12 && lt < st + .2 ? .5 : 0);
} });

// 1: Royce Gracie close-up
SHOTS.push({ start: BND[1], end: BND[2], tr: 'whip', draw(ctx, lt, t) {
  const cam = { x: 540, y: 1000, z: 1 + lt * .05, r: 0 };
  ctx.save(); ctx.filter = 'blur(6px)'; applyCam(ctx, cam, .3); arenaBG(ctx, t, { glowY: 1000 }); applyCam(ctx, cam, .6); drawCrowd(ctx, t, 560, 3, { excite: .9, seed: 8, sc: 1.2, armsP: .2, dy: 70 }); ctx.restore();
  applyCam(ctx, cam, 1); drawOctagon(ctx, 540, 1560, 1000, 330, 800, 'back');
  const wind = kf(lt, [[1.3, 0], [1.9, 1]]);
  drawStick(ctx, mkF('#d8312b', { x: 720, y: 1900, s: 1150, armLen: 1.2, bob: Math.sin(t * 7) * .004, legs: { L: [.22, -.08], R: [.22, -.08] },
    arms: { L: { ik: [-.1 - wind * .1, -.78 - wind * .3], bend: -1 }, R: guardArms(t).R }, face: { eyes: 'normal', mouth: 'teeth', browAng: .4, look: [-.7, 0] } }));
  drawStick(ctx, { cols: ['#f6f1e8', '#f6f1e8'], hat: 'none', belt: true, x: 300, y: 1800, s: 920, bob: Math.sin(t * 6) * .008, legs: { L: [.28, -.12], R: [.18, -.1] }, arms: guardArms(t, 2), face: { eyes: lt > .5 ? 'smug' : 'normal', mouth: 'smirk', browOne: 1, look: [1, 0] } });
  scr(ctx);
  banner(ctx, 'ROYCE GRACIE', 300, 860, 62, kf(lt, [[.15, 0], [.45, 1]]));
  banner(ctx, '1993', 300, 740, 52, kf(lt, [[.05, 0], [.3, 1]]), '#fff');
} });

// 2: the flip
SHOTS.push({ start: BND[2], end: BND[3], tr: 'whip', draw(ctx, lt, t) {
  const slam = 1.1;
  const sk = lt > slam && lt < slam + .6 ? shake(t * 3, 30 * Math.exp(-(lt - slam) * 6), 1, 1) : [0, 0];
  const cam = { x: kf(lt, [[0, 560], [slam, 740]]) + sk[0], y: 1060 + sk[1], z: kf(lt, [[0, 1.0], [slam, .9]]), r: 0 };
  ctx.save(); ctx.filter = 'blur(6px)'; applyCam(ctx, cam, .3); arenaBG(ctx, t, { glowY: 1000 }); applyCam(ctx, cam, .6); drawCrowd(ctx, t, 520, 3, { excite: 1, seed: 8, sc: 1.2, armsP: .25, dy: 70 }); ctx.restore();
  applyCam(ctx, cam, 1); drawOctagon(ctx, 640, 1460, 900, 290, 700, 'back');
  const FY = 1440, throwP = clamp((lt - .45) / (slam - .45)), lean = lt < .45 ? 0 : 1.45 * Math.pow(throwP, 1.7), lift = lt < .45 ? 0 : Math.sin(Math.min(1, throwP) * Math.PI) * 230;
  const lying = lt > slam, dizzy = lt > slam + .12, bounce = lying ? kf(lt, [[slam, 1.45], [slam + .1, 1.36], [slam + .26, 1.45]]) : lean, bigX = 640;
  const bigArms = lt < .4 ? { L: { ik: [-.62, -.62], bend: -1 }, R: guardArms(t).R } : lt < slam ? { L: [2.6, .2], R: [2.4, .2] } : { L: [1.6 + Math.sin(t * 16) * .45, -.1], R: [.9, -.2] };
  drawStick(ctx, mkF('#d8312b', { x: bigX, y: FY + (lying ? 70 : 0) - lift, s: 760, lean: bounce, armLen: 1.3, legs: { L: [.22, -.08], R: [.22, -.08] }, arms: bigArms,
    face: dizzy ? { eyes: 'spiral', mouth: 'o', brow: false } : (lt > .45 ? { eyes: 'wide', mouth: 'o', browAng: -.35, browUp: 1 } : { eyes: 'normal', mouth: 'teeth', browAng: .4, look: [-.7, 0] }), t }));
  const duck = kf(lt, [[0, 1], [.12, .8, easeOut], [.45, .8], [.6, 1]]), rx = kf(lt, [[0, 290], [.4, 290], [.6, 430, easeOut]]), win = lt > slam + .2;
  drawStick(ctx, { cols: ['#f6f1e8', '#f6f1e8'], hat: 'none', belt: true, x: rx, y: FY + 6, s: 600, squash: duck, legs: win ? { L: [.35, -.1], R: [.35, -.1] } : { L: [.28, -.12], R: [.18, -.1] },
    arms: win ? { L: [2.7 + Math.sin(t * 9) * .1, .3], R: [2.7, .3] } : (lt > .35 ? { L: { ik: [.25, -.4], bend: -1 }, R: { ik: [.28, -.5], bend: 1 } } : guardArms(t, 2)),
    face: win ? { eyes: 'happy', mouth: 'grin', browUp: 1 } : { eyes: 'smug', mouth: 'smirk', browOne: 1, look: [1, 0] } });
  drawOctagon(ctx, 640, 1460, 900, 290, 700, 'front', { frontA: .3, rail: false });
  if (lying) { const k = lt - slam, bx = bigX + 760 * .88; puff(ctx, bx - 120, FY - 20, 150 * (1 + k * 1.2), t, '#efe3cf', 4, clamp(1 - k * 1.1)); puff(ctx, bx + 160, FY - 10, 130 * (1 + k * 1.2), t, '#efe3cf', 5, clamp(1 - k * 1.1)); if (k < .4) burst(ctx, bx, FY - 120, 240 * easeOut(k / .4) + 50, 12, '#ffd23a', 5); }
  if (dizzy) { const hx = bigX + 760 * .765 * Math.sin(1.45), hy = FY - 760 * .765 * Math.cos(1.45) - 90; for (let i = 0; i < 3; i++) star5(ctx, hx + Math.cos(t * 5 + i * 2.1) * 120, hy - 90 + Math.sin(t * 5 + i * 2.1) * 36, 34, t * 3 + i); }
  flash(ctx, lt > slam && lt < slam + .08 ? .7 : 0);
  [0, .35].forEach((d, i) => { const k = lt - (slam + .3 + d); if (k > 0 && k < .5) { ctx.save(); ctx.globalAlpha = 1 - k / .5; text(ctx, 'tap', 1040 + i * 30, 1010 - k * 90, 74, '#fff', INK, 12, 'Poppins', 700); ctx.restore(); } });
} });

// 3: Senator John McCain close-up
SHOTS.push({ start: BND[3], end: BND[4], tr: 'whip', draw(ctx, lt, t) {
  const cam = { x: 540, y: 960, z: 1 + lt * .06, r: 0 };
  applyCam(ctx, cam, .4); ctx.fillStyle = '#bfe0f4'; ctx.fillRect(-300, -300, 1700, 2500);
  for (let i = 0; i < 30; i++) star5(ctx, (i % 6) * 220 - 40, Math.floor(i / 6) * 330 + ((i % 2) * 90) - 120, 22, 0, 'rgba(255,255,255,.7)');
  ctx.fillStyle = '#8c5a34'; ctx.fillRect(-300, 1500, 1700, 700); line(ctx, -300, 1500, 1400, 1500, 8);
  applyCam(ctx, cam, 1); drawFlag(ctx, -20, 760, 300, t); drawFlag(ctx, 730, 760, 300, t + 1);
  const point = Math.sin((t - BND[3]) * 8) * .12;
  drawStick(ctx, suit('#2a3f8f', { tie: '#d8312b', x: CX, y: 1830, s: 1050, bob: Math.sin(t * 8) * .006, headTilt: Math.sin(t * 7) * .04, armLen: 1.1,
    arms: { L: [1.1, -1.9], R: [2.3 + point, .1] }, face: { eyes: 'wide', mouth: 'teeth', browAng: .45, look: [0, 0] } }));
  drawPodium(ctx, CX, 1830, .78);
  scr(ctx); banner(ctx, 'SEN. JOHN MCCAIN', CX, 640, 60, kf(lt, [[.1, 0], [.4, 1]]));
} });

// 4: human cockfighting, states banned it
SHOTS.push({ start: BND[4], end: BND[5], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[4], bn = wt('banned', 1) - s0, st = wt('states') - s0;
  const sk = lt > bn && lt < bn + .5 ? shake(t * 3, 24 * Math.exp(-(lt - bn) * 7), 1, 3) : [0, 0];
  const cam = { x: 540 + sk[0], y: 960 + sk[1], z: 1 + lt * .05, r: 0 };
  applyCam(ctx, cam, .4); ctx.fillStyle = '#7b2d8e'; ctx.fillRect(-300, -300, 1700, 2500); const g = ctx.createRadialGradient(480, 760, 50, 480, 760, 1100); g.addColorStop(0, 'rgba(255,200,255,.3)'); g.addColorStop(1, 'rgba(0,0,0,.3)'); ctx.fillStyle = g; ctx.fillRect(-300, -300, 1700, 2500);
  applyCam(ctx, cam, 1);
  const tvIn = (c, w, h) => { c.fillStyle = '#d6ecff'; c.fillRect(-w / 2, -h / 2, w, h); c.fillStyle = '#9a6b3a'; c.fillRect(-w / 2, 70, w, 140);
    const pk = Math.max(0, Math.sin(t * 9)), pk2 = Math.max(0, Math.sin(t * 9 + 2.4)); drawRooster(c, -150, 90, 1.5, -.12 + pk * .08, 1, pk, '#c9442a'); drawRooster(c, 150, 90, 1.5, .12 - pk2 * .08, -1, pk2, '#2c6fb8');
    if (lt < .6) burst(c, 0, -60, 170 * easeOut(lt / .6), 10, '#ffd23a', 2); };
  drawTV(ctx, CX, 620, 780, 500, tvIn, lt > bn ? clamp(1 - (lt - bn - .25) * 1.5) * .8 : 0);
  // a row of states going red
  for (let i = 0; i < 6; i++) { const k = kf(lt, [[st + i * .1, 0], [st + i * .1 + .2, 1, backOut]]); const x = 130 + i * 130, y = 1080; rrect(ctx, x - 52, y - 48, 104, 96, 18); fillStroke(ctx, k > .3 ? '#e0392f' : '#e8e4dc', 7);
    if (k > .3) { line(ctx, x - 26, y - 24, x + 26, y + 24, 12, '#fff'); line(ctx, x + 26, y - 24, x - 26, y + 24, 12, '#fff'); } }
  if (lt > bn) drawStamp(ctx, 'BANNED', CX, 620, 170, -.12, '#d8312b', clamp((lt - bn) / .16));
  banner(ctx, 'HUMAN COCKFIGHTING', CX, 300, 56, kf(lt, [[.1, 0], [.4, 1]]), '#fff', '#d8312b');
  flash(ctx, lt > bn && lt < bn + .07 ? .5 : 0);
} });

// 5: its owners wanted out
SHOTS.push({ start: BND[5], end: BND[6], tr: 'whip', draw(ctx, lt, t) {
  const cam = { x: 540, y: 960, z: 1 + lt * .07, r: 0 }; applyCam(ctx, cam, .5); officeBG(ctx, '#d9d4c8', '#b9b2a2', 1560);
  for (let i = 0; i < 6; i++) rrect(ctx, 130 + i * 130, 300, 100, 340, 6), fillStroke(ctx, '#cbc5b6', 5);
  applyCam(ctx, cam, 1);
  const shrug = Math.sin((t - BND[5]) * 9) * .15;
  drawStick(ctx, suit('#8a7a5a', { tie: '#444', x: CX, y: 1780, s: 1000, shadow: false, armLen: 1.1, headTilt: shrug * .3,
    arms: { L: [2.0 + shrug, -.3], R: [2.0 - shrug, -.3] }, face: { eyes: 'wide', mouth: 'o', browAng: -.35, browUp: 1, look: [0, 0] } }));
  for (let i = 0; i < 3; i++) sweat(ctx, CX + 190 + i * 40, 880 + ((t * 120 + i * 60) % 120), 36, 1);
  scr(ctx); banner(ctx, 'FOR SALE', CX, 600, 130, kf(lt, [[.1, 0], [.4, 1]]), '#fff', '#d8312b');
} });

// 6: the Fertitta brothers, 2001
SHOTS.push({ start: BND[6], end: BND[7], tr: 'whip', draw(ctx, lt, t) {
  const cam = { x: 540, y: 960, z: 1 + lt * .04, r: 0 }; applyCam(ctx, cam, .5); officeBG(ctx, '#ffe9a8', '#f2d98a', 1560);
  rrect(ctx, 80, 560, 760, 420, 14); fillStroke(ctx, '#a8dcf7', 9); { const R = rng(4); ctx.save(); rrect(ctx, 80, 560, 760, 420, 14); ctx.clip(); for (let i = 0; i < 8; i++) { const w = 70 + R() * 60, h = 90 + R() * 200; rrect(ctx, 90 + i * 92, 980 - h, w, h, 4); fillStroke(ctx, ['#7e8cc4', '#9aa7d8', '#6f7bb4'][i % 3], 5); } ctx.restore(); }
  applyCam(ctx, cam, 1);
  const pop = t0 => kf(lt, [[t0, 0], [t0 + .35, 1, backOut]]);
  const hi = kf(lt, [[.8, 0], [1.2, 1]]);
  [[250, '#2a3f8f', .1, '#d8312b'], [700, '#3b7d4d', .3, '#f2b52a']].forEach(([x, c, d, tie], i) => { const k = pop(d); if (k > 0) drawStick(ctx, suit(c, { tie, x, y: 1800, s: 880 * k, shadow: false, bob: Math.sin(t * 5 + i) * .005, armLen: 1.15,
    arms: i ? { L: { ik: [-.3 * hi - .1, -.6], bend: -1 }, R: [.3, -.2] } : { R: { ik: [.3 * hi + .1, -.6], bend: 1 }, L: [.3, -.2] }, face: { eyes: hi > .5 ? 'happy' : 'normal', mouth: 'grin' } })); });
  scr(ctx); drawCalendar(ctx, CX, 330, .95, '2001', kf(lt, [[.05, 0], [.4, 1]]));
  banner(ctx, 'THE FERTITTA BROTHERS', CX, 820, 52, kf(lt, [[.2, 0], [.55, 1]]));
} });

// 7: $2 million
SHOTS.push({ start: BND[7], end: BND[8], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[7], two = wt('two', 1) - s0;
  const cam = { x: 540, y: 960, z: 1 + lt * .05, r: 0 }; applyCam(ctx, cam, .5); sunburst(ctx, CX, 900, t, '#3fcf6d', '#32bd5f', 20); applyCam(ctx, cam, 1);
  const opn = kf(lt, [[.15, 0], [.5, 1, backOut]]);
  drawBriefcase(ctx, CX + 90, 1560, 2.5, opn);
  if (lt > .5) for (let i = 0; i < 12; i++) { const k = lt - .5 - i * .06; if (k > 0) { const a = -1.5 + i * .27; drawBill(ctx, CX + Math.cos(a) * k * 520, 1100 - Math.sin(a + 1.25) * k * 560 + k * k * 900, 130, 68, k * 6 + i); } }
  scr(ctx);
  const pk = kf(lt, [[two, 0], [two + .25, 1, backOut]]);
  if (pk > 0) { ctx.save(); ctx.translate(CX, 480); ctx.scale(pk, pk); ctx.rotate(-.04); rrect(ctx, -390, -130, 780, 260, 44); fillStroke(ctx, '#fff', 12, '#1f7a3d'); text(ctx, '$2 MILLION', 0, -26, 118, '#1f7a3d', '#1f7a3d', 0, 'Poppins', 700); text(ctx, '(2001)', 0, 74, 64, '#1f7a3d', '#1f7a3d', 0, 'Poppins', 700); ctx.restore(); }
  flash(ctx, lt > two && lt < two + .06 ? .4 : 0);
} });

// 8: official rules
SHOTS.push({ start: BND[8], end: BND[9], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[8], ru = wt('rules', 1) - s0 - .1;
  const cam = { x: 540, y: 960, z: 1 + lt * .05, r: 0 }; applyCam(ctx, cam, .5); const g = ctx.createLinearGradient(0, 0, 0, 1900); g.addColorStop(0, '#2f63c9'); g.addColorStop(1, '#8fd0ff'); ctx.fillStyle = g; ctx.fillRect(-300, -300, 1700, 2500); applyCam(ctx, cam, 1);
  const pop = kf(lt, [[0, 0], [.3, 1, backOut]]);
  drawRulebook(ctx, CX, 900, 3.1 * pop, Math.floor(clamp((lt - .35) / .7) * 3.99));
  drawStick(ctx, { cols: PAL.navy, hat: 'none', belt: false, x: 160, y: 1700, s: 640, shadow: false, arms: { L: [.3, -.2], R: { ik: [.42, -.7], bend: 1 } }, face: { eyes: 'happy', mouth: 'grin' } });
  scr(ctx); drawStamp(ctx, 'OFFICIAL RULES', CX, 1130, 84, -.07, '#2fa84f', kf(lt, [[ru, 0], [ru + .2, 1]]));
} });

// 9: a reality show... (TV house)
SHOTS.push({ start: BND[9], end: BND[10], tr: 'whip', draw(ctx, lt, t) {
  const cam = { x: 540, y: 960, z: 1 + lt * .06, r: 0 };
  applyCam(ctx, cam, .4); const g = ctx.createLinearGradient(0, -200, 0, 1700); g.addColorStop(0, '#ff5db1'); g.addColorStop(1, '#7a2cc8'); ctx.fillStyle = g; ctx.fillRect(-300, -300, 1700, 2500); applyCam(ctx, cam, 1);
  const inside = (c, w, h) => { c.fillStyle = '#ffe9c8'; c.fillRect(-w / 2, -h / 2, w, h); c.fillStyle = '#b08968'; c.fillRect(-w / 2, 150, w, 200); rrect(c, -330, 60, 300, 130, 24); fillStroke(c, '#d8312b', 6);
    [[-200, '#2f63c9'], [30, '#f2b52a'], [230, '#3fa35b']].forEach(([x, col], i) => drawStick(c, mkF(col, { x, y: 300, s: 380, shadow: false, arms: { L: [1.4 + Math.sin(t * 7 + i) * .8, -.2], R: [1.4 - Math.sin(t * 7 + i) * .8, -.2] }, legs: { L: [.25, -.1], R: [.25, -.1] }, face: { eyes: 'squint', mouth: 'teeth' } }))); };
  drawTV(ctx, CX, 860, 800, 620, inside);
  const on = Math.floor(t * 2) % 2; rrect(ctx, 100, 450, 190, 66, 33); fillStroke(ctx, '#fff', 6); circle(ctx, 142, 483, 14); ctx.fillStyle = on ? '#e0192f' : '#8a1020'; ctx.fill(); text(ctx, 'LIVE', 224, 486, 38, '#e0192f', '#e0192f', 0, 'Poppins', 700);
  scr(ctx); drawCalendar(ctx, CX, 270, .7, '2005', kf(lt, [[wt('2005') - BND[9] - .1, 0], [wt('2005') - BND[9] + .25, 1]]));
  banner(ctx, 'REALITY SHOW', CX, 1190, 72, kf(lt, [[wt('reality') - BND[9] - .1, 0], [wt('reality') - BND[9] + .2, 1]]), '#fff', '#7a2cc8');
} });

// 10: THE ULTIMATE FIGHTER title card
SHOTS.push({ start: BND[10], end: BND[11], tr: 'cut', draw(ctx, lt, t) {
  scr(ctx); sunburst(ctx, CX, 800, t, '#ffd23a', '#ffbf1f', 20);
  const k1 = kf(lt, [[0, 0], [.25, 1, backOut]]), k2 = kf(lt, [[.2, 0], [.45, 1, backOut]]), k3 = kf(lt, [[.4, 0], [.6, 1, backOut]]);
  banner(ctx, 'THE ULTIMATE', CX, 620, 104, k1, '#fff', '#221c22'); banner(ctx, 'FIGHTER', CX, 830, 130, k2, '#e0392f', '#fff'); banner(ctx, '(2005)', CX, 1020, 64, k3, '#221c22', '#ffd23a');
  for (let i = 0; i < 6; i++) { const k = clamp((lt - .1 - i * .05) / .3); const a = i / 6 * TAU + .4; star5(ctx, CX + Math.cos(a) * 430 * easeOut(k), 820 + Math.sin(a) * 520 * easeOut(k), 44, t * 3 + i, i % 2 ? '#fff' : '#e0392f'); }
  flash(ctx, clamp(1 - lt * 9) * .7);
} });

// 11: made fighters stars
SHOTS.push({ start: BND[11], end: BND[12], tr: 'whip', draw(ctx, lt, t) {
  const st = wt('stars') - BND[11] - .05, cam = { x: 540 + handheld(t, 3)[0], y: 960, z: 1 + lt * .04, r: 0 };
  applyCam(ctx, cam, .4); const g = ctx.createLinearGradient(0, -200, 0, 1700); g.addColorStop(0, '#ff5db1'); g.addColorStop(1, '#7a2cc8'); ctx.fillStyle = g; ctx.fillRect(-300, -300, 1700, 2500);
  for (let i = 0; i < 16; i++) { const a = i / 16 * TAU; ctx.beginPath(); ctx.moveTo(480, 800); ctx.arc(480, 800, 2000, a + t * .05, a + t * .05 + .1); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,255,.08)'; ctx.fill(); }
  applyCam(ctx, cam, 1);
  ctx.beginPath(); ctx.moveTo(300, 1560); ctx.lineTo(660, 1560); ctx.lineTo(1160, 2200); ctx.lineTo(-200, 2200); ctx.closePath(); fillStroke(ctx, '#d8312b', 8);
  const flex = Math.sin(t * 7) * .5 + .5;
  drawStick(ctx, mkF('#e0392f', { x: CX, y: 1640, s: 1000, shades: true, armLen: 1.15, bob: Math.sin(t * 5) * .006, headTilt: Math.sin(t * 2) * .04,
    arms: lt > st ? { L: [2.7, .3], R: [2.7, .3] } : { L: { ik: [-.38 - flex * .05, -.82], bend: -1 }, R: { ik: [.38 + flex * .05, -.82], bend: 1 } }, legs: { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: 'normal', mouth: lt > st ? 'grin' : 'smirk', brow: false } }));
  scr(ctx); flashes(ctx, t * 2, 16, 3, 1);
  const k = lt - st; if (k > 0) { for (let i = 0; i < 7; i++) { const a = i / 7 * TAU + .3, r = 300 + 380 * easeOut(clamp(k / .5)); star5(ctx, CX + Math.cos(a) * r, 800 + Math.sin(a) * r * .8, 52, k * 4 + i, i % 2 ? '#ffe14d' : '#fff'); } flash(ctx, clamp(1 - k * 8) * .8); }
} });

// 12: 2016 calendar
SHOTS.push({ start: BND[12], end: BND[13], tr: 'whip', draw(ctx, lt, t) {
  scr(ctx); sunburst(ctx, CX, 900, t, '#3fcf6d', '#32bd5f', 22);
  drawCalendar(ctx, CX, 640, 1.8, '2016', kf(lt, [[0, 0], [.35, 1]]));
  const hi = kf(lt, [[.3, 0], [.7, 1]]);
  [[210, '#2a3f8f', 1], [760, '#7a4bc4', -1]].forEach(([x, c, sd], i) => drawStick(ctx, suit(c, { tie: '#fff', x, y: 1760, s: 800, shadow: false, armLen: 1.15, arms: i ? { L: { ik: [-.3 * hi - .1, -.6], bend: -1 }, R: [.3, -.2] } : { R: { ik: [.3 * hi + .1, -.6], bend: 1 }, L: [.3, -.2] }, face: { eyes: 'happy', mouth: 'grin' } })));
} });

// 13: the counter reaches $4,000,000,000
SHOTS.push({ start: BND[13], end: BND[14], tr: 'whip', draw(ctx, lt, t) {
  const dur = SH(13), a = .1, b = dur - .6;   // counter lands on exactly $4,000,000,000 and holds 0.6 s
  scr(ctx); sunburst(ctx, CX, 900, t, '#3fcf6d', '#32bd5f', 22);
  const n = Math.floor(clamp((lt - a) / (b - a)) * 15);
  for (let i = 0; i < n; i++) { const k = clamp((lt - a - i * (b - a) / 15) / .12); drawCashStack(ctx, CX + (i % 2 ? 8 : -8), 1560 - i * 70 - (1 - k) * 110, 420, 66); }
  const cnt = lt >= b ? 4e9 : kf(lt, [[a, 0], [b, 4e9, easeOut]]);
  const pk = kf(lt, [[0, 0], [.25, 1, backOut]]);
  ctx.save(); ctx.translate(CX, 390); ctx.scale(pk, pk); rrect(ctx, -420, -100, 840, 200, 46); fillStroke(ctx, '#fff', 12, '#1f7a3d'); text(ctx, '$' + Math.round(cnt).toLocaleString('en-US'), 0, 6, 88, '#1f7a3d', '#1f7a3d', 0, 'Poppins', 700); ctx.restore();
  const lab = kf(lt, [[b - .05, 0], [b + .15, 1, backOut]]);
  banner(ctx, '$4 BILLION (2016)', CX, 600, 60, lab, '#ffd23a', '#221c22');
  drawStick(ctx, suit('#f2b52a', { x: 130, y: 1800, s: 640, shadow: false, arms: lt > b ? { L: [2.6, .3], R: [2.6, .3] } : POSE.idle.arms, face: { eyes: lt > b ? 'happy' : 'wide', mouth: lt > b ? 'grin' : 'o', look: [.9, -.5] } }));
  if (lt > b) { for (let i = 0; i < 10; i++) { const k = lt - b - i * .04; if (k > 0) drawCoin(ctx, 90 + (i * 83) % 800, -40 + k * 1100 * (.7 + (i % 3) * .2), 34, t * 6 + i); } flash(ctx, clamp(1 - (lt - b) * 9) * .5); }
} });

// 14: the ban peels off the cage
SHOTS.push({ start: BND[14], end: BND[15], tr: 'whip', draw(ctx, lt, t) {
  const cam = { x: 540 + handheld(t, 4)[0], y: 1000, z: 1.02 + lt * .05, r: 0 };
  cageScene(ctx, cam, t, 1, { lit: true });
  scr(ctx); const k = clamp(lt / .8);
  if (k < 1) { ctx.save(); ctx.translate(CX + k * 700, 1020 + k * k * 700); ctx.rotate(-.12 - k * 3); ctx.globalAlpha = 1 - k * .6; drawStamp(ctx, 'BANNED', 0, 0, 230, 0, '#d8312b', 1); ctx.restore(); }
  flashes(ctx, t, 14, 7, 1);
} });

// 15: global business
SHOTS.push({ start: BND[15], end: BND[16], tr: 'cut', draw(ctx, lt, t) {
  scr(ctx); const g = ctx.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, '#0b0a2e'); g.addColorStop(1, '#2a1a63'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); drawStars(ctx, t, 90, 5);
  const gx = CX, gy = 1000, gr = 380, zoom = kf(lt, [[0, 1.4], [.4, 1, backOut]]);
  ctx.save(); ctx.translate(gx, gy); ctx.scale(zoom, zoom); ctx.translate(-gx, -gy); drawGlobe(ctx, gx, gy, gr, t);
  [[-190, -130], [160, -210], [-270, 80], [210, 50], [-40, 210], [60, -20], [-130, -270], [270, -100]].forEach(([px, py], i) => { const k = kf(lt, [[.05 + i * .06, 0], [.3 + i * .06, 1, backOut]]); if (k <= 0) return; ctx.save(); ctx.translate(gx + px, gy + py); ctx.scale(k, k); drawOctagon(ctx, 0, 14, 44, 16, 34, 'back', { mat: '#e0392f' }); drawOctagon(ctx, 0, 14, 44, 16, 34, 'front', { frontA: .5, rail: false }); ctx.restore(); });
  drawStick(ctx, mkF('#e0392f', { x: gx, y: gy - gr + 12, s: 340, shadow: false, arms: { L: [2.7 + Math.sin(t * 10) * .12, .3], R: [2.7 - Math.sin(t * 10) * .12, .3] }, legs: { L: [.35, -.1], R: [.35, -.1] }, face: { eyes: 'happy', mouth: 'grin', browUp: 1 } }));
  ctx.restore(); confetti(ctx, t, 60, 6, -100, 2200);
} });

// 16: the cage door swings open: loops into the hook
SHOTS.push({ start: BND[16], end: BND[17], tr: 'cut', draw(ctx, lt, t) {
  const cam = { x: 540, y: 1000, z: 1.04, r: 0 }, k = lerp(1, .12, easeOut(clamp(lt / .5)));
  cageScene(ctx, cam, t, k, { lit: true });
  scr(ctx); confetti(ctx, t, 40, 9, -100, 2200);
} });
