// ===== The history of the UFC in 30 seconds. Cues come from the real word times (WORDS). =====
const nz = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
const wt = (w, n = 0) => { const k = WORDS.filter(x => nz(x.w) === nz(w)); return k[Math.min(n, k.length - 1)].s; };
const LS = i => WORDS.find(x => x.line === i).s;
const BND = [0, LS(1) - .1, LS(2) - .1, LS(3) - .1, LS(4) - .1, LS(5) - .1, LS(6) - .1, LS(7) - .1, wt('biggest') - .14, WORDS[WORDS.length - 1].e + .7];
const FCOL = ['#e0392f', '#2f63c9', '#f2b52a', '#3fa35b', '#7a4bc4', '#ef7d3a', '#27a9a3', '#d95aa0'];
const mkF = (c, extra) => Object.assign({ cols: [c, c], belt: false, hat: 'none', prop: glovesProp('#2a2733') }, extra);
const guardArms = (t, ph = 0) => ({ L: { ik: [-.02, -.64 + Math.sin(t * 6 + ph) * .02], bend: -1 }, R: { ik: [.15, -.68 + Math.sin(t * 6 + ph + 1) * .02], bend: 1 } });
const walkLegs = (t, sp = 9, amp = .55) => ({ L: [Math.sin(t * sp) * amp + .05, -Math.max(0, Math.sin(t * sp + 1)) * .7], R: [-Math.sin(t * sp) * amp + .05, -Math.max(0, -Math.sin(t * sp + 1)) * .7] });
const handheld = (t, a = 4) => shake(t * .35, a, 1, 2);
const scr = ctx => { ctx.setTransform(1, 0, 0, 1, 0, 0); };
const flash = (ctx, a) => { if (a <= 0) return; ctx.save(); scr(ctx); ctx.fillStyle = `rgba(255,255,255,${clamp(a)})`; ctx.fillRect(0, 0, W, H); ctx.restore(); };
const SHOTS = [];

// ---------- A: 1993, eight fighters, no rules ----------
SHOTS.push({ start: BND[0], end: BND[1], tr: 'whip', draw(ctx, lt, t) {
  const hh = handheld(t, 3), cam = { x: 540 + hh[0], y: 1010 + hh[1], z: 1.1 + lt * .02, r: 0 };
  applyCam(ctx, cam, .3); arenaBG(ctx, t, { glowY: 1000 });
  applyCam(ctx, cam, .6); drawCrowd(ctx, t, 540, 2, { dim: true, excite: .35, seed: 5, sc: .9, armsP: .08, dy: 56 });
  applyCam(ctx, cam, 1);
  drawOctagon(ctx, 540, 1040, 430, 150, 380, 'back');
  const eT = wt('eight') - .35, noT = wt('no') - BND[0];
  const F = [];
  for (let i = 0; i < 8; i++) {
    const a = i / 8 * TAU + .35, tx = 540 + Math.cos(a) * 270, ty = 1050 + Math.sin(a) * 92, xs = Math.cos(a) > 0 ? 1320 : -240;
    const p = clamp((lt - (eT + i * .2)) / .95); if (lt < eT + i * .2) continue;
    const conv = kf(lt, [[noT, 0], [noT + .5, 1]]);
    let x = lerp(xs, tx, easeOut(p)); x = lerp(x, 540 + (i - 3.5) * 22, conv);
    const y = lerp(ty, 1040 + (i % 3) * 6, conv), moving = p < 1;
    const brawl = lt > noT;
    F.push({ y, draw: () => drawStick(ctx, mkF(FCOL[i], {
      x, y: y - (moving ? Math.abs(Math.sin(t * 10 + i)) * 12 : 0), s: 215 + (i % 3) * 14, shadow: !brawl, bob: Math.sin(t * 6 + i) * .004,
      legs: moving ? walkLegs(t + i, 11, .6) : { L: [.25, -.1], R: [.25, -.1] },
      arms: moving ? { L: [.3 - Math.sin(t * 11 + i) * .5, -.3], R: [.3 + Math.sin(t * 11 + i) * .5, -.3] } : guardArms(t, i),
      face: { eyes: brawl ? 'squint' : 'normal', mouth: brawl ? 'teeth' : (moving ? 'flat' : 'smirk'), browAng: .25, look: [x > 540 ? -.6 : .6, 0] } })) });
  }
  F.sort((a, b) => a.y - b.y).forEach(f => f.draw());
  drawOctagon(ctx, 540, 1040, 430, 150, 380, 'front', { rail: false });
  applyCam(ctx, cam, 1.25); drawCrowd(ctx, t, 1560, 2, { sil: '#120d22', sc: 1.7, dy: 120, armsP: .1, excite: .4, seed: 21 }); applyCam(ctx, cam, 1);
  // cartoon fight cloud
  const ck = kf(lt, [[noT + .15, 0], [noT + .7, 1, backOut]]);
  if (ck > 0) {
    const R0 = 250 * ck; for (let i = 0; i < 9; i++) { const a = i / 9 * TAU + t * .5; puff(ctx, 540 + Math.cos(a) * R0 * .62, 1020 + Math.sin(a) * R0 * .42, R0 * .5, t, '#f3efe6', 3 + i, 1); }
    puff(ctx, 540, 1020, R0 * .7, t, '#fbf8f0', 20, 1);
    for (let i = 0; i < 7; i++) { const a = i / 7 * TAU + t * 7, r1 = R0 * .45, r2 = R0 * (.95 + .2 * Math.sin(t * 20 + i)); line(ctx, 540 + Math.cos(a) * r1, 1020 + Math.sin(a) * r1 * .7, 540 + Math.cos(a) * r2, 1020 + Math.sin(a) * r2 * .7, 22, INK); circle(ctx, 540 + Math.cos(a) * r2, 1020 + Math.sin(a) * r2 * .7, 26); fillStroke(ctx, '#2a2733', 5); }
    for (let i = 0; i < 4; i++) star5(ctx, 540 + Math.cos(t * 3 + i * 1.6) * R0 * 1.0, 1020 + Math.sin(t * 3 + i * 1.6) * R0 * .55, 26, t * 4 + i, '#ffe14d');
  }
  scr(ctx);
  banner(ctx, '1993', 540, 330, 128, kf(lt, [[.05, 0], [.4, 1]]));
  banner(ctx, 'DENVER', 540, 505, 64, kf(lt, [[wt('denver') - BND[0], 0], [wt('denver') - BND[0] + .3, 1]]), '#fff');
  drawStamp(ctx, 'NO RULES', 540, 720, 104, -.07, '#d8312b', kf(lt, [[noT + .12, 0], [noT + .32, 1]]));
} });

// ---------- B: Royce Gracie flips a bigger man ----------
SHOTS.push({ start: BND[1], end: BND[2], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[1], slam = wt('beat') - s0 - .02;
  const sk = lt > slam && lt < slam + .6 ? shake(t * 3, 30 * Math.exp(-(lt - slam) * 6), 1, 1) : [0, 0];
  const zc = kf(lt, [[0, 1.05], [1.7, 1.0], [slam, .9], [4, .88]]), cx = kf(lt, [[0, 470], [1.7, 500], [slam, 740], [4, 760]]);
  const cam = { x: cx + sk[0], y: 1080 + sk[1], z: zc, r: 0 };
  ctx.save(); ctx.filter = 'blur(6px)'; applyCam(ctx, cam, .3); arenaBG(ctx, t, { glowY: 1000 }); applyCam(ctx, cam, .6); drawCrowd(ctx, t, 520, 3, { excite: .9, seed: 8, sc: 1.2, armsP: .2, dy: 70 }); ctx.restore();
  applyCam(ctx, cam, 1);
  drawOctagon(ctx, 640, 1460, 900, 290, 700, 'back');
  const FY = 1440;
  // big man
  const swingA = kf(lt, [[.95, 0], [1.2, -.5], [1.42, 1], [1.7, 0]]);   // wind-up then swing
  const throwP = clamp((lt - 1.75) / (slam - 1.75)), lean = lt < 1.75 ? 0 : 1.45 * Math.pow(throwP, 1.7);
  const lift = lt < 1.75 ? 0 : Math.sin(Math.min(1, throwP) * Math.PI) * 230;
  const bounce = lt > slam ? kf(lt, [[slam, 1.45], [slam + .1, 1.36], [slam + .28, 1.45]]) : lean;
  const bigX = lt < .9 ? lerp(760, 640, easeOut(lt / .9)) : 640;
  const lying = lt > slam;
  const dizzy = lt > slam + .15;
  const bigArms = lt < .9 ? { L: [.6 + Math.sin(t * 10) * .4, -.3], R: [.2, -.4] } : lt < 1.75 ? { L: { ik: [lerp(.2, -.62, Math.max(0, swingA)), lerp(-.3, -.62, Math.max(0, swingA))], bend: -1 }, R: guardArms(t).R } : lt < slam ? { L: [2.6, .2], R: [2.4, .2] } : { L: [1.6 + Math.sin(t * 16) * .45, -.1], R: [.9, -.2] };
  const bigY = FY + (lying ? Math.sin(1.45) * 70 : 0) - lift;
  drawStick(ctx, mkF('#d8312b', { x: bigX, y: bigY, s: 700, lean: bounce, armLen: 1.3, shadow: !lying || lt > slam,
    legs: lt < .9 ? walkLegs(t, 8, .4) : { L: [.22, -.08], R: [.22, -.08] }, arms: bigArms,
    face: dizzy ? { eyes: 'spiral', mouth: 'o', brow: false } : (lt > 1.75 ? { eyes: 'wide', mouth: 'o', browAng: -.35, browUp: 1 } : { eyes: 'normal', mouth: 'teeth', browAng: .4, look: [-.7, 0] }), t }));
  // Royce (white gi, brown belt)
  const duck = kf(lt, [[1.2, 1], [1.35, .8, easeOut], [1.7, .8], [1.9, 1]]);
  const rx = kf(lt, [[0, 290], [1.5, 290], [1.8, 430, easeOut]]);
  const win = lt > slam + .25;
  drawStick(ctx, { cols: ['#f6f1e8', '#f6f1e8'], hat: 'none', belt: true, x: rx, y: FY + 6, s: 540, squash: duck, bob: Math.sin(t * 7) * .01 * (lt < 1.2 ? 1 : 0),
    legs: win ? { L: [.35, -.1], R: [.35, -.1] } : { L: [.28, -.12 + Math.sin(t * 8) * .05], R: [.18, -.1] },
    arms: win ? { L: [2.7 + Math.sin(t * 9) * .1, .3], R: [2.7, .3] } : (lt > 1.55 && lt < slam ? { L: { ik: [.25, -.4], bend: -1 }, R: { ik: [.28, -.5], bend: 1 } } : guardArms(t, 2)),
    face: win ? { eyes: 'happy', mouth: 'grin', browUp: 1 } : { eyes: lt > 1.2 ? 'smug' : 'normal', mouth: 'smirk', browOne: 1, look: [1, 0] } });
  drawOctagon(ctx, 640, 1460, 900, 290, 700, 'front', { frontA: .3, rail: false });
  if (lt > 1.2 && lt < 1.7) { ctx.save(); ctx.globalAlpha = kf(lt, [[1.2, 1], [1.7, 0]]); motionLines(ctx, 420, 880, 220, 5, 1, 2); ctx.restore(); }
  // slam effects
  if (lt > slam) { const k = lt - slam; const bx = bigX + 700 * .88; puff(ctx, bx - 120, FY - 20, 150 * (1 + k * 1.2), t, '#efe3cf', 4, clamp(1 - k * 1.1)); puff(ctx, bx + 160, FY - 10, 130 * (1 + k * 1.2), t, '#efe3cf', 5, clamp(1 - k * 1.1)); if (k < .4) burst(ctx, bx, FY - 120, 240 * easeOut(k / .4) + 50, 12, '#ffd23a', 5); }
  if (dizzy) { const hx = bigX + 700 * .765 * Math.sin(1.45), hy = FY - 700 * .765 * Math.cos(1.45) - 90; for (let i = 0; i < 3; i++) star5(ctx, hx + Math.cos(t * 5 + i * 2.1) * 120, hy - 90 + Math.sin(t * 5 + i * 2.1) * 36, 34, t * 3 + i); }
  flash(ctx, lt > slam && lt < slam + .08 ? .7 : 0);
  const tapT = [0, .4, .8]; tapT.forEach((d, i) => { const k = lt - (slam + .5 + d); if (k > 0 && k < .6) { ctx.save(); ctx.globalAlpha = 1 - k / .6; text(ctx, 'tap', 1060 + i * 30, 1010 - k * 90, 74, '#fff', INK, 12, 'Poppins', 700); ctx.restore(); } });
} });

// ---------- C: politicians call it human cockfighting, states ban it ----------
SHOTS.push({ start: BND[2], end: BND[3], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[2], ck = wt('cockfighting') - s0 - .05, bn = wt('banned') - s0 - .04;
  const sk = lt > bn && lt < bn + .5 ? shake(t * 3, 24 * Math.exp(-(lt - bn) * 7), 1, 3) : [0, 0];
  const cam = { x: 540 + sk[0], y: 960 + sk[1], z: 1 + lt * .016, r: 0 };
  applyCam(ctx, cam, .4);
  ctx.fillStyle = '#bfe0f4'; ctx.fillRect(-300, -300, 1700, 2500);
  for (let i = 0; i < 30; i++) { const x = (i % 6) * 220 - 40, y = Math.floor(i / 6) * 330 + ((i % 2) * 90) - 120; star5(ctx, x, y, 22, 0, 'rgba(255,255,255,.7)'); }
  ctx.fillStyle = '#8c5a34'; ctx.fillRect(-300, 1380, 1700, 700); line(ctx, -300, 1380, 1400, 1380, 8);
  applyCam(ctx, cam, 1);
  drawFlag(ctx, 50, 560, 220, t); drawFlag(ctx, 810, 560, 220, t + 1);
  // TV
  const tvIn = (c, w, h) => {
    c.fillStyle = '#7b2d8e'; c.fillRect(-w / 2, -h / 2, w, h);
    if (lt < ck) {
      drawOctagon(c, 0, 55, 190, 62, 110, 'back'); const ph = t * 7;
      for (let i = 0; i < 2; i++) drawStick(c, mkF(i ? '#2f63c9' : '#e0392f', { x: i ? 50 : -50, y: 70, s: 120, shadow: false, arms: { L: [1.4 + Math.sin(ph + i * 2) * .8, -.2], R: [1.4 - Math.sin(ph + i * 2) * .8, -.2] }, legs: { L: [.25, -.1], R: [.25, -.1] }, face: { eyes: 'squint', mouth: 'teeth' } }));
      drawOctagon(c, 0, 55, 190, 62, 110, 'front');
    } else {
      c.fillStyle = '#d6ecff'; c.fillRect(-w / 2, -h / 2, w, h); c.fillStyle = '#9a6b3a'; c.fillRect(-w / 2, 60, w, 80);
      const pk = Math.max(0, Math.sin(t * 9)), pk2 = Math.max(0, Math.sin(t * 9 + 2.4)); drawRooster(c, -95, 50, .95, -.12 + pk * .08, 1, pk, '#c9442a'); drawRooster(c, 95, 50, .95, .12 - pk2 * .08, -1, pk2, '#2c6fb8');
      if (lt < ck + .25) burst(c, 0, -30, 120 * easeOut((lt - ck) / .25), 10, '#ffd23a', 2);
    }
  };
  drawTV(ctx, 540, 560, 660, 380, tvIn, lt > bn ? clamp(1 - (lt - bn - .25) * 1.5) * .8 : 0);
  if (lt > bn) { const k = clamp((lt - bn) / .18); drawStamp(ctx, 'BANNED', 540, 560, 150, -.12, '#d8312b', k); }
  // politician (behind podium)
  const pound = lt > ck - .2 ? Math.max(0, Math.sin((t - s0) * 9)) : 0;
  const ang = lt > ck - .3;
  drawStick(ctx, { cols: ['#2a3f8f', '#2a3f8f'], hat: 'none', belt: false, tie: '#d8312b', x: 540, y: 1680, s: 860, bob: Math.sin(t * 8) * (ang ? .006 : .002), headTilt: ang ? Math.sin(t * 7) * .04 : 0,
    arms: ang ? { L: [1.1 + pound * .5, -1.9 + pound * .2], R: [2.4 - pound * 1.4, .1] } : { L: [.9, -2.1], R: [.9, -2.1] }, armLen: 1.1,
    face: lt > bn + .1 ? { eyes: 'half', mouth: 'smirk', browAng: -.1 } : { eyes: ang ? 'wide' : 'normal', mouth: ang ? 'teeth' : 'o', browAng: ang ? .45 : 0, browUp: ang ? 0 : 1, look: [0, 0] } });
  drawPodium(ctx, 540, 1650, .64);
  if (lt > bn) { for (let i = 0; i < 3; i++) { const k = (lt - bn) - i * .08; if (k > 0) star5(ctx, 540 + (i - 1) * 300, 840 - k * 40, 26, k * 5); } }
} });

// ---------- D: 2001, Dana White and the Fertittas buy it for $2 million ----------
SHOTS.push({ start: BND[3], end: BND[4], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[3], dana = wt('Dana') - s0, bought = wt('bought') - s0, two = wt('two', 1) - s0, doll = wt('dollars') - s0;
  const hh = handheld(t, 3), cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1 + lt * .012, r: 0 };
  applyCam(ctx, cam, .5);
  ctx.fillStyle = '#ffe9a8'; ctx.fillRect(-300, -300, 1700, 2500); ctx.fillStyle = '#f2d98a'; ctx.fillRect(-300, 1320, 1700, 800);
  // window with skyline
  rrect(ctx, 130, 330, 820, 520, 14); fillStroke(ctx, '#a8dcf7', 9);
  ctx.save(); rrect(ctx, 130, 330, 820, 520, 14); ctx.clip(); const R = rng(4); for (let i = 0; i < 9; i++) { const w = 70 + R() * 60, h = 120 + R() * 220, x = 140 + i * 90; rrect(ctx, x, 850 - h, w, h, 4); fillStroke(ctx, ['#7e8cc4', '#9aa7d8', '#6f7bb4'][i % 3], 5); } ctx.restore();
  line(ctx, 540, 330, 540, 850, 9, INK); rrect(ctx, 130, 330, 820, 520, 14); fillStroke(ctx, null, 9);
  applyCam(ctx, cam, 1);
  // sellers + buyers
  const bx = [120, 340, 560], bcol = ['#2a3f8f', '#3b7d4d', '#7a4bc4'];
  const pop = (t0) => kf(lt, [[t0, 0], [t0 + .35, 1, backOut]]);
  const people = [
    { x: bx[0], col: bcol[0], at: dana, bald: true, tie: '#d8312b' }, { x: bx[1], col: bcol[1], at: wt('Fertitta') - s0, tie: '#f2b52a' }, { x: bx[2], col: bcol[2], at: wt('Fertitta') - s0 + .25, tie: '#fff' } ];
  const sellerHappy = lt > doll - .1;
  for (const p of people) { const k = p.at < 0 ? 1 : pop(Math.max(0, p.at - .15)); if (k <= 0) continue; drawStick(ctx, { cols: [p.col, p.col], hat: 'none', belt: false, tie: p.tie, x: p.x, y: 1625, s: 600 * k, shadow: false, bob: Math.sin(t * 5 + p.x) * .005,
    arms: lt > bought ? { L: [.5, -.3], R: { ik: [.34, -.35], bend: 1 } } : POSE.idle.arms, face: { eyes: 'normal', mouth: lt > two ? 'grin' : 'smirk', look: [.8, 0] } }); }
  const sk = pop(.2);
  drawStick(ctx, { cols: PAL.yellow, hat: 'none', belt: false, tie: '#8a5a2c', x: 905, y: 1625, s: 620 * sk, shadow: false, bob: Math.sin(t * 5) * .005, arms: sellerHappy ? { L: [2.5, .3], R: [2.5, .3] } : POSE.idle.arms,
    face: sellerHappy ? { eyes: 'happy', mouth: 'grin', browUp: 1 } : { eyes: lt > bought ? 'wide' : 'normal', mouth: lt > bought ? 'o' : 'flat', look: [-.8, 0] } });
  // desk
  rrect(ctx, -80, 1430, 1240, 80, 16); fillStroke(ctx, '#a8693a', 8); rrect(ctx, -80, 1508, 1240, 700, 0); fillStroke(ctx, '#8a5430', 8);
  // briefcase slides across the desk
  const slide = kf(lt, [[bought - .1, 0], [bought + .55, 1]]), opn = kf(lt, [[bought + .6, 0], [bought + .95, 1, backOut]]);
  drawBriefcase(ctx, lerp(300, 730, slide), 1430, 1.2, opn);
  if (lt > two) { for (let i = 0; i < 9; i++) { const k = lt - two - i * .05; if (k > 0) { const a = -1.3 + i * .32; drawBill(ctx, 730 + Math.cos(a) * k * 380, 1160 - Math.sin(a + 1.2) * k * 330 + k * k * 700, 100, 52, k * 6 + i); } } }
  scr(ctx);
  drawCalendar(ctx, 540, 215, .78, '2001', kf(lt, [[.05, 0], [.4, 1]]));
  const pr = kf(lt, [[two, 0], [two + .3, 1, backOut]]);
  if (pr > 0) { ctx.save(); ctx.translate(540, 1000); ctx.scale(pr, pr); ctx.rotate(-.05); ctx.font = '700 120px Poppins'; const w = 740; rrect(ctx, -w / 2, -92, w, 184, 40); fillStroke(ctx, '#fff', 12, '#2f8a43'); text(ctx, '$2 million', 0, 8, 120, '#2f8a43', '#2f8a43', 0, 'Poppins', 700); ctx.restore(); }
} });

// ---------- E: weight classes, gloves, rules ----------
SHOTS.push({ start: BND[4], end: BND[5], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[4], wc = wt('weight') - s0 - .08, gl = wt('gloves') - s0 - .08, ru = wt('rules', 1) - s0 - .08;
  scr(ctx); sunburst(ctx, 540, 760, t, '#ffd23a', '#ffbf1f', 20);
  const card = (k, y, from) => { if (k <= 0) return; const x = lerp(from > 0 ? 1500 : -500, 540, easeOut(Math.min(1, k * 1.15))); ctx.save(); ctx.translate(x, y); ctx.rotate((1 - Math.min(1, k)) * from * .12); rrect(ctx, -440, -160, 880, 320, 40); fillStroke(ctx, '#fff', 12); ctx.restore(); return x; };
  const k1 = kf(lt, [[wc, 0], [wc + .3, 1]]), k2 = kf(lt, [[gl, 0], [gl + .3, 1]]), k3 = kf(lt, [[ru, 0], [ru + .3, 1]]);
  const cy = [420, 770, 1120];
  let x;
  if ((x = card(k1, cy[0], 1))) { const sw = x - 540; drawScaleIcon(ctx, 215 + sw, cy[0] + 95, 1.5, Math.sin(t * 5) * .08);
    [[170, '#f2b52a'], [220, '#2f63c9'], [275, '#e0392f']].forEach(([s, c], i) => drawStick(ctx, { cols: [c, c], hat: 'none', belt: false, x: 480 + sw + i * 150, y: cy[0] + 135, s, shadow: false, bob: Math.sin(t * 6 + i) * .01, face: { eyes: 'normal', mouth: 'smile' } })); }
  if ((x = card(k2, cy[1], -1))) { const sw = x - 540; drawGloveIcon(ctx, 390 + sw, cy[1] + 10, 1.45, -.3 + Math.sin(t * 6) * .05, '#e0392f'); drawGloveIcon(ctx, 700 + sw, cy[1] + 10, 1.45, .3 - Math.sin(t * 6) * .05, '#2f63c9'); }
  if ((x = card(k3, cy[2], 1))) { const sw = x - 540; drawRulebook(ctx, 540 + sw, cy[2] + 5, 1.1, Math.floor(clamp((lt - ru - .25) / .3) * 3.99)); }
  [[k1, cy[0]], [k2, cy[1]], [k3, cy[2]]].forEach(([k, y], i) => { if (k > .98 && k < 1.0) {} });
} });

// ---------- F: a reality show makes fighters stars ----------
SHOTS.push({ start: BND[5], end: BND[6], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[5], st = wt('stars') - s0 - .05;
  const hh = handheld(t, 3), cam = { x: 540 + hh[0], y: 960 + hh[1], z: 1 + lt * .03, r: 0 };
  applyCam(ctx, cam, .4);
  const g = ctx.createLinearGradient(0, -200, 0, 1700); g.addColorStop(0, '#ff5db1'); g.addColorStop(1, '#7a2cc8'); ctx.fillStyle = g; ctx.fillRect(-300, -300, 1700, 2500);
  for (let i = 0; i < 16; i++) { const a = i / 16 * TAU; ctx.beginPath(); ctx.moveTo(540, 800); ctx.arc(540, 800, 2000, a + t * .05, a + t * .05 + .1); ctx.closePath(); ctx.fillStyle = 'rgba(255,255,255,.08)'; ctx.fill(); }
  applyCam(ctx, cam, 1);
  // marquee
  rrect(ctx, 90, 250, 900, 190, 28); fillStroke(ctx, '#2a1450', 10);
  for (let i = 0; i < 17; i++) { const bx = 120 + i * 52; for (const by of [262, 428]) { circle(ctx, bx, by, 9); ctx.fillStyle = (Math.floor(t * 6) + i) % 2 ? '#ffe14d' : '#fff7c8'; ctx.fill(); } }
  text(ctx, 'REALITY SHOW', 540, 345, 92, '#ffe14d', '#2a1450', 14, 'Poppins', 700);
  // live pill
  const on = Math.floor(t * 2) % 2; rrect(ctx, 100, 470, 180, 64, 32); fillStroke(ctx, '#fff', 6); circle(ctx, 140, 502, 14); ctx.fillStyle = on ? '#e0192f' : '#8a1020'; ctx.fill(); text(ctx, 'LIVE', 216, 505, 36, '#e0192f', '#e0192f', 0, 'Poppins', 700);
  // red carpet
  ctx.beginPath(); ctx.moveTo(330, 1500); ctx.lineTo(750, 1500); ctx.lineTo(1250, 2200); ctx.lineTo(-170, 2200); ctx.closePath(); fillStroke(ctx, '#d8312b', 8);
  const rise = kf(lt, [[0, 1700], [.4, 1500, backOut]]);
  const flex = lt > .5 ? Math.sin((t - s0) * 7) * .5 + .5 : 0;
  drawStick(ctx, mkF('#e0392f', { x: 540, y: rise, s: 960, shades: true, prop: glovesProp('#2a2733'), armLen: 1.15, bob: Math.sin(t * 5) * .006, headTilt: Math.sin(t * 2) * .04,
    arms: lt > st ? { L: [2.7, .3], R: [2.7, .3] } : { L: { ik: [-.38 - flex * .05, -.82 - flex * .08], bend: -1 }, R: { ik: [.38 + flex * .05, -.82 - flex * .08], bend: 1 } },
    legs: { L: [.3, -.1], R: [.3, -.1] }, face: { eyes: 'normal', mouth: lt > st ? 'grin' : 'smirk', brow: false } }));
  scr(ctx);
  flashes(ctx, t * (lt > st - .6 ? 2 : 1), lt > .3 ? 16 : 0, 3, 1);
  const k = lt - st; if (k > 0) { for (let i = 0; i < 7; i++) { const a = i / 7 * TAU + .3, r = 300 + 420 * easeOut(clamp(k / .5)); star5(ctx, 540 + Math.cos(a) * r, 880 + Math.sin(a) * r * .8, 52 * (1 - clamp(k - .5) * .5), k * 4 + i, i % 2 ? '#ffe14d' : '#fff'); } flash(ctx, clamp(1 - k * 8) * .8); }
} });

// ---------- G: 2016, sold for four billion ----------
SHOTS.push({ start: BND[6], end: BND[7], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[6], sold = wt('sold') - s0, four = wt('four') - s0, bil = wt('billion') - s0;
  scr(ctx); sunburst(ctx, 540, 900, t, '#3fcf6d', '#32bd5f', 22);
  drawCalendar(ctx, 540, 330, .8, '2016', kf(lt, [[.05, 0], [.4, 1]]) * (lt < sold ? 1 : 0));
  // tower of bundles
  const n = Math.floor(clamp((lt - (sold - .05)) / (bil - sold + .75)) * 15);
  for (let i = 0; i < n; i++) { const k = clamp((lt - (sold - .05) - i * (bil - sold + .75) / 15) / .15); drawCashStack(ctx, 540 + (i % 2 ? 8 : -8), 1500 - i * 72 - (1 - k) * 120, 360, 68); }
  // counter
  const cnt = kf(lt, [[four - .05, 0], [bil + .7, 4e9, easeOut]]);
  if (lt > sold - .1) { const v = Math.round(cnt); const s = '$' + v.toLocaleString('en-US'); const pk = kf(lt, [[sold - .1, 0], [sold + .3, 1, backOut]]); ctx.save(); ctx.translate(540, 330); ctx.scale(pk, pk); rrect(ctx, -470, -90, 940, 180, 44); fillStroke(ctx, '#fff', 12, '#1f7a3d'); text(ctx, s, 0, 6, 92, '#1f7a3d', '#1f7a3d', 0, 'Poppins', 700); ctx.restore(); }
  // seller below, amazed
  const wob = Math.sin(t * 9) * .02;
  drawStick(ctx, { cols: PAL.yellow, hat: 'none', belt: false, tie: '#8a5a2c', x: 180, y: 1520, s: 520, shadow: true, headTilt: lt > bil ? wob : 0, arms: lt > bil ? { L: [2.6, .3], R: [2.6, .3] } : POSE.idle.arms,
    face: lt > bil ? { eyes: 'happy', mouth: 'grin', browUp: 1 } : { eyes: lt > sold ? 'wide' : 'normal', mouth: lt > sold ? 'o' : 'flat', look: [.9, -.5] } });
  drawStick(ctx, { cols: PAL.blue, hat: 'none', belt: false, tie: '#d8312b', x: 900, y: 1520, s: 520, shadow: true, arms: lt > bil ? { L: [2.6, .3], R: [2.6, .3] } : POSE.idle.arms, face: { eyes: lt > bil ? 'happy' : 'normal', mouth: lt > sold ? 'grin' : 'smirk' } });
  if (lt > bil) { for (let i = 0; i < 14; i++) { const k = lt - bil - i * .06; if (k > 0) { drawCoin(ctx, 120 + (i * 83) % 900, -60 + k * 900 * (.7 + (i % 3) * .2), 34, t * 6 + i); } } }
} });

// ---------- H1: nobody wanted it, then the arena fills ----------
SHOTS.push({ start: BND[7], end: BND[8], tr: 'whip', draw(ctx, lt, t) {
  const s0 = BND[7], bec = wt('became') - s0 - .05;
  const big = lt > bec;
  const hh = handheld(t, big ? 7 : 3), cam = { x: 540 + hh[0], y: 1000 + hh[1], z: kf(lt, [[0, 1.5], [bec, 1.35], [bec + .5, 1.0], [bec + 1.8, .94]]), r: 0 };
  applyCam(ctx, cam, .3); arenaBG(ctx, t, { glowY: 1000, mid: big ? '#4a2480' : '#2a1d4a' });
  applyCam(ctx, cam, .6);
  if (!big) drawCrowd(ctx, t, 620, 1, { dim: true, excite: .15, seed: 12, sc: .9, armsP: 0 });
  else drawCrowd(ctx, t, 330, 5, { excite: 1.7, seed: 13, sc: .8, armsP: .55, dy: 64, speed: 8 });
  applyCam(ctx, cam, 1);
  drawOctagon(ctx, 540, 1060, 430, 150, 380, 'back');
  // two fighters trade, one falls on "became"
  const ph = t * 5;
  const kd = clamp((lt - bec) / .3);
  drawStick(ctx, mkF('#2f63c9', { x: 380, y: 1060, s: 330, bob: Math.sin(t * 7) * .004, legs: { L: [.25, -.1], R: [.25, -.1] }, arms: { L: { ik: [.1 + Math.max(0, Math.sin(ph)) * .3, -.62], bend: -1 }, R: guardArms(t).R }, face: { eyes: 'squint', mouth: 'teeth', browAng: .3 } }));
  drawStick(ctx, mkF('#e0392f', { x: 700 + kd * 90, y: 1060 + kd * 22, s: 330, lean: kd * -1.45, legs: { L: [.25, -.1], R: [.25, -.1] }, arms: kd > 0 ? { L: [1.2, -.1], R: [1.8, -.2] } : { L: guardArms(t).L, R: { ik: [-.1 - Math.max(0, Math.sin(ph + 2)) * .3, -.62], bend: 1 } }, face: kd > 0 ? { eyes: 'spiral', mouth: 'o', brow: false } : { eyes: 'squint', mouth: 'teeth', browAng: .3 }, t }));
  drawOctagon(ctx, 540, 1060, 430, 150, 380, 'front', { rail: false });
  applyCam(ctx, cam, 1.25); drawCrowd(ctx, t, 1600, 2, { sil: '#120d22', sc: 1.7, dy: 120, armsP: big ? .5 : .05, excite: big ? 1.6 : .3, seed: 22 }); applyCam(ctx, cam, 1);
  if (big) { flashes(ctx, t, 18, 7, 1); confetti(ctx, t - s0, 90, 4, -120, 2300); if (lt - bec < .25) burst(ctx, 540, 1000, 260 * easeOut((lt - bec) / .25), 12, '#ffd23a', 5); }
  scr(ctx);
  if (big) flash(ctx, clamp(1 - (lt - bec) * 7) * .7);
  // empty seats gag: spotlight circle at start
  if (!big) { const a = .55; ctx.fillStyle = `rgba(5,3,15,${a})`; ctx.fillRect(0, 0, W, 520); }
} });

// ---------- H2: biggest in the world ----------
SHOTS.push({ start: BND[8], end: BND[9], tr: 'cut', draw(ctx, lt, t) {
  const s0 = BND[8];
  scr(ctx); const g = ctx.createLinearGradient(0, 0, 0, 1920); g.addColorStop(0, '#0b0a2e'); g.addColorStop(1, '#2a1a63'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); drawStars(ctx, t, 90, 5);
  const gx = 540, gy = 1010, gr = 370 * (1 + .03 * Math.sin(t * 2)), zoom = kf(lt, [[0, 1.5], [.6, 1, backOut]]);
  ctx.save(); ctx.translate(gx, gy); ctx.scale(zoom, zoom); ctx.translate(-gx, -gy);
  drawGlobe(ctx, gx, gy, gr, t);
  const pins = [[-190, -130], [160, -210], [-270, 80], [210, 50], [-40, 210], [60, -20], [-130, -270], [270, -100]];
  pins.forEach(([px, py], i) => { const k = kf(lt, [[.1 + i * .1, 0], [.4 + i * .1, 1, backOut]]); if (k <= 0) return; ctx.save(); ctx.translate(gx + px, gy + py); ctx.scale(k, k); drawOctagon(ctx, 0, 14, 44, 16, 34, 'back', { mat: '#e0392f', mat2: '#b42a22' }); drawOctagon(ctx, 0, 14, 44, 16, 34, 'front', { frontA: .5 }); ctx.restore(); });
  drawStick(ctx, mkF('#e0392f', { x: gx, y: gy - gr + 12, s: 330, shadow: false, arms: { L: [2.7 + Math.sin(t * 10) * .12, .3], R: [2.7 - Math.sin(t * 10) * .12, .3] }, legs: { L: [.35, -.1], R: [.35, -.1] }, face: { eyes: 'happy', mouth: 'grin', browUp: 1 }, bob: Math.sin(t * 6) * .01 }));
  ctx.restore();
  const sp = kf(lt, [[.8, 0], [1.0, 1], [1.5, 0]]); if (sp > 0) { sparkle(ctx, 300, 520, 70 * sp, sp); sparkle(ctx, 800, 620, 55 * sp, sp); sparkle(ctx, 640, 380, 45 * sp, sp); }
  confetti(ctx, t - s0, 50, 6, -100, 2200);
} });
