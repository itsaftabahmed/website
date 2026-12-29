(() => {
'use strict';
const one=(s,root=document)=>root.querySelector(s),all=(s,root=document)=>[...root.querySelectorAll(s)];
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const money=n=>new Intl.NumberFormat('en-US',{style:'currency',currency:'USD',maximumFractionDigits:0}).format(n);
const rise=(el,dy=12)=>{if(!reduce)el.animate([{opacity:0,transform:'translateY('+dy+'px)'},{opacity:1,transform:'translateY(0)'}],{duration:390,easing:'cubic-bezier(.2,.7,.2,1)'})};
const nav=one('#nav'),topics=all('.menu-switch');
const tablet=matchMedia('(max-width:1120px)');
let activeTopic;
function menu(which){
  activeTopic=which;
  topics.forEach(b=>{
    const yes=b===which;
    b.setAttribute('aria-expanded',yes);
    const items=b.nextElementSibling;items.hidden=!yes;
    if(yes&&!reduce)all('.choice',items).forEach((a,i)=>a.animate([{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'translateY(0)'}],{duration:300,delay:25*i,fill:'backwards'}));
  });
}
function closeNav(){
 menu(null);nav.classList.remove('open');
 one('#navToggle').setAttribute('aria-expanded','false');one('#navToggle').setAttribute('aria-label','Open menu');
}
topics.forEach(b=>{
 b.addEventListener('click',()=>menu(activeTopic===b?null:b));
 b.addEventListener('keydown',e=>{if(e.key==='ArrowDown'){e.preventDefault();menu(b);one('.choice',b.nextElementSibling).focus()}});
});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&activeTopic){const b=activeTopic;closeNav();(tablet.matches?one('#navToggle'):b).focus()}
},true);
nav.addEventListener('focusout',e=>{if(e.relatedTarget&&!nav.contains(e.relatedTarget))menu(null)});
document.addEventListener('click',e=>{
 if(!e.target.closest('.v-menu'))menu(null);
 if(e.target.closest('.v-drop a,.v-drop button,#navLinks>a'))closeNav();
 if(e.target.closest('#navToggle'))menu(null);
});
tablet.addEventListener('change',closeNav);
function show(d){
 if(d.open)return;
 if(document.activeElement?.closest('.v-drop')||document.activeElement?.closest('.abot-say')){
   const parent=document.activeElement.closest('.v-menu');
   (parent?(tablet.matches?one('#navToggle'):one('.menu-switch',parent)):one('#abot')).focus({preventScroll:true});
 }
 closeNav();d.showModal();d.scrollTop=0;
}
function scrollToBlock(el){el.scrollIntoView({block:'start',behavior:reduce?'instant':'smooth'})}

const form=one('#messageForm'),api='https://site-api.itsaftabahmedhere.workers.dev';
async function submit(path,values,signal){
 const result=await fetch(api+path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(values),signal,credentials:'omit'});
 const data=await result.json();
 if(!result.ok)throw new Error('Unable to send');
 return data;
}
form.addEventListener('submit',async e=>{
 e.preventDefault();
 const button=one('button[type=submit]',form),msg=one('.lead__msg',form);
 if(button.disabled||!form.reportValidity())return;
 const data=Object.fromEntries(new FormData(form));
 if(data.website)return;
 if(!data.name.trim()){form.elements.namedItem('name').focus();msg.textContent='Please enter your name.';return}
 button.disabled=true;button.setAttribute('aria-busy','true');msg.className='lead__msg';msg.textContent='Sending your message…';
 const ctrl=new AbortController(),timeout=setTimeout(()=>ctrl.abort(),15000);
 try{
  const result=await submit('/lead',{kind:'contact',page:location.pathname,...data},ctrl.signal);
  if(!result.ok)throw new Error(result.error||'Failed');
  form.reset();if(window.gtag)gtag('event','generate_lead',{lead_kind:'contact'});if(window.fbq)fbq('track','Lead');msg.className='lead__msg ok';msg.textContent='Thank you! I’ll reply within one business day.';
 }catch(error){
  msg.className='lead__msg err';
  msg.innerHTML=error.message==='email'?'Please check your email.':'Delivery could not be confirmed. Your entries are still here. <a href="https://iamaftabahmed.com/#book" target="_blank" rel="noopener">Use the original form</a> or <a href="mailto:hello@iamaftabahmed.com">email Aftab</a>.';
 }finally{clearTimeout(timeout);button.disabled=false;button.removeAttribute('aria-busy')}
});
form.addEventListener('input',()=>{one('.lead__msg',form).textContent=''});
// Only load the existing calendar after someone asks to book.
const calendar=one('#calendar'),inline=one('#inlineCal');
let calendarBooted=false;
function booking(){
 show(calendar);
 if(calendarBooted)return;
 calendarBooted=true;
 const wait=one('.calWait');
 const failure=()=>{if(wait?.isConnected)wait.innerHTML='If the calendar doesn’t load, <a class="v-link" href="https://cal.com/aftab-ahmed-4rjr3m/30min" target="_blank" rel="noopener" data-external>choose a time on Cal.com</a>.'};
 const check=new MutationObserver(()=>{
   const f=one('iframe',inline);
   if(!f)return;
   f.title='Choose a 30-minute appointment with Aftab';
   wait?.remove();check.disconnect();
 });
 check.observe(inline,{childList:true,subtree:true});
 const c=window,ns='aftab';
 if(!c.Cal){
   const load=document.createElement('script');
   load.src='https://app.cal.com/embed/embed.js';load.async=true;load.onerror=failure;
   const queue=function(){queue.q.push(arguments)};queue.q=[];queue.ns={};queue.loaded=true;
   c.Cal=queue;
   const embed=function(){embed.q.push(arguments)};embed.q=[];queue.ns[ns]=embed;
   embed('init',ns,{origin:'https://app.cal.com'});queue('initNamespace',ns);
   document.head.append(load);
 }else c.Cal('init',ns,{origin:'https://app.cal.com'});
 const cal=c.Cal.ns[ns];
 cal('inline',{elementOrSelector:'#inlineCal',config:{layout:'month_view',theme:'dark',useSlotsViewOnSmallScreen:'true'},calLink:'aftab-ahmed-4rjr3m/30min'});
 cal('ui',{theme:'dark',cssVarsPerTheme:{dark:{'cal-brand':'#ef2130'}},hideEventTypeDetails:true,layout:'month_view'});
 setTimeout(failure,8000);
}
document.addEventListener('click',e=>{
 const link=e.target.closest('a[href^="https://cal.com/"]:not([data-external])');
 if(!link||e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
 e.preventDefault();booking();
});
const split=one('#split'),wipe=one('#wipe'),staff=one('#staffCost');
function compare(){
 const n=Number(split.value);
 wipe.style.setProperty('--cut',n+'%');split.setAttribute('aria-valuetext',n+'% AI and '+(100-n)+'% manual');
 all('[data-split]').forEach(b=>b.setAttribute('aria-pressed',String(n===+b.dataset.split)));
}
split.addEventListener('input',compare);
all('[data-split]').forEach(b=>b.addEventListener('click',()=>{
 wipe.classList.add('ease');split.value=b.dataset.split;compare();setTimeout(()=>wipe.classList.remove('ease'),450)
}));
function cost(){
 const n=Number(staff.value)-997;
 one('#staffAmount').textContent=money(Number(staff.value));
 one('#staffDelta').textContent=n===0?'Equal monthly cost.':'The plan costs '+money(Math.abs(n))+(n>0?' less':' more')+' per month.';
 staff.setAttribute('aria-valuetext',money(Number(staff.value)));
}
staff.addEventListener('input',cost);compare();cost();
const plans=['Get Found','Get Leads','Full Growth System'],fees=[297,497,997];
const quiz=one('#quiz'),question=one('#question'),options=one('#options');
const questions=[
 ['What would help you most?',['Follow up with leads I already have','Bring in new leads','Answer phone calls around the clock']],
 ['Where do you want to reach people?',['My website and existing contacts','Facebook and Instagram ads','Google Ads and social media']],
 ['How should new inquiries get a reply?',['Automatic texts and reminders','An assistant that chats on my website','An AI receptionist that answers calls']]
];
let responses=[],manualPlan=false;
function setPlan(n){
 const btn=one('[data-plan="'+n+'"]');btn.click();
 one('#roiPlan').value=String(fees[n]);
}
all('[data-plan]').forEach(b=>b.addEventListener('click',e=>{if(e.isTrusted)manualPlan=true;one('#roiPlan').value=String(fees[+b.dataset.plan])}));
function quizStep(){
 const i=responses.length,done=i===3;
 one('#qTrack').textContent=done?'Your recommended plan':'Question '+(i+1)+' of 3';
 one('.quiz-rail i').style.width=Math.min((i+1)*100/3,100)+'%';
 one('#qBack').hidden=!i;one('#qReset').hidden=!i;
 options.replaceChildren();
 if(!done){
  question.textContent=questions[i][0];
  questions[i][1].forEach((label,k)=>{
   const b=document.createElement('button');b.className='answer';b.textContent=label;
   b.addEventListener('click',()=>{responses.push(k);quizStep()});options.append(b);
  });
 }else{
  const tier=Math.max(...responses);
  question.textContent=plans[tier];
  const reason=tier===0?'You can follow up with your current leads through a website, CRM and reminders.':tier===1?'This covers Facebook and Instagram campaigns, follow-up and a website chat assistant.':'This includes Google Ads, Meta ads and an AI receptionist for phone calls.';
  options.innerHTML='<strong>'+money(fees[tier])+' per month</strong><p>'+reason+'</p><p>Three months to start. Ad spend is separate.</p><button class="btn btn--red">See this plan</button>';
  one('button',options).onclick=()=>{quiz.close();manualPlan=true;setPlan(tier);one('#planTip').textContent='Your match · '+plans[tier];one('#planDescription').textContent=reason;scrollToBlock(one('#pricing'))};
 }
 question.focus({preventScroll:true});rise(options);
}
one('#qBack').onclick=()=>{responses.pop();quizStep()};
one('#qReset').onclick=()=>{responses=[];quizStep()};
all('[data-quiz]').forEach(b=>b.addEventListener('click',()=>{responses=[];show(quiz);quizStep()}));

const cases = [
 {
  "slug": "hvac",
  "location": "HVAC · Austin, Texas",
  "name": "Turning more inquiries into booked service calls",
  "duration": "90 days",
  "problem": "The business received inquiries while its technicians were out on jobs. The owner handled callbacks between service visits, and new leads were scattered across email, voicemail and a spreadsheet.",
  "solution": "The system connects Google Ads to a landing page focused on residential HVAC services. An inquiry form collects the service needed, ZIP code and preferred callback time. Every submission creates a CRM record and sends an acknowledgment. The office receives a notification, while follow-up tasks flag inquiries awaiting contact. Staff confirm availability before booking a service visit.",
  "tracked": [
   "First response time",
   "Booked service calls",
   "Weekly time spent on inquiry admin"
  ]
 },
 {
  "slug": "flooring",
  "location": "Flooring · Charlotte, North Carolina",
  "name": "Helping homeowners take the next step",
  "duration": "12 weeks",
  "problem": "The business's ads generated messages, but staff often lacked the details needed to arrange an estimate. They repeatedly asked about flooring type, room size and location.",
  "solution": "Separate landing pages explain hardwood installation and luxury vinyl flooring. Each page includes an inquiry form collecting basic project details and the homeowner's preferred consultation time. New requests enter a CRM with a task for the estimator. A short acknowledgment explains the next step, and reminders help the team follow up with homeowners who have requested an estimate.",
  "tracked": [
   "Scheduled estimates",
   "Completeness of project details",
   "Time spent on follow-up"
  ]
 },
 {
  "slug": "insurance",
  "location": "Insurance · Columbus, Ohio",
  "name": "Bringing quote inquiries into one process",
  "duration": "10 weeks",
  "problem": "Quote inquiries arrived through website forms, ad campaigns and direct messages. Agents managed their own notes, making it difficult to identify unanswered requests.",
  "solution": "All inquiry sources feed into a shared CRM. Requests are organized by the insurance category the prospect selects and assigned to an agent. The system sends a receipt confirmation and creates follow-up tasks. Licensed agents remain responsible for discussing coverage, giving recommendations and preparing quotes.",
  "tracked": [
   "Inquiries contacted within one business day",
   "Booked consultations",
   "Unassigned requests"
  ]
 },
 {
  "slug": "dental",
  "location": "Dental · Raleigh, North Carolina",
  "name": "Making new-patient inquiries easier to manage",
  "duration": "90 days",
  "problem": "The front desk balanced patient arrivals, phone calls and online inquiries. Prospective patients who contacted the practice outside office hours waited until staff returned.",
  "solution": "A website assistant answers practice-approved questions about opening hours, location and how to request an appointment. It captures minimal contact information and passes appointment requests to the front desk. Staff review requests and confirm appointments. Questions about symptoms or treatment go directly to the practice team.",
  "tracked": [
   "Confirmed appointments",
   "Callback time",
   "Time spent on administrative inquiries"
  ]
 },
 {
  "slug": "real-estate",
  "location": "Real estate · Tampa, Florida",
  "name": "Keeping property inquiries moving",
  "duration": "8 weeks",
  "problem": "The agency's agents received property inquiries through several channels. Requests were forwarded manually, and agents sometimes lacked a clear record of which listing a prospect was interested in.",
  "solution": "Property landing pages pass the listing reference and inquiry details into the CRM. Each request is assigned to an agent and triggers an acknowledgment. Agents receive follow-up tasks, record contact attempts and arrange showings. Confirmed showing details feed into reminder messages.",
  "tracked": [
   "Agent response time",
   "Booked showings",
   "Inquiries awaiting follow-up"
  ]
 },
 {
  "slug": "roofing",
  "location": "Roofing · Denver, Colorado",
  "name": "Following up on estimate requests",
  "duration": "12 weeks",
  "problem": "The owner managed estimate requests alongside site visits and project supervision. Requests often lacked essential details, and follow-up depended on handwritten notes.",
  "solution": "A focused landing page collects the property location, type of roofing request and preferred callback window. Optional photo uploads help staff understand the request before calling. The CRM gives each inquiry a status and creates follow-up tasks. Inspection reminders are sent once staff confirm a time with the homeowner.",
  "tracked": [
   "Scheduled inspections",
   "Same-day callbacks",
   "Weekly time spent on inquiry admin"
  ]
 },
 {
  "slug": "accounting",
  "location": "Accounting · Manchester, United Kingdom",
  "name": "Organizing consultation and onboarding requests",
  "duration": "90 days",
  "problem": "The firm received inquiries about bookkeeping, payroll and year-end accounts through a general contact form. Staff repeatedly had to clarify what each prospect needed before arranging a call.",
  "solution": "A consultation form collects business type, service interest and preferred contact time. Inquiries enter the CRM with tasks for the right team member. Once the firm accepts a client, an onboarding checklist assigns responsibilities and sends instructions for submitting documents through the firm's secure portal.",
  "tracked": [
   "Completeness of consultation requests",
   "Onboarding turnaround",
   "Administrative workload"
  ]
 },
 {
  "slug": "med-spa",
  "location": "Med spa · Scottsdale, Arizona",
  "name": "Helping inquiries become consultations",
  "duration": "10 weeks",
  "problem": "The clinic received interest through social media but struggled to keep track of consultation requests. Staff handled messages between appointments, and the next step was often unclear to prospective clients.",
  "solution": "Campaigns send visitors to a consultation page that explains the booking process clearly. Inquiries enter a CRM and trigger an acknowledgment explaining when staff will respond. Clinic staff handle suitability questions and confirm consultations. Reminders share appointment information once a booking is agreed.",
  "tracked": [
   "Confirmed consultations",
   "First response time",
   "Consultation attendance"
  ]
 },
 {
  "slug": "law",
  "location": "Law firm · Phoenix, Arizona",
  "name": "Making initial inquiries easier to track",
  "duration": "90 days",
  "problem": "The firm received prospective-client inquiries through phone messages and its website. Staff copied details by hand into separate records, which made intake status hard to track.",
  "solution": "An initial inquiry form collects minimal contact details and a broad matter category, and steers people away from submitting confidential case details. Requests enter an intake pipeline and create a staff review task. The firm handles conflict checks, suitability decisions and legal discussions before confirming the next step.",
  "tracked": [
   "Inquiries reviewed within one business day",
   "Staff assignment",
   "Time spent entering details"
  ]
 },
 {
  "slug": "chiropractic",
  "location": "Chiropractic · Nashville, Tennessee",
  "name": "Creating a clearer appointment-request journey",
  "duration": "12 weeks",
  "problem": "The practice's website attracted visitors but offered only a general contact form with little guidance about booking. The front desk had to clarify whether people wanted practice information or an appointment.",
  "solution": "A new-patient landing page explains the appointment-request process and provides practice-approved administrative information. Requests enter a central queue, trigger an acknowledgment and notify the front desk. Staff answer clinical questions and confirm availability. Confirmed bookings receive reminders.",
  "tracked": [
   "Appointment requests",
   "Confirmed first appointments",
   "First response time"
  ]
 }
];

const sectors={
 hvac:[0,2,'Respond to service inquiries while your technicians are out on calls.','Reach people on Google and answer service calls after hours.'],
 floor:[1,1,'Collect room sizes and flooring preferences before the estimator calls.','Use Meta ads to find homeowners and follow up on estimate requests.'],
 insure:[2,0,'Bring quote requests together and assign an agent to each one.','Route quote requests to the right agent and schedule a follow-up.'],
 dental:[3,1,'Help new patients request a visit when the front desk is busy.','Let website visitors ask about hours and request their first visit.'],
 realty:[4,0,'Keep track of the listing and the agent for every showing request.','Assign leads to an agent and send reminders for showings.'],
 roof:[5,2,'Capture the property location and a good time to call before the inspection.','Use Google Ads and respond to inspection requests after hours.'],
 medspa:[7,1,'Move social media inquiries into a clear consultation schedule.','Connect social ads to consultation requests and booking reminders.'],
 law:[8,0,'Track initial inquiries and assign the next step to a team member.','Keep intake details organized and prompt the team to call back.'],
 plumb:[0,2,'','Reach people on Google and answer service calls after hours.'],
 junk:[5,2,'','Reach people on Google and book pickups from a photo.'],
 fitness:[-1,1,'A first-time visitor picks a trial class and gets a reminder before it starts.','Promote trial classes on social media and follow up with each new member.']
};
const studyButton=one('[data-study]'),caseCard=one('.focus-case'),reader=one('#reader');
const stories=all('.ttrack .tcard:not([aria-hidden])');
let current='hvac',readingCase=false,at=0,preference='';
function highlight(key,chosen=false){
 if(!sectors[key])return;
 const [index,level,blurb,guide]=sectors[key],study=cases[index],entry=one('[data-industry="'+key+'"]');
 current=key;
 if(chosen){
   preference=key;
   if(!manualPlan){
     setPlan(level);
     one('#planTip').textContent=entry.innerText.trim()+' · '+plans[level];
     one('#planDescription').textContent=guide+' Take the quiz to refine this suggestion.';
   }
   const ix=level===2?'t-mkt':level===1?'t-ai':'t-auto';
   all('.tile').forEach(t=>t.classList.toggle('featured',t.classList.contains(ix)));
 }
 one('.case-symbol').replaceChildren(one('svg',entry).cloneNode(true));
 one('#caseLocation').textContent=study?'Case study · '+study.location:'Fitness · Illustrative example';
 one('#caseHeadline').textContent=study?study.name:'From a trial request to a first class';
 const page=one('#sectorPage'),pg={dental:['dental','See the dental and medical page'],law:['law','See the law firms page']}[key]||['home-services','See the home services page'];
 page.href='https://iamaftabahmed.com/industries/'+pg[0]+'/';page.textContent=pg[1];
 studyButton.textContent=study?'Read case study':'Explore services';
 if(chosen)rise(caseCard);
}
document.addEventListener('sector',e=>highlight(e.detail,true));
document.addEventListener('demo-state',e=>{if(e.detail.key!==current)highlight(e.detail.key)});
highlight(current);
all('[data-industry]').forEach(btn=>btn.addEventListener('click',()=>{
 closeNav();document.dispatchEvent(new CustomEvent('pick-sector',{detail:btn.dataset.industry}));scrollToBlock(one('#industries'));
}));
function put(parent,tag,text,cls=''){
 const el=document.createElement(tag);el.textContent=text;el.className=cls;parent.append(el);return el;
}
function reading(which,isCase){
 const max=isCase?cases.length:stories.length;
 at=(which+max)%max;readingCase=isCase;
 const body=one('#storyBody');body.replaceChildren();
 if(isCase){
  const c=cases[at];
  one('#storyKind').textContent=c.location+' · '+c.duration;
  one('#storyName').textContent=c.name;
  put(body,'h3','The challenge');put(body,'p',c.problem);
  put(body,'h3','What changed');put(body,'p',c.solution);
  put(body,'h3','What we tracked');const items=put(body,'ul','');
  c.tracked.forEach(line=>put(items,'li',line));
  put(body,'a','Open published case study','v-link').href='https://iamaftabahmed.com/case-studies/#'+c.slug;
 }else{
  const original=stories[at];
  one('#storyKind').textContent='Client story';
  one('#storyName').textContent=one('figcaption b',original).textContent;
  put(body,'small',one('figcaption small',original).textContent);
  const result=one('.tcard__m',original);
  if(result)put(body,'strong',result.textContent.trim());
  put(body,'blockquote',(q=>q.dataset.full||q.textContent)(one('blockquote',original)));
  const related=put(body,'button','Explore a related case study','v-link');
  related.onclick=()=>reading([4,3,1,8,6,2,6,0,5][at],true);
 }
 one('#storyIndex').textContent=(at+1)+' / '+max;
 show(reader);rise(body);
}
all('[data-client]').forEach(b=>b.addEventListener('click',()=>reading(Number(b.dataset.client),false)));
one('#prevStory').onclick=()=>reading(at-1,readingCase);
one('#nextStory').onclick=()=>reading(at+1,readingCase);
studyButton.addEventListener('click',()=>{const i=sectors[current][0];if(i<0)scrollToBlock(one('#services'));else reading(i,true)});
reader.addEventListener('keydown',e=>{if(['ArrowLeft','ArrowRight'].includes(e.key))reading(at+(e.key==='ArrowRight'?1:-1),readingCase)});

// Match the five live profiles supported by the original demonstration.
const profiles={
 hvac:['Cool Air Heating & Cooling','How can I help with your heating or cooling?','We’re open Monday to Saturday from 7 am to 7 pm.','A diagnostic visit is $89 and is credited toward the repair.','service visit'],
 dental:['Bright Smile Dental','How can I help you today?','We’re open weekdays from 8 am to 5 pm and Saturdays from 9 am to 1 pm.','The team confirms prices and insurance coverage before the appointment.','visit'],
 law:['Carter & Hayes Law','Can I help you arrange a consultation? Please keep personal details private.','Office hours are weekdays from 9 am to 5 pm.','The first 20 minutes are free. An attorney can explain any further fees.','consultation'],
 medspa:['Glow Studio Med Spa','Would you like to arrange a consultation?','We’re open Tuesday to Saturday from 10 am to 7 pm.','We start with a free 15-minute consultation to discuss pricing.','consultation'],
 realestate:['Parkside Realty','Are you interested in buying or selling a home?','We’re available daily from 9 am to 7 pm.','A home valuation call is free.','showing']
};
const lab=one('#lab'),kind=one('#chatKind'),ask=one('#ask'),entry=one('#askText'),log=one('#log'),suggest=one('#suggest');
let history=[],busy=false,simulated=false,waiting=false,request=null;
function bubble(side,txt){
 const line=put(log,'div',txt,'bubble '+side);
 log.scrollTop=log.scrollHeight;return line;
}
function choices(options){
 suggest.replaceChildren();
 for(const text of options){
  const button=put(suggest,'button',text);
  button.type='button';button.onclick=()=>{entry.value=text;entry.focus()};
 }
}
function newChat(){
 request?.abort();request=null;history=[];busy=false;simulated=false;waiting=false;
 ask.reset();one('button',ask).disabled=false;
 log.replaceChildren();const item=profiles[kind.value];
 one('#originalDemo').href='https://iamaftabahmed.com/demo/#'+kind.value;
 const greeting='Hi, this is '+item[0]+'. '+item[1];
 bubble('assistant',greeting);history.push({role:'assistant',content:greeting});
 choices(['What are your hours?','How much is it?','Can I book a '+item[4]+'?']);
}
function guided(txt){
 const item=profiles[kind.value];
 if(/hours|open|weekend|close/i.test(txt))return item[2]+' Would you like to book a '+item[4]+'?';
 if(/price|cost|much|fee/i.test(txt))return item[3]+' Would you like to pick a time?';
 if(waiting&&/10|2|morning|afternoon/i.test(txt)){
  waiting=false;choices(['Try another time','What are your hours?']);
  return 'Example booking confirmed for Tuesday at '+(/10|morning/i.test(txt)?'10 am':'2 pm')+'. No real appointment was made.';
 }
 if(/appointment|available|schedule|book|visit|showing|yes|time|consultation/i.test(txt)){
  waiting=true;choices(['10 am','2 pm']);return 'For this example, I have Tuesday at 10 am or 2 pm. Which works for you?';
 }
 return 'In guided mode, I can show hours, explain prices or walk you through a booking. For other questions, open the original demo below.';
}
ask.addEventListener('submit',async e=>{
 e.preventDefault();
 const txt=entry.value.trim();if(!txt||busy)return;
 busy=true;entry.value='';one('button',ask).disabled=true;
 history.push({role:'user',content:txt});bubble('human',txt);choices([]);
 const id=new AbortController();request=id;const timeout=setTimeout(()=>id.abort(),13000);
 const thinking=bubble('thinking','Replying…');let message;
 try{
   if(simulated)message=guided(txt);
   else {
    const data=await submit('/demo',{industry:kind.value,messages:history.slice(-12)},id.signal);
    if(!data.reply||typeof data.reply!=='string')throw Error('Offline');
    message=data.reply;
   }
 }catch{
  if(request!==id)return;
  simulated=true;bubble('info','Live chat is unavailable here. Guided replies are on. You can also open the original demo below.');
  message=guided(txt);
 }finally{clearTimeout(timeout)}
 if(request!==id)return;
 thinking.remove();bubble('assistant',message);history.push({role:'assistant',content:message});
 if(!suggest.childElementCount)choices(['What are your hours?','Show available times']);
 one('button',ask).disabled=false;busy=false;entry.focus({preventScroll:true});
});
kind.onchange=newChat;one('#newChat').onclick=newChat;
lab.addEventListener('close',()=>{request?.abort();request=null;log.replaceChildren();history=[];entry.value=''});
all('[data-chat]').forEach(btn=>btn.addEventListener('click',()=>{
 const key=preference||current;
 kind.value=key==='realty'?'realestate':profiles[key]?key:'hvac';newChat();show(lab);
 if(!profiles[key]&&key!=='realty')bubble('info','Live chat has three example businesses: HVAC, dental and law. Pick one above.');
}));


// The road plays when it comes into view, counts to day 90, then a light keeps running along it.
// Phones show the steps in a column, so there it follows the scroll.
const road=one('#jr'),route=one('.jr__go'),marker=one('.jr__car'),journey=all('#jr [data-at]'),pins=all('#jr .jr__pin'),routeLength=route.getTotalLength();
const days=one('#d90'),dayText=one('#d90 b'),column=matchMedia('(max-width:900px)');
let played=0,raf=0,running=false,roadSeen=false;
function place(p){const pos=route.getPointAtLength(routeLength*p);marker.setAttribute('transform','translate('+pos.x+' '+pos.y+')')}
function advance(n){
 const progress=Math.max(0,Math.min(1,n));
 played=progress;
 road.classList.add('play');
 route.style.strokeDashoffset=1-progress;
 place(progress);
 days.style.setProperty('--p',progress);dayText.textContent=dayText.dataset.n=String(Math.round(90*progress));
 journey.forEach(el=>el.classList.toggle('on',progress>=Number(el.dataset.at)));
}
function patrol(){
 const start=performance.now();
 (function lap(t){
  if(running||!roadSeen||column.matches)return;
  const p=((t-start)%5200)/3900;
  if(p<=1){road.classList.remove('rest');place(p);pins.forEach(el=>el.classList.toggle('ping',Math.abs(p-Number(el.dataset.at))<.035))}
  else road.classList.add('rest');
  raf=requestAnimationFrame(lap);
 })(start);
}
function playRoad(){
 if(reduce){advance(1);return}
 cancelAnimationFrame(raf);running=true;road.classList.remove('rest');const start=performance.now();
 (function tick(t){advance((t-start)/5200);if(played<1)raf=requestAnimationFrame(tick);else{running=false;setTimeout(()=>{if(!running)patrol()},900)}})(start);
}
function stepRoad(){
 if(running||played>=1||!column.matches)return;
 const r=road.getBoundingClientRect(),fraction=(innerHeight*.72-r.y)/r.height;
 if(fraction>played)advance(fraction);
}
one('#showJourney').onclick=()=>{if(road.getBoundingClientRect().top<55)scrollToBlock(road);playRoad()};
if(reduce)advance(1);else{
 advance(0);stepRoad();addEventListener('scroll',stepRoad,{passive:true});
 new IntersectionObserver(([e])=>{
  if(column.matches)return;
  if(e.intersectionRatio>=.5&&!roadSeen){roadSeen=true;playRoad()}
  else if(!e.isIntersecting&&roadSeen){roadSeen=running=false;cancelAnimationFrame(raf);advance(0)}
 },{threshold:[0,.5]}).observe(road);
}

// Context and motion are kept separate from the forms and scheduling.
const eye=one('.abot__eyes'),bot=one('#abot'),prompt=one('#botPrompt');
const prompts={intro:'Have a question for Aftab?',services:'What’s slowing you down?',compare:'Want to run your numbers?',industries:'Want to type your own question?',testimonials:'Want to discuss your project?',pricing:'Need help choosing a plan?',guides:'What would you like to explore?',book:'How would you like to get in touch?',faq:'Still have a question?'};
const aware=new IntersectionObserver(entries=>entries.forEach(e=>{
 if(!e.isIntersecting)return;
 const id=e.target.id;
 prompt.textContent=prompts[id]||'How can I help?';
 bot.classList.toggle('curious',id==='pricing'||id==='industries');
}),{rootMargin:'-25% 0px -45% 0px'});
all('main>section').forEach(s=>aware.observe(s));
if(!reduce){
 const hero=one('.hero'),photo=one('.hero__photo img'),grid=one('.scene-grid');
 let pointer=0,px=0,py=0;
 document.addEventListener('pointermove',e=>{
   if(e.pointerType!=='mouse')return;
   px=e.clientX;py=e.clientY;
   if(pointer)return;
   pointer=requestAnimationFrame(()=>{
     pointer=0;
     if(scrollY<hero.offsetHeight){
       const x=px/innerWidth-.5,y=(py+scrollY)/hero.offsetHeight-.5;
       photo.style.translate=x*12+'px '+y*9+'px';
       grid.style.setProperty('--x',px+'px');grid.style.setProperty('--y',(py+scrollY)+'px');
     }
     if(!bot.inert)eye.style.translate=4*(px/innerWidth-.8)+'px '+3*(py/innerHeight-.7)+'px';
   });
 },{passive:true});
 hero.addEventListener('pointerleave',()=>photo.style.translate='0px 0px');
 all('.tile').forEach(card=>{
   let cooldown=0;
   function play(){
    if(performance.now()<cooldown)return;cooldown=performance.now()+1800;
    card.dispatchEvent(new Event('replay'));
    const chat=one('.chat',card);
    if(chat){chat.classList.remove('play');void chat.offsetWidth;chat.classList.add('play')}
    all('.bars i',card).forEach((bar,i)=>bar.animate([{scale:'1 1'},{scale:'1 .46'},{scale:'1 1'}],{duration:660,delay:i*65,easing:'ease-in-out'}));
   }
   card.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')play()});card.addEventListener('focusin',play);
   card.addEventListener('click',e=>{if(!e.target.closest('a,button'))play()});
 });
 const onScreen=new IntersectionObserver(entries=>entries.forEach(e=>e.target.classList.toggle('resting',!e.isIntersecting)),{rootMargin:'120px 0px'});
 all('.tmarq,.stack,.marquee-wrap,.hero,.bento,.jr,.comparison').forEach(x=>onScreen.observe(x));
}
})();
