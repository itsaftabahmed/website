/* ===== Industries demo: Marketing → AI → Automation, played on a phone ===== */
(function () {
  const root = document.getElementById('demo');
  if (!root) return;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* ---------- people (adult vector portraits) ---------- */
  const P = {
    dental:  {skin:'#e2b192', hair:'#3a281c', hs:'bun',   fem:1, outfit:'coat'},
    medspa:  {skin:'#f0c7a6', hair:'#5a3a22', hs:'long',  fem:1, outfit:'blouse'},
    realty:  {skin:'#7a4a30', hair:'#140e0a', hs:'buzz',  fem:0, outfit:'suit'},
    hvac:    {skin:'#d29a74', hair:'#4a3020', hs:'short', fem:0, outfit:'work'},
    roof:    {skin:'#c58a63', hair:'#2a1c12', hs:'short', fem:0, outfit:'work'},
    floor:   {skin:'#e0b08c', hair:'#6a4a2a', hs:'side',  fem:0, outfit:'work'},
    insure:  {skin:'#a8724f', hair:'#1e1612', hs:'long',  fem:1, outfit:'suit'},
    fitness: {skin:'#8a5a3e', hair:'#120c09', hs:'buzz',  fem:0, outfit:'tee'},
    plumb:   {skin:'#b97f5a', hair:'#1c130d', hs:'short', fem:0, outfit:'work'},
    junk:    {skin:'#8a5a3e', hair:'#120c09', hs:'buzz',  fem:0, outfit:'work'},
    law:     {skin:'#e6bfa0', hair:'#8d8d8d', hs:'side',  fem:0, outfit:'suit2', glasses:1}
  };
  function shade(hex, a) { hex = hex.replace('#', ''); const n = parseInt(hex, 16); const f = v => Math.max(0, Math.min(255, Math.round(v + a * 255))); return '#' + [n >> 16, n >> 8 & 255, n & 255].map(v => f(v).toString(16).padStart(2, '0')).join(''); }
  let gid = 0;
  function av(k) {
    const p = P[k], id = 'av' + (gid++), skinS = shade(p.skin, -.14);
    const top = {coat:'#efefef', work:'#22344c', suit:'#1d2840', suit2:'#2a2a2e', blouse:'#3b2f3a', tee:'#1c1c1c'}[p.outfit];
    let s = '<defs><linearGradient id="f' + id + '" x1="0" x2="1"><stop offset="0" stop-color="' + p.skin + '"/><stop offset="1" stop-color="' + skinS + '"/></linearGradient><linearGradient id="t' + id + '" x1="0" x2="1"><stop offset="0" stop-color="' + top + '"/><stop offset="1" stop-color="' + shade(top, -.1) + '"/></linearGradient></defs>';
    const FS = 'url(#f' + id + ')', TS = 'url(#t' + id + ')', h = p.hair;
    if (p.hs === 'bun') s += '<ellipse cx="100" cy="40" rx="20" ry="17" fill="' + h + '"/>';
    if (p.hs === 'long') s += '<path d="M54 92 C46 140 52 186 62 200 L138 200 C148 186 154 140 146 92 Z" fill="' + h + '"/>';
    s += '<path d="M18 250 C22 206 56 186 100 186 C144 186 178 206 182 250 Z" fill="' + TS + '"/>';
    if (p.outfit === 'coat') s += '<path d="M82 188 L100 232 L118 188 Q100 194 82 188Z" fill="#76b8be"/><path d="M76 190 L96 250 M124 190 L104 250" stroke="rgba(0,0,0,.18)" stroke-width="2.5"/>';
    if (p.outfit === 'work') s += '<path d="M78 186 L100 214 L122 186 L132 196 L100 222 L68 196Z" fill="#2c4462"/><rect x="128" y="214" width="26" height="12" rx="3" fill="#E01119"/>';
    if (p.outfit === 'suit' || p.outfit === 'suit2') s += '<path d="M84 188 L100 226 L116 188 Q100 194 84 188Z" fill="#f2f2f2"/><path d="M96 196 L104 196 L107 236 L100 246 L93 236Z" fill="' + (p.outfit === 'suit2' ? '#7a1418' : '#E01119') + '"/><path d="M84 188 L96 250 M116 188 L104 250" stroke="rgba(255,255,255,.12)" stroke-width="2"/>';
    if (p.outfit === 'blouse') s += '<path d="M80 188 Q100 214 120 188" stroke="#5a4a58" stroke-width="3" fill="none"/><circle cx="100" cy="206" r="3" fill="#d9b26a"/>';
    if (p.outfit === 'tee') s += '<path d="M84 188 Q100 200 116 188" stroke="#333" stroke-width="4" fill="none"/><rect x="126" y="214" width="22" height="8" rx="2" fill="#E01119"/>';
    s += '<path d="M86 140 L86 186 Q100 196 114 186 L114 140Z" fill="' + FS + '"/><path d="M86 160 Q100 172 114 160 L114 150 Q100 162 86 150Z" fill="rgba(0,0,0,.18)"/>';
    s += '<ellipse cx="54" cy="98" rx="7" ry="13" fill="' + FS + '"/><ellipse cx="146" cy="98" rx="7" ry="13" fill="' + FS + '"/>';
    s += '<path d="M100 36 C132 36 148 58 148 88 C148 114 142 132 132 144 C122 156 112 162 100 162 C88 162 78 156 68 144 C58 132 52 114 52 88 C52 58 68 36 100 36 Z" fill="' + FS + '"/>';
    s += '<path d="M132 70 C146 90 146 120 130 144 C122 154 112 160 104 161 C122 140 134 110 132 70Z" fill="rgba(0,0,0,.10)"/>';
    if (p.hs === 'bun') s += '<path d="M52 90 C50 52 72 32 100 32 C128 32 150 52 148 90 C142 70 128 58 100 56 C76 58 60 68 52 90Z" fill="' + h + '"/>';
    if (p.hs === 'long') s += '<path d="M50 100 C46 54 70 30 100 30 C130 30 154 54 150 100 C146 76 134 60 112 56 C96 64 76 70 62 72 C56 80 52 90 50 100Z" fill="' + h + '"/>';
    if (p.hs === 'short') s += '<path d="M52 84 C50 50 72 30 102 30 C132 30 150 50 148 82 C144 66 136 58 120 56 C110 62 84 62 70 60 C60 64 54 72 52 84Z" fill="' + h + '"/>';
    if (p.hs === 'buzz') s += '<path d="M54 80 C54 50 74 34 100 34 C126 34 146 50 146 80 C140 62 124 54 100 54 C76 54 60 62 54 80Z" fill="' + h + '"/>';
    if (p.hs === 'side') s += '<path d="M52 86 C48 50 70 30 100 30 C132 30 152 50 148 84 C146 64 134 56 116 54 C96 52 78 56 66 64 C58 70 54 78 52 86Z" fill="' + h + '"/><path d="M66 64 C80 46 104 42 120 46" stroke="' + shade(h, .12) + '" stroke-width="2" fill="none"/>';
    const brow = p.hair === '#8d8d8d' ? '#666666' : p.hair;
    s += '<path d="M70 82 Q80 76 90 80 M110 80 Q120 76 130 82" stroke="' + brow + '" stroke-width="3.2" fill="none" stroke-linecap="round"/>';
    s += '<path d="M72 96 Q80 90 89 96 Q80 100 72 96Z M111 96 Q120 90 128 96 Q120 100 111 96Z" fill="#fff" stroke="#2a1a12" stroke-width="1.2"/><circle cx="81" cy="95.5" r="3.4" fill="#2a1a12"/><circle cx="119.5" cy="95.5" r="3.4" fill="#2a1a12"/>';
    if (p.fem) s += '<path d="M72 93 Q80 88 89 93 M111 93 Q120 88 128 93" stroke="#2a1a12" stroke-width="1.6" fill="none"/>';
    s += '<path d="M100 100 Q97 114 94 119 Q100 122 106 119" stroke="' + shade(p.skin, -.25) + '" stroke-width="2" fill="none" stroke-linecap="round"/>';
    s += '<path class="mouth" d="M88 134 Q100 141 112 134" stroke="' + shade(p.skin, -.2) + '" stroke-width="2.8" fill="none" stroke-linecap="round"/>';
    if (p.fem) s += '<path d="M89 134 Q100 130 111 134 Q100 140 89 134Z" fill="' + shade(p.skin, -.22) + '"/>';
    if (p.glasses) s += '<g fill="none" stroke="#222" stroke-width="2.6"><rect x="66" y="86" width="28" height="20" rx="7"/><rect x="106" y="86" width="28" height="20" rx="7"/><path d="M94 94 h12"/></g>';
    return s;
  }

  /* ---------- workplace scenes (poster style, black + red) ---------- */
  const W = '#0d0d0f', M = '#1c1c20', L = '#2a2a2f';
  function windowSky(x, y, w, h, extra) {
    const id = 'sky' + (gid++);
    return '<defs><linearGradient id="' + id + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a0507"/><stop offset=".6" stop-color="#7a1014"/><stop offset="1" stop-color="#d0371c"/></linearGradient></defs>' +
      '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="4" fill="url(#' + id + ')"/>' + (extra || '') +
      '<rect x="' + (x + w / 2 - 4) + '" y="' + y + '" width="8" height="' + h + '" fill="' + W + '"/><rect x="' + x + '" y="' + (y + h * .55) + '" width="' + w + '" height="8" fill="' + W + '"/>';
  }
  const floorBand = '<rect x="0" y="372" width="400" height="48" fill="#08080a"/><rect x="0" y="372" width="400" height="2" fill="#2a1012"/>';
  const SC = {
    dental: () => windowSky(230, 40, 140, 170, '<circle cx="330" cy="180" r="22" fill="#ff8a3d" opacity=".8"/>') +
      '<path d="M40 30 h90 v10 h-90z" fill="' + L + '"/><path d="M85 40 v40" stroke="' + L + '" stroke-width="6"/><ellipse cx="85" cy="92" rx="34" ry="14" fill="' + M + '"/><ellipse cx="85" cy="96" rx="22" ry="6" fill="#E01119" opacity=".55"/>' +
      '<path d="M20 330 h110 l26 -46 h-40 l-22 -70 q-6 -16 -24 -16 h-26 q-14 0 -14 14 v118z" fill="' + M + '"/><rect x="60" y="330" width="16" height="44" fill="' + L + '"/><rect x="30" y="368" width="80" height="6" fill="' + L + '"/>' +
      '<rect x="300" y="250" width="80" height="122" rx="6" fill="' + M + '"/><rect x="300" y="290" width="80" height="3" fill="' + W + '"/><rect x="300" y="330" width="80" height="3" fill="' + W + '"/>',
    medspa: () => '<circle cx="300" cy="150" r="84" fill="none" stroke="#E01119" stroke-width="5" opacity=".7"/><circle cx="300" cy="150" r="74" fill="' + M + '"/><circle cx="300" cy="150" r="74" fill="url(#mg' + gid + ')"/>' +
      '<defs><radialGradient id="mg' + gid + '" cx="35%" cy="30%"><stop offset="0" stop-color="rgba(255,255,255,.12)"/><stop offset="1" stop-color="rgba(255,255,255,0)"/></radialGradient></defs>' +
      '<rect x="20" y="110" width="130" height="8" fill="' + L + '"/><rect x="28" y="80" width="14" height="30" rx="4" fill="#3a2a2e"/><rect x="48" y="88" width="12" height="22" rx="4" fill="#E01119" opacity=".8"/><rect x="66" y="76" width="16" height="34" rx="5" fill="#3a3a40"/>' +
      '<rect x="20" y="190" width="130" height="8" fill="' + L + '"/><rect x="34" y="162" width="18" height="28" rx="5" fill="#3a3a40"/><rect x="60" y="170" width="12" height="20" rx="4" fill="#5a2a2e"/>' +
      '<path d="M330 372 q-10 -60 0 -110 q14 40 0 110z M350 372 q14 -70 40 -96 q-6 52 -40 96z M318 372 q-26 -40 -46 -60 q30 10 46 60z" fill="#1d2a22"/><rect x="314" y="350" width="40" height="22" rx="4" fill="' + L + '"/>',
    realty: () => windowSky(190, 40, 190, 190, '<path d="M190 200 l30 -26 l30 26 v30 h-60z M262 205 l26 -22 l26 22 v25 h-52z M320 198 l30 -26 l30 26 v32 h-60z" fill="#1a0a0b"/>') +
      '<rect x="30" y="70" width="110" height="140" rx="4" fill="' + M + '"/><rect x="42" y="84" width="86" height="54" fill="#E01119" opacity=".85"/><text x="85" y="120" font-size="22" font-weight="900" fill="#fff" text-anchor="middle" font-family="Arial,sans-serif">SOLD</text><rect x="42" y="150" width="60" height="6" fill="' + L + '"/><rect x="42" y="164" width="80" height="6" fill="' + L + '"/>' +
      '<rect x="40" y="300" width="160" height="72" rx="6" fill="' + M + '"/><rect x="50" y="286" width="40" height="14" rx="3" fill="' + L + '"/>',
    hvac: () => windowSky(210, 40, 160, 200, '<circle cx="320" cy="200" r="26" fill="#ff8a3d" opacity=".8"/><path d="M210 200 l30 -20 l25 14 l30 -26 l35 22 l40 -18 V240 H210Z" fill="#1a0a0b"/>') +
      '<rect x="20" y="70" width="120" height="10" fill="' + M + '"/><rect x="20" y="140" width="120" height="10" fill="' + M + '"/><rect x="30" y="40" width="22" height="30" fill="' + L + '"/><rect x="58" y="50" width="30" height="20" fill="#E01119" opacity=".8"/><rect x="96" y="112" width="30" height="28" fill="' + L + '"/>' +
      '<rect x="30" y="250" width="110" height="122" rx="8" fill="#1f2226"/><circle cx="85" cy="312" r="38" fill="#141619"/><circle cx="85" cy="312" r="24" fill="#2b2f34"/><path d="M85 288v48M61 312h48" stroke="#141619" stroke-width="4"/>',
    roof: () => '<defs><linearGradient id="rs' + gid + '" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0405"/><stop offset=".55" stop-color="#6a0e12"/><stop offset="1" stop-color="#c2301a"/></linearGradient></defs><rect width="400" height="300" fill="url(#rs' + gid + ')"/><circle cx="310" cy="250" r="40" fill="#ff7a3a" opacity=".55"/>' +
      '<path d="M0 260 l70 -60 l70 60 v40 h-140z M150 270 l60 -50 l60 50 v30 h-120z M280 255 l70 -60 l70 60 v45 h-140z" fill="#140708"/><path d="M-10 262 l80 -68 l80 68" stroke="#E01119" stroke-width="4" fill="none" opacity=".8"/>' +
      '<rect x="0" y="300" width="400" height="72" fill="#0b0b0d"/><path d="M40 372 L80 150 M80 372 L120 150" stroke="' + L + '" stroke-width="7"/><path d="M48 330 h38 M56 290 h38 M64 250 h38 M72 210 h38 M78 175 h38" stroke="' + L + '" stroke-width="6"/>',
    floor: () => windowSky(230, 40, 140, 160) + '<path d="M0 372 L400 372 L400 300 L0 300Z" fill="#1a1412"/>' +
      [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => '<path d="M' + (i * 50 - 40) + ' 372 L' + (i * 30 + 60) + ' 300" stroke="#2a201b" stroke-width="2"/>').join('') +
      '<path d="M0 330 H400 M0 350 H400" stroke="#2a201b" stroke-width="1.5"/><rect x="30" y="230" width="150" height="16" rx="3" fill="#6b4a2b"/><rect x="40" y="214" width="140" height="16" rx="3" fill="#8a6038"/><rect x="34" y="198" width="146" height="16" rx="3" fill="#7a5532"/><rect x="40" y="246" width="12" height="54" fill="' + L + '"/><rect x="158" y="246" width="12" height="54" fill="' + L + '"/>' +
      '<rect x="40" y="60" width="120" height="90" rx="4" fill="' + M + '"/><rect x="52" y="72" width="44" height="66" fill="#8a6038"/><rect x="104" y="72" width="44" height="66" fill="#c9a77a" opacity=".6"/>',
    insure: () => windowSky(200, 40, 180, 200, '<path d="M200 240 v-60 h20 v-30 h18 v50 h22 v-70 h24 v80 h20 v-40 h26 v40 h22 v-20 h28 v50z" fill="#1a0a0b"/>') +
      '<rect x="30" y="220" width="100" height="152" rx="6" fill="' + M + '"/><rect x="30" y="268" width="100" height="3" fill="' + W + '"/><rect x="30" y="318" width="100" height="3" fill="' + W + '"/><rect x="70" y="240" width="20" height="5" rx="2" fill="' + L + '"/><rect x="70" y="290" width="20" height="5" rx="2" fill="' + L + '"/>' +
      '<path d="M50 80 l40 0 l-14 40 h-12z" fill="' + L + '"/><rect x="66" y="120" width="8" height="70" fill="' + L + '"/><ellipse cx="70" cy="122" rx="30" ry="10" fill="#E01119" opacity=".35"/><path d="M296 300 l40 14 v30 c0 16 -18 26 -40 30 c-22 -4 -40 -14 -40 -30 v-30z" fill="' + M + '" stroke="#E01119" stroke-width="3" opacity=".9"/>',
    fitness: () => '<rect x="220" y="40" width="160" height="220" rx="6" fill="#141418" stroke="' + L + '" stroke-width="4"/><path d="M240 60 l40 0 l-40 60z" fill="rgba(255,255,255,.04)"/>' +
      '<rect x="20" y="300" width="180" height="10" fill="' + L + '"/><rect x="30" y="310" width="8" height="62" fill="' + L + '"/><rect x="182" y="310" width="8" height="62" fill="' + L + '"/>' +
      [0, 1, 2, 3].map(i => '<rect x="' + (36 + i * 40) + '" y="280" width="10" height="20" rx="3" fill="#333"/><rect x="' + (56 + i * 40) + '" y="280" width="10" height="20" rx="3" fill="#333"/><rect x="' + (40 + i * 40) + '" y="286" width="22" height="6" fill="#555"/>').join('') +
      '<circle cx="300" cy="340" r="28" fill="#1f1f24"/><path d="M286 316 q14 -22 28 0" stroke="#1f1f24" stroke-width="8" fill="none"/><rect x="20" y="60" width="150" height="56" rx="6" fill="#E01119" opacity=".85"/><text x="95" y="96" font-size="22" font-weight="900" fill="#fff" text-anchor="middle" font-family="Arial,sans-serif">TRAIN</text>',
    law: () => windowSky(250, 50, 120, 170) +
      [0, 1, 2].map(r => '<rect x="20" y="' + (60 + r * 80) + '" width="190" height="8" fill="' + L + '"/>' + [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => '<rect x="' + (26 + i * 20) + '" y="' + (12 + r * 80) + '" width="14" height="' + (44 + (i % 3) * 4) + '" y2="0" fill="' + ['#2a1416', '#1e1e24', '#3a1a1c', '#24242a'][(i + r) % 4] + '" transform="translate(0 ' + (4 - (i % 3) * 4) + ')"/>').join('')).join('') +
      '<rect x="230" y="300" width="160" height="72" rx="6" fill="' + M + '"/><path d="M300 240 v56 M270 252 h60 M276 252 l-12 26 h24z M324 252 l-12 26 h24z" stroke="#E01119" stroke-width="3" fill="none" opacity=".85"/>'
  };
  function scene(k) {
    return '<rect width="400" height="420" fill="' + W + '"/>' + (SC[k]||SC[{plumb:'hvac',junk:'roof'}[k]])() + floorBand +
      '<rect width="400" height="420" fill="url(#vg)"/><defs><radialGradient id="vg" cx="50%" cy="55%" r="70%"><stop offset=".55" stop-color="rgba(0,0,0,0)"/><stop offset="1" stop-color="rgba(0,0,0,.6)"/></radialGradient></defs>';
  }

  /* ---------- posable owner figure (blinks, looks at phone, smiles) ---------- */
  let fid=0;
function fig(k,pose){
 const p=P[k],id='fg'+(fid++),sk=p.skin,skS=shade(sk,-.14),h=p.hair;
 const top={coat:'#efefef',work:'#22344c',suit:'#1d2840',suit2:'#2a2a2e',blouse:'#3b2f3a',tee:'#1c1c1c'}[p.outfit],topS=shade(top,-.12);
 let s=`<defs><linearGradient id="f${id}" x1="0" x2="1"><stop offset="0" stop-color="${sk}"/><stop offset="1" stop-color="${skS}"/></linearGradient><linearGradient id="t${id}" x1="0" x2="1"><stop offset="0" stop-color="${top}"/><stop offset="1" stop-color="${topS}"/></linearGradient></defs>`;
 const FS=`url(#f${id})`,TS=`url(#t${id})`;
 // torso
 s+=`<path d="M20 300 C24 236 60 206 110 204 C160 206 196 236 200 300Z" fill="${TS}"/>`;
 if(p.outfit==='coat')s+=`<path d="M92 206 L110 252 L128 206 Q110 212 92 206Z" fill="#76b8be"/><path d="M86 208 L104 300 M134 208 L116 300" stroke="rgba(0,0,0,.18)" stroke-width="2.5"/>`;
 if(p.outfit==='work')s+=`<path d="M88 204 L110 232 L132 204 L142 214 L110 240 L78 214Z" fill="#2c4462"/><rect x="138" y="236" width="26" height="12" rx="3" fill="#E01119"/>`;
 if(p.outfit==='blouse')s+=`<path d="M90 206 Q110 232 130 206" stroke="#5a4a58" stroke-width="3" fill="none"/><circle cx="110" cy="224" r="3" fill="#d9b26a"/>`;
 // neck
 s+=`<path d="M96 160 L96 206 Q110 216 124 206 L124 160Z" fill="${FS}"/><path d="M96 180 Q110 192 124 180 L124 170 Q110 182 96 170Z" fill="rgba(0,0,0,.18)"/>`;
 // head group
 s+=`<g class="hd" transform="rotate(${pose.head||0} 110 170)">`;
 if(p.hs==='bun')s+=`<ellipse cx="110" cy="54" rx="20" ry="17" fill="${h}"/>`;
 if(p.hs==='long')s+=`<path d="M64 106 C56 154 62 196 72 210 L148 210 C158 196 164 154 156 106Z" fill="${h}"/>`;
 s+=`<ellipse cx="64" cy="112" rx="7" ry="13" fill="${FS}"/><ellipse cx="156" cy="112" rx="7" ry="13" fill="${FS}"/>`;
 s+=`<path d="M110 50 C142 50 158 72 158 102 C158 128 152 146 142 158 C132 170 122 176 110 176 C98 176 88 170 78 158 C68 146 62 128 62 102 C62 72 78 50 110 50Z" fill="${FS}"/>`;
 s+=`<path d="M142 84 C156 104 156 134 140 158 C132 168 122 174 114 175 C132 154 144 124 142 84Z" fill="rgba(0,0,0,.10)"/>`;
 if(p.hs==='bun')s+=`<path d="M62 104 C60 66 82 46 110 46 C138 46 160 66 158 104 C152 84 138 72 110 70 C86 72 70 82 62 104Z" fill="${h}"/>`;
 if(p.hs==='long')s+=`<path d="M60 114 C56 68 80 44 110 44 C140 44 164 68 160 114 C156 90 144 74 122 70 C106 78 86 84 72 86 C66 94 62 104 60 114Z" fill="${h}"/>`;
 if(p.hs==='short')s+=`<path d="M62 98 C60 64 82 44 112 44 C142 44 160 64 158 96 C154 80 146 72 130 70 C120 76 94 76 80 74 C70 78 64 86 62 98Z" fill="${h}"/>`;
 const by=pose.brow?-5:0, br=p.hair==='#8d8d8d'?'#666':h;
 s+=`<path d="M80 ${96+by} Q90 ${90+by} 100 ${94+by} M120 ${94+by} Q130 ${90+by} 140 ${96+by}" stroke="${br}" stroke-width="3.2" fill="none" stroke-linecap="round"/>`;
 if(pose.eyes==='closed') s+=`<path d="M82 111 Q90 115 99 111 M121 111 Q130 115 138 111" stroke="#2a1a12" stroke-width="2.6" fill="none" stroke-linecap="round"/>`;
 else { const dy=pose.eyes==='down'?3:0; s+=`<g class="eyes"><path d="M82 110 Q90 104 99 110 Q90 114 82 110Z M121 110 Q130 104 138 110 Q130 114 121 110Z" fill="#fff" stroke="#2a1a12" stroke-width="1.2"/><circle cx="${91+(pose.eyes==='down'?2:0)}" cy="${109.5+dy*.6}" r="3.4" fill="#2a1a12"/><circle cx="${129.5+(pose.eyes==='down'?2:0)}" cy="${109.5+dy*.6}" r="3.4" fill="#2a1a12"/></g>`;
   if(pose.eyes==='down') s+=`<path d="M81 108 Q90 105 100 108 M120 108 Q130 105 139 108" stroke="${skS}" stroke-width="3" fill="none"/>`; }
 s+=`<path d="M110 114 Q107 128 104 133 Q110 136 116 133" stroke="${shade(sk,-.25)}" stroke-width="2" fill="none" stroke-linecap="round"/>`;
 if(pose.mouth==='open') s+=`<path d="M96 146 Q110 162 124 146 Z" fill="#5a1e18"/><path d="M98 147 h24 l-2 4 h-20z" fill="#fff"/>`;
 else if(pose.mouth==='smile') s+=`<path d="M95 147 Q110 158 125 147" stroke="${shade(sk,-.28)}" stroke-width="3" fill="none" stroke-linecap="round"/>`;
 else s+=`<path d="M100 150 Q110 152 120 150" stroke="${shade(sk,-.25)}" stroke-width="2.8" fill="none" stroke-linecap="round"/>`;
 s+=`</g>`;
 // phone arm
 if(pose.phone==='hold'||pose.phone==='look'){
  const up=pose.phone==='look';
  const px=up?126:134, py=up?176:214, rot=up?-14:-6;
  s+=`<path d="M196 300 C200 270 192 ${up?236:256} ${px+30} ${py+60} L${px+12} ${py+66} C${px+40} ${py+90} 170 290 168 300Z" fill="${TS}"/>`;
  s+=`<g transform="rotate(${rot} ${px+20} ${py+40})"><rect x="${px}" y="${py}" width="40" height="76" rx="7" fill="#111" stroke="#3a3a3a" stroke-width="2"/><rect class="scr" x="${px+3}" y="${py+4}" width="34" height="68" rx="5" fill="${pose.glow?'#ff3b42':'#2a0a0c'}"/></g>`;
  s+=`<ellipse cx="${px+22}" cy="${py+66}" rx="15" ry="12" fill="${FS}"/>`;
  if(pose.glow) s+=`<ellipse cx="${px+20}" cy="${py+30}" rx="46" ry="40" fill="rgba(255,60,60,.25)" filter="url(#gb)"/><defs><filter id="gb"><feGaussianBlur stdDeviation="10"/></filter></defs>`;
 }
 if(pose.thumb){ s+=`<path d="M24 300 C20 270 28 246 56 236 L66 244 C48 256 46 280 52 300Z" fill="${TS}"/><rect x="46" y="222" width="30" height="26" rx="9" fill="${FS}"/><path d="M52 230h22M52 236h22M52 242h20" stroke="${skS}" stroke-width="1.6" stroke-linecap="round"/><rect x="44" y="200" width="11" height="28" rx="5.5" fill="${FS}" transform="rotate(-12 49 226)"/>`; }
 return s;}


  const D = {
    dental:  {name:'Dental', biz:'Bright Smile Dental', owner:'Dr. Lena', role:'runs a dental practice', call:0,
      t:['9:15 am','1:30 pm']},
    medspa:  {name:'Med spa', biz:'Glow Aesthetics', owner:'Sofia', role:'runs an aesthetics clinic', call:0,
      t:['Thu 6 pm','Sat 11 am'], pick:1},
    realty:  {name:'Real estate', biz:'Oak Realty', owner:'Jordan', role:'is a real estate agent', call:0,
      t:['Sat 11 am','Sun 2 pm']},
    hvac:    {name:'HVAC', biz:'Rapid Air HVAC', owner:'Mike', role:'runs an HVAC company', call:1,
      t:['8:00 am','11:30 am']},
    roof:    {name:'Roofing', biz:'Summit Roofing', owner:'Tony', role:'runs a roofing company', call:1,
      t:['7:30 am','12:00 pm']},
    floor:   {name:'Flooring', biz:'Heritage Flooring', owner:'Ben', role:'runs a flooring company', call:0,
      t:['Wed 4 pm','Fri 10 am'], pick:1},
    insure:  {name:'Insurance', biz:'Shield Insurance', owner:'Rachel', role:'runs an insurance agency', call:0,
      t:['Today 4 pm','Tomorrow 10 am'], pick:1},
    fitness: {name:'Fitness', biz:'Forge Fitness', owner:'Marcus', role:'owns a fitness studio', call:0,
      t:['Today 6 pm','Sat 9 am'], pick:1},
    plumb:   {name:'Plumbing', biz:'Blue Pipe Plumbing', owner:'Sam', role:'runs a plumbing company', call:1,
      t:['8:30 am','1:00 pm']},
    junk:    {name:'Junk removal', biz:'Clear Haul Junk Removal', owner:'Dre', role:'runs a junk removal company', call:0,
      t:['Today 3 pm','Tomorrow 9 am'], pick:1},
    law:     {name:'Law firms', biz:'Carter Law', owner:'David', role:'runs a law firm', call:1,
      t:['Tomorrow 9 am','Tomorrow 2 pm']}
  };


  // Search results, social ads and confirmation icons.
  const AUI = {"cal": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"5\" width=\"18\" height=\"16\" rx=\"3\"/><path d=\"M3 10h18M8 3v4M16 3v4M9 15l2 2 4-4\"/></svg>", "user": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"8\" r=\"4\"/><path d=\"M4 21c0-4 4-6 8-6s8 2 8 6\"/></svg>", "shield": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z\"/><path d=\"M9 12l2 2 4-4\"/></svg>", "bell": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M6 16V11a6 6 0 0 1 12 0v5l2 2H4z\"/><path d=\"M10 21h4\"/></svg>", "star": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 3l2.7 5.6 6.1.8-4.5 4.2 1.2 6L12 16.7 6.5 19.6l1.2-6L3.2 9.4l6.1-.8z\"/></svg>", "chat": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 5h16v11H9l-5 4z\"/></svg>", "card": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"3\" y=\"5\" width=\"18\" height=\"14\" rx=\"3\"/><path d=\"M3 10h18M7 15h4\"/></svg>", "doc": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M7 3h7l5 5v13H7z\"/><path d=\"M14 3v5h5M10 13h6M10 17h6\"/></svg>", "list": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><rect x=\"5\" y=\"4\" width=\"14\" height=\"17\" rx=\"2\"/><path d=\"M9 4V3h6v1M9 10h6M9 14h6M9 18h3\"/></svg>", "loop": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M4 12a8 8 0 0 1 14-5l2 2M20 12a8 8 0 0 1-14 5l-2-2\"/><path d=\"M20 4v5h-5M4 20v-5h5\"/></svg>", "gym": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M3 9v6M6 6v12M18 6v12M21 9v6M6 12h12\"/></svg>", "layers": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M12 3l9 5-9 5-9-5z\"/><path d=\"M3 13l9 5 9-5\"/></svg>", "phone": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z\"/></svg>", "search": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"11\" cy=\"11\" r=\"7\"/><path d=\"M20 20l-4-4\"/></svg>", "clock": "<svg viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><circle cx=\"12\" cy=\"12\" r=\"8\"/><path d=\"M12 8v4l3 2\"/></svg>"};   // small line icons for the phone screens
  const X = {
    dental:  {src:'google', q:'emergency dentist near me', ah:'Bright Smile Dental · Same-day emergency visits', at:'Chipped or broken tooth? Evening slots. Most insurance accepted.', via:'Chat from Google · 9:40 pm'},
    medspa:  {src:'meta', ah:'First HydraFacial? Glow for the weekend', at:'New clients: book your first visit this week.', cta:'Book now', via:'Instagram DM · 8:05 pm'},
    realty:  {src:'meta', ah:'Just listed: 18 Maple Ave · 3 bed, 2 bath', at:'Open this weekend. Tap to see photos and book a showing.', cta:'Learn more', via:'Lead form from Facebook · 5:20 pm'},
    hvac:    {src:'google', q:'ac repair near me', ah:'Rapid Air HVAC · Same-day AC repair', at:'Local techs. Evening and weekend slots.', via:'Call from Google · 7:02 pm'},
    roof:    {src:'google', q:'roof leak repair near me', ah:'Summit Roofing · Storm damage? Fast inspections', at:'Leak after the storm? Inspections within 24 hours.', via:'Call from Google · 6:18 pm'},
    floor:   {src:'google', q:'hardwood floor installation near me', ah:'Heritage Flooring · In-home estimates', at:'Hardwood, LVP and tile. Samples brought to you.', via:'Google quote request · 4:47 pm'},
    insure:  {src:'google', q:'home and auto insurance quote', ah:'Shield Insurance · Compare home + auto', at:'One call, several carriers. Local agent.', via:'Google quote request · 12:10 pm'},
    fitness: {src:'meta', ah:'Free trial week at Forge Fitness', at:'Coached small-group strength classes. Beginners welcome.', cta:'Sign up', via:'Trial sign-up from Instagram · 7:30 am'},
    plumb:   {src:'google', q:'plumber near me', ah:'Blue Pipe Plumbing · Leaks and clogs', at:'Local plumbers. Evening and weekend slots.', via:'Call from Google · 6:41 pm'},
    junk:    {src:'google', q:'junk removal near me', ah:'Clear Haul · Same-day junk removal', at:'Send a photo, get a price. We do the lifting.', via:'Photo quote from Google · 1:15 pm'},
    law:     {src:'google', q:'car accident lawyer near me', ah:'Carter Law · Injured in a crash?', at:'Talk to an attorney. Evening calls answered.', via:'Call from Google · 8:52 pm'}
  };

  // The demo runs locally. Selecting a time only changes the illustrated calendar.
  const scenarios = {
    hvac: ['Hi, I missed you. Do you have any openings for AC repair?', 'Yes. Is this for a home or a business?', ['My home','My business'], 'We have two openings tomorrow. Which works for you?', 'AC repair'],
    dental: ['Are you accepting new patients?', 'Yes! Which visit can I help you schedule?', ['Checkup','Cleaning'], 'We have two openings on Wednesday. Which would you like?', 'Dental visit'],
    floor: ['Can you quote for 900 sq ft of flooring?', 'Absolutely. Which samples should Ben bring to your home?', ['Light oak','Walnut'], 'Great, he’ll bring those along. When would you like an estimate?', 'Flooring estimate'],
    medspa: ['Can I book my first HydraFacial?', 'Of course. Is this for you or a friend?', ['For me','For a friend'], 'The visit takes about 45 minutes. Which time suits you?', 'HydraFacial'],
    realty: ['Is 18 Maple Ave available for a showing?', 'Yes. Would you prefer a virtual tour or a visit?', ['Virtual tour','In person'], 'Jordan has these openings this weekend. Pick a time.', 'Property tour'],
    roof: ['Can I schedule a roof inspection?', 'Sure. Which kind of property would you like us to inspect?', ['House','Townhouse'], 'We have two Thursday appointments. Which one works best?', 'Roof inspection'],
    insure: ['Could I schedule a call for an insurance quote?', 'Sure. What would you like to discuss with Rachel?', ['Home','Auto'], 'Rachel can talk at either of these times. Which suits you?', 'Quote review'],
    fitness: ['I just signed up for a trial. What happens next?', 'Let’s set up your first class. Have you tried strength training before?', ['First timer','Yes, I have'], 'Great. Choose a time to meet your coach.', 'Intro session'],
    plumb: ['My kitchen sink is backing up. Can someone come out?', 'Yes. Is water still running or is it shut off?', ['Shut off','Still running'], 'Thanks, Sam has two openings tomorrow. Which works for you?', 'Drain visit'],
    junk: ['Can you take an old couch and some boxes?', 'Sure. Where should the crew pick them up?', ['Garage','Inside the house'], 'Got it. Pick a pickup time and Dre will confirm the price from your photo.', 'Junk pickup'],
    law: ['I’d like to schedule a call with an attorney.', 'Certainly. Would you prefer a phone call or a video call?', ['Phone','Video'], 'David has these openings tomorrow. Which works for you?', 'Consultation']
  };
  Object.assign(X.dental,{q:'dental checkup near me',ah:'Bright Smile Dental · New patients welcome',at:'Checkups and cleanings. Schedule an appointment online.'});
  const query = selector => root.querySelector(selector);
  const tabs = [...root.querySelectorAll('.itab')], steps = [...root.querySelectorAll('.mst')];
  const scr=query('.mph__scr'), phone=query('.mph'), owner=query('.mown'), caption=query('[data-f=mstat]');
  const action=query('#tryDemo'), replay=query('#demoReplay'), info=query('#exampleText');
  let id='hvac', timers=[], person='', picked='', mode='auto', visible=false, started=false, paused=false;
  const pause=document.createElement('button');
  pause.type='button'; pause.className='text-control';pause.textContent='Pause';pause.hidden=reduce;
  replay.before(pause);
  function later(fn,ms) {
    const job={fn,ms};
    timers.push(job);
    if(!paused) arm(job);
  }
  function arm(job) {
    job.start=performance.now();
    job.token=setTimeout(()=>{
      timers=timers.filter(x=>x!==job);
      job.fn();
    },job.ms);
  }
  function hold(on){
    if(paused===on)return;
    paused=on;
    root.classList.toggle('hold',on);
    if(on)timers.forEach(job=>{clearTimeout(job.token);job.ms=Math.max(0,job.ms-(performance.now()-job.start))});
    else timers.forEach(arm);
  }
  function stop(){
    timers.forEach(t=>clearTimeout(t.token));timers=[];
    hold(false);userPaused=false;pause.textContent='Pause';phone.classList.remove('ring');
  }
  function stage(n) {
    root.dataset.step=n;root.style.setProperty('--step',n);
    steps.forEach((el,i)=>{
      el.classList.toggle('on',n===i);
      el.classList.toggle('done',i<n);
      el.setAttribute('aria-pressed',String(n===i));
    });
    owner.classList.toggle('ok',n===2);
    const poses=[{eyes:'open',mouth:'n',phone:'hold',head:0},{eyes:'down',mouth:'n',phone:'look',glow:1,head:7,brow:1},{eyes:'closed',mouth:'open',phone:'hold',thumb:1,head:-4}];
    query('.mown__por').innerHTML=fig(id,poses[n]);
    caption.textContent=['Away from the desk','Assistant replying…','Booked ✓'][n];
    query('.mchip--1').lastChild.textContent=X[id].src==='google'?'Found you on Google':'New social inquiry';
  }
  function topbar() {
    return '<div class="mph__top"><svg aria-hidden="true" viewBox="30 20 140 140">'+av(id)+'</svg><div><b>'+D[id].biz+'</b><small>AI assistant · Demo</small></div></div>';
  }
  function search() {
    stage(0);
    const x=X[id],d=D[id];
    if(x.src==='google'){
      scr.innerHTML='<div class="mg"><div class="mg__bar">'+AUI.search+'<span class="mg__q"></span><i class="mg__caret"></i></div><div class="mg__ad"><small class="mg__top">Sponsored · Example</small><b>'+x.ah+'</b><p>'+x.at+'</p><div class="mg__cta"><button type="button" class="mg__call">'+(d.call?AUI.phone+' Call':'Book online')+'</button></div></div><div class="mg__r"><b>Business hours</b><p>Monday to Friday, 8 am to 5 pm</p></div><div class="mg__r"><b>Contact the team</b><p>Ask about availability and next steps.</p></div></div>';
      const field=query('.mg__q');
      if(reduce)field.textContent=x.q;
      else [...x.q].forEach((ch,i)=>later(()=>field.textContent+=ch,100+i*43));
      later(()=>query('.mg').classList.add('ads'),reduce?0:x.q.length*43+290);
    }else{
      scr.innerHTML='<div class="mi"><div class="mi__hd"><svg viewBox="30 20 140 140">'+av(id)+'</svg><div><b>'+d.biz+'</b><small>'+(/Facebook/.test(x.via)?'Facebook':'Instagram')+' · Example</small></div></div><div class="mi__img"><svg viewBox="0 0 400 420" preserveAspectRatio="xMidYMid slice">'+scene(id)+'</svg><span>'+x.ah+'</span></div><button type="button" class="mi__cta">'+x.cta+'</button><p>'+x.at+'</p></div>';
      later(()=>query('.mi').classList.add('ads'),reduce?0:160);
    }
    const call=scr.querySelector('button');
    call.addEventListener('click',()=>open(id,'manual',1));
    if(reduce)return;
    later(()=>{call.classList.add('tap'); if(d.call)phone.classList.add('ring')},2700);
    later(()=>{phone.classList.remove('ring');chat()},3220);
  }
  function add(text,kind) {
    const el=document.createElement('div');
    el.className=kind;
    el.textContent=text;
    query('.mph__body').append(el);return el;
  }
  function message(text,side,delay,done) {
    if(reduce){add(text,'mmsg mmsg--'+side); done();return}
    const dots=add('','mtyp'+(side==='b'?' mtyp--b':''));
    dots.innerHTML='<i></i><i></i><i></i>';
    later(()=>{dots.remove();add(text,'mmsg mmsg--'+side);later(done,mode==='manual'?140:660)},delay);
  }
  function options(labels,cb,autoPick) {
    const group=add('','mchips');
    let cue;
    if(mode==='manual'){
      cue=document.createElement('div');
      cue.className='reply-cue';
      cue.innerHTML='<span><i aria-hidden="true"></i>'+(person?'Choose a time below':'Tap a reply below')+'</span>';
      query('.mph__body').prepend(cue);
      caption.textContent='Waiting for your reply';
    }
    const buttons=labels.map((label,i)=>{
      const b=document.createElement('button');b.type='button';b.textContent=label;
      b.addEventListener('click',()=>choose(i,true));group.append(b);
      return b;
    });
    let locked=false;
    function choose(i,manual){
      if(locked)return;locked=true;
      if(manual){
        stop();mode='manual';pinned=true;document.dispatchEvent(new CustomEvent('sector',{detail:id}));pause.hidden=true;action.textContent='Watch demo';
        info.textContent='Example only. This conversation won’t make a real booking.';
        caption.textContent=person?'Adding to calendar…':'Assistant replying…';
        if(cue)cue.remove();
      }
      buttons.forEach(b=>b.disabled=true);
      buttons[i].classList.add('tap');
      later(()=>{group.remove();cb(i)},reduce?0:220);
    }
    if(mode==='auto' && !reduce)later(()=>choose(autoPick,false),1400);
  }
  function chat() {
    stage(1);
    const [first,reply,choices,request]=scenarios[id];
    scr.innerHTML=topbar()+'<div class="mph__body" aria-live="polite" aria-relevant="additions"></div>';
    add(X[id].via,'msys');
    add(first,'mmsg mmsg--c');
    const firstOptions=()=>options(choices,index=>{
      person=choices[index];
      add(person,'mmsg mmsg--c');
      message(request,'b',650,()=>options(D[id].t,index=>{
        picked=D[id].t[index];
        add(picked+' works for me.','mmsg mmsg--c');
        later(booked,reduce?0:760);
      },D[id].pick||0));
    },0);
    if(mode==='manual'){add(reply,'mmsg mmsg--b');firstOptions()}
    else later(()=>message(reply,'b',630,firstOptions),reduce?0:610);
  }
  function booked(){
    stage(2);
    const d=D[id], s=scenarios[id];
    if(mode==='manual')info.textContent='Example booking only. Try another time or switch industries.';
    const selected=picked||d.t[d.pick||0];
    const rows=[
      ['cal','Booked · '+selected,s[4]],
      ['user',person||s[2][0],'Added to '+d.owner+'’s CRM'],
      ['chat','Confirmation sent','Visit details and time'],
      ['bell','Reminder scheduled','Before the appointment']
    ];
    scr.innerHTML=topbar()+'<div class="mau" aria-live="polite"><div class="mau__h">Example booking</div></div>';
    const box=query('.mau');
    rows.forEach(([symbol,title,text],i)=>later(()=>{
      const el=document.createElement('div');el.className='mau__it'+(i<3?' ok':'');
      el.innerHTML='<i>'+AUI[symbol]+'</i><div><b>'+title+'</b><small>'+text+'</small></div><em>'+(i<3?'✓':AUI.clock)+'</em>';
      box.append(el);
    },reduce?0:150+i*440));
    later(()=>{
      const again=document.createElement('button');
      again.type='button';again.textContent='Try another time';again.className='again';
      again.addEventListener('click',()=>open(id,'manual',1));
      box.append(again);
    },reduce?0:1790);
    if(mode==='auto'&&!reduce&&!pinned)later(()=>open(tabs[(tabs.findIndex(t=>t.dataset.k===id)+1)%tabs.length].dataset.k,'auto',0),5800);
  }
  function open(key,kind,n){
    stop();started=true;mode=kind;id=key;person='';picked='';
    query('#phoneSector').textContent=D[id].name;
    document.dispatchEvent(new CustomEvent('demo-state',{detail:{key,mode}}));
    tabs.forEach(t=>{const yes=t.dataset.k===id;t.classList.toggle('on',yes);t.setAttribute('aria-pressed',String(yes))});
    query('.mown__scene').innerHTML=scene(id);
    query('[data-f=mname]').textContent=D[id].owner+' · '+D[id].biz;
    action.textContent=kind==='manual'?'Watch demo':'Try it yourself';
    pause.hidden=kind==='manual'||reduce;
    info.textContent=kind==='manual'?'Tap a reply on the phone. This example won’t make a real booking.':'Example only. '+D[id].owner+' '+D[id].role+'.';
    [search,chat,booked][n]();
    if(!visible && kind==='auto')hold(true);
  }
  function focusPhone(){
    const rect=phone.getBoundingClientRect();
    if (rect.top<88 || rect.bottom>innerHeight-10) phone.scrollIntoView({block:'center',behavior:reduce?'instant':'smooth'});
  }
  let userPaused=false, pinned=false;
  const chooseSector=(key,scroll=true)=>{
    pinned=true; open(key,mode,mode==='manual'?1:0);
    document.dispatchEvent(new CustomEvent('sector',{detail:key}));
    if(scroll)focusPhone();
  };
  document.addEventListener('pick-sector',ev=>{if(D[ev.detail])chooseSector(ev.detail,false)});
  let touchStart=null;
  phone.addEventListener('touchstart',e=>{if(e.touches.length===1)touchStart=e.touches[0]}, {passive:true});
  phone.addEventListener('touchend',e=>{
   if(!touchStart)return;
   const end=e.changedTouches[0],dx=end.clientX-touchStart.clientX,dy=end.clientY-touchStart.clientY;
   touchStart=null;
   if(Math.abs(dx)>58&&Math.abs(dx)>Math.abs(dy)*1.65){
    const next=(tabs.findIndex(t=>t.dataset.k===id)+(dx<0?1:-1)+tabs.length)%tabs.length;
    chooseSector(tabs[next].dataset.k,false);
   }
  },{passive:true});
  const observer=new MutationObserver(()=>hold(!!document.querySelector('dialog[open]')||document.hidden||!visible||userPaused));
  document.querySelectorAll('dialog').forEach(d=>observer.observe(d,{attributes:true,attributeFilter:['open']}));

  tabs.forEach(t=>t.addEventListener('click',()=>{
    chooseSector(t.dataset.k);
  }));
  steps.forEach((el,i)=>{
    el.tabIndex=0;el.setAttribute('role','button');
    const go=()=>{open(id,'auto',i);focusPhone()};
    el.addEventListener('click',go);
    el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}});
  });
  action.addEventListener('click',()=>{
    if(mode==='manual')open(id,'auto',0);else { pinned=true;open(id,'manual',1);document.dispatchEvent(new CustomEvent('sector',{detail:id})); }
    focusPhone();
  });
  replay.addEventListener('click',()=>{open(id,'auto',0);focusPhone()});
  pause.addEventListener('click',()=>{
    userPaused=!userPaused;hold(userPaused);pause.textContent=paused?'Resume':'Pause';
  });
  const inView=new IntersectionObserver(([entry])=>{
    visible=entry.isIntersecting;
    if(!started&&visible)open(id,'auto',0);
    hold(!visible||userPaused);
  },{rootMargin:'60px 0px'});
  inView.observe(phone);
  document.addEventListener('visibilitychange',()=>hold(document.hidden||!visible||userPaused||!!document.querySelector('dialog[open]')));
})();
