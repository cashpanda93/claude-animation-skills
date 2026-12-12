// ---------- call to action: every reel ends with like, comment, share, subscribe ----------
// The ending plays after the story, timed by tools/cta.py (window.CTA). It freezes the last shot, dims it,
// and pops in four badges on the spoken words. Change the words in cta.json; style the badges here.
function ctaBadge(ctx, kind, x, y, sc) {
  if (sc <= 0) return;
  ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc);
  circle(ctx, 0, 0, 92); fillStroke(ctx, (kind === 'subscribe' || kind === 'follow') ? '#e0453a' : '#ffd24d', 8);
  ctx.fillStyle = INK; ctx.lineJoin = 'round';
  if (kind === 'like') { rrect(ctx, -46, -6, 26, 52, 6); ctx.fill(); path(ctx, [[-14, -6], [6, -50], [22, -44], [14, -8], [48, -8], [44, 46], [-14, 46]]); ctx.fill(); }
  if (kind === 'comment') { rrect(ctx, -50, -40, 100, 66, 18); ctx.fill(); path(ctx, [[-20, 24], [-34, 50], [4, 24]]); ctx.fill(); ctx.fillStyle = '#ffd24d'; [-24, 0, 24].forEach(d => { circle(ctx, d, -7, 8); ctx.fill(); }); }
  if (kind === 'share') { path(ctx, [[-44, 40], [-44, 0], [10, 0], [10, -34], [52, 8], [10, 50], [10, 18], [-22, 18], [-22, 40]]); ctx.fill(); }
  if (kind === 'subscribe') { ctx.fillStyle = '#fff'; path(ctx, [[-26, -36], [-26, 36], [38, 0]]); ctx.fill(); }
  if (kind === 'follow') { ctx.fillStyle = '#fff'; rrect(ctx, -12, -48, 24, 96, 8); ctx.fill(); rrect(ctx, -48, -12, 96, 24, 8); ctx.fill(); }
  ctx.restore();
}
function drawCTA(ctx, tNew) {
  const C = window.CTA; const lt = tNew - C.start; const fo = clamp((DUR - tNew - .15) / .55);  // fade out so the last frame matches the first (clean loop)
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.globalAlpha = .55 * clamp(lt / .4) * fo; ctx.fillStyle = '#0a0610'; ctx.fillRect(0, 0, W, H); ctx.globalAlpha = 1;
  const ta = clamp(lt / .4) * fo;
  if (C.title) { ctx.globalAlpha = ta; text(ctx, C.title, 540, 330, 70, '#fff', INK, 12, 'Poppins', 700); }
  if (C.tagline) { ctx.globalAlpha = ta; text(ctx, C.tagline, 540, 420, 46, '#fff', INK, 9, 'Poppins', 700); }
  ctx.globalAlpha = 1;
  const kinds = Object.keys(C.times);   // like, comment, share, then subscribe or follow
  const slots = [[300, 700], [780, 700], [300, 1040], [780, 1040]];
  for (const [n, k] of kinds.entries()) {
    const pos = { [k]: slots[n] };
    const at = C.times[k] - C.start;
    const a = clamp((lt - at + .05) / .35) * fo; if (a <= 0) continue;
    const sc = backOut(a) * (1 + .06 * Math.sin((lt - at) * 6) * Math.exp(-Math.max(0, lt - at) * 2));
    ctx.globalAlpha = fo; ctaBadge(ctx, k, pos[k][0], pos[k][1], sc);
    ctx.globalAlpha = a; text(ctx, k.toUpperCase(), pos[k][0], pos[k][1] + 150, 54, '#fff', INK, 10, 'Poppins', 700); ctx.globalAlpha = 1;
  }
  ctx.restore();
}
