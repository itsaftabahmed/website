# Builds pricing/index.html and refreshes the plan cards on the homepage. Shell and head come from gen_tool_aicost.py,
# header and footer from chrome.py, plans from plans.py. Edit COMPARE / FAQ here, then run: python3 _tools/gen_pricing.py
import html, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome, plans
import gen_tool_aicost as A
U, ROOT = A.U, A.ROOT
url = f'{U}pricing/'
TITLE = 'Pricing: Website, Leads & Ads from $297/month | Aftab Ahmed'
DESC = 'Three monthly plans: Standard $297 with a website and a 24/7 AI receptionist, Premium $997 with managed ads, and Custom from $2,497. Ad budget is separate.'
e = lambda t: html.escape(t, quote=False)
COMPARE = [
 ('Your website', None),
 ('Website, up to 5 pages', True, True, True),
 ('Hosting, security and backups', True, True, True),
 ('Small website edits', '2 a month', '2 a month', '2 a month'),
 ('SEO and AEO basics, Google profile setup', True, True, True),
 ('New pages or posts', '1 a month', '1 a month', '4 a month'),
 ('A page for each service area', False, False, True),
 ('Catch every lead', None),
 ('AI receptionist that answers calls 24/7', True, True, True),
 ('Missed call text back', True, True, True),
 ('One inbox for calls, forms and messages', True, True, True),
 ('Review requests after each job', True, True, True),
 ('Old quote follow-up in month one', True, True, True),
 ('Landing page, quote form and web chat', False, True, True),
 ('Follow up until they decide', None),
 ('New leads', 'One text back', '14 days', '14 days'),
 ('Open quotes', False, True, True),
 ('People who aren’t ready yet', False, '12 months', '12 months'),
 ('AI that texts and chats back', False, False, True),
 ('Past customer campaigns', False, False, 'Every 3 months'),
 ('Bring new leads', None),
 ('Ads, run for you', False, 'Google or Meta', 'Google and Meta'),
 ('New ads each month', False, '3', '6'),
 ('Your ad budget, paid to Google or Meta', 'None', 'From $1,500', 'From $3,000'),
 ('Reports and help', None),
 ('Report', 'Monthly', 'Weekly', 'Weekly, plus live dashboard'),
 ('Strategy call', False, 'Monthly', 'Every 2 weeks'),
 ('Connected to your software', False, False, True),
 ('Several locations or teams', False, False, True),
 ('Terms', None),
 ('Setup', '$0', '$0', 'From $1,500'),
 ('Commitment', 'Cancel anytime', '90 days, then monthly', '90 days, then monthly'),
]
STEPS = [('Week 1 to 2', 'Missed call text back starts, and your old quotes get a follow-up.', ''),
         ('Every month', 'You see how many leads were saved. On Premium, you see it every week.', ''),
         ('By day 90', 'Premium: you have the lead number we set together, or you pay no fee until you do.', 'r'),
         ('Month 6 to 12', 'SEO builds up. Ranking on Google takes time.', '')]
FAQ = [
 ('Is the ad budget included in the price?', 'No. You pay Google or Meta directly, so the ad account is yours. Premium needs at least $1,500 a month for ads, and Custom at least $3,000. Standard has no ads.'),
 ('How does the 60-second promise work?', 'Standard sends a text within 60 seconds of a missed call. The promise covers calls from mobile numbers, because landlines can’t get texts. If fewer than 95 out of 100 of those calls get a text in time, that month is free.'),
 ('How does the Premium lead promise work?', 'Before we start, we agree on a number of qualified leads for your trade and ad budget. If you don’t have that number after 90 days, you pay no monthly fee until you do. Your ad budget has to keep running during that time.'),
 ('Are there limits on calls and texts?', 'Yes. Each plan includes a set number of AI call minutes and texts, which we agree on before you start. Anything above that is billed at cost, with nothing added on top.'),
 ('What counts as a qualified lead?', 'A qualified lead is someone who asked for a quote, needs a service you offer, is in your area and gave a real phone number.'),
 ('Can I cancel?', 'Yes. Standard is month to month, so you can cancel anytime. Premium and Custom start with 90 days, then run month to month.'),
 ('Who owns the website?', 'Your domain, your content and your leads are always yours. The website is yours after 6 paid months. If you leave earlier, you can buy it for $497.'),
 ('What do SEO and AEO basics include?', 'SEO basics means every page is set up around your main service and city, your Google Business Profile is set up, and the site is submitted to Google. AEO means the pages answer questions clearly, so tools like ChatGPT can use them. Nobody can promise a ranking.'),
 ('How long does SEO take to bring customers?', 'SEO usually takes 6 to 12 months to bring steady results from Google, depending on your market and competition. That is why Standard also includes tools that work right away, such as missed call text back and review requests.'),
 ('I already have a website. Can I still use a plan?', 'Yes. On a free call we look at your current site. If it works well, I connect it. If it’s holding you back, the new website is included in your plan.'),
]
TICK = '<svg class="cmp__y" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" role="img" aria-label="Included"><path d="M5 12l5 5L20 7"/></svg>'
NO = '<span class="cmp__n" role="img" aria-label="Not included"></span>'
cell = lambda v: TICK if v is True else NO if v is False else e(v)
rows = ''
for r in COMPARE:
    if r[1] is None: rows += f'<tr class="cmp__g"><th colspan="4" scope="colgroup">{e(r[0])}</th></tr>'
    else: rows += f'<tr><th scope="row">{e(r[0])}</th>' + ''.join(f'<td>{cell(v)}</td>' for v in r[1:]) + '</tr>'
steps = ''.join(f'<li{" class=" + chr(34) + c + chr(34) if c else ""}><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b, c in STEPS)
faq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(FAQ))
offer = lambda p: {"@type": "Offer", "name": p['name'], "description": p['line'], "priceCurrency": "USD",
   "priceSpecification": {"@type": "UnitPriceSpecification", ("minPrice" if p['pre'] else "price"): p['price'], "priceCurrency": "USD", "unitText": "month"}}
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebPage", "name": "Pricing", "url": url, "description": DESC},
  {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": U}, {"@type": "ListItem", "position": 2, "name": "Pricing", "item": url}]},
  {"@type": "Service", "name": "Website, AI receptionist and lead generation for service businesses", "provider": A.person, "areaServed": "US", "offers": [offer(p) for p in plans.PLANS]},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
CSS = """.wrap.pz{max-width:none;width:min(90%,1296px);padding:54px 0 90px;--red:#ed1825;--red-text:#ff5a63}
.pz h2,.pzh h1{font-family:var(--display);font-stretch:112%;font-weight:800;letter-spacing:-.035em;text-wrap:balance}
.pzh{text-align:center}.pzh h1{font-size:clamp(36px,5.4vw,78px);line-height:1.02;letter-spacing:-.045em}
.pzh h1 em,.pz h2 em{font-stretch:100%;font-weight:600;color:#dedee0;background:linear-gradient(#ed1825,#ed1825) 0 100%/100% .085em no-repeat;padding-bottom:.07em}
.pzh .lead{margin-left:auto;margin-right:auto}
.pz .fplan a.btn{box-sizing:border-box;display:flex;align-items:center;justify-content:center;min-height:54px;border-radius:99px;text-align:center}
.pz .fplan .btn--ghost{background:none;border:1px solid #ffffff3d;color:#fff}.pz .fplan .btn--ghost:hover{border-color:#fff}
.pz .fplan .btn--w{background:#fff;color:#111}
.pz__sec{margin:clamp(84px,9vw,130px) 0 0}.pz__sec>h2,.pzqa h2{font-size:clamp(30px,3.9vw,56px);line-height:1.06;margin:14px 0 38px}
.pzm{display:grid;grid-template-columns:1.15fr .85fr;border:1px solid #333;border-radius:36px;overflow:hidden;background:#131314}.pzm>div{padding:50px}
.pzm h2{font-size:clamp(27px,3vw,43px);line-height:1.08;margin:14px 0 28px}
.pzm__o{display:grid;gap:11px}.pzm__o button{font:inherit;font-weight:700;font-size:17px;text-align:left;color:#e2e2e5;padding:18px 24px;border-radius:18px;background:#1d1d1f;border:1px solid #ffffff1f;cursor:pointer}
.pzm__o button:hover{border-color:#fff}.pzm__o button[aria-pressed=true]{background:#fff;color:#111}
.pzm__r{background:radial-gradient(110% 110% at 90% 0,#ee1f2c,#b30f1a 55%,#7b0911);display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
.pzm__r small{font-weight:650;font-size:16px}.pzm__r b{font:850 clamp(46px,5.6vw,80px)/1 var(--display);letter-spacing:-.055em;margin:8px 0 12px}.pzm__r p{margin:0 0 26px;font-size:17px;line-height:1.5;color:#fff;min-height:3em}
.pzw{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:0 28px;border-radius:99px;background:#fff;color:#111;font-weight:750;font-size:16px;text-decoration:none;border:0;cursor:pointer;font-family:inherit}.pzw:hover{background:#f1f1f2}
.cmp{width:100%;border-collapse:separate;border-spacing:0;font-size:16px}
.cmp th,.cmp td{padding:15px 16px;text-align:center;border-bottom:1px solid #ffffff14;color:#e6e6e9;font-weight:600}
.cmp tbody th[scope=row]{text-align:left;padding-left:4px;font-weight:550;color:#dedee2}
.cmp thead th{font:800 23px/1.1 var(--display);letter-spacing:-.03em;color:#fff;padding:24px 14px 20px;width:19%}.cmp thead small{display:block;font:600 14.5px/1.3 'Plus Jakarta Sans',sans-serif;letter-spacing:0;color:#c4c4c9;margin-top:6px}
.cmp tr>:nth-child(3){background:#ed18251f}.cmp thead th:nth-child(3){background:#d3121f;border-radius:22px 22px 0 0}.cmp thead th:nth-child(3) small{color:#fff}
.cmp .cmp__g th{background:none;text-align:left;padding:34px 4px 12px;color:var(--red-text);font-weight:750}
.cmp__y{width:21px;height:21px;color:var(--red-text);vertical-align:middle}.cmp__n{display:inline-block;width:12px;height:2px;background:#6b6b70;vertical-align:middle}
.cmp-tabs{display:none}
.tl{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.tl li{padding:28px 24px 30px;border-radius:26px;background:#141415;border:1px solid #2d2d30}
.tl b{display:block;font:790 24px/1.15 var(--display);letter-spacing:-.035em;color:#fff;margin-bottom:10px}.tl span{color:#c2c2c7;font-size:16px;line-height:1.5}.tl .r{background:radial-gradient(120% 120% at 90% 0,#ee1f2c,#a30d17);border-color:#ff5a63}.tl .r span{color:#fff}
.pzqa{display:grid;grid-template-columns:.75fr 1.25fr;gap:7%}
.pzqa details{border-top:1px solid #ffffff24;padding:21px 0}.pzqa details:last-child{border-bottom:1px solid #ffffff24}.pzqa summary{display:flex;justify-content:space-between;gap:20px;font-weight:700;font-size:18px;color:#fff;cursor:pointer;list-style:none}.pzqa summary::-webkit-details-marker{display:none}
.pzqa summary::after{content:"+";color:var(--red-text);font-size:24px;line-height:1}.pzqa details[open] summary::after{content:"\\2212"}.pzqa p{color:#c6c6cb;margin:12px 0 0;line-height:1.65;max-width:40em}
.pzh .pc__vid{display:inline-flex;align-items:center;gap:10px;min-height:48px;margin-top:8px;padding:0 22px;border-radius:99px;background:none;border:1px solid #ffffff4d;color:#fff;font:inherit;font-weight:700;font-size:16px;cursor:pointer}.pzh .pc__vid:hover{border-color:#fff}.pzh .pc__vid svg{width:13px;height:13px}
.vm{position:fixed;inset:0;z-index:200;display:none;align-items:center;justify-content:center;padding:20px;background:rgba(0,0,0,.82)}.vm.on{display:flex}
.vm__box{position:relative;width:min(960px,100%);aspect-ratio:16/9;border-radius:18px;background:#000}.vm__box iframe{width:100%;height:100%;border:0;border-radius:18px}
.vm__x{position:absolute;top:-52px;right:0;width:44px;height:44px;border-radius:50%;border:1px solid #666;background:#111;color:#fff;font-size:20px;cursor:pointer}
@media (max-width:980px){.tl{grid-template-columns:1fr 1fr}.pzm,.pzqa{grid-template-columns:1fr}.pzm>div{padding:32px 24px}.pzqa h2{margin-bottom:22px}}
@media (max-width:760px){
 .cmp-tabs{position:sticky;top:76px;z-index:5;display:flex;gap:4px;margin:0 0 10px;padding:5px;border:1px solid #333;border-radius:99px;background:#121212}
 .cmp-tabs button{flex:1;min-height:44px;border:0;border-radius:99px;background:none;color:#e0e0e3;font:inherit;font-size:14.5px;font-weight:700;cursor:pointer}.cmp-tabs button.on{background:#ed1825;color:#fff}
 .cmp thead{display:none}.cmp[data-p] tr>:nth-child(n+2){display:none}.cmp[data-p="1"] tr>:nth-child(2),.cmp[data-p="2"] tr>:nth-child(3),.cmp[data-p="3"] tr>:nth-child(4){display:table-cell;width:38%;background:none}
 .cmp th,.cmp td{padding:14px 6px}.cmp td{text-align:right}
}
@media (max-width:560px){.tl{grid-template-columns:1fr}}
"""
VSCRIPT = """<script>
(function(){
  var vm=document.getElementById('vm'),pl=document.getElementById('vmPlayer'),last=null;
  function close(){vm.classList.remove('on');pl.innerHTML='';if(last)last.focus()}
  document.querySelectorAll('.pc__vid').forEach(function(b){b.addEventListener('click',function(){
    last=b;pl.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+encodeURIComponent(b.dataset.vid)+'?autoplay=1&rel=0" title="'+b.dataset.title+'" allow="autoplay; encrypted-media; picture-in-picture" allowfullscreen></iframe>';
    vm.classList.add('on');vm.querySelector('.vm__x').focus();(window.gtag&&gtag('event','plan_video_play',{plan:b.dataset.title}));
  })});
  vm.addEventListener('click',function(e){if(e.target===vm||e.target.classList.contains('vm__x'))close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&vm.classList.contains('on'))close()});
  var cmp=document.querySelector('.cmp');   // phones: the comparison shows one plan at a time
  document.querySelectorAll('.cmp-tabs button').forEach(function(b,i,all){b.addEventListener('click',function(){cmp.dataset.p=b.dataset.p;all.forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)})})});
  var T=[['Standard','An AI receptionist answers your calls 24/7, and every lead lands in one inbox.'],['Premium','Ads bring new leads, and automatic follow-up runs for 14 days.'],['Custom','Both ad platforms, full SEO and AI that texts and chats back.']];
  var mb=document.querySelectorAll('.pzm__o button');
  mb.forEach(function(b,i){b.addEventListener('click',function(){mb.forEach(function(x){x.setAttribute('aria-pressed',x===b)});document.getElementById('pzmN').textContent=T[i][0];document.getElementById('pzmT').textContent=T[i][1]})});
  document.querySelectorAll('[data-plan-cta]').forEach(function(a){a.addEventListener('click',function(){(window.gtag&&gtag('event','plan_cta',{plan:a.dataset.planCta}))})});
})();
</script>"""
page = A.head(TITLE, DESC, url, 'Pricing: simple plans that bring you business', f'{U}images/og/pricing.png', ld, CSS, '../').replace('</head>', '<link rel="stylesheet" href="../assets/plans.css?v=3">\n</head>', 1) + f"""
<section class="hero"><div class="wrap pzh">
  <nav class="crumbs" aria-label="Breadcrumb" style="justify-content:center"><a href="../">Home</a><span>/</span>Pricing</nav>
  <h1>Simple plans that <em>bring you business</em></h1>
  <p class="lead">Start at $297 a month with a 24/7 AI receptionist and no setup fee. Move up when you want more leads.</p>
  <button type="button" class="pc__vid" data-vid="CI87I9J2kJg" data-title="Aftab intro"><svg viewBox="0 0 14 16" fill="currentColor" aria-hidden="true"><path d="M0 0L14 8L0 16Z"/></svg>Watch my intro</button>
</div></section>

<main class="wrap pz">
{plans.cards('../#book', '', 'h2')}

<section class="pz__sec" aria-labelledby="pickH"><div class="pzm"><div>
  <div class="kicker">Not sure?</div>
  <h2 id="pickH">What do you need <em>right now?</em></h2>
  <div class="pzm__o" role="group" aria-label="What do you need right now?"><button type="button" aria-pressed="false">Stop losing the leads I already get</button><button type="button" aria-pressed="true">Bring in new leads</button><button type="button" aria-pressed="false">Someone to run the whole system</button></div></div>
  <div class="pzm__r" aria-live="polite"><small>Your plan</small><b id="pzmN">Premium</b><p id="pzmT">Ads bring new leads, and automatic follow-up runs for 14 days.</p><a class="pzw" href="../#book">Book a free call</a></div></div>
</section>

<section class="pz__sec" aria-labelledby="cmpH">
  <div class="kicker">Compare</div>
  <h2 id="cmpH">Everything <em>in each plan</em></h2>
  <div class="cmp-tabs" role="group" aria-label="Show one plan"><button type="button" data-p="1" aria-pressed="false">Standard</button><button type="button" data-p="2" aria-pressed="true" class="on">Premium</button><button type="button" data-p="3" aria-pressed="false">Custom</button></div>
  <table class="cmp" data-p="2">
    <thead><tr><td></td>{''.join(f'<th scope="col">{p["name"]}<small>{p["pre"]} ${p["price"]:,} a month</small></th>' for p in plans.PLANS)}</tr></thead>
    <tbody>{rows}</tbody>
  </table>
  <p style="color:var(--soft);margin:24px 0 0">Only need your phone answered? See <a href="../blog/ai-receptionist-cost/">what an AI receptionist costs</a> on its own.</p>
</section>

<section class="pz__sec" aria-labelledby="tlH">
  <div class="kicker">What to expect</div>
  <h2 id="tlH">Your first <em>90 days and after</em></h2>
  <ol class="tl">{steps}</ol>
</section>

<section class="pz__sec pzqa" aria-labelledby="pfH">
  <div><div class="kicker">Questions</div><h2 id="pfH">Before <em>you pick</em></h2></div>
  <div>{faq}</div>
</section>

</main>

{chrome.footer('../')}
<div class="vm" id="vm" role="dialog" aria-modal="true" aria-label="Intro video"><div class="vm__box"><button type="button" class="vm__x" aria-label="Close video">×</button><div id="vmPlayer" style="height:100%"></div></div></div>
{VSCRIPT}
</body>
</html>
"""
os.makedirs(f'{ROOT}/pricing', exist_ok=True)
open(f'{ROOT}/pricing/index.html', 'w').write(page)
# homepage cards
home = open(f'{ROOT}/index.html').read()
home, k = re.subn(r'<!-- plans -->.*?<!-- /plans -->', lambda m: '<!-- plans -->' + plans.cards('https://cal.com/aftab-ahmed-4rjr3m/30min', ' target="_blank" rel="noopener"') + '<!-- /plans -->', home, flags=re.S)
assert k == 1, 'homepage plan markers missing'
open(f'{ROOT}/index.html', 'w').write(home)
print('built pricing', len(TITLE), len(DESC))
