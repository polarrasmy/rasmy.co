(() => {
  'use strict';

  function init() {
    const dialog = document.querySelector('dialog#encore-player');
    if (!dialog) return;

    const find = name => dialog.querySelector('[data-ec-' + name + ']');
    const video = dialog.querySelector('video');
    const close = find('close'), wait = find('wait'), error = find('error');
    const end = find('end'), replay = find('replay'), explore = find('explore');
    const notify = type => document.dispatchEvent(new Event(type));
    let opener, held, overflow, sequence = 0, timeout;

    // Preserve the visitor's motion choice and any already-held project previews.
    function suspend() {
      const cut = document.querySelector('.playcut');
      if (cut && (cut.getAttribute('aria-pressed') === 'true' ||
          cut.querySelector('span')?.textContent === cut.dataset.wait)) cut.click();
      held = new Map();
      for (const clip of document.querySelectorAll('video.gr-loop')) {
        held.set(clip, clip.dataset.hold);
        clip.dataset.hold = 'true';
      }
      overflow = document.documentElement.style.overflow;
      document.documentElement.style.overflow = 'hidden';
      document.body.classList.add('g-screening');
      notify('rasmy:playing');
      notify('rasmy:loops');
    }

    function status(kind) {
      clearTimeout(timeout);
      wait.hidden = kind !== 'loading';
      error.hidden = kind !== 'error';
      end.hidden = kind !== 'ended';
      video.controls = end.hidden;
      if (!wait.hidden) {
        // A late response can still recover; never trap the visitor in a spinner.
        timeout = setTimeout(() => {
          if (dialog.open && !wait.hidden) status('error');
        }, 25000);
      }
    }

    function finish() {
      if (!opener || dialog.open) return;
      sequence++;
      video.pause();
      if (!video.hasAttribute('src')) delete video.dataset.active;
      status('');
      document.documentElement.style.overflow = overflow;
      document.body.classList.remove('g-screening');
      for (const [clip, hold] of held) {
        if (hold === undefined) delete clip.dataset.hold;
        else clip.dataset.hold = hold;
      }
      held.clear();
      notify('rasmy:sync');
      notify('rasmy:loops');
      const restore = opener;
      opener = null;
      if (restore.isConnected) restore.focus({preventScroll: true});
    }

    function dismiss() {
      if (dialog.open) dialog.close();
      finish();
    }

    async function start() {
      const attempt = ++sequence;
      const current = () => dialog.open && sequence === attempt;
      status('loading');
      video.muted = true;
      try {
        const file = video.dataset.file;
        if (video.error) {
          video.removeAttribute('src');
          delete video.dataset.active;
          video.load();
        }
        if (window.rasmyMedia) await window.rasmyMedia(video, file);
        else if (!video.hasAttribute('src')) video.src = file;
        if (!current()) return;
        if (document.hidden) { status(''); return; }
        video.currentTime = 0;
        await video.play();
      } catch (failure) {
        if (!current()) return;
        // When a browser requires another gesture, leave its play button available.
        const manual = !video.error && ['NotAllowedError','AbortError'].includes(failure.name);
        status(manual ? '' : 'error');
        if (manual) video.focus({preventScroll: true});
      }
    }

    for (const button of document.querySelectorAll('button[data-ec-open]')) {
      button.setAttribute('aria-haspopup', 'dialog');
      button.setAttribute('aria-controls', dialog.id);
      button.addEventListener('click', () => {
        if (dialog.open) return;
        dialog.showModal();
        opener = button;
        suspend();
        close.focus({preventScroll: true});
        start();
      });
    }
    close.addEventListener('click', dismiss);
    dialog.addEventListener('cancel', event => { event.preventDefault(); dismiss(); });
    dialog.addEventListener('close', finish);
    dialog.addEventListener('click', event => {
      if (event.target !== dialog) return;
      const r = dialog.getBoundingClientRect();
      if (event.clientX < r.left || event.clientX > r.right ||
          event.clientY < r.top || event.clientY > r.bottom) dismiss();
    });
    replay.addEventListener('click', () => {
      close.focus({preventScroll: true});
      start();
    });
    explore.addEventListener('click', () => {
      dismiss();
      document.dispatchEvent(new CustomEvent('encore:explore'));
    });
    video.addEventListener('playing', () => {
      if (!dialog.open || document.hidden) video.pause();
      else status('');
    });
    video.addEventListener('waiting', () => {
      if (dialog.open && !video.paused && wait.hidden) status('loading');
    });
    video.addEventListener('pause', () => {
      if (dialog.open && !wait.hidden && video.paused) status('');
    });
    video.addEventListener('error', () => {
      if (dialog.open && video.error) status('error');
    });
    video.addEventListener('ended', () => {
      if (!dialog.open || !video.ended) return;
      status('ended');
      replay.focus({preventScroll: true});
    });
    document.addEventListener('visibilitychange', () => {
      if (document.hidden && dialog.open) video.pause();
    });
    window.addEventListener('pagehide', dismiss);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init, {once: true});
  else init();
})();
