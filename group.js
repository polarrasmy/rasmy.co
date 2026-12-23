(()=>{
'use strict';
const $=s=>document.querySelector(s),many=s=>[...document.querySelectorAll(s)];
const html=document.documentElement,off=()=>html.classList.contains('no-motion');
const reel=$('#reel'),onScreen=new Set(),clips=many('video.gr-loop');
const tall=matchMedia('(max-aspect-ratio:7/10)');
const square=matchMedia('(max-aspect-ratio:5/4)');
const sourceFor=v=>(tall.matches&&v.dataset.tall)||(square.matches&&v.dataset.square)||v.dataset.file;
const remotePreview=location.hostname==='raw.githack.com';
const cached=new Map();
window.rasmyMedia=async function(v,file){
 if(v.dataset.active===file&&v.hasAttribute('src'))return;
 v.dataset.active=file;
 v.muted=true;
 if(!remotePreview){v.src=file;return}
 if(!cached.has(file)){
   const response=fetch(file).then(r=>{if(!r.ok)throw Error('video');return r.blob()}).then(b=>URL.createObjectURL(new Blob([b],{type:'video/mp4'}))).catch(()=>file);
   cached.set(file,response);
 }
 const src=await cached.get(file);
 if(v.dataset.active===file&&v.getAttribute('src')!==src)v.src=src;
};
function sync(){
 for(const v of clips){
  if(v.dataset.hold==='true'||(off()&&v.dataset.manual!=='true')||document.hidden||!onScreen.has(v)){
   if(!v.paused)v.pause();
   continue;
  }
  const file=sourceFor(v);
  if(v.dataset.active!==file){
   v.classList.remove('has-frames');
   if(v===reel)document.body.classList.remove('in-cut');
   window.rasmyMedia(v,file).then(sync);
   continue;
  }
  if(v.paused&&v.hasAttribute("src")&&!v.error)v.play().catch(()=>{});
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
 const reshape=()=>{
   if(reel&&reel.dataset.active!==sourceFor(reel)){
     reel.classList.remove('has-frames');
     document.body.classList.remove('in-cut');
     if(off()){
       reel.removeAttribute('src');
       delete reel.dataset.active;
       reel.load();
     }
   }
   sync()
 };
 for(const format of [tall,square]){
   if(format.addEventListener)format.addEventListener('change',reshape);
   else format.addListener(reshape);
 }
}
if(reel){
 // Sync the title to decoded pictures, not to page-load time or a CSS timeline.
 const titleAt=time=>{
   const inCut=time>=1.23&&time<10.6&&reel.classList.contains('has-frames');
   document.body.classList.toggle('in-cut',inCut);
 };
 const showFrame=()=>{
   reel.classList.add('has-frames');
   titleAt(reel.currentTime);
 };
 reel.addEventListener('playing',showFrame);
 reel.addEventListener('error',()=>{
   reel.classList.remove('has-frames');
   titleAt(0);
 });
 if(reel.requestVideoFrameCallback){
   const follow=(now,frame)=>{
     titleAt(frame.mediaTime);
     reel.requestVideoFrameCallback(follow);
   };
   reel.requestVideoFrameCallback(follow);
 }else reel.addEventListener('timeupdate',()=>titleAt(reel.currentTime));
 const track=$('.edit-strip'),keys=many('.edit-strip button');
 let selected=-1,job=0;
 const mark=(time)=>{
   let k=0;
   keys.forEach((b,i)=>{if(time>=+b.dataset.time)k=i});
   if(k!==selected){
     keys.forEach((b,i)=>b.setAttribute('aria-pressed',String(k===i)));
     selected=k;
   }
   const start=+keys[k].dataset.time,end=keys[k+1]?+keys[k+1].dataset.time:(reel.duration||11.5);
   keys[k].style.setProperty('--at',Math.min(1,Math.max(0,(time-start)/(end-start))));
 };
 const jump=async k=>{
   const file=sourceFor(reel);
   const n=++job;
   const target=+keys[k].dataset.time+(k===2 && off() ? .62 : .04);
   mark(target);
   await window.rasmyMedia(reel,file);
   if(n!==job)return;
   const cue=()=>{
     if(n!==job)return;
     reel.currentTime=target;
     if(!off())sync();
   };
   if(reel.readyState<1){
     reel.addEventListener('loadedmetadata',cue,{once:true});
     reel.preload='auto';reel.load();
   }else cue();
 };
 keys.forEach((b,k)=>b.addEventListener('click',()=>jump(k)));
 reel.addEventListener('timeupdate',()=>mark(reel.currentTime));
 reel.addEventListener('seeked',()=>{showFrame();mark(reel.currentTime)});
 track.addEventListener('keydown',e=>{
    if(!['ArrowLeft','ArrowRight'].includes(e.key))return;
    const k=(keys.indexOf(e.target)+(e.key==='ArrowRight'?1:-1)+keys.length)%keys.length;
    e.preventDefault();keys[k].focus();jump(k);
 });
 mark(0);track.hidden=false;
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
