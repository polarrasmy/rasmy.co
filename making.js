(()=>{
'use strict';
document.querySelectorAll('.mk-reader-box').forEach(box=>{
 const q=s=>box.querySelector(s);
 const d=JSON.parse(q('script').textContent),video=q('video'),input=q('input'),graph=q('.mk-graph'),screen=q('.mk-screen');
 const buttons=[...box.querySelectorAll('.mk-shots button')],play=q('.mk-btn');
 const last=d.y.length-1,fps=d.fps;let frame=0,raf=0,loaded=false,shown=-1;
 const ar=document.documentElement.lang==='ar',dig=n=>ar?String(n).replace(/\d/g,c=>'٠١٢٣٤٥٦٧٨٩'[c]):String(n);
 const pad=n=>dig(String(n).padStart(2,'0'));
 function paint(f){
  frame=f;input.value=f;graph.style.setProperty('--at',f/last*100+'%');
  let s=d.s.length-1;while(s&&d.s[s][0]>f)s--;
  q('[data-f]').textContent=dig(f+1);q('[data-y]').textContent=dig(Math.round(d.y[f]));
  q('[data-t]').textContent=pad(Math.floor(f/fps))+':'+pad(f%fps);
  input.setAttribute('aria-valuetext',d.s[s][1]+', '+(f+1)+' / '+(last+1)+', '+Math.round(d.y[f])+'%');
  if(s!==shown){shown=s;q('.mk-now h3').textContent=d.s[s][1];q('.mk-now p').textContent=d.s[s][2];
   buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===s)))}
 }
 function load(){if(loaded)return;loaded=true;video.src=video.dataset.src;video.load()}
 let want=null;
 function seek(f){load();paint(f);want=f;if(video.readyState>=1&&!video.seeking)go()}
 function go(){if(want===null)return;const t=(want+.5)/fps;want=null;video.currentTime=t}
 video.addEventListener('loadedmetadata',go);
 video.addEventListener('seeked',()=>{screen.classList.add('on');go()});
 function stop(){video.pause();cancelAnimationFrame(raf);play.textContent=play.dataset.play}
 function tick(){paint(Math.min(last,Math.floor(video.currentTime*fps)));if(!video.paused)raf=requestAnimationFrame(tick)}
 input.addEventListener('input',()=>{stop();seek(+input.value)});
 buttons.forEach((b,i)=>b.addEventListener('click',()=>{stop();seek(d.s[i][0])}));
 play.addEventListener('click',()=>{
  if(!video.paused){stop();return}
  load();want=null;if(frame>=last)video.currentTime=0;
  video.play().then(()=>{screen.classList.add('on');play.textContent=play.dataset.stop;tick()}).catch(stop);
 });
 video.addEventListener('ended',()=>{stop();paint(last)});
 document.addEventListener('visibilitychange',()=>{if(document.hidden)stop()});
 if('IntersectionObserver'in window)new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){if(!loaded)seek(frame);o.disconnect()}},{rootMargin:'300px'}).observe(box);
 input.disabled=false;play.hidden=false;paint(d.start||0);
});
})();
