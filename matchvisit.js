(() => {
  'use strict';
  // Share only a demonstration state in this tab, independent of language.
  const prefix = location.pathname.replace(/(?:\/(?:ar|zh))?\/[^/]*$/, '');
  const key = 'rasmy.veltra.v2:' + prefix;
  for (const visit of document.querySelectorAll('.mv-visit')) {
    const desk = visit.dataset.mvMode === 'page';
    const action = visit.querySelector('.mv-action');
    const choices = visit.querySelector('.mv-options');
    const slots = [...choices.querySelectorAll('[data-mv-slot]')];
    const validSlots = slots.map(button => button.dataset.mvSlot);
    const time = visit.querySelector('[data-mv-time]');
    const link = visit.querySelector('.mv-copy a');
    const href = link.getAttribute('href');
    const reduced = () => document.documentElement.classList.contains('no-motion') ||
      matchMedia('(prefers-reduced-motion: reduce)').matches;

    function reveal() {
      if (desk || reduced() || visit.dataset.mvStep !== '0') return;
      visit.classList.remove('mv-run');
      void visit.offsetWidth;
      visit.classList.add('mv-run');
    }

    function show(index, slot = '', interactive = false) {
      visit.classList.remove('mv-run');
      visit.dataset.mvStep = String(index);
      time.textContent = slot;
      // Picking a time is transient. Either side can finish this demo.
      const state = slot || (index ? 'arrived' : '');
      let stored = false;
      try {
        if (state) sessionStorage.setItem(key, state);
        else sessionStorage.removeItem(key);
        stored = true;
      } catch { /* Continue with a self-contained link if tab storage is blocked. */ }
      if (desk) {
        visit.querySelector('[data-pending]').hidden = index !== 0;
        visit.querySelector('[data-arrived]').hidden = index === 0;
        visit.querySelector('[data-date]').hidden = index < 2;
        visit.querySelectorAll('[data-next]').forEach((row, i) => {
          row.hidden = i !== Math.max(0, index - 1);
        });
        visit.querySelector('.mv-desk-controls').hidden = false;
      } else {
        visit.querySelectorAll('.mv-info').forEach((item, i) => { item.hidden = i !== index; });
        const url = new URL(href, location.href);
        if (!stored && state) url.searchParams.set('visit', state);
        link.href = url.href;
      }
      choices.hidden = index !== 2;
      action.hidden = index === 2;
      action.textContent = index === 0 ? action.dataset.arrive :
        index === 1 ? action.dataset.follow : action.dataset.restart;
      if (interactive && index >= 2) {
        (index === 2 ? slots[0] : action).focus({preventScroll: true});
      }
    }

    function restore() {
      let state = '';
      try { state = sessionStorage.getItem(key); }
      catch { /* No tab storage. */ }
      const fromLink = desk && new URLSearchParams(location.search).get('visit');
      if (fromLink === 'arrived' || validSlots.includes(fromLink)) state = fromLink;
      if (validSlots.includes(state)) show(3, state);
      else show(state === 'arrived' ? 1 : 0);
    }
    restore();
    window.addEventListener('pageshow', event => { if (event.persisted) restore(); });
    action.addEventListener('click', () => {
      const i = Number(visit.dataset.mvStep);
      if (i === 3) { show(0); reveal(); }
      else if (i < 2) show(i + 1, '', true);
    });
    slots.forEach(el => el.addEventListener('click', () => show(3, el.dataset.mvSlot, true)));
    if (desk) continue;
    visit.addEventListener('animationend', ev => {
      if (ev.animationName === 'mv-lay') visit.classList.remove('mv-run');
    });
    visit.addEventListener('focusin', () => visit.classList.remove('mv-run'));
    document.addEventListener('rasmy:select', ev => {
      if (ev.detail?.key === 'products') reveal();
      else visit.classList.remove('mv-run');
    });
    if (visit.getClientRects().length) reveal();
  }
})();
