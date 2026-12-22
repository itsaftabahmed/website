(() => {
  const S = window.SITE, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = v => String(v).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const money = n => new Intl.NumberFormat(S.locale, { style: 'currency', currency: S.currency, maximumFractionDigits: 0 }).format(n);
  const num = n => new Intl.NumberFormat(S.locale).format(n);
  const five = n => Math.round(n / 5) * 5, hundred = n => Math.round(n / 100) * 100;
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const roomKeys = Object.keys(S.rooms);

  /* One state object. Everything on the page is drawn from it. */
  const st = {
    room: 'living', size: S.rooms.living.size, scope: 'order',
    paint: 0, sofa: 0, night: false, painted: false, zip: '', stuck: [],
    step: 1, want: '', when: '', budget: '', name: '', phone: '', sent: '',
  };
  document.querySelectorAll('#est, #mixer').forEach(f => f.addEventListener('submit', e => e.preventDefault()));

  /* ---------- menu ---------- */
  const menu = $('#menu'), burger = $('.burger');
  const setMenu = on => { menu.classList.toggle('open', on); burger.setAttribute('aria-expanded', on); };
  burger.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  menu.addEventListener('click', e => e.target.closest('a') && setMenu(false));
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.classList.contains('open')) { setMenu(false); burger.focus(); } });
  document.addEventListener('click', e => { if (menu.classList.contains('open') && !e.target.closest('.bar')) setMenu(false); });

  /* ---------- small helpers: tap bursts, confetti, sleeping until needed ---------- */
  const fx = $('#fx'), later = (ms, f) => setTimeout(f, ms), pick = a => a[Math.floor(Math.random() * a.length)];
  const once = {}; const debounce = (key, ms, f) => { clearTimeout(once[key]); once[key] = setTimeout(f, ms); };
  function burst(x, y, color) {
    if (calm.matches) return; const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); s.setAttribute('viewBox', '0 0 74 74');
    s.innerHTML = [...Array(8)].map((_, i) => `<path d="M37 19V9" transform="rotate(${i * 45} 37 37)" stroke="currentColor" stroke-width="5" stroke-linecap="round"/>`).join(''); if (color) s.style.color = color;
    fx.append(s); s.animate([{ transform: `translate(${x}px,${y}px) scale(.3)`, opacity: 1 }, { transform: `translate(${x}px,${y}px) scale(1.15)`, opacity: 1, offset: .55 }, { transform: `translate(${x}px,${y}px) scale(1.35)`, opacity: 0 }], { duration: 380, easing: 'cubic-bezier(.2,.8,.3,1)' }).finished.then(() => s.remove(), () => s.remove());
  }
  addEventListener('pointerdown', e => { if (e.target.closest?.('button, a, summary, .slots, .deco img')) burst(e.clientX, e.clientY, e.target.closest('.blue, .panel') && !e.target.closest('.card') ? '#ffe01b' : '#ff6a13'); }, { passive: true });
  const PARTY = ['chair', 'plant', 'lamp', 'bear', 'stool', 'desklamp', 'vase', 'cushion'];
  function party(el, n = 26) {
    if (calm.matches) return; const r = el.getBoundingClientRect(), x = r.left + r.width / 2, y = r.top + r.height * .45;
    for (let i = 0; i < n; i++) {
      const pic = i % 3 === 0, e = document.createElement(pic ? 'img' : 'i'); if (pic) { e.src = `assets/stickers/${PARTY[(i / 3) % 8 | 0]}.webp`; e.alt = ''; e.style.height = `${54 + Math.random() * 34}px`; } else e.style.cssText = `width:${10 + Math.random() * 9}px;height:${10 + Math.random() * 13}px;border-radius:${pick([3, 99])}px;background:${pick(['#ffe01b', '#ff6a13', '#fff', '#7fabea'])};border:1.5px solid #0c1033`;
      fx.append(e); const a = -Math.PI / 2 + (Math.random() - .5) * 2.5, d = 200 + Math.random() * 330, dx = Math.cos(a) * d, up = Math.sin(a) * d, spin = (Math.random() - .5) * 700;
      e.animate([{ transform: `translate(${x}px,${y}px) scale(.3)` }, { transform: `translate(${x + dx * .8}px,${y + up}px) rotate(${spin * .5}deg) scale(1)`, offset: .38, easing: 'cubic-bezier(.4,0,.8,.6)' }, { transform: `translate(${x + dx * 1.15}px,${y + 560}px) rotate(${spin}deg) scale(1)`, opacity: 1, offset: .9 }, { transform: `translate(${x + dx * 1.2}px,${y + 640}px) rotate(${spin}deg)`, opacity: 0 }], { duration: 1500 + Math.random() * 700, easing: 'cubic-bezier(.1,.7,.4,1)' }).finished.then(() => e.remove(), () => e.remove());
    }
  }
  const go = id => $(id).scrollIntoView({ behavior: calm.matches ? 'auto' : 'smooth' });

  /* ---------- ticker ---------- */
  const seat = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 9a4 4 0 0 1 4-5h6a4 4 0 0 1 4 5 2.600 2.600 0 0 1 2 3v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4a2.600 2.600 0 0 1 2-3z"/></svg>', run = roomKeys.map(k => `<span>${esc(S.rooms[k].name)}${seat}</span>`).join('');
  $('#track').innerHTML = run + (run + run + run).replace(/<span>/g, '<span aria-hidden="true">');
  const tick = $('.ticker'), tickBtn = $('#tickBtn'); tickBtn.hidden = calm.matches;
  tickBtn.addEventListener('click', () => { const off = tick.classList.toggle('still'); tickBtn.setAttribute('aria-pressed', off); $('.sr', tickBtn).textContent = off ? 'Play moving text' : 'Pause moving text'; });

  /* ================= Cushy, one puppet per section ================= */
  const react = {}; // what each section's Cushy does; filled in below
  const tickle = (c, lines) => { let n = 0; c.host.addEventListener('click', () => { c.say(lines[n++ % lines.length], 2400); pick([() => c.jump(), () => c.shake(2), () => c.nod(3), () => { c.set({ eyes: 'happy' }); later(900, () => c.set({ eyes: 'open' })); c.jump(40); }])(); }); };

  /* ---------- 1. first screen: the room is a drawing, and every ZIP digit builds a piece of it ---------- */
  const open = d => S.visitDays.includes(d.getDay()) && !S.closed.includes(`${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`);
  function visitDate() {
    const d = new Date(); let left = S.visitLeadDays;
    while (left > 0) { d.setDate(d.getDate() + 1); if (open(d)) left--; }
    return new Intl.DateTimeFormat(S.locale, { weekday: 'short', month: 'short', day: 'numeric' }).format(d);
  }
  const heroEl = $('.hero'), scene = $('#scene'), zipCard = $('#zipCard'), zip1 = $('#zip1'), slots = $('.slots'), cells = $$('.slots i'), zipGo = $('#zipGo'), zipOut = $('#zipO1'), hint = $('#zipH');
  const ch = Cushy($('#cuHero'), { over: $('#cuHeroFront'), pose: 'hold', say: $('#sayHero') }), wide = matchMedia('(min-width:901px)');
  let asked = false, busy = false, hands = {}, pointing = null; ch.idle = () => {};

  /* the five pieces, in building order. `want` is what should be standing right now */
  const ORDER = ['floor', 'sofa', 'window', 'table', 'lamp'], piece = Object.fromEntries($$('.part', scene).map(p => [p.dataset.part, p])), tapped = new Set(); let want = new Set();
  const DROP = up => [{ transform: `translateY(${up}) rotate(-6deg)`, easing: 'cubic-bezier(.5,0,.9,.6)' }, { transform: 'none', offset: .5, easing: 'ease-out' }, { transform: 'translateY(-8%) rotate(1.500deg)', offset: .66, easing: 'ease-in' }, { transform: 'scale(1.03,.94)', offset: .82 }, { transform: 'none' }];
  const ENTER = {
    floor: [[{ clipPath: 'inset(0 0 0 100%)' }, { clipPath: 'inset(0 0 0 0)' }], 640], window: [[{ clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0 0)' }], 620],
    sofa: [DROP('-250%'), 780], table: [DROP('-240%'), 700], lamp: [[{ transform: 'scale(.3,0)' }, { transform: 'scale(1.08,1.12)', offset: .6 }, { transform: 'none' }], 460],
  };
  const count = () => { scene.dataset.n = $$('.part.on', scene).length; scene.classList.toggle('lit', piece.lamp.classList.contains('on')); };
  function build(k) {
    const el = piece[k]; if (el.classList.contains('on')) return; el.classList.add('on'); count(); if (calm.matches) return;
    const [frames, ms] = ENTER[k]; $('.re', el).animate(frames, { duration: ms, easing: 'cubic-bezier(.3,.7,.3,1)' });
    if (k === 'sofa' || k === 'table') later(ms * .5, () => { ch.bump(2); scene.animate([{ translate: '0 0' }, { translate: '0 7px' }, { translate: '0 -3px' }, { translate: '0 0' }], { duration: 260 }); const b = $('.ln', el).getBoundingClientRect(); if (b.bottom < innerHeight + 80) { burst(b.left + b.width * .08, b.bottom - 14, '#ffe01b'); burst(b.right - b.width * .08, b.bottom - 14, '#ffe01b'); } });
  }
  const drop = k => { const el = piece[k]; if (!el.classList.contains('on')) return; el.classList.remove('on'); count(); if (!calm.matches) $('.ln', el)?.animate([{ transform: 'scale(1.05)', transformOrigin: '50% 100%' }, { transform: 'none', transformOrigin: '50% 100%' }], { duration: 260, easing: 'ease-out' }); };
  function buildTo(n, gap = 130) { want = new Set([...ORDER.slice(0, n), ...tapped]); let i = 0; ORDER.forEach(k => { if (want.has(k)) { if (!piece[k].classList.contains('on')) later(calm.matches ? 0 : gap * i++, () => want.has(k) && build(k)); } else drop(k); }); }

  /* the lens: shows the finished room through the drawing. It wanders by itself, and follows a mouse or a finger */
  const lens = { x: 0, y: 0, r: 0, on: false, seen: true, going: false, at: null, px: 0, py: 0, mx: 0, my: 0 };
  const loupe = $('#loupe'), lensIn = $('.lens-in', loupe), showLens = on => { lens.on = on; wakeLens(); };
  function drawLens(t) {
    lens.going = false; if (!lens.seen || calm.matches) return; const w = scene.offsetWidth, h = scene.offsetHeight, free = lens.on && scene.dataset.n !== '5';
    if (lens.at && t - lens.at.t > 2600) lens.at = null; let x, y; if (lens.at) { const b = scene.getBoundingClientRect(); x = lens.at.x - b.left; y = lens.at.y - b.top; } else { const a = t / 1000; x = w * (wide.matches ? .52 + .3 * Math.sin(a * .62) : .44 + .2 * Math.sin(a * .7)); y = h * ((wide.matches ? .68 : .66) + .12 * Math.sin(a * .97 + 1)); }
    if (lens.r < .04) { lens.x = x; lens.y = y; } const dt = Math.min(.1, (t - lens.t) / 1000 || .016), ease = v => 1 - Math.exp(-dt * v); lens.t = t; lens.x += (x - lens.x) * ease(9); lens.y += (y - lens.y) * ease(9); lens.r += ((free ? 1 : 0) - lens.r) * ease(8);
    const tilt = Math.abs(lens.mx - lens.px) + Math.abs(lens.my - lens.py) > .004; if (tilt) { lens.px += (lens.mx - lens.px) * ease(5); lens.py += (lens.my - lens.py) * ease(5); heroEl.style.setProperty('--px', lens.px.toFixed(3)); heroEl.style.setProperty('--py', lens.py.toFixed(3)); }
    loupe.style.visibility = lens.r < .04 ? 'hidden' : 'visible'; loupe.style.transform = `translate(${lens.x.toFixed(1)}px,${lens.y.toFixed(1)}px) scale(${lens.r.toFixed(3)})`; lensIn.style.transform = `translate(${(-lens.x).toFixed(1)}px,${(-lens.y).toFixed(1)}px)`;
    if (free || lens.r > .01 || tilt) wakeLens();
  }
  function wakeLens() { if (!lens.going) { lens.going = true; requestAnimationFrame(drawLens); } }
  new IntersectionObserver(es => { lens.seen = es.at(-1).isIntersecting; if (lens.seen) wakeLens(); }).observe(scene);
  heroEl.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { lens.mx = e.clientX / innerWidth * 2 - 1; lens.my = e.clientY / innerHeight * 2 - 1; } if (!e.target.closest('.zip, .bar')) lens.at = { x: e.clientX, y: e.clientY, t: performance.now() }; wakeLens(); }, { passive: true });

  /* Cushy grips the top edge of the card, near its right end. Feet follow the card, however tall it is */
  function grip(now) {
    heroEl.style.setProperty('--ch', `${zipCard.offsetHeight}px`); const r = zipCard.getBoundingClientRect(), [, t] = ch.local(r.left, r.top), [, b] = ch.local(r.right, r.bottom);
    hands = { lhx: 88, lhy: t + 9, lex: 76, ley: t - 34, rhx: 332, rhy: t + 9, rex: 344, rey: t - 34, lfx: 146, lfy: b + 32, rfx: 286, rfy: b + 32 };
    if (ch.now === 'hold') ch.set({ ...hands }, now); else ch.set({ lfx: hands.lfx, lfy: hands.lfy, rfx: hands.rfx, rfy: hands.rfy }, now);
    if (pointing) aim(...pointing);
  }
  const hold = extra => { pointing = null; ch.pose('hold', { ...hands, ...extra }); };
  const aim = (target, o = {}) => { pointing = [target, o]; ch.pointAt(target, { hand: 'L', x: .9, y: .1, reach: 190, bend: 34, ...o }); };
  const tapTap = (n = 4) => later(380, () => pointing && ch.poke(n, 3, 15, 'l'));
  const ask = line => { hold({ tilt: -4, mouth: 'big', bl: 9, br: 9 }); aim(slots, { x: .965, y: .14, bend: 12 }); ch.say(line, 0); tapTap(); };
  const ASK = ['Do we visit you? Tap here!', 'Your ZIP builds this room!', 'Psst! 5 digits go here.', 'Tap the sofa. I dare you!'];
  let askN = 0; const nag = () => { clearInterval(once.nag); once.nag = setInterval(() => { if (!asked && !busy && ch.seen && !document.hidden) ask(ASK[++askN % ASK.length]); }, 5200); };
  const drawZip = () => { const v = zip1.value, on = document.activeElement === zip1; cells.forEach((c, i) => { if (c.textContent !== (v[i] || '')) c.textContent = v[i] || ''; c.className = v[i] ? 'has' : on && i === v.length ? 'now' : ''; }); zipGo.classList.toggle('ready', v.length === 5); };
  const eyeOn = i => { const r = cells[Math.min(4, i)].getBoundingClientRect(); ch.lookAt(r.left + r.width / 2, r.top + r.height / 2, 60000); };
  const HINT = hint.textContent, tell = (t, bad) => { hint.className = bad ? 'hint err' : 'hint'; hint.textContent = t; };
  zip1.addEventListener('focus', () => { if (!asked) { asked = true; tapped.clear(); buildTo(zip1.value.length); } clearInterval(once.nag); if (busy) return; showLens(false); slots.classList.remove('bad'); drawZip(); hold({ tilt: -3, ty: 10, bl: 12, br: 12, mouth: 'oh' }); zipCard.classList.add('lift'); eyeOn(zip1.value.length); ch.jump(26); ch.say(zip1.value ? 'Ready when you are!' : 'Ooh! 5 digits, please.', 0); });
  zipCard.addEventListener('click', e => { if (!zipCard.classList.contains('done') && !e.target.closest('a, button, label')) zip1.focus(); });
  zip1.addEventListener('blur', () => { drawZip(); zipCard.classList.remove('lift'); ch.look = null; if (!busy && zip1.value.length < 5) showLens(true); });
  zip1.addEventListener('input', () => {
    zip1.value = zip1.value.replace(/\D/g, '').slice(0, 5); const n = zip1.value.length; drawZip(); slots.classList.remove('bad'); tell(HINT); buildTo(n);
    ch.bump(1.4); eyeOn(n); ch.say(['5 digits, please.', 'Floor’s down! 4 to go.', 'Sofa coming! 3 to go.', 'Curtains up! 2 to go.', 'Table’s set. One more!', 'Lights on! Hit Check.'][n], 0);
    if (n === 5) { hold({ mouth: 'big', bl: 9, br: 9 }); aim(zipGo, { x: .4, y: 0 }); tapTap(3); } else hold({ tilt: -3, ty: 10, bl: 9, br: 9, mouth: n ? 'grin' : 'oh' });
  });
  function result(zip) {
    const hood = S.areas[zip];
    return hood ? `<div class="ans"><p><strong>Yes! We visit ${esc(hood)}.</strong><span>Example visit date: ${esc(visitDate())}. We’ll confirm a time with you.</span></p></div><a class="btn orange wide" href="#plan">Book my free visit</a>`
      : `<div class="ans far"><p><strong>${esc(zip)} is a bit far.</strong><span>It’s outside our usual area. Ask us and we’ll tell you if we can travel.</span></p></div><a class="btn orange wide" href="#plan">Ask about ${esc(zip)}</a>`;
  }
  const heroResult = (zip, hood) => `<p><strong>${hood ? `Yes! We visit ${esc(hood)}.` : `${esc(zip)} is a bit far.`}</strong><span>${hood ? `Example visit: ${esc(visitDate())}` : 'Ask us. We may still travel.'}</span></p><div><a class="btn orange wide" href="#plan">${hood ? 'Book my free visit' : `Ask about ${esc(zip)}`}</a><button type="button" class="btn white again" data-again aria-label="Check another ZIP code"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 11a8 8 0 1 0-2.300 6.300M20 5v6h-6"/></svg></button></div>`;
  zipCard.addEventListener('submit', e => {
    e.preventDefault(); if (busy || zipCard.classList.contains('done')) return; if (!asked) { asked = true; tapped.clear(); buildTo(zip1.value.length); } clearInterval(once.nag); const zip = zip1.value.trim();
    if (!/^\d{5}$/.test(zip)) { slots.classList.add('bad'); zip1.setAttribute('aria-invalid', 'true'); tell('Enter a 5-digit ZIP code, like 78704.', true); zipCard.classList.remove('no'); void zipCard.offsetWidth; zipCard.classList.add('no'); zip1.focus(); hold({ mouth: 'hmm', bl: 0, br: 12, bt: -6 }); ch.shake(3); ch.say(zip ? `Only ${zip.length}? I need 5.` : 'It’s empty! 5 digits, please.', 0); return; }
    zip1.removeAttribute('aria-invalid'); busy = true; tell('Checking your street…'); buildTo(5);
    hold({ mouth: 'hmm', bl: 3, br: 11 }); ch.say('Let me look…', 0); const r = zipCard.getBoundingClientRect(); [0, 1, 2].forEach(i => later(i * 260, () => ch.lookAt(r.left + (i % 2 ? r.width : 0), r.top + r.height * .8, 260)));
    later(calm.matches ? 0 : 900, () => {
      busy = false; const hood = S.areas[zip], feet = { lfx: hands.lfx, lfy: hands.lfy, rfx: hands.rfx, rfy: hands.rfy }; setZip(zip); zip1.blur(); showLens(false); zipOut.innerHTML = heroResult(zip, hood); zipCard.classList.add('done', 'drop'); pointing = null; ch.look = null; const btn = $('a', zipOut);
      if (hood) { ch.pose('tada', { ...feet, ty: -8 }); ch.jump(60); ch.say(`Yes! We’re in ${hood}!`, 0); party(zipCard); } else { ch.pose('no', feet); ch.shake(3); ch.say('Hmm, that’s a drive!', 0); }
      later(1700, () => { if (!zipCard.classList.contains('done')) return; zipCard.classList.remove('drop'); hold({ mouth: hood ? 'big' : 'smile', bl: 8, br: 8 }); aim(btn, { x: .92, y: 0 }); ch.say(hood ? 'Grab your free visit!' : 'Ask anyway. I like road trips.', 0); tapTap(); });
    });
  });
  zipOut.addEventListener('click', e => { if (!e.target.closest('[data-again]')) return; zipCard.classList.remove('done', 'drop'); zipOut.innerHTML = ''; zip1.value = ''; tell(HINT); buildTo(0); zip1.focus(); ch.say('New street? Go on!', 0); });
  tickle(Object.assign(Object.create(ch), { host: $('#cuHit') }), ['Hehe! That tickles.', 'I’m an armchair. You’re welcome.', 'Careful, I’m upholstered!', 'Now try the ZIP box!']);
  /* tap any drawn piece to build it, tap again to take it away */
  const TAP = { floor: 'Warm feet. Nice.', window: 'Let the light in!', sofa: 'Look out below!', table: 'Coffee, anyone?', lamp: 'Ooh, cozy.' };
  scene.addEventListener('click', e => { const k = e.target.dataset.hit; if (!k || busy || zipCard.classList.contains('done')) return; demo = 0; const on = piece[k].classList.contains('on'); if (on) { tapped.delete(k); want.delete(k); drop(k); } else { tapped.add(k); want.add(k); build(k); } ch.lookAt(e.clientX, e.clientY, 1500); if (scene.dataset.n === '5' && zip1.value.length < 5) { ask('All built! Now, your ZIP?'); return; } hold({ mouth: on ? 'hmm' : 'big', bl: 9, br: 9 }); if (!on) ch.jump(34); ch.say(on ? 'Back to paper!' : TAP[k], 0); });
  new ResizeObserver(() => grip()).observe(zipCard); addEventListener('resize', () => grip(true));
  /* opening: the room draws itself, builds itself, then asks for the ZIP that builds yours */
  let demo = 1; heroEl.classList.add('wait');
  async function intro() {
    const alive = () => demo && !asked, pause = ms => new Promise(f => setTimeout(f, ms)); await Promise.race([Promise.all($$('img', scene).map(i => i.decode().catch(() => {}))), pause(3500)]);
    heroEl.classList.remove('wait'); grip(true); if (calm.matches) { ask(ASK[0]); return; }
    scene.classList.add('draw'); hold({ mouth: 'big' }); ch.say('Hi! I’m Cushy.', 0); ch.jump(46); await pause(1650); scene.classList.remove('draw');
    if (alive()) { buildTo(5, 330); hold({ eyes: 'happy', mouth: 'big', bl: 10, br: 10 }); ch.say('This could be your room!', 0); await pause(3500); }
    if (alive()) { buildTo(0); ch.bump(1.500); await pause(260); } if (alive()) ask(ASK[0]); if (!asked) { showLens(true); nag(); }
  }

  /* ---------- the ZIP, shared by the first screen, the areas and the booking form ---------- */
  const setZip = z => { st.zip = z; $$('.hood').forEach(b => b.setAttribute('aria-pressed', b.dataset.zip === z)); if (st.step === 4 && $('#q-zip')) $('#q-zip').value = z; };

  /* ---------- 2. rooms: a drawing wipes into the photo, and Cushy peeks over the edge below it ---------- */
  const over = (r, s) => Math.max(0, s - S.included);
  function quote(key, size, scope) {
    const r = S.rooms[key], x = over(r, size), rows = [['Home visit', 0], ['Interior design plan', five(r.plan)]];
    if (x) rows.push([`Extra ${num(x)} sq ft`, five(x * r.extra)]);
    if (scope !== 'plan') rows.push(['Ordering and tracking', five(S.ordering.base + size * S.ordering.per)]);
    if (scope === 'full') rows.push(['Painting and placing', five(S.install.base + size * S.install.per)]);
    return { rows, total: rows.reduce((a, b) => a + b[1], 0), goods: r.goods.map(g => hundred(g * size)) };
  }
  const cards = $('#cards');
  cards.innerHTML = roomKeys.map(k => { const r = S.rooms[k]; return `<li data-k="${k}"><button type="button" class="card" data-room="${k}"><span class="ph"><img src="${esc(r.photo)}" width="1400" height="1050" loading="lazy" alt="Example of a finished ${esc(r.name.toLowerCase())}"><img class="bp" src="assets/plans/${k}.webp" width="1100" height="825" loading="lazy" alt=""><span class="tag">${esc(r.tag)}</span></span><span class="bd"><span class="d">${esc(r.name)}</span><span class="tx"><small>${esc(r.text)}</small><span class="msg" aria-hidden="true"></span></span><span class="go"><span>From ${money(r.plan)}</span><span>Estimate</span></span></span></button></li>`; }).join('');
  $$('.bp', cards).forEach(i => i.addEventListener('error', () => i.remove()));
  const roomBox = document.createElement('div'), lis = $$('li', cards); roomBox.className = 'pk'; roomBox.innerHTML = '<div class="pk-in"><div class="cu-host"></div></div><div class="pk-top"></div>';
  const cr = Cushy($('.cu-host', roomBox), { over: $('.pk-top', roomBox), pose: 'peek' });
  const ROOM = { living: { eyes: 'wink', mouth: 'big' }, bedroom: { eyes: 'shut', mouth: 'oh', bl: 0, br: 0 }, kitchen: { mouth: 'grin', ly: .8 }, office: { mouth: 'oh', lx: -1, bl: 13, br: 2 }, kids: { eyes: 'happy', mouth: 'big', tilt: 8 }, dining: { mouth: 'grin', eyes: 'happy' } };
  let inRoom = null;
  function enter(li, line) {
    if (!li || (li === inRoom && !line && li.classList.contains('talk'))) return; if (li !== inRoom) { inRoom?.classList.remove('on', 'talk'); roomBox.className = 'pk'; $('.bd', li).append(roomBox); void roomBox.offsetWidth; } inRoom = li;
    $('.msg', li).textContent = line || S.rooms[li.dataset.k].says; li.classList.add('on', 'talk'); roomBox.className = 'pk up'; cr.pose('peek', ROOM[li.dataset.k]); if (li.dataset.k !== 'bedroom') cr.nod(1);
    debounce('duck', 3600, () => { li.classList.remove('talk'); if (inRoom === li) { roomBox.className = 'pk low'; cr.pose('peek', { tilt: 5 }); } });
  }
  cards.addEventListener('pointerover', e => { if (e.pointerType === 'mouse') { const li = e.target.closest('li'); if (li && li !== inRoom) enter(li); } });
  cards.addEventListener('focusin', e => { const li = e.target.closest('li'); if (li && e.target.matches(':focus-visible')) enter(li); });
  cards.addEventListener('pointermove', e => { const b = e.target.closest('button'); if (!b || e.pointerType !== 'mouse' || calm.matches) return; const r = b.getBoundingClientRect(); b.style.setProperty('--ry', `${((e.clientX - r.left) / r.width - .5) * 7}deg`); b.style.setProperty('--rx', `${(.5 - (e.clientY - r.top) / r.height) * 6}deg`); });
  cards.addEventListener('pointerout', e => { const b = e.target.closest('button'); if (b && !b.contains(e.relatedTarget)) { b.style.removeProperty('--rx'); b.style.removeProperty('--ry'); } });
  cards.addEventListener('click', e => { const b = e.target.closest('[data-room]'); if (!b) return; enter(b.closest('li'), 'On it! Follow me.'); cr.jump(34); pickRoom(b.dataset.room); later(calm.matches ? 0 : 800, () => go('#prices')); });
  cards.addEventListener('keydown', e => { if (e.target !== cards || !/^Arrow(Left|Right)$/.test(e.key)) return; e.preventDefault(); cards.scrollBy({ left: (e.key === 'ArrowRight' ? 1 : -1) * 300, behavior: calm.matches ? 'auto' : 'smooth' }); });
  /* the wipe follows the scroll: sideways on phones, downwards on larger screens */
  const swipe = matchMedia('(max-width:640px)'); let wiping = 0; const wipe = () => {
    wiping = 0; const c = cards.getBoundingClientRect(); if (c.bottom < -200 || c.top > innerHeight + 200) return; const mid = c.left + c.width / 2, box = lis.map(l => l.getBoundingClientRect());
    lis.forEach((l, i) => { const b = box[i], p = calm.matches ? 1 : Math.max(0, Math.min(1, swipe.matches ? Math.min(1.12 - (b.left + b.width / 2 - mid) / (b.width * .8), (innerHeight * .96 - b.top) / (innerHeight * .34)) : (innerHeight * .9 - b.top - (b.left - c.left) * .16) / (innerHeight * .42))); l.style.setProperty('--p', p.toFixed(3)); l.style.setProperty('--e', p > .002 && p < .998 ? 1 : 0); });
    if (swipe.matches && c.top < innerHeight * .75) { let near = 0; box.forEach((b, i) => { if (Math.abs(b.left + b.width / 2 - mid) < Math.abs(box[near].left + box[near].width / 2 - mid)) near = i; }); if (lis[near] !== inRoom) enter(lis[near], inRoom ? '' : 'Psst! Swipe me.'); }
  };
  const wipeSoon = () => { if (!wiping) wiping = requestAnimationFrame(wipe); }; addEventListener('scroll', wipeSoon, { passive: true }); cards.addEventListener('scroll', wipeSoon, { passive: true }); addEventListener('resize', wipeSoon); wipe();
  new IntersectionObserver((es, io) => { if (es.some(e => e.isIntersecting)) { io.disconnect(); if (!inRoom) enter(lis[0], swipe.matches ? 'Psst! Swipe me.' : 'Psst! Pick a room.'); } }, { threshold: .35 }).observe(lis[0]);

  /* ---------- 3. price: small Cushy runs along the line, big Cushy writes it down ---------- */
  $('#estRooms').innerHTML = roomKeys.map(k => `<button type="button" class="op" data-room="${k}">${esc(S.rooms[k].name)}</button>`).join('');
  $('#estScopes').innerHTML = Object.entries(S.scopes).map(([k, v]) => `<button type="button" class="op" data-scope="${k}" title="${esc(v.note)}">${esc(v.name)}</button>`).join('');
  const size = $('#size'), slide = $('#slide'), mini = $('#cuMini'), cp = Cushy($('#cuPrice'), { pose: 'clip', say: $('#sayPrice'), beat: 2 }), cm = Cushy(mini, { pose: 'wave', beat: 1 }); cp.idle = () => {};
  let shown = 0, roll;
  /* the floor plan, drawn to scale: 1 foot is 4.500 px, furniture keeps its real size while the room grows */
  const box = (x, y, w, h, q = .3) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${q}"/>`, FIT = {
    living: (l, w) => box(l / 2 - 3.500, w - 3.600, 7, 3) + box(l / 2 - 3.500, w - 1.500, 7, .9) + `<circle cx="${l / 2}" cy="${w - 5.700}" r="1.300"/>` + box(l / 2 - 2.500, .4, 5, 1.200) + (l > 15 ? box(l - 3.600, w / 2 - 1.500, 2.800, 2.800, .8) : ''),
    bedroom: (l, w) => box(l / 2 - 2.500, .4, 5, 6.500) + box(l / 2 - 2.200, .8, 2, 1.300) + box(l / 2 + .2, .8, 2, 1.300) + box(l / 2 - 4.600, .4, 1.700, 1.500) + box(l / 2 + 2.900, .4, 1.700, 1.500) + (w > 11 ? box(l / 2 - 2.800, w - 2, 5.600, 1.600) : ''),
    kitchen: (l, w) => box(.3, .3, l - .6, 2) + box(.3, 2.300, 2, w - 2.700) + box(l * .55, .7, 1.900, 1.200) + (w > 8.500 ? box(l / 2 - 1.200, w / 2 + .2, 4.600, 2.200) : ''),
    office: (l, w) => box(l / 2 - 2.700, .4, 5.400, 2.500) + `<circle cx="${l / 2}" cy="4.200" r="1.200"/>` + box(l - 1.700, w / 2 - 2.500, 1.300, 5) + (w > 10 ? box(.5, w - 3.400, 5.500, 2.900) : ''),
    kids: (l, w) => box(.4, .4, 6.400, 3.300) + box(.7, .8, 1.200, 2.500) + `<circle cx="${l * .62}" cy="${w * .66}" r="${Math.min(2.600, w * .22)}"/>` + box(l - 1.900, .5, 1.500, 4.500),
    dining: (l, w) => `<circle cx="${l / 2}" cy="${w / 2}" r="2"/>` + [0, 1, 2, 3].map(i => { const a = i * Math.PI / 2 + .785; return box(l / 2 + Math.cos(a) * 3 - .8, w / 2 + Math.sin(a) * 3 - .8, 1.600, 1.600, .5); }).join('') + box(l / 2 - 2.700, .3, 5.400, 1.300),
  };
  function plan(room, w, l) { const k = 4.500, L = l * k, W = w * k, x = 74 - L / 2, y = 47 - W / 2; $('#planView').innerHTML = `<svg viewBox="0 0 172 118"><clipPath id="pv"><rect width="${l}" height="${w}"/></clipPath><rect class="wl" x="${x}" y="${y}" width="${L}" height="${W}" rx="2"/><g transform="translate(${x} ${y}) scale(${k})" clip-path="url(#pv)" style="--k:${k}">${(FIT[room] || FIT.living)(l, w)}</g><text x="74" y="${y + W + 15}">${l} ft</text><text x="${x + L + 20}" y="51">${w} ft</text></svg>`; }
  function drawEst(quiet) {
    const r = S.rooms[st.room], q = quote(st.room, st.size, st.scope);
    $$('#estRooms .op').forEach(b => b.setAttribute('aria-pressed', b.dataset.room === st.room)); $$('#estScopes .op').forEach(b => b.setAttribute('aria-pressed', b.dataset.scope === st.scope));
    size.value = st.size; size.setAttribute('aria-valuetext', `${st.size} square feet`); const k = (st.size - size.min) / (size.max - size.min); slide.style.setProperty('--v', `calc(${k * 100}% + ${(.5 - k) * 60}px)`);
    const w = Math.max(6, Math.round(Math.sqrt(st.size / 1.25))), l = Math.round(st.size / w); $('#sizeOut').textContent = `${num(st.size)} sq ft`; $('#sizeHint').textContent = `About ${w} by ${l} ft`; plan(st.room, w, l);
    $('#receipt').innerHTML = `<h3 class="h3">${esc(r.name)}</h3><dl${quiet === 'drag' ? ' class="still"' : ''}>${q.rows.map(([a, b], i) => `<div style="--i:${quiet === 'drag' ? 0 : i}"><dt>${esc(a)}</dt><dd>${b ? money(b) : 'Free'}</dd></div>`).join('')}</dl><p class="total">Estimated total <b aria-hidden="true">${money(q.total)}</b><span class="sr" aria-live="polite">${money(q.total)}</span></p><p class="goods">${st.room === 'kitchen' ? 'Cabinets and fittings' : 'Furniture'} to budget for: <strong>${money(q.goods[0])} to ${money(q.goods[1])}</strong></p><button type="button" class="btn wide" id="estGo">Get a fixed price</button><p class="fine">Sample prices. We confirm the work and the price after your visit.</p>`;
    /* the total rolls to its new value */
    cancelAnimationFrame(roll); const out = $('.total b'), from = shown, to = q.total; shown = to; if (from && from !== to && !calm.matches) { const t0 = performance.now(); const f = t => { const p = Math.min(1, (t - t0) / 380); out.textContent = money(Math.round(from + (to - from) * (1 - (1 - p) ** 3))); if (p < 1) roll = requestAnimationFrame(f); }; roll = requestAnimationFrame(f); }
    return q;
  }
  const writes = line => { cp.pose('write'); cp.scribble(800); cp.say(line, 2600); debounce('write', 950, () => cp.pose('clip')); };
  const pickRoom = k => { st.room = k; st.size = S.rooms[k].size; drawEst(); cm.jump(50); writes(`${S.rooms[k].name}, got it.`); };
  let lastX = st.size;
  size.addEventListener('input', () => { const back = +size.value < lastX; lastX = +size.value; st.size = lastX; drawEst('drag'); mini.classList.toggle('flip', back); cm.pose('stand', { tilt: 9, mouth: 'big', bl: 9, br: 9 }); cm.run = 1; cp.pose('write'); cp.scribble(300); debounce('stop', 190, () => { cm.run = 0; mini.classList.remove('flip'); cm.pose(st.size > 380 ? 'no' : 'wave', st.size > 380 ? { mouth: 'oh' } : {}); cm.jump(24); cp.pose('clip'); cp.say(st.size < 100 ? 'Cozy! I like it.' : st.size > 380 ? 'Phew. That’s a big one!' : st.size > 250 ? 'Room for dancing!' : 'Noted!', 2400); }); });
  $('#est').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.room) pickRoom(b.dataset.room);
    if (b.dataset.scope) { st.scope = b.dataset.scope; drawEst(); writes({ plan: 'Just the plan. Smart.', order: 'I’ll do the shopping!', full: 'Leave it all to me!' }[st.scope] || 'Noted!'); if (st.scope === 'full') { cp.jump(40); cm.jump(60); } }
    if (b.id === 'estGo') { st.want = st.room; if (st.step === 1 || st.sent) { st.sent = ''; st.step = 2; } drawQuiz(); cp.pose('tada'); cp.jump(); cp.say('To the form!', 1600); debounce('write', 1600, () => cp.pose('clip')); later(calm.matches ? 0 : 520, () => { go('#plan'); react.quiz('want', st.want); }); }
  });
  tickle(cp, ['No hidden fees in here.', 'I’m good with numbers.', 'Careful, my pencil!']);

  /* ---------- 4. how it works: Cushy acts out each step ---------- */
  const steps = $$('#stepList button'), cs = Cushy($('#cuSteps'), { pose: 'wave', say: $('#saySteps'), beat: 3, onSee: on => { if (on && !auto && !calm.matches) auto = setInterval(() => cs.seen && !document.hidden && act((stepAt + 1) % 4), 3400); } });
  const ACT = [['write', 'Thirteen feet. Got it!', c => c.scribble(900)], ['thumbs', 'One plan. One price.', c => c.nod(2)], ['walk', 'Coming through!', c => { c.run = 1; later(1300, () => c.run = 0); }], ['tada', 'Shoes off, please!', c => c.jump(70)]];
  let stepAt = -1, auto = 0; const act = i => { stepAt = i; steps.forEach((b, j) => b.setAttribute('aria-pressed', j === i)); const [p, line, f] = ACT[i]; cs.run = 0; cs.pose(p); cs.say(line, 0); f(cs); };
  const mine = i => { clearInterval(auto); auto = -1; if (i !== stepAt) act(i); };
  steps.forEach((b, i) => { b.addEventListener('click', () => { clearInterval(auto); auto = -1; act(i); }); b.addEventListener('pointerenter', e => e.pointerType === 'mouse' && mine(i)); b.addEventListener('focus', () => b.matches(':focus-visible') && mine(i)); });
  act(0); tickle(cs, ['I do all my own stunts.', 'Next step, please!', 'Watch this!']);

  /* ---------- 5. paint preview: Cushy runs across and rolls the wall ---------- */
  const room = $('#room'), pic = $('#pic'), strips = $('#strips'), night = $('#night'), cw = $('#cuPaint'), sayW = $('#sayPaint'), ct = Cushy(cw, { pose: 'roll', say: sayW, beat: 4 }); ct.idle = () => {};
  const NS = 'http://www.w3.org/2000/svg', LANES = 9; let coat, prevWall = S.paints[0][1];
  new IntersectionObserver((es, io) => { if (es.some(e => e.isIntersecting)) { $$('image[data-href]', room).forEach(i => { i.setAttribute('href', i.dataset.href); i.removeAttribute('data-href'); }); io.disconnect(); } }, { rootMargin: '900px' }).observe(room);
  const sw = (list, kind) => list.map(([n, c], i) => `<button type="button" class="sw" data-${kind}="${i}" style="--c:${c}" aria-label="${esc(n)} ${kind === 'paint' ? 'wall' : 'sofa'}" title="${esc(n)}"></button>`).join('');
  $('#paints').innerHTML = sw(S.paints, 'paint'); $('#sofas').innerHTML = sw(S.sofas, 'sofa');
  function paintWall(animate) {
    const c = S.paints[st.paint][1]; coat?.forEach(a => a.cancel()); coat = null; strips.replaceChildren(); $('#coat').style.fill = '';
    if (!animate || calm.matches) { room.style.setProperty('--wall', c); return; }
    const toLeft = !cw.classList.contains('l'), w = 2000 / LANES; cw.classList.toggle('l', toLeft); sayW.classList.toggle('l', toLeft); ct.run = 1; ct.sweep(1200);
    coat = [...Array(LANES)].map((_, i) => { const lane = document.createElementNS(NS, 'rect'); for (const [k, v] of Object.entries({ x: (toLeft ? LANES - 1 - i : i) * w - 1, y: 0, width: w + 2, height: 1240, fill: c })) lane.setAttribute(k, v); lane.style.transformBox = 'fill-box'; lane.style.transformOrigin = i % 2 ? '50% 100%' : '50% 0'; strips.append(lane); return lane.animate([{ transform: 'scaleY(0)' }, { transform: 'scaleY(1)' }], { duration: 330, delay: 90 + i * 112, easing: 'cubic-bezier(.4,.1,.3,1)', fill: 'both' }); });
    $('#coat').style.fill = prevWall; room.style.setProperty('--wall', c); const job = coat; debounce('run', 1180, () => { ct.run = 0; });
    Promise.all(coat.map(a => a.finished)).then(() => { if (coat !== job) return; $('#coat').style.fill = ''; strips.replaceChildren(); coat = null; }).catch(() => {});
  }
  const mood = x => ct.pose('roll', { ...(st.night ? { lid: .55, bl: -1, br: -1, mouth: 'smile' } : {}), ...x });
  function drawRoom(change) {
    if (!S.paints[st.paint]) st.paint = 0; if (!S.sofas[st.sofa]) st.sofa = 0; if (st.night && !night.hasAttribute('href')) night.setAttribute('href', 'assets/photos/room-night.webp');
    room.style.setProperty('--sofa', S.sofas[st.sofa][1]); room.style.setProperty('--night', +st.night);
    if (change === undefined || change === 'paint') { paintWall(change === 'paint'); prevWall = S.paints[st.paint][1]; }
    $$('[data-paint]').forEach((b, i) => b.setAttribute('aria-pressed', i === st.paint)); $$('[data-sofa]').forEach((b, i) => b.setAttribute('aria-pressed', i === st.sofa)); $$('[data-night]').forEach(b => b.setAttribute('aria-pressed', !!+b.dataset.night === st.night));
    $('#roomCap').textContent = `Living room with ${S.paints[st.paint][0].toLowerCase()} walls and a ${S.sofas[st.sofa][0].toLowerCase()} sofa, ${st.night ? 'in the evening' : 'by day'}`;
    if (change === 'paint') { mood(); ct.say(S.paints[st.paint][2], 2800); }
    if (change === 'sofa') { mood({ eyes: 'happy' }); ct.jump(70); ct.say(S.sofas[st.sofa][2], 2800); debounce('mood', 1200, () => mood()); }
    if (change === 'light') { mood(st.night ? { mouth: 'oh' } : { mouth: 'big' }); if (!st.night) ct.jump(50); else ct.nod(1); ct.say(st.night ? 'Lamps on… so cozy.' : 'Good morning!', 2800); debounce('mood', 1400, () => mood()); }
  }
  $('#mixer').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; st.painted = true; if (b.dataset.paint) { if (+b.dataset.paint === st.paint) { ct.shake(2); ct.say('It’s already on!', 1800); return; } st.paint = +b.dataset.paint; drawRoom('paint'); } if (b.dataset.sofa) { st.sofa = +b.dataset.sofa; drawRoom('sofa'); } if (b.dataset.night) { st.night = !!+b.dataset.night; drawRoom('light'); } });
  cw.addEventListener('click', () => { st.painted = true; st.paint = (st.paint + 1) % S.paints.length; drawRoom('paint'); });
  $('#paintGo').addEventListener('click', () => { st.painted = true; pickRoom('living'); go('#prices'); });
  /* stickers: drag in, or tap to place */
  const ITEMS = { chair: ['yellow chair', 24, 'Great chair. My cousin.'], plant: ['plant', 17, 'Fresh air!'], lamp: ['floor lamp', 11, 'Bright idea!'], bear: ['teddy bear', 14, 'Hello, bear!'], desklamp: ['desk lamp', 17, 'Ooh, bendy.'], vase: ['flowers', 15, 'Smells lovely!'], stool: ['stool', 14, 'Tiny sofa!'], cushion: ['cushion', 15, 'Extra squishy!'] };
  const placed = $('#placed'), SPOTS = [[24, 74], [84, 70], [52, 40], [36, 82], [70, 82], [14, 60], [60, 66], [44, 88]];
  $('#tray').innerHTML = Object.entries(ITEMS).map(([k, [n]]) => `<button type="button" class="item" data-item="${k}" aria-label="Add the ${n} to the room"><img src="assets/stickers/${k}.webp" alt="" loading="lazy"></button>`).join('');
  function drawStuck(fresh) { placed.innerHTML = st.stuck.map(([k, x, y, r], i) => `<img src="assets/stickers/${k}.webp" alt="" draggable="false" data-i="${i}" style="left:${x}%;top:${y}%;width:${ITEMS[k][1]}%;--r:${r}deg${fresh === i ? '' : ';animation:none'}">`).join(''); $('#clearSt').hidden = !st.stuck.length; }
  function stick(k, x, y) { st.painted = true; if (st.stuck.length > 11) st.stuck.shift(); st.stuck.push([k, Math.round(x), Math.round(y), Math.round(Math.random() * 14 - 7)]); drawStuck(st.stuck.length - 1); mood({ eyes: 'happy' }); ct.jump(44); ct.say(ITEMS[k][2], 2400); debounce('mood', 1100, () => mood()); const r = pic.getBoundingClientRect(); burst(r.left + r.width * x / 100, r.top + r.height * y / 100, '#ffe01b'); }
  function drag(e, k, from) {
    if (e.button) return; const sx = e.clientX, sy = e.clientY, src = e.target.closest('button, img'); let fly = null, moved = false;
    const move = m => { if (!fly) { if (Math.hypot(m.clientX - sx, m.clientY - sy) < 8) return; moved = true; fly = new Image(); fly.src = `assets/stickers/${k}.webp`; fly.alt = ''; fly.className = 'flying'; fly.style.width = `${pic.clientWidth * ITEMS[k][1] / 100}px`; document.body.append(fly); if (from === undefined) src.style.opacity = .35; else src.style.visibility = 'hidden'; ct.say('Drop it anywhere!', 0); } m.preventDefault(); fly.style.left = `${m.clientX}px`; fly.style.top = `${m.clientY}px`; ct.lookAt(m.clientX, m.clientY, 500); };
    const end = m => { removeEventListener('pointermove', move); removeEventListener('pointerup', end); removeEventListener('pointercancel', end); if (!fly) return; fly.remove(); src.style.opacity = ''; src.dataset.dragged = 1; later(50, () => delete src.dataset.dragged); const r = pic.getBoundingClientRect(), inside = m.type === 'pointerup' && m.clientX > r.left && m.clientX < r.right && m.clientY > r.top && m.clientY < r.bottom; if (from !== undefined) st.stuck.splice(from, 1); if (inside) stick(k, (m.clientX - r.left) / r.width * 100, (m.clientY - r.top) / r.height * 100); else { drawStuck(); ct.shake(2); ct.say(from !== undefined ? 'Bye-bye!' : 'Missed! Try again.', 1900); } };
    addEventListener('pointermove', move, { passive: false }); addEventListener('pointerup', end); addEventListener('pointercancel', end);
  }
  $('#tray').addEventListener('pointerdown', e => { const b = e.target.closest('.item'); if (b) { if (e.pointerType === 'mouse') e.preventDefault(); drag(e, b.dataset.item); } });
  $('#tray').addEventListener('click', e => { const b = e.target.closest('.item'); if (b && !b.dataset.dragged) { const [x, y] = SPOTS[st.stuck.length % SPOTS.length]; stick(b.dataset.item, x, y); } });
  placed.addEventListener('pointerdown', e => { const i = e.target.dataset?.i; if (i !== undefined) { e.preventDefault(); drag(e, st.stuck[i][0], +i); } });
  $('#clearSt').addEventListener('click', () => { st.stuck = []; drawStuck(); ct.jump(40); ct.say('All tidy!', 1900); });

  /* ---------- 6. areas: the van drives over ---------- */
  const van = $('#van'), roadEl = $('#road'), sayVan = $('#sayVan'), zips = Object.keys(S.areas); let vanAt = 12;
  $('#hoods').innerHTML = Object.entries(S.areas).map(([z, n]) => `<button type="button" class="hood" data-zip="${esc(z)}" aria-pressed="false">${esc(n)}</button>`).join('');
  $('#hoods').addEventListener('click', e => {
    const b = e.target.closest('.hood'); if (!b) return; const z = b.dataset.zip; setZip(z); $('#hoodOut').innerHTML = result(z); sayVan.textContent = 'Beep beep!'; roadEl.classList.add('go');
    const to = 4 + zips.indexOf(z) * 37 % 100, x = v => `translateX(${v}%)`; van.style.transform = x(to); if (!calm.matches) van.animate([{ transform: x(vanAt), easing: 'ease-in' }, { transform: x(230), offset: .42 }, { transform: x(-115), offset: .421, easing: 'cubic-bezier(.2,.7,.3,1)' }, { transform: x(to) }], { duration: 1700 }); vanAt = to;
    debounce('van', calm.matches ? 0 : 1740, () => { roadEl.classList.remove('go'); sayVan.textContent = `Hello, ${S.areas[z]}!`; Cushy.fit(sayVan, roadEl); if (!calm.matches) sayVan.animate([{ transform: 'scale(.4) rotate(-14deg)' }, { transform: 'rotate(-3deg)' }], { duration: 380, easing: 'cubic-bezier(.3,1.7,.5,1)' }); });
  });
  van.addEventListener('click', () => { sayVan.textContent = pick(['Honk honk!', 'Hop in!', 'Mind the rug!']); Cushy.fit(sayVan, roadEl); if (!calm.matches) $('img', van).animate([{ transform: 'none' }, { transform: 'translateY(-18px) rotate(-3deg)' }, { transform: 'none' }], { duration: 420, easing: 'ease-out' }); });

  /* ---------- 7. booking: Cushy answers every answer ---------- */
  const cq = Cushy($('#cuQuiz'), { pose: 'phone', say: $('#sayQuiz'), beat: 5, onSee: on => on && !cq.met && debounce('hiq', 500, () => { if (cq.met) return; cq.met = 1; cq.say('Which room, boss?', 0); }) }); cq.idle = () => {};
  react.quiz = (what, v) => {
    cq.met = 1; const home = () => cq.pose('phone'), say = (t, ms = 0) => cq.say(t, ms); cq.look = null;
    if (what === 'want') { cq.pose('thumbs'); cq.jump(50); say(`${S.rooms[v]?.name || v}? On it!`); }
    else if (what === 'when') { cq.pose('tada'); cq.nod(2); say({ 'As soon as possible': 'Rolling up my sleeves!', 'This month': 'I’ll clear my week.', 'Next 3 months': 'Plenty of time. Nice.', 'Just pricing': 'No pressure at all.' }[v] || 'Great!'); }
    else if (what === 'budget') { cq.pose('write'); cq.scribble(900); say(v === 'I keep my furniture' ? 'Even better. I’ll work around it.' : 'Noted. I’ll make it count.'); }
    else if (what === 'back') { cq.pose('think'); say('Changed your mind? Fine by me.'); }
    else if (what === 'field') { const r = v.getBoundingClientRect(); cq.lookAt(r.left + r.width * .3, r.top + r.height / 2, 60000); if (v.name === 'phone') { cq.pose('phone'); cq.waveHand(2); say('We’ll call you on this.'); } else if (v.name === 'name' && !v.value) { cq.pose('wave'); cq.waveHand(3); say('I’m Cushy. And you?'); } else if (v.name === 'zip') { cq.pose('pin'); say('Where do I drive?'); } return; }
    else if (what === 'named') { cq.pose('wave', { eyes: 'happy' }); cq.jump(44); say(`Nice to meet you, ${v}!`); return; }
    else if (what === 'missing') { cq.pose('no'); cq.shake(3); say(v === 'phone' ? 'I need a full phone number.' : v === 'zip' ? 'The ZIP needs 5 digits.' : 'What should I call you?'); }
    else if (what === 'review') { cq.pose('clip'); cq.nod(2); say('Check my notes!'); return; }
    else if (what === 'copied') { cq.pose('thumbs'); cq.jump(60); say('Copied! High five!'); party(quiz, 18); return; }
    else if (what === 'sent') { cq.pose('tada'); cq.jump(90); say('See you soon!'); party(quiz, 34); return; }
    else if (what === 'failed') { cq.pose('no'); cq.shake(3); say('Hmm. Try once more?'); return; }
    else { home(); say('Another room? Yes!'); return; }
    debounce('quiz', 1700, home);
  };
  tickle(cq, ['Operator speaking!', 'Hello? Hello!', 'Focus! The form is down there.']);

  /* ---------- enquiry ---------- */
  const WHEN = ['As soon as possible', 'This month', 'Next 3 months', 'Just pricing'];
  const BUDGET = [3000, 8000, 20000]; const bl = [`Under ${money(BUDGET[0])}`, `${money(BUDGET[0])} to ${money(BUDGET[1])}`, `${money(BUDGET[1])} to ${money(BUDGET[2])}`, `Over ${money(BUDGET[2])}`, 'I keep my furniture', 'Not sure yet'];
  const quiz = $('#quiz'), tellCushy = (what, v) => react.quiz(what, v), body = $('#quizBody'), live = !!S.leadEndpoint;
  const backB = '<button type="button" class="btn white back" data-back aria-label="Back"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg></button>';
  const opts = (key, list) => `<div class="opts">${list.map(([v, t]) => `<button type="button" class="chip" data-pick="${key}" data-v="${esc(v)}" aria-pressed="${st[key] === v}">${esc(t)}</button>`).join('')}</div>`;
  const wantName = () => S.rooms[st.want]?.name || '';
  const so = (...a) => `<p class="so">${a.filter(Boolean).map(esc).join(', ')}</p>`;
  function summary() {
    const rows = [['Room', wantName()], ['Start', st.when], ['Furniture', st.budget]];
    if (st.want === st.room) rows.push(['Estimate', `${money(quote(st.room, st.size, st.scope).total)} for ${num(st.size)} sq ft, ${S.scopes[st.scope].name.toLowerCase()}`]);
    if (st.painted && st.want === 'living') rows.push(['Colors', `${S.paints[st.paint][0]} walls, ${S.sofas[st.sofa][0].toLowerCase()} sofa`]);
    rows.push(['Name', st.name], ['Phone', st.phone], ['ZIP code', st.zip]); return rows;
  }
  function drawQuiz(focus) {
    const n = Math.min(st.step, 4); $('.prog', quiz).setAttribute('aria-valuenow', n); $('.prog', quiz).setAttribute('aria-valuetext', `Step ${n} of 4`); $('.prog i', quiz).style.transform = `scaleX(${n / 4})`;
    
    const h = t => `<h3 tabindex="-1">${t}</h3>`;
    if (st.step === 1) body.innerHTML = h('Which room is it?') + opts('want', roomKeys.map(k => [k, S.rooms[k].name]));
    if (st.step === 2) body.innerHTML = so(wantName()) + h('When would you like to start?') + opts('when', WHEN.map(w => [w, w])) + `<div class="nav solo">${backB}</div>`;
    if (st.step === 3) body.innerHTML = so(wantName(), st.when) + h('What could you spend on furniture?') + opts('budget', bl.map(w => [w, w])) + `<div class="nav solo">${backB}</div>`;
    if (st.step === 4) body.innerHTML = so(wantName(), st.when) + h('Your contact details') + `<p class="tell">${live ? 'We only use these to call you about this room.' : 'This is a demo, so use sample details. Nothing is sent or booked.'}</p><div class="fields">` +
      [['name', 'Your name', 'text', 'name', 'Sam Rivera', ''], ['phone', 'Phone number', 'tel', 'tel', '(512) 555-0100', 'tel'], ['zip', 'ZIP code', 'text', 'postal-code', '78704', 'numeric']].map(([k, l, t, a, p, m]) => `<div><label for="q-${k}">${l}</label><input id="q-${k}" name="${k}" type="${t}" autocomplete="${a}" placeholder="${p}"${m ? ` inputmode="${m}"` : ''}${k === 'zip' ? ' maxlength="5"' : ''}${k === 'name' ? '' : ' spellcheck="false"'} value="${esc(st[k])}" aria-describedby="e-${k}"><p class="err" id="e-${k}" aria-live="polite"></p></div>`).join('') + `</div><div class="nav">${backB}<button class="btn" type="submit">Review my request</button></div>`;
    if (st.step === 5) body.innerHTML = h(st.sent === 'ok' ? 'Sent. We’ll call you soon.' : 'Does this look right?') + `<dl class="sum">${summary().map(([a, b]) => `<div><dt>${esc(a)}</dt><dd>${esc(b)}</dd></div>`).join('')}</dl>` +
      (st.sent === 'ok' ? '<button type="button" class="btn wide" data-new>Plan another room</button>' :
        `${st.sent === 'bad' ? '<p class="err" role="alert">That didn’t go through. Check your connection and try again, or call us.</p>' : ''}${live ? '' : '<p class="tell">Demo: nothing has been sent. Copy your request to keep it.</p>'}<div class="nav">${backB}${live ? `<button type="button" class="btn" data-send>${st.sent === 'wait' ? 'Sending…' : 'Send my request'}</button>` : '<button type="button" class="btn" data-copy>Copy my request</button>'}</div>`);
    if (focus) { $('h3', body).focus({ preventScroll: true }); const y = quiz.getBoundingClientRect().top; if (y < 0) quiz.scrollIntoView({ behavior: calm.matches ? 'auto' : 'smooth', block: 'start' }); }
  }
  body.addEventListener('input', e => { if (e.target.name in st) st[e.target.name] = e.target.value; });
  body.addEventListener('click', async e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.dataset.pick) { st[b.dataset.pick] = b.dataset.v; if (b.dataset.pick === 'want' && st.room !== b.dataset.v) pickRoom(b.dataset.v); st.step++; drawQuiz(true); tellCushy(b.dataset.pick, b.dataset.v); }
    if ('back' in b.dataset) { st.step--; st.sent = ''; drawQuiz(true); tellCushy('back'); }
    if ('new' in b.dataset) { Object.assign(st, { step: 1, want: '', when: '', budget: '', sent: '' }); drawQuiz(true); tellCushy('start'); }
    if ('copy' in b.dataset) { const t = summary().map(r => r.join(': ')).join('\n'); try { await navigator.clipboard.writeText(t); b.textContent = 'Copied'; tellCushy('copied'); } catch { const s = getSelection(), r = document.createRange(); r.selectNodeContents($('.sum', body)); s.removeAllRanges(); s.addRange(r); b.textContent = 'Selected. Press copy.'; } }
    if ('send' in b.dataset && st.sent !== 'wait') { st.sent = 'wait'; drawQuiz(); try { const r = await fetch(S.leadEndpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(Object.fromEntries(summary())) }); st.sent = r.ok ? 'ok' : 'bad'; } catch { st.sent = 'bad'; } drawQuiz(true); tellCushy(st.sent === 'ok' ? 'sent' : 'failed'); }
  });
  quiz.addEventListener('submit', e => {
    e.preventDefault(); if (st.step !== 4) return;
    const bad = { name: st.name.trim() ? '' : 'Add your name so we know who to ask for.', phone: st.phone.replace(/\D/g, '').length >= 10 ? '' : 'Add a phone number with the area code.', zip: /^\d{5}$/.test(st.zip.trim()) ? '' : 'Add a 5-digit ZIP code, like 78704.' };
    for (const k in bad) { $(`#e-${k}`).textContent = bad[k]; $(`#q-${k}`).toggleAttribute('aria-invalid', !!bad[k]); if (bad[k]) $(`#q-${k}`).setAttribute('aria-invalid', 'true'); }
    const first = Object.keys(bad).find(k => bad[k]); if (first) { $(`#q-${first}`).focus(); tellCushy('missing', first); return; }
    st.step = 5; drawQuiz(true); tellCushy('review');
  });
  body.addEventListener('focusin', e => { if (e.target.name) tellCushy('field', e.target); });
  body.addEventListener('change', e => { if (e.target.name === 'name' && e.target.value.trim()) tellCushy('named', e.target.value.trim().split(/\s+/)[0].slice(0, 14)); });

  /* ---------- 8. questions, and the footer nap ---------- */
  const cf = Cushy($('#cuFaq'), { pose: 'think', say: $('#sayFaq'), beat: 6 }); cf.idle = () => { cf.hush(); cf.pose('think'); };
  const FAQ = ['Easy! We do it all.', 'Free as air.', 'Pretty soon!', 'Promise: no surprises.', 'Good thinking.', 'Old friends welcome!', 'Renters are fine too.', 'Stay on your sofa!'];
  $$('#qa details').forEach((d, i) => d.addEventListener('toggle', () => { if (!d.open) return; cf.pose(i % 2 ? 'thumbs' : 'wave', { eyes: 'open' }); cf.nod(2); cf.say(FAQ[i] || 'Good question!', 3000); const r = d.getBoundingClientRect(); cf.lookAt(r.left, r.top, 1800); }));
  tickle(cf, ['Ask me anything!', 'Hmm… no, still thinking.', 'I know this one!']);
  const cz = Cushy($('#cuFoot'), { pose: 'nap', say: $('#sayFoot'), beat: 7 }); let awake = false; const snooze = () => { awake = false; cz.pose('nap'); cz.say('Zzz…', 0); }; cz.idle = () => {};
  const wakeUp = line => { if (!awake) { awake = true; cz.pose('tada', { eyes: 'open', mouth: 'oh' }); cz.jump(90); cz.say(line || 'I’m up! I’m up!', 0); later(700, () => awake && cz.pose('wave')); } debounce('nap', 3600, snooze); };
  $('#cuFoot').addEventListener('click', () => { awake ? (cz.jump(70), cz.say(pick(['Five more minutes?', 'Let’s go!', 'Is it Monday?']), 0), debounce('nap', 3600, snooze)) : wakeUp(); }); $$('.foot .acts a').forEach(a => ['pointerenter', 'focus'].forEach(t => a.addEventListener(t, () => wakeUp('Free visit? I’m up!')))); cz.say('Zzz…', 0);

  /* ---------- phone buttons: hidden while the first screen, price panel, enquiry or footer buttons are on screen ---------- */
  const dock = $('#dock'), seen = new Set();
  const watch = (margin, els) => { const io = new IntersectionObserver(es => { es.forEach(x => x.isIntersecting ? seen.add(x.target) : seen.delete(x.target)); dock.classList.toggle('on', !seen.size); }, { rootMargin: `0px 0px ${margin} 0px` }); els.forEach(x => io.observe(x)); };
  watch('-35%', [$('.hero'), cards, $('#est'), $('#mixer'), $('#quiz')]); watch('0px', [$('.foot .acts')]);

  /* ---------- start, keeping what a visitor had typed if the page is updated under them ---------- */
  const start = d => { if (d && d.room in S.rooms) Object.assign(st, d); if (st.sent === 'wait') st.sent = ''; if (!Array.isArray(st.stuck)) st.stuck = []; drawEst(); drawRoom(); drawStuck(); drawQuiz(); if (st.zip) setZip(st.zip);
    intro(); };
  const hot = window.claude?.hot; hot?.snapshot?.(() => ({ ...st }));
  hot?.ready ? hot.ready(start) : start(hot?.data);
})();
