(function(){
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Nav: glass bar after scrolling + mobile menu
  const nav = document.getElementById('nav'), toggle = document.getElementById('navToggle');
  const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 40);
  onScroll(); window.addEventListener('scroll', onScroll, {passive:true});
  toggle.addEventListener('click', () => { const o = nav.classList.toggle('open'); toggle.setAttribute('aria-expanded', o); });
  document.querySelectorAll('#navLinks a').forEach(a => a.addEventListener('click', () => { nav.classList.remove('open'); toggle.setAttribute('aria-expanded', false); }));
  // Missing images → show the placeholder pattern instead of a broken icon
  document.querySelectorAll('img').forEach(img => {
    const hide = () => {
      const next = (img.dataset.fallbacks || '').split(' ').filter(Boolean);
      if (next.length) { img.dataset.fallbacks = next.slice(1).join(' '); img.src = next[0]; return; }   // try the next source first
      img.style.display = 'none';
    };
    img.addEventListener('error', hide);
    const ok = () => {
      if (img.dataset.fallbacks && img.naturalWidth === 120) return hide();
      if (img.parentElement) img.parentElement.classList.remove('ph');
    };
    img.addEventListener('load', ok);
    if (img.complete && img.naturalWidth > 0) ok();
    if (img.complete && img.naturalWidth === 0) hide();
  });

  // Count-up numbers when they scroll into view
  const counts = document.querySelectorAll('.count');
  const fmt = n => n.toLocaleString('en-US');
  const run = el => {
    const to = +el.dataset.to;
    if (reduce) { el.textContent = fmt(to); return; }
    const t0 = performance.now(), dur = 1600;
    const tick = t => { const p = Math.min((t - t0) / dur, 1); el.textContent = fmt(Math.round(to * (1 - Math.pow(1 - p, 3)))); if (p < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  };
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { run(e.target); io.unobserve(e.target); } }), {threshold:.6});
    counts.forEach(c => io.observe(c));
  } else counts.forEach(run);
  // ===== Services motion =====
  (function(){
    const aiTile = document.querySelector('.t-ai'), chat = aiTile && aiTile.querySelector('.chat');
    const notif = document.getElementById('notif'), notifText = document.getElementById('notifText');
    const msgs = ['New lead from Google', 'New lead from Instagram', 'Call booked', 'New customer', 'New lead from Facebook'];
    if (reduce) { if (chat) chat.classList.add('play'); return; }
    let started = false,active=true;
    const start = () => {
      if (started) return; started = true;
      chat.classList.add('play');
      setInterval(() => { if(document.hidden||!active)return;chat.classList.remove('play'); void chat.offsetWidth; chat.classList.add('play'); }, 14000);
      let n = 0;
      setInterval(() => {
        if(!active||document.hidden)return; n = (n + 1) % msgs.length; notifText.textContent = msgs[n];
        notif.classList.remove('pop'); void notif.offsetWidth; notif.classList.add('pop');
      }, 2400);
    };
    if ('IntersectionObserver' in window) {
      const o = new IntersectionObserver(es => { active=es.some(e => e.isIntersecting);if(active)start(); }, {threshold:.3});
      o.observe(aiTile);
    } else start();

    // gentle 3D tilt on service tiles
    if (matchMedia('(pointer: fine)').matches) {
      document.querySelectorAll('.tile').forEach(t => {
        t.addEventListener('pointerenter', () => { t.style.transition = 'transform .2s ease-out, border-color .3s'; });
        t.addEventListener('pointermove', e => {
          const r = t.getBoundingClientRect();
          const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
          t.style.transform = 'perspective(1200px) rotateX(' + (-y * 4) + 'deg) rotateY(' + (x * 5) + 'deg) translateY(-4px)';
        });
        t.addEventListener('pointerleave', () => { t.style.transition = 'transform .6s cubic-bezier(.2,.7,.2,1), border-color .3s'; t.style.transform = ''; });
      });
    }
  })();


  // ===== Automation pipeline =====
  (function(){
    const pipe = document.getElementById('pipe'); if (!pipe) return;
    const nodes = pipe.querySelectorAll('.pnode'), links = pipe.querySelectorAll('.plink');
    const render = step => {
      nodes.forEach((n, i) => { n.classList.toggle('done', step > i); n.classList.toggle('active', step === i); });
      links.forEach((l, i) => { l.classList.toggle('fill', step > i); l.classList.toggle('moving', step === i + 1); });
    };
    if (reduce) { render(4); return; }
    let step = 0, timer;
    const run = () => { render(step); step = (step + 1) % 6; };
    pipe.closest('.tile').addEventListener('replay',()=>{step=0;run()});
    const o = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting && !timer) { run(); timer = setInterval(run, 1100); }
      else if (!e.isIntersecting && timer) { clearInterval(timer); timer = null; }
    }), {threshold:.3});
    o.observe(pipe);
  })();


  // ===== Marketing trend line (drawn to fit the bars exactly) =====
  (function(){
    const svg = document.getElementById('spark'); if (!svg) return;
    const bars = svg.parentElement.querySelectorAll('.bars i'), NS = 'http://www.w3.org/2000/svg';
    const el = (tag, attrs) => { const n = document.createElementNS(NS, tag); for (const k in attrs) n.setAttribute(k, attrs[k]); return n; };
    const draw = () => {
      const W = svg.clientWidth, H = svg.clientHeight; if (!W) return;
      const box = svg.getBoundingClientRect(), bb = svg.parentElement.querySelector('.bars').getBoundingClientRect();
      const off = bb.top + bb.height - (box.top + box.height);   // bars and svg share the same bottom edge
      const pts = Array.from(bars).map((b, i, a) => {
        const x = b.offsetLeft + b.offsetWidth / 2, top = H - b.offsetHeight + off;
        return [x, i === a.length - 1 ? top : top - 14];            // float above each bar, land on the red one
      });
      // smooth curve through every point (Catmull-Rom → cubic Bézier)
      let d = 'M' + pts[0][0] + ' ' + pts[0][1];
      for (let i = 0; i < pts.length - 1; i++) {
        const p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
        d += ' C' + (p1[0] + (p2[0] - p0[0]) / 6) + ' ' + (p1[1] + (p2[1] - p0[1]) / 6) + ',' + (p2[0] - (p3[0] - p1[0]) / 6) + ' ' + (p2[1] - (p3[1] - p1[1]) / 6) + ',' + p2[0] + ' ' + p2[1];
      }
      const last = pts[pts.length - 1];
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      svg.innerHTML = '<defs><linearGradient id="sparkStroke" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset=".6" stop-color="#fff"/><stop offset="1" stop-color="#FF4A50"/></linearGradient>' +
        '<linearGradient id="sparkFill" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".14"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>' +
        '<clipPath id="sparkClip"><rect x="0" y="-20" width="' + (bars[bars.length - 1].offsetLeft - 4) + '" height="' + (H + 20) + '"/></clipPath></defs>';
      svg.appendChild(el('path', {class:'spark__area', d:d + ' L' + last[0] + ' ' + H + ' L' + pts[0][0] + ' ' + H + ' Z', fill:'url(#sparkFill)', 'clip-path':'url(#sparkClip)'}));
      const line = el('path', {class:'spark__line', d});
      svg.appendChild(line);
      svg.appendChild(el('path', {class:'spark__glint', d}));
      pts.slice(0, -1).forEach((p, i) => { const c = el('circle', {class:'spark__pt', cx:p[0], cy:p[1], r:3.5}); c.style.transitionDelay = (1 + 1.6 * (i + 1) / pts.length) + 's'; svg.appendChild(c); });
      svg.appendChild(el('circle', {class:'spark__ring', cx:last[0], cy:last[1], r:6}));
      svg.appendChild(el('circle', {class:'spark__end', cx:last[0], cy:last[1], r:6}));
      svg.style.setProperty('--len', Math.ceil(line.getTotalLength()) + 1);
    };
    draw();
    if ('ResizeObserver' in window) new ResizeObserver(draw).observe(svg); else addEventListener('resize', draw);
  })();
  // ===== More motion =====
  // split section headings into words (keeps <br> and <em>)
  let wi = 0;
  const splitWords = node => {
    Array.from(node.childNodes).forEach(n => {
      if (n.nodeType === 3) {
        const frag = document.createDocumentFragment();
        n.textContent.split(/(\s+)/).forEach(part => {
          if (!part) return;
          if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
          const w = document.createElement('span'); w.className = 'w';
          const inner = document.createElement('span'); inner.textContent = part; inner.style.setProperty('--i', wi++);
          w.appendChild(inner); frag.appendChild(w);
        });
        n.replaceWith(frag);
      } else if (n.nodeType === 1 && n.tagName !== 'BR') splitWords(n);
    });
  };
  document.querySelectorAll('.h2').forEach(h => { wi = 0; splitWords(h); });

  if (!reduce) {
    // scramble-decode the hero kicker
    const kick = document.querySelector('.hero .kicker');
    if (kick) {
      const final = kick.textContent, chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ#%&*';
      let f = 0;
      const tick = () => {
        kick.textContent = final.split('').map((c, i) => (c === ' ' || c === '·' || i < f / 2) ? c : chars[Math.random() * chars.length | 0]).join('');
        if (f++ < final.length * 2) setTimeout(tick, 19); else kick.textContent = final;
      };
      setTimeout(tick, 300);
    }

    // hero stat cards count up on load
    document.querySelectorAll('.hcount').forEach(el => {
      const to = +el.dataset.to, t0 = performance.now() + 700, dur = 1500;
      el.textContent = '0';
      const step = t => { const p = Math.max(0, Math.min((t - t0) / dur, 1)); el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))).toLocaleString('en-US'); if (p < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    });

    // marquee speeds up (and reverses) with scroll velocity
    const track = document.querySelector('.marquee__track');
    const anim = track && track.getAnimations ? track.getAnimations()[0] : null;
    if (anim) {
      let lastY = scrollY, vel = 0, running = false;
      const loop = () => {
        const dy = scrollY - lastY; lastY = scrollY;
        vel += (dy - vel) * 0.1;
        const boost = Math.min(Math.abs(vel) * 0.25, 5);
        anim.playbackRate = (vel < -0.5 ? -1 : 1) * (1 + boost);
        if (dy || Math.abs(vel) > 0.02) requestAnimationFrame(loop);
        else { running = false; vel = 0; anim.playbackRate = 1; }
      };
      addEventListener('scroll', () => { if (!running) { running = true; requestAnimationFrame(loop); } }, {passive:true});
    }

    if (matchMedia('(pointer: fine)').matches) {
      // custom cursor
      const dot = document.createElement('div'), ring = document.createElement('div');
      dot.className = 'cursor'; ring.className = 'cursor-ring';
      document.body.append(dot, ring);
      let mx = -100, my = -100, rx = -100, ry = -100, moving=false;
      addEventListener('pointermove', e => { mx = e.clientX; my = e.clientY; if(!moving){moving=true;requestAnimationFrame(follow)} document.body.classList.add('cursor-on'); });
      document.addEventListener('pointerleave', () => document.body.classList.remove('cursor-on'));
      const follow = () => {
        rx += (mx - rx) * 0.18; ry += (my - ry) * 0.18;
        dot.style.transform = 'translate(' + mx + 'px,' + my + 'px) translate(-50%,-50%)';
        ring.style.transform = 'translate(' + rx + 'px,' + ry + 'px) translate(-50%,-50%)';
        if(Math.abs(rx-mx)+Math.abs(ry-my)>0.15)requestAnimationFrame(follow); else moving=false;
      };
      follow();
      document.querySelectorAll('a, button, summary, [role="button"]').forEach(el => {
        el.addEventListener('pointerenter', () => ring.classList.add('hover'));
        el.addEventListener('pointerleave', () => ring.classList.remove('hover'));
      });

    }
  }

  // ===== Extra motion =====
  if (!reduce) {
    // scroll progress + hero parallax
    const bar = document.getElementById('progress');
    const heroName = document.querySelector('.hero__name');
    const photo = document.querySelector('.hero__photo');
    const onScrollFx = () => {
      const y = window.scrollY, h = document.documentElement.scrollHeight - innerHeight;
      bar.style.transform = 'scaleX(' + (h > 0 ? y / h : 0) + ')';
      if (y < innerHeight * 1.2) {
        heroName.style.setProperty('--py', (y * 0.35) + 'px');
        photo.style.setProperty('--ph', (y * -0.08) + 'px');
      }
    };
    onScrollFx(); window.addEventListener('scroll', onScrollFx, {passive:true});

    // glow follows the mouse in the hero
    const hero = document.querySelector('.hero'), glow = document.querySelector('.hero__glow');
    hero.addEventListener('pointermove', e => {
      const r = hero.getBoundingClientRect();
      glow.style.setProperty('--gx', ((e.clientX - r.left) / r.width - .5) * 80 + 'px');
      glow.style.setProperty('--gy', ((e.clientY - r.top) / r.height - .5) * 80 + 'px');
    });

    // cursor spotlight on cards
    document.querySelectorAll('.tile,.step,.quote').forEach(c => {
      c.classList.add('spot');
      c.addEventListener('pointermove', e => {
        const r = c.getBoundingClientRect();
        c.style.setProperty('--mx', e.clientX - r.left + 'px');
        c.style.setProperty('--my', e.clientY - r.top + 'px');
      });
    });
  }

  // scroll reveal with stagger (also triggers the chat, flow and bar animations)
  const targets = document.querySelectorAll('.compare-copy,.comparison,.focus-case,.recommend,.offers, .world__copy, .globe, .sp, .head, .m1__copy > .h2, .m1__copy > .kicker, .m1__inds, .tools, .intro > *, .tile, .short, .project, .step, .values, .tmarq, .faq > *, .faq details, .book, .foot, .cmp, .pah, .pa, .lgh, .inds, .ct__head, .pr__l, .ct__card, .pr__card');
  targets.forEach(el => {
    if (reduce) { el.classList.add('in'); return; }
    el.classList.add('io');
    const sibs=Array.from(el.parentElement.children).filter(c=>c.tagName===el.tagName);
    el.style.setProperty('--d', Math.max(0, Math.min(sibs.indexOf(el), 5)) * 0.1 + 's');
  });
  if ('IntersectionObserver' in window && !reduce) {
    const ro = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); ro.unobserve(e.target); } }), {threshold:.045, rootMargin:'0px 0px 40px 0px'});
    targets.forEach(t => ro.observe(t));
  } else targets.forEach(t => t.classList.add('in'));

  const yr = document.getElementById('year'); if (yr) yr.textContent = new Date().getFullYear();
})();
