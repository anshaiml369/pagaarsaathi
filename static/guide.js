// Shows the first-visit guide (templates/guide.html). Once per browser session; ?guide=1 plays it again.
// If this file never runs, the overlay keeps its `hidden` attribute and the app is simply there.
(function () {
  const el = document.getElementById('guide');
  if (!el) return;
  const KEY = 'guide_seen';
  const forced = new URLSearchParams(location.search).get('guide') === '1';
  let seen = false;
  try { seen = sessionStorage.getItem(KEY) === '1'; } catch { /* storage blocked: show it */ }
  if (seen && !forced) { el.remove(); return; }

  const still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const timers = [];
  let closed = false;
  function close() {
    if (closed) return;
    closed = true;
    timers.forEach(clearTimeout);
    try { sessionStorage.setItem(KEY, '1'); } catch { /* storage blocked */ }
    el.classList.add('guide-out');
    setTimeout(() => { el.remove(); document.body.classList.remove('guide-open'); }, still ? 0 : 450);
    const bolo = document.getElementById('bolo');
    if (bolo) bolo.focus({ preventScroll: true });
  }
  document.getElementById('guide-skip').onclick = close;
  document.getElementById('guide-start').onclick = close;
  el.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });

  if (still) el.classList.add('guide-still');
  document.body.classList.add('guide-open');
  el.hidden = false;
  document.getElementById('guide-skip').focus({ preventScroll: true });

  if (still) {
    timers.push(setTimeout(close, 2000));                    // one still frame, then the app
  } else {
    // the film ends at 12 s: Start shows over the last frame (QR still scannable) for 3 s, then the app
    timers.push(setTimeout(() => { el.classList.add('guide-end'); try { sessionStorage.setItem(KEY, '1'); } catch { /* */ } }, 12000));
    timers.push(setTimeout(close, 15000));
  }
})();
