'use strict';
const $ = s=>document.querySelector(s);
const nodes = s=>Array.from(document.querySelectorAll(s));
const minimal = matchMedia('(prefers-reduced-motion:reduce)').matches;
const price = n=>'$'+Math.round(n).toLocaleString('en-US');
const hero=$('.hero');
let movingIntro=true, cycle=0;
if(!minimal) {
  new IntersectionObserver(([e])=>{movingIntro=e.isIntersecting}).observe(hero);
  // Headline (owner's offer, Dec 29, 2026). Only the word after "Get" rolls.
  const P=['customers','new jobs','patients','new cases'];
  const A=$('#hlA'),bars=nodes('.hl2__bars i'),ease='cubic-bezier(.22,1,.36,1)';
  const swap=(el,text)=>{
    const win=el.parentElement,nw=document.createElement('span');nw.textContent=text;nw.className='hl2__in';win.appendChild(nw);
    el.animate([{transform:'translateY(0)',opacity:1,filter:'blur(0)'},{transform:'translateY(-70%)',opacity:0,filter:'blur(6px)'}],{duration:650,easing:ease,fill:'forwards'});
    nw.animate([{transform:'translateY(70%)',opacity:0,filter:'blur(6px)'},{transform:'none',opacity:1,filter:'blur(0)'}],{duration:750,delay:90,easing:ease,fill:'both'}).onfinish=()=>{el.textContent=text;el.getAnimations().forEach(x=>x.cancel());nw.remove()};
  };
  setInterval(()=>{
    if(!movingIntro||document.hidden||$('dialog[open]'))return;
    cycle=(cycle+1)%P.length;
    swap(A,P[cycle]);
    bars.forEach((x,i)=>{x.classList.remove('on');void x.offsetWidth;if(i===cycle)x.classList.add('on')});
  },3600);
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
 const b=document.createElement('button'); b.type='button';b.className='story-open';b.dataset.client=i;
 b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17L17 7M8 7h9v9"/></svg>';
 b.setAttribute('aria-label','Read the story from '+item.querySelector('figcaption b').textContent);
 item.append(b);
});
// Moving reviews: the row glides, follows a drag, speeds up with the page and lights the card in the middle.
(()=>{
 const box=$('#tm2'),pause=$('#quoteMotion');
 if(minimal){box.classList.add('still');pause.hidden=true;return}
 const real=Array.from(quotes.children),n=real.length;
 for(let k=0;k<2;k++)real.forEach(item=>{const c=item.cloneNode(true);c.setAttribute('aria-hidden','true');c.querySelector('button').tabIndex=-1;quotes.append(c)});
 const cards=Array.from(quotes.children);
 let step=0,x=0,v=0,seen=false,stopped=false,hold=false,over=false,last=0,lastY=scrollY,aim=null,moved=0,sx=0,px=0,pt=0;
 const size=()=>{const g=parseFloat(getComputedStyle(quotes).columnGap)||20;step=real[0].offsetWidth+g};
 const paint=()=>{
  const loop=step*n,w=box.clientWidth;x=((x%loop)+loop)%loop;
  quotes.style.transform='translate3d('+(-x)+'px,0,0)';
  const mid=x+w/2;
  cards.forEach((c,i)=>{const d=Math.abs(i*step+(step/2)-mid)/step,f=Math.max(0,1-d);c.style.setProperty('--f',f.toFixed(3))});
 };
 const tick=t=>{
  if(!seen)return;
  const dt=Math.min(48,t-last)/1000;last=t;
  if(!hold){
   if(aim!==null){const go=(aim-x)*Math.min(1,dt*7);x+=go;if(Math.abs(aim-x)<.5)aim=null;v=0}
   else{const base=stopped||over||document.body.querySelector('#reader[open]')?0:52;v+=(base-v)*Math.min(1,dt*(Math.abs(v)>120?2.2:5));if(Math.abs(base-v)<2)v=base;x+=v*dt}
  }
  paint();requestAnimationFrame(tick);
 };
 new IntersectionObserver(([e])=>{const was=seen;seen=e.isIntersecting;if(seen&&!was){last=performance.now();requestAnimationFrame(tick)}},{rootMargin:'80px 0px'}).observe(box);
 addEventListener('scroll',()=>{const dy=scrollY-lastY;lastY=scrollY;if(seen&&!hold&&!stopped&&!over)v=Math.max(-760,Math.min(760,v+dy*1.9))},{passive:true});
 addEventListener('resize',()=>{size();paint()});
 box.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')over=true});
 box.addEventListener('pointerleave',()=>over=false);
 box.addEventListener('pointerdown',e=>{if(e.button)return;hold=true;moved=0;sx=px=e.clientX;pt=e.timeStamp;v=0;aim=null});
 addEventListener('pointermove',e=>{if(!hold)return;const d=e.clientX-px,ms=Math.max(1,e.timeStamp-pt);x-=d;v=-d/ms*1000;px=e.clientX;pt=e.timeStamp;moved=Math.max(moved,Math.abs(px-sx));if(moved>6)box.classList.add('drag')});
 const drop=()=>{if(!hold)return;hold=false;v=Math.max(-1500,Math.min(1500,v));setTimeout(()=>{box.classList.remove('drag');moved=0},60)};
 addEventListener('pointerup',drop);addEventListener('pointercancel',drop);
 box.addEventListener('click',e=>{if(moved>6){e.preventDefault();e.stopPropagation()}},true);
 box.addEventListener('focusin',e=>{const i=cards.indexOf(e.target.closest('.tcard'));if(i<0||!e.target.matches(':focus-visible'))return;box.scrollLeft=0;over=true;const want=(i+n)*step+step/2-box.clientWidth/2,loop=step*n;let a=((want%loop)+loop)%loop;if(a-x>loop/2)a-=loop;if(x-a>loop/2)a+=loop;aim=a});
 box.addEventListener('focusout',()=>over=false);
 pause.addEventListener('click',()=>{stopped=!stopped;pause.textContent=stopped?'Play':'Pause';pause.setAttribute('aria-pressed',String(stopped))});
 size();x=step*n-(box.clientWidth/2-step*1.5);paint();
 if(document.fonts)document.fonts.ready.then(()=>{size();paint()});
})();
// Meet Aftab: the three rules light up in turn.
(()=>{
 const list=$('#rules'),items=nodes('#rules .rule');let at=0,timer;
 const pick=i=>{at=i;items.forEach((r,k)=>r.classList.toggle('on',k===i))};
 items.forEach((r,i)=>r.addEventListener('pointerenter',()=>pick(i)));
 if(minimal)return;
 new IntersectionObserver(([e])=>{clearInterval(timer);list.classList.toggle('run',e.isIntersecting);if(e.isIntersecting)timer=setInterval(()=>{if(!list.matches(':hover'))pick((at+1)%items.length)},3200)},{threshold:.3}).observe(list);
})();
// Free tips: videos and guides share one section.
const tipTabs=nodes('.tips__t [role=tab]');
function tipTab(t,focus){tipTabs.forEach(b=>{const on=b===t;b.setAttribute('aria-selected',String(on));b.tabIndex=on?0:-1;$('#'+b.getAttribute('aria-controls')).hidden=!on});if(focus)t.focus()}
tipTabs.forEach((b,i)=>{b.addEventListener('click',()=>tipTab(b));b.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();tipTab(tipTabs[(i+1)%tipTabs.length],true)}})});
if(location.hash==='#guides')tipTab(tipTabs[1]);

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
// Short interface sounds are always on (owner's choice, Dec 2026). Browsers only allow audio after the
// visitor's first tap, click or key press, so the audio context starts then.
let audio, soundOn=true;
function tone(hz,delay=0,level=.03){
  if(!soundOn||!audio||audio.state!=='running'||watch.open)return;
  const t=audio.currentTime+delay,osc=audio.createOscillator(), gain=audio.createGain();
  osc.frequency.value=hz;osc.type='sine';osc.connect(gain);gain.connect(audio.destination);
  gain.gain.setValueAtTime(.0001,t);gain.gain.linearRampToValueAtTime(level,t+.009);
  gain.gain.exponentialRampToValueAtTime(.0001,t+.125);osc.start(t);osc.stop(t+.14);
}
const wake=()=>{try{audio=audio||new (window.AudioContext||window.webkitAudioContext)();if(audio.state!=='running')audio.resume()}catch{soundOn=false}};
['pointerdown','keydown','touchstart'].forEach(ev=>addEventListener(ev,wake,{capture:true,passive:true}));
document.addEventListener('click',e=>{if(e.target.closest('button,a,summary,[role=button]'))tone(610)});
let lastTone=0;
document.addEventListener('pointerover',e=>{
  if(e.pointerType==='mouse'&&e.target.closest('button,a,summary')&&performance.now()-lastTone>150){tone(1120,0,.009);lastTone=performance.now()}
});
