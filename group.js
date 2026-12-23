(()=>{
'use strict';
const $=s=>document.querySelector(s),many=s=>[...document.querySelectorAll(s)];
const html=document.documentElement,off=()=>html.classList.contains('no-motion');
const reel=$('#reel'),hero=$('.g-hero'),watch=$('#watch'),onScreen=new Set(),clips=many('video.gr-loop');
let screening=false;
const tall=matchMedia('(max-aspect-ratio:4/5)');
function pick(v){return v.dataset.tall&&tall.matches?v.dataset.tall:v.dataset.file}
const select=v=>{
 const file=pick(v);
 if(v.dataset.active===file)return;
 v.dataset.active=file;
 // A full-file fetch avoids range errors on static preview hosts.
 if(location.hostname==='raw.githack.com'){
  fetch(file).then(r=>{if(!r.ok)throw Error('media');return r.blob()}).then(blob=>{
   if(v.dataset.active!==file)return;
   const old=v.src;v.src=URL.createObjectURL(new Blob([blob],{type:'video/mp4'}));
   if(old.startsWith('blob:'))URL.revokeObjectURL(old);
   sync();
  }).catch(()=>{if(v.dataset.active===file){v.src=file;sync()}});
 }else v.src=file;
};
function exit(){
 if(!screening)return;
 screening=false;reel.muted=true;reel.loop=true;
 document.body.classList.remove('g-screening');
 watch.querySelector('span').textContent=watch.dataset.start;
 watch.setAttribute('aria-pressed','false');
 if(reel.ended)reel.currentTime=0;
}
function sync(){
 for(const v of clips){
  const visible=onScreen.has(v)&&!document.hidden;
  if(!visible||off()||(screening&&v!==reel)){
   if(!v.paused)v.pause();
   if(v===reel&&!visible)exit();
   continue;
  }
  select(v);
  if(v.paused&&v.getAttribute('src'))v.play().catch(()=>{
    if(v===reel&&screening){exit();v.play().catch(()=>{})}
  });
 }
}
if(clips.length){
 let io=new IntersectionObserver(entries=>{
  for(const ent of entries){
   if(ent.isIntersecting&&ent.intersectionRatio>.08)onScreen.add(ent.target);else onScreen.delete(ent.target)
  }
  sync()
 },{threshold:[0,.09,.3]});
 clips.forEach(v=>io.observe(v));
 new MutationObserver(sync).observe(html,{attributes:true,attributeFilter:['class']});
 document.addEventListener('visibilitychange',sync);
 addEventListener('pageshow',sync);
}
if(reel){
 const toggle=$('.g-console .motion-switch');
 let tick=()=>{hero.style.setProperty('--t',reel.currentTime/14);hero.classList.toggle('is-ending',reel.currentTime>=11.55)};
 reel.addEventListener('timeupdate',tick);
 reel.addEventListener('ended',()=>{exit();sync()});
 reel.addEventListener('error',()=>{
  if(screening)exit();
  watch.hidden=true;
  toggle.hidden=true;
  hero.classList.remove('is-ending');
  reel.removeAttribute('src');
  reel.load();
 });
 watch.addEventListener('click',()=>{
  if(screening){exit();sync();return}
  if(off())toggle.click();
  onScreen.add(reel);select(reel);
  screening=true;
  document.body.classList.add('g-screening');
  watch.querySelector('span').textContent=watch.dataset.exit;
  watch.setAttribute('aria-pressed','true');
  reel.loop=false;reel.muted=false;reel.currentTime=0;
  if(reel.getAttribute('src'))reel.play().catch(()=>{exit();sync()});
  if(scrollY>16)window.scrollTo(0,0);
 });
 document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&screening){exit();sync();watch.focus()}});
 tall.addEventListener('change',()=>{exit();sync()});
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
