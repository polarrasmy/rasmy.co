(() => {
  'use strict';
  const scene = document.querySelector('.ms-scene');
  const radios = [...document.querySelectorAll('.kg-ticket input[name="kg-model"]')];
  if (!scene && !radios.length) return;

  // A shared URL wins on first entry. A return trip should respect any model
  // change made on the other page, even when the browser restores a cached DOM.
  const modelKey = 'rasmy.kingLong.model.' + new URL('.', document.currentScript.src).pathname;
  const validModel = n => n === '15' || n === '16' ? n : '';
  function readModel(back) {
    const param = validModel(new URL(location.href).searchParams.get('model'));
    let saved = '';
    try { saved = validModel(sessionStorage.getItem(modelKey)); } catch {}
    return back ? saved || param : param || saved;
  }
  function syncModel(value) {
    const url = new URL(location.href);
    if (value) {
      try { sessionStorage.setItem(modelKey, value); } catch {}
      if (url.searchParams.get('model') !== value) {
        url.searchParams.set('model', value);
        try { history.replaceState(history.state, '', url); } catch {}
      }
      document.querySelectorAll('[data-locale]').forEach(a => { a.search = url.search; });
    }
    document.dispatchEvent(new Event('rasmy:model'));
    document.querySelectorAll('[data-ms-case],[data-kg-return]').forEach(a => {
      a.search = '?model=' + (value || '15');
    });
  }
  function restoreChoice(apply) {
    function load(back) {
      const value = readModel(back);
      apply(value || '15');
      syncModel(value);
    }
    load(performance.getEntriesByType('navigation')[0]?.type === 'back_forward');
    window.addEventListener('pageshow', e => { if (e.persisted) load(true); });
  }
  if (radios.length) {
    restoreChoice(value => radios.forEach(input => { input.checked = input.value === value; }));
    radios.forEach(input => input.addEventListener('change', () => {
      if (input.checked) syncModel(input.value);
    }));
  }
  if (!scene) return;
  const panel = scene.closest('[data-piece="king-long"]');
  const el = name => scene.querySelector('[data-ms="' + name + '"]');
  const stock = el('stock'), hall = el('hall'), bus = el('bus'), number = el('number');
  const passenger = el('wait'), chairs = el('chairs');
  const symbols = [...scene.querySelectorAll('[data-ms-chair]')];
  const buttons = [...scene.querySelectorAll('[data-ms-model]')];
  const results = [...scene.querySelectorAll('[data-ms-info]')];
  const replay = scene.querySelector('.ms-replay');
  const root = document.documentElement;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const quiet = () => root.classList.contains('no-motion') || reduced.matches;
  const clamp = n => Math.max(0, Math.min(n, 1));
  function ease(a, b, value) {
    const t = clamp((value-a)/(b-a));
    return t*t*t*(10+t*(6*t-15));
  }
  const mix = (a,b,t) => a+(b-a)*t;
  const pt = v => Math.round(v*100)/100;
  const place = (node,x,y,s=1,r=0) => node.setAttribute('transform',
    'translate('+pt(x)+' '+pt(y)+') rotate('+pt(r)+') scale('+Math.round(s*1000)/1000+')');
  const opacity = (node,v) => node.setAttribute('opacity',pt(v));
  const cabin = [[126,98],[221,98],[316,98],[316,161],[411,98],
    [126,161],[221,161],[221,227],[316,227],[411,161],
    [126,289],[126,227],[221,289],[316,289]];
  const end = 3600;
  let selected = 0, transfer = 0, raf = 0, running = false;
  function render(time, capacity) {
    const rotate = -5 * (1-ease(230,1030,time));
    const print = ease(670,1330,time);
    const busIn = ease(2360,3490,time);
    const ink = ease(940,1340,time);
    const paperTilt = 'rotate('+pt(rotate)+' 380 220)';
    stock.setAttribute('transform',paperTilt + ' translate('+pt(80*print)+' '+pt(-18*print)+') translate(300 215) scale('+(1+print*.61)+') translate(-300 -215)');
    chairs.setAttribute('transform',paperTilt);
    opacity(stock,1-ease(770,1190,time));
    opacity(hall,ease(900,1500,time)*(1-ease(2220,2870,time)));
    opacity(bus,ease(2540,3210,time));
    bus.setAttribute('transform','translate('+pt(-175*(1-busIn))+' 0)');
    opacity(passenger,1-ease(0,.34,capacity));
    for(let i=0;i<symbols.length;i++) {
      const col=i%5, row=Math.floor(i/5);
      const lag = row*49+col*23;
      const aperture=ease(720+lag,1510+lag,time);
      const move=ease(2210+lag,3330+lag,time);
      const x0=mix(222+40*col,172+104*col,aperture);
      const y0=mix(188+40*row,109+93*row+15*(1-((col-2)/2)**2),aperture);
      const dest = i===14 ? [411+11*Math.sin(capacity*Math.PI),390-163*capacity] : cabin[i];
      const x=mix(x0,dest[0],move);
      const y=mix(y0,dest[1],move);
      const s=mix(mix(.54,1.32,aperture),.98,move);
      const turn=i===14 ? 90*capacity : 90*move;
      const symbol=symbols[i], glyph=symbol.firstElementChild;
      const target=i===14 ? [255,121,154] : [244,239,227];
      if(ink>0 && ink<1) glyph.setAttribute('fill','rgb('+target.map((c,j)=>Math.round(mix([38,21,19][j],c,ink))).join(',')+')');
      else glyph.setAttribute('fill',ink ? (i===14?'#ff799a':'#f4efe3'):'#261513');
      place(symbol,x,y,s,turn);
      if (i===14) {
        // The printed number survives the cut and travels with the fifteenth rider.
        const toSeat=ease(640,1520,time);
        const tx=mix(582,x+5*capacity,toSeat), ty=mix(244,y-3+3*capacity,toSeat);
        number.setAttribute('transform',paperTilt+' translate('+pt(tx)+' '+pt(ty)+') scale('+mix(1,.31*s,toSeat)+')');
        opacity(number,1-.76*Math.sin(toSeat*Math.PI));
      }
    }
  }
  function stop() {cancelAnimationFrame(raf);running=false;}
  function finish() {
    stop(); transfer=selected;render(end,transfer);
  }
  function animate(duration, draw) {
    stop();
    if(quiet()) {finish();return;}
    running=true;
    let origin;
    function update(now) {
      if(!running)return;
      origin ??= now;
      const time = Math.min(duration,now-origin);
      if(quiet() || document.hidden || panel?.hidden || time>=duration){finish();return;}
      draw(time);
      raf=requestAnimationFrame(update);
    }
    raf=requestAnimationFrame(update);
  }
  function setModel(i, instant = false) {
    const before=transfer;
    selected=i;
    buttons.forEach((button,j)=>{
      button.setAttribute('aria-pressed',String(i===j));
      results[j].hidden=i!==j;
    });
    if(instant || before===selected){finish();return;}
    animate(660,t=>{
      transfer=mix(before,selected,ease(0,660,t));render(end,transfer);
    });
  }
  function run() {
    if(panel?.hidden)return;
    render(0,selected);
    animate(end,t=>render(t,selected));
  }
  restoreChoice(value => setModel(value === '16' ? 1 : 0, true));
  buttons.forEach((button,i)=>button.addEventListener('click',()=>{
    setModel(i);
    syncModel(i === 1 ? '16' : '15');
  }));
  replay.addEventListener('click',run);
  function motion() {
    replay.hidden=quiet();
    if(quiet())finish();
  }
  document.addEventListener('rasmy:select',event=>{
    if(event.detail?.key==='king-long')run();
    else stop();
  });
  document.addEventListener('visibilitychange',()=>{if(document.hidden)finish()});
  new MutationObserver(motion).observe(root,{attributes:true,attributeFilter:['class']});
  reduced.addEventListener?.('change',motion);
  if(panel) new MutationObserver(()=>{
    if(panel.hidden)stop();
    else if(!running)run();
  }).observe(panel,{attributes:true,attributeFilter:['hidden']});
  motion();
  if(!panel?.hidden)run();
})();
