(()=>{
'use strict';
const $=(q,root=document)=>root.querySelector(q), all=(q,root=document)=>Array.from(root.querySelectorAll(q));
const html=document.documentElement, header=$('.head'), menu=$('#menu'), language=$('#language'), langs=$('#languages');
const low=matchMedia('(prefers-reduced-motion: reduce)');
const dataSaver=navigator.connection?.saveData;
const setting='rasmy.screening.motion.1';
const saved=()=>{try{return localStorage.getItem(setting)}catch{}};
let off=saved()==='off'||(saved()!=='on'&&(low.matches||dataSaver));
function choose(open){
  language.setAttribute('aria-expanded',String(open));
  langs.hidden=!open;
  if(open && header.classList.contains('open'))menu.click();
}
language.addEventListener('click',()=>choose(langs.hidden));
document.addEventListener('click',e=>{if(!e.target.closest('.langbox'))choose(false)});
document.addEventListener('focusin',e=>{if(!e.target.closest('.langbox'))choose(false)});
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&!langs.hidden){choose(false);language.focus()}
 if(e.key==='ArrowDown'&&document.activeElement===language){e.preventDefault();choose(true);$('a',langs).focus()}
});
function langSync(){all('[data-locale]').forEach(a=>{if(!$('#brief')){a.search=location.search;a.hash=location.hash}})}
langSync();addEventListener('hashchange',langSync);
if(document.body.classList.contains('index')&&location.hash==='#work')$('.jump')?.click();
const board=$('.billboard'), cinema=$('#cinema'), frames=all('.feature'), pause=all('.motion-switch');
const feedHost='https://player.vimeo.com';
const groups=all('[data-motion]').filter(x=>x.dataset.motion);
all('button[data-vimeo]').forEach(el=>{el.dataset.motion=el.dataset.vimeo;groups.push(el)});
const geo=new Map(), live=new Map(), gone=new Map(), fail=new WeakMap();
const orient=new Map(all('.still[data-port="1"]').map(x=>[x.dataset.id,9/16]));
let dialogBlocks=!!cinema?.open, job=0, lastTick=0, elapsed=0, front=true;
let hover=null, selected=0;
function syncButtons(){
 html.classList.toggle('no-motion',off);
 pause.forEach(btn=>{
   btn.setAttribute('aria-label',off?btn.dataset.resume:btn.dataset.pause);
   btn.title=btn.getAttribute('aria-label');
 });
}
function pauseToggle(){
 off=!off;
 try{localStorage.setItem(setting,off?'off':'on')}catch{}
 if(!off)groups.forEach(g=>fail.delete(g));
 syncButtons();sync();
}
pause.forEach(b=>b.addEventListener('click',pauseToggle));
syncButtons();
function note(player,method,value){
 player.contentWindow?.postMessage(JSON.stringify({method,value}),feedHost);
}
function resize(x){
 const w=x.el.clientWidth,h=x.el.clientHeight;if(!w||!h)return;
 const r=(x.w&&x.h?x.w/x.h:orient.get(x.id))||16/9;
 const wide=Math.ceil(Math.max(w,h*r)*1.035);
 x.frame.style.width=wide+'px';x.frame.style.height=Math.ceil(wide/r)+'px';
}
const resizeWatcher='ResizeObserver' in window?new ResizeObserver(items=>items.forEach(({target})=>{if(live.has(target))resize(live.get(target))})):null;
function listen(x){
 if(!x.el.isConnected||live.get(x.el)!==x)return;
 ['playing','timeupdate','error','bufferend','loaded'].forEach(name=>note(x.frame,'addEventListener',name));
 ['getVideoWidth','getVideoHeight'].forEach(name=>note(x.frame,name));
 note(x.frame,'setMuted',true); note(x.frame,'setAutopause',false);note(x.frame,'play');
}
function mount(el){
 const id=el.dataset.motion;
 if(!/^\d+$/.test(id)||!el.isConnected||live.has(el)||fail.has(el))return;
 const large=el.matches('.bleed,.cover-art,.vol-bg,.play');
 const holder=document.createElement('span');
 holder.className='footage';holder.setAttribute('aria-hidden','true');holder.inert=true;
 const frame=document.createElement('iframe');
 frame.tabIndex=-1;frame.allow='autoplay; fullscreen; picture-in-picture';frame.title='Vimeo';
 frame.referrerPolicy='strict-origin-when-cross-origin';
 const query='?background=1&muted=1&autoplay=1&playsinline=1&autopause=0&loop=1&dnt=1&controls=0&title=0&byline=0&portrait=0&keyboard=0&pip=0&initial_quality='+(large?(innerWidth>850?'1080p':'720p'):'360p');
 const x={el,id,holder,frame,large};
 live.set(el,x);
 frame.addEventListener('load',()=>listen(x));
 frame.src=feedHost+'/video/'+id+query;
 holder.appendChild(frame);el.appendChild(holder);
 resize(x);resizeWatcher?.observe(el);
 x.timeout=setTimeout(()=>{if(!x.playing){fail.set(el,true);drop(el)}},22000);
}
function drop(el){
 const x=live.get(el);if(!x)return;
 clearTimeout(x.timeout);clearTimeout(gone.get(el));gone.delete(el);live.delete(el);
 resizeWatcher?.unobserve(el);el.classList.remove('in-motion');x.holder.remove();
}
function clearPlayers(){for(const el of Array.from(live.keys()))drop(el)}
addEventListener('message',e=>{
 if(e.origin!==feedHost)return;
 let x;for(const f of live.values()){if(f.frame.contentWindow===e.source){x=f;break}}
 if(!x)return;
 let msg=e.data;
 if(typeof msg==='string'){try{msg=JSON.parse(msg)}catch{return}}
 if(!msg)return;
 if(msg.event==='ready')listen(x);
 if(msg.method==='getVideoWidth')x.w=Number(msg.value);
 if(msg.method==='getVideoHeight')x.h=Number(msg.value);
 if(x.w&&x.h&&!x.sized){
  x.sized=true;orient.set(x.id,x.w/x.h);resize(x);
  all('.still').filter(t=>t.dataset.id===x.id).forEach(t=>t.dataset.port=x.w<x.h?'1':'0');
  if(x.el.matches('.play')&&x.w<x.h)x.el.closest('.stage')?.classList.add('portrait');
 }
 if(!x.playing && (msg.event==='playing'||(msg.event==='timeupdate'&&msg.data?.seconds>.05))){
   x.playing=true;clearTimeout(x.timeout);x.el.classList.add('in-motion');
 }
});
const onScreen=el=>el.isConnected && (geo.get(el)||0)>.025&&!el.closest('[hidden],.feature[aria-hidden]');
function sync(){
 clearTimeout(job); job=0;
 if(off||document.hidden||document.body.classList.contains('g-screening')||dialogBlocks||cinema?.open||$('.stage>iframe')){clearPlayers();return}
 const cap=innerWidth<700 ? 2 : 5;
 const score=el=>(el.matches('.bleed,.vol-bg,.play,.cover-art')?14:0)+(el===hover?9:0)+(geo.get(el)||0);
 const visible=groups.filter(el=>onScreen(el)&&!fail.has(el)).sort((a,b)=>score(b)-score(a)).slice(0,cap);
 for(const el of live.keys()){
  if(visible.includes(el)){clearTimeout(gone.get(el));gone.delete(el)}
  else if(!gone.has(el))gone.set(el,setTimeout(()=>{drop(el);schedule()},el.matches('.bleed')?670:300));
 }
 for(const el of visible){
  if(live.has(el))continue;
  if(live.size>=cap+1)break;
  mount(el);job=setTimeout(sync,el.matches('.bleed')?390:110);break;
 }
}
function schedule(){if(!job)job=setTimeout(sync,85)}
if('IntersectionObserver' in window){
 const observer=new IntersectionObserver(items=>{
  for(const it of items){
    if(it.target===board)front=it.isIntersecting&&it.intersectionRatio>.18;
    else geo.set(it.target,it.isIntersecting?it.intersectionRatio:0);
  }
  schedule();
 },{threshold:[0,.03,.2,.5,.9,1]});
 if(board)observer.observe(board);
 groups.forEach(x=>{observer.observe(x);x.addEventListener('pointerenter',()=>{hover=x;schedule()});x.addEventListener('pointerleave',()=>{hover=null;schedule()})});
}
document.addEventListener('rasmy:playing',()=>{dialogBlocks=true;clearPlayers()});
document.addEventListener('rasmy:sync',()=>{dialogBlocks=!!cinema?.open;sync()});
document.addEventListener('rasmy:filter',()=>{schedule();revealAll()});
document.addEventListener('rasmy:slide',()=>{
 elapsed=0;selected=Number(board.dataset.slide)||0;
 board.style.setProperty('--track','0');sync();
});
addEventListener('resize',()=>{for(const x of live.values())resize(x);schedule()});
document.addEventListener('visibilitychange',()=>{lastTick=0;sync()});
addEventListener('pagehide',clearPlayers);
addEventListener('pageshow',schedule);
addEventListener('pageshow',()=>{html.classList.remove('depart');schedule()});
all('.stage button').forEach(b=>b.addEventListener('click',()=>clearPlayers(),true));
if(board){
 const picks=all('.slide-pick');
 const progress=now=>{
   const delta=lastTick?Math.min(80,now-lastTick):0;lastTick=now;
   if(front&&!off&&!document.hidden&&!cinema?.open&&!header.classList.contains('open')&&langs.hidden&&!$('.feature-info:focus-within')&&!$('.feature-info:hover')){
    const pane=live.get($('.feature:not([aria-hidden]) .bleed'));
    elapsed+=delta*(pane?.playing?1:.60);board.style.setProperty('--track',Math.min(elapsed/10500,1));
    if(elapsed>=10500)picks[(selected+1)%picks.length].click();
   }
   requestAnimationFrame(progress);
 };
 requestAnimationFrame(progress);
 board.addEventListener('keydown',e=>{
  if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
   e.preventDefault();const n=(selected+(e.key==='ArrowLeft'?-1:1)+picks.length)%picks.length;
   picks[n].click();picks[n].focus({preventScroll:true});
  }
 });
}
const mover='IntersectionObserver' in window&&!low.matches?new IntersectionObserver(entries=>{
 entries.forEach(entry=>{
  if(!entry.isIntersecting)return;
  const x=entry.target;mover.unobserve(x);
  x.classList.add('risen');
 });
},{rootMargin:'0px 0px 5% 0px'}):null;
function revealAll(){
 if(!mover)return;
 all('.still:not([hidden]),.chapter,.tile,.servicegrid a,.servrows>a,.manifest,.credit,.cities figure,.profile,.next-set').forEach((x,i)=>{
   if(x.classList.contains('arrive'))return;
   x.classList.add('arrive');x.style.setProperty('--delay',(i%3)*48+'ms');mover.observe(x);
 });
}
revealAll();
all('[data-kind],[data-view]').forEach(btn=>btn.addEventListener('click',()=>{
 if(low.matches)return;
 all('.still:not([hidden])').slice(0,9).forEach((tile,n)=>tile.animate([{opacity:.38,transform:'translateY(12px)'},{opacity:1,transform:'translateY(0)'}],{duration:380,delay:n%3*36,easing:'cubic-bezier(.22,.75,.3,1)'}));
}));
if(!('onpageswap' in window)&&!low.matches){
 document.addEventListener('click',e=>{
  const a=e.target.closest('a[href]');
  if(!a||a.target||a.download||e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.altKey||e.shiftKey||location.origin!==a.origin||!a.pathname.endsWith('.html')||a.pathname===location.pathname)return;
  e.preventDefault();html.classList.add('depart');
  setTimeout(()=>location.assign(a.href),185);
 });
}
})();


