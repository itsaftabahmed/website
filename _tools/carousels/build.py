"""Builds the first carousel set (3 carousels + 2 single images). Run: python3 _tools/carousels/build.py
Then: animate.js <deck.html> <out> for the videos (see the carousel skill)."""
import math, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); random.seed(7)
CALL = "M6.5 5.5L12 11l7-7-1-1-6 6-4.5-4.5H11V3H5v6h1.5V5.5zm17.21 11.17C20.66 13.78 16.54 12 12 12 7.46 12 3.34 13.78.29 16.67c-.18.18-.29.43-.29.71 0 .28.11.53.29.71l2.48 2.48c.18.18.43.29.71.29.27 0 .52-.11.7-.28.79-.74 1.69-1.36 2.66-1.85.33-.16.56-.5.56-.9v-3.1c1.45-.48 3-.73 4.6-.73s3.15.25 4.6.72v3.1c0 .39.23.74.56.9.98.49 1.87 1.12 2.66 1.85.18.18.43.28.7.28.28 0 .53-.11.71-.29l2.48-2.48c.18-.18.29-.43.29-.71 0-.27-.11-.52-.29-.7z"
WM = '<span class="wm"><b>aftab</b><em>ahmed</em><i></i></span>'
ARROW = '<svg class="arrow" width="100" height="44" viewBox="0 0 100 44" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 24C30 20 62 21 94 22M72 5c7 7 14 12 22 17-9 4-16 9-22 17"/></svg>'
SITE = '<span class="fine" style="color:#fff;font-weight:700">iamaftabahmed.com</span>'
DEFS = '<svg width="0" height="0" style="position:absolute"><defs>' + ''.join(f'<filter id="b{i}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="{i*7+2}"/><feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>' for i in range(3)) + '<filter id="gl" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="16"/></filter></defs></svg>'

def foot(last=False): return f'<div class="ft">{WM}{SITE if last else ARROW}</div>'
def svg(body, cls=''): return f'<svg class="art {cls}" viewBox="0 0 1080 1350" fill="none" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
def poly(p): return 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in p) + 'Z'
def hatch(p, ang=62, gap=20):
    """Hand-drawn shading lines inside a polygon."""
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux; o = []
    ds = [x * nx + y * ny for x, y in p]; d = min(ds) + gap * .7
    while d < max(ds):
        hits = []
        for (x1, y1), (x2, y2) in zip(p, p[1:] + p[:1]):
            a1, a2 = x1 * nx + y1 * ny - d, x2 * nx + y2 * ny - d
            if a1 * a2 < 0:
                t = a1 / (a1 - a2); hits.append((x1 + t * (x2 - x1)) * ux + (y1 + t * (y2 - y1)) * uy)
        hits.sort()
        for s, e in zip(hits[::2], hits[1::2]):
            s += random.uniform(4, 14); e -= random.uniform(4, 22)
            if e - s > 10: o.append(f'M{s*ux+d*nx:.0f} {s*uy+d*ny:.0f}L{e*ux+d*nx:.0f} {e*uy+d*ny:.0f}')
        d += gap * random.uniform(.85, 1.15)
    return ''.join(o)
def hand(x, y, t, size=66, rot=0, fill='#fff', anchor='middle', d=None):
    s = f' class="write" style="--d:{d}s"' if d is not None else ''
    return f'<g transform="translate({x} {y}) rotate({rot})"><text{s} text-anchor="{anchor}" font-family="Hand" font-size="{size}" fill="{fill}">{t}</text></g>'
def page(folder, title, slides, extra=''):
    p = os.path.join(HERE, folder); os.makedirs(p, exist_ok=True); k = '../../../.claude/skills/carousel/'
    open(os.path.join(p, 'deck.html'), 'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><link rel="stylesheet" href="{k}brand.css"><link rel="stylesheet" href="{k}style.css"><style>{extra}</style></head><body>{DEFS}\n' + '\n'.join(slides) + '\n</body></html>\n')
def sec(body, cls='', dur=6, still=None): return f'<section class="slide {cls}" data-dur="{dur}"' + (f' data-still="{still}"' if still else '') + f'>{body}</section>'
def boil(body, extra=''): return f'<g class="sk" {extra}>{body}</g>'

# ---------------------------------------------------------------- 1. missed call
icon = lambda inner, bg: f'<svg width="96" height="96" viewBox="0 0 96 96" style="flex:none"><rect width="96" height="96" rx="26" fill="{bg}"/>{inner}</svg>'
icall = icon(f'<path d="{CALL}" fill="#fff" transform="translate(20 18) scale(2.35)"/>', '#3a3a3d')
itext = icon('<path d="M26 28h44a8 8 0 0 1 8 8v22a8 8 0 0 1-8 8H44L30 78V66h-4a8 8 0 0 1-8-8V36a8 8 0 0 1 8-8z" fill="#fff"/><path d="M31 41h34M31 53h22" stroke="#ED1825" stroke-width="6" stroke-linecap="round"/>', '#ED1825')
ban = lambda ic, a, b, cls: f'<div class="ban {cls}">{ic}<div><div style="font-weight:800;font-size:38px;letter-spacing:-.02em">{a}</div><div style="font-size:34px;color:#d9d9d9;font-weight:500;margin-top:4px">{b}</div></div></div>'
css1 = '''.ban{position:absolute;left:0;right:0;top:0;display:flex;gap:28px;align-items:center;text-align:left;background:#161618f5;border:2px solid #4a4a4e;border-radius:44px;padding:32px 36px;box-shadow:0 30px 70px #0009}
@keyframes b1{0%,2%,8%,30%{transform:none;opacity:1}3%,5%,7%{transform:rotate(-1.2deg) translateX(-7px)}4%,6%{transform:rotate(1.2deg) translateX(7px)}34%,94%{transform:scale(.92);opacity:0}98%,100%{transform:none;opacity:1}}
@keyframes b2{0%,30%{transform:translateY(60px) scale(.9);opacity:0}36%{transform:translateY(-6px) scale(1.02);opacity:1}38%,92%{transform:none;opacity:1}96%,100%{transform:scale(.95);opacity:0}}
.b1{animation:b1 5s linear infinite}.b2{animation:b2 5s linear infinite;border-color:#ff5a63;box-shadow:0 0 90px #ed1825}'''
drop = lambda x, y, s=1, a='': f'<g transform="translate({x} {y}) scale({s})"><path {a} d="M0 -30C-14 -8 -20 2 -20 14a20 20 0 0 0 40 0C20 2 14 -8 0 -30z" fill="#fff"/></g>'
css1 += """@keyframes spray{0%{transform:translate(0,0) scale(.4);opacity:0}12%{opacity:1}100%{transform:translate(var(--x),var(--y)) scale(1);opacity:0}}
@keyframes jet{from{stroke-dashoffset:0}to{stroke-dashoffset:-1}}
.jet{stroke-dasharray:.16 .09;animation:jet .5s linear infinite}"""
pipe = [(-30, 610), (1110, 610), (1110, 790), (-30, 790)]
def flange(x): q = [(x, 578), (x + 92, 578), (x + 92, 822), (x, 822)]; return f'<path d="{poly(q)}" fill="#0c0c0d" stroke="#fff" stroke-width="8"/><path d="{hatch([(x+4,690),(x+88,690),(x+88,818),(x+4,818)],62,18)}" stroke="#a5a5a9" stroke-width="4"/>'
jets = [(-250, -205), (-150, -240), (-45, -190), (60, -235), (165, -215), (262, -170)]
A1 = sec(f'''<div class="lo" style="font-size:84px">plumbers, text this after</div><div class="se" style="font-size:172px;margin-top:-10px">a missed call</div>
{svg(f"""{boil(''.join(f'<path class="jet" pathLength="1" d="M540 640Q{540+x*.45:.0f} {640+y*1.05:.0f} {540+x} {640+y}" stroke="#fff" stroke-width="{[8,11,8,11,8,8][k]}"/>' for k,(x,y) in enumerate(jets)))}
{boil(f'<path d="{poly(pipe)}" fill="#0c0c0d" stroke="#fff" stroke-width="8"/><path d="{hatch([(-20,705),(1100,705),(1100,784),(-20,784)],62,24)}" stroke="#8a8a8e" stroke-width="4"/><path d="M60 645H190M860 645H1010M640 645h70" stroke="#77777b" stroke-width="5"/>'+flange(236)+flange(752)+'<path d="M500 610L530 652L512 690L548 722L528 758L560 790L590 744L566 706L598 668L572 636L588 610Z" fill="#fff" stroke="#fff" stroke-width="6"/>')}
{''.join(f'<g transform="translate(540 640)"><g style="--x:{x*1.35:.0f}px;--y:{y*1.02-abs(x)*.05+(90 if k%2 else 30):.0f}px;animation:spray 1s {-(k*.37)%1:.2f}s ease-out infinite">{drop(0,0,.62)}</g></g>' for k,(x,y) in enumerate(jets*2))}
{''.join(f'<g transform="translate({x} 800)"><g style="--x:0px;--y:200px;animation:spray 1s {-d}s ease-in infinite">{drop(0,0,.9)}</g></g>' for x,d in [(536,0),(566,.35),(548,.7)])}
<g class="sk" style="animation-delay:-.2s">{hand(166,505,'help!!',104,-9)}</g><g class="sk" style="animation-delay:-.4s">{hand(905,500,'hello?',96,8)}</g>""")}
<div style="position:absolute;left:90px;right:90px;top:978px;height:200px">{ban(icall,'Missed call','Homeowner, just now','b1')}{ban(itext,'You texted back','Hi, this is Northside Plumbing. Sorry we missed you…','b2')}</div>{foot()}''', 'r c', 5, 2.6)

parts = [('your name', 'Hi, this is Northside Plumbing.'), ('sorry, and why', 'Sorry we missed you, we’re on a job.'), ('one easy question', 'Is it a leak, a clog or something else?'), ('what happens next', 'Reply here and we’ll find you a time.')]
rows = ''.join(f'<div style="position:absolute;left:190px;right:70px;top:{424+i*182}px"><div class="hw write" style="--d:{.5+i*.95}s">{a}</div><div class="b pop" style="--d:{.8+i*.95}s;font-weight:700;font-size:43px;margin-top:4px;white-space:nowrap">{b}</div></div>' for i, (a, b) in enumerate(parts))
nodes = ''.join(f'<g class="pop" style="--d:{.4+i*.95}s;transform-origin:125px {478+i*182}px"><circle cx="125" cy="{478+i*182}" r="34" fill="#ED1825" filter="url(#gl)"/><circle cx="125" cy="{478+i*182}" r="34" fill="#ED1825"/><text x="125" y="{493+i*182}" text-anchor="middle" font-family="Archivo" font-weight="800" font-size="42" fill="#fff">{i+1}</text></g>' for i in range(4))
A2 = sec(f'''<div class="lo">every good text has</div><div class="se neon" style="margin-top:-14px;font-size:210px">4 parts</div>
{svg(f'<path d="M125 478V1024" stroke="#5a5a5e" stroke-width="5"/><path class="draw" pathLength="1" style="--d:.5s;--t:3s" d="M125 478V1024" stroke="#ED1825" stroke-width="16" filter="url(#gl)"/><path class="draw" pathLength="1" style="--d:.5s;--t:3s" d="M125 478V1024" stroke="#ff4a54" stroke-width="6"/>{nodes}')}{rows}
<div class="fine" style="position:absolute;left:90px;top:1172px">Example company. Swap in your own name.</div>{foot()}''', '', 6)

def phone(x, label, msg, reply, d): return f'''<div style="position:absolute;left:{x}px;top:372px;width:434px"><div class="hw write" style="--d:{d-.4}s;text-align:center;font-size:76px;margin-bottom:14px">{label}</div>
<div class="ph" style="height:690px;border-color:#fff"><div class="m pop" style="--d:{d}s">{msg}</div>{reply}</div></div>'''
pic = '<svg width="250" height="190" viewBox="0 0 250 190" fill="none" stroke="#111" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" style="display:block"><path d="M40 60h70v-22M90 38h62M110 60h36c30 0 44 16 44 44h-34c0-10-6-14-16-14H40z" fill="#d9d9dc"/><path d="M173 122c-9 14-13 20-13 27a13 13 0 0 0 26 0c0-7-4-13-13-27z" fill="#ED1825"/></svg>'
A3 = sec(f'''<div class="lo">two callers,</div><div class="se" style="margin-top:-18px;font-size:190px">two texts</div>
{phone(90,'emergency','Is water still running? Reply YES and we’ll call you right back.','<div class="m o pop" style="--d:2s;font-size:52px;font-weight:800">YES</div>',.7)}
{phone(556,'just a quote','Want a price? Send a photo and your zip code.',f'<div class="m o pop" style="--d:4s;padding:14px 20px">{pic}</div><div class="m o pop" style="--d:4.5s">78704</div>',2.7)}{foot()}''', 'r', 6)

bad = [('“Your call is important to us.”', 'sounds like a robot'), ('“Click this link to book.”', 'looks like spam'), ('“We received your call.”', 'no reason to reply')]
def nope(i):
    t, why = bad[i]; y = 420 + i * 240; d = .5 + i * 1.5
    return f'<div style="position:absolute;left:90px;top:{y}px;width:900px"><div class="m g" style="display:inline-block;font-size:46px;position:relative;white-space:nowrap">{t}<svg style="position:absolute;left:-14px;top:0;width:calc(100% + 28px);height:100%;overflow:visible" viewBox="0 0 100 100" preserveAspectRatio="none" fill="none"><path class="draw" pathLength="1" vector-effect="non-scaling-stroke" style="--d:{d}s;--t:.4s;stroke-dasharray:none;animation:strike .4s {d}s ease-in-out both" d="M0 60C25 44 55 64 100 42" stroke="#ED1825" stroke-width="11" stroke-linecap="round"/></svg></div><div class="hw write" style="--d:{d+.4}s;margin:16px 0 0 34px;font-size:74px">{why}</div></div>'
A4 = sec(f'''<div class="lo">please never</div><div class="se neon" style="margin-top:-18px;font-size:200px">send these</div>{''.join(nope(i) for i in range(3))}{foot()}''', '', 6)

def steps(items, y=440, gap=200, red=True, d0=.4): return ''.join(f'<div class="pop" style="--d:{d0+i*.7}s;position:absolute;left:90px;right:80px;top:{y+i*gap}px;display:flex;gap:36px;align-items:center"><span style="flex:none;width:104px;height:104px;border-radius:50%;display:grid;place-items:center;font-family:var(--display);font-weight:900;font-size:52px;{"background:#fff;color:#dc101c" if red else "background:var(--red);box-shadow:0 0 50px #ed182599"}">{i+1}</span><p class="b" style="font-size:46px">{t}</p></div>' for i, t in enumerate(items))
save = lambda t, y=1112, col='#fff', d=2.8: svg(boil(f'<path d="M112 {y-66}h64v92l-32-26-32 26z" stroke="{col}" stroke-width="7"/><path d="{hatch([(112,y-66),(176,y-66),(176,y+20),(144,y-4),(112,y+20)],62,15)}" stroke="{col}" stroke-width="4"/>') + hand(214, y, t, 80, -1, col, 'start', d))
A5 = sec(f'''<div class="lo">now set it up</div><div class="se" style="margin-top:-18px;font-size:200px">this week</div>
{steps(['Ask your phone provider for <b>“missed-call text back”</b>.','<b>Register your number</b> for business texting. They can help.','Paste your text. <b>Test it</b> from another phone.'])}{save('save this so you don’t forget')}{foot(True)}''', 'r', 6)
css1 += '@keyframes strike{from{clip-path:inset(-50% 100% -50% -5%)}to{clip-path:inset(-50% -5% -50% -5%)}}'
page('2026-12-28-plumbers-missed-calls', 'Plumbers: missed-call text', [A1, A2, A3, A4, A5], css1)

# ---------------------------------------------------------------- 2. quiet quote
P = [(330, 640), (700, 600), (760, 1150), (390, 1195)]; side = [(700, 600), (722, 622), (784, 1166), (760, 1150)]
lines = ''.join(f'<path d="M{372+i*5} {775+i*56}L{372+i*5+w} {775+i*56-w*.108:.0f}" stroke="#fff" stroke-width="6"/>' for i, w in enumerate([300, 250, 310, 210]))
def web():
    cx, cy = 700, 600; o = ''; angs = [92, 112, 132, 152, 170]; R = [80, 140, 205, 275]
    for a in angs: o += f'M{cx} {cy}L{cx+310*math.cos(math.radians(a)):.0f} {cy+310*math.sin(math.radians(a)):.0f}'
    for r in R:
        pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in angs]
        o += f'M{pts[0][0]:.0f} {pts[0][1]:.0f}'
        for q, w in zip(pts, pts[1:]): o += f'Q{(q[0]+w[0])/2*.93+cx*.07:.0f} {(q[1]+w[1])/2*.93+cy*.07:.0f} {w[0]:.0f} {w[1]:.0f}'
    return o
spider = '<g style="animation:dangle 6s ease-in-out infinite"><path d="M0 -900V0" stroke="#ED1825" stroke-width="14" filter="url(#gl)" opacity=".8"/><path d="M0 -900V0" stroke="#ff4a54" stroke-width="5"/><circle cy="44" r="62" fill="#ED1825" filter="url(#gl)" opacity=".75"/><g class="sk"><path d="M-24 34C-62 8-74 14-88 44M-28 48C-66 40-80 58-86 88M-24 62C-52 70-58 92-56 118M24 34C62 8 74 14 88 44M28 48C66 40 80 58 86 88M24 62C52 70 58 92 56 118" stroke="#fff" stroke-width="6"/><ellipse cy="52" rx="33" ry="38" fill="#ED1825" stroke="#fff" stroke-width="5"/><circle cy="8" r="17" fill="#ED1825" stroke="#fff" stroke-width="5"/></g></g>'
css2 = '@keyframes dangle{0%,100%{transform:translate(915px,770px)}50%{transform:translate(915px,960px)}}'
B1 = sec(f'''<div class="lo" style="font-size:67px;position:relative;z-index:2">hvac owners, your quote isn’t</div><div class="se neon" style="font-size:310px;line-height:.86;position:relative;z-index:2">dead</div><div class="lo" style="font-size:76px;margin-top:26px;position:relative;z-index:2">it just went quiet</div>
{svg(f"""<g transform="translate(-40 22)"><path d="{poly(P)}" stroke="#ED1825" stroke-width="22" filter="url(#gl)" class="pulse"/>{boil(f'<path d="{poly(side)}" fill="#0b0b0b" stroke="#fff" stroke-width="6"/><path d="{poly(P)}" fill="#141415" stroke="#fff" stroke-width="7"/>{lines}<path d="{web()}" stroke="#e4e4e6" stroke-width="4"/>')}{hand(575,1108,'AC quote',122,-6,'#ff5a63')}</g><clipPath id="sp"><rect y="176" width="1080" height="1174"/></clipPath><g clip-path="url(#sp)">{spider}</g>""")}{foot()}''', 'c', 6)

def cal(active, red):
    o = ''
    for i, n in enumerate([1, 3, 7]):
        x, y, w = 566 + i * 146, 92 + (i % 2) * 10, 122; on = i <= active; col = '#fff' if on else ('#ffffff77' if red else '#66666a')
        q = [(x, y), (x + w, y - 6), (x + w + 5, y + 122), (x + 4, y + 128)]
        fill = ('#fff' if red else '#ED1825') if i == active else 'none'
        o += (f'<path d="{poly(q)}" stroke="#ED1825" stroke-width="18" filter="url(#gl)"/>' if i == active and not red else '')
        o += boil(f'<path d="{poly(q)}" fill="{fill}" stroke="{col}" stroke-width="6"/><path d="M{x+2} {y+34}L{x+w} {y+28}M{x+34} {y-18}v30M{x+88} {y-20}v30" stroke="{col if i!=active or not red else "#dc101c"}" stroke-width="6"/>' + ('' if on else f'<path d="{hatch([(x+4,y+38),(x+w,y+32),(x+w+3,y+118),(x+6,y+124)],62,18)}" stroke="{col}" stroke-width="3"/>'))
        if on: o += f'<text x="{x+64}" y="{y+104}" text-anchor="middle" font-family="Archivo" font-weight="900" font-size="66" fill="{"#dc101c" if i==active and red else "#fff"}">{n}</text>'
    return svg(o)
def day(i, n, head, msg, note, red=False):
    return sec(f'''{cal(i, red)}<div class="se {'' if red else 'neon'}" style="font-size:214px;margin-top:112px">day {n}</div><div class="lo" style="font-size:72px;margin-top:22px">{head}</div>
<div class="ph pop {'' if red else 'glowbox'}" style="--d:.3s;margin-top:44px;padding:34px 36px 40px;gap:26px;border-radius:52px;{'border-color:#fff' if red else ''}"><div class="fine" style="text-align:center;margin-top:-8px;color:#b2b2b6">Text to the homeowner</div><div class="m pop" style="--d:.9s;font-size:46px;padding:34px 38px">{msg}</div></div>
<div class="hw write" style="--d:2s;font-size:80px;margin-top:44px;white-space:nowrap">{note}</div>{foot()}''', 'r' if red else '', 5)
B2 = day(0, 1, 'make it easy to ask', 'Hi Sam, it’s Mike from Rapid Air. Just sent your quote. Any questions before you look it over?', 'one question. that’s all.')
B3 = day(1, 3, 'offer a quick call', 'Hi Sam, checking in on the AC quote. Want a 5-minute call to go over both options? Tomorrow or Thursday?', 'give them two times to pick', True)
B4 = day(2, 7, 'let them say no', 'Hi Sam, should I keep your quote open, or did you go another way? Either answer is fine.', 'a no beats weeks of silence')
B5 = sec(f'''<div class="lo">three texts, then</div><div class="se" style="margin-top:-20px;font-size:250px">stop</div>
{steps(['<b>They reply?</b> Stop the texts and talk to them.','Send only between <b>8am and 8pm</b>, their time.','Still quiet? Check in <b>once</b>, next season.'],480,185)}{save('save these for next time',1105)}<div class="fine" style="position:absolute;left:90px;top:1172px">Names and companies in this post are examples.</div>{foot(True)}''', 'r', 6)
page('2026-12-30-hvac-quiet-quotes', 'Quote follow-up texts', [B1, B2, B3, B4, B5], css2)

# ---------------------------------------------------------------- 3. call yourself
css3 = '''@keyframes ringout{0%{transform:scale(.96);opacity:0}15%{opacity:1}100%{transform:scale(1.75);opacity:0}}
@keyframes buzz{0%,40%,100%{transform:none}4%,12%,20%,28%{transform:rotate(-1.6deg)}8%,16%,24%,32%{transform:rotate(1.6deg)}}
@keyframes wave{0%,100%{transform:scaleY(.25)}50%{transform:scaleY(1)}}
@keyframes grow{from{transform:scaleY(0)}to{transform:none}}'''
css3 += "@keyframes rain{from{transform:translate(0,0)}to{transform:translate(-60px,180px)}}@keyframes bolt{0%,8%,14%,100%{opacity:.8}4%,11%,6%,40%{opacity:1}}"
rain = ''.join(f'M{x} {y}l-20 60' for x, y in ((x + random.randint(-14, 14), y + (x // 90 % 2) * 90) for x in range(-20, 1200, 90) for y in range(210, 1400, 180)))
roof = [(540, 492), (985, 812), (95, 812)]; wall = [(190, 812), (890, 812), (890, 1212), (190, 1212)]
shing = ''.join(''.join(f'M{x} {y}q22 26 44 0' for x in range(int(540 - (y - 492) * 1.36) + 34 + (k % 2) * 16, int(540 + (y - 492) * 1.36) - 64, 48)) for k, y in enumerate(range(585, 800, 44)))
win = lambda x: f'<path d="M{x} 900h110v120h-110zM{x+55} 900v120M{x} 960h110" fill="#0b0b0b" stroke="#fff" stroke-width="6"/>'
C1 = sec(f'''{svg(f"""<clipPath id="rc"><rect y="440" width="1080" height="780"/></clipPath><g clip-path="url(#rc)"><path style="animation:rain .5s linear infinite" d="{rain}" stroke="#8d8d92" stroke-width="5"/></g>
<g style="animation:bolt 5s linear infinite"><path d="M905 450L845 560H895L850 672L965 530H912L950 450Z" fill="#ED1825" stroke="#ED1825" stroke-width="20" filter="url(#gl)"/><path class="sk" d="M905 450L845 560H895L850 672L965 530H912L950 450Z" fill="#ED1825" stroke="#fff" stroke-width="6"/></g>
{boil(f'<path d="{poly(wall)}" fill="#121213" stroke="#fff" stroke-width="8"/><path d="{hatch([(194,1090),(886,1090),(886,1208),(194,1208)],-55,26)}" stroke="#55555a" stroke-width="4"/>{win(240)}{win(730)}<path d="{poly(roof)}" fill="#161617" stroke="#fff" stroke-width="9"/><path d="{shing}" stroke="#a5a5a9" stroke-width="4"/><path d="M330 742L352 690L396 704L430 664L472 700L456 752L410 738L376 768Z" fill="#ED1825" stroke="#fff" stroke-width="7"/><path d="M60 1214C360 1206 760 1220 1020 1210" stroke="#fff" stroke-width="8"/>')}
<g clip-path="url(#rc)">{''.join(f'<rect x="420" y="850" width="240" height="362" rx="44" stroke="#ff4a54" stroke-width="6" style="transform-origin:540px 1031px;animation:ringout 2.5s {-k*.8333:.4f}s linear infinite"/>' for k in range(3))}</g>
<g style="transform-origin:540px 1100px;animation:buzz 2.5s linear infinite"><rect x="420" y="850" width="240" height="362" rx="44" fill="#ED1825" filter="url(#gl)"/><rect x="420" y="850" width="240" height="362" rx="44" fill="#0c0c0d" stroke="#fff" stroke-width="6"/><rect x="505" y="868" width="70" height="15" rx="8" fill="#3a3a3d"/><text x="540" y="944" text-anchor="middle" font-family="Archivo" font-weight="800" font-size="36" fill="#fff" letter-spacing="-1">Your office</text><text x="540" y="984" text-anchor="middle" font-family="Plus Jakarta Sans" font-weight="600" font-size="28" fill="#c9c9cc">ringing…</text><circle cx="540" cy="1094" r="56" fill="#ED1825"/><path d="M-26 -30c-6 6-8 14-4 24 8 22 26 40 48 48 10 4 18 2 24-4l4-4c3-3 3-7 0-10l-13-11c-3-2-6-2-9 0l-6 5c-9-5-16-12-21-21l5-6c2-3 2-6 0-9l-11-13c-3-3-7-3-10 0z" fill="#fff" transform="translate(531 1089) scale(.86)"/></g>
{boil(hand(236,536,'try 5:45 pm',84,-7,'#ff5a63')+'<path d="M104 572C180 558 280 552 366 532" stroke="#ff5a63" stroke-width="6"/>')}""")}
<div class="lo" style="position:relative;font-size:72px">roofers, call your own office</div><div class="se neon" style="position:relative;font-size:236px;margin-top:-26px">tonight</div>{foot()}''', 'c', 5)

def heard(i, t, note, amp):
    y = 430 + i * 235; bars = ''.join(f'<rect x="{k*19}" y="{50-h}" width="10" height="{2*h}" rx="5" fill="{"#ED1825" if amp else "#77777b"}" style="transform-origin:0 50px;animation:wave {[1,.75,1.5][k%3]}s {-(k*.137)%1:.2f}s ease-in-out infinite"/>' if amp else f'<rect x="{k*19}" y="46" width="10" height="8" rx="4" fill="#77777b"/>' for k, h in enumerate([18, 34, 46, 28, 44, 22, 38, 16][:8])) 
    return f'<div class="pop" style="--d:{.3+i*1.2}s;position:absolute;left:90px;right:90px;top:{y}px;background:#111112;border:3px solid #fff;border-radius:44px;padding:28px 40px;display:flex;align-items:center;gap:36px;height:200px"><svg width="150" height="100" style="flex:none">{bars}</svg><div><div class="lo" style="font-size:58px">{t}</div><div class="hw write" style="--d:{.8+i*1.2}s;margin-top:14px;font-size:58px;color:#ff5a63;white-space:nowrap">{note}</div></div></div>'
C2 = sec(f'''<div class="lo">so, what did</div><div class="se" style="margin-top:-18px;font-size:208px">you hear?</div>{heard(0,'a real person','great. now try it on Sunday',1)}{heard(1,'your voicemail','would you leave a message?',1)}{heard(2,'it just rang','they’ll try the next company',0)}{foot()}''', 'r', 6)

vals = [('8a', 70), ('10a', 95), ('12p', 235), ('2p', 90), ('4p', 130), ('6p', 340), ('8p', 280)]
def bar(i):
    l, h = vals[i]; x = 112 + i * 126; hot = h > 200; q = [(x, 1010 - h), (x + 88, 1010 - h - 4), (x + 88, 1010), (x, 1010)]
    return f'<g style="transform-origin:0 1010px;animation:grow .6s {.4+i*.22:.2f}s ease-out both">' + (f'<path d="{poly(q)}" stroke="#ED1825" stroke-width="16" fill="#ED1825" filter="url(#gl)" opacity=".75"/>' if hot else '') + boil(f'<path d="{poly(q)}" fill="{"#a30d16" if hot else "none"}" stroke="{"#fff" if hot else "#8a8a8e"}" stroke-width="6"/><path d="{hatch(q,-55,17)}" stroke="{"#ff6a72" if hot else "#6c6c70"}" stroke-width="4"/>') + f'</g><text x="{x+44}" y="1062" text-anchor="middle" font-family="Plus Jakarta Sans" font-weight="700" font-size="34" fill="#d9d9d9">{l}</text>'
C3 = sec(f'''<div class="lo">now open your</div><div class="se neon" style="margin-top:-18px;font-size:214px">call log</div><p class="b" style="margin-top:26px">Last 30 days. Mark every call <b>nobody answered</b>. Then sort them by hour.</p>
{svg(boil('<path d="M92 1012C360 1008 700 1014 992 1010" stroke="#fff" stroke-width="6"/>')+''.join(bar(i) for i in range(7))+hand(352,655,'there’s your leak',88,-4,'#ff5a63','middle',2.4)+'<g class="sk"><path class="draw" pathLength="1" style="--d:3s;--t:.5s" d="M610 640C680 625 725 640 752 668M722 668L754 670L758 636" stroke="#ff5a63" stroke-width="7"/></g>')}
<div class="fine" style="position:absolute;left:90px;top:1130px">Example chart. Missed calls by hour. Yours will look different.</div>{foot()}''', '', 6)

mrows = [('60', 'missed calls in a month'), ('30', 'were new customers'), ('10', 'would have booked'), ('$350', 'average repair')]
C4 = sec(f'''<div class="lo">then do</div><div class="se" style="margin-top:-18px;font-size:216px">the math</div>
{''.join(f'<div class="pop" style="--d:{.3+i*.7}s;position:absolute;left:90px;right:90px;top:{420+i*122}px;height:104px;display:flex;align-items:center;gap:34px;border-bottom:3px solid #ffffff66"><span style="width:250px;font-family:var(--display);font-weight:900;font-size:86px;letter-spacing:-.05em">{a}</span><span class="b" style="font-size:46px">{b}</span></div>' for i,(a,b) in enumerate(mrows))}
<div class="pop" style="--d:3.3s;position:absolute;left:90px;right:90px;top:938px;background:#0c0c0d;border-radius:48px;padding:22px 48px;display:flex;align-items:center;justify-content:space-between;box-shadow:0 30px 60px #0006"><span class="se" style="font-size:138px;color:#fff;letter-spacing:-.03em">$3,500</span><span class="hw" style="font-size:72px;color:#ff5a63;text-align:right">lost in<br>one month</span></div>
<div class="fine" style="position:absolute;left:90px;top:1168px;color:#fff">Example numbers, not an average. Put in your own.</div>{foot()}''', 'r', 6)
C5 = sec(f'''<div class="lo">fix this before you buy</div><div class="se neon" style="margin-top:-18px;font-size:210px">more ads</div>
{steps(['<b>Text back</b> every missed call within a minute.','Send <b>urgent calls</b> to one person’s phone.','Decide <b>who answers</b> nights and weekends.'],470,195,False)}{save('save this. try it at 5:45.',1112,'#ff5a63')}{foot(True)}''', '', 6)
page('2027-01-01-roofers-phone-check', 'Roofers: phone check', [C1, C2, C3, C4, C5], css3)

# ---------------------------------------------------------------- 4. single images
arc = lambda cx, a0, a1, n: [(cx + 260 * math.cos(math.radians(a0 + (a1 - a0) * k / n)), 440 - 232 * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]
st = [(280, 860)] + arc(540, 180, 0, 28) + [(800, 860)]
sd = arc(540, 66, 0, 10) + [(800, 860), (850, 838)] + arc(590, 0, 78, 12)
grass = ''.join(f'M{x} {880+random.randint(-6,8)}l{random.randint(-14,14)} -{random.randint(28,62)}' for x in range(150, 940, 17))
fl = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0C6 40 2 80 8 128M4 70c22-22 34-20 46-18-8 16-24 26-46 26" stroke="#fff" stroke-width="6"/><path d="M0 0c-26-4-34-26-22-44 10 4 16 8 22 16 4-10 12-16 24-18 10 22 0 42-24 46z" fill="#ED1825" stroke="#fff" stroke-width="5"/></g>'
S1 = sec(f'''{svg(f"""<g transform="translate(0 -92)"><path d="{poly(st)}" stroke="#ED1825" stroke-width="34" filter="url(#gl)" opacity=".9"/>{boil(f'<path d="{poly(sd)}" fill="#0b0b0b" stroke="#fff" stroke-width="6"/><path d="{hatch(sd,-50,15)}" stroke="#a9a9ad" stroke-width="4"/><path d="{poly(st)}" fill="#151516" stroke="#fff" stroke-width="8"/><path d="{hatch([(284,760),(796,700),(796,856),(284,856)],-52,24)}" stroke="#4d4d51" stroke-width="4"/><path d="M110 884C330 872 700 892 980 876" stroke="#fff" stroke-width="7"/><path d="{grass}" stroke="#fff" stroke-width="5"/>')}{boil(fl(232,770,1)+fl(196,806,.72)+fl(880,790,.85))}
<g transform="translate(0 0)">{hand(540,366,'here lies',92,0,'#d9d9d9')}<text x="540" y="484" text-anchor="middle" font-family="Playfair" font-style="italic" font-weight="500" font-size="122" letter-spacing="-4" fill="#fff">a good</text><text x="540" y="618" text-anchor="middle" font-family="Playfair" font-style="italic" font-weight="500" font-size="122" letter-spacing="-4" fill="#fff">lead</text><text x="540" y="712" text-anchor="middle" font-family="Archivo" font-weight="800" font-size="40" letter-spacing="-.5" fill="#d9d9d9">2:14 pm – 2:31 pm</text></g></g>""")}
<div style="position:absolute;left:0;right:0;top:858px;text-align:center"><div class="lo" style="font-size:62px">cause of death:</div><div class="se neon" style="font-size:134px;line-height:.98;margin-top:10px">“I’ll call them<br>back later”</div></div><div class="ft" style="justify-content:center">{WM}</div>''', 'c', 6)
bk = [(290, 640), (790, 640), (728, 1120), (352, 1120)]
drip = lambda x, y, s=1: f'<path transform="translate({x} {y}) scale({s})" d="M0 -30C-14 -8 -20 2 -20 14a20 20 0 0 0 40 0C20 2 14 -8 0 -30z" fill="#fff" stroke="#fff" stroke-width="3"/>'
hole = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="26" ry="22" fill="#fff" stroke="#fff" stroke-width="5"/>'
S2 = sec(f'''<div class="lo" style="font-size:75px">you don’t need more leads</div><div class="se" style="font-size:176px;margin-top:-8px">fix the bucket</div>
{svg(boil(f'<path d="M300 632C310 470 770 470 780 632" stroke="#fff" stroke-width="8"/><path d="{poly(bk)}" fill="#0d0d0e" stroke="#fff" stroke-width="8"/><path d="{hatch([(640,664),(786,664),(726,1116),(610,1116)],-58,20)}" stroke="#8a8a8e" stroke-width="4"/><ellipse cx="540" cy="640" rx="250" ry="46" fill="#0d0d0e" stroke="#fff" stroke-width="8"/><path d="M322 650C400 622 470 676 540 650S690 628 758 652" stroke="#fff" stroke-width="6"/>')+hole(362,800)+hole(702,880)+hole(420,1010)
 +boil('<path d="M344 806C290 812 262 850 254 930M726 886C790 892 822 930 830 1010M396 1018C352 1026 334 1056 330 1110" stroke="#fff" stroke-width="12"/>')+drip(252,985)+drip(262,1070,.7)+drip(832,1066)+drip(822,1150,.7)+drip(328,1165)+drip(336,1236,.6)+drip(540,560,1.15)+drip(470,585,.8)+drip(618,575,.75)
 +hand(172,700,'missed',92,-6)+hand(180,768,'calls',92,-6)+hand(922,770,'slow',92,6)+hand(916,838,'replies',92,6)+hand(462,1018,'no follow-up',66,-2,'#fff','start'))}<div class="ft" style="justify-content:center">{WM}</div>''', 'r c', 6)
page('singles', 'Single images', [S1, S2])
