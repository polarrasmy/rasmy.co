(() => {
  'use strict';
  for (const lab of document.querySelectorAll('.uf-lab')) {
    const frame = lab.querySelector('.uf-plates');
    const control = lab.querySelector('input[type=range]');
    const strip = lab.querySelector('.uf-contact');
    const prints = Array.from(strip.querySelectorAll('button'));
    const names = prints.map(el => el.textContent.trim());
    function reveal(value, animate = false) {
      const progress = Math.min(200, Math.max(0, value));
      frame.toggleAttribute('data-animate', animate);
      frame.style.setProperty('--model', Math.max(0, 100 - progress) + '%');
      frame.style.setProperty('--film', Math.min(100, 200 - progress) + '%');
      const lo = Math.floor(progress / 100), hi = Math.ceil(progress / 100);
      prints.forEach((button, i) => button.setAttribute('aria-pressed', String(i === lo && i === hi)));
      control.setAttribute('aria-valuetext', lo === hi ? names[lo] :
        names[lo] + ' / ' + names[hi] + ' ' + (progress - lo * 100) + '%');
    }
    prints.forEach((button, i) => {
      button.addEventListener('click', () => {
        control.value = String(i * 100);
        reveal(control.valueAsNumber, true);
      });
    });
    control.addEventListener('input', () => reveal(control.valueAsNumber));
    reveal(control.valueAsNumber);
    control.hidden = false;
    strip.hidden = false;
    lab.dataset.ready = '';
  }
})();
