"""Same three carousels for any small business (no single trade). Reuses build.py. Run: python3 _tools/carousels/build_smb.py"""
import math
from build import *
from build import ban, icall, itext, css1, css2, css3, A2, A3, A4, A5, B1, C1, S1, S2, cal

# 1. missed call: an old desk phone ringing off the hook
body = [(400, 690), (680, 690), (806, 935), (274, 935)]
holes = ''.join(f'<circle cx="{540+52*math.cos(math.radians(a)):.0f}" cy="{815+52*math.sin(math.radians(a)):.0f}" r="10" fill="#fff"/>' for a in range(20, 341, 40))
hs = 'M286 640C270 470 810 470 794 640L790 672H676L668 612C640 578 440 578 412 612L404 672H290Z'
waves = ''.join(f'<path d="M{540+s*(300+k*52)} {520-k*22}q{s*46} {80+k*12} {s*4} {160+k*30}" stroke="#fff" stroke-width="9" style="animation:glow 1s {-k*.3:.1f}s linear infinite"/>' for s in (-1, 1) for k in range(2))
hop = '@keyframes hop{0%,60%,100%{transform:none}8%,24%,40%{transform:translateY(-26px) rotate(-4deg)}16%,32%,48%{transform:translateY(-20px) rotate(4deg)}}'

def hd(a, b, neon=True, size=150): return f'<div class="lo">{a}</div><div class="se {"neon" if neon else ""}" style="font-size:{size}px">{b}</div>'
def at(y, body, d=None, x=110, extra=''): return f'<div class="{"pop" if d is not None else ""}" style="--d:{d or 0}s;position:absolute;left:{x}px;right:110px;top:{y}px;{extra}">{body}</div>'
def zoom(body, k, cx, cy, dy=0): return f'<g transform="translate({cx*(1-k):.1f} {cy*(1-k)+dy:.1f}) scale({k})">{body}</g>'
def num(i, red): return f'<span style="flex:none;width:84px;height:84px;border-radius:50%;display:grid;place-items:center;font-family:var(--display);font-weight:900;font-size:42px;{"background:#fff;color:#b8111c" if red else "background:var(--red);color:#fff"}">{i+1}</span>'
def todo(items, red, y=500, gap=165): return ''.join(at(y+i*gap, num(i, red)+f'<p class="b">{t}</p>', .4+i*.8, extra='display:flex;gap:34px;align-items:center;height:125px') for i, t in enumerate(items))
def keep(t, red, y=1060, d=3): return svg(boil(f'<path d="M116 {y-46}h48v72l-24-20-24 20z" stroke="{"#fff" if red else "#ff5a63"}" stroke-width="6"/>') + hand(192, y+10, t, 60, 0, '#fff' if red else '#ff5a63', 'start', d))

# 1. missed calls
A1s = sec(f'''<div class="lo">business owners, text this after</div><div class="se">a missed call</div>
{svg(zoom(f"""{boil(waves)}{boil(f'<path d="M440 690v-44M640 690v-44" stroke="#fff" stroke-width="22"/><path d="{poly(body)}" fill="#0c0c0d" stroke="#fff" stroke-width="8"/><path d="{hatch([(655,700),(680,694),(802,930),(655,930)],62,19)}{hatch([(284,915),(330,826),(420,900),(420,930),(280,930)],62,19)}" stroke="#8a8a8e" stroke-width="4"/><circle cx="540" cy="815" r="86" fill="#0c0c0d" stroke="#fff" stroke-width="7"/>{holes}<circle cx="540" cy="815" r="22" fill="#ED1825" stroke="#fff" stroke-width="5"/>')}
<g style="transform-origin:540px 600px;animation:hop 1s linear infinite">{boil(f'<path d="{hs}" fill="#0c0c0d" stroke="#fff" stroke-width="8"/><path d="M360 545C430 508 620 505 700 535" stroke="#8a8a8e" stroke-width="6"/>')}</g>
""", .78, 540, 700, 5))}
<div style="position:absolute;left:170px;right:170px;top:985px;height:160px">{ban(icall,'Missed call','New customer','b1')}{ban(itext,'You texted back','Sorry we missed your call.','b2')}</div>{foot()}''', 'r c air', 5, 2.6)
P4 = [('your name', 'Hi, this is Northside Co.'), ('say sorry', 'Sorry we missed your call.'), ('ask one question', 'How can we help today?'), ('say what’s next', 'We’ll reply here soon.')]
A2s = sec(hd('every good text has', '4 parts') + ''.join(at(478+i*158, num(i, False)+f'<div><div class="hw">{a}</div><p class="b" style="white-space:nowrap">{b}</p></div>', .4+i*.95, extra='display:flex;gap:34px;align-items:center;height:130px') for i, (a, b) in enumerate(P4)) + at(1130, '<span class="fine">Example company. Use your own name.</span>') + foot(), 'air', 6)
def talk(y, label, q, a, d): return at(y, f'<div class="hw">{label}</div>', d-.4) + at(y+72, f'<div style="display:flex;flex-direction:column;gap:18px"><div class="m" style="align-self:flex-start;background:#0c0c0d;padding:32px 44px">{q}</div><div class="m o pop" style="--d:{d+1}s;padding:26px 44px">{a}</div></div>', d)
A3s = sec(hd('two callers,', 'two texts', False) + talk(425, 'it’s urgent', 'Need help today? Reply YES.', 'YES', .6) + talk(815, 'just a price', 'What do you need a price for?', 'House cleaning', 2.6) + foot(), 'r air', 6)
X = '<svg width="84" height="84" viewBox="0 0 84 84" style="flex:none"><circle cx="42" cy="42" r="42" fill="#ED1825"/><path d="M28 28l28 28M56 28L28 56" stroke="#fff" stroke-width="9" stroke-linecap="round"/></svg>'
A4s = sec(hd('please never', 'send these') + ''.join(at(490+i*200, X+f'<div><p class="b" style="white-space:nowrap">{a}</p><div class="hw" style="margin-top:8px">{b}</div></div>', .4+i*1.1, extra='display:flex;gap:34px;align-items:center;height:140px') for i, (a, b) in enumerate([('“Your call is important to us.”', 'sounds like a robot'), ('“Click this link to book.”', 'looks like spam'), ('“We received your call.”', 'gives no reason to reply')])) + foot(), 'air', 6)
A5s = sec(hd('now set it up', 'this week', False) + todo(['Ask your phone provider for “missed-call text back”.', 'Register your number for business texting.', 'Test it from another phone.'], True) + keep('save this for later', True) + foot(True), 'r air', 6)
page('smb-missed-calls', 'Any small business: missed calls', [A1s, A2s, A3s, A4s, A5s], css1 + hop)

# 2. quiet quotes
b = B1[B1.index('<g transform="translate(-40 22)">'):B1.index('</svg>', B1.index('<g transform="translate(-40 22)">'))].replace('>AC quote<', '>my quote<').replace('font-size="122"', 'font-size="112"')
b = b.replace('y="176"', 'y="-300"').replace('height="1174"', 'height="1700"')
B1s = sec(f'''<div class="lo">your quote isn’t</div><div class="se neon" style="font-size:230px;line-height:.9">dead</div><div class="lo" style="margin-top:20px">it just went quiet</div>{svg(zoom(b, .78, 560, 1130, 0))}{foot()}''', 'c air', 6)
def dayx(i, n, head, msg, note, red=False):
    return sec(cal(i, red).replace('class="art ', 'style="transform:scale(.8);transform-origin:970px 110px" class="art ') + f'<div class="se {"" if red else "neon"}" style="font-size:170px;margin-top:64px">day {n}</div><div class="lo" style="margin-top:14px">{head}</div>' + at(545, f'<div class="m" style="{"background:#0c0c0d" if red else ""}">{msg}</div>', .7) + at(880, f'<div class="hw" style="font-size:64px">{note}</div>', 1.8) + foot(), ('r ' if red else '') + 'air', 5)
B = [dayx(0, 1, 'make it easy to ask', 'Hi Sam, it’s Mike from Northside Co. Any questions about your quote?', 'one question. that’s all.'),
     dayx(1, 3, 'offer a quick call', 'Hi Sam, want a 5-minute call about your quote? Tomorrow or Thursday?', 'give two times to pick from', True),
     dayx(2, 7, 'let them say no', 'Hi Sam, should I keep your quote open? Yes or no, both are fine.', 'a no is better than silence')]
B5s = sec(hd('three texts, then', 'stop', False, 190) + todo(['They reply? Stop and talk.', 'Text only from 8am to 8pm.', 'Still quiet? Try once more in a few months.'], True, 520) + keep('save these for next time', True, 1080) + at(1140, '<span class="fine">Names in this post are examples.</span>') + foot(True), 'r air', 6)
page('smb-quiet-quotes', 'Any small business: quiet quotes', [B1s, *B, B5s], css2)

# 3. phone check: a shop at night, the phone is the door
wall = [(180, 660), (900, 660), (900, 1212), (180, 1212)]
aw = ''.join(f'<path d="M{190+i*70+5} 628L{140+i*80} 760a40 34 0 0 0 80 0L{190+(i+1)*70+5} 628Z" fill="{"#ED1825" if i % 2 == 0 else "#0c0c0d"}" stroke="#fff" stroke-width="7"/>' for i in range(10))
win = lambda x: f'<path d="M{x} 850h140v200h-140z" fill="#0b0b0b" stroke="#fff" stroke-width="7"/><path d="M{x+22} 960l60-84M{x+44} 1016l74-104" stroke="#77777b" stroke-width="5"/>'
stars = ''.join(f'<path d="M{x} {y-s}v{2*s}M{x-s} {y}h{2*s}" stroke="#fff" stroke-width="5" style="animation:glow {1+(k%2)*1.5}s {-k*.4:.1f}s linear infinite"/>' for k, (x, y, s) in enumerate([(80, 660, 13), (985, 640, 12), (60, 860, 9), (1010, 860, 11), (800, 455, 9), (985, 1060, 9), (90, 1070, 11)]))
shop = f'''<defs><clipPath id="rc"><rect y="780" width="1080" height="432"/></clipPath></defs>{stars}
<path d="M930 430a68 68 0 1 0 58 104a56 56 0 1 1 -58 -104z" fill="#ED1825" stroke="#ED1825" stroke-width="18" filter="url(#gl)" class="pulse"/>{boil('<path d="M930 430a68 68 0 1 0 58 104a56 56 0 1 1 -58 -104z" fill="#ED1825" stroke="#fff" stroke-width="6"/>')}
{boil(f'<path d="{poly(wall)}" fill="#121213" stroke="#fff" stroke-width="8"/><path d="{hatch([(184,1100),(896,1100),(896,1208),(184,1208)],-55,26)}" stroke="#55555a" stroke-width="4"/>{win(232)}{win(708)}{aw}<path d="M330 500H750V618H330Z" fill="#161617" stroke="#fff" stroke-width="8"/><path d="M60 1214C360 1206 760 1220 1020 1210" stroke="#fff" stroke-width="8"/>')}{boil(hand(540,582,'your business',78,0))}'''
i, j = C1.index('<g clip-path="url(#rc)">{'.replace('{', '<rect')), C1.index('</svg>', C1.index('ringing…'))
phone_part = C1[i:j]; phone_part = phone_part[:phone_part.index('<g class="sk"')]
C1s = sec(f'''{svg(zoom(shop + phone_part.replace('Your office', 'Your line'), .8, 540, 1212, -46) + boil(hand(222, 560, 'try 5:45 pm', 60, -6, '#ff5a63')))}
<div class="lo" style="position:relative">call your own business</div><div class="se neon" style="position:relative;font-size:180px;line-height:.95">tonight</div>{foot()}''', 'c air', 5)
C2s = sec(hd('what did', 'you hear?', False) + ''.join(at(480+i*205, f'<div class="lo" style="font-size:56px">{a}</div><div class="hw" style="margin-top:12px;color:#ff5a63">{n}</div>', .4+i*1.2, extra='background:#0c0c0d;border-radius:40px;padding:0 48px;height:175px;display:flex;flex-direction:column;justify-content:center') for i, (a, n) in enumerate([('a real person', 'great. try again on Sunday'), ('your voicemail', 'would you leave a message?'), ('it just rang', 'they may call someone else')])) + foot(), 'r air', 6)
V = [('9a', 80), ('12p', 210), ('3p', 110), ('6p', 340), ('9p', 170)]
def barx(i):
    l, h = V[i]; x = 130 + i * 172; hot = i == 3; q = [(x, 1040-h), (x+118, 1036-h), (x+118, 1040), (x, 1040)]
    return f'<g style="transform-origin:0 1040px;animation:grow .6s {.5+i*.3:.1f}s ease-out both">' + (f'<path d="{poly(q)}" fill="#ED1825" filter="url(#gl)" opacity=".7"/>' if hot else '') + boil(f'<path d="{poly(q)}" fill="{"#ED1825" if hot else "#2b2b2e"}" stroke="{"#fff" if hot else "#77777b"}" stroke-width="6"/>') + f'</g><text x="{x+59}" y="1096" text-anchor="middle" font-family="Plus Jakarta Sans" font-weight="700" font-size="38" fill="#fff">{l}</text>'
C3s = sec(hd('now open your', 'call log') + at(400, '<p class="b">Find when nobody answered.</p>') + svg(''.join(barx(i) for i in range(5)) + hand(380, 700, 'most missed calls', 64, 0, '#ff5a63', 'middle', 2.4)) + at(1130, '<span class="fine">Example chart. Yours will look different.</span>') + foot(), 'air', 6)
C4s = sec(hd('then do', 'the math', False) + ''.join(at(470+i*130, f'<span style="width:270px;font-family:var(--display);font-weight:900;font-size:78px;letter-spacing:-.05em">{a}</span><span class="b">{n}</span>', .4+i*.8, extra='display:flex;align-items:center;height:110px') for i, (a, n) in enumerate([('60', 'missed calls'), ('10', 'were lost sales'), ('$350', 'average sale')])) + at(890, '<span class="se" style="font-size:112px;color:#fff;margin:0">$3,500</span><span class="hw" style="color:#ff5a63">lost a month</span>', 3, extra='background:#0c0c0d;border-radius:44px;padding:0 48px;height:190px;display:flex;align-items:center;justify-content:space-between') + at(1130, '<span class="fine">Example numbers. Use your own.</span>') + foot(), 'r air', 6)
C5s = sec(hd('fix this before you buy', 'more ads') + todo(['Text back every missed call.', 'Send urgent calls to one person.', 'Pick who answers at night.'], False) + keep('save this. try it at 5:45 pm.', False) + foot(True), 'air', 6)
page('smb-phone-check', 'Any small business: phone check', [C1s, C2s, C3s, C4s, C5s], css3)

# single images, same calm layout
S1a = S1.replace('class="slide c"', 'class="slide c air"').replace('top:858px', 'top:900px').replace('font-size:62px">cause', 'font-size:52px">cause').replace('font-size:134px', 'font-size:104px').replace('class="art "', 'class="art " style="transform:scale(.84);transform-origin:540px 780px"')
S2a = sec('<div class="lo">you don’t need more leads</div><div class="se">fix the bucket</div>' + S2[S2.index('<svg class="art'):S2.rindex('</section>')].replace('class="art "', 'class="art " style="transform:scale(.8);transform-origin:540px 960px"').replace('font-size="92"', 'font-size="84"').replace('font-size="66"', 'font-size="62"').replace('x="0"',''), 'r c air', 6)
page('smb-singles', 'Single images', [S1a, S2a])
