(() => {
  'use strict';
  // At the minimum vehicle count, replace a 15-seat capacity with 14 for every
  // unfilled place, stopping when no 15-passenger vehicles remain.
  function routePlan(n) {
    const total = Math.ceil(n / 15);
    const small = Math.min(total, total * 15 - n);
    const large = total - small;
    return {small, large, spare: small * 14 + large * 15 - n, total};
  }
  const get = sel => document.querySelector(sel);
  const all = sel => Array.from(document.querySelectorAll(sel));
  const root = get('.ls');
  if (!root) return;
  const text = JSON.parse(root.dataset.text);
  const stage = get('.ls-stage');
  const desk = get('.ls-desk');
  const planner = get('#planner');
  const question = get('.ls-question h2');
  const explanation = get('.ls-question p');
  const original = [question.textContent, explanation.textContent];
  let cut = 0;
  const cancelCut = () => { clearTimeout(cut); cut = 0; };
  const city = all('[data-city]');
  const seats = all('[data-out]');
  const startRoutes = city.map(el => el.textContent);
  const startStatus = seats.map(el => el.textContent);
  const face = get('.ls-desk-art');
  const swapButton = get('[data-swap]');
  const finish = get('[data-to="last"]');
  const announce = get('.ls-status');
  const low = () => matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.classList.contains('no-motion');
  const focusEl = el => el.focus({preventScroll:true});
  const input = all('.ls-line input');
  const values = s => s.replace(/[٠-٩۰-۹]/g,d=>String(d.charCodeAt(0) & 15)).trim();
  const lang = document.documentElement.lang.split('-')[0];
  const num = n => n.toLocaleString(lang === 'ar' ? 'ar-EG' : lang, {useGrouping:false});
  const navSync = () => {
    const urls = all('a[data-locale]');
    for (const a of urls) {
      const u = new URL(a.href);
      for (const [i,key] of ['a','b'].entries()) {
        const v = values(input[i].value);
        if (/^[0-9]{1,4}$/.test(v)) u.searchParams.set(key, v);
      }
      u.hash = location.hash;
      a.href = u.href;
    }
  };
  const useScene = (name,focus=true) => {
    cancelCut();
    const fixed = name==='solved';
    const current = fixed ? 'desk' : name;
    const panel = get('[data-scene="'+current+'"]');
    if (!panel) return;
    stage.dataset.stepName = current;
    if (current !== 'last') {
      desk.classList.toggle('is-set',fixed);
      question.textContent = fixed ? text.ready : original[0];
      explanation.textContent = fixed ? text.answer : original[1];
      swapButton.hidden = fixed;
      finish.hidden = !fixed;
      face.disabled = fixed;
      city.forEach((label,i)=>label.textContent=startRoutes[fixed?1-i:i]);
      seats.forEach((label,i)=>label.textContent=fixed?text.seated:startStatus[i]);
      announce.textContent=fixed?text.ready:'';
    }
    all('.ls-scene').forEach(el=>el.hidden=el!==panel);
    get('.ls-reel span').textContent='0'+({first:1,desk:2,last:3})[current];
    if (focus) {
      if (!fixed && stage.getBoundingClientRect().top < -50) window.scrollTo({top:0,behavior:'instant'});
      focusEl(fixed && low() ? finish : panel.querySelector('h1,h2'));
    }
    if(fixed && !low() && !document.hidden){
      desk.classList.add('ls-autocut');
      cut = window.setTimeout(()=>{
        if(location.hash==='#solved' && !document.hidden && stage.getBoundingClientRect().bottom>innerHeight*.52 &&
          (!stage.contains(document.activeElement) ? document.activeElement===document.body : document.activeElement!==get('.ls-desk .ls-sub'))) show('last');
        else desk.classList.remove('ls-autocut');
      },2450);
    } else desk.classList.remove('ls-autocut');
  };
  document.addEventListener('visibilitychange',()=>{
    if (document.hidden && cut) {cancelCut();desk.classList.remove('ls-autocut')}
  });
  stage.addEventListener('keydown', e=>{
    if(cut && (e.key==='Tab' || e.key==='Escape')) {cancelCut();desk.classList.remove('ls-autocut')}
  });
  const show = name => {
    const url = new URL(location.href);
    planner.hidden=true;
    url.hash = name==='first'?'story':name;
    history.replaceState(history.state,'',url);
    navSync();
    useScene(name);
  };
  all('[data-to]').forEach(el=>el.addEventListener('click',()=>show(el.dataset.to)));
  function swap(){
    if (desk.classList.contains('is-set')) return;
    show('solved');

  }
  swapButton.addEventListener('click',swap);
  face.addEventListener('click',swap);
  let down;
  face.addEventListener('pointerdown',e=>{down=e.clientX});
  face.addEventListener('pointercancel',()=>down=null);
  face.addEventListener('pointerup',e=>{if(down!=null&&Math.abs(e.clientX-down)>24)swap();down=null});
  const openHash = () => {
    const hash=location.hash.slice(1);
    planner.hidden = hash!=='planner';
    if(['desk','solved','last','story'].includes(hash))useScene(hash==='story'?'first':hash,false);
    navSync();
  };
  window.addEventListener('hashchange',openHash);
  all('a[href="#planner"]').forEach(a=>a.addEventListener('click',()=>{planner.hidden=false;focusEl(get('.ls-plan h2'))}));
  // The planner is local. Only a deliberate visit to a King Long link carries a route count.
  const lines=all('.ls-line');
  const result=get('.ls-total'), error=get('#ls-error'), fallback=get('.ls-slip textarea');
  const copy=get('[data-copy]'), print=get('[data-print]'), response=get('[data-feedback]');
  const params=new URLSearchParams(location.search);
  ['a','b'].forEach((k,i)=>{
    const init=params.get(k);
    if (init!==null && /^[0-9]{1,4}$/.test(init)) input[i].value=String(+init);
  });
  let summary='';
  function calc() {
    const numbers=input.map(el=>values(el.value)).map(s=>/^[0-9]{1,4}$/.test(s)?+s:NaN);
    const totalP=numbers[0]+numbers[1];
    const valid = totalP>0;
    let fleet=0,empty=0;
    const buffer=[text.summary];
    summary='';
    response.textContent='';
    fallback.hidden=true;
    copy.disabled=print.disabled=!valid;
    error.hidden=valid;
    error.textContent=valid?'':totalP===0?text.zero:text.wait;
    all('[data-preset]').forEach(el=>el.setAttribute('aria-pressed',String(numbers.join(',')===el.dataset.preset)));
    lines.forEach((line,i)=>{
      const count=numbers[i], bad=Number.isNaN(count);
      const link=line.querySelector('.ls-company'), choice=line.querySelector('[data-choice]');
      input[i].setAttribute('aria-invalid',String(bad));
      line.querySelector('[data-step="-1"]').disabled=!bad && count<=0;
      line.querySelector('[data-step="1"]').disabled=!bad && count>=9999;
      choice.textContent='';
      link.hidden=bad||!count;
      if (bad) return;
      if (count===0) {choice.textContent=text.none;return}
      const plan=routePlan(count);
      const models=[plan.small?num(plan.small)+' × King Long 15':'',plan.large?num(plan.large)+' × Kingo 16':''].filter(Boolean);
      const label=line.querySelector('label').textContent;
      const mix=models.join('  +  ');
      const safety=document.createElement('bdi');
      safety.dir='ltr';
      safety.textContent=mix;
      const free=document.createElement('span');
      free.textContent=text.spare+' '+num(plan.spare);
      choice.append(safety,free);
      fleet+=plan.total;
      empty+=plan.spare;
      const url=new URL(link.href);
      url.searchParams.set('staff',count);
      link.href=url.href;
      buffer.push(label+' · '+text.passengers+' '+num(count)+'\n\u2066'+mix+'\u2069 · '+free.textContent);
    });
    result.replaceChildren();
    if(valid) {
      const totals=[[text.passengers,totalP],[text.van,fleet],[text.spare,empty]];
      for(const [label,count] of totals){
        const span=document.createElement('span'),b=document.createElement('b');
        b.textContent=num(count);
        span.append(b,label);
        result.append(span);
      }
      buffer.push(totals.map(([l,c])=>l+' '+num(c)).join(' · '),get('.ls-rule').textContent);
      summary=buffer.join('\n\n');
    }
    navSync();
  }
  all('[data-preset]').forEach(button=>button.addEventListener('click',()=>{
    button.dataset.preset.split(',').forEach((v,i)=>input[i].value=v);
    calc();
  }));
  input.forEach((el,i)=>{
    el.addEventListener('input',calc);
    el.addEventListener('focus',()=>el.select());
    lines[i].querySelectorAll('[data-step]').forEach(b=>b.addEventListener('click',()=>{
      const v=values(el.value);
      const current=/^[0-9]{1,4}$/.test(v)?+v:0;
      el.value=String(Math.max(0,Math.min(9999,current + +b.dataset.step)));
      calc();
    }));
  });
  copy.addEventListener('click', async ()=>{
    if (!summary) return;
    try {await navigator.clipboard.writeText(summary);response.textContent=text.copied}
    catch {
      fallback.hidden=false;
      fallback.value=summary;
      response.textContent=text.fallback;
      fallback.select();
    }
  });
  print.addEventListener('click',()=>{if(summary)window.print()});
  window.addEventListener('pageshow',()=>{openHash();calc()});
  openHash();
  calc();
})();
