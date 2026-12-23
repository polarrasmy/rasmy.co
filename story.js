(()=>{
'use strict';
const root=document.documentElement;
const rail=document.querySelector('.rush-scene');
const reduced=()=>root.classList.contains('no-motion');
if(rail){
 const video=rail.querySelector('video'), handle=rail.querySelector('.hold'),meter=rail.querySelector('.rush-progress i'),still=rail.querySelector('.holdframe');
 const buttons=Array.from(rail.querySelectorAll('.rush-reel button')), notes=Array.from(rail.querySelectorAll('.rush-notes p'));
 let now=0;
 function choose(index){
   if(now===index)return;
   now=index;
   buttons.forEach((b,i)=>{b.setAttribute('aria-pressed',String(index===i));notes[i].hidden=index!==i});
   if(!reduced()&&notes[index].animate)notes[index].animate([{opacity:.3,transform:'translateY(5px)'},{opacity:1,transform:'none'}],{duration:320,easing:'ease-out'});
 }
 function update(){
   if(!still.hidden)return;
   let i=0;
   buttons.forEach((b,j)=>{if(video.currentTime>=Number(b.dataset.start))i=j});
   choose(i);
   meter.style.transform='scaleX('+(video.duration?video.currentTime/video.duration:0)+')'
 }
 function display(paused){
   handle.dataset.stopped=String(paused);
   handle.setAttribute('aria-label',paused?handle.dataset.run:handle.dataset.freeze);
 }
 function pause(){
   video.dataset.manual='false';
   video.dataset.hold='true';
   video.pause(); display(true);
 }
 async function resume(){
   video.dataset.manual='true';
   video.dataset.hold='false';
   await window.rasmyMedia(video,video.dataset.file);
   if(video.dataset.hold==='true')return;
   if(!still.hidden)video.currentTime=Number(buttons[now].dataset.start)+.03;
   try{await video.play();still.hidden=true;display(false)}catch{display(true)}
 }
 buttons.forEach((b,j)=>b.addEventListener('click',()=>{
    pause();choose(j);
    still.src=b.dataset.still;still.hidden=false;
    if(video.readyState>0)video.currentTime=Number(b.dataset.start)+.03;
    meter.style.transform='scaleX('+(video.duration?Number(b.dataset.start)/video.duration:j/buttons.length)+')';
    // The image and the chosen frame should share the viewport.
    const image=rail.querySelector('.rush-image');
    const bounds=image.getBoundingClientRect();
    if(bounds.top < -4){
      const last=rail.querySelector('.rush-reel').getBoundingClientRect().bottom;
      const offset=Math.max(-bounds.height*.10,Math.min(18,innerHeight-14-(last-bounds.top)));
      if(bounds.top<offset-3)window.scrollBy({top:bounds.top-offset,behavior:reduced()?'instant':'smooth'});
    }
 }));
 handle.addEventListener('click',()=>video.paused?resume():pause());
 video.addEventListener('timeupdate',update);
 video.addEventListener('playing',()=>display(false));
 video.addEventListener('pause',()=>display(true));
 display(video.paused);
 new MutationObserver(()=>{
   video.dataset.manual='false';
   if(reduced()){video.pause();display(true)}
   else{video.dataset.hold='false';still.hidden=true;document.dispatchEvent(new Event('rasmy:loops'))}
 }).observe(root,{attributes:true,attributeFilter:['class']});
}
const pages=new Set();
function anticipate(event){
 const a=event.target.closest?.('a[href]');
 if(!a||a.origin!==location.origin||a.target||a.download||!a.pathname.endsWith('.html')||a.pathname===location.pathname||a.search||pages.has(a.href)||pages.size>=5||navigator.connection?.saveData||navigator.connection?.effectiveType==='2g')return;
 if(!a.closest('.g-casegrid,.g-directory,.endframe,.g-pair,#nav,.navend,.takes'))return;
 const link=document.createElement('link');link.rel='prefetch';link.as='document';link.href=a.href;
 pages.add(a.href);document.head.appendChild(link);
}
document.addEventListener('pointerover',anticipate,{passive:true});
document.addEventListener('focusin',anticipate);
})();

