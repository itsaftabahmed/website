'use strict';
const $ = s=>document.querySelector(s);
const nodes = s=>Array.from(document.querySelectorAll(s));
const minimal = matchMedia('(prefers-reduced-motion:reduce)').matches;
const price = n=>'$'+Math.round(n).toLocaleString('en-US');
const hero=$('.hero');
let movingIntro=true, cycle=0;
if(!minimal) {
  new IntersectionObserver(([e])=>{movingIntro=e.isIntersecting}).observe(hero);
  // Headline: each problem gets crossed out, then its outcome rolls in (Dec 2026, owner request)
  const P=[['Missed calls','booked jobs.'],['Cold leads','new patients.'],['No-shows','kept visits.'],['Slow intake','signed cases.'],['Ad waste','real calls.']];
  const prob=$('#problem'),word=$('#outcome'),tabs=nodes('.hl__tab');
  const roll=(el,text)=>{
    const prev=document.createElement('span');prev.className='leaving-word'+(el===prob?' leaving-prob':'');prev.textContent=el.textContent;
    el.parentElement.after(prev);el.textContent=text;
    const t={duration:510,easing:'cubic-bezier(.69,.04,.21,1)'};
    const mv=prev.animate([{transform:'translateY(0)'},{transform:'translateY(-108%)'}],t);
    el.parentElement.animate([{transform:'translateY(100%)'},{transform:'translateY(0)'}],t);
    mv.onfinish=mv.oncancel=()=>prev.remove();
  };
  let timers=[];
  const show=(n,first)=>{
    timers.forEach(clearTimeout);timers=[];cycle=n;
    tabs.forEach((b,i)=>{b.classList.toggle('on',i===n);b.setAttribute('aria-pressed',i===n)});
    prob.classList.remove('struck');
    if(!first)roll(prob,P[n][0]);
    timers.push(setTimeout(()=>prob.classList.add('struck'),first?1700:700));
    if(!first)timers.push(setTimeout(()=>roll(word,P[n][1]),1200));
  };
  tabs.forEach((b,i)=>b.addEventListener('click',()=>show(i)));
  show(0,true);
  setInterval(()=>{
    if(!movingIntro||document.hidden||$('dialog[open]')||$('.hl__tabs:hover'))return;
    show((cycle+1)%P.length);
  },4200);
  const fields=$('.floats');
  const stars=document.createDocumentFragment();
  for(let i=0;i<30;i++){
    const point=document.createElement('i');
    point.style.cssText='left:'+((i*67)%100)+'%;top:'+((i*43)%97)+'%;animation-delay:-'+(i*.93)+'s;animation-duration:'+(4+i%7)+'s';
    stars.append(point);
  }
  $('.hero__glow').append(stars);
  hero.addEventListener('pointermove',e=>{
    const r=hero.getBoundingClientRect();
    fields.style.transform='translate('+((e.clientX/r.width-.5)*29)+'px,'+(((e.clientY-r.y)/r.height-.5)*26)+'px)';
  });
  hero.addEventListener('pointerleave',()=>fields.style.transform='');
}
const navToggle=$('#navToggle');
function shutNav(){
  $('#nav').classList.remove('open');navToggle.setAttribute('aria-expanded','false');
  navToggle.setAttribute('aria-label','Open menu');
}
navToggle.addEventListener('click',()=>navToggle.setAttribute('aria-label',$('#nav').classList.contains('open')?'Close menu':'Open menu'));
document.addEventListener('click', e=>{if(!e.target.closest('#nav')||e.target.closest('#nav a'))shutNav()});

const plans=[
  ['Get Found','Give every inquiry a next step.',['Custom website and Google Business Profile','CRM, instant lead alerts and missed-call texts','Automated email, text follow-up and booking reminders','Review requests and past customer reactivation']],
  ['Get Leads','Turn ad clicks into conversations.',['Everything in Get Found','Facebook and Instagram ads, offers and lead forms','AI website chat that answers and books 24/7','Lead and booking reports every two weeks']],
  ['Full Growth System','Answer calls around the clock.',['Everything in Get Leads','Google Ads and ongoing SEO','24/7 AI phone receptionist that books calls','Up to two custom automations, weekly reports and a monthly call']]
];
nodes('[data-plan]').forEach(b=>b.addEventListener('click',()=>{
  const [name,title,list]=plans[b.dataset.plan];
  nodes('[data-plan]').forEach(t=>t.setAttribute('aria-pressed',String(t===b)));
  const el=$('#packageContent');
  el.innerHTML='<span class="kicker">'+name+'</span><h3>'+title+'</h3><ul>'+list.map(item=>'<li>'+item+'</li>').join('')+'</ul>';
  if(!minimal)Array.from(el.querySelectorAll('.kicker,h3,li')).forEach((x,i)=>x.animate([{opacity:.1,transform:'translateX(22px)'},{opacity:1,transform:'none'}],{duration:410,delay:i*56,fill:'backwards',easing:'cubic-bezier(.22,.9,.2,1)'}));
}));
const quotes=$('.ttrack');
Array.from(quotes.children).forEach((item,i)=>{
 const b=document.createElement('button'); b.type='button';b.className='story-open v-link';b.dataset.client=i;
 b.textContent='Read full story';b.setAttribute('aria-label','Read the story from '+item.querySelector('figcaption b').textContent);
 item.append(b);
});
if(!minimal){
  Array.from(quotes.children).forEach(item=>{
    const copy=item.cloneNode(true);copy.setAttribute('aria-hidden','true');copy.querySelectorAll('button').forEach(button=>button.tabIndex=-1);quotes.appendChild(copy);
  });
  const pause=$('#quoteMotion');
  pause.addEventListener('click',()=>{
    const now=quotes.classList.toggle('stopped');
    pause.textContent=now?'Play stories':'Pause stories';pause.setAttribute('aria-pressed',String(now));
  });
}else $('#quoteMotion').hidden=true;

const bot=$('#abot'),tip=$('#abotSay');
function botOpen(on) {
  tip.inert=!on;
  tip.classList.toggle('show',on);bot.setAttribute('aria-expanded',String(on));bot.classList.toggle('reach',on);
}
bot.addEventListener('click',()=>botOpen(tip.inert));
document.addEventListener('click',evt=>{
  if(!evt.target.closest('#abot')&&(!evt.target.closest('#abotSay')||evt.target.closest('a,button')))botOpen(false);
});
$('#dismissBot').addEventListener('click',()=>bot.focus());
const samplePhone=$('.mph'), contactCards=$('#book .ct__grid');
function robotState(){
  const frame=samplePhone.getBoundingClientRect();
  const coversSample=frame.right>innerWidth-115 && frame.top<innerHeight && frame.bottom>innerHeight-135;
  const cards=contactCards.getBoundingClientRect();
  const coversForm=cards.right>innerWidth-104 && cards.top<innerHeight && cards.bottom>innerHeight-122;
  const visible=!coversForm && !coversSample && scrollY>Math.max(230,hero.offsetHeight*.68);
  if(visible===!bot.inert)return;
  bot.inert=!visible;bot.classList.toggle('in',visible);
  if(!visible)botOpen(false);
}
addEventListener('scroll',robotState,{passive:true});addEventListener('resize',robotState);robotState();
if(!minimal)setInterval(()=>{if(!bot.inert&&tip.inert&&!document.hidden){bot.classList.remove('hop');void bot.offsetWidth;bot.classList.add('hop')}},15400);
document.addEventListener('keydown', e=>{
  if(e.key==='Escape'){
    if(!tip.inert){botOpen(false);bot.focus()}
    if($('#nav').classList.contains('open')){shutNav();navToggle.focus()}
  }
});

const toolbox=$('#toolbox'), watch=$('#film');
let tool='calls';
const val=id=>Number($('#'+id).value);
function recalculate(){
  nodes('#toolbox input').forEach(range=>{
    const number=Number(range.value).toLocaleString('en-US');
    range.previousElementSibling.textContent=(range.dataset.unit||'')+number+(range.dataset.tail||'');
    range.style.setProperty('--fill',val(range.id)/Number(range.max)*100+'%');
  });
  const calls=tool==='calls',roiMode=tool==='roi';
  const fees=val('roiPlan')+val('adCost'),gain=val('jobs')*val('profit'),net=gain-fees;
  const pct=100*net/fees;
  const units=calls?val('missed')*val('rate')/100*52/12:val('hours')*val('share')/100;
  const target=roiMode?pct:units*(calls?val('value'):val('hourly')*52/12);
  $('#resultHint').textContent=calls?'About '+Number(units.toFixed(1))+' potential bookings a month at your usual rate.':'The value of '+Number(units.toFixed(1))+' hours of admin time per week.';
  $('#calcWhat').textContent=roiMode?'Estimated monthly ROI':calls?'Potential monthly revenue':'Estimated monthly value';
  $('#barsROI').hidden=!roiMode;
  if(roiMode){
    $('#resultHint').textContent='Estimated net '+(net>=0?'gain':'loss')+' of '+price(Math.abs(net))+' per month.';
    $('#roiEarn').textContent=price(gain);$('#roiSpend').textContent=price(fees);
    $('#roiNet').textContent='Return = (extra gross profit − plan and ads) ÷ plan and ads.';
    nodes('#barsROI i').forEach((b,i)=>b.style.width=(i?fees:gain)*100/Math.max(fees,gain)+'%');
  }
  // Update the live value and its unit in the same frame as the explanation.
  $('#result').textContent=roiMode?(Math.round(target*10)/10).toLocaleString('en-US')+'%':price(target);
}
nodes('[data-tool]').forEach(b=>b.addEventListener('click',()=>{
  tool=b.dataset.tool;const calls=tool==='calls',roiMode=tool==='roi';
  $('#roi').hidden=!roiMode;$('#time').hidden=tool!=='time';$('#calls').hidden=!calls;
  $('#toolTitle').textContent=roiMode?'Will the plan pay for itself?':calls?'What are missed calls worth?':'What is your time worth?';
  nodes('.choose-tool button').forEach(x=>x.setAttribute('aria-pressed',String(x.dataset.tool===tool)));
  if(!toolbox.open){if(b.closest('#abotSay'))bot.focus();toolbox.showModal()}
  recalculate();
}));
toolbox.addEventListener('input',recalculate);
$('#clearEstimate').addEventListener('click',()=>{
  if(tool==='roi')$('#roiPlan').value='997';nodes('#'+tool+' input').forEach(x=>x.value=x.defaultValue);recalculate();
});
nodes('[data-video]').forEach(el=>{
  const play=()=>{
    const frame=document.createElement('iframe');
    frame.src='https://www.youtube-nocookie.com/embed/CI87I9J2kJg?autoplay=1&playsinline=1&rel=0';
    frame.title='Meet Aftab Ahmed';frame.referrerPolicy='strict-origin-when-cross-origin';
    frame.allow='autoplay;encrypted-media;picture-in-picture;fullscreen';
    frame.allowFullscreen=true;$('#film-player').replaceChildren(frame);watch.showModal();
  };
  el.addEventListener('click',play);
  if(el.tagName!=='BUTTON')el.addEventListener('keydown',e=>{if(e.key===' '||e.key==='Enter'){e.preventDefault();play()}});
});
watch.addEventListener('close',()=>$('#film-player').replaceChildren());
nodes('dialog').forEach(d=>{
  d.querySelector('[data-close]').addEventListener('click',()=>d.close());
  d.addEventListener('click',e=>{if(e.target===d)d.close()});
});
// Short interface sounds are activated only by the sound button.
let audio, soundOn=false;
const sound=$('.sound');
function tone(hz,delay=0,level=.03){
  if(!soundOn||!audio||audio.state!=='running'||watch.open)return;
  const t=audio.currentTime+delay,osc=audio.createOscillator(), gain=audio.createGain();
  osc.frequency.value=hz;osc.type='sine';osc.connect(gain);gain.connect(audio.destination);
  gain.gain.setValueAtTime(.0001,t);gain.gain.linearRampToValueAtTime(level,t+.009);
  gain.gain.exponentialRampToValueAtTime(.0001,t+.125);osc.start(t);osc.stop(t+.14);
}
sound.addEventListener('click',async()=>{
 try{
  audio=audio||new (window.AudioContext||window.webkitAudioContext)();await audio.resume();soundOn=!soundOn;
  sound.setAttribute('aria-pressed',String(soundOn));$('#soundLabel').textContent=soundOn?'Sound on':'Sound off';sound.title=soundOn?'Turn sound off':'Turn sound on';
  tone(523);tone(784,.08);
 }catch{sound.disabled=true;$('#soundLabel').textContent='No audio';sound.title='Sound is unavailable in this browser'}
});
document.addEventListener('click',e=>{if(e.target.closest('button:not(.sound),a,summary,[role=button]'))tone(610)});
let lastTone=0;
document.addEventListener('pointerover',e=>{
  if(e.pointerType==='mouse'&&e.target.closest('button,a,summary')&&performance.now()-lastTone>150){tone(1120,0,.009);lastTone=performance.now()}
});
