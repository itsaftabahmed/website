// Usage: NODE_PATH=$(npm root -g) node .claude/skills/carousel/scripts/animate.js <deck.html> <out-dir> [slide numbers, e.g. 1,3]
// Saves each .slide as an MP4 (30 fps, for Instagram) plus a still PNG. Animate with CSS only.
// Per slide: data-dur = seconds (3 or more, default 5), data-still = second used for the PNG (default: end).
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
(async () => {
  const [, , deck, out, only] = process.argv, FPS = 30;
  if (!deck || !out) { console.error('Need a deck.html and an output folder'); process.exit(1); }
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  p.on('requestfailed', r => console.log('missing: ' + r.url()));
  await p.goto('file://' + path.resolve(deck), { waitUntil: 'load' });
  await p.addStyleTag({ content: 'body{padding:0!important;gap:0!important;display:block!important}' });
  await p.evaluate(() => document.fonts.ready);
  const n = await p.locator('.slide').count(), pick = only ? only.split(',').map(Number) : [...Array(n).keys()].map(i => i + 1);
  for (const k of pick) {
    const o = await p.evaluate(k => {
      const all = [...document.querySelectorAll('.slide')]; all.forEach((s, i) => s.style.display = i === k - 1 ? '' : 'none');
      const s = all[k - 1]; return { dur: +s.dataset.dur || 5, still: s.dataset.still };
    }, k);
    const seek = t => p.evaluate(t => { document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }); return new Promise(r => requestAnimationFrame(() => r())); }, t * 1000);
    const name = path.join(out, String(k).padStart(2, '0'));
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '19', '-preset', 'slow', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', name + '.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
    const done = new Promise((r, j) => ff.on('close', c => c ? j(new Error('ffmpeg ' + c)) : r()));
    for (let f = 0; f < o.dur * FPS; f++) { await seek(f / FPS); const img = await p.screenshot({ type: 'jpeg', quality: 97 }); if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await done;
    await seek(o.still !== undefined ? +o.still : o.dur - .05); await p.screenshot({ path: name + '.png' });
    console.log('slide', k, o.dur + 's');
  }
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
