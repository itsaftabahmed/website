# Builds tools/google-ads-budget-calculator/index.html. Shell, head and CSS come from gen_tool_aicost.py
# (importing it also rebuilds the AI receptionist calculator and the tools hub).
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome
import gen_tool_aicost as A
U, ROOT = A.U, A.ROOT
SLUG = 'google-ads-budget-calculator'
url = f'{U}tools/{SLUG}/'
TITLE = 'Google Ads Budget Calculator for Small Business (Free)'
DESC = 'Free Google Ads budget calculator for small businesses: enter the customers you want, close rate, conversion rate and cost per click to get your monthly budget.'
FAQ = [
 ('How do you calculate a Google Ads budget?',
  'A Google Ads budget is calculated backwards from the customers you want. Divide your customer goal by your close rate to get the leads you need, divide the leads by your conversion rate to get the clicks you need, then multiply the clicks by your average cost per click. Divide the monthly budget by 30.4 to get the average daily budget to enter in Google Ads.'),
 ('How much should a small business spend on Google Ads per month?',
  'A small business should spend on Google Ads whatever its customer goal and cost per click require, as long as the cost per customer stays below what a customer is worth. Many local service businesses start with a test budget they can keep running for two to three months, then raise it once they know their real cost per customer.'),
 ('Can Google Ads spend more than my daily budget?',
  'Google Ads can spend up to twice your average daily budget on a single day, but for most campaigns it will not charge more than 30.4 times the daily budget in a month. Google credits you if overdelivery pushes costs past that monthly limit.'),
 ('Where do I find my cost per click?',
  'Your cost per click is in the Avg. CPC column of your Google Ads campaigns. If you have not run ads yet, Keyword Planner shows a low and high top-of-page bid range for each keyword in your area, which is a reasonable starting estimate.'),
 ('Are the numbers in the calculator real statistics?',
  'No. The starting values in the Google Ads budget calculator are examples so the math is easy to follow. Replace them with your own close rate, conversion rate and cost per click.')]
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebApplication", "name": "Google Ads Budget Calculator", "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
   "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": DESC, "author": A.person},
  {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": U},
    {"@type": "ListItem", "position": 2, "name": "Free tools", "item": f"{U}tools/"},
    {"@type": "ListItem", "position": 3, "name": "Google Ads budget calculator", "item": url}]},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
CSS = A.CSS
rng = lambda i, lab, mn, mx, st, note='': f'<div class="ac__f"><label for="{i}">{lab} <b id="{i}V"></b></label><input type="range" id="{i}" min="{mn}" max="{mx}" step="{st}">{note}</div>'
faq_html = ''.join(f'  <h3>{q}</h3>\n  <p>{a}</p>\n' for q, a in FAQ)
S1 = 'https://support.google.com/google-ads/answer/6385083'
S2 = 'https://support.google.com/google-ads/answer/3022575'
page = A.head(TITLE, DESC, url, 'Google Ads budget calculator for small businesses', f'{U}images/og/{SLUG}.png', ld, CSS, '../../') + f'''
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a><span>/</span><a href="../">Free tools</a><span>/</span>Google Ads budget calculator</nav>
  <div class="kicker">Free tool · For US small businesses</div>
  <h1>Google Ads budget calculator</h1>
  <p class="lead">How much should you spend on Google Ads? This free Google Ads budget calculator for small businesses works backwards from the new customers you want: enter your close rate, conversion rate and cost per click, and it shows the monthly budget, the daily budget to enter in Google Ads and what each customer costs.</p>
</div></section>

<article>
  <div class="ac" id="ac">
    <div class="ac__in">
      <div class="ac__f"><label for="gaInd">Your industry</label>
        <select id="gaInd">
          <option value="home">HVAC, plumbing &amp; home services</option>
          <option value="dental">Dental or medical practice</option>
          <option value="law">Law firm</option>
          <option value="medspa">Med spa or aesthetics</option>
          <option value="realestate">Real estate</option>
          <option value="insurance">Insurance agency</option>
          <option value="other">Other local service business</option>
        </select>
        <div class="ac__note">Sets example values. Replace them with your own.</div></div>
      {rng('gaCust', 'New customers you want a month', 1, 100, 1)}
      {rng('gaClose', 'Close rate (leads that become customers)', 1, 80, 1, '<div class="ac__note">Out of every 100 calls or forms, how many become paying customers.</div>')}
      {rng('gaConv', 'Conversion rate (clicks that become leads)', 1, 30, 0.5, '<div class="ac__note">Out of every 100 ad clicks, how many call or fill in a form.</div>')}
      <div class="ac__rates"><b>Your numbers</b><div class="ac__note">Example values. Use your own from Google Ads or Keyword Planner.</div>
        <div class="ac__g">
          {A.num('gaCpc', 'Average cost per click ($)', 8, 0.5)}
          {A.num('gaVal', 'What a customer is worth ($)', 900, 50)}
        </div></div>
    </div>
    <div class="ac__out" aria-live="polite">
      <div class="ac__k">Your Google Ads budget</div>
      <div class="ac__big"><span id="gaMonth">$0</span><small id="gaMonthL">a month</small></div>
      <div class="ac__rows">
        <div><span>Average daily budget</span><b id="gaDay"></b></div>
        <div><span>Clicks needed a month</span><b id="gaClicks"></b></div>
        <div><span>Leads needed a month</span><b id="gaLeads"></b></div>
        <div><span>Cost per lead</span><b id="gaCpl"></b></div>
        <div class="best"><span>Cost per customer</span><b id="gaCpa"></b></div>
        <div><span>Revenue from those customers</span><b id="gaRev"></b></div>
      </div>
      <div class="ac__for" id="gaFor"></div>
      <div class="ac__btns"><a class="btn" href="../../#book" id="gaBook">Plan my Google Ads on a free call →</a><button type="button" class="btn ac__ghost" id="gaCopy">Copy link to this result</button></div>
      <form class="lead ac__lead" data-lead="tool-{SLUG}" data-ok="Thanks! I’ll email your result and a short plan within one business day.">
        <b style="color:#fff;font-size:15px">Email me this result and a plan</b>
        <input name="name" placeholder="First name" autocomplete="given-name" aria-label="First name">
        <input type="email" name="email" required placeholder="Email address" autocomplete="email" aria-label="Email address">
        <input name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn ac__ghost" type="submit">Send me a plan</button>
        <p class="lead__msg" aria-live="polite"></p>
      </form>
      <a href="../../services/google-ads/" style="color:var(--red-text);font-weight:700;font-size:14.5px">See how I run Google Ads for local businesses&nbsp;→</a>
    </div>
  </div>

  <h2 id="how">How do you calculate a Google Ads budget?</h2>
  <p>A Google Ads budget for a small business is worked out backwards from the customers you want, not picked from a price list. Four numbers decide it: your customer goal, your close rate, your conversion rate and your average cost per click.</p>
  <p><strong>Monthly budget = customers ÷ close rate ÷ conversion rate × cost per click</strong>. Divide by 30.4 for the average daily budget you enter in Google Ads.</p>
  <p>A worked example with hypothetical numbers: an HVAC company wants 10 new customers a month, closes 40% of leads, turns 10% of clicks into calls or forms and pays $8 a click. It needs 10 ÷ 0.40 = 25 leads, 25 ÷ 0.10 = 250 clicks and 250 × $8 = $2,000 a month, about $66 a day. Each lead costs $80 and each customer $200. If a customer is worth $900, that is a healthy return; if a customer is worth $150, the same campaign loses money. For test budgets, scaling and a worked roofing example, see my guide on <a href="../../blog/google-ads-budget-small-business/">how much a small business should spend on Google Ads</a>.</p>

  <h2 id="scenarios">What does Google Ads cost at different goals?</h2>
  <p>Example scenarios to show the math. They are illustrations, not benchmarks for your market:</p>
  <div class="tw"><table>
    <tr><th>Business (example)</th><th>Customers</th><th>Close rate</th><th>Conversion rate</th><th>Cost per click</th><th>Monthly budget</th></tr>
    <tr><td>Plumbing company</td><td>8</td><td>50%</td><td>10%</td><td>$10</td><td>$1,600</td></tr>
    <tr><td>Dental practice</td><td>10</td><td>30%</td><td>8%</td><td>$6</td><td>$2,500</td></tr>
    <tr><td>Med spa</td><td>12</td><td>25%</td><td>8%</td><td>$4</td><td>$2,400</td></tr>
    <tr><td>Personal injury law firm</td><td>2</td><td>15%</td><td>6%</td><td>$40</td><td>$8,889</td></tr>
  </table></div>
  <p>The scenarios show why there is no single right budget: a law firm can need several times the budget of a plumber for far fewer customers and still come out ahead, because each case is worth so much more.</p>

  <h2 id="daily">How do daily and monthly Google Ads budgets work?</h2>
  <p>Google Ads budgets are set per day, but billing works out by the month. According to Google's help page <a href="{S1}" rel="noopener">about average daily budgets</a>, a campaign can spend up to twice its average daily budget on a busy day, and for most campaigns the monthly charge will not go above 30.4 times the daily budget. That is why this calculator divides the monthly budget by 30.4.</p>

  <h2 id="inputs">Where do you find your close rate, conversion rate and cost per click?</h2>
  <ul>
    <li><strong>Close rate:</strong> count last month's calls and form leads and how many became paying customers. A CRM makes this a two-minute job.</li>
    <li><strong>Conversion rate:</strong> in Google Ads, conversions divided by clicks, once call and form tracking is set up. Without tracking, every other number is a guess.</li>
    <li><strong>Cost per click:</strong> the Avg. CPC column in your campaigns. Before your first campaign, <a href="{S2}" rel="noopener">Keyword Planner forecasts</a> show a low and high top-of-page bid range for each keyword in your area.</li>
  </ul>
  <p>The quickest way to lower the budget you need is rarely a cheaper click. Answering every lead fast raises your close rate, and a clear landing page with one offer raises your conversion rate. The <a href="../speed-to-lead-calculator/">speed to lead calculator</a> shows what faster replies are worth.</p>

  <h2 id="industry">How does a Google Ads budget differ by industry?</h2>
  <ul>
    <li><strong>Home services:</strong> urgent searches ("AC repair near me") convert well, so Google Ads suits emergency work. See <a href="../../industries/home-services/">automation and ads for home service businesses</a>.</li>
    <li><strong>Dental and medical practices:</strong> new-patient value over several years justifies a higher cost per customer. See <a href="../../industries/dental/">dental and medical practices</a>.</li>
    <li><strong>Law firms:</strong> clicks are expensive, so tracking which calls become signed cases matters more than anywhere else. See <a href="../../industries/law/">law firms</a>.</li>
    <li><strong>Real estate and insurance:</strong> leads take longer to close, so judge the budget over a few months. See <a href="../../industries/real-estate/">real estate</a> and <a href="../../industries/insurance/">insurance agencies</a>.</li>
  </ul>
  <p>Not sure whether Google or Facebook fits your jobs? <a href="../../blog/facebook-ads-for-home-services/">Facebook ads for home service businesses</a> compares the two by job type, and <a href="../../blog/facebook-ads-cost-small-business/">what Facebook ads cost a small business</a> covers the other side. The <a href="../../solutions/ads-not-converting/">ads that don't convert</a> page shows how I fix the offer, page, tracking and follow-up.</p>

  <h2 id="faq">FAQ</h2>
{faq_html}
  <div class="sources"><b>Sources and further reading</b><ul>
    <li><a href="{S1}" rel="noopener">Google Ads Help: About average daily budgets</a></li>
    <li><a href="{S2}" rel="noopener">Google Ads Help: About Keyword Planner forecasts</a></li>
  </ul></div>

  <div class="related"><b>Related tools and guides</b><ul>
    <li><a href="../speed-to-lead-calculator/">Speed to lead calculator</a></li>
    <li><a href="../missed-call-calculator/">Missed call cost calculator</a></li>
    <li><a href="../../services/google-ads/">Google Ads management for local businesses</a></li>
    <li><a href="../../solutions/ads-not-converting/">Fix ads that don't convert</a></li>
    <li><a href="../../pricing/">Plans and pricing</a></li>
    <li><a href="../">All free tools</a></li>
  </ul></div>

  <div class="cta">
    <h2>Want a Google Ads budget that pays for itself?</h2>
    <p>Book a free 30-minute call. Bring your close rate and average job value, and I'll suggest a starting budget and what to track.</p>
    <a class="btn" href="../../#book">Book a free call →</a>
  </div>
</article>

{chrome.footer('../../')}
<script>
(function(){{
  // Example values per industry (not statistics): customers, close %, conversion %, cost per click, customer value
  var P={{home:[10,40,10,8,900],dental:[10,30,8,6,1500],law:[2,15,6,40,8000],medspa:[12,25,8,4,700],realestate:[2,10,5,3,9000],insurance:[8,20,7,12,1200],other:[8,30,8,6,800]}};
  var $=function(i){{return document.getElementById(i)}},R=['gaCust','gaClose','gaConv'],N=['gaCpc','gaVal'];
  var KEY={{gaCust:'customers',gaClose:'close',gaConv:'conv',gaCpc:'cpc',gaVal:'value'}};
  var money=function(n){{return '$'+Math.round(n).toLocaleString('en-US')}},v=function(i){{var x=parseFloat($(i).value);return isFinite(x)&&x>=0?x:0}},used=false;
  function update(){{
    R.forEach(function(i){{var r=$(i);r.style.setProperty('--p',(r.value-r.min)/(r.max-r.min)*100+'%')}});
    var c=v('gaCust'),k=Math.max(v('gaClose'),0.1)/100,cv=Math.max(v('gaConv'),0.1)/100,cpc=v('gaCpc'),val=v('gaVal');
    $('gaCustV').textContent=c;$('gaCloseV').textContent=Math.round(k*100)+'%';$('gaConvV').textContent=(cv*100).toFixed(cv*100%1?1:0)+'%';
    var leads=c/k,clicks=leads/cv,month=clicks*cpc;
    $('gaMonth').textContent=money(month);$('gaMonthL').textContent='a month · about '+money(month*12)+' a year';
    $('gaDay').textContent=money(month/30.4);$('gaClicks').textContent=Math.ceil(clicks).toLocaleString('en-US');$('gaLeads').textContent=Math.ceil(leads).toLocaleString('en-US');
    $('gaCpl').textContent=money(cpc/cv);$('gaCpa').textContent=c?money(month/c):'$0';$('gaRev').textContent=money(c*val);
    $('gaFor').textContent=c+' customers ÷ '+Math.round(k*100)+'% close ÷ '+(cv*100).toFixed(cv*100%1?1:0)+'% conversion × $'+cpc+' a click = '+money(month)+' a month.'+(c&&val&&month/c>val?' Each customer would cost more than they are worth: raise your close or conversion rate first.':'');
  }}
  function touch(){{if(!used){{used=true;(window.dataLayer=window.dataLayer||[]).push({{event:'tool_used',tool:'{SLUG}'}})}}update()}}
  function link(){{var q=R.concat(N).map(function(i){{return KEY[i]+'='+encodeURIComponent($(i).value)}}).join('&');return location.origin+location.pathname+'?'+q}}
  $('gaInd').addEventListener('change',function(e){{var p=P[e.target.value];$('gaCust').value=p[0];$('gaClose').value=p[1];$('gaConv').value=p[2];$('gaCpc').value=p[3];$('gaVal').value=p[4];touch()}});
  R.concat(N).forEach(function(i){{$(i).addEventListener('input',touch)}});
  $('gaCopy').addEventListener('click',function(){{var b=this,u=link(),h=b.__h||(b.__h=b.innerHTML),done=function(){{b.textContent='Link copied';setTimeout(function(){{b.innerHTML=h}},1800)}};
    (window.dataLayer=window.dataLayer||[]).push({{event:'tool_result_shared',tool:'{SLUG}'}});
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(done,function(){{prompt('Copy this link',u)}});else prompt('Copy this link',u)}});
  $('gaBook').addEventListener('click',function(){{(window.dataLayer=window.dataLayer||[]).push({{event:'calculator_cta',tool:'{SLUG}',monthly:$('gaMonth').textContent}})}});
  var lf=document.querySelector('.ac__lead');if(lf)lf.leadExtra=function(){{return 'Industry: '+$('gaInd').selectedOptions[0].text+'; customers/mo '+$('gaCust').value+'; close '+$('gaClose').value+'%; conversion '+$('gaConv').value+'%; CPC $'+$('gaCpc').value+'; customer value $'+$('gaVal').value+'; monthly budget '+$('gaMonth').textContent+'; cost per customer '+$('gaCpa').textContent}};
  // defaults, then any values shared in the link (?customers=10&close=40 ...)
  $('gaCust').value=10;$('gaClose').value=40;$('gaConv').value=10;
  var q=new URLSearchParams(location.search);Object.keys(KEY).forEach(function(i){{var x=parseFloat(q.get(KEY[i]));if(isFinite(x)&&x>=0)$(i).value=x}});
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
