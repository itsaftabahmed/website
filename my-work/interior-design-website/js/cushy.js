/* Cushy, the puppet. Every joint sits on a spring, so any pose can flow into any other.
   const c = Cushy(hostElement, { pose: 'wave' });  c.pose('point'); c.say('Hi!'); c.jump(); c.pointAt(element) */
window.Cushy = (() => {
  const NS = 'http://www.w3.org/2000/svg', INK = '#0c1033', calm = matchMedia('(prefers-reduced-motion: reduce)');
  /* numbers: where every joint wants to be, in the drawing's own units (the body is about 260 wide, standing on y = 480) */
  const REST = { tx: 0, ty: 0, tilt: 0, sq: 1, lhx: -26, lhy: 300, lhr: 0, lex: -6, ley: 318, rhx: 446, rhy: 300, rhr: 0, rex: 426, rey: 318, lfx: 152, lfy: 476, lfr: 0, rfx: 282, rfy: 476, rfr: 0, lx: 0, ly: 0, bl: 4, br: 4, bt: 0, lid: 1 };
  const SET = { lt: 'open', lf: -1, rt: 'open', rf: 1, ls: -1, rs: 1, eyes: 'open', mouth: 'smile', prop: '', front: false };
  const POSE = {
    stand: { lhx: -18, lhy: 330, lhr: -150, lex: 6, ley: 270, rhx: 438, rhy: 330, rhr: 150, rex: 414, rey: 270 },
    hold: { ty: 0, tilt: 0, lhx: -20, lhy: 314, lhr: 180, lex: 2, ley: 226, rhx: 440, rhy: 314, rhr: 180, rex: 418, rey: 226, lt: 'hook', rt: 'hook', lf: 1, rf: -1, mouth: 'big' },
    peek: { tilt: -7, lhx: 92, lhy: 274, lhr: 180, lex: 66, ley: 240, rhx: 328, rhy: 274, rhr: 180, rex: 354, rey: 240, lt: 'hook', rt: 'hook', lf: 1, rf: -1, bl: 9, br: 9 },
    wave: { tilt: 4, lhx: -18, lhy: 330, lhr: -150, lex: 6, ley: 270, rhx: 414, rhy: 156, rhr: 16, rex: 446, rey: 256, mouth: 'big', bl: 7, br: 7 },
    thumbs: { tilt: -5, lhx: 14, lhy: 262, lhr: 0, lex: -38, ley: 266, rhx: 438, rhy: 330, rhr: 150, rex: 414, rey: 270, lt: 'thumb', lf: 1, mouth: 'big', eyes: 'wink' },
    roll: { tilt: -5, sq: 1.02, lhx: 22, lhy: 268, lhr: 0, lex: -34, ley: 268, rhx: 404, rhy: 176, rhr: 8, rex: 430, rey: 268, lt: 'thumb', lf: 1, rt: 'grip', prop: 'roller', mouth: 'big' },
    walk: { tx: 4, ty: -14, tilt: 6, lhx: 16, lhy: 148, lhr: -14, lex: -26, ley: 236, rhx: 340, rhy: 332, rhr: 90, rex: 424, rey: 330, lfx: 98, lfy: 454, lfr: 12, rfx: 318, rfy: 440, rfr: 26, rt: 'grip', rf: -1, prop: 'rug', front: true, mouth: 'big' },
    clip: { ty: 2, tilt: 3, lhx: 124, lhy: 352, lhr: -80, lex: 16, ley: 372, rhx: 404, rhy: 232, rhr: 6, rex: 440, rey: 296, lt: 'grip', rt: 'grip', prop: 'clip', front: true, ly: .8, lx: .4, bl: 7, br: 7 },
    write: { ty: 6, tilt: 6, lhx: 124, lhy: 352, lhr: -80, lex: 16, ley: 372, rhx: 292, rhy: 330, rhr: -30, rex: 420, rey: 336, lt: 'grip', rt: 'grip', prop: 'clip', front: true, ly: 1, lx: 0, bl: 2, br: 2, mouth: 'hmm' },
    phone: { tx: 2, tilt: 5, lhx: 44, lhy: 330, lhr: -98, lex: -22, ley: 330, rhx: 400, rhy: 212, rhr: 4, rex: 446, rey: 292, rt: 'grip', prop: 'phone', lx: .8, mouth: 'big' },
    pin: { ty: -14, tilt: -7, sq: 1.04, lhx: 18, lhy: 166, lhr: -6, lex: -40, ley: 222, rhx: 402, rhy: 218, rhr: 6, rex: 430, rey: 294, lfx: 128, lfy: 462, lfr: 12, rfx: 304, rfy: 456, rfr: -14, lt: 'thumb', lf: 1, rt: 'grip', prop: 'pin', eyes: 'happy', mouth: 'big', bl: 9, br: 9 },
    tada: { ty: -20, tilt: 3, sq: 1.05, lhx: 2, lhy: 152, lhr: -20, lex: -28, ley: 252, rhx: 418, rhy: 152, rhr: 20, rex: 450, rey: 252, lfx: 112, lfy: 452, lfr: 18, rfx: 316, rfy: 452, rfr: -18, eyes: 'happy', mouth: 'big', bl: 10, br: 10 },
    think: { tilt: 7, lhx: 60, lhy: 384, lhr: -120, lex: 0, ley: 340, rhx: 306, rhy: 262, rhr: -34, rex: 424, rey: 330, rt: 'point', rf: -1, front: true, lx: -.7, ly: -.8, bl: 12, br: 0, mouth: 'hmm' },
    no: { tilt: -4, lhx: 6, lhy: 196, lhr: -24, lex: -34, ley: 264, rhx: 414, rhy: 196, rhr: 24, rex: 452, rey: 264, bl: 0, br: 0, bt: -10, mouth: 'sad' },
    nap: { ty: 40, tilt: 7, sq: .95, lhx: 150, lhy: 384, lhr: -92, lex: 30, ley: 410, rhx: 294, rhy: 378, rhr: 92, rex: 432, rey: 400, lfx: 96, lfy: 470, lfr: 62, rfx: 332, rfy: 470, rfr: -62, lt: 'grip', rt: 'grip', prop: 'cushion', front: true, eyes: 'shut', mouth: 'oh', bl: -2, br: -2 },
    sit: { ty: 118, tilt: 3, lhx: 24, lhy: 418, lhr: -160, lex: 8, ley: 380, rhx: 398, rhy: 418, rhr: 160, rex: 416, rey: 380, lfx: 138, lfy: 540, lfr: 8, rfx: 296, rfy: 540, rfr: -8 },
  };
  /* props ride in a hand (offset, turn) or sit on the body */
  const PROP = { roller: { at: 'R', x: 6, y: -4, r: 2 }, pencil: { at: 'R', x: 8, y: -28, r: 184 }, pin: { at: 'R', x: 0, y: -42, r: 2 }, phone: { at: 'R', x: 6, y: -40, r: 6 }, clip: { at: 'B', x: 196, y: 344, r: -5, also: 'pencil' }, rug: { at: 'B', x: 306, y: 368, r: -20 }, cushion: { at: 'B', x: 222, y: 330, r: 0 } };
  /* keep a speech bubble inside the screen (or inside a frame) and leave its tail on the speaker */
  function fit(bubble, frame) {
    const p = bubble.offsetParent; if (!p) return; bubble.style.setProperty('--sx', '0px'); bubble.style.width = '';
    /* two lines: pull the box in to the width the words really need */
    if (bubble.offsetHeight > parseFloat(getComputedStyle(bubble).fontSize) * 2.200) { const h = bubble.offsetHeight; let lo = 60, hi = bubble.offsetWidth; while (hi - lo > 2) { const mid = (lo + hi) / 2; bubble.style.width = `${mid}px`; if (bubble.offsetHeight > h) lo = mid; else hi = mid; } bubble.style.width = `${Math.ceil(hi) + 1}px`; }
    const box = frame ? frame.getBoundingClientRect() : { left: 0, right: document.documentElement.clientWidth }, l = p.getBoundingClientRect().left + bubble.offsetLeft, r = l + bubble.offsetWidth, m = frame ? 24 : 12;
    bubble.style.setProperty('--sx', `${Math.round(r > box.right - m ? Math.max(box.right - m - r, box.left + m - l) : l < box.left + m ? box.left + m - l : 0)}px`);
  }
  const all = new Set(); let ticking = false, last = 0, mouse = null;
  const el = (n, a, parent) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); parent?.append(e); return e; };
  const use = (id, parent) => el('use', { href: '#cu-' + id }, parent);
  const f = n => Math.round(n * 10) / 10;

  function make(host, opt = {}) {
    const box = opt.box || [-90, -58, 600, 590];
    const svg = el('svg', { viewBox: box.join(' '), 'aria-hidden': 'true', class: 'cu' }, host);
    const over = opt.over ? el('svg', { viewBox: box.join(' '), 'aria-hidden': 'true', class: 'cu cu-over' }, opt.over) : null;
    const white = el('g', {}, svg), art = el('g', {}, svg), top = over ? [el('g', {}, over), el('g', {}, over)] : null;
    const line = (g, col, w) => el('path', { fill: 'none', stroke: col, 'stroke-width': w, 'stroke-linecap': 'round' }, g);
    const p = {}; // parts by name: [white edge, drawing]
    const pair = (name, id, gs = [white, art]) => p[name] = [use(id + '-w', gs[0]), use(id, gs[1])];
    const limb = (name, w, gs = [white, art]) => p[name] = [line(gs[0], '#fff', w + 19), line(gs[1], INK, w)];
    limb('ll', 15.5); limb('rl', 15.5); pair('ls', 'shoe'); pair('rs', 'shoe');
    if (!top) { limb('la', 14.6); limb('ra', 14.6); }
    p.pb = [use('roller-w', white), use('roller', art)]; // prop behind the body
    const bw = el('g', {}, white), body = el('g', {}, art); use('back-w', bw); use('front-w', bw); use('back', body);
    const face = el('g', {}, body), eyes = [178, 243].map(x => { const g = el('g', { transform: `translate(${x} 161)` }, face), lid = el('g', {}, g), open = el('g', {}, lid); use('e-open', open); const pup = use('e-pupil', open), happy = use('e-happy', g), shut = use('e-shut', g); return { lid, open, pup, happy, shut }; });
    const brows = [use('brow', face), use('brow', face)], mouth = use('m-smile', face); use('front', body);
    p.pf = [use('clip-w', white), use('clip', art)]; p.pf2 = [use('pencil-w', white), use('pencil', art)]; // props in front
    white.append(p.pf[0], p.pf2[0]);
    if (top) { limb('la', 14.6, top); limb('ra', 14.6, top); } else { limb('laf', 14.6); limb('raf', 14.6); p.laf[0].remove(); p.raf[0].remove(); }
    pair('lh', 'h-open', top || undefined); pair('rh', 'h-open', top || undefined);

    const c = { host, svg, v: {}, vel: {}, t: { ...REST }, d: { ...SET }, base: 'stand', mods: [], run: 0, phase: 0, seen: true, talk: 0, blink: performance.now() + 900 + Math.random() * 3200, look: null };
    for (const k in REST) { c.v[k] = REST[k]; c.vel[k] = 0; }

    /* ---------- drawing one frame ---------- */
    const swap = (u, id) => { if (u.dataset.i !== id) { u.dataset.i = id; const w = u === p.lh?.[0] || u === p.rh?.[0] || u === p.pb[0] || u === p.pf[0] ? '-w' : ''; u.setAttribute('href', '#cu-' + id + w); } };
    const show = (n, on) => { const s = on ? '' : 'none'; if (n.style.display !== s) n.style.display = s; };
    const both = (n, a, val) => { for (const e of p[n]) e.setAttribute(a, val); };
    function draw(now) {
      const v = { ...c.v }, d = c.d;
      c.mods = c.mods.filter(m => { const k = (now - m.t0) / m.ms; if (k >= 1) return false; const add = m.fn(k); for (const n in add) v[n] += add[n]; return true; });
      if (!calm.matches && c.seen) { const b = Math.sin(now / 620 + (opt.beat || 0)); v.sq += b * .008; v.lhy += b * 1.6; v.rhy += b * 1.6; }
      if (c.run) { const a = c.phase, s = c.run; v.lfx += Math.cos(a) * 62 * s; v.lfy -= Math.max(0, Math.sin(a)) * 44 * s; v.lfr += Math.sin(a) * 22 * s; v.rfx += Math.cos(a + Math.PI) * 62 * s; v.rfy -= Math.max(0, Math.sin(a + Math.PI)) * 44 * s; v.rfr += Math.sin(a + Math.PI) * 22 * s; v.ty -= Math.abs(Math.sin(a)) * 12 * s; }
      const A = v.tilt * Math.PI / 180, sx = 2 - v.sq, sy = v.sq, g = (x, y) => { const X = (x - 210) * sx, Y = (y - 330) * sy; return [210 + X * Math.cos(A) - Y * Math.sin(A) + v.tx, 330 + X * Math.sin(A) + Y * Math.cos(A) + v.ty]; };
      const bt = `translate(${f(v.tx)} ${f(v.ty)}) rotate(${f(v.tilt)} 210 330) translate(210 330) scale(${sx.toFixed(3)} ${sy.toFixed(3)}) translate(-210 -330)`; bw.setAttribute('transform', bt); body.setAttribute('transform', bt);
      const curve = (s, e, h) => `M${f(s[0])} ${f(s[1])}Q${f(e[0])} ${f(e[1])} ${f(h[0])} ${f(h[1])}`;
      const wrist = (x, y, type, rot, fl) => { const r = rot * Math.PI / 180, py = /open|point|hook/.test(type) ? 34 : 40, px = -5 * fl; return [x + px * Math.cos(r) - py * Math.sin(r), y + px * Math.sin(r) + py * Math.cos(r)]; };
      const leg = (n, sh, hip, x, y, r, fl) => { const ank = [x - 6 * fl, y - 28]; both(n, 'd', curve(hip, [(hip[0] + ank[0]) / 2 + (Math.abs(r) > 3 ? 6 * fl : 0), (hip[1] + ank[1]) / 2], ank)); both(sh, 'transform', `translate(${f(x)} ${f(y)}) rotate(${f(r)}) scale(${fl} 1)`); };
      leg('ll', 'ls', g(172, 332), v.lfx, v.lfy, v.lfr, -1); leg('rl', 'rs', g(248, 332), v.rfx, v.rfy, v.rfr, 1);
      const sX = top ? 14 : 0, hands = { L: [v.lhx, v.lhy, v.lhr, d.lt, d.lf], R: [v.rhx, v.rhy, v.rhr, d.rt, d.rf] };
      for (const [S, n, h, x, ex, ey] of [['L', 'la', 'lh', 84 - sX, v.lex, v.ley], ['R', 'ra', 'rh', 336 + sX, v.rex, v.rey]]) {
        const [hx, hy, hr, type, fl] = hands[S], w = wrist(hx, hy, type, hr, fl), s = g(x, 262); both(n, 'd', curve(s, [ex, ey], w));
        if (p[n + 'f']) { show(p[n + 'f'][1], d.front); if (d.front) { const m = [.25 * s[0] + .5 * ex + .25 * w[0], .25 * s[1] + .5 * ey + .25 * w[1]]; p[n + 'f'][1].setAttribute('d', curve(m, [(ex + w[0]) / 2, (ey + w[1]) / 2], w)); } }
        for (const u of p[h]) swap(u, 'h-' + type); both(h, 'transform', `translate(${f(hx)} ${f(hy)}) rotate(${f(hr)}) scale(${fl * 1.04} 1.04)`);
      }
      const pr = PROP[d.prop], inFront = pr?.at === 'B'; for (const e of p.pb) show(e, pr && !inFront); for (const e of p.pf) show(e, inFront); for (const e of p.pf2) show(e, pr?.also);
      if (pr) { const set = (n, q, id) => { p[n][0].setAttribute('href', `#cu-${id}-w`); p[n][1].setAttribute('href', `#cu-${id}`); const [hx, hy, hr] = hands.R, a = hr * Math.PI / 180; both(n, 'transform', q.at === 'R' ? `translate(${f(hx + q.x * Math.cos(a) - q.y * Math.sin(a))} ${f(hy + q.x * Math.sin(a) + q.y * Math.cos(a))}) rotate(${f(hr + q.r)})` : `translate(${f(q.x + v.tx)} ${f(q.y + v.ty)}) rotate(${f(q.r + v.tilt)})`); }; set(inFront ? 'pf' : 'pb', pr, d.prop); if (pr.also) set('pf2', PROP[pr.also], pr.also); }
      /* face */
      const shut = calm.matches ? 1 : now > c.blink && now < c.blink + 130 ? .08 : 1; if (now > c.blink + 130) c.blink = now + 1700 + Math.random() * 3200;
      eyes.forEach((e, i) => { const k = d.eyes === 'wink' ? (i ? 'happy' : 'open') : d.eyes; show(e.lid, k === 'open'); show(e.happy, k === 'happy'); show(e.shut, k === 'shut'); e.lid.setAttribute('transform', `scale(1 ${(shut * v.lid).toFixed(2)})`); e.pup.setAttribute('transform', `translate(${f(v.lx * 6)} ${f(v.ly * 8)})`); });
      brows[0].setAttribute('transform', `translate(0 ${f(-v.bl)}) rotate(${f(v.bt)} 171 125)`); brows[1].setAttribute('transform', `translate(422 ${f(-v.br)}) scale(-1 1) rotate(${f(v.bt)} 171 125)`);
      const m = now < c.talk ? (Math.floor(now / 110) % 2 ? 'oh' : 'big') : d.mouth; if (mouth.dataset.m !== m) { mouth.dataset.m = m; mouth.setAttribute('href', '#cu-m-' + m); }
    }
    c.draw = draw;

    /* ---------- what the page can ask for ---------- */
    c.set = (o, now) => { for (const k in o) { if (k in REST) { c.t[k] = o[k]; if (now || calm.matches) { c.v[k] = o[k]; c.vel[k] = 0; } } else c.d[k] = o[k]; } wake(); return c; };
    c.pose = (name, extra, now) => { c.now = name; return c.set({ ...REST, ...SET, ...POSE[name], ...extra }, now); };
    const mod = (ms, fn) => { if (!calm.matches) { c.mods.push({ t0: performance.now(), ms, fn }); wake(); } return c; };
    c.jump = (h = 70) => mod(620, k => { const u = Math.sin(Math.PI * Math.min(1, Math.max(0, (k - .16) / .7))); const sq = k < .16 ? -.09 * Math.sin(k / .16 * Math.PI) : k > .86 ? -.08 * Math.sin((k - .86) / .14 * Math.PI) : .04 * u; return { ty: -h * u, lfy: -h * u, rfy: -h * u, lhy: -h * u - 14 * u, rhy: -h * u - 14 * u, ley: -h * u, rey: -h * u, sq }; });
    c.nod = (n = 2) => mod(260 * n, k => ({ ty: Math.abs(Math.sin(k * Math.PI * n)) * 12, ly: Math.sin(k * Math.PI * n) * .6, sq: -Math.abs(Math.sin(k * Math.PI * n)) * .03 }));
    c.shake = (n = 3) => mod(200 * n, k => ({ tilt: Math.sin(k * Math.PI * 2 * n) * 8 * (1 - k), tx: Math.sin(k * Math.PI * 2 * n) * 9 * (1 - k), lx: Math.sin(k * Math.PI * 2 * n) }));
    c.poke = (n = 2, dx = -10, dy = 14, h = 'r') => mod(300 * n, k => { const s = Math.abs(Math.sin(k * Math.PI * n)); return { [h + 'hx']: dx * s, [h + 'hy']: dy * s, [h + 'ex']: dx * s * .5, [h + 'ey']: dy * s * .5 }; });
    c.waveHand = (n = 3) => mod(260 * n, k => ({ rhr: Math.sin(k * Math.PI * 2 * n) * 20, rhx: Math.sin(k * Math.PI * 2 * n) * 7 }));
    c.bump = (s = 1) => mod(240, k => ({ sq: -.07 * s * Math.sin(k * Math.PI), ty: 7 * s * Math.sin(k * Math.PI) }));
    c.sweep = ms => mod(ms, k => ({ rhr: Math.sin(k * Math.PI * 6) * 22, rhy: Math.sin(k * Math.PI * 6) * 34, rey: Math.sin(k * Math.PI * 6) * 14 }));
    c.scribble = (ms = 700) => mod(ms, k => ({ rhx: Math.sin(k * 40) * 9 * (1 - k * .4), rhy: Math.cos(k * 31) * 4 }));

    /* page position -> drawing units */
    c.local = (x, y) => { const r = svg.getBoundingClientRect(), k = box[2] / r.width; return [(x - r.left) * k + box[0], (y - r.top) * k + box[1]]; };
    c.lookAt = (x, y, ms = 0) => { c.look = { x, y, until: ms ? performance.now() + ms : Infinity }; wake(); };
    c.pointAt = (target, o = {}) => { const r = target.getBoundingClientRect ? target.getBoundingClientRect() : target, [x, y] = c.local(r.left + r.width * (o.x ?? .5), r.top + r.height * (o.y ?? .5)), right = o.hand !== 'L', s = [right ? 350 : 70, 262], dx = x - s[0], dy = y - s[1], D = Math.hypot(dx, dy) || 1, reach = Math.min(o.reach || 176, Math.max(64, D - 66)), a = Math.atan2(dy, dx), hx = s[0] + Math.cos(a) * reach, hy = s[1] + Math.sin(a) * reach, bend = (o.bend ?? 40) * (right ? 1 : -1), S = right ? 'r' : 'l';
      c.set({ [S + 'hx']: hx, [S + 'hy']: hy, [S + 'hr']: a * 180 / Math.PI + 90, [S + 'ex']: (s[0] + hx) / 2 + bend * Math.abs(Math.sin(a)) + 0, [S + 'ey']: (s[1] + hy) / 2 - 26 * Math.abs(Math.cos(a)), [S + 't']: 'point', [S + 'f']: dx < 0 ? -1 : 1 }); return c; };

    /* speech bubble */
    const bubble = opt.say; let off;
    c.say = (text, ms = 3200) => { if (!bubble) return c; clearTimeout(off); if (!text) { bubble.classList.remove('on'); return c; } if (bubble.textContent !== text) bubble.textContent = text; bubble.classList.remove('on'); fit(bubble); void bubble.offsetWidth; bubble.classList.add('on'); if (!calm.matches) c.talk = performance.now() + Math.min(1500, text.length * 42); wake(); if (ms) off = setTimeout(() => c.idle ? c.idle() : bubble.classList.remove('on'), ms); return c; };
    c.hush = () => { clearTimeout(off); bubble?.classList.remove('on'); };

    new IntersectionObserver(es => { c.seen = es.at(-1).isIntersecting; if (c.seen) wake(); opt.onSee?.(c.seen); }, { rootMargin: '80px' }).observe(svg);
    c.pose(opt.pose || 'stand', opt.with, true); all.add(c); draw(performance.now()); return c;
  }

  /* ---------- one clock for every puppet, only for those on screen ---------- */
  function step(now) {
    const dt = Math.min(.032, (now - last) / 1000 || .016); last = now; let busy = false;
    for (const c of all) {
      if (!c.seen) continue; busy = true;
      let lx = c.t.lx, ly = c.t.ly; const L = c.look && now < c.look.until ? c.look : mouse && now - mouse.t < 2600 ? mouse : null; if (c.look && now >= c.look.until) c.look = null;
      if (L && c.d.eyes !== 'shut') { const [x, y] = c.local(L.x, L.y), dx = x - 210, dy = y - 161, D = Math.hypot(dx, dy) || 1, m = Math.min(1, D / 150); lx = dx / D * m; ly = dy / D * m; }
      for (const k in c.v) { const to = k === 'lx' ? lx : k === 'ly' ? ly : c.t[k], K = k === 'lx' || k === 'ly' ? 260 : 175, Z = k === 'lx' || k === 'ly' ? 30 : 17; if (calm.matches) { c.v[k] = to; continue; } for (let i = 0; i < 2; i++) { const h = dt / 2; c.vel[k] += (K * (to - c.v[k]) - Z * c.vel[k]) * h; c.v[k] += c.vel[k] * h; } }
      if (c.run) c.phase += dt * 15 * c.run; c.draw(now);
    }
    if (busy && !calm.matches) requestAnimationFrame(step); else ticking = false;
  }
  function wake() { if (!ticking) { ticking = true; last = performance.now(); requestAnimationFrame(step); } }
  addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { mouse = { x: e.clientX, y: e.clientY, t: performance.now() }; } }, { passive: true });
  addEventListener('pointerdown', e => { mouse = { x: e.clientX, y: e.clientY, t: performance.now() }; }, { passive: true });
  make.poses = Object.keys(POSE); make.fit = fit; return make;
})();
