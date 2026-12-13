// Loads a rendered page headless, reports script errors and warnings, seeks the timeline end-to-end.
// node check.js <index.html> [--at=t1,t2  -> also saves PNGs next to the page]
const { chromium } = require('playwright');
(async () => {
  const page_ = process.argv[2];
  const at = (process.argv.find(a => a.startsWith('--at=')) || '').slice(5).split(',').filter(Boolean).map(Number);
  const b = await chromium.launch({ args: ['--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  const errs = [];
  p.on('pageerror', e => errs.push('ERROR ' + e.message));
  p.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') errs.push(m.type() + ' ' + m.text()); });
  await p.goto('file://' + page_);
  await p.waitForTimeout(600);
  const info = await p.evaluate(() => { const tl = window.__timelines && window.__timelines.main; if (!tl) return null;
    const d = tl.duration(); for (let t = 0; t <= d; t += 0.5) tl.seek(t); tl.seek(0); return d; });
  console.log('timeline duration', info);
  const qa = await p.evaluate(() => window.__qa || null);
  if (qa) {
    console.log('transitions', JSON.stringify(qa.transitions));
    console.log('interrupts', JSON.stringify(qa.interrupts));
    const ts = [3, ...qa.interrupts.map(x => x[1]).sort((a, b) => a - b)], cta = await p.evaluate(() => window.__ctaStart);
    const gaps = ts.slice(1).map((t, k) => t - ts[k]); if (cta) gaps.push(cta - ts[ts.length - 1]);
    const bad = gaps.filter(g => g > 15.5);
    console.log('interrupt gaps', gaps.map(g => g.toFixed(1)).join(' '), bad.length ? '  <-- WARNING: gap over 15 s' : 'ok');
  }
  // V14/V11 lint: scene text under 44 px (in screen pixels) or reaching into the right button column (x > 955)
  const lint = info === null ? [] : await p.evaluate(() => {
    const tl = window.__timelines.main, d = tl.duration(), out = new Map(), cta = window.__ctaStart || d;
    for (let t = 0.5; t < cta; t += 0.5) {
      tl.seek(t);
      document.querySelectorAll('#stage text, .pill, .num').forEach(n => {
        const cs = getComputedStyle(n); if (cs.visibility === 'hidden' || cs.display === 'none') return;
        let o = 1; for (let e = n; e && e.nodeType === 1; e = e.parentNode) o *= +getComputedStyle(e).opacity;
        if (o < .5) return;
        const r = n.getBoundingClientRect(); if (!r.width || r.bottom < 470 || r.top > 1190 || r.right < 0 || r.left > 1080) return;
        const s = n.tagName === 'text' ? r.height * .8 : parseFloat(cs.fontSize), txt = (n.textContent || '').trim().slice(0, 30);
        if (!txt) return;
        const add = (k, m) => { const e = out.get(k) || { n: 0, m }; e.n++; out.set(k, e); };   // must persist: a transition shrinks things briefly
        if (s < 44) add('small ' + txt, `small text (${s.toFixed(0)}px) at ${t}s: "${txt}"`);
        if (r.right > 955 && r.left > 540) add('edge ' + txt, `text in button column (right ${r.right.toFixed(0)}) at ${t}s: "${txt}"`);
      });
    }
    tl.seek(0); return [...out.values()].filter(e => e.n >= 3).map(e => e.m);
  });
  console.log(lint.length ? 'LAYOUT WARNINGS:\n  ' + lint.join('\n  ') : 'layout lint ok');
  for (const t of at) {
    await p.evaluate(t => window.__timelines.main.seek(t), t);
    await p.waitForTimeout(50);
    const f = page_.replace(/index\.html$/, `at-${t}.png`);
    await Promise.race([p.screenshot({ path: f }), new Promise(r => setTimeout(r, 8000))]);
    console.log('shot', f);
  }
  errs.forEach(e => console.log(e));
  await b.close();
  process.exit(errs.some(e => e.startsWith('ERROR')) || info === null ? 1 : 0);
})();
