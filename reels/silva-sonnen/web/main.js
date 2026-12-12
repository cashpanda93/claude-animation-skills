// ---------- compositor: shots, transitions, captions, grade ----------
const canvas = document.getElementById('c'); canvas.width = W; canvas.height = H;
const out = canvas.getContext('2d');
const buf = document.createElement('canvas'); buf.width = W; buf.height = H; const bctx = buf.getContext('2d');
const WARP = window.WARP || null;
function warpMap(x, from, to) { const A = WARP.anchors; if (x <= A[0][from]) return x - A[0][from] + A[0][to]; for (let i = 0; i < A.length - 1; i++) if (x <= A[i + 1][from]) { const k = (x - A[i][from]) / (A[i + 1][from] - A[i][from]); return A[i][to] + k * (A[i + 1][to] - A[i][to]); } const L = A[A.length - 1]; return x - L[from] + L[to]; }
const toOld = t => WARP ? warpMap(t, 1, 0) : t, toNew = t => WARP ? warpMap(t, 0, 1) : t;
const DUR = WARP ? WARP.new_end + 1.4 : SHOTS[SHOTS.length - 1].end;
window.SHOT_SPANS = SHOTS.map((s, i) => [toNew(s.start), i === SHOTS.length - 1 ? DUR : toNew(s.end)]);
const TOTAL_FRAMES = Math.round(DUR * FPS);

// grain tiles
const grains = [];
for (let k = 0; k < 4; k++) { const g = document.createElement('canvas'); g.width = g.height = 256; const gc = g.getContext('2d'); const id = gc.createImageData(256, 256); const R = rng(k + 11); for (let i = 0; i < id.data.length; i += 4) { const v = 128 + (R() - .5) * 120; id.data[i] = id.data[i + 1] = id.data[i + 2] = v; id.data[i + 3] = 255; } gc.putImageData(id, 0, 0); grains.push(g); }

// captions: 2-4 word chunks, key word highlighted
const KEYS = (() => { const k = {}; const SK = (typeof SPEC !== 'undefined' && SPEC.keys) || {}; Object.keys(SK).forEach(w => k[w] = SK[w] === 'r' ? '#ff4d4d' : '#ffd23a'); return new Proxy(k, { get: (o, w) => o[w] || (/[0-9$]/.test(w) ? '#ffd23a' : undefined) }); })();
const keyOf = w => KEYS[w.toLowerCase().replace(/[^a-z0-9]/g, '')];
const CHUNKS = (() => {
  const ch = []; let cur = null;
  WORDS.forEach((w, i) => {
    const prev = WORDS[i - 1];
    const sentEnd = prev && /[.?!]$/.test(prev.w);
    const full = cur && (cur.words.length >= 4 || (cur.words.length >= 2 && (cur.text + ' ' + w.w).length > 17) || (cur.words.length >= 3 && /[,]$/.test(prev.w)));
    if (!cur || sentEnd || full) { cur = { words: [w], text: w.w, s: w.s, e: w.e }; ch.push(cur); } else { cur.words.push(w); cur.text += ' ' + w.w; cur.e = w.e; }
  });
  // no single-word chunks: merge a lone word into the neighbour that fits
  for (let i = 0; i < ch.length; i++) {
    const c = ch[i]; if (c.words.length > 1) continue;
    const p = ch[i - 1], n = ch[i + 1];
    if (p && p.words.length < 4 && p.e >= c.s - .01) { p.words.push(...c.words); p.text += ' ' + c.text; p.e = c.e; ch.splice(i, 1); i--; }
    else if (n && n.words.length < 4) { n.words.unshift(...c.words); n.text = c.text + ' ' + n.text; n.s = c.s; ch.splice(i, 1); i--; }
  }
  ch.forEach((c, i) => { const n = ch[i + 1]; c.e = n && n.s - c.e < .5 ? n.s : c.e + .25; });
  return ch;
})();
const capText = s => s.toLowerCase().replace(/[-–—]/g, ' ').replace(/[^\p{L}\p{N}% ]/gu, '').replace(/\s+/g, ' ').trim();
const CAP_X = 470, CAP_Y = 1300, CAP_MAXW = 800;   // clear of the right button column and the bottom 20%
function drawCaption(ctx, t) {
  const c = CHUNKS.find(c => t >= c.s && t < c.e); if (!c) return;
  const k = clamp((t - c.s) / .1); const sc0 = .86 + .14 * backOut(k);
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  let size = 72; const measure = () => { ctx.font = `700 ${size}px Poppins`; return c.words.map(w => ctx.measureText(capText(w.w)).width); };
  let ws = measure(); const sp = () => size * .28;
  let total = ws.reduce((a, b) => a + b, 0) + sp() * (ws.length - 1);
  while (total > CAP_MAXW / sc0 && size > 40) { size -= 3; ws = measure(); total = ws.reduce((a, b) => a + b, 0) + sp() * (ws.length - 1); }
  ctx.translate(CAP_X, CAP_Y); ctx.scale(sc0, sc0);
  ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 14; ctx.shadowOffsetY = 5;
  let x = -total / 2;
  // WORD-BY-WORD: each word pops in as it is spoken; key words turn red/gold
  c.words.forEach((w, i) => { const str = capText(w.w), hi = keyOf(w.w) && t >= w.s - .02, k = clamp((t - w.s + .03) / .12);
    if (k <= 0) { x += ws[i] + sp(); return; }
    ctx.save(); ctx.translate(x + ws[i] / 2, 0); const sc = 1 + .28 * (1 - easeOut(k)) * (k < 1 ? 1 : 0); ctx.scale(sc, sc); ctx.globalAlpha = Math.min(1, k * 2);
    ctx.font = `700 ${size}px Poppins`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
    ctx.lineWidth = size * .2; ctx.strokeStyle = '#000'; ctx.strokeText(str, 0, 0);
    ctx.shadowColor = 'transparent'; ctx.fillStyle = hi ? keyOf(w.w) : '#fff'; ctx.fillText(str, 0, 0); ctx.restore();
    x += ws[i] + sp(); });
  ctx.restore();
}
function renderShot(ctx, i, t) {
  const s = SHOTS[i];
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  ctx.fillStyle = '#000'; ctx.fillRect(0, 0, W, H);
  ctx.save(); s.draw(ctx, t - s.start, t); ctx.restore();
}
function blit(src, dx, blur) {
  // horizontal motion blur by averaging shifted copies
  const n = blur > 2 ? 9 : 1;
  out.save(); out.setTransform(1, 0, 0, 1, 0, 0);
  for (let k = 0; k < n; k++) { const off = n > 1 ? (k / (n - 1) - .5) * blur : 0; out.globalAlpha = 1 / (k + 1); const x = dx + off; out.drawImage(src, x, 0); if (x > 0) out.drawImage(src, x - W, 0); if (x < 0) out.drawImage(src, x + W, 0); }
  out.restore();
}
function renderFrame(f) {
  const tNew = f / FPS; const t = Math.min(toOld(tNew), SHOTS[SHOTS.length - 1].end - 1e-3);
  let i = SHOTS.findIndex(s => t >= s.start && t < s.end); if (i < 0) i = SHOTS.length - 1;
  const s = SHOTS[i];
  const WT = .2; // whip half-length (6 frames)
  out.setTransform(1, 0, 0, 1, 0, 0); out.fillStyle = '#000'; out.fillRect(0, 0, W, H);
  let dx = 0, blur = 0, done = false;
  // outgoing whip
  if (s.tr === 'whip' && i < SHOTS.length - 1 && t > s.end - WT) { const p = easeIn((t - (s.end - WT)) / WT); dx = -p * 420; blur = p * 260; }
  const prev = SHOTS[i - 1];
  if (prev && prev.tr === 'whip' && t < s.start + WT) { const p = 1 - easeOut((t - s.start) / WT); dx = p * 420; blur = p * 260; }
  renderShot(bctx, i, t);
  // glove-punch transition: zoom in, flash
  let pz = 0; const PT = .24;
  if (s.tr === 'punch' && i < SHOTS.length - 1 && t > s.end - PT) pz = easeIn((t - (s.end - PT)) / PT);
  if (prev && prev.tr === 'punch' && t < s.start + .2) { const q = 1 - (t - s.start) / .2; bctx.save(); bctx.setTransform(1, 0, 0, 1, 0, 0); bctx.fillStyle = `rgba(255,255,255,${q * .85})`; bctx.fillRect(0, 0, W, H); bctx.restore(); }
  blit(buf, dx, blur);
  if (pz > 0) { out.save(); out.setTransform(1, 0, 0, 1, 0, 0); const r = lerp(60, 1500, pz); out.translate(540, 900); out.rotate(-.3 + pz * .3);
    const g2 = out.createRadialGradient(-r * .3, -r * .3, r * .1, 0, 0, r); g2.addColorStop(0, '#ff6a5c'); g2.addColorStop(1, '#8e0f12'); out.fillStyle = g2;
    out.beginPath(); out.ellipse(0, 0, r, r * .82, 0, 0, TAU); out.fill(); out.lineWidth = r * .06; out.strokeStyle = '#1a0a0b'; out.stroke();
    out.beginPath(); out.ellipse(-r * .55, r * .25, r * .32, r * .26, -.4, 0, TAU); out.fillStyle = '#c0201f'; out.fill(); out.stroke();
    out.fillStyle = 'rgba(255,255,255,.35)'; out.beginPath(); out.ellipse(-r * .3, -r * .38, r * .28, r * .12, -.5, 0, TAU); out.fill(); out.restore(); }
  // grade: vignette + grain
  out.save(); out.setTransform(1, 0, 0, 1, 0, 0);
  const g = out.createRadialGradient(540, 900, 500, 540, 960, 1250); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(10,5,20,.32)'); out.fillStyle = g; out.fillRect(0, 0, W, H);
  out.globalCompositeOperation = 'overlay'; out.globalAlpha = .07; const gr = grains[f % 4]; const pat = out.createPattern(gr, 'repeat'); out.fillStyle = pat; out.translate((f * 37) % 256, (f * 91) % 256); out.fillRect(-256, -256, W + 512, H + 512);
  out.restore();
  drawCaption(out, tNew);
}
window.renderFrame = renderFrame; window.TOTAL_FRAMES = TOTAL_FRAMES; window.DUR = DUR;
window.grab = (q = .93) => canvas.toDataURL('image/jpeg', q);
