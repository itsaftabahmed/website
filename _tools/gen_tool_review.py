# Builds tools/review-request-generator/index.html. Shell, head and CSS come from gen_tool_aicost.py
# (importing it also rebuilds the AI receptionist calculator and the tools hub).
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome
import gen_tool_aicost as A
from gen_tool_mctb import CSS as MG_CSS
U, ROOT = A.U, A.ROOT
SLUG = 'review-request-generator'
url = f'{U}tools/{SLUG}/'
TITLE = 'Review Request Text Message Templates (Free Generator)'
DESC = 'Free review request generator: pick your industry, choose text or email, and copy 5 polite messages that ask for a Google review and follow Google’s rules.'
GPOL = 'https://support.google.com/contributionpolicy/answer/7400114'
GTIP = 'https://support.google.com/business/answer/3474122'
FTC = 'https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers'
ABA = 'https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_7_2_advertising/'
CTIA = 'https://www.ctia.org/the-wireless-industry/industry-commitments/messaging-interoperability-sms-mms'
# industry: label, same-day thank-you, "it has been a while since ...", who the review helps, placeholder name, first message label
IND = {
 'hvac': ('HVAC', 'Thanks for having us out today.', 'we worked on your heating or cooling', 'homeowners', 'Rapid Air HVAC', 'Same day, after the job'),
 'plumbing': ('Plumbing', 'Thanks for having us out today.', 'we took care of your plumbing', 'homeowners', 'Blue Pipe Plumbing', 'Same day, after the job'),
 'roofing': ('Roofing', 'Thanks for trusting us with your roof.', 'we worked on your roof', 'homeowners', 'Summit Roofing', 'After the final walkthrough'),
 'electrical': ('Electrical', 'Thanks for having us out today.', 'we did your electrical work', 'homeowners', 'Bright Line Electric', 'Same day, after the job'),
 'junk': ('Junk removal', 'Thanks for letting us haul everything away today.', 'we did your junk pickup', 'homeowners', 'Clear Haul Junk Removal', 'Same day, after the pickup'),
 'tree': ('Tree service', 'Thanks for having our crew out today.', 'we did your tree work', 'homeowners', 'Tall Oak Tree Service', 'Same day, after the job'),
 'remodel': ('Flooring or remodeling', 'Thanks for trusting us with your project.', 'we finished your project', 'homeowners', 'Heritage Flooring', 'After the final walkthrough'),
 'dental': ('Dental practice', 'Thank you for visiting us today.', 'your last visit', 'patients', 'Smile Dental', 'Same day, after the visit'),
 'medical': ('Medical practice', 'Thank you for visiting us today.', 'your last visit', 'patients', 'Oak Family Clinic', 'Same day, after the visit'),
 'law': ('Law firm', 'Thank you for choosing our firm.', 'we worked together', 'people', 'Carter Law', 'After the matter is closed'),
 'other': ('Other local business', 'Thanks for choosing us today.', 'we last worked together', 'customers', 'Your Business', 'Same day'),
}
FAQ = [
 ('What should a review request text say?',
  'A review request text should thank the customer, name your business, ask for honest feedback and give one direct link to your review page. One or two sentences are enough. Leave out star ratings, discounts and anything that tells the customer what to write.'),
 ('When is the best time to ask a customer for a review?',
  'The best time to ask a customer for a review is the same day the job or visit is finished, while the details are fresh. For a longer job, such as a roof or a remodel, ask after the final walkthrough. If there is no answer, send one reminder about three days later and then stop.'),
 ('Can I offer a discount or gift card for a Google review?',
  'No. Google does not allow reviews posted in exchange for payment, discounts or free goods and services, and it can remove those reviews and restrict your Business Profile. The FTC rule on consumer reviews also bans paying for reviews that must be positive.'),
 ('Can I ask only my happy customers for reviews?',
  'No. Google’s policy says businesses may not selectively ask for positive reviews or discourage negative ones. Send the same review request to every customer, and add a way to reach you directly if something was not right.'),
 ('Do I need permission to text customers for a review?',
  'Get permission before you text customers for a review, because a review request can count as a marketing message. Add a line to your booking form or estimate that says you may text them, honor every opt-out, and check the details with your texting provider.')]
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebApplication", "name": "Review request text message generator", "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
   "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": DESC, "author": A.person},
  {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": U},
    {"@type": "ListItem", "position": 2, "name": "Free tools", "item": f"{U}tools/"},
    {"@type": "ListItem", "position": 3, "name": "Review request generator", "item": url}]},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
faq_html = ''.join(f'  <h3>{q}</h3>\n  <p>{a}</p>\n' for q, a in FAQ)
opts = ''.join(f'<option value="{k}">{v[0]}</option>' for k, v in IND.items())
page = A.head(TITLE, DESC, url, 'Review request text message generator', f'{U}images/og/{SLUG}.png', ld, MG_CSS, '../../') + f'''
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a><span>/</span><a href="../">Free tools</a><span>/</span>Review request generator</nav>
  <div class="kicker">Free tool · Home services, clinics and law firms</div>
  <h1>Review request text message generator</h1>
  <p class="lead">Need a review request text message template that sounds like you? This free generator writes 5 messages for your small business: pick your industry, choose text or email, add your review link, and copy the ones you need. Every message asks for honest feedback, the way Google allows.</p>
</div></section>

<article class="mg">
  <div class="ac" id="ac">
    <div class="ac__in">
      <div class="mg__g">
        <div class="ac__f"><label for="rvInd">Your industry</label><select id="rvInd">{opts}</select></div>
        <div class="ac__f"><label for="rvCh">Send by</label><select id="rvCh"><option value="text">Text message</option><option value="email">Email</option></select></div>
        <div class="ac__f"><label for="rvTone">Tone</label><select id="rvTone"><option value="friendly">Friendly</option><option value="pro">Professional</option><option value="short">Short</option></select></div>
        <div class="ac__f"><label for="rvName">Business name</label><input type="text" id="rvName" maxlength="40" placeholder="Rapid Air HVAC" autocomplete="organization"></div>
        <div class="ac__f"><label for="rvWho">Your first name (optional)</label><input type="text" id="rvWho" maxlength="30" placeholder="Mike" autocomplete="given-name"></div>
        <div class="ac__f"><label for="rvLink">Google review link (optional)</label><input type="url" id="rvLink" maxlength="120" placeholder="https://g.page/r/..." inputmode="url"></div>
      </div>
      <label class="mg__chk"><input type="checkbox" id="rvStop" checked> Add "Reply STOP to opt out" to texts</label>
      <div class="ac__note">The example business names are made up. Replace [Name] with your customer’s name, or let your CRM fill it in.</div>
    </div>
    <div class="ac__out" aria-live="polite">
      <div class="ac__k">Your 5 review request messages</div>
      <ol class="mg__list" id="rvList"></ol>
      <div class="ac__for">Formula: thank you + who you are + ask for honest feedback + one direct link. 160 plain characters fit in one text.</div>
      <div class="ac__btns"><a class="btn" href="../../#book" id="rvBook">Send these automatically for me →</a><button type="button" class="btn ac__ghost" id="rvCopy">Copy link to these messages</button></div>
      <form class="lead ac__lead" data-lead="tool-{SLUG}" data-ok="Thanks! I’ll email your messages and a short setup plan within one business day.">
        <b style="color:#fff;font-size:15px">Email me these messages and a setup plan</b>
        <input name="name" placeholder="First name" autocomplete="given-name" aria-label="First name">
        <input type="email" name="email" required placeholder="Email address" autocomplete="email" aria-label="Email address">
        <input name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn ac__ghost" type="submit">Send me a plan</button>
        <p class="lead__msg" aria-live="polite"></p>
      </form>
      <a href="../missed-call-text-back-generator/" style="color:var(--red-text);font-weight:700;font-size:14.5px">Write your missed call texts too&nbsp;→</a>
    </div>
  </div>

  <h2 id="how">How do you write a review request text?</h2>
  <p>A review request text works when it is short, personal and takes one tap to answer. The customer has already done business with you, so there is nothing to sell. Thank them, ask for their honest view and give them the link.</p>
  <p><strong>Review request = thank you + who you are + ask for honest feedback + one direct link</strong>, plus "Reply STOP to opt out" for texts. A worked example for a made-up HVAC company: "Hi [Name], it's Rapid Air HVAC. Thanks for having us out today. Would you share how it went in a short Google review? [review link]"</p>
  <ul class="check">
    <li>Send the same request to every customer, not only the happy ones</li>
    <li>Link straight to your Google review form, not to your homepage</li>
    <li>Ask for honest feedback, never for "5 stars"</li>
    <li>Send one reminder, then stop</li>
  </ul>

  <h2 id="when">When should you send a review request?</h2>
  <p>Send a review request on the day the work is finished, or as soon as the customer has seen the result. These timings are a starting point to adjust for your business:</p>
  <div class="tw"><table class="wrap cols3">
    <tr><th>Business</th><th>When to ask</th><th>What to watch</th></tr>
    <tr><td>HVAC, plumbing, electrical, junk removal</td><td>The same day, a few hours after the visit</td><td>Don’t ask while your tech is still in the home</td></tr>
    <tr><td>Roofing, flooring, remodeling</td><td>After the final walkthrough</td><td>Fix the punch list before you ask</td></tr>
    <tr><td>Dental and medical practices</td><td>The same day as the visit</td><td>Never mention the treatment or the reason for the visit</td></tr>
    <tr><td>Law firms</td><td>After the matter is closed</td><td>Check your state bar’s rules first</td></tr>
  </table></div>

  <h2 id="rules">What are the rules for asking for Google reviews?</h2>
  <p>Google allows a business to ask for genuine reviews, but not to pay for them or steer what they say. <a href="{GPOL}" rel="noopener">Google’s review policy</a> bars these requests:</p>
  <ul>
    <li><strong>Rewards.</strong> No payment, discount, gift card or free service in exchange for a review, or for changing a bad one.</li>
    <li><strong>Picking only happy customers.</strong> No asking "were you happy?" first and sending the link only to people who say yes.</li>
    <li><strong>Telling people what to write.</strong> That includes asking customers to name a staff member in the review.</li>
    <li><strong>Staff quotas and pressure on site.</strong> No review targets for employees, and no pressuring customers to write one while they are still at your business.</li>
  </ul>
  <p>US law applies too. The <a href="{FTC}" rel="noopener">FTC rule on consumer reviews</a>, in force since October 2024, bans fake reviews and rewards that depend on a review being positive. This is general information, not legal advice.</p>

  <h2 id="link">How do you get your Google review link?</h2>
  <p>To get your Google review link, open your Google Business Profile on a computer, choose "Read reviews", then "Get more reviews". <a href="{GTIP}" rel="noopener">Google’s help page</a> shows the steps. You can copy the link or download a QR code for invoices, receipts and thank-you cards.</p>

  <h2 id="industry">What changes for clinics, law firms and home services?</h2>
  <ul>
    <li><strong>Home services:</strong> a request from the person who did the work feels more natural than one from the company. If you run several crews, send it automatically when the job is marked complete. See <a href="../../industries/home-services/">home service businesses</a>.</li>
    <li><strong>Medical and dental practices:</strong> keep the message to a thank you and a link, with nothing about the treatment. When you answer reviews in public, don’t confirm that the person is a patient. See <a href="../../industries/dental/">dental and medical practices</a>.</li>
    <li><strong>Law firms:</strong> wait until the matter is closed and never offer anything in return. <a href="{ABA}" rel="noopener">ABA Model Rule 7.2</a> bars giving anything of value for a recommendation, and states have their own versions. See <a href="../../industries/law/">law firms</a>.</li>
  </ul>
  <p>Review requests are one of the jobs I automate on the <a href="../../solutions/busywork/">automate busywork</a> page, and they are included in <a href="../../pricing/">every plan</a>. For the texts that come before the job, see my <a href="../../blog/home-service-follow-up-text-scripts/">follow-up text scripts for home service businesses</a>.</p>

  <h2 id="faq">FAQ</h2>
{faq_html}
  <div class="sources"><b>Sources and further reading</b><ul>
    <li><a href="{GPOL}" rel="noopener">Google: Prohibited and restricted content for reviews</a></li>
    <li><a href="{GTIP}" rel="noopener">Google Business Profile Help: Tips to get more reviews</a></li>
    <li><a href="{FTC}" rel="noopener">FTC: The Consumer Reviews and Testimonials Rule, questions and answers</a></li>
    <li><a href="{ABA}" rel="noopener">American Bar Association: Model Rule 7.2</a></li>
    <li><a href="{CTIA}" rel="noopener">CTIA: Messaging Principles and Best Practices</a></li>
  </ul></div>

  <div class="related"><b>Related tools and guides</b><ul>
    <li><a href="../missed-call-text-back-generator/">Missed call text back message generator</a></li>
    <li><a href="../automation-quiz/">What should you automate first? (quiz)</a></li>
    <li><a href="../../blog/home-service-follow-up-text-scripts/">Lead follow-up text scripts for home service businesses</a></li>
    <li><a href="../../solutions/busywork/">Automate busywork</a></li>
    <li><a href="../../services/lead-generation/">Lead follow-up systems</a></li>
    <li><a href="../">All free tools</a></li>
  </ul></div>

  <div class="cta">
    <h2>Want every customer asked, every time?</h2>
    <p>Book a free 30-minute call and I will show you how these requests can go out on their own when a job is marked complete.</p>
    <a class="btn" href="../../#book">Book a free call →</a>
  </div>
</article>

{chrome.footer('../../')}
<script>
(function(){{
  var IND={json.dumps(IND, ensure_ascii=False)};
  var $=function(i){{return document.getElementById(i)}},used=false;
  var KEY={{rvInd:'ind',rvCh:'by',rvTone:'tone',rvName:'name',rvWho:'who',rvLink:'link',rvStop:'stop'}},SEL=['rvInd','rvCh','rvTone'];
  function msgs(){{
    var k=$('rvInd').value,d=IND[k],mail=$('rvCh').value==='email',tone=$('rvTone').value,biz=$('rvName').value.trim()||d[4],who=$('rvWho').value.trim(),link=$('rvLink').value.trim()||'[review link]';
    var from=who?who+' from '+biz:biz,stop=!mail&&$('rvStop').checked?' Reply STOP to opt out.':'';
    var hi=tone==='pro'?'Hello [Name], this is '+from+'.':(tone==='short'?biz+':':'Hi [Name], it\\'s '+from+'.');
    var ask=tone==='pro'?'We would value your honest feedback in a short Google review:':(tone==='short'?'How did we do? Leave an honest review:':'Would you share how it went in a short Google review?');
    var home=['dental','medical','law'].indexOf(k)<0,one=home?'customer':(k==='law'?'client':'patient');
    if(!mail)return [
      [d[5],hi+' '+d[1]+' '+ask+' '+link+stop],
      ['From the person they met','Hi [Name], '+(who||'[Your name]')+' here from '+biz+'. '+(home?'Good to meet you today. ':(k==='law'?'Thank you for your trust. ':'Thank you for coming in. '))+'Your honest review helps other '+d[3]+' know what to expect: '+link+stop],
      ['When a '+one+' thanks you','Thank you, [Name], I will pass that on to the team. Would you be willing to share your experience on Google, in your own words? '+link+stop],
      ['One reminder, 3 days later',hi+' If you still have a minute, we would like your honest feedback. This is the only reminder we will send: '+link+stop],
      ['Past '+one,hi+' It has been a while since '+d[2]+'. We are asking all of our past '+one+'s'+' for an honest review: '+link+stop]];
    var bye='\\n\\n'+(tone==='pro'?'Kind regards,':'Thank you,')+'\\n'+(who?who+'\\n':'')+biz,fix='\\n\\nIf anything was not right, reply to this email and I will look into it, whether or not you leave a review.';
    var h=(tone==='pro'?'Hello':'Hi')+' [Name],\\n\\n',a=tone==='short'?'Would you leave an honest Google review?':'If you have two minutes, would you share how it went in a Google review? Your own words help other '+d[3]+' decide who to trust.';
    return [
      [d[5],'Subject: How did we do, [Name]?\\n\\n'+h+d[1]+' '+a+'\\n\\n'+link+(tone==='short'?'':fix)+bye],
      ['From the person they met','Subject: A quick favor\\n\\n'+h+(who?who+' here. ':'')+(home?'It was good to meet you. ':'')+'I would like to know how we did. Your honest review tells us what to keep doing and what to fix.\\n\\n'+link+bye],
      ['When a '+one+' thanks you','Subject: Thank you\\n\\n'+h+'Thank you for the kind note. I have passed it on to the team. Would you be willing to share your experience on Google, in your own words?\\n\\n'+link+bye],
      ['One reminder, 3 days later','Subject: Still have two minutes?\\n\\n'+h+'A short reminder in case my last email got buried. We would like your honest feedback, good or bad:\\n\\n'+link+'\\n\\nThis is the only reminder I will send.'+bye],
      ['Past '+one,'Subject: How has everything been?\\n\\n'+h+'It has been a while since '+d[2]+'. We are asking all of our past '+one+'s'+' for an honest Google review, and yours would help.\\n\\n'+link+(tone==='short'?'':fix)+bye]];
  }}
  function seg(n){{return n<=160?1:Math.ceil(n/153)}}
  function update(){{
    var mail=$('rvCh').value==='email';
    $('rvList').innerHTML=msgs().map(function(m,i){{var t=m[1].replace(/&/g,'&amp;').replace(/</g,'&lt;'),n=m[1].length,s=seg(n);return '<li class="mg__m"><b>'+(i+1)+'. '+m[0]+'</b><p>'+t+'</p><div class="mg__f"><span>'+(mail?m[1].split(/\\s+/).length+' words':n+' characters · '+s+' text'+(s>1?'s':''))+'</span><button type="button" data-i="'+i+'">Copy</button></div></li>'}}).join('');
  }}
  function copy(t,b){{var h=b.textContent;var done=function(){{b.textContent='Copied';setTimeout(function(){{b.textContent=h}},1500)}};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,function(){{prompt('Copy this text',t)}});else prompt('Copy this text',t)}}
  $('rvList').addEventListener('click',function(e){{var b=e.target.closest('button[data-i]');if(!b)return;copy(msgs()[+b.dataset.i][1],b);(window.gtag&&gtag('event','tool_result_shared',{{tool:'{SLUG}',kind:'copy_message'}}))}});
  function touch(){{if(!used){{used=true;(window.gtag&&gtag('event','tool_used',{{tool:'{SLUG}'}}))}}update()}}
  Object.keys(KEY).forEach(function(i){{$(i).addEventListener(i==='rvStop'||SEL.indexOf(i)>=0?'change':'input',touch)}});
  function link(){{return location.origin+location.pathname+'?'+Object.keys(KEY).map(function(i){{return KEY[i]+'='+encodeURIComponent(i==='rvStop'?($(i).checked?1:0):$(i).value)}}).join('&')}}
  $('rvCopy').addEventListener('click',function(){{(window.gtag&&gtag('event','tool_result_shared',{{tool:'{SLUG}'}}));copy(link(),this)}});
  $('rvBook').addEventListener('click',function(){{(window.gtag&&gtag('event','calculator_cta',{{tool:'{SLUG}',industry:$('rvInd').value}}))}});
  var lf=document.querySelector('.ac__lead');if(lf)lf.leadExtra=function(){{return 'Industry: '+$('rvInd').selectedOptions[0].text+'; by '+$('rvCh').value+'; tone '+$('rvTone').value+'; business '+($('rvName').value||'-')+'; messages: '+msgs().map(function(m){{return m[1]}}).join(' | ')}};
  var q=new URLSearchParams(location.search);
  Object.keys(KEY).forEach(function(i){{var v=q.get(KEY[i]);if(v===null)return;if(i==='rvStop')$(i).checked=v!=='0';else if(SEL.indexOf(i)>=0){{if([].some.call($(i).options,function(o){{return o.value===v}}))$(i).value=v}}else $(i).value=v.slice(0,120)}});
  update();
}})();
</script>
<script src="../../blog/lead.js" defer></script>
</body>
</html>
'''
os.makedirs(f'{ROOT}/tools/{SLUG}', exist_ok=True)
open(f'{ROOT}/tools/{SLUG}/index.html', 'w').write(page)
if __name__ == '__main__': print('built', SLUG, len(TITLE), len(DESC))
