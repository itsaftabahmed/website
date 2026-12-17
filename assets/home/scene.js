/* ===================== 3D ELEMENTS (three.js) ===================== */
// three.js (~600 KB) is fetched once the page has finished loading, so it never slows the first paint
(function(){
  const start = () => {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches || !window.WebGLRenderingContext) return;
    const test = document.createElement('canvas');
    const ctx = test.getContext('webgl2') || test.getContext('webgl');
    if (!ctx) return;
    ctx.getExtension('WEBGL_lose_context')?.loseContext();
    const s = document.createElement('script');
    s.src = 'assets/three.min.js';
    s.onload = () => {try{init3D()}catch{document.querySelector('.hero3d')?.remove()}};
    document.head.appendChild(s);
  };
  const idle = () => ('requestIdleCallback' in window) ? requestIdleCallback(start, {timeout:1500}) : setTimeout(start, 200);
  if (document.readyState === 'complete') idle(); else addEventListener('load', idle, {once:true});
})();

function init3D(){
  if (!window.THREE) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const DPR = Math.min(window.devicePixelRatio || 1, 1.5);
  const mouse = {x:0, y:0};
  addEventListener('pointermove', e => { mouse.x = e.clientX / innerWidth - .5; mouse.y = e.clientY / innerHeight - .5; }, {passive:true});

  /* ---------- HERO: lead magnet, AI chip and chat bubble (one matching chip-style set) ---------- */
  const hero = document.querySelector('.hero'), photo = document.querySelector('.hero__photo');
  if (hero && photo) {
    const canvas = document.createElement('canvas');
    canvas.className = 'hero3d'; canvas.setAttribute('aria-hidden', 'true');
    hero.insertBefore(canvas, hero.querySelector('.hero__grid'));
    const renderer = new THREE.WebGLRenderer({canvas, alpha:true, antialias:true});
    renderer.setPixelRatio(DPR);
    const scene = new THREE.Scene();
    const cam = new THREE.PerspectiveCamera(35, 1, .1, 100); cam.position.set(0, 0, 12);

    scene.add(new THREE.AmbientLight(0xffffff, .4));
    const key = new THREE.DirectionalLight(0xffffff, 1.4); key.position.set(-5, 6, 8); scene.add(key);
    const redLight = new THREE.PointLight(0xff2a33, 3, 40); redLight.position.set(4, -2, 5); scene.add(redLight);
    const rim = new THREE.PointLight(0xffffff, 1.4, 40); rim.position.set(3, 5, -4); scene.add(rim);

    const red = new THREE.MeshPhysicalMaterial({color:0xE01119, metalness:.55, roughness:.22, clearcoat:1, clearcoatRoughness:.15});
    const chrome = new THREE.MeshPhysicalMaterial({color:0x1a1a1a, metalness:.95, roughness:.2, clearcoat:1});
    const steel = new THREE.MeshStandardMaterial({color:0xbfbfbf, metalness:1, roughness:.3});

    // chip-style slab: any flat outline becomes a thin dark chrome block whose top face is drawn like the AI chip
    // (dark face, grey inner border, red circuit ticks along the edge, glowing red artwork) with grey metal pins
    const chipSlab = (shape, b, drawArt, pins) => {
      const w = b[2] - b[0], h = b[3] - b[1], CW = 512, CH = Math.round(512 * h / w);
      const cv = document.createElement('canvas'); cv.width = CW; cv.height = CH; const x = cv.getContext('2d');
      const toC = (px, py) => [(px - b[0]) / w * CW, (b[3] - py) / h * CH];
      const pts = shape.getSpacedPoints(400).map(p => toC(p.x, p.y));
      const outline = () => { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); };
      x.fillStyle = '#0d0d0d'; x.fillRect(0, 0, CW, CH);
      x.save(); outline(); x.clip();
      x.strokeStyle = 'rgba(224,17,25,.55)'; x.lineWidth = 4;
      for (let i = 0; i < pts.length; i += 16) {
        const a = pts[i], n = pts[(i + 2) % pts.length], tx = n[0] - a[0], ty = n[1] - a[1], l = Math.hypot(tx, ty) || 1, nx = -ty / l * 26, ny = tx / l * 26;
        x.beginPath(); x.moveTo(a[0] - nx, a[1] - ny); x.lineTo(a[0] + nx, a[1] + ny); x.stroke();
      }
      outline(); x.strokeStyle = '#2c2c2c'; x.lineWidth = 70; x.stroke();     // grey inner border (the clip keeps the inner half)
      outline(); x.strokeStyle = '#0d0d0d'; x.lineWidth = 52; x.stroke();
      x.restore();
      x.shadowColor = '#E01119'; x.shadowBlur = 40; drawArt(x, toC, CW / w);
      const tex = new THREE.CanvasTexture(cv);
      const topMat = new THREE.MeshStandardMaterial({map:tex, emissive:0xffffff, emissiveMap:tex, emissiveIntensity:.55, metalness:.3, roughness:.35});
      const g = new THREE.Group();
      const body = new THREE.ExtrudeGeometry(shape, {depth:.14, bevelEnabled:false, curveSegments:48}); body.translate(0, 0, -.07);
      g.add(new THREE.Mesh(body, chrome));
      const topGeo = new THREE.ShapeGeometry(shape, 48), uv = topGeo.attributes.uv, pos = topGeo.attributes.position;
      for (let i = 0; i < uv.count; i++) uv.setXY(i, (pos.getX(i) - b[0]) / w, (pos.getY(i) - b[1]) / h);
      const top = new THREE.Mesh(topGeo, topMat); top.position.z = .071; g.add(top);
      const pg = new THREE.BoxGeometry(.06, .16, .035);
      (pins || []).forEach(([px, py, rot]) => { const pin = new THREE.Mesh(pg, steel); pin.position.set(px, py, -.03); pin.rotation.z = rot || 0; g.add(pin); });
      g.userData.top = topMat; return g;
    };

    // lead magnet: horseshoe slab, neon trace down the middle, grey metal pole ends
    const MR = 1, Mr = .42, MY = -1.15;
    const magShape = new THREE.Shape();
    magShape.moveTo(-MR, MY); magShape.lineTo(-MR, 0); magShape.absarc(0, 0, MR, Math.PI, 0, true); magShape.lineTo(MR, MY);
    magShape.lineTo(Mr, MY); magShape.lineTo(Mr, 0); magShape.absarc(0, 0, Mr, 0, Math.PI, false); magShape.lineTo(-Mr, MY); magShape.closePath();
    const magPins = []; [-1, 1].forEach(sx => [.52, .71, .9].forEach(px => magPins.push([sx * px, MY - .07])));
    let magnet = chipSlab(magShape, [-1.1, -1.35, 1.1, 1.1], (x, toC) => {
      x.save(); x.shadowBlur = 0;
      [-1, 1].forEach(sx => {
        const a = toC(sx < 0 ? -MR + .06 : Mr, -.78), e = toC(sx < 0 ? -Mr : MR - .06, MY + .06);
        x.fillStyle = '#8c8c8c'; x.fillRect(a[0], a[1], e[0] - a[0], e[1] - a[1]);
        const s2 = toC(sx < 0 ? -Mr : MR - .06, -.84); x.fillStyle = '#5a5a5a'; x.fillRect(a[0], a[1], s2[0] - a[0], s2[1] - a[1]);
      });
      x.restore();
      x.strokeStyle = '#FF2A33'; x.lineWidth = 16; x.lineCap = 'round';
      const c = (MR + Mr) / 2; x.beginPath(); let p = toC(-c, -.66); x.moveTo(p[0], p[1]);
      for (let a = Math.PI; a >= 0; a -= .05) { p = toC(Math.cos(a) * c, Math.sin(a) * c); x.lineTo(p[0], p[1]); }
      p = toC(c, -.66); x.lineTo(p[0], p[1]); x.stroke();
    }, magPins);
    const magRed = magnet.userData.top;
    const magnetBody = magnet; magnetBody.scale.setScalar(1.3);
    { const holder = new THREE.Group(); holder.add(magnetBody); scene.add(holder); var magnetHolder = holder; }
    magnet = magnetHolder;
    magnet.rotation.set(-.45, .3, 1.0);     // tilted like the chip; poles open to the lower right, where the leads come from
    // each lead is a tiny glowing person: round head + rounded shoulders
    const headGeo = new THREE.SphereGeometry(.42, 20, 16);
    const bodyGeo = new THREE.SphereGeometry(.72, 24, 12, 0, Math.PI * 2, 0, Math.PI / 2); bodyGeo.scale(1, 1.05, .7);
    const baseGeo = new THREE.CircleGeometry(.72, 24); baseGeo.rotateX(Math.PI / 2); baseGeo.scale(1, 1, .7);
    const makePerson = mat => {
      const g = new THREE.Group();
      const head = new THREE.Mesh(headGeo, mat); head.position.y = .62;
      const body = new THREE.Mesh(bodyGeo, mat); body.position.y = -.62;
      const base = new THREE.Mesh(baseGeo, mat); base.position.y = -.62;
      g.add(head, body, base); return g;
    };
    const leadMats = [new THREE.MeshBasicMaterial({color:0xffffff}), new THREE.MeshBasicMaterial({color:0xff4a50})];
    const leads = Array.from({length:12}, (_, i) => {
      const m = makePerson(leadMats[i % 3 === 0 ? 1 : 0]); scene.add(m);
      return {m, t:Math.random(), speed:.28 + Math.random() * .22, from:new THREE.Vector3(), bend:new THREE.Vector3()};
    });
    const magPole = new THREE.Vector3(), magDir = new THREE.Vector3();
    let magUnit = 1, magFlash = 0, lastT = 0;
    const spawnLead = L => {
      const a = (Math.random() - .5) * 1.3, dist = magUnit * (2.2 + Math.random() * 1.8);
      const dir = magDir.clone().applyAxisAngle(new THREE.Vector3(0, 0, 1), a);
      L.from.copy(magPole).addScaledVector(dir, dist); L.from.z += (Math.random() - .5) * magUnit;
      if (L.from.y > magPole.y + magUnit * .6) L.from.y = magPole.y - (L.from.y - magPole.y) * .4;   // keep leads clear of the nav bar
      L.bend.set(-dir.y, dir.x, 0).multiplyScalar((Math.random() - .5) * magUnit * 1.6);
      L.t = 0;
    };

    // AI chip with glowing top
    const tc = document.createElement('canvas'); tc.width = tc.height = 512;
    const c2 = tc.getContext('2d');
    c2.fillStyle = '#0d0d0d'; c2.fillRect(0, 0, 512, 512);
    c2.strokeStyle = '#2c2c2c'; c2.lineWidth = 10; c2.strokeRect(60, 60, 392, 392);
    c2.strokeStyle = 'rgba(224,17,25,.55)'; c2.lineWidth = 4;
    for (let i = 0; i < 6; i++) {
      const p = 110 + i * 58;
      c2.beginPath(); c2.moveTo(p, 0); c2.lineTo(p, 60); c2.stroke();
      c2.beginPath(); c2.moveTo(p, 512); c2.lineTo(p, 452); c2.stroke();
      c2.beginPath(); c2.moveTo(0, p); c2.lineTo(60, p); c2.stroke();
      c2.beginPath(); c2.moveTo(512, p); c2.lineTo(452, p); c2.stroke();
    }
    c2.shadowColor = '#E01119'; c2.shadowBlur = 40; c2.fillStyle = '#FF2A33';
    c2.font = '900 190px Archivo, Arial, sans-serif'; c2.textAlign = 'center'; c2.textBaseline = 'middle';
    c2.fillText('AI', 256, 270);
    const chipTex = new THREE.CanvasTexture(tc);
    const chipTop = new THREE.MeshStandardMaterial({map:chipTex, emissive:0xffffff, emissiveMap:chipTex, emissiveIntensity:.55, metalness:.3, roughness:.35});
    const chipBody = new THREE.Mesh(new THREE.BoxGeometry(1, .14, 1), [chrome, chrome, chipTop, chrome, chrome, chrome]);
    const chip = new THREE.Group(); chip.add(chipBody);
    const pinGeo = new THREE.BoxGeometry(.06, .035, .16);
    for (let i = 0; i < 6; i++) {
      const o = -.36 + i * .144;
      [[o, .58, 0], [o, -.58, 0], [.58, o, Math.PI / 2], [-.58, o, Math.PI / 2]].forEach(([x, z, r]) => {
        const pin = new THREE.Mesh(pinGeo, steel); pin.position.set(x, -.04, z); pin.rotation.y = r; chip.add(pin);
      });
    }
    scene.add(chip);

    // chat bubble: speech-bubble slab in the chip style, with glowing red typing dots that bounce
    const bw = 2.2, bh = 1.35, br = .45, bubShape = new THREE.Shape();
    { const L = -bw / 2, R = bw / 2, T = bh / 2, B = -bh / 2;
      bubShape.moveTo(L + br, T); bubShape.lineTo(R - br, T); bubShape.quadraticCurveTo(R, T, R, T - br);
      bubShape.lineTo(R, B + br); bubShape.quadraticCurveTo(R, B, R - br, B);
      bubShape.lineTo(L + 1.0, B); bubShape.lineTo(L + .3, B - .5); bubShape.lineTo(L + .45, B);   // tail
      bubShape.lineTo(L + br, B); bubShape.quadraticCurveTo(L, B, L, B + br);
      bubShape.lineTo(L, T - br); bubShape.quadraticCurveTo(L, T, L + br, T); }
    const bubPins = []; [-.6, -.3, 0, .3, .6].forEach(px => bubPins.push([px, bh / 2 + .07]));
    [-.2, .15].forEach(py => { bubPins.push([bw / 2 + .07, py, Math.PI / 2]); bubPins.push([-bw / 2 - .07, py, Math.PI / 2]); });
    const bubbleBody = chipSlab(bubShape, [-1.15, -1.2, 1.15, .72], () => {}, bubPins); bubbleBody.scale.setScalar(1.15);
    const bubble = new THREE.Group(); bubble.add(bubbleBody); scene.add(bubble);
    const dotMat = new THREE.MeshBasicMaterial({color:0xff2a33});
    const dotHalo = new THREE.MeshBasicMaterial({color:0xE01119, transparent:true, opacity:.35, blending:THREE.AdditiveBlending, depthWrite:false});
    const dots = [-.45, 0, .45].map(xp => {
      const d = new THREE.Group(); d.add(new THREE.Mesh(new THREE.SphereGeometry(.13, 24, 24), dotMat), new THREE.Mesh(new THREE.SphereGeometry(.2, 20, 20), dotHalo));
      d.scale.z = .5; d.position.set(xp, 0, .1); bubbleBody.add(d); return d;
    });
    bubble.rotation.set(-.45, .3, 0);

    const N = 220, pos = new Float32Array(N * 3);
    for (let i = 0; i < N; i++) { pos[i*3] = (Math.random() - .5) * 20; pos[i*3+1] = (Math.random() - .5) * 11; pos[i*3+2] = -4 + Math.random() * 5; }
    const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const dust = new THREE.Points(pg, new THREE.PointsMaterial({color:0xff4a50, size:.03, transparent:true, opacity:.55}));
    scene.add(dust);

    const toWorld = (x, y, W, H) => {
      const v = new THREE.Vector3(x / W * 2 - 1, -(y / H) * 2 + 1, .5).unproject(cam);
      const d = v.sub(cam.position).normalize();
      return cam.position.clone().add(d.multiplyScalar(-cam.position.z / d.z));
    };
    const base = new Map();
    const layout = () => {
      const W = hero.clientWidth, H = hero.clientHeight;
      renderer.setSize(W, H, false); cam.aspect = W / H; cam.updateProjectionMatrix();
      const hb = hero.getBoundingClientRect(), pb = photo.getBoundingClientRect();
      const L = pb.left - hb.left, T = pb.top - hb.top, PW = pb.width, PH = pb.height;
      const unit = toWorld(L + PW, T, W, H).x - toWorld(L, T, W, H).x;
      const px = v => v / PW * unit;
      const put = (m, x, y, s) => { const p = toWorld(x, y, W, H); m.position.copy(p); m.scale.setScalar(s); base.set(m, p.clone()); };
      const narrow = W < 700;
      const mid = W > 860 && W <= 1100;       // half-screen desktop: keep chip and bubble inside the photo, clear of the text
      // keep every object fully on screen: clamp its centre by its half-width (in px) plus a margin
      const keepIn = (x, half) => Math.min(Math.max(x, half + 12), W - half - 12);
      const magPx = PW * (narrow ? .06 : .07), chipPx = PW * (narrow ? .14 : .17), bubPx = PW * (narrow ? .085 : .1);
      put(magnet, keepIn(L + PW * (narrow ? .8 : .86), magPx * 1.7), T + PH * (narrow ? .1 : .12), px(magPx));
      magUnit = px(magPx);
      leads.forEach(L => { L.init = false; });   // restart leads from the new magnet position
      if (W > 1100) {                           // desktop: smaller icons, spread around the head with breathing room
        const m = PW * .049; magUnit = px(m);
        put(magnet, keepIn(L + PW * .84, m * 1.9 + 40), T + PH * .1, px(m));
        put(chip, L + PW * .12, T + PH * .24, px(PW * .105));
        put(bubble, keepIn(L + PW * .9, PW * .07 * 1.5), T + PH * .5, px(PW * .07));
        return;
      }
      put(chip, keepIn(narrow ? L + PW * .15 : mid ? L + PW * .1 : L - PW * .12, chipPx * .85), T + PH * (narrow ? .2 : mid ? .36 : .38), px(mid ? PW * .14 : chipPx));
      const stacked = W <= 860 && !narrow;   // tablet: photo sits alone in the middle, badge on its left
      put(bubble, keepIn(narrow ? L + PW * .84 : stacked ? L + PW * 1.2 : mid ? L + PW * .89 : L - PW * .16, bubPx * 1.45), T + PH * (narrow ? .52 : stacked ? .5 : mid ? .5 : .66), px(mid ? PW * .085 : bubPx));
    };
    layout(); addEventListener('resize', layout); setTimeout(layout, 1300);

    let visible = true;
    new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(hero);
    const clock = new THREE.Clock();
    const frame = () => {
      const t = clock.getElapsedTime(), w = .35;
      chip.rotation.set(1.05 + Math.sin(t * .6) * .1, Math.sin(t * .5) * .35, Math.sin(t * .4) * .06);
      const cb = base.get(chip); if (cb) chip.position.y = cb.y + Math.sin(t * 1.1) * .12;
      // magnet: gentle sway, leads accelerate into the poles
      magnet.rotation.z = 1.0 + Math.sin(t * .8) * .06; magnet.rotation.y = .3 + Math.sin(t * .5) * .1;
      const mb = base.get(magnet); if (mb) magnet.position.y = mb.y + Math.sin(t * 1.05) * .1;
      magnet.updateWorldMatrix(true, false);
      magPole.set(0, -1.75, 0); magnet.localToWorld(magPole);
      magDir.set(0, -1, 0).transformDirection(magnet.matrixWorld); magDir.z = 0; magDir.normalize();
      const dt = Math.min(Math.max(t - lastT, 0), .05); lastT = t;
      leads.forEach(L => {
        if (!L.init) { spawnLead(L); L.t = Math.random(); L.init = true; }
        L.t += dt * L.speed;
        if (L.t >= 1) { spawnLead(L); magFlash = 1; }
        const e = L.t * L.t * L.t;                                         // slow start, snaps in at the end
        L.m.position.lerpVectors(L.from, magPole, e).addScaledVector(L.bend, Math.sin(Math.PI * e));
        L.m.scale.setScalar(magUnit * .24 * Math.min(1, L.t * 5) * (1 - e * .8));
        L.m.rotation.z = Math.sin(t * 3 + L.speed * 20) * .15;   // a slight wobble while being pulled
      });
      magFlash *= .92; magRed.emissiveIntensity = .55 + magFlash * .6;
      // chat bubble: bob and sway, dots bounce one after another like someone typing
      const bb = base.get(bubble); if (bb) bubble.position.y = bb.y + Math.sin(t * 1.2 + 1) * .1;
      bubble.rotation.y = .3 + Math.sin(t * .6) * .12; bubble.rotation.z = Math.sin(t * .9) * .03;
      dots.forEach((d, i) => { const k = Math.max(0, Math.sin(t * 5.5 - i * .9)); d.position.y = k * .14; d.position.z = .1 + k * .08; });
      dust.rotation.y = t * .02;
      scene.position.x += (mouse.x * .45 - scene.position.x) * .05;
      scene.position.y += (-mouse.y * .28 - scene.position.y) * .05;
      renderer.render(scene, cam);
    };
    if (reduce) frame();
    else { const loop = () => { requestAnimationFrame(loop); if (visible && !document.hidden && !document.querySelector("dialog[open]")) frame(); }; loop(); }
    requestAnimationFrame(() => {canvas.classList.add('ready');hero.classList.add('has-scene')});
    canvas.addEventListener('webglcontextlost',()=>{hero.classList.remove('has-scene');canvas.classList.remove('ready');visible=false});
  }
}
