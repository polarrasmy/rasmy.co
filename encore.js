(() => {
  'use strict';
  const area = document.querySelector('#tickets');
  if (!area) return;
  const row = area.querySelector('.ec-row'), stage = area.querySelector('.ec-stage');
  const tabs = Array.from(row.querySelectorAll('[role=tab]'));
  const panels = tabs.map(t => document.getElementById(t.getAttribute('aria-controls')));
  const rtl = document.documentElement.dir === 'rtl' || getComputedStyle(area).direction === 'rtl';
  const quiet = () => document.documentElement.classList.contains('no-motion') || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const movement = () => quiet() ? 'instant' : 'smooth';
  const next = Array.from(area.querySelectorAll('[data-next-key]'));
  const stamp = tab => {
    tab.classList.add('punched');
    try {sessionStorage.setItem('rasmy.seen.'+tab.id, 'yes')} catch {}
  };
  tabs.forEach(tab => {
    try {if (sessionStorage.getItem('rasmy.seen.'+tab.id)) tab.classList.add('punched')} catch {}
  });
  let current = 0;
  if('IntersectionObserver' in window) new IntersectionObserver(entries=>{
    if(entries[0].isIntersecting) stamp(tabs[current]);
  },{threshold:.35}).observe(stage);
  next.forEach(link=>link.addEventListener('click',()=>select(tabs.findIndex(t=>t.dataset.selection===link.dataset.nextKey),'focus')));
  function scrollToSelection(instant=false){
    const top=row.getBoundingClientRect().top;
    const bottom=stage.getBoundingClientRect().bottom;
    const end=area.querySelector('.ec-next').getBoundingClientRect().bottom;
    const heading=area.querySelector('.ec-head').getBoundingClientRect();
    const room=innerHeight-(end-top);
    const inset=top-heading.top;
    let offset;
    if(room>=inset+14) offset=inset+Math.min(42, Math.max(10,(room-inset)/2));
    else offset=Math.min(22,Math.max(12,room/2));
    // A short display prioritises the live example over the second row of tickets.
    if(bottom-top+8>innerHeight) offset=Math.max(innerHeight-(bottom-top)-12,-row.offsetHeight-2);
    if(Math.abs(top-offset)<5)return;
    window.scrollBy({top:top-offset, behavior:instant ? 'instant' : movement()});
  }
  function select(i, mode = 'user') {
    current = (i + tabs.length) % tabs.length;
    stage.classList.toggle('classic',panels[current].classList.contains('ec-classic'));
    next.forEach((el,k)=>el.hidden=k!==current);
    if(mode!=='restore'||location.hash.startsWith('#ticket')) stamp(tabs[current]);
    tabs.forEach((tab, k) => {
      const active = k === current;
      tab.tabIndex = active ? 0 : -1;
      tab.setAttribute('aria-selected', active ? 'true' : 'false');
      const panel = panels[k];
      if (!active) panel.querySelector('video')?.pause();
      panel.hidden = !active;
    });
    document.dispatchEvent(new CustomEvent('rasmy:select',{detail:{key:tabs[current].dataset.selection}}));
    if(mode !== 'restore') {
      const url = new URL(location.href);
      url.hash = current === 0 ? 'tickets' : tabs[current].id;
      history.replaceState(history.state, '', url);
      document.querySelectorAll('[data-locale]').forEach(a => { a.hash = url.hash; });
      if (mode === 'focus') tabs[current].focus({preventScroll:true});
      requestAnimationFrame(()=>scrollToSelection());
    }
  }
  function restore() {
    const name = location.hash.slice(1);
    const slot = tabs.findIndex(tab => tab.id === name);
    if(slot !== -1) {
      select(slot, 'restore');
      document.querySelectorAll('[data-locale]').forEach(a=>a.hash=location.hash);
      requestAnimationFrame(()=>scrollToSelection(true));
    }
    else if(name === 'tickets' || name === 'work' || !name) select(0,'restore');
  }
  tabs.forEach((tab, i) => {
    tab.addEventListener('click', () => select(i));
    tab.addEventListener('keydown', e => {
      const by = window.matchMedia('(max-width:830px)').matches ? 3 : 1;
      const key = { ArrowLeft: i + (rtl ? 1 : -1), ArrowRight: i + (rtl ? -1 : 1),
                    ArrowDown: i + by, ArrowUp: i - by, Home: 0, End: tabs.length - 1 }[e.key];
      if(key !== undefined) {e.preventDefault();select(key,'focus');}
    });
  });
  let start, suppress = 0;
  stage.addEventListener('touchstart', e => {
    start = stage.classList.contains('classic') && !e.target.closest('button,a,input') && e.touches.length === 1 ? e.touches[0] : null;
  }, {passive:true});
  stage.addEventListener('touchcancel', () => {start = null;});
  stage.addEventListener('touchend', e => {
    if(!start || e.touches.length > 0) return;
    const dx = e.changedTouches[0].clientX - start.clientX;
    const dy = e.changedTouches[0].clientY - start.clientY;
    start = null;
    if(Math.abs(dx) < Math.max(46,Math.abs(dy)*1.55)) return;
    suppress = performance.now()+350;
    select(current + (dx > 0 ? 1 : -1) * (rtl ? 1 : -1));
  },{passive:true});
  stage.addEventListener('click', e => {
    if(!stage.classList.contains('classic')) return;
    if(performance.now()<suppress && e.detail){e.preventDefault();e.stopPropagation();return;}
    if (e.target.closest('a, button, p, h3, small') || window.getSelection()?.toString()) return;
    panels[current].querySelector('.ec-action').click();
  },true);
  area.querySelectorAll('.ec-type a').forEach(a => {
    const prefetch = () => {
      if(navigator.connection?.saveData || a.dataset.loaded) return;
      const hint=document.createElement('link');
      hint.rel='prefetch';hint.as='document';hint.href=a.href;document.head.appendChild(hint);
      a.dataset.loaded='1';
    };
    a.addEventListener('pointerenter',prefetch);
    a.addEventListener('focus',prefetch);
  });
  document.addEventListener('encore:explore',() => select(1,'focus'));
  document.querySelector('.edit-links a[href="#tickets"]')?.addEventListener('click', e => {
    e.preventDefault();
    if(location.hash !== '#tickets') history.pushState(null,'','#tickets');
    select(0,'restore');
    document.querySelectorAll('[data-locale]').forEach(a => { a.hash = 'tickets'; });
    if(quiet() || navigator.connection?.saveData) area.scrollIntoView({behavior:movement(),block:'start'});
    else {
      const layer=document.createElement('div');
      layer.className='v4-portal';
      layer.setAttribute('aria-hidden','true');
      layer.innerHTML='<i></i><b></b>';
      document.body.append(layer);
      area.scrollIntoView({behavior:'smooth',block:'start'});
      setTimeout(()=>layer.remove(),1170);
    }
    tabs[0].focus({preventScroll:true});
  });
  const hero = document.querySelector('.g-hero');
  let task;
  function wake(){
    hero.classList.remove('resting');clearTimeout(task);
    if(!quiet())task=setTimeout(()=>hero.classList.add('resting'),3200);
  }
  ['pointermove','pointerdown','keydown','focusin'].forEach(k=>hero.addEventListener(k,wake,{passive:true}));
  wake();
  if(!quiet()&&!navigator.connection?.saveData) {
    const heroStill=new Image();
    heroStill.src=new URL('portal.jpg',document.currentScript.src);
  }
  window.addEventListener('hashchange',restore);
  window.addEventListener('pageshow',e=>{
    if(!e.persisted && location.hash==='#'+tabs[current].id && tabs[current].getBoundingClientRect().top<10)
      requestAnimationFrame(()=>scrollToSelection(true));
  });
  restore();
})();
