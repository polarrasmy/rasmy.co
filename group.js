(()=>{
'use strict';
const $=s=>document.querySelector(s),many=s=>[...document.querySelectorAll(s)];
const html=document.documentElement,off=()=>html.classList.contains('no-motion');
const reel=$('#reel'),onScreen=new Set(),clips=many('video.gr-loop');
const tall=matchMedia('(max-aspect-ratio:4/5)');
const remotePreview=location.hostname==='raw.githack.com';
const cached=new Map();
window.rasmyMedia=async function(v,file){
 if(v.dataset.active===file&&v.hasAttribute('src'))return;
 v.dataset.active=file;
 v.muted=true;
 if(!remotePreview){v.src=file;return}
 if(!cached.has(file)){
   const response=fetch(file,{priority:v===reel?'high':'auto'}).then(r=>{if(!r.ok)throw Error('video');return r.blob()}).then(b=>URL.createObjectURL(new Blob([b],{type:'video/mp4'}))).catch(()=>file);
   cached.set(file,response);
 }
 v.dataset.loading=file;
 const src=await cached.get(file);
 if(v.dataset.loading===file)delete v.dataset.loading;
 if(v.dataset.active===file&&v.getAttribute('src')!==src)v.src=src;
};
function sync(){
 for(const v of clips){
  if(v.dataset.hold==='true'||(off()&&v.dataset.manual!=='true')||document.hidden||!onScreen.has(v)){
   if(!v.paused)v.pause();
   continue;
  }
  const file=v.dataset.tall&&tall.matches?v.dataset.tall:v.dataset.file;
  if(v.dataset.active!==file){
   if(v.hasAttribute('src'))v.pause();
   v.classList.remove('has-frames');
   window.rasmyMedia(v,file).then(sync);
   continue;
  }
  if(v.paused&&v.hasAttribute("src")&&!v.error&&v.dataset.loading!==file)v.play().catch(()=>{});
 }
}
if(clips.length&&'IntersectionObserver' in window){
 const io=new IntersectionObserver(entries=>{
  for(const ent of entries){
   if(ent.isIntersecting&&ent.intersectionRatio>.08)onScreen.add(ent.target);else onScreen.delete(ent.target)
  }
  sync()
 },{threshold:[0,.09,.3]});
 clips.forEach(v=>io.observe(v));
 new MutationObserver(sync).observe(html,{attributes:true,attributeFilter:['class']});
 document.addEventListener('visibilitychange',sync);
 addEventListener('pageshow',sync);document.addEventListener('rasmy:loops',sync);
 if(tall.addEventListener)tall.addEventListener('change',sync);
 else tall.addListener(sync);
}
if(reel){
 reel.addEventListener('playing',()=>reel.classList.add('has-frames'));
 reel.addEventListener('error',()=>reel.classList.remove('has-frames'));
}
const compare=$('.g-compare'),cutBtn=$('.playcut');
function splitter(element,controls,stop){
 const range=element.querySelector('input');
 const jumps=Array.from(controls.querySelectorAll('button[data-position]'));
 const left=range.dataset.left||jumps[0].textContent,right=range.dataset.right||jumps[1].textContent;
 const paint=()=>{
    element.style.setProperty('--cut',range.value+'%');
    element.classList.toggle('edge',range.value==='100'||range.value==='0');
    range.setAttribute('aria-valuetext',left+' '+range.value+'%, '+right+' '+(100-range.value)+'%');
    jumps.forEach(b=>b.setAttribute('aria-pressed',String(range.value===b.dataset.position)));
 };
 range.addEventListener('input',()=>{stop();paint()});
 jumps.forEach(b=>b.addEventListener('click',()=>{
    stop();
    range.value=b.dataset.position===range.value?'50':b.dataset.position;
    if(!off())element.classList.add('ease-split');
    paint();
 }));
 const unEase=()=>element.classList.remove('ease-split');
 range.addEventListener('pointerdown',unEase);range.addEventListener('keydown',unEase);
 paint();
}
if(compare&&cutBtn){
 const clip=compare.querySelector('video'),status=cutBtn.querySelector('span');
 let session=0,pending=false;
 function stop(){
   session++;pending=false;clip.pause();compare.classList.remove('show-cut');
   cutBtn.setAttribute('aria-pressed','false');
   status.textContent=cutBtn.dataset.reset;
 }
 function run(){
   if(!clip.paused||pending){stop();return}
   const task=++session;
   pending=true;status.textContent=cutBtn.dataset.wait;
   const play=()=>{
     if(task!==session)return;
     clip.currentTime=0;
     clip.play().then(()=>{
       if(task!==session||clip.paused)return;
       pending=false;compare.classList.add('show-cut');
       cutBtn.setAttribute('aria-pressed','true');status.textContent=cutBtn.dataset.end;
     }).catch(()=>{if(task===session)stop()});
   };
   if(clip.hasAttribute('src'))play();else window.rasmyMedia(clip,clip.dataset.file).then(play).catch(stop);
 }
 clip.addEventListener('timeupdate',()=>compare.style.setProperty('--played',clip.duration?clip.currentTime/clip.duration:0));
 clip.addEventListener('ended',stop);
 clip.addEventListener('error',()=>{stop();cutBtn.hidden=true});
 cutBtn.addEventListener('click',run);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
 new MutationObserver(()=>{if(off())stop()}).observe(html,{attributes:true,attributeFilter:['class']});
 splitter(compare,compare,stop);stop();
}
if($('.kg-trace'))splitter($('.kg-trace'),$('.kg-reveal'),()=>{});
const plan=$('.g-plan');
if(plan){
 const checked=()=>[...plan.querySelectorAll('input:checked')].map(n=>n.value);
 const refresh=()=>{
  $('#qty').textContent=checked().length;
  $('#qty').hidden=!checked().length;
  many('[data-locale]').forEach(a=>a.search=checked().length?'?needs='+checked().join(','):'')
 };
 const list=(new URLSearchParams(location.search).get('needs')||'').split(',');
 for(const box of plan.querySelectorAll('input'))if(list.includes(box.value))box.checked=true;
 plan.addEventListener('change',refresh);refresh();
 plan.addEventListener('submit',ev=>{
  ev.preventDefault();
  const url=new URL(plan.action);
  if(checked().length)url.searchParams.set('needs',checked().join(','));
  location.assign(url.href)
 });
}
if(!off()&&'IntersectionObserver'in window){
 let pop=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){e.target.classList.remove('g-ready');pop.unobserve(e.target)}})});
 many('.g-lift').forEach(el=>{if(el.getBoundingClientRect().top>innerHeight){el.classList.add('g-ready');pop.observe(el)}})
}
})();
