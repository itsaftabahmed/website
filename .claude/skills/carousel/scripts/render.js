// Usage: NODE_PATH=$(npm root -g) node .claude/skills/carousel/scripts/render.js <deck.html> <out-dir>
// Saves every .slide as 01.png, 02.png ... plus carousel.pdf (for LinkedIn) and overview.png (all slides at a glance).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [, , deck, out] = process.argv;
  if (!deck || !out) { console.error('Need a deck.html and an output folder'); process.exit(1); }
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1400, height: 1500 } });
  const bad = []; p.on('requestfailed', r => bad.push('missing: ' + r.url()));
  await p.goto('file://' + path.resolve(deck), { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  const checks = await p.evaluate(() => [...document.querySelectorAll('.slide')].map((s, i) => {
    const r = s.getBoundingClientRect(), w = [];
    s.querySelectorAll('*').forEach(e => {
      if (e.closest('.strip,.photo,.glow,.dots,svg') || ![...e.childNodes].some(n => n.nodeType === 3 && n.data.trim())) return;
      const q = e.getBoundingClientRect();
      if (q.left < r.left + 40 || q.right > r.right - 40 || q.top < r.top + 40 || q.bottom > r.bottom - 40) w.push('text too close to the edge: ' + e.textContent.trim().slice(0, 40));
      if (parseFloat(getComputedStyle(e).fontSize) < 26) w.push('text under 26px: ' + e.textContent.trim().slice(0, 40));
    });
    return { slide: i + 1, words: s.innerText.split(/\s+/).filter(Boolean).length, w };
  }));
  const shots = [], els = await p.$$('.slide');
  for (let i = 0; i < els.length; i++) { const f = path.join(out, String(i + 1).padStart(2, '0') + '.png'); await els[i].screenshot({ path: f }); shots.push(f); }
  const img = f => `<img src="data:image/png;base64,${fs.readFileSync(f).toString('base64')}">`;
  await p.setContent('<style>@page{size:1080px 1350px;margin:0}body{margin:0}img{display:block;width:1080px;height:1350px;page-break-after:always}</style>' + shots.map(img).join(''));
  await p.pdf({ path: path.join(out, 'carousel.pdf'), width: '1080px', height: '1350px', printBackground: true });
  const cols = Math.min(shots.length, 4);
  await p.setViewportSize({ width: cols * 460 + 20, height: 600 });
  await p.setContent(`<style>body{margin:0;background:#2b2b2b;display:grid;grid-template-columns:repeat(${cols},440px);gap:20px;padding:20px}img{width:440px;display:block}</style>` + shots.map(img).join(''));
  await p.screenshot({ path: path.join(out, 'overview.png'), fullPage: true });
  checks.forEach(c => console.log(`slide ${c.slide}: ${c.words} words${c.w.length ? ' | ' + c.w.join(' | ') : ''}`));
  bad.forEach(x => console.log(x)); console.log('saved', shots.length, 'slides to', out);
  await b.close();
})();
