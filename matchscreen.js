/* The moving image belongs to one video for the full sequence. */
(() => {
  'use strict';
  const root = document.querySelector('.mx-scene');
  if (!root) return;
  const doc = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const reduced = () => reduce.matches || doc.classList.contains('no-motion');
  const panel = root.closest('[role=tabpanel]');
  const visible = () => !document.hidden && (!panel || !panel.hidden);
  const art = root.querySelector('.mx-art');
  const video = art.querySelector('video');
  const chips = Array.from(root.querySelectorAll('[data-mx-step]'));
  const shells = [art.querySelector('.mx-web'), art.querySelector('.mx-phone')];
  const save = root.querySelector('.mx-save');
  const timers = new Set();
  let canPlay = null;
  let pending = false, inFrame = false, active = false;
  let starred = false;
  const key = 'rasmy.siwanote.v1';
  function star(yes) {
    starred = yes;
    save.setAttribute('aria-pressed', String(yes));
    save.querySelector('span').textContent = yes ? save.dataset.on : save.dataset.off;
  }
  try { star(localStorage.getItem(key) === '1'); } catch { star(false); }
  save.addEventListener('click', () => {
    star(!starred);
    try {
      if (starred) localStorage.setItem(key, '1');
      else localStorage.removeItem(key);
    } catch { /* The demo still works for this viewing. */ }
  });

  function setView(step) {
    root.dataset.view = step;
    chips.forEach((chip, i) => chip.setAttribute('aria-pressed', String(i === step)));
    shells.forEach((el, i) => {
      const off = step !== i + 1;
      el.toggleAttribute('inert', off);
      el.setAttribute('aria-hidden', String(off));
      el.querySelectorAll('a,button').forEach(btn => btn.tabIndex = off ? -1 : 0);
    });
  }
  function stop() {
    if (canPlay) video.removeEventListener('playing', canPlay);
    canPlay = null;
    timers.forEach(id => clearTimeout(id));
    timers.clear();
    pending = false;
  }
  function after(ms, fn) {
    const id = setTimeout(() => {
      timers.delete(id);
      if (active && visible() && !reduced()) fn();
    }, ms);
    timers.add(id);
  }
  function run() {
    if (!pending || !inFrame || !visible() || reduced()) return;
    pending = false;
    // Match the cuts on the Siwa loop to the changes of format.
    function roll() {
      if (!active || !visible() || reduced()) return;
      if (video.readyState >= 1 && !video.seeking && video.currentTime > .2) video.currentTime = 0;
      after(1540, () => setView(1));
      after(4530, () => setView(2));
    }
    if (video.readyState >= 2 && !video.paused) roll();
    else {
      canPlay = () => {
        clearTimeout(timeout);
        timers.delete(timeout);
        video.removeEventListener('playing', canPlay);
        canPlay = null;
        roll();
      };
      const timeout = setTimeout(canPlay, 1000);
      timers.add(timeout);
      video.addEventListener('playing', canPlay);
    }
  }
  function play(manual = false) {
    stop();
    if (reduced()) {
      setView(manual ? 0 : 2);
      return;
    }
    setView(0);
    pending = true;
    run();
  }
  function pick(isActive) {
    if (isActive === active) return;
    active = isActive;
    if (active) play();
    else { stop(); setView(0); }
  }
  chips.forEach((el, i) => el.addEventListener('click', () => { stop(); setView(i); }));
  root.querySelector('.mx-replay').addEventListener('click', () => play(true));
  // Never change the selected frame while a viewer is operating it.
  art.addEventListener('focusin', stop);
  art.addEventListener('pointerdown', stop);
  document.addEventListener('rasmy:select', e => pick(e.detail?.key === 'digital'));
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) stop();
    else run();
  });
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(([entry]) => {
      inFrame = entry.isIntersecting && entry.intersectionRatio >= .18;
      if (inFrame) run();
      else if (active && timers.size) { stop(); pending = true; setView(0); }
    }, {threshold:[0,.18]});
    observer.observe(art);
  } else inFrame = true;
  // Deep links and browser history can restore an already-visible panel.
  if (panel) new MutationObserver(() => pick(!panel.hidden)).observe(panel,{attributes:true, attributeFilter:['hidden']});
  const adapt = () => { if (reduced()) stop(); };
  new MutationObserver(adapt).observe(doc, {attributes: true, attributeFilter:['class']});
  reduce.addEventListener?.('change', adapt);
  pick(!!panel && !panel.hidden);
})();

