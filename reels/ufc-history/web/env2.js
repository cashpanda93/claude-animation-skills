// ---------- UFC-history props: arena, octagon cage, crowd, office, cash, icons ----------
const octPts = (cx, cy, rx, ry, rot = Math.PI / 8) => Array.from({ length: 8 }, (_, i) => { const a = rot + i * TAU / 8; return [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; });

function lattice(ctx, quad, gap = 26, col = 'rgba(210,225,240,.55)', lw = 2.5) {
  const xs = quad.map(p => p[0]), ys = quad.map(p => p[1]);
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  ctx.save(); path(ctx, quad); ctx.clip(); ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.beginPath();
  const h = y1 - y0;
  for (let x = x0 - h; x < x1 + h; x += gap) { ctx.moveTo(x, y0); ctx.lineTo(x + h, y1); ctx.moveTo(x + h, y0); ctx.lineTo(x, y1); }
  ctx.stroke(); ctx.restore();
}
// part 'back' = floor + far fence; part 'front' = near fence + posts (draw after the fighters)
function drawOctagon(ctx, cx, cy, rx, ry, fh, part = 'back', o = {}) {
  const P = octPts(cx, cy, rx, ry);
  const matA = o.mat || '#2d63c4', matB = o.mat2 || '#1d46a0';
  if (part === 'back') {
    // apron + floor
    const ap = octPts(cx, cy + 14, rx * 1.1, ry * 1.12); path(ctx, ap); fillStroke(ctx, '#15121a', 6);
    path(ctx, P); ctx.fillStyle = matA; ctx.fill();
    ctx.save(); path(ctx, P); ctx.clip(); const g = ctx.createRadialGradient(cx, cy, 10, cx, cy, rx); g.addColorStop(0, 'rgba(255,255,255,.18)'); g.addColorStop(1, 'rgba(0,0,40,.3)'); ctx.fillStyle = g; ctx.fillRect(cx - rx, cy - ry, rx * 2, ry * 2);
    ctx.strokeStyle = 'rgba(255,255,255,.55)'; ctx.lineWidth = 6; ellipse(ctx, cx, cy, rx * .34, ry * .34); ctx.stroke(); ctx.restore();
    path(ctx, P); fillStroke(ctx, null, 8);
    // back fence: edges whose midpoint is above the centre
    for (let i = 0; i < 8; i++) {
      const a = P[i], b = P[(i + 1) % 8]; if ((a[1] + b[1]) / 2 > cy + 2) continue;
      const q = [a, b, [b[0], b[1] - fh], [a[0], a[1] - fh]];
      path(ctx, q); ctx.fillStyle = 'rgba(15,12,35,.35)'; ctx.fill(); lattice(ctx, q); path(ctx, q); fillStroke(ctx, null, 7, '#2a2733');
      // padded top rail
      line(ctx, a[0], a[1] - fh, b[0], b[1] - fh, 16, '#d8312b'); line(ctx, a[0], a[1] - fh, b[0], b[1] - fh, 5, '#ff7a6e');
    }
    for (let i = 0; i < 8; i++) { const a = P[i]; if (a[1] > cy + 2) continue; line(ctx, a[0], a[1], a[0], a[1] - fh - 8, 12, '#2a2733'); }
  } else {
    for (let i = 0; i < 8; i++) {
      const a = P[i], b = P[(i + 1) % 8]; if ((a[1] + b[1]) / 2 <= cy + 2) continue;
      const q = [a, b, [b[0], b[1] - fh], [a[0], a[1] - fh]];
      ctx.save(); ctx.globalAlpha = o.frontA == null ? .4 : o.frontA; lattice(ctx, q, 26, 'rgba(225,235,250,.9)', 2.5); ctx.restore();
      if (o.rail !== false) { line(ctx, a[0], a[1] - fh, b[0], b[1] - fh, 16, '#d8312b'); line(ctx, a[0], a[1] - fh, b[0], b[1] - fh, 5, '#ff7a6e'); }
    }
    for (let i = 0; i < 8; i++) { const a = P[i]; if (a[1] <= cy + 2) continue; line(ctx, a[0], a[1], a[0], a[1] - fh - 8, o.rail === false ? 8 : 14, '#2a2733'); }
  }
}

function drawSpot(ctx, x, y, bx, by, w0, w1, col, a) {
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createLinearGradient(x, y, bx, by);
  g.addColorStop(0, `rgba(${col},${.55 * a})`); g.addColorStop(1, `rgba(${col},${.05 * a})`);
  const d = Math.hypot(bx - x, by - y), nx = -(by - y) / d, ny = (bx - x) / d;
  path(ctx, [[x + nx * w0, y + ny * w0], [x - nx * w0, y - ny * w0], [bx - nx * w1, by - ny * w1], [bx + nx * w1, by + ny * w1]]); ctx.fillStyle = g; ctx.fill(); ctx.restore();
}
function arenaBG(ctx, t, o = {}) {
  const g = ctx.createLinearGradient(0, -400, 0, 1500); g.addColorStop(0, o.top || '#150f33'); g.addColorStop(.55, o.mid || '#3a1f6b'); g.addColorStop(1, o.bot || '#7a2a73');
  ctx.fillStyle = g; ctx.fillRect(-900, -900, 2900, 3600);
  // haze glow behind the cage
  const rg = ctx.createRadialGradient(540, o.glowY || 900, 20, 540, o.glowY || 900, 900); rg.addColorStop(0, 'rgba(255,190,110,.45)'); rg.addColorStop(1, 'rgba(255,120,80,0)'); ctx.fillStyle = rg; ctx.fillRect(-900, -900, 2900, 3600);
  // truss + lights
  line(ctx, -200, 70, 1300, 70, 18, '#2c2640'); line(ctx, -200, 70, 1300, 70, 6, '#4a4366');
  for (let i = 0; i < 6; i++) { const x = 40 + i * 200; const sw = Math.sin(t * 1.3 + i * 1.7) * 90; circle(ctx, x, 90, 26); fillStroke(ctx, '#ffe9a8', 5); drawSpot(ctx, x, 95, x + sw + (i - 2.5) * 40, 1100, 18, 120, ['255,230,150', '150,200,255', '255,150,200'][i % 3], .8); }
}
function drawCrowd(ctx, t, y0, rows, o = {}) {
  const R = rng(o.seed || 9), cols = ['#e0392f', '#2f63c9', '#f2b52a', '#3fa35b', '#7a4bc4', '#ef7d3a', '#27a9a3', '#d95aa0'];
  for (let r = 0; r < rows; r++) {
    const y = y0 + r * (o.dy || 60), sc = (o.sc || 1) * (1 + r * (o.grow || .08)), n = Math.round(14 / sc) + 2, step = 1300 / n;
    for (let i = 0; i < n; i++) {
      const x = -110 + i * step + (r % 2) * step / 2 + (R() - .5) * 16, ph = R() * 6, bob = Math.abs(Math.sin(t * (o.speed || 5) + ph)) * 16 * sc * (o.excite || 1);
      const col = cols[(i * 3 + r * 5) % cols.length], hs = 34 * sc; const yy = y - bob;
      const arms = R() < (o.armsP || .25);
      ctx.save(); ctx.translate(x, yy);
      if (arms) { const w = Math.sin(t * 9 + ph) * .25; for (const sd of [-1, 1]) line(ctx, sd * hs * .9, hs * .5, sd * hs * (1.5 + w), -hs * 1.5, hs * .42, '#2a2433'); }
      rrect(ctx, -hs * 1.15, hs * .55, hs * 2.3, hs * 2.2, hs * .7); fillStroke(ctx, o.sil || col, 4);
      circle(ctx, 0, 0, hs); fillStroke(ctx, o.sil || (o.dim ? '#c9bfae' : HEAD), 4);
      if (!o.sil && R() < .5) { circle(ctx, -hs * .35, -hs * .05, hs * .1); ctx.fillStyle = INK; ctx.fill(); circle(ctx, hs * .35, -hs * .05, hs * .1); ctx.fill(); ctx.beginPath(); ctx.arc(0, hs * .2, hs * .35, .2, Math.PI - .2); ctx.lineWidth = 3; ctx.strokeStyle = INK; ctx.stroke(); }
      ctx.restore();
    }
  }
}
function flashes(ctx, t, n = 14, seed = 3, a = 1) {
  const R = rng(seed); ctx.save(); ctx.globalCompositeOperation = 'lighter';
  for (let i = 0; i < n; i++) { const x = R() * W, y = 380 + R() * 700, ph = R() * 5, k = Math.max(0, Math.sin(t * (4 + R() * 5) + ph) - .86) / .14; if (k > 0) { const g = ctx.createRadialGradient(x, y, 0, x, y, 70 * k + 10); g.addColorStop(0, `rgba(255,255,255,${.95 * k * a})`); g.addColorStop(1, 'rgba(255,255,255,0)'); ctx.fillStyle = g; ctx.fillRect(x - 90, y - 90, 180, 180); } }
  ctx.restore();
}
function confetti(ctx, t, n = 70, seed = 4, y0 = -100, spread = 2200) {
  const R = rng(seed), cols = ['#ffd23a', '#ff4d6d', '#3ad1ff', '#7be07b', '#ffffff', '#c06bff'];
  for (let i = 0; i < n; i++) { const x0 = R() * W, sp = 260 + R() * 360, ph = R() * 9, y = y0 + ((t * sp + R() * spread) % (spread)); const x = x0 + Math.sin(t * 3 + ph) * 40; ctx.save(); ctx.translate(x, y); ctx.rotate(t * 5 + ph); ctx.scale(1, Math.abs(Math.sin(t * 6 + ph)) + .15); ctx.fillStyle = cols[i % cols.length]; ctx.fillRect(-9, -5, 18, 10); ctx.restore(); }
}
function motionLines(ctx, x, y, len, n, dir = 1, seed = 2, col = 'rgba(255,255,255,.85)') {
  const R = rng(seed); for (let i = 0; i < n; i++) { const yy = y + (R() - .5) * 220, l = len * (.6 + R() * .6), xx = x + (R() - .5) * 60; line(ctx, xx, yy, xx - dir * l, yy, 7, col); }
}
function sunburst(ctx, cx, cy, t, c1, c2, n = 18, R = 2200) {
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(t * .08);
  ctx.fillStyle = c1; ctx.fillRect(-R, -R, 2 * R, 2 * R); ctx.fillStyle = c2;
  for (let i = 0; i < n; i++) { const a0 = i / n * TAU, a1 = a0 + TAU / n / 2; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(a0) * R, Math.sin(a0) * R); ctx.lineTo(Math.cos(a1) * R, Math.sin(a1) * R); ctx.closePath(); ctx.fill(); }
  ctx.restore();
}
// ---------- politicians ----------
function drawPodium(ctx, x, y, s, mics = true) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  ctx.beginPath(); ctx.moveTo(-190, -520); ctx.lineTo(190, -520); ctx.lineTo(160, 0); ctx.lineTo(-160, 0); ctx.closePath(); fillStroke(ctx, '#7a4a2c', 7);
  rrect(ctx, -215, -560, 430, 56, 12); fillStroke(ctx, '#9a6236', 7);
  circle(ctx, 0, -300, 62); fillStroke(ctx, '#e8c04a', 6); star5(ctx, 0, -300, 36, 0, '#2f63c9');
  if (mics) for (const dx of [-60, 60]) { line(ctx, dx, -560, dx * 1.2, -690, 8, '#2a2733'); ellipse(ctx, dx * 1.2, -702, 20, 28); fillStroke(ctx, '#3a3744', 5); }
  ctx.restore();
}
function drawFlag(ctx, x, y, w, t) {
  const h = w * .62; ctx.save(); ctx.translate(x, y);
  for (let i = 0; i < 7; i++) { rrect(ctx, 0, i * h / 7 + Math.sin(t * 2 + i * .5) * 3, w, h / 7 + 1, 0); ctx.fillStyle = i % 2 ? '#fff' : '#d8312b'; ctx.fill(); }
  rrect(ctx, 0, 0, w * .42, h * 4 / 7, 0); ctx.fillStyle = '#2a3f8f'; ctx.fill();
  for (let i = 0; i < 12; i++) circle(ctx, 14 + (i % 4) * (w * .1), 16 + Math.floor(i / 4) * (h * .15), 3.5), ctx.fillStyle = '#fff', ctx.fill();
  rrect(ctx, 0, 0, w, h, 0); fillStroke(ctx, null, 6); line(ctx, 0, -20, 0, h + 380, 12, '#c9a14a'); ctx.restore();
}
function drawRooster(ctx, x, y, s, ang = 0, flip = 1, peck = 0, col = '#c9442a') {
  ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s); ctx.rotate(ang);
  // legs
  for (const dx of [-14, 14]) { line(ctx, dx, 0, dx + 2, 44, 7, '#e0a02a'); line(ctx, dx + 2, 44, dx + 22, 48, 6, '#e0a02a'); }
  // tail
  for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.ellipse(-52, -30 - i * 4, 54, 16, -.9 - i * .24, 0, TAU); fillStroke(ctx, ['#2a63c8', '#1fa37a', '#e0392f', '#f2b52a'][i], 4); }
  ellipse(ctx, 0, -6, 52, 40, -.2); fillStroke(ctx, col, 5);
  ellipse(ctx, -6, 0, 30, 20, -.4); fillStroke(ctx, '#e8793a', 4);
  // neck/head
  const hx = 38 + peck * 26, hy = -60 + peck * 36;
  line(ctx, 26, -26, hx, hy, 22, col);
  circle(ctx, hx, hy, 22); fillStroke(ctx, col, 5);
  ctx.beginPath(); ctx.moveTo(hx + 18, hy - 4); ctx.lineTo(hx + 52, hy + 4); ctx.lineTo(hx + 18, hy + 12); ctx.closePath(); fillStroke(ctx, '#f2b52a', 4);
  for (let i = 0; i < 3; i++) { circle(ctx, hx - 10 + i * 10, hy - 26 - (i === 1 ? 7 : 0), 9); fillStroke(ctx, '#e0192f', 3); }
  circle(ctx, hx + 6, hy - 6, 6); ctx.fillStyle = '#fff'; ctx.fill(); circle(ctx, hx + 8, hy - 6, 3); ctx.fillStyle = INK; ctx.fill();
  ctx.restore();
}
function drawTV(ctx, x, y, w, h, inside, glitch = 0) {
  ctx.save(); ctx.translate(x, y);
  rrect(ctx, -w / 2 - 22, -h / 2 - 22, w + 44, h + 44, 34); fillStroke(ctx, '#3a3744', 8);
  ctx.save(); rrect(ctx, -w / 2, -h / 2, w, h, 20); ctx.clip(); ctx.fillStyle = '#cfe6f5'; ctx.fillRect(-w / 2, -h / 2, w, h); ctx.translate(0, 0); inside(ctx, w, h);
  if (glitch > 0) { const R = rng(Math.floor(glitch * 40) + 1); for (let i = 0; i < 26; i++) { ctx.fillStyle = `rgba(${R() > .5 ? '255,255,255' : '20,20,30'},${.5 * glitch})`; ctx.fillRect(-w / 2, -h / 2 + R() * h, w, 4 + R() * 14); } }
  const sg = ctx.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); sg.addColorStop(0, 'rgba(255,255,255,.28)'); sg.addColorStop(.3, 'rgba(255,255,255,0)'); ctx.fillStyle = sg; ctx.fillRect(-w / 2, -h / 2, w, h);
  ctx.restore(); rrect(ctx, -w / 2, -h / 2, w, h, 20); fillStroke(ctx, null, 6); ctx.restore();
}
function drawStamp(ctx, str, x, y, size, rot, col = '#d8312b', k = 1) {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.rotate(rot); const sc = 1 + (1 - Math.min(1, k)) * 2.4; ctx.scale(sc, sc); ctx.globalAlpha = Math.min(1, k * 1.5);
  ctx.font = `700 ${size}px Poppins`; const w = ctx.measureText(str).width + size * .8;
  rrect(ctx, -w / 2, -size * .72, w, size * 1.44, size * .14); ctx.lineWidth = size * .12; ctx.strokeStyle = col; ctx.stroke(); rrect(ctx, -w / 2, -size * .72, w, size * 1.44, size * .14); ctx.fillStyle = 'rgba(255,255,255,.88)'; ctx.fill();
  text(ctx, str, 0, size * .04, size, col, col, 0, 'Poppins', 700); ctx.restore();
}
// ---------- money ----------
function drawBill(ctx, x, y, w, h, rot = 0) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); rrect(ctx, -w / 2, -h / 2, w, h, h * .12); fillStroke(ctx, '#5fc26b', 5);
  rrect(ctx, -w / 2 + h * .14, -h / 2 + h * .14, w - h * .28, h - h * .28, h * .08); ctx.lineWidth = 3; ctx.strokeStyle = '#2f8a43'; ctx.stroke();
  circle(ctx, 0, 0, h * .3); fillStroke(ctx, '#8fdc98', 3); text(ctx, '$', 0, h * .03, h * .36, '#2f8a43', '#2f8a43', 0, 'Poppins', 700); ctx.restore();
}
function drawCashStack(ctx, x, y, w, h) {
  rrect(ctx, x - w / 2, y - h, w, h, h * .14); fillStroke(ctx, '#5fc26b', 5);
  ctx.save(); rrect(ctx, x - w / 2, y - h, w, h, h * .14); ctx.clip(); ctx.fillStyle = 'rgba(30,90,50,.22)'; for (let yy = y - h + h * .22; yy < y; yy += h * .22) ctx.fillRect(x - w / 2, yy, w, 3); ctx.restore();
  rrect(ctx, x - w * .13, y - h, w * .26, h, 0); fillStroke(ctx, '#f6f1e8', 4); text(ctx, '$', x, y - h * .5, h * .5, '#2f8a43', '#2f8a43', 0, 'Poppins', 700);
}
function drawBriefcase(ctx, x, y, s, open = 0, bills = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rrect(ctx, -110, -150, 220, 150, 14); fillStroke(ctx, '#6b3d1f', 7);
  if (open > 0) { // lid up + cash
    for (let i = 0; i < 5; i++) { drawBill(ctx, -70 + i * 35, -150 - open * 22 - (i % 2) * 8, 110, 56, -.25 + i * .12); }
    ctx.save(); ctx.translate(-110, -150); ctx.rotate(-open * 1.45); rrect(ctx, 0, -150, 220, 150, 14); fillStroke(ctx, '#7c4825', 7); ctx.restore();
  } else { rrect(ctx, -34, -150, 68, 22, 6); fillStroke(ctx, '#2a2733', 5); }
  rrect(ctx, -20, -90, 40, 30, 6); fillStroke(ctx, '#e8c04a', 5);
  ctx.restore();
}
function drawCoin(ctx, x, y, r, rot = 0) { ctx.save(); ctx.translate(x, y); ctx.scale(Math.abs(Math.cos(rot)) * .9 + .1, 1); circle(ctx, 0, 0, r); fillStroke(ctx, '#ffd23a', r * .16); circle(ctx, 0, 0, r * .66); ctx.lineWidth = r * .1; ctx.strokeStyle = '#e0a60f'; ctx.stroke(); text(ctx, '$', 0, r * .05, r, '#e0a60f', '#e0a60f', 0, 'Poppins', 700); ctx.restore(); }
// ---------- icons for the "rules" beat ----------
function drawScaleIcon(ctx, x, y, s, tilt = 0) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rrect(ctx, -110, -40, 220, 40, 14); fillStroke(ctx, '#3a3744', 7); rrect(ctx, -75, -34, 150, 20, 8); ctx.fillStyle = '#cfe6f5'; ctx.fill();
  line(ctx, tilt * 40, -34, tilt * 40 - 18, -30, 4, '#d8312b');
  ctx.beginPath(); ctx.arc(0, -40, 90, Math.PI, 0); ctx.lineTo(0, -40); ctx.closePath(); fillStroke(ctx, '#f6f1e8', 7);
  for (let i = 0; i < 7; i++) { const a = Math.PI + (i + 1) / 8 * Math.PI; line(ctx, Math.cos(a) * 78, -40 + Math.sin(a) * 78, Math.cos(a) * 66, -40 + Math.sin(a) * 66, 4); }
  const na = Math.PI * 1.5 + tilt; line(ctx, 0, -40, Math.cos(na) * 62, -40 + Math.sin(na) * 62, 7, '#d8312b'); circle(ctx, 0, -40, 9); fillStroke(ctx, '#2a2733', 3);
  ctx.restore();
}
function drawGloveIcon(ctx, x, y, s, rot = 0, col = '#e0392f') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s);
  rrect(ctx, -52, 40, 104, 70, 14); fillStroke(ctx, '#f6f1e8', 7); line(ctx, -52, 62, 52, 62, 5);
  ctx.beginPath(); ctx.moveTo(-62, 50); ctx.quadraticCurveTo(-92, -60, -10, -92); ctx.quadraticCurveTo(70, -108, 72, -20); ctx.quadraticCurveTo(76, 30, 58, 50); ctx.closePath(); fillStroke(ctx, col, 8);
  ctx.beginPath(); ctx.moveTo(-8, -20); ctx.quadraticCurveTo(40, -10, 54, -40); ctx.lineWidth = 6; ctx.strokeStyle = 'rgba(0,0,0,.35)'; ctx.stroke();
  ellipse(ctx, -22, -50, 26, 14, -.6); ctx.fillStyle = 'rgba(255,255,255,.45)'; ctx.fill(); ctx.restore();
}
function drawRulebook(ctx, x, y, s, ticks = 3) {
  ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
  rrect(ctx, -100, -120, 200, 240, 14); fillStroke(ctx, '#2a63c8', 8); rrect(ctx, -84, -104, 170, 224, 8); fillStroke(ctx, '#f6f1e8', 5);
  for (let i = 0; i < 3; i++) { const yy = -62 + i * 62; line(ctx, -26, yy, 58, yy, 8, '#9aa3b4'); rrect(ctx, -68, yy - 14, 28, 28, 5); fillStroke(ctx, '#fff', 4);
    if (i < ticks) { ctx.beginPath(); ctx.moveTo(-64, yy); ctx.lineTo(-56, yy + 9); ctx.lineTo(-40, yy - 12); ctx.lineWidth = 8; ctx.strokeStyle = '#2fa84f'; ctx.lineCap = 'round'; ctx.stroke(); } }
  ctx.restore();
}
// ---------- globe ----------
function drawGlobe(ctx, x, y, r, t) {
  ctx.save(); ctx.translate(x, y);
  const g = ctx.createRadialGradient(-r * .35, -r * .4, r * .1, 0, 0, r); g.addColorStop(0, '#6cd0ff'); g.addColorStop(1, '#1c5fc0'); circle(ctx, 0, 0, r); ctx.fillStyle = g; ctx.fill();
  ctx.save(); circle(ctx, 0, 0, r); ctx.clip();
  const off = (t * 40) % 1400; ctx.fillStyle = '#5fc26b';
  const land = [[-600, -140, 260, 130], [-300, 60, 170, 190], [-60, -200, 150, 100], [250, -120, 300, 150], [330, 180, 150, 90], [-820, 180, 180, 100], [700, -260, 190, 90]];
  for (let k = -1; k <= 1; k++) for (const [lx, ly, rx, ry] of land) { ellipse(ctx, lx + k * 1400 + off * .65 - 300, ly * r / 480, rx * r / 480, ry * r / 480, .3); ctx.fill(); }
  const sh = ctx.createRadialGradient(-r * .3, -r * .3, r * .7, 0, 0, r * 1.02); sh.addColorStop(0, 'rgba(0,0,40,0)'); sh.addColorStop(1, 'rgba(0,0,40,.5)'); ctx.fillStyle = sh; ctx.fillRect(-r, -r, r * 2, r * 2); ctx.restore();
  circle(ctx, 0, 0, r); fillStroke(ctx, null, 9); ctx.restore();
}
function drawStars(ctx, t, n = 70, seed = 5) { const R = rng(seed); for (let i = 0; i < n; i++) { const x = R() * W, y = R() * 1500, r = 2 + R() * 4, tw = .5 + .5 * Math.sin(t * (2 + R() * 3) + R() * 6); circle(ctx, x, y, r); ctx.fillStyle = `rgba(255,255,255,${.35 + .6 * tw})`; ctx.fill(); } }
function drawCalendar(ctx, x, y, s, label, k = 1, sub = '') {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y); ctx.scale(s, s * (k < 1 ? Math.abs(Math.cos((1 - k) * 1.2)) : 1)); ctx.rotate((1 - Math.min(1, k)) * -.2);
  rrect(ctx, -170, -120, 340, 240, 22); fillStroke(ctx, '#fff', 8); ctx.save(); rrect(ctx, -170, -120, 340, 240, 22); ctx.clip(); ctx.fillStyle = '#d8312b'; ctx.fillRect(-170, -120, 340, 66); ctx.restore();
  for (const dx of [-90, 90]) { rrect(ctx, dx - 9, -140, 18, 46, 8); fillStroke(ctx, '#e8e4dc', 5); }
  text(ctx, label, 0, 28, 124, '#221c22', '#221c22', 0, 'Poppins', 700); if (sub) text(ctx, sub, 0, -86, 38, '#fff', '#fff', 0, 'Poppins', 700); ctx.restore();
}
function banner(ctx, str, x, y, size, k = 1, col = '#ffd23a', tc = '#221c22') {
  if (k <= 0) return; ctx.save(); ctx.translate(x, y); const sc = backOut(Math.min(1, k)); ctx.scale(sc, sc); ctx.font = `700 ${size}px Poppins`; const w = ctx.measureText(str).width + size * 1.1;
  rrect(ctx, -w / 2, -size * .8, w, size * 1.6, size * .22); fillStroke(ctx, col, size * .1); text(ctx, str, 0, size * .04, size, tc, tc, 0, 'Poppins', 700); ctx.restore();
}
// cage door: hinged at the left edge, k = how far it has swung shut (1 = closed)
function drawCageDoor(ctx, x, y, w, h, k) {
  ctx.save(); ctx.translate(x, y); const pw = Math.max(10, w * k);
  const q = [[0, 0], [pw, 0], [pw, h], [0, h]];
  path(ctx, q); ctx.fillStyle = 'rgba(15,12,35,.5)'; ctx.fill(); lattice(ctx, q, 30, 'rgba(225,235,250,.9)', 3.5); path(ctx, q); fillStroke(ctx, null, 16, '#2a2733');
  line(ctx, 0, 0, pw, 0, 28, '#d8312b'); line(ctx, 0, 0, pw, 0, 8, '#ff7a6e'); line(ctx, 0, -30, 0, h + 30, 24, '#2a2733'); ctx.restore();
}
function officeBG(ctx, a = '#ffe9a8', b = '#f2d98a', floorY = 1500) { ctx.fillStyle = a; ctx.fillRect(-300, -300, 1700, 2500); ctx.fillStyle = b; ctx.fillRect(-300, floorY, 1700, 900); line(ctx, -300, floorY, 1400, floorY, 8); }
