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
