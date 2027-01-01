# Builds tools/lead-follow-up-sequence-builder/index.html. Shell, head and CSS come from gen_tool_aicost.py
# (importing it also rebuilds the AI receptionist calculator and the tools hub).
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome
import gen_tool_aicost as A
from gen_tool_mctb import CSS as MG_CSS
U, ROOT = A.U, A.ROOT
SLUG = 'lead-follow-up-sequence-builder'
url = f'{U}tools/{SLUG}/'
TITLE = 'Lead Follow-Up Sequence Template (Free Builder)'
DESC = 'Free lead follow-up sequence template: pick your industry and lead source and get a day-by-day text, email and call plan with wording to copy or print.'
HBR = 'https://hbr.org/2011/03/the-short-life-of-online-sales-leads'
FTC = 'https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business'
FCC = 'https://www.fcc.gov/general/telemarketing-and-robocalls'
REVOKE = 'https://www.federalregister.gov/documents/2024/03/05/2024-04587/strengthening-the-ability-of-consumers-to-stop-robocalls'
ABA = 'https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_7_3_direct_contact_with_prospective_clients/'
# industry: label, what the lead is about, first question, what they book, 3 things to have ready, placeholder name, suggested plan length, privacy line for emails
IND = {
 'hvac': ('HVAC', 'your heating or cooling', 'Is it not heating, not cooling or something else?', 'a visit', ['The age of your system, if you know it', 'What it is doing, and when it started', 'A photo of the label on the unit'], 'Rapid Air HVAC', 7, ''),
 'plumbing': ('Plumbing', 'your plumbing', 'Is it a leak, a clog or a new install?', 'a visit', ['Where in the home the problem is', 'Whether you can shut the water off', 'One or two photos'], 'Blue Pipe Plumbing', 7, ''),
 'roofing': ('Roofing', 'your roof', 'Is it a leak, storm damage or a full replacement?', 'a roof check', ['The rough age of the roof', 'Where you see water or damage inside', 'Whether you have opened an insurance claim'], 'Summit Roofing', 30, ''),
 'electrical': ('Electrical', 'your electrical work', 'Is it a repair, an upgrade or a new install?', 'a visit', ['A photo of your electrical panel', 'What stopped working, and when', 'What you want to add, such as a charger or lights'], 'Bright Line Electric', 14, ''),
 'junk': ('Junk removal', 'your junk pickup', 'What needs to go, and can you send a photo?', 'a pickup', ['A photo of the pile', 'Which floor it is on, and any stairs', 'The day you need it gone'], 'Clear Haul Junk Removal', 7, ''),
 'tree': ('Tree service', 'your tree work', 'Is it a trim, a removal or a stump?', 'a quote visit', ['A photo of the tree', 'How close it is to the house or power lines', 'Which gate or driveway we can use'], 'Tall Oak Tree Service', 14, ''),
 'remodel': ('Flooring or remodeling', 'your project', 'Which room is it, and when would you like to start?', 'an in-home estimate', ['Rough room sizes', 'One or two photos of the space', 'A picture of a style you like'], 'Heritage Flooring', 30, ''),
 'dental': ('Dental practice', 'your appointment request', 'Are you a new or existing patient, and which days suit you?', 'an appointment', ['Your insurance card', 'The name of your last dental office', 'The days and times that suit you'], 'Smile Dental', 14, 'Please don’t send medical details by email. We will go through them at the visit.'),
 'medical': ('Medical practice', 'your appointment request', 'Are you a new or existing patient, and which days suit you?', 'an appointment', ['Your insurance card', 'The name of your last doctor’s office', 'The days and times that suit you'], 'Oak Family Clinic', 14, 'Please don’t send medical details by email. We will go through them at the visit.'),
 'law': ('Law firm', 'your request', 'Which area of law is it about? A few words is fine, please leave out the details.', 'a consultation', ['The names of everyone involved, so we can check for conflicts', 'Any court dates or deadlines', 'Letters or papers you have received'], 'Carter Law', 14, 'Please don’t send case details by email yet. We will go through them when we speak.'),
 'other': ('Other local business', 'your request', 'What can we help you with?', 'a call', ['What you need, in one sentence', 'When you need it', 'Any photos or details that help'], 'Your Business', 14, ''),
}
# lead source: label, opening line, email subject, tip
SRC = {
 'web': ('Website form', 'Thanks for your request on our website.', 'We got your request', 'Website leads are often still holding their phone when they press send. Your first text matters most.'),
 'fb': ('Facebook or Instagram form', 'Thanks for filling in our form on Facebook.', 'We got your request', 'People scroll on and forget which form they filled in. Say where you got their details in the first message.'),
 'call': ('Missed call', 'Sorry we missed your call.', 'Sorry we missed your call', 'Text first, then call back. A missed call leaves no email address, so use the email steps once you have one.'),
 'shared': ('Shared lead site (Angi, Thumbtack)', 'We got your request through [site name].', 'We got your request', 'The same request may go to several companies. Call first, text right after, and call again the same day.'),
 'ref': ('Referral', 'Thanks for reaching out. I hear [referrer] sent you our way.', 'Thanks for reaching out', 'Name the person who sent them in your first message, and thank that person too.'),
}
FAQ = [
 ('How many times should you follow up with a lead?',
  'Follow up with a new lead about eight times over two weeks: three touches on day 1, two on day 2, then one on days 4, 7 and 14. Urgent jobs need a shorter plan, and large projects a longer one. Stop as soon as the person replies, books or asks you to stop.'),
 ('What do you say to a lead who doesn’t respond?',
  'Send a lead who doesn’t respond a short message that is easy to answer, such as "Do you still need help with your roof? A quick yes or no is fine." Change the channel and the question each time. Repeating "just checking in" gives the person nothing new to answer.'),
 ('How long should you wait between follow-ups?',
  'Wait less at the start and more later. A new lead should hear from you within minutes, again the next day, and then after gaps of two, three and seven days. Widening the gaps keeps you in mind without crowding someone who is still deciding.'),
 ('Is it better to text, email or call a new lead?',
  'Use all three, because each does a different job. A text gets a quick answer, a call settles questions and books the visit, and an email carries details such as what to prepare. If you can only pick two for a new lead, text first and call right after.'),
 ('When should you stop following up with a lead?',
  'Stop following up with a lead the moment they reply, book or ask you to stop, and after your closing message if they never answer. A polite closing message leaves the door open. After that, a seasonal reminder is enough, and only for people who agreed to hear from you.')]
ld = {"@context": "https://schema.org", "@graph": [
  {"@type": "WebApplication", "name": "Lead follow-up sequence builder", "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any",
   "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "description": DESC, "author": A.person},
  {"@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": U},
    {"@type": "ListItem", "position": 2, "name": "Free tools", "item": f"{U}tools/"},
    {"@type": "ListItem", "position": 3, "name": "Lead follow-up sequence builder", "item": url}]},
  {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
CSS = MG_CSS + '''.mg input[type=date]{width:100%;padding:11px 14px;border-radius:12px;background:#0d0d0d;color:#fff;border:1px solid #333;font:inherit;font-size:15px;color-scheme:dark;min-height:48px}
.mg input[type=date]:focus{outline:none;border-color:var(--red)}
.fs__by{border:0;margin:14px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:4px 20px}.fs__by legend{font-size:15px;color:var(--soft);padding:0;margin-bottom:2px}.fs__by .mg__chk{margin-top:8px}
.mg button.btn{font-family:inherit}
.fs__sum{font-size:clamp(30px,4vw,42px)}
.mg__m .fs__h{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:8px}.mg__m .fs__h b{margin:0}
.fs__c{flex:none;font-size:12.5px;font-weight:700;color:#fff;border:1px solid #3a3a3a;border-radius:999px;padding:3px 11px}
.fs__w{display:block;font-size:13.5px;color:var(--muted);margin-bottom:8px}
@media print{
body{background:#fff!important}body>*:not(article),article>*:not(.ac),.ac__in,.ac__btns,.ac__lead,.fs__no,.mg__f button{display:none!important}
article,.ac,.ac__out{display:block!important;width:auto!important;max-width:none!important;margin:0!important;padding:0!important;border:0!important;background:none!important}
.ac__out *{color:#111!important;background:none!important}.ac__out>*{margin-bottom:12px}
.mg__list{display:block}.mg__m{border:1px solid #bbb!important;padding:10px 14px;margin-bottom:10px;break-inside:avoid}.mg__f{font-size:11px}}
'''
faq_html = ''.join(f'  <h3>{q}</h3>\n  <p>{a}</p>\n' for q, a in FAQ)
opt = lambda d: ''.join(f'<option value="{k}">{v[0]}</option>' for k, v in d.items())
page = A.head(TITLE, DESC, url, 'Lead follow-up sequence builder', f'{U}images/og/{SLUG}.png', ld, CSS, '../../') + f'''
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a><span>/</span><a href="../">Free tools</a><span>/</span>Lead follow-up sequence builder</nav>
  <div class="kicker">Free tool · Home services, clinics and law firms</div>
  <h1>Lead follow-up sequence builder</h1>
  <p class="lead">Need a lead follow-up sequence template for your small business? Pick your industry and where the lead came from. This free builder writes a day-by-day plan of texts, emails and calls, with the dates and the words, ready to copy or print.</p>
</div></section>

<article class="mg">
  <div class="ac" id="ac">
    <div class="ac__in">
      <div class="mg__g">
        <div class="ac__f"><label for="fsInd">Your industry</label><select id="fsInd">{opt(IND)}</select></div>
        <div class="ac__f"><label for="fsSrc">Where the lead came from</label><select id="fsSrc">{opt(SRC)}</select></div>
        <div class="ac__f"><label for="fsLen">Plan length</label><select id="fsLen"><option value="7">7 days (urgent jobs)</option><option value="14">14 days (most leads)</option><option value="30">30 days (big projects)</option></select></div>
        <div class="ac__f"><label for="fsDay">Day the lead came in</label><input type="date" id="fsDay"></div>
        <div class="ac__f"><label for="fsName">Business name</label><input type="text" id="fsName" maxlength="40" placeholder="Rapid Air HVAC" autocomplete="organization"></div>
        <div class="ac__f"><label for="fsWho">Your first name (optional)</label><input type="text" id="fsWho" maxlength="30" placeholder="Mike" autocomplete="given-name"></div>
        <div class="ac__f"><label for="fsLink">Booking link (optional)</label><input type="url" id="fsLink" maxlength="120" placeholder="https://..." inputmode="url"></div>
      </div>
      <fieldset class="fs__by"><legend>How you can reach them</legend>
        <label class="mg__chk"><input type="checkbox" id="fsT" checked> Text</label>
        <label class="mg__chk"><input type="checkbox" id="fsE" checked> Email</label>
        <label class="mg__chk"><input type="checkbox" id="fsC" checked> Phone call</label>
      </fieldset>
      <label class="mg__chk"><input type="checkbox" id="fsStop" checked> Add "Reply STOP to opt out" to texts</label>
      <div class="ac__note">The example business names are made up. Each industry starts with a suggested plan length, which you can change.</div>
    </div>
    <div class="ac__out">
      <div class="ac__k">Your lead follow-up plan</div>
      <div class="ac__big fs__sum" aria-live="polite"><span id="fsSum"></span><small id="fsSub"></small></div>
      <div class="ac__busy" id="fsTip"></div>
      <div class="ac__btns"><button type="button" class="btn" id="fsAll">Copy the whole plan</button><button type="button" class="btn ac__ghost" id="fsPrint">Print it</button><button type="button" class="btn ac__ghost" id="fsCopy">Copy link to this plan</button></div>
      <ol class="mg__list" id="fsList"></ol>
      <div class="ac__for">Stop the plan the moment the person replies, books or asks you to stop. Send between 8am and 8pm their time. Steps that would land on a Sunday move to Monday. The spacing is a starting point, so adjust it to how your customers buy.</div>
      <div class="ac__btns"><a class="btn" href="../../#book" id="fsBook">Run this automatically for me →</a></div>
      <form class="lead ac__lead" data-lead="tool-{SLUG}" data-ok="Thanks! I’ll email your follow-up plan and a short setup plan within one business day.">
        <b style="color:#fff;font-size:15px">Email me this plan and how to automate it</b>
        <input name="name" placeholder="First name" autocomplete="given-name" aria-label="First name">
        <input type="email" name="email" required placeholder="Email address" autocomplete="email" aria-label="Email address">
        <input name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn ac__ghost" type="submit">Send me a plan</button>
        <p class="lead__msg" aria-live="polite"></p>
      </form>
      <a class="fs__no" href="../speed-to-lead-calculator/" style="color:var(--red-text);font-weight:700;font-size:14.5px">See what slow replies cost you&nbsp;→</a>
    </div>
  </div>

  <h2 id="template">What does a good lead follow-up sequence template look like?</h2>
  <p>A good lead follow-up sequence template starts within minutes, mixes texts, emails and calls, and leaves more room between messages as the days pass. This 14-day version has eight steps and suits most service businesses:</p>
  <div class="tw"><table class="wrap cols3">
    <tr><th>Day</th><th>Channel</th><th>What to say</th></tr>
    <tr><td>Day 1, within 5 minutes</td><td>Text</td><td>Who you are, and one easy question about the job</td></tr>
    <tr><td>Day 1, right after</td><td>Call</td><td>Two quick questions, or a short voicemail that points to your text</td></tr>
    <tr><td>Day 1, within the hour</td><td>Email</td><td>What happens next, plus your booking link</td></tr>
    <tr><td>Day 2, at a different time</td><td>Call</td><td>Offer a time or an answer. No second voicemail</td></tr>
    <tr><td>Day 2, afternoon</td><td>Text</td><td>Two open times to choose from</td></tr>
    <tr><td>Day 4</td><td>Email</td><td>Three things to have ready, useful even if they pick someone else</td></tr>
    <tr><td>Day 7</td><td>Text</td><td>A yes or no question: do they still need help?</td></tr>
    <tr><td>Day 14</td><td>Text</td><td>A polite closing message that leaves the door open</td></tr>
  </table></div>

  <h2 id="how">How do you build a lead follow-up sequence?</h2>
  <p>To build a lead follow-up sequence, decide four things before you write a word: how fast you reply, which channels you use, how far apart the steps are and what ends the plan.</p>
  <p><strong>Follow-up sequence = fast first reply + a different reason to answer each time + wider gaps + a clear stop.</strong> An example for a made-up roofing company: the homeowner fills in a form on Monday at 10am. The text goes out at 10:01 and the call at 10:05. Tuesday brings two open times, Thursday an email on what to have ready, and the next Monday a yes or no question.</p>
  <ul class="check">
    <li>Ask one question per message, and make it answerable in a few words</li>
    <li>Give each message its own reason: a time, a tip, a yes or no</li>
    <li>Let one person own the replies, so nobody waits twice</li>
    <li>End the plan for anyone who replies, books or says stop</li>
  </ul>
  <p>Speed comes first because it is the hardest part to fix later. A <a href="{HBR}" rel="noopener">Harvard Business Review study</a> of online leads found that companies that tried to reach a lead within an hour were nearly seven times as likely to qualify it as companies that waited even an hour longer.</p>

  <h2 id="long">How long should a follow-up sequence last?</h2>
  <p>A follow-up sequence should last about as long as the customer takes to decide. Someone with no heat decides today. Someone pricing a new roof may take a month. These examples are made up to show the difference:</p>
  <div class="tw"><table class="wrap cols3">
    <tr><th>Example lead</th><th>Plan</th><th>Why</th></tr>
    <tr><td>AC stopped working</td><td>7 days, 7 steps</td><td>The job goes to whoever can come first</td></tr>
    <tr><td>New dental patient</td><td>14 days, 8 steps</td><td>They compare times, insurance and distance</td></tr>
    <tr><td>Family law inquiry</td><td>14 days, 8 steps</td><td>They may need a few days before they are ready to talk</td></tr>
    <tr><td>Roof replacement or remodel</td><td>30 days, 10 steps</td><td>They collect quotes and talk it over at home</td></tr>
  </table></div>

  <h2 id="source">Does the lead source change the follow-up?</h2>
  <p>The lead source changes your first message and the order of your first steps. After day 2, most plans look alike.</p>
  <ul>
    <li><strong>Website form:</strong> text first, and mention the request they just sent.</li>
    <li><strong>Facebook or Instagram form:</strong> remind them which form they filled in. My guide to <a href="../../blog/facebook-ads-for-home-services/">Facebook ads for home services</a> covers getting better leads in the first place.</li>
    <li><strong>Missed call:</strong> text within a minute, then call back. The <a href="../missed-call-text-back-generator/">missed call text back generator</a> writes more versions of that first text.</li>
    <li><strong>Shared lead site:</strong> call first, because other companies may have the same request.</li>
    <li><strong>Referral:</strong> name the person who sent them in the first line.</li>
  </ul>
  <p>Following up on an estimate you already sent is a different job. Use the day 1, 3 and 7 texts in my <a href="../../blog/home-service-follow-up-text-scripts/">follow-up text scripts for home service businesses</a>.</p>

  <h2 id="rules">What rules apply to follow-up texts, emails and calls?</h2>
  <p>Follow-up rules in the US depend on the channel and on whether the person asked you to get in touch. This is general information, not legal advice:</p>
  <ul>
    <li><strong>Texts:</strong> add consent wording to every form that asks for a phone number, and use a registered business texting number. People can opt out in any reasonable way, and <a href="{REVOKE}" rel="noopener">FCC rules</a> give you no more than 10 business days to honor it. Aim for right away.</li>
    <li><strong>Calls:</strong> the FCC says <a href="{FCC}" rel="noopener">telemarketing calls to homes</a> are not allowed before 8am or after 9pm.</li>
    <li><strong>Emails:</strong> marketing emails need an honest subject line, your postal address and a way to unsubscribe, as the <a href="{FTC}" rel="noopener">FTC’s CAN-SPAM guide</a> explains.</li>
    <li><strong>Law firms:</strong> <a href="{ABA}" rel="noopener">ABA Model Rule 7.3</a> limits live contact, such as phone calls, with people who have not contacted you. Replying to someone who asked you to call is a different case, but check your state’s version.</li>
  </ul>

  <h2 id="industry">What changes for home services, clinics and law firms?</h2>
  <ul>
    <li><strong>Home services:</strong> ask for a photo early. It lets you give a rough price or send the right person, and it is easy for the homeowner to do. See <a href="../../industries/home-services/">home service businesses</a>.</li>
    <li><strong>Medical and dental practices:</strong> talk about times and insurance, never symptoms or treatment. Keep health details for the visit. See <a href="../../industries/dental/">dental and medical practices</a>.</li>
    <li><strong>Law firms:</strong> ask for the area of law and the names involved, so you can check for conflicts before anyone shares the facts. See <a href="../../industries/law/">law firms</a>.</li>
  </ul>
  <p>You can run this plan by hand with a calendar. Once you get more leads than you can track, a system can send each step and stop when someone answers. My <a href="../../solutions/lead-follow-up/">lead follow-up page</a> shows how I set that up, and 14 days of follow-up on every lead is part of the <a href="../../pricing/">Premium plan</a>.</p>

  <h2 id="faq">FAQ</h2>
{faq_html}
  <div class="sources"><b>Sources and further reading</b><ul>
    <li><a href="{HBR}" rel="noopener">Harvard Business Review: The Short Life of Online Sales Leads (2011)</a></li>
    <li><a href="{FCC}" rel="noopener">FCC: Stop Unwanted Robocalls and Texts</a></li>
    <li><a href="{REVOKE}" rel="noopener">Federal Register: Strengthening the Ability of Consumers To Stop Robocalls (FCC, 2024)</a></li>
    <li><a href="{FTC}" rel="noopener">FTC: CAN-SPAM Act compliance guide for business</a></li>
    <li><a href="{ABA}" rel="noopener">American Bar Association: Model Rule 7.3</a></li>
  </ul></div>

  <div class="related"><b>Related tools and guides</b><ul>
    <li><a href="../speed-to-lead-calculator/">Speed to lead calculator</a></li>
    <li><a href="../missed-call-text-back-generator/">Missed call text back message generator</a></li>
    <li><a href="../review-request-generator/">Review request message generator</a></li>
    <li><a href="../../blog/automated-lead-follow-up/">How to follow up with leads automatically</a></li>
    <li><a href="../../services/lead-generation/">Lead generation systems</a></li>
    <li><a href="../">All free tools</a></li>
  </ul></div>

  <div class="cta">
    <h2>Want every lead followed up on time?</h2>
    <p>Book a free 30-minute call and I will show you how this plan can run on its own and stop when someone replies.</p>
    <a class="btn" href="../../#book">Book a free call →</a>
  </div>
</article>

{chrome.footer('../../')}
<script>
(function(){{
  var IND={json.dumps(IND, ensure_ascii=False)};
  var SRC={json.dumps(SRC, ensure_ascii=False)};
  var $=function(i){{return document.getElementById(i)}},used=false,own=false;
  var KEY={{fsInd:'ind',fsSrc:'from',fsLen:'days',fsName:'name',fsWho:'who',fsLink:'link',fsT:'text',fsE:'email',fsC:'call',fsStop:'stop'}},SEL=['fsInd','fsSrc','fsLen'],CHK=['fsT','fsE','fsC','fsStop'];
  var KIND={{T:'Text',E:'Email',C:'Call'}};
  function first(){{var p=($('fsDay').value||'').split('-');var d=p.length===3?new Date(+p[0],p[1]-1,+p[2]):new Date();return isNaN(d)?new Date():d}}
  // every step: day, channel(s) in order of preference, when, {{T,E,C}} wording
  function plan(){{
    var d=IND[$('fsInd').value],s=$('fsSrc').value,o=SRC[s],len=+$('fsLen').value,biz=$('fsName').value.trim()||d[5],who=$('fsWho').value.trim(),link=$('fsLink').value.trim();
    var on={{T:$('fsT').checked,E:$('fsE').checked,C:$('fsC').checked}},stop=$('fsStop').checked?' Reply STOP to opt out.':'';
    var me="it's "+(who?who+' from '+biz:biz),say=(who||'[your name]')+' from '+biz,missed=s==='call';
    var hi='Hi [Name], '+me+'. ',bye='\\n\\n'+(who?who+'\\n':'')+biz+'\\n[Business address] | [Unsubscribe link]',priv=d[7]?'\\n\\n'+d[7]:'';
    var vm=on.T?'I also sent you a text. Reply there or call me back, whichever is easier.':'Please call me back when you have a minute.';
    var S={{
      t1:[1,'T',missed?'within 1 minute':(s==='shared'?'right after the call':'within 5 minutes'),{{T:(missed?'Hi, '+me+'. ':hi)+o[1]+' '+d[2]+stop}}],
      c1:[1,'C',s==='shared'?'within 5 minutes':(on.T?'right after the text':'within 5 minutes'),{{C:(missed?'"Hi, this is '+say+'. You called us earlier and we missed you, so I\\'m calling back. What can we help you with?"':'"Hi [Name], this is '+say+'. I\\'m calling about '+d[1]+'. Is now a good time for two quick questions?"')+'\\n\\nVoicemail: "Hi, this is '+say+(missed?', returning your call. ':', calling about '+d[1]+'. ')+vm+'"'}}],
      e1:[1,'E','within the hour',{{E:'Subject: '+o[2]+'\\n\\nHi [Name],\\n\\n'+o[1]+' One quick question so we can help you faster: '+d[2]+'\\n\\nOnce I have your answer, I will send you two times for '+d[3]+'.'+(link?' You can also pick one yourself here: '+link:'')+priv+bye}}],
      c2:[s==='shared'?1:2,'C',s==='shared'?'2 to 3 hours later':'at a different time of day',{{C:'"Hi [Name], this is '+say+' again. What would help you most right now, a time for '+d[3]+' or an answer to a question?"\\n\\nNo answer? Hang up without a second voicemail.'}}],
      t2:[2,'T','in the afternoon',{{T:hi+'We have [day and time] or [day and time] open for '+d[3]+'. Does either work for you?'+(link?' You can also pick a time here: '+link:'')+stop}}],
      e2:[4,'E','in the morning',{{E:'Subject: 3 things to have ready\\n\\nHi [Name],\\n\\nWhether you choose us or someone else, these three things will save you time:\\n\\n'+d[4].map(function(x,i){{return (i+1)+'. '+x}}).join('\\n')+'\\n\\nIf you have a question first, reply to this email and I will answer it.'+(link?' If you are ready, pick a time here: '+link:'')+priv+bye}}],
      t3:[len===7?4:7,'T','late morning',{{T:hi+'Do you still need help with '+d[1]+'? A quick yes or no is fine.'+stop}}],
      c3:[10,'C','late afternoon',{{C:'"Hi [Name], this is '+say+'. I don\\'t want to keep calling, so this is my last one. Are you still thinking about it, or is it taken care of?"\\n\\nVoicemail: "Hi [Name], '+say+'. This is my last call. If you still want help with '+d[1]+', my number is [your number]."'}}],
      e3:[18,'E','in the morning',{{E:'Subject: Still deciding?\\n\\nHi [Name],\\n\\nIf you are comparing options or waiting for the right time, that\\'s fine.\\n\\nIs one thing holding you up, such as the price, the timing or something you would like explained? Tell me which one, and I\\'ll give you a straight answer.'+bye}}],
      end:[len,'TEC','late morning',{{T:hi+'I haven\\'t heard back, so I will pause here. If you still need us, just reply and I will pick it up again.'+stop,
        E:'Subject: Closing your request for now\\n\\nHi [Name],\\n\\nI haven\\'t heard back, so I will stop checking in for now. If you still need us, reply to this email and I will pick it up again.'+bye,
        C:'Voicemail: "Hi [Name], this is '+say+'. I haven\\'t heard back, so I will stop calling for now. If you still need us, my number is [your number]."'}}]}};
    var order=(s==='shared'?['c1','t1','e1','c2','t2']:['t1','c1','e1','c2','t2']).concat(len===7?['t3']:['e2','t3'],len===30?['c3','e3']:[],['end']);
    var base=first();
    return order.map(function(k){{var x=S[k],ch=x[1].split('').filter(function(c){{return on[c]}})[0];if(!ch)return null;
      var day=x[0],dt=new Date(base.getFullYear(),base.getMonth(),base.getDate()+day-1);if(day>1&&dt.getDay()===0){{day++;dt.setDate(dt.getDate()+1)}}
      return {{day:day,date:dt.toLocaleDateString('en-US',{{weekday:'short',month:'short',day:'numeric'}}),when:x[2],ch:ch,msg:x[3][ch]}}}}).filter(Boolean);
  }}
  function seg(n){{return n<=160?1:Math.ceil(n/153)}}
  function esc(t){{return t.replace(/&/g,'&amp;').replace(/</g,'&lt;')}}
  function nice(w){{return w.charAt(0).toUpperCase()+w.slice(1)}}
  function update(){{
    var P=plan(),n={{T:0,E:0,C:0}};P.forEach(function(p){{n[p.ch]++}});
    if(!P.length){{$('fsSum').textContent='No steps yet';$('fsSub').textContent='Tick at least one way to reach the lead.';$('fsList').innerHTML='';$('fsTip').textContent='Text and phone are the two best places to start.';return}}
    var bits=[['T','text'],['E','email'],['C','call']].filter(function(b){{return n[b[0]]}}).map(function(b){{return n[b[0]]+' '+b[1]+(n[b[0]]>1?'s':'')}});
    $('fsSum').textContent=P.length+' step'+(P.length>1?'s':'')+' in '+$('fsLen').value+' days';
    $('fsSub').textContent=(bits.length>1?bits.slice(0,-1).join(', ')+' and '+bits[bits.length-1]:bits[0])+', from '+P[0].date+' to '+P[P.length-1].date;
    $('fsTip').innerHTML='<b>'+SRC[$('fsSrc').value][0].split(' (')[0]+':</b> '+SRC[$('fsSrc').value][3];
    $('fsList').innerHTML=P.map(function(p,i){{var c=p.msg.length,s=seg(c);return '<li class="mg__m"><div class="fs__h"><b>Day '+p.day+' · '+p.date+'</b><span class="fs__c">'+KIND[p.ch]+'</span></div><span class="fs__w">'+nice(p.when)+'</span><p>'+esc(p.msg)+'</p><div class="mg__f"><span>'+(p.ch==='T'?c+' characters · '+s+' text'+(s>1?'s':''):(p.ch==='E'?p.msg.split(/\\s+/).length+' words':'Call script'))+'</span><button type="button" data-i="'+i+'" aria-label="Copy step '+(i+1)+'">Copy</button></div></li>'}}).join('');
  }}
  function whole(){{return 'LEAD FOLLOW-UP PLAN\\n'+$('fsInd').selectedOptions[0].text+' · '+$('fsSrc').selectedOptions[0].text+' · '+$('fsLen').value+' days\\nStop when the person replies, books or asks you to stop.\\n\\n'+plan().map(function(p,i){{return (i+1)+'. DAY '+p.day+' ('+p.date+'), '+p.when+': '+KIND[p.ch].toUpperCase()+'\\n'+p.msg}}).join('\\n\\n---\\n\\n')}}
  function ev(n,x){{if(window.gtag)gtag('event',n,Object.assign({{tool:'{SLUG}'}},x||{{}}))}}
  function copy(t,b,ok){{var h=b.__h||(b.__h=b.textContent);var done=function(){{b.textContent=ok||'Copied';setTimeout(function(){{b.textContent=h}},1500)}};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,function(){{prompt('Copy this text',t)}});else prompt('Copy this text',t)}}
  $('fsList').addEventListener('click',function(e){{var b=e.target.closest('button[data-i]');if(!b)return;copy(plan()[+b.dataset.i].msg,b);ev('tool_result_shared',{{kind:'copy_message'}})}});
  $('fsAll').addEventListener('click',function(){{copy(whole(),this,'Plan copied');ev('tool_result_shared',{{kind:'copy_plan'}})}});
  $('fsPrint').addEventListener('click',function(){{ev('tool_result_shared',{{kind:'print'}});window.print()}});
  function touch(){{if(!used){{used=true;ev('tool_used')}}update()}}
  $('fsLen').addEventListener('change',function(){{own=true}});
  $('fsInd').addEventListener('change',function(){{if(!own)$('fsLen').value=IND[this.value][6]}});
  Object.keys(KEY).concat('fsDay').forEach(function(i){{$(i).addEventListener(SEL.indexOf(i)>=0||CHK.indexOf(i)>=0||i==='fsDay'?'change':'input',touch)}});
  function link(){{return location.origin+location.pathname+'?'+Object.keys(KEY).map(function(i){{return KEY[i]+'='+encodeURIComponent(CHK.indexOf(i)>=0?($(i).checked?1:0):$(i).value)}}).join('&')}}
  $('fsCopy').addEventListener('click',function(){{ev('tool_result_shared',{{kind:'link'}});copy(link(),this,'Link copied')}});
  $('fsBook').addEventListener('click',function(){{ev('calculator_cta',{{industry:$('fsInd').value}})}});
  var lf=document.querySelector('.ac__lead');if(lf)lf.leadExtra=function(){{return 'Industry: '+$('fsInd').selectedOptions[0].text+'; source: '+$('fsSrc').selectedOptions[0].text+'; '+$('fsSum').textContent+' ('+$('fsSub').textContent+'); business '+($('fsName').value||'-')+'; plan: '+link()}};
  var t=new Date();$('fsDay').value=t.getFullYear()+'-'+('0'+(t.getMonth()+1)).slice(-2)+'-'+('0'+t.getDate()).slice(-2);
  $('fsLen').value=IND[$('fsInd').value][6];
  var q=new URLSearchParams(location.search);
  Object.keys(KEY).forEach(function(i){{var v=q.get(KEY[i]);if(v===null)return;if(CHK.indexOf(i)>=0)$(i).checked=v!=='0';else if(SEL.indexOf(i)>=0){{if([].some.call($(i).options,function(o){{return o.value===v}})){{$(i).value=v;if(i==='fsLen')own=true;if(i==='fsInd'&&!q.get('days'))$('fsLen').value=IND[v][6]}}}}else $(i).value=v.slice(0,120)}});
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
