# Builds tools/automation-quiz/index.html ("What should you automate first?"). Shell, head and CSS come from
# gen_tool_aicost.py (importing it also rebuilds the AI receptionist calculator and the tools hub).
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome
import gen_tool_aicost as A
U, ROOT = A.U, A.ROOT
SLUG = 'automation-quiz'
url = f'{U}tools/{SLUG}/'
TITLE = 'What Should You Automate First? Free Small Business Quiz'
DESC = 'What should you automate in your business first? Answer 7 quick questions and this free quiz ranks missed calls, follow-up, no-shows, ads and busywork for you.'
# Problems: m = missed calls, f = slow follow-up, n = no-shows, a = ads, b = busywork
PROB = {
 'm': ('Missed calls', 'Answer every call', '../../solutions/missed-calls/', 'Calls that go to voicemail are the most expensive leak, because a caller with a problem rings the next business straight away. Start with a missed-call text back, then an AI receptionist for after hours.', '../missed-call-calculator/', 'Missed call cost calculator'),
 'f': ('Slow lead follow-up', 'Reply to every lead in minutes', '../../solutions/lead-follow-up/', 'Leads from forms and ads are going cold before anyone replies. Start with an instant first text and email for every new lead, then a short follow-up sequence for the ones who go quiet.', '../speed-to-lead-calculator/', 'Speed to lead calculator'),
 'n': ('No-shows', 'Cut no-shows', '../../solutions/no-shows/', 'Booked appointments are slipping away. Start with text reminders that ask for a reply to confirm, plus an easy way to reschedule so a cancellation becomes a new booking instead of an empty slot.', '../no-show-cost-calculator/', 'No-show cost calculator'),
 'a': ('Ads that don’t convert', 'Make your ads pay', '../../solutions/ads-not-converting/', 'You are paying for clicks without knowing which ones turn into customers. Start with call and form tracking, then fix the offer, the landing page and how fast those leads get a reply.', '../google-ads-budget-calculator/', 'Google Ads budget calculator'),
 'b': ('Busywork', 'Automate the admin', '../../solutions/busywork/', 'Repeat admin is eating the hours you need for customers. Start with the task you do most often by hand, such as intake forms, copying details between apps or asking for reviews.', '../', 'All free tools')}
ORDER = 'mfnab'   # tie-break: the fix that usually pays back fastest comes first
# Questions: (id, question, hint, [(answer, {problem: points}), ...])
QS = [
 ('ind', 'What kind of business do you run?', 'Sets a small starting weight for problems common in your field.', [
   ('Dental, medical or chiropractic', {'n': 1}), ('HVAC, plumbing or home services', {'m': 1}), ('Law firm', {'f': 1}),
   ('Med spa or salon', {'n': 1}), ('Real estate or insurance', {'f': 1}), ('Other local service business', {})]),
 ('calls', 'When the phone rings and nobody can pick up, what happens?', '', [
   ('It goes to voicemail and we call back when we can', {'m': 3}), ('Someone calls back within an hour or two', {'m': 2}),
   ('Every call is answered or returned within minutes', {}), ('We get very few phone calls', {'f': 1})]),
 ('reply', 'How fast does a new web form or ad lead get a first reply?', '', [
   ('Within 5 minutes, day or night', {}), ('Within an hour during business hours', {'f': 1}),
   ('Later the same day', {'f': 2}), ('The next day or later, or I’m not sure', {'f': 3})]),
 ('nurture', 'What happens to leads who don’t book on the first contact?', '', [
   ('They get an automatic follow-up sequence', {}), ('We follow up once or twice by hand', {'f': 2}), ('Usually nothing', {'f': 3})]),
 ('noshow', 'How often do customers miss booked appointments?', '', [
   ('We don’t book appointments', {}), ('Rarely, less than 1 in 20', {}),
   ('About 1 in 10', {'n': 2}), ('More than 1 in 10, or I don’t know', {'n': 3})]),
 ('ads', 'Do you run paid ads on Google or Facebook?', '', [
   ('No', {}), ('Yes, and I know my cost per customer', {}),
   ('Yes, but I’m not sure what they bring in', {'a': 2}), ('Yes, we get clicks but few calls or bookings', {'a': 3})]),
 ('admin', 'How many hours a week go on repeat admin (copying details, reminders, intake forms, review requests)?', '', [
   ('Less than 2 hours', {}), ('2 to 5 hours', {'b': 1}), ('5 to 10 hours', {'b': 2}), ('More than 10 hours', {'b': 3})])]
FAQ = [
 ('What should a small business automate first?',
  'A small business should automate first the task that loses it the most customers, which is usually answering missed calls or replying to new leads. Those fixes sit closest to revenue, follow clear rules and repeat every day, so they pay back faster than automating internal admin.'),
 ('How does the automation quiz decide my first fix?',
  'The automation quiz gives points to five problems (missed calls, slow follow-up, no-shows, ads and busywork) based on your seven answers. The problem with the most points is your first fix. A tie goes to the fix that usually pays back fastest, starting with missed calls.'),
 ('What business processes can be automated in a service business?',
  'Service businesses can automate replies to missed calls, the first text and email to new leads, follow-up for quiet leads, appointment reminders and rescheduling, review requests, intake forms and copying customer details between apps. Quotes, advice and sensitive decisions should stay with a person.'),
 ('Do I need new software to automate my business?',
  'Most automation for a small business works with the phone system, calendar and CRM you already have, connected through an automation platform. New software is only worth it when your current tools cannot send texts or keep every lead in one place.'),
 ('Is the automation quiz free and does it save my answers?',
  'The automation quiz is free and your answers stay in your browser. Nothing is sent anywhere unless you choose to email yourself the result, and the share link only contains your answer choices.')]
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebApplication", "name": "What should you automate first? (quiz)", "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
   "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": DESC, "author": A.person},
  {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": U},
    {"@type": "ListItem", "position": 2, "name": "Free tools", "item": f"{U}tools/"},
    {"@type": "ListItem", "position": 3, "name": "Automation quiz", "item": url}]},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
CSS = A.CSS + '''
.qz .ac{grid-template-columns:1fr}.qz .ac__out{position:static}
.qz fieldset{border:0;margin:0 0 22px;padding:0}.qz fieldset:last-child{margin-bottom:0}
.qz legend{font-weight:700;color:#fff;font-size:15.5px;line-height:1.45;margin-bottom:10px;padding:0}
.qz legend small{display:block;color:var(--muted);font-weight:400;font-size:13.5px}
.qz legend i{font-style:normal;color:var(--red-text);margin-right:6px}
.qz__o{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:8px}
.qz__o label{display:flex;gap:10px;align-items:flex-start;padding:11px 13px;border:1px solid #333;border-radius:12px;background:#0d0d0d;cursor:pointer;font-size:14.5px;line-height:1.4;color:var(--soft);transition:border-color .2s,background-color .2s}
.qz__o label:hover{border-color:#555}
.qz__o input{accent-color:var(--red);margin:2px 0 0;flex:none;width:16px;height:16px}
.qz__o label:has(input:checked){border-color:var(--red);background:rgba(224,17,25,.08);color:#fff}
.qz__o label:has(input:focus-visible){outline:2px solid #fff;outline-offset:2px}
.qz__prog{font-size:13.5px;color:var(--muted)}
.qz__bars{display:grid;gap:9px}
.qz__bar{display:grid;grid-template-columns:minmax(0,9.5em) 1fr 1.6em;gap:10px;align-items:center;font-size:14px;color:var(--soft)}
.qz__bar span:nth-child(2){height:8px;border-radius:9px;background:#2a2a2a;overflow:hidden}
.qz__bar span:nth-child(2)>i{display:block;height:100%;width:0;background:var(--red);border-radius:9px;transition:width .4s}
.qz__bar b{text-align:right;color:#fff}
.qz__bar.top{color:#fff;font-weight:700}
.qz__first{font-family:var(--display);font-size:28px;line-height:1.15;color:#fff;margin:2px 0 0}
.qz__why{margin:0;color:var(--soft);font-size:15px}
'''
faq_html = ''.join(f'  <h3>{q}</h3>\n  <p>{a}</p>\n' for q, a in FAQ)
def fieldset(n, q):
    qid, text, hint, opts = q
    o = ''.join(f'<label><input type="radio" name="{qid}" value="{i}">{t}</label>' for i, (t, _) in enumerate(opts))
    h = f'<small>{hint}</small>' if hint else ''
    return f'<fieldset><legend><i>{n}.</i>{text}{h}</legend><div class="qz__o">{o}</div></fieldset>'
qhtml = '\n      '.join(fieldset(i + 1, q) for i, q in enumerate(QS))
pts = json.dumps([[p for _, p in q[3]] for q in QS])
qids = json.dumps([q[0] for q in QS])
probs = json.dumps({k: list(v) for k, v in PROB.items()})
HBR = 'https://hbr.org/2011/03/the-short-life-of-online-sales-leads'
page = A.head(TITLE, DESC, url, 'What should you automate first? Free quiz for small businesses', f'{U}images/og/{SLUG}.png', ld, CSS, '../../') + f'''
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a><span>/</span><a href="../">Free tools</a><span>/</span>Automation quiz</nav>
  <div class="kicker">Free quiz · For US service businesses</div>
  <h1>What should you automate first?</h1>
  <p class="lead">Not sure what to automate in your business? This free quiz for small businesses asks 7 quick questions about your calls, leads, appointments, ads and admin, then ranks the five most common problems and tells you which one to fix first, with a link to how to fix it.</p>
</div></section>

<article class="qz">
  <div class="ac" id="ac">
    <form class="ac__in" id="qzForm" onsubmit="return false">
      {qhtml}
    </form>
    <div class="ac__out" aria-live="polite">
      <div class="ac__k">Your first thing to automate</div>
      <div class="qz__prog" id="qzProg"></div>
      <p class="qz__first" id="qzFirst">Answer the questions above</p>
      <p class="qz__why" id="qzWhy">Your result updates as you answer. Nothing is sent anywhere.</p>
      <div class="qz__bars" id="qzBars"></div>
      <div class="ac__for" id="qzFor">Score: each answer adds 0 to 3 points to one of the five problems. Highest score is your first fix; a tie goes to the fix that usually pays back fastest.</div>
      <div class="ac__btns"><a class="btn" href="../../services/ai-automation/" id="qzGo">See how to fix it →</a><button type="button" class="btn ac__ghost" id="qzCopy">Copy link to this result</button></div>
      <form class="lead ac__lead" data-lead="tool-{SLUG}" data-ok="Thanks! I’ll email your result and a short plan within one business day.">
        <b style="color:#fff;font-size:15px">Email me this result and a plan</b>
        <input name="name" placeholder="First name" autocomplete="given-name" aria-label="First name">
        <input type="email" name="email" required placeholder="Email address" autocomplete="email" aria-label="Email address">
        <input name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn ac__ghost" type="submit">Send me a plan</button>
        <p class="lead__msg" aria-live="polite"></p>
      </form>
      <a href="../../#book" id="qzBook" style="color:var(--red-text);font-weight:700;font-size:14.5px">Or talk it through on a free 30-minute call&nbsp;→</a>
    </div>
  </div>

  <h2 id="how">How do you decide what to automate first in a small business?</h2>
  <p>What to automate first in a small business depends on where you lose the most customers, not on which software is popular. The best first automation follows a clear rule, happens every day and sits close to revenue. For most service businesses that means answering missed calls or replying to new leads, long before automating invoices or internal reports.</p>
  <p>A simple test: if a task disappeared tomorrow, would you lose customers or just time? Automate the tasks that lose customers first, then the ones that only cost time.</p>

  <h2 id="score">How does the automation quiz score your answers?</h2>
  <p>The automation quiz gives each of five problems a score: missed calls, slow lead follow-up, no-shows, ads that don't convert and busywork. Every answer adds 0 to 3 points to one problem, depending on how much that answer usually costs a business. Your industry adds 1 point to the problem most common in your field.</p>
  <p><strong>First fix = the problem with the most points.</strong> When two problems tie, the quiz picks the one that usually pays back fastest, in this order: missed calls, follow-up, no-shows, ads, busywork.</p>
  <p>A worked example with hypothetical answers: an HVAC company (missed calls +1) lets unanswered calls go to voicemail (+3), replies to web forms later the same day (follow-up +2), never follows up again (+3) and spends 2 to 5 hours on admin (+1). Follow-up scores 5, missed calls 4 and busywork 1, so the first fix is lead follow-up, with missed calls a close second. In practice both are often set up together, because a missed-call text back is the first step of a follow-up system.</p>

  <h2 id="examples">What do typical results look like?</h2>
  <p>Example businesses to show how the answers lead to a result. They are illustrations, not real clients:</p>
  <div class="tw"><table class="wrap cols3">
    <tr><th>Business (example)</th><th>What the answers show</th><th>First fix</th></tr>
    <tr><td>Plumbing company, owner on jobs all day</td><td>Calls go to voicemail, forms answered in the evening</td><td>Missed calls</td></tr>
    <tr><td>Dental practice with a busy front desk</td><td>Calls answered, but more than 1 in 10 patients miss visits</td><td>No-shows</td></tr>
    <tr><td>Real estate agent buying portal leads</td><td>Replies the next day, no follow-up after the first try</td><td>Lead follow-up</td></tr>
    <tr><td>Med spa running Facebook ads</td><td>Plenty of clicks, few bookings, cost per customer unknown</td><td>Ads that don't convert</td></tr>
  </table></div>

  <h2 id="results">What does each quiz result mean?</h2>
  <ul>
    <li><strong>Missed calls:</strong> callers who reach voicemail often ring the next business on the list. Start with a missed-call text back. See <a href="../../solutions/missed-calls/">how to stop missing calls</a> and the <a href="../missed-call-calculator/">missed call cost calculator</a>.</li>
    <li><strong>Slow lead follow-up:</strong> a widely cited <a href="{HBR}" rel="noopener">Harvard Business Review study</a> found that companies that tried to contact a web lead within an hour were far more likely to qualify it than those that waited longer. See <a href="../../solutions/lead-follow-up/">automated lead follow-up</a> and my guide to <a href="../../blog/speed-to-lead/">speed to lead</a>.</li>
    <li><strong>No-shows:</strong> reminders that ask for a reply, plus easy rescheduling, turn many missed visits into kept or moved ones. See <a href="../../solutions/no-shows/">how to reduce no-shows</a>.</li>
    <li><strong>Ads that don't convert:</strong> without call and form tracking you cannot tell which ads bring customers. See <a href="../../solutions/ads-not-converting/">fixing ads that don't convert</a>.</li>
    <li><strong>Busywork:</strong> intake forms, review requests and copying details between apps are easy wins once the customer-facing leaks are fixed. See <a href="../../solutions/busywork/">automating busywork</a>.</li>
  </ul>

  <h2 id="industry">What do businesses in different industries usually automate first?</h2>
  <ul>
    <li><strong>Home services:</strong> owners and techs are on jobs, so missed calls usually come first. See <a href="../../industries/home-services/">home service businesses</a>.</li>
    <li><strong>Dental, medical and med spas:</strong> calls are often covered by a front desk, so no-shows and reminders tend to matter more. See <a href="../../industries/dental/">dental practices</a> and <a href="../../industries/med-spa/">med spas</a>.</li>
    <li><strong>Law firms:</strong> intake speed decides which firm a client signs with. See <a href="../../industries/law/">law firms</a>.</li>
    <li><strong>Real estate and insurance:</strong> leads come from many sources and take weeks to decide, so follow-up comes first. See <a href="../../industries/real-estate/">real estate</a> and <a href="../../industries/insurance/">insurance agencies</a>.</li>
  </ul>

  <h2 id="faq">FAQ</h2>
{faq_html}
  <div class="sources"><b>Sources and further reading</b><ul>
    <li><a href="{HBR}" rel="noopener">Harvard Business Review: The Short Life of Online Sales Leads (2011)</a></li>
  </ul></div>

  <div class="related"><b>Related tools and guides</b><ul>
    <li><a href="../missed-call-calculator/">Missed call cost calculator</a></li>
    <li><a href="../speed-to-lead-calculator/">Speed to lead calculator</a></li>
    <li><a href="../../blog/what-to-automate-first-small-business/">What to automate first in a service business: a simple way to decide</a></li>
    <li><a href="../../blog/automated-lead-follow-up/">Automated lead follow-up: how it works</a></li>
    <li><a href="../../services/ai-automation/">AI automation for service businesses</a></li>
    <li><a href="../../pricing/">Plans and pricing</a></li>
    <li><a href="../">All free tools</a></li>
  </ul></div>

  <div class="cta">
    <h2>Want your first automation set up for you?</h2>
    <p>Book a free 30-minute call. Bring your quiz result, and I'll show you how the fix would work with the tools you already use.</p>
    <a class="btn" href="../../#book">Book a free call →</a>
  </div>
</article>

{chrome.footer('../../')}
<script>
(function(){{
  var Q={qids},PTS={pts},PROB={probs},ORDER='{ORDER}'.split(''),used=false;
  var $=function(i){{return document.getElementById(i)}},form=$('qzForm');
  $('qzBars').innerHTML=ORDER.map(function(k){{return '<div class="qz__bar" data-k="'+k+'"><span>'+PROB[k][0]+'</span><span><i></i></span><b>0</b></div>'}}).join('');
  function ans(){{return Q.map(function(q){{var c=form.querySelector('input[name="'+q+'"]:checked');return c?+c.value:-1}})}}
  function score(a){{var s={{}};ORDER.forEach(function(k){{s[k]=0}});a.forEach(function(x,i){{if(x<0)return;var p=PTS[i][x];for(var k in p)s[k]+=p[k]}});return s}}
  function update(){{
    var a=ans(),n=a.filter(function(x){{return x>=0}}).length,s=score(a),best=ORDER.slice().sort(function(x,y){{return s[y]-s[x]||ORDER.indexOf(x)-ORDER.indexOf(y)}}),top=best[0],max=Math.max(6,s[top]);
    $('qzProg').textContent=n+' of '+Q.length+' answered';
    [].forEach.call(document.querySelectorAll('.qz__bar'),function(el){{var k=el.dataset.k;el.querySelector('i').style.width=(s[k]/max*100)+'%';el.querySelector('b').textContent=s[k];el.classList.toggle('top',n>0&&k===top&&s[k]>0)}});
    var p=PROB[top];
    if(!n){{$('qzFirst').textContent='Answer the questions above';$('qzWhy').textContent='Your result updates as you answer. Nothing is sent anywhere.';$('qzGo').href='../../services/ai-automation/';$('qzGo').setAttribute('aria-label','See how to fix it');return}}
    if(s[top]===0){{$('qzFirst').textContent='No big leak so far';$('qzWhy').textContent='Your answers so far show no major problem. Keep going, or look at busywork next: it is the easiest place to save hours once customers are covered.';$('qzGo').href='../../solutions/busywork/';return}}
    $('qzFirst').textContent=p[1]+(n<Q.length?' (so far)':'');
    $('qzWhy').innerHTML=p[3]+' <a href="'+p[4]+'" style="color:var(--red-text)">'+p[5]+'&nbsp;→</a>';
    $('qzGo').href=p[2];$('qzGo').setAttribute('aria-label','See how to fix '+p[0].toLowerCase());
    $('qzFor').textContent='Your scores: '+best.map(function(k){{return PROB[k][0]+' '+s[k]}}).join(', ')+'. Highest score is your first fix; a tie goes to the fix that usually pays back fastest.';
  }}
  form.addEventListener('change',function(){{if(!used){{used=true;(window.gtag&&gtag('event','tool_used',{{tool:'{SLUG}'}}))}}update()}});
  function link(){{return location.origin+location.pathname+'?a='+ans().map(function(x){{return x<0?'x':x}}).join('')}}
  $('qzCopy').addEventListener('click',function(){{var b=this,u=link(),h=b.__h||(b.__h=b.innerHTML),done=function(){{b.textContent='Link copied';setTimeout(function(){{b.innerHTML=h}},1800)}};
    (window.gtag&&gtag('event','tool_result_shared',{{tool:'{SLUG}'}}));
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(done,function(){{prompt('Copy this link',u)}});else prompt('Copy this link',u)}});
  $('qzGo').addEventListener('click',function(){{(window.gtag&&gtag('event','calculator_cta',{{tool:'{SLUG}',result:$('qzFirst').textContent}}))}});
  var lf=document.querySelector('.ac__lead');if(lf)lf.leadExtra=function(){{var a=ans(),s=score(a);return 'Answers: '+Q.map(function(q,i){{var c=form.querySelector('input[name="'+q+'"]:checked');return q+'='+(c?c.parentNode.textContent:'-')}}).join('; ')+'; scores: '+ORDER.map(function(k){{return PROB[k][0]+' '+s[k]}}).join(', ')+'; first fix: '+$('qzFirst').textContent}};
  // answers shared in the link (?a=0123012, x = not answered)
  var q=new URLSearchParams(location.search).get('a');if(q)q.split('').forEach(function(c,i){{if(i<Q.length&&/\\d/.test(c)){{var r=form.querySelector('input[name="'+Q[i]+'"][value="'+c+'"]');if(r)r.checked=true}}}});
  update();
}})();
</script>
<script src="../../blog/lead.js" defer></script>
</body>
</html>
'''
os.makedirs(f'{ROOT}/tools/{SLUG}', exist_ok=True)
open(f'{ROOT}/tools/{SLUG}/index.html', 'w').write(page)
print('built', SLUG, len(TITLE), len(DESC))
