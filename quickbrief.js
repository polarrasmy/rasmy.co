(() => {
  'use strict';
  const form = document.querySelector('form.g-plan');
  const box = form?.querySelector('.qb');
  if (!box) return;
  const needs = [...form.querySelectorAll('input[type=checkbox][name=needs]')];
  const picks = [...box.querySelectorAll('button[data-qb]')];
  const works = box.querySelector('.qb-works');
  const examples = [...works.querySelectorAll('[data-qb-need]')];
  const selection = () => needs.filter(el => el.checked).map(el => el.value);
  function reflect() {
    const chosen = selection();
    for (const pick of picks) {
      pick.setAttribute('aria-pressed',String(chosen.join(',') === pick.dataset.qb));
    }
    for (const work of examples) work.hidden = !chosen.includes(work.dataset.qbNeed);
    works.hidden = chosen.length === 0;
  }
  // Keep the selected services if someone opens an example and then returns.
  function remember() {
    const url = new URL(location.href);
    const values = selection().join(',');
    if (values) url.searchParams.set('needs',values);
    else url.searchParams.delete('needs');
    history.replaceState(history.state, '', url);
  }
  for (const pick of picks) {
    pick.addEventListener('click', () => {
      const selected = pick.getAttribute('aria-pressed') === 'true';
      const values = selected ? [] : pick.dataset.qb.split(',');
      const changed = needs.filter(el => el.checked !== values.includes(el.value));
      if (!changed.length) return;
      for (const el of changed) el.checked = values.includes(el.value);
      // The existing form owns the quote count, locale links and submission.
      changed[0].dispatchEvent(new Event('change', {bubbles:true}));
    });
  }
  form.addEventListener('change', e => {
    if (needs.includes(e.target)) {
      reflect();
      remember();
    }
  });
  function init() {
    reflect();
    box.hidden = false;
  }
  if (document.readyState === 'loading' || document.readyState === 'interactive') {
    document.addEventListener('DOMContentLoaded',init,{once:true});
  } else init();
  window.addEventListener('pageshow',init);
})();
