"""Same three carousels for any small business (no single trade). Reuses build.py. Run: python3 _tools/carousels/build_smb.py"""
import math
from build import *
from build import ban, icall, itext, css1, css2, css3, A2, A3, A4, A5, B1, B5, C2, C3, C4, C5, day, pic, phone

def sub(s, *pairs):
    for a, b in pairs:
        assert a in s, a
        s = s.replace(a, b)
    return s

# 1. missed call: an old desk phone ringing off the hook
body = [(400, 690), (680, 690), (806, 935), (274, 935)]
holes = ''.join(f'<circle cx="{540+52*math.cos(math.radians(a)):.0f}" cy="{815+52*math.sin(math.radians(a)):.0f}" r="10" fill="#fff"/>' for a in range(20, 341, 40))
hs = 'M286 640C270 470 810 470 794 640L790 672H676L668 612C640 578 440 578 412 612L404 672H290Z'
waves = ''.join(f'<path d="M{540+s*(300+k*52)} {520-k*22}q{s*46} {80+k*12} {s*4} {160+k*30}" stroke="#fff" stroke-width="9" style="animation:glow 1s {-k*.3:.1f}s linear infinite"/>' for s in (-1, 1) for k in range(2))
A1s = sec(f'''<div class="lo" style="font-size:62px">business owners, text this after</div><div class="se" style="font-size:172px;margin-top:-8px">a missed call</div>
{svg(f"""{boil(waves)}{boil(f'<path d="M440 690v-44M640 690v-44" stroke="#fff" stroke-width="22"/><path d="{poly(body)}" fill="#0c0c0d" stroke="#fff" stroke-width="8"/><path d="{hatch([(655,700),(680,694),(802,930),(655,930)],62,19)}{hatch([(284,915),(330,826),(420,900),(420,930),(280,930)],62,19)}" stroke="#8a8a8e" stroke-width="4"/><circle cx="540" cy="815" r="86" fill="#0c0c0d" stroke="#fff" stroke-width="7"/>{holes}<circle cx="540" cy="815" r="22" fill="#ED1825" stroke="#fff" stroke-width="5"/>')}
<g style="transform-origin:540px 600px;animation:hop 1s linear infinite">{boil(f'<path d="{hs}" fill="#0c0c0d" stroke="#fff" stroke-width="8"/><path d="M360 545C430 508 620 505 700 535" stroke="#8a8a8e" stroke-width="6"/>')}</g>
<g class="sk">{hand(150,470,'hello?',92,-9)}</g><g class="sk" style="animation-delay:-.3s">{hand(922,462,'anyone?',84,8)}</g>""")}
<div style="position:absolute;left:90px;right:90px;top:978px;height:200px">{ban(icall,'Missed call','New customer, just now','b1')}{ban(itext,'You texted back','Hi, this is Northside Co. Sorry we missed your call…','b2')}</div>{foot()}''', 'r c', 5, 2.6)
hop = '@keyframes hop{0%,60%,100%{transform:none}8%,24%,40%{transform:translateY(-26px) rotate(-4deg)}16%,32%,48%{transform:translateY(-20px) rotate(4deg)}}'
A2s = sub(A2, ('Hi, this is Northside Plumbing.', 'Hi, this is Northside Co.'), ("Sorry we missed you, we’re on a job.", "Sorry, we were with a customer."), ('Is it a leak, a clog or something else?', 'Is it a booking, a price or a question?'), ('Reply here and we’ll find you a time.', 'Reply here and we’ll sort it out.'))
A3s = sub(A3, ('>emergency<', '>urgent<'), ('Is water still running? Reply YES and we’ll call you right back.', 'Need help today? Reply YES and we’ll call you right back.'), ('Send a photo and your zip code.', 'Tell us what you need and your zip code.'), ('>just a quote<', '>just a price<'), (f'padding:14px 20px">{pic}', '">House cleaning, 3 bedrooms'))
page('smb-missed-calls', 'Any small business: missed calls', [A1s, A2s, A3s, A4, A5], css1 + hop)

# 2. quiet quote
B1s = sub(B1, ('font-size:67px;position:relative;z-index:2">hvac owners, your quote isn’t', 'font-size:88px;position:relative;z-index:2">your quote isn’t'), ('>AC quote<', '>my quote<'), ('y="176"', 'y="0"'))
D = [day(0, 1, 'make it easy to ask', 'Hi Sam, it’s Mike from Northside Co. Just sent your quote. Any questions before you look it over?', 'one question. that’s all.'),
     day(1, 3, 'offer a quick call', 'Hi Sam, checking in on your quote. Want a 5-minute call to go over the options? Tomorrow or Thursday?', 'give them two times to pick', True),
     day(2, 7, 'let them say no', 'Hi Sam, should I keep your quote open, or did you go another way? Either answer is fine.', 'a no beats weeks of silence')]
D = [d.replace('Text to the homeowner', 'Text to the customer') for d in D]
page('smb-quiet-quotes', 'Any small business: quiet quotes', [B1s, *D, sub(B5, ('<b>once</b>, next season.', '<b>once</b>, a few months later.'))], css2)

# 3. call your own business: a shop at night, the phone is the door
wall = [(180, 660), (900, 660), (900, 1212), (180, 1212)]
aw = ''.join(f'<path d="M{190+i*70+5} 628L{140+i*80} 760a40 34 0 0 0 80 0L{190+(i+1)*70+5} 628Z" fill="{"#ED1825" if i % 2 == 0 else "#0c0c0d"}" stroke="#fff" stroke-width="7"/>' for i in range(10))
win = lambda x: f'<path d="M{x} 850h140v200h-140z" fill="#0b0b0b" stroke="#fff" stroke-width="7"/><path d="M{x+22} 960l60-84M{x+44} 1016l74-104" stroke="#77777b" stroke-width="5"/>'
stars = ''.join(f'<path d="M{x} {y-s}v{2*s}M{x-s} {y}h{2*s}" stroke="#fff" stroke-width="5" style="animation:glow {1+(k%2)*1.5}s {-k*.4:.1f}s linear infinite"/>' for k, (x, y, s) in enumerate([(80, 660, 13), (985, 640, 12), (60, 860, 9), (1010, 860, 11), (800, 455, 9), (985, 1060, 9), (90, 1070, 11)]))
shop = f'''<defs><clipPath id="rc"><rect y="780" width="1080" height="432"/></clipPath></defs>{stars}
<path d="M930 430a68 68 0 1 0 58 104a56 56 0 1 1 -58 -104z" fill="#ED1825" stroke="#ED1825" stroke-width="18" filter="url(#gl)" class="pulse"/>{boil('<path d="M930 430a68 68 0 1 0 58 104a56 56 0 1 1 -58 -104z" fill="#ED1825" stroke="#fff" stroke-width="6"/>')}
{boil(f'<path d="{poly(wall)}" fill="#121213" stroke="#fff" stroke-width="8"/><path d="{hatch([(184,1100),(896,1100),(896,1208),(184,1208)],-55,26)}" stroke="#55555a" stroke-width="4"/>{win(232)}{win(708)}{aw}<path d="M330 500H750V618H330Z" fill="#161617" stroke="#fff" stroke-width="8"/><path d="M60 1214C360 1206 760 1220 1020 1210" stroke="#fff" stroke-width="8"/>')}{boil(hand(540,582,'your business',78,0))}'''
i, j = C1.index('<g clip-path="url(#rc)">{'.replace('{', '<rect')), C1.index('</svg>', C1.index('ringing…'))
phone_part = C1[i:j]; phone_part = phone_part[:phone_part.index('<g class="sk"')]
C1s = sec(f'''{svg(shop + phone_part.replace('Your office', 'Your line') + boil(hand(178,520,'try 5:45',84,-7,'#ff5a63')+'<path d="M84 552C140 542 210 536 268 524" stroke="#ff5a63" stroke-width="6"/>'))}
<div class="lo" style="position:relative;font-size:84px">call your own business</div><div class="se neon" style="position:relative;font-size:236px;margin-top:-26px">tonight</div>{foot()}''', 'c', 5)
page('smb-phone-check', 'Any small business: phone check', [C1s, C2, C3, sub(C4, ('average repair', 'average sale'), ('would have booked', 'would have bought')), C5], css3)
