# Builds tools/missed-call-text-back-generator/index.html. Shell, head and CSS come from gen_tool_aicost.py
# (importing it also rebuilds the AI receptionist calculator and the tools hub).
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome
import gen_tool_aicost as A
U, ROOT = A.U, A.ROOT
SLUG = 'missed-call-text-back-generator'
url = f'{U}tools/{SLUG}/'
TITLE = 'Missed Call Text Back Message Examples (Free Generator)'
DESC = 'Free missed call text back generator: pick industry and tone, add your business name and copy 5 ready-to-send texts for contractors, clinics and law firms.'
CTIA = 'https://www.ctia.org/the-wireless-industry/industry-commitments/messaging-interoperability-sms-mms'
FCC = 'https://www.federalregister.gov/documents/2024/01/26/2023-28832/targeting-and-eliminating-unlawful-text-messages-implementation-of-the-telephone-consumer-protection'
# industry: label, reason we missed the call, the one question, urgent line, placeholder name
IND = {
 'hvac': ('HVAC', 'our techs are out on jobs', 'Is it no heat, no cooling or something else?', 'If it is an emergency, reply URGENT and we will call you first.', 'Rapid Air HVAC'),
 'plumbing': ('Plumbing', 'our plumbers are out on jobs', 'Is it a leak, a clog or something else?', 'If water is leaking right now, reply URGENT and we will call you first.', 'Blue Pipe Plumbing'),
 'roofing': ('Roofing', 'our crew is up on a roof', 'Is it a leak, storm damage or a quote for a new roof?', 'If water is coming in right now, reply URGENT and we will call you first.', 'Summit Roofing'),
 'electrical': ('Electrical', 'our electricians are out on jobs', 'Is it a repair, an install or a quote?', 'If anything is sparking or smells like burning, call 911 first, then reply URGENT.', 'Bright Line Electric'),
 'dental': ('Dental practice', 'we are with patients', 'Are you a new or existing patient, and is it a checkup or something hurting?', 'If you are in pain, reply PAIN and we will call you first.', 'Smile Dental'),
 'medical': ('Medical practice', 'we are with patients', 'Are you a new or existing patient? Please do not text medical details; we will call you.', 'If this is a medical emergency, please call 911.', 'Oak Family Clinic'),
 'law': ('Law firm', 'our team is with clients', 'What type of legal matter is it about? A few words is fine; please do not send details by text.', 'If you have a court date or deadline this week, reply URGENT.', 'Carter Law'),
 'other': ('Other local business', 'we are with a customer', 'What can we help you with?', 'If it is urgent, reply URGENT and we will call you first.', 'Your Business'),
}
FAQ = [
 ('What should a missed call text back say?',
  'A missed call text back should say who is texting, apologize briefly for missing the call, give a short reason, and ask one easy question about what the caller needs. Keeping it to one or two sentences and asking a single question gets more replies than a long message or a link to your website.'),
 ('How fast should a missed call text back go out?',
  'A missed call text back should go out within a minute of the missed call, while the caller is still looking at their phone. Most callers contact the next business on their list within minutes, so an automatic text sent in seconds works better than a reply typed later.'),
 ('Do I need consent to send a missed call text back?',
  'A missed call text back that answers someone who just called your business is generally treated as a conversational reply, not marketing. Business texting numbers in the US usually need A2P 10DLC registration with your texting provider, and any later marketing texts need proper consent and an easy way to opt out.'),
 ('Should a missed call text include "Reply STOP to opt out"?',
  'Adding "Reply STOP to opt out" to an automated missed call text is a good habit, even for a reply to a caller. It shows the message is legitimate, and carriers and the CTIA messaging principles expect senders to honor opt-out requests.'),
 ('Can medical practices and law firms send missed call texts?',
  'Medical practices and law firms can send missed call texts, as long as the text only confirms the call and offers a callback. The message should not ask for or include health details or the facts of a legal matter, which belong on a call or in a secure intake form.')]
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebApplication", "name": "Missed call text back message generator", "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
   "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": DESC, "author": A.person},
  {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": U},
    {"@type": "ListItem", "position": 2, "name": "Free tools", "item": f"{U}tools/"},
    {"@type": "ListItem", "position": 3, "name": "Missed call text back generator", "item": url}]},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
CSS = A.CSS + '''
.mg .ac{grid-template-columns:1fr}.mg .ac__out{position:static}
.mg__g{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:14px}
.mg input[type=text],.mg input[type=url]{width:100%;padding:12px 14px;border-radius:12px;background:#0d0d0d;color:#fff;border:1px solid #333;font:inherit;font-size:15px}
.mg input[type=text]:focus,.mg input[type=url]:focus{outline:none;border-color:var(--red)}
.mg__chk{display:flex;gap:10px;align-items:center;font-size:14.5px;color:var(--soft);margin-top:14px}
.mg__chk input{accent-color:var(--red);width:17px;height:17px}
.mg__list{display:grid;gap:12px;margin:0;padding:0;list-style:none}
.mg__m{border:1px solid #2c2c2c;border-radius:16px;background:#0d0d0d;padding:14px 16px}
.mg__m b{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--red-text);margin-bottom:6px}
.mg__m p{margin:0 0 10px;color:#fff;font-size:15.5px;line-height:1.55;white-space:pre-wrap}
.mg__f{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:13px;color:var(--muted)}
.mg__f button{background:none;border:1px solid #3a3a3a;color:#fff;border-radius:999px;padding:6px 14px;font:inherit;font-size:13px;font-weight:600;cursor:pointer}
.mg__f button:hover{border-color:#fff}
'''
faq_html = ''.join(f'  <h3>{q}</h3>\n  <p>{a}</p>\n' for q, a in FAQ)
opts = ''.join(f'<option value="{k}">{v[0]}</option>' for k, v in IND.items())
page = A.head(TITLE, DESC, url, 'Missed call text back message generator', f'{U}images/og/{SLUG}.png', ld, CSS, '../../') + f'''
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a><span>/</span><a href="../">Free tools</a><span>/</span>Missed call text back generator</nav>
  <div class="kicker">Free tool · Home services, clinics and law firms</div>
  <h1>Missed call text back message generator</h1>
  <p class="lead">Need missed call text back message examples you can use today? This free generator writes 5 ready-to-send texts for your business: pick your industry and tone, add your business name, and copy the messages into your phone system, CRM or texting tool.</p>
</div></section>

<article class="mg">
  <div class="ac" id="ac">
    <div class="ac__in">
      <div class="mg__g">
        <div class="ac__f"><label for="mgInd">Your industry</label><select id="mgInd">{opts}</select></div>
        <div class="ac__f"><label for="mgTone">Tone</label><select id="mgTone"><option value="friendly">Friendly</option><option value="pro">Professional</option><option value="short">Short</option></select></div>
        <div class="ac__f"><label for="mgName">Business name</label><input type="text" id="mgName" maxlength="40" placeholder="Rapid Air HVAC" autocomplete="organization"></div>
        <div class="ac__f"><label for="mgLink">Booking link (optional)</label><input type="url" id="mgLink" maxlength="80" placeholder="https://..." inputmode="url"></div>
      </div>
      <label class="mg__chk"><input type="checkbox" id="mgStop" checked> Add "Reply STOP to opt out"</label>
      <div class="ac__note">The example business names are made up. Type your own and the messages update as you type.</div>
    </div>
    <div class="ac__out" aria-live="polite">
      <div class="ac__k">Your 5 missed call text back messages</div>
      <ol class="mg__list" id="mgList"></ol>
      <div class="ac__for">Formula: who is texting + sorry we missed you + short reason + one easy question (+ opt-out line). Counts assume plain characters; 160 characters fit in one text.</div>
      <div class="ac__btns"><a class="btn" href="../../#book" id="mgBook">Set up missed call text back for me →</a><button type="button" class="btn ac__ghost" id="mgCopy">Copy link to these messages</button></div>
      <form class="lead ac__lead" data-lead="tool-{SLUG}" data-ok="Thanks! I’ll email your messages and a short setup plan within one business day.">
        <b style="color:#fff;font-size:15px">Email me these messages and a setup plan</b>
        <input name="name" placeholder="First name" autocomplete="given-name" aria-label="First name">
        <input type="email" name="email" required placeholder="Email address" autocomplete="email" aria-label="Email address">
        <input name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn ac__ghost" type="submit">Send me a plan</button>
        <p class="lead__msg" aria-live="polite"></p>
      </form>
      <a href="../missed-call-calculator/" style="color:var(--red-text);font-weight:700;font-size:14.5px">See what missed calls cost you each month&nbsp;→</a>
    </div>
  </div>

  <h2 id="how">How do you write a missed call text back message?</h2>
  <p>A missed call text back message works when it is short, clearly from your business and easy to answer. The caller just tried to reach you and is probably about to call someone else, so the text has one job: get a reply before they do.</p>
  <p><strong>Missed call text = who is texting + sorry we missed you + short reason + one easy question</strong>, plus "Reply STOP to opt out" for automated texts. A worked example for a made-up plumbing company: "Hi, this is Blue Pipe Plumbing. Sorry we missed your call, our plumbers are out on jobs. Is it a leak, a clog or something else? Reply STOP to opt out." That is about 140 characters, so it fits in one text.</p>
  <ul class="check">
    <li>Name the business in the first words, so the text is not mistaken for spam</li>
    <li>Ask one question the caller can answer in a few words</li>
    <li>Skip links in the very first text unless it is your booking page</li>
    <li>Send it within a minute, and have a person or an AI assistant ready to answer the reply</li>
  </ul>

  <h2 id="examples">What do good missed call text back examples look like by industry?</h2>
  <p>Good missed call text back examples change the question to match what callers in each industry need. The examples below use made-up business names:</p>
  <div class="tw"><table class="wrap cols3">
    <tr><th>Industry</th><th>Example first text</th><th>Why the question works</th></tr>
    <tr><td>HVAC</td><td>"Hi, this is Rapid Air HVAC. Sorry we missed you, our techs are out on jobs. Is it no heat, no cooling or something else?"</td><td>Sorts emergencies from routine visits in one reply</td></tr>
    <tr><td>Dental practice</td><td>"Hi, this is Smile Dental. Sorry we missed your call, we are with patients. Are you a new or existing patient?"</td><td>Tells the front desk which calendar and form to use</td></tr>
    <tr><td>Law firm</td><td>"Hi, this is Carter Law. Sorry we missed your call. What type of legal matter is it about? Please do not send details by text."</td><td>Screens practice area without asking for confidential facts</td></tr>
  </table></div>

  <h2 id="avoid">What should a missed call text avoid?</h2>
  <p>A missed call text should avoid anything that makes it look automated or risky to answer. "We received your call" gives the caller nothing to reply to. Long paragraphs, several links and requests for personal details all lower the reply rate, and medical practices and law firms should never ask for health information or case facts by text.</p>

  <h2 id="rules">Are there rules for sending missed call texts?</h2>
  <p>Missed call texts in the US are sent from business numbers that usually need A2P 10DLC registration through your texting provider, and carriers follow the <a href="{CTIA}" rel="noopener">CTIA messaging principles</a> on consent and opt-outs. Replying to someone who just called you is generally treated as a conversational message, but the FCC keeps tightening its rules on business texting, as its <a href="{FCC}" rel="noopener">2024 rule on unlawful text messages</a> shows. Marketing texts sent later need proper consent.</p>

  <h2 id="industry">Which businesses benefit most from missed call text back?</h2>
  <ul>
    <li><strong>Home services:</strong> owners and techs are on jobs when the phone rings, and callers with a leak or no heat call the next company fast. See <a href="../../industries/home-services/">home service businesses</a> and <a href="../../blog/hvac-missed-calls/">what missed calls cost HVAC companies</a>.</li>
    <li><strong>Medical and dental practices:</strong> front desks are busy with patients at check-in, so new-patient calls go to voicemail. See <a href="../../industries/dental/">dental and medical practices</a>.</li>
    <li><strong>Law firms:</strong> attorneys are in court or with clients, and people with a legal problem hire the firm that answers first. See <a href="../../industries/law/">law firms</a>.</li>
  </ul>
  <p>The full setup, with the text back, a booking link and an AI receptionist for after hours, is on the <a href="../../solutions/missed-calls/">stop missed calls</a> page, and my guide to <a href="../../blog/missed-call-text-back/">missed call text back</a> explains how it works step by step.</p>

  <h2 id="faq">FAQ</h2>
{faq_html}
  <div class="sources"><b>Sources and further reading</b><ul>
    <li><a href="{CTIA}" rel="noopener">CTIA: Messaging Principles and Best Practices</a></li>
    <li><a href="{FCC}" rel="noopener">Federal Register: Targeting and Eliminating Unlawful Text Messages (FCC, 2024)</a></li>
  </ul></div>

  <div class="related"><b>Related tools and guides</b><ul>
    <li><a href="../missed-call-calculator/">Missed call cost calculator</a></li>
    <li><a href="../speed-to-lead-calculator/">Speed to lead calculator</a></li>
    <li><a href="../../blog/missed-call-text-back/">Missed call text back: how it works and how to set it up</a></li>
    <li><a href="../../solutions/missed-calls/">Stop missed calls</a></li>
    <li><a href="../../pricing/">Plans and pricing</a></li>
    <li><a href="../">All free tools</a></li>
  </ul></div>

  <div class="cta">
    <h2>Want every missed call answered in seconds?</h2>
    <p>Book a free 30-minute call and I will set up missed call text back on the number your customers already use.</p>
    <a class="btn" href="../../#book">Book a free call →</a>
  </div>
</article>

{chrome.footer('../../')}
<script>
(function(){{
  var IND={json.dumps(IND)};
  var $=function(i){{return document.getElementById(i)}},used=false;
  var KEY={{mgInd:'ind',mgTone:'tone',mgName:'name',mgLink:'link',mgStop:'stop'}};
  function msgs(){{
    var k=$('mgInd').value,d=IND[k],tone=$('mgTone').value,name=$('mgName').value.trim()||d[4],link=$('mgLink').value.trim(),stop=$('mgStop').checked?' Reply STOP to opt out.':'';
    var hi=tone==='pro'?'Hello, this is '+name+'.':(tone==='short'?name+':':'Hi, this is '+name+'!');
    var sorry=tone==='short'?' Sorry we missed you.':(tone==='pro'?' We are sorry we missed your call; '+d[1]+'.':' Sorry we missed your call, '+d[1]+'.');
    var book=link?(' You can also book a time here: '+link):' Reply with a good time and we will call you back.';
    return [
      ['During business hours',hi+sorry+' '+d[2]+stop],
      ['After hours',hi+' Thanks for calling. We are closed right now and will call you back first thing tomorrow. '+d[2]+stop],
      ['With a booking option',hi+sorry+book+stop],
      ['Urgent requests first',hi+sorry+' '+d[3]+stop],
      ['Next-day follow-up (no reply yet)',hi+' Just checking in about your call yesterday. Do you still need help? Reply here and we will take it from there.'+stop]];
  }}
  function seg(t){{var n=t.length;return n<=160?1:Math.ceil(n/153)}}
  function update(){{
    $('mgList').innerHTML=msgs().map(function(m,i){{var t=m[1].replace(/&/g,'&amp;').replace(/</g,'&lt;');return '<li class="mg__m"><b>'+(i+1)+'. '+m[0]+'</b><p>'+t+'</p><div class="mg__f"><span>'+m[1].length+' characters · '+seg(m[1])+' text'+(seg(m[1])>1?'s':'')+'</span><button type="button" data-i="'+i+'">Copy</button></div></li>'}}).join('');
  }}
  function copy(t,b){{var h=b.textContent;var done=function(){{b.textContent='Copied';setTimeout(function(){{b.textContent=h}},1500)}};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,function(){{prompt('Copy this text',t)}});else prompt('Copy this text',t)}}
  $('mgList').addEventListener('click',function(e){{var b=e.target.closest('button[data-i]');if(!b)return;copy(msgs()[+b.dataset.i][1],b);(window.gtag&&gtag('event','tool_result_shared',{{tool:'{SLUG}',kind:'copy_message'}}))}});
  function touch(){{if(!used){{used=true;(window.gtag&&gtag('event','tool_used',{{tool:'{SLUG}'}}))}}update()}}
  Object.keys(KEY).forEach(function(i){{$(i).addEventListener(i==='mgStop'||i==='mgInd'||i==='mgTone'?'change':'input',touch)}});
  function link(){{return location.origin+location.pathname+'?'+Object.keys(KEY).map(function(i){{return KEY[i]+'='+encodeURIComponent(i==='mgStop'?($(i).checked?1:0):$(i).value)}}).join('&')}}
  $('mgCopy').addEventListener('click',function(){{(window.gtag&&gtag('event','tool_result_shared',{{tool:'{SLUG}'}}));copy(link(),this)}});
  $('mgBook').addEventListener('click',function(){{(window.gtag&&gtag('event','calculator_cta',{{tool:'{SLUG}',industry:$('mgInd').value}}))}});
  var lf=document.querySelector('.ac__lead');if(lf)lf.leadExtra=function(){{return 'Industry: '+$('mgInd').selectedOptions[0].text+'; tone '+$('mgTone').value+'; business '+($('mgName').value||'-')+'; messages: '+msgs().map(function(m){{return m[1]}}).join(' | ')}};
  var q=new URLSearchParams(location.search);
  Object.keys(KEY).forEach(function(i){{var v=q.get(KEY[i]);if(v===null)return;if(i==='mgStop')$(i).checked=v!=='0';else if(i==='mgInd'||i==='mgTone'){{if([].some.call($(i).options,function(o){{return o.value===v}}))$(i).value=v}}else $(i).value=v.slice(0,80)}});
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
