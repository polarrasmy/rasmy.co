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
      image.animate([{opacity:.5,transform:'scale(.985)'},{opacity:1,transform:'none'}],
        {duration:460,easing:'cubic-bezier(.22,.74,.12,1)'});
    }
    buttons.forEach((button, i) => button.addEventListener('click', () => select(i)));
    // Show the appropriate capture on first load without overriding a user choice on rotation.
    select(scope.id === 'digital-work' && matchMedia('(max-width: 740px)').matches ? 1 : 0);
    controls.hidden = false;
  }

  const viewer = document.querySelector('.ru-view');
  if (viewer?.showModal) {
    const inner = viewer.querySelector('.ru-view-inner');
    for (const link of document.querySelectorAll('.ru-enlarge')) {
      link.setAttribute('aria-haspopup', 'dialog');
      link.addEventListener('click', event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || event.button) return;
        event.preventDefault();
        const image = link.querySelector('img').cloneNode();
        inner.replaceChildren(image);
        viewer.showModal();
        inner.scrollLeft = 0;
        inner.scrollTop = 0;
      });
    }
    viewer.addEventListener('click', event => {
      if (event.target === viewer || event.target === inner) viewer.close();
    });
    viewer.addEventListener('close', () => inner.replaceChildren());
  }

  // Only sample identifiers live in this demo. Nothing is submitted or stored.
  const sheet = document.querySelector('.ru-check');
  if (sheet) {
    const learners = [...sheet.querySelectorAll('.ru-learners button')];
    const [label, ids, done] = sheet.querySelector('.ru-summary').children;
    learners.forEach(button => button.addEventListener('click', () => {
      button.setAttribute('aria-pressed', String(button.getAttribute('aria-pressed') !== 'true'));
      const missing = learners.filter(row => row.getAttribute('aria-pressed') === 'false');
      ids.textContent = missing.map(row => row.querySelector('bdi').textContent).join(' · ');
      label.hidden = ids.hidden = !missing.length;
      done.hidden = !!missing.length;
    }));
    sheet.hidden = false;
  }
})();
