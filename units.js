(() => {
  'use strict';
  for (const scope of document.querySelectorAll('.ru [data-switch]')) {
    const controls = scope.querySelector('.ru-choose');
    const buttons = Array.from(controls.querySelectorAll('button'));
    // Each list is visible in full when scripting is disabled.
    function select(n) {
      scope.dataset.active = String(n);
      buttons.forEach((button, i) => button.setAttribute('aria-pressed', String(i === n)));
      for (const q of ['[data-panel]', '[data-plate]']) {
        scope.querySelectorAll(q).forEach((panel, i) => { panel.hidden = i !== n; });
      }
    }
    buttons.forEach((button, i) => button.addEventListener('click', () => select(i)));
    select(0);
    controls.hidden = false;
  }
  const splice = document.querySelector('.ru-splice');
  if (!splice) return;
  const video = splice.querySelector('video'), button = splice.querySelector('button');
  const [start, pause] = button.querySelectorAll('span');
  function reflect(playing) {
    button.setAttribute('aria-pressed', String(playing));
    start.hidden = playing;
    pause.hidden = !playing;
  }
  video.addEventListener('playing', () => reflect(true));
  video.addEventListener('pause', () => reflect(false));
  video.addEventListener('error', () => { button.hidden = true; });
  button.addEventListener('click', async () => {
    if (!video.paused) { video.pause(); return; }
    if (!video.hasAttribute('src')) {
      button.disabled = true;
      try { await window.rasmyMedia(video,video.dataset.file); }
      catch { video.src = video.dataset.file; }
      finally { button.disabled = false; }
    }
    video.play().catch(() => reflect(false));
  });
  document.addEventListener('visibilitychange', () => { if (document.hidden) video.pause(); });
  button.hidden = false;
})();
