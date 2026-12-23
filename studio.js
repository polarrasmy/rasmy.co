(() => {
  const all = selector => [...document.querySelectorAll(selector)];
  const menu = document.querySelector('#menu');
  function toggle(open) {
    document.querySelector('.head').classList.toggle('open', open);
    menu.setAttribute('aria-expanded',String(open));
  }
  menu.addEventListener('click', () => toggle(menu.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
      toggle(false);
      menu.focus();
    }
  });
  document.addEventListener('click',e=>{if(!e.target.closest('.head')) toggle(false)});
  if (document.body.classList.contains('index')) {
    const qs=new URLSearchParams(location.search);
    if(['q','genre','film'].some(k=>qs.has(k)))location.replace('./works.html'+location.search);
    const legacy = new Map([['#contact','contact'],['#packages','plan'],['#lab','lab'],['#services','group'],['#brief','contact']]);
    const target = legacy.get(location.hash);
    if (target) location.replace('./' + target + '.html');
  }
  if (document.querySelector('#brief')) {
    const values = new URLSearchParams(location.search).getAll('type');
    const select = document.querySelector('select[name="type"]');
    function setLinks(type) {
      const valid = [...select.options].some(o => o.value === type);
      all('[data-locale]').forEach(a=>{ a.search = valid ? '?type=' + encodeURIComponent(type) : ''; });
    }
    if (values.length === 1) setLinks(values[0]);
    select.addEventListener('change',()=>setLinks(select.value));
  }
  const frames=all('.scene'), choices=all('.thumb');
  choices.forEach((el,i)=>el.addEventListener('click',()=>{
    choices.forEach((b,j)=>b.setAttribute('aria-pressed', String(i===j)));
    frames.forEach((s,j)=>s.classList.toggle('current',i===j));
    const title=document.querySelector('#frame-title');
    title.href=el.dataset.href;
    title.firstChild.nodeValue=el.dataset.title+' ';
  }));
  const filters=all('[data-filter]');
  filters.forEach(b=>b.addEventListener('click',()=>{
    filters.forEach(btn=>btn.setAttribute('aria-pressed', String(btn===b)));
    all('.filmgrid .tile').forEach(t=>{t.hidden=b.dataset.filter!=='-1' && t.dataset.cat!==b.dataset.filter});
  }));
  all('[data-vimeo]').forEach(btn=>btn.addEventListener('click',()=>{
    const player=document.createElement('iframe');
    player.src='https://player.vimeo.com/video/'+btn.dataset.vimeo+'?autoplay=1&dnt=1';
    player.title=btn.getAttribute('aria-label');
    player.allow='autoplay; fullscreen; picture-in-picture';
    player.allowFullscreen=true;
    btn.replaceWith(player);
    player.focus();document.dispatchEvent(new Event('rasmy:playing'));
  }));
})();

