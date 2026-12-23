(() => {
  'use strict';
  for (const visit of document.querySelectorAll('.mv-visit')) {
    const action = visit.querySelector('.mv-action');
    const choices = visit.querySelector('.mv-options');
    const notes = [...visit.querySelectorAll('.mv-info')];
    const time = visit.querySelector('[data-mv-time]');
    const reduced = () => document.documentElement.classList.contains('no-motion') ||
      matchMedia('(prefers-reduced-motion: reduce)').matches;

    function reveal() {
      if (reduced() || visit.dataset.mvStep !== '0') return;
      visit.classList.remove('mv-run');
      void visit.offsetWidth;
      visit.classList.add('mv-run');
    }

    function show(index, slot = '') {
      visit.classList.remove('mv-run');
      visit.dataset.mvStep = String(index);
      time.textContent = slot;
      notes.forEach((item, i) => { item.hidden = i !== index; });
      choices.hidden = index !== 2;
      action.hidden = index === 2;
      if (index === 2) {
        choices.querySelector('button').focus({preventScroll: true});
      } else {
        action.textContent = index === 0 ? action.dataset.arrive :
          index === 1 ? action.dataset.follow : action.dataset.restart;
        if (index === 3) action.focus({preventScroll: true});
      }
    }

    action.addEventListener('click', () => {
      const i = Number(visit.dataset.mvStep);
      if (i === 3) { show(0); reveal(); }
      else if (i < 2) show(i + 1);
    });
    visit.querySelectorAll('[data-mv-slot]').forEach(el => {
      el.addEventListener('click', () => show(3, el.dataset.mvSlot));
    });
    visit.addEventListener('animationend', ev => {
      if (ev.animationName === 'mv-lay') visit.classList.remove('mv-run');
    });
    visit.addEventListener('focusin', () => visit.classList.remove('mv-run'));
    if (visit.dataset.mvMode === 'home') {
      document.addEventListener('rasmy:select', ev => {
        if (ev.detail?.key === 'products') reveal();
        else visit.classList.remove('mv-run');
      });
      if (visit.getClientRects().length) reveal();
    } else if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver(([e]) => {
        if (e.isIntersecting) { reveal(); io.disconnect(); }
      }, {threshold: .3});
      io.observe(visit);
    }
  }
})();
