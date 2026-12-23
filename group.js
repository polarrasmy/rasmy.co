(()=>{
'use strict';
const $=s=>document.querySelector(s),many=s=>[...document.querySelectorAll(s)];
const html=document.documentElement,off=()=>html.classList.contains('no-motion');
const reel=$('#reel'),onScreen=new Set(),clips=many('video.gr-loop');
const tall=matchMedia('(max-aspect-ratio:4/5)');
function sync(){
 for(const v of clips){
  if(off()||document.hidden||!onScreen.has(v)){
   if(!v.paused)v.pause();
   continue;
  }
  const file=v.dataset.tall&&tall.matches?v.dataset.tall:v.dataset.file;
  if(v.dataset.active!==file){
   v.classList.remove('has-frames');
   v.dataset.active=file;
   v.muted=true;
   v.src=file;
  }
  if(v.paused&&!v.error)v.play().catch(()=>{});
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
 addEventListener('pageshow',sync);
 if(tall.addEventListener)tall.addEventListener('change',sync);
 else tall.addListener(sync);
}
if(reel){
 reel.addEventListener('playing',()=>reel.classList.add('has-frames'));
 reel.addEventListener('error',()=>reel.classList.remove('has-frames'));
}
const compare=$('.g-compare'), cutBtn=$('.playcut');
if(compare&&cutBtn){
 const clip=compare.querySelector('video');
 const stop=()=>{clip.pause();compare.classList.remove('show-cut');cutBtn.setAttribute('aria-pressed','false')};
 cutBtn.setAttribute('aria-pressed','false');
 clip.addEventListener('ended',stop);
 clip.addEventListener('error',()=>{stop();cutBtn.hidden=true});
 cutBtn.addEventListener('click',()=>{
   if(!clip.paused){stop();return}
   if(!clip.hasAttribute('src'))clip.src=clip.dataset.file;
   clip.currentTime=0;clip.play().then(()=>{if(!clip.paused){compare.classList.add('show-cut');cutBtn.setAttribute('aria-pressed','true')}}).catch(stop)
 });
 compare.querySelector('input').addEventListener('input',stop);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
}
const range=$('.g-compare input');
if(range){
 const set=()=>range.parentElement.style.setProperty('--cut',range.value+'%');
 range.addEventListener('input',set);set()
}
const plan=$('.g-plan');
if(plan){
 const checked=()=>[...plan.querySelectorAll('input:checked')].map(n=>n.value);
 const refresh=()=>{
  $('#qty').textContent=checked().length;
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
