(() => {
  'use strict';
  for (const scope of document.querySelectorAll('.ru [data-switch]')) {
    const controls = scope.querySelector('.ru-choose');
    const buttons = Array.from(controls.querySelectorAll('button'));
    // Each list is visible in full when scripting is disabled.
    function select(n) {
      const previous = scope.dataset.active;
      if (previous === String(n)) return;
      scope.dataset.active = String(n);
      buttons.forEach((button, i) => button.setAttribute('aria-pressed', String(i === n)));
      for (const q of ['[data-panel]', '[data-plate]']) {
        scope.querySelectorAll(q).forEach((panel, i) => { panel.hidden = i !== n; });
      }
      if (previous === undefined || document.documentElement.classList.contains('no-motion') ||
          matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      const image = scope.querySelector('.ru-plans figure:not([hidden]) > div, .ru-screens figure:not([hidden]) img');
      if (!image?.animate) return;
      const rtl = document.documentElement.dir === 'rtl';
      const origin = rtl ? buttons.length-1-n : n;
      const small = scope.matches('.ru-calendar');
      const inset = small ? 'inset(46% '+ (90 - origin*40) +'% 46% '+ (origin*40) +'% round 6px)' :
        n === 1 ? 'inset(30% 0 round 16px)' : 'inset(0 35% round 16px)';
      image.animate([{clipPath:inset},{clipPath:'inset(0 0 0 0 round 0px)'}],
        {duration:560,easing:'cubic-bezier(.22,.74,.12,1)'});
    }
    buttons.forEach((button, i) => button.addEventListener('click', () => select(i)));
    // Show the appropriate capture on first load without overriding a user choice on rotation.
    select(scope.id === 'digital-work' && matchMedia('(max-width: 740px)').matches ? 1 : 0);
    controls.hidden = false;
  }
})();
