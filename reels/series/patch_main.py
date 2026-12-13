# patch a series reel's web/main.js: word-by-word pop-in captions + glove-punch transition. idempotent.
import sys
p = sys.argv[1] + '/web/main.js'; s = open(p).read()
if 'WORD-BY-WORD' in s: print('already'); sys.exit()
a = """  c.words.forEach((w, i) => { const str = capText(w.w), hi = keyOf(w.w) && t >= w.s - .02;
    ctx.font = `700 ${size}px Poppins`; ctx.textAlign = 'left'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
    ctx.lineWidth = size * .2; ctx.strokeStyle = '#000'; ctx.strokeText(str, x, 0);
    ctx.shadowColor = 'transparent'; ctx.fillStyle = hi ? keyOf(w.w) : '#fff'; ctx.fillText(str, x, 0); ctx.shadowColor = 'rgba(0,0,0,.5)';
    x += ws[i] + sp(); });"""
b = """  // WORD-BY-WORD: each word pops in as it is spoken; key words turn red/gold
  c.words.forEach((w, i) => { const str = capText(w.w), hi = keyOf(w.w) && t >= w.s - .02, k = clamp((t - w.s + .03) / .12);
    if (k <= 0) { x += ws[i] + sp(); return; }
    ctx.save(); ctx.translate(x + ws[i] / 2, 0); const sc = 1 + .28 * (1 - easeOut(k)) * (k < 1 ? 1 : 0); ctx.scale(sc, sc); ctx.globalAlpha = Math.min(1, k * 2);
    ctx.font = `700 ${size}px Poppins`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
    ctx.lineWidth = size * .2; ctx.strokeStyle = '#000'; ctx.strokeText(str, 0, 0);
    ctx.shadowColor = 'transparent'; ctx.fillStyle = hi ? keyOf(w.w) : '#fff'; ctx.fillText(str, 0, 0); ctx.restore();
    x += ws[i] + sp(); });"""
assert a in s; s = s.replace(a, b)
a2 = """  renderShot(bctx, i, t);
  blit(buf, dx, blur);"""
b2 = """  renderShot(bctx, i, t);
  // glove-punch transition: zoom in, flash
  let pz = 0; const PT = .24;
  if (s.tr === 'punch' && i < SHOTS.length - 1 && t > s.end - PT) pz = easeIn((t - (s.end - PT)) / PT);
  if (prev && prev.tr === 'punch' && t < s.start + .2) { const q = 1 - (t - s.start) / .2; bctx.save(); bctx.setTransform(1, 0, 0, 1, 0, 0); bctx.fillStyle = `rgba(255,255,255,${q * .85})`; bctx.fillRect(0, 0, W, H); bctx.restore(); }
  blit(buf, dx, blur);
  if (pz > 0) { out.save(); out.setTransform(1, 0, 0, 1, 0, 0); const r = lerp(60, 1500, pz); out.translate(540, 900); out.rotate(-.3 + pz * .3);
    const g2 = out.createRadialGradient(-r * .3, -r * .3, r * .1, 0, 0, r); g2.addColorStop(0, '#ff6a5c'); g2.addColorStop(1, '#8e0f12'); out.fillStyle = g2;
    out.beginPath(); out.ellipse(0, 0, r, r * .82, 0, 0, TAU); out.fill(); out.lineWidth = r * .06; out.strokeStyle = '#1a0a0b'; out.stroke();
    out.beginPath(); out.ellipse(-r * .55, r * .25, r * .32, r * .26, -.4, 0, TAU); out.fillStyle = '#c0201f'; out.fill(); out.stroke();
    out.fillStyle = 'rgba(255,255,255,.35)'; out.beginPath(); out.ellipse(-r * .3, -r * .38, r * .28, r * .12, -.5, 0, TAU); out.fill(); out.restore(); }"""
assert a2 in s; s = s.replace(a2, b2)
open(p, 'w').write(s); print('patched')
