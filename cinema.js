(() => {
  'use strict';
  const $ = (q, parent = document) => parent.querySelector(q);
  const all = (q, parent = document) => [...parent.querySelectorAll(q)];
  const programme = $('#work.programme');
  if (!programme) return;
  const grid = $('#collection');
  const tiles = all('.still', grid);
  const byId = new Map(tiles.map(tile => [tile.dataset.id, tile]));
  const query = $('#query');
  const kinds = all('[data-kind]');
  const front = programme.dataset.front === '1';
  const modal = $('#cinema');
  const projection = $('.projection');
  const strip = $('.billboard');
  const manual = $('.copymanual');
  const copying = $('#copy-link');
  const label = $('span', copying);
  const copyText = label.textContent;
  const buttons = all('.slide-pick');
  const frames = all('.feature');
  const initial = new URL(location.href);
  let genre = 'all', view = 'tiles', slide = 0;
  let active, queue, matches = tiles, restore, timer, expanded = false;
  function cycle(n) {
    slide = (n + frames.length) % frames.length;
    frames.forEach((frame, number) => {
      frame.inert = slide !== number;
      if (number === slide) frame.removeAttribute('aria-hidden');
      else frame.setAttribute('aria-hidden','true');
      buttons[number].setAttribute('aria-pressed',String(slide === number));
    });
    strip.dataset.slide = String(slide);
    document.dispatchEvent(new Event('rasmy:slide'));
    $('.counter b').textContent = String(slide+1).padStart(2,'0');
  }
  buttons.forEach((button,i) => button.addEventListener('click', () => cycle(i)));
  all('[data-step]').forEach(button => button.addEventListener('click', () => cycle(slide + Number(button.dataset.step))));
  if (strip) {
    let start;
    strip.addEventListener('touchstart', e => {
      start = e.touches.length === 1 ? e.touches[0] : null;
    }, {passive:true});
    strip.addEventListener('touchend', e => {
      if (!start) return;
      const dx = e.changedTouches[0].clientX - start.clientX;
      const dy = e.changedTouches[0].clientY - start.clientY;
      if (Math.abs(dx) > 60 && Math.abs(dx)>2*Math.abs(dy)) cycle(slide+(dx<0?1:-1));
      start = null;
    }, {passive:true});
  }
  // A broken thumbnail must never disable a project. Keep its actual title as the fallback.
  all('.poster img').forEach(img => {
    const retry = () => {
      const smaller = img.dataset.smaller;
      if (smaller) {
        delete img.dataset.smaller;
        img.src = smaller;
      } else img.hidden = true;
    };
    img.addEventListener('error',retry);
    if (img.complete && !img.naturalWidth) retry();
  });
  const norm = str => str.normalize('NFKD').toLowerCase()
    .replace(/[\u0300-\u036f\u0640\u064b-\u065f\u0670]/g,'')
    .replace(/[ىی]/g,'ي').replace(/ة/g,'ه')
    .replace(/[٠-٩]/g,n => String(n.charCodeAt(0)-1632))
    .replace(/[^\p{L}\p{N}]+/gu,' ').trim();
  const searchMap = new Map(tiles.map(tile => [tile, norm([
    tile.dataset.keywords, tile.dataset.year, tile.dataset.id, $('.genre',tile).textContent
  ].join(' '))]));
  function writeUrl(id, push = false) {
    const url = new URL(location.href);
    for (const [key, value] of Object.entries({
      film:id, genre:genre === 'all'?'':genre, q:query.value.trim(), view:view === 'list'?view:''
    })) value ? url.searchParams.set(key,value) : url.searchParams.delete(key);
    if (url.href !== location.href) {
      try {
        if (push) history.pushState({screening:true}, '', url);
        else history.replaceState(history.state, '', url);
      } catch {} // Files opened locally can disallow history writes.
    }
    all('[data-locale]').forEach(link => {
      if (link.dataset.preview) return;
      link.search = url.search;
      link.hash = url.hash;
    });
  }
  const emptyHeading = $('.none h3'), resetSearch = $('#reset');
  const noHits = emptyHeading.textContent, resetLabel = resetSearch.textContent;
  const language = document.documentElement.lang.split('-')[0];
  let otherHits = 0;
  function filter(update = true) {
    const parts = norm(query.value).split(/\s+/);
    matches = tiles.filter(tile => {
      const visible = (genre === 'all' || tile.dataset.genre === genre)
        && parts.every(w => searchMap.get(tile).includes(w));
      if (!visible) tile.hidden = true;
      return visible;
    });
    const preview = front && !expanded && genre === 'all' && !query.value.trim() && view !== 'list';
    matches.forEach((tile,i) => { tile.hidden = preview && i >= 9; });
    $('#found').textContent = matches.length;
    $('.none').hidden = matches.length !== 0;
    // Keep the search intact when a different category has the requested film.
    otherHits = !matches.length && genre !== 'all' && norm(query.value)
      ? tiles.filter(tile => parts.every(w => searchMap.get(tile).includes(w))).length : 0;
    const emptyText = {ar:'مفيش نتائج في التصنيف ده',zh:'当前分类没有匹配的影片',en:'No matches in this category'};
    const showMore = {ar:'كل التصنيفات',zh:'查看其他分类的结果',en:'Show matches in other categories'};
    emptyHeading.textContent = otherHits ? emptyText[language] || emptyText.en : noHits;
    resetSearch.textContent = otherHits ? (showMore[language] || showMore.en)+' ('+otherHits+')' : resetLabel;
    $('.see-all').hidden = !preview;
    $('.up').hidden = preview || !matches.length;
    kinds.forEach(b => b.setAttribute('aria-pressed',String(genre===b.dataset.kind)));
    all('[data-view]').forEach(b => b.setAttribute('aria-pressed',String(view===b.dataset.view)));
    grid.classList.toggle('as-list',view==='list');
    if (update) writeUrl();
    document.dispatchEvent(new Event('rasmy:filter'));
  }
  $('.jump')?.addEventListener('click', () => {
    expanded=true;
    query.value='';
    genre='all';
    filter();
  });
  function restoreParams() {
    const params = new URL(location.href).searchParams;
    // Collections have no visible filters. Their queue must stay complete.
    if (programme.dataset.playlist) ['genre','q','view'].forEach(key => params.delete(key));
    genre = kinds.some(b => b.dataset.kind===params.get('genre')) ? params.get('genre') : 'all';
    view = params.get('view')==='list' ? 'list':'tiles';
    query.value = (params.get('q') || '').slice(0,96);
    filter(false);
    all('[data-locale]').forEach(a=>{ a.search=location.search; a.hash=location.hash; });
    const selected = byId.get(params.get('film'));
    if (selected) screen(selected, false);
    else if (modal.open) dismiss(false);
  }
  kinds.forEach(b => b.addEventListener('click', () => {
    genre = b.dataset.kind;
    expanded = true;
    filter();
    b.scrollIntoView({block:'nearest',inline:'nearest'});
  }));
  all('[data-view]').forEach(b => b.addEventListener('click', () => {
    view = b.dataset.view;
    filter();
  }));
  query.addEventListener('input', () => filter());
  query.addEventListener('keydown', e => {
    if (e.key !== 'Enter' || e.isComposing) return;
    e.preventDefault();
    const first = matches.length ? $('.cue',matches[0]) : resetSearch;
    first.focus();
  });
  resetSearch.addEventListener('click', () => {
    if (!otherHits) query.value = '';
    expanded = true;
    genre = 'all';
    filter();
    query.focus({preventScroll:true});
  });
  function screen(tile, update = true, origin) {
    const id = tile.dataset.id;
    const title = $('h3', tile).textContent;
    const first = !modal.open;
    if (first) restore = origin || document.activeElement;
    active = tile;
    document.dispatchEvent(new Event('rasmy:playing'));
    queue = matches.includes(tile) ? matches : tiles;
    $('#film-name').textContent = title;
    $('#keep-screen').dataset.moment = ({'867574295':'siwa-1', '869741265':'siwa-2'})[id] || 'film-'+id;
    document.dispatchEvent(new Event('rasmy:moments'));
    const runtime = document.createElement('bdi');
    runtime.dir = 'ltr';
    runtime.textContent = $('.time',tile).textContent;
    $('#film-meta').replaceChildren($('.genre',tile).textContent+' · ',runtime);
    $('#external').href = $('.cue',tile).href;
    const story = $('#story');
    story.hidden = !tile.dataset.story;
    if (!story.hidden) story.href = tile.dataset.story;
    $('#sequence').textContent = String(queue.indexOf(tile)+1).padStart(2,'0')+' / '+queue.length;
    $('.screen-foot .stepper').hidden = queue.length < 2;
    all('[data-nav]').forEach(b => {
      const next = queue[(queue.indexOf(tile)+Number(b.dataset.nav)+queue.length)%queue.length];
      b.title = $('h3',next).textContent;
    });
    label.textContent = copyText;
    clearTimeout(timer);
    manual.hidden = true;
    const player = document.createElement('iframe');
    player.title = title;
    player.allow='autoplay; fullscreen; picture-in-picture; encrypted-media';
    player.allowFullscreen=true;
    player.referrerPolicy='strict-origin-when-cross-origin';
    player.src='https://player.vimeo.com/video/'+id+'?autoplay=1&dnt=1&playsinline=1&loop=0';
    projection.classList.toggle('tall',tile.dataset.port==='1');
    player.addEventListener('load',()=>listen(player));
    if (!update && first) {
      // A shared URL opens a poster. Contact the Vimeo player only after a gesture.
      const poster = $('.poster img',tile)?.cloneNode(true);
      const button = $('#consent').content.firstElementChild.cloneNode(true);
      button.addEventListener('click',()=>{projection.replaceChildren(player);player.focus()},{once:true});
      projection.replaceChildren(...(poster?[poster]:[]),button);
    } else projection.replaceChildren(player);
    if (first) {
      modal.showModal();
      modal.scrollTop = 0;
    }
    document.dispatchEvent(new Event('rasmy:sync'));
    if (update) writeUrl(id,first);
  }
  function dismiss(update = true) {
    clearInterval(pulse);
    projection.replaceChildren();
    modal.close();
    active = null;
    document.dispatchEvent(new Event('rasmy:sync'));
    if (update) {
      if (history.state?.screening) history.back();
      else writeUrl();
    }
    if (restore?.isConnected) restore.focus({preventScroll:true});
  }
  all('[data-film]').forEach(a => a.addEventListener('click',e => {
    const item = byId.get(a.dataset.film);
    if (e.ctrlKey || e.metaKey || e.altKey || e.shiftKey || !item || !modal.showModal) return;
    e.preventDefault();
    screen(item,true,a);
  }));
  function move(n) {
    if (!active || queue.length<2) return;
    screen(queue[(queue.indexOf(active)+n+queue.length)%queue.length]);
  }
  all('[data-nav]').forEach(btn=>btn.addEventListener('click',()=>move(Number(btn.dataset.nav))));
  modal.addEventListener('cancel',e=>{e.preventDefault();dismiss()});
  $('#exit').addEventListener('click',()=>dismiss());
  modal.addEventListener('keydown',e => {
    if (e.target === manual || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.key==='ArrowLeft' || e.key==='ArrowRight') {
      e.preventDefault();
      move(e.key==='ArrowLeft'?-1:1);
    }
  });
  copying.addEventListener('click',async () => {
    const id = active.dataset.id;
    const share = location.protocol==='file:' ? 'https://vimeo.com/'+id :
      new URL(programme.dataset.playlist ? location.pathname+'?film='+id : './works.html?film='+id,location.href).href;
    try {
      await navigator.clipboard.writeText(share);
      if (active?.dataset.id!==id) return;
      label.textContent = copying.dataset.done;
      clearTimeout(timer);
      timer = setTimeout(()=>{label.textContent=copyText},1800);
    } catch {
      if (active?.dataset.id !== id) return;
      manual.value = share;
      manual.hidden = false;
      manual.select();
    }
  });
  const vimeo='https://player.vimeo.com';
  let pulse;
  function ask(player,method,value) {
    if(player.isConnected)player.contentWindow?.postMessage(JSON.stringify({method,value}),vimeo);
  }
  function listen(player) {
    if(!player.isConnected)return;
    ask(player,'getVideoWidth');ask(player,'getVideoHeight');
    if(!programme.dataset.playlist)return;
    for(const event of ['ended','finish','timeupdate','playing'])ask(player,'addEventListener',event);
    clearInterval(pulse);
    pulse=setInterval(()=>{
      if(!modal.open||!player.isConnected){clearInterval(pulse);return}
      ask(player,'getEnded');
    },850);
  }
  window.addEventListener('message',e=>{
    if(e.origin!=='https://player.vimeo.com'||!active||!modal.open||e.source!==$('iframe',projection)?.contentWindow)return;
    let msg=e.data;try{if(typeof msg==='string')msg=JSON.parse(msg)}catch{return}
    const f=$('iframe',projection);
    if(msg?.event==='ready'||msg?.event==='loaded')listen(f);
    if(msg?.method==='getVideoHeight')f.dataset.h=msg.value;
    if(msg?.method==='getVideoWidth')f.dataset.w=msg.value;
    if(f.dataset.w&&f.dataset.h)projection.classList.toggle('tall',Number(f.dataset.h)>Number(f.dataset.w));
    if(!programme.dataset.playlist)return;
    const atEnd=['ended','finish'].includes(msg?.event)||(msg?.method==='getEnded' && msg.value===true)||
      (msg?.event==='timeupdate' && msg.data?.duration>1 && msg.data.seconds>=msg.data.duration-.045);
    if(atEnd && queue.indexOf(active)<queue.length-1) {
      clearInterval(pulse);
      move(1);
    }
  });
  window.addEventListener('popstate',restoreParams);
  restoreParams();
  if ((front || $('.opening-sets')) && !modal.open && !location.hash && (initial.searchParams.has('q') || initial.searchParams.has('genre'))) {
    programme.scrollIntoView({behavior:'instant'});
  }
})();
