// The first-visit guide (templates/guide.html). It never plays before a language is chosen: app.js calls
// PSGuide.play(lang, done) from the chooser, and done() reveals the app. Once per browser session; ?guide=1
// plays it again (and also in ?mode=scripted / ?mode=text, where it is otherwise skipped). If this file never
// runs, the overlay keeps its `hidden` attribute and app.js starts the app at once.
(function () {
  const el = document.getElementById('guide');
  if (!el) return;
  const KEY = 'guide_seen';
  const params = new URLSearchParams(location.search);
  const forced = params.get('guide') === '1';
  const demoMode = ['scripted', 'text'].includes(params.get('mode'));
  const WORDS = JSON.parse(document.getElementById('guide-words').textContent);

  function seen() { try { return sessionStorage.getItem(KEY) === '1'; } catch { return false; } }
  function markSeen() { try { sessionStorage.setItem(KEY, '1'); } catch { /* storage blocked */ } }

  // the words of the chosen language; the five beta languages get Hindi
  function fill(lang) {
    const code = lang === 'en-mix' ? 'en' : lang;
    const w = WORDS[code] || WORDS.hi;
    el.lang = WORDS[code] ? code : 'hi';
    el.setAttribute('aria-label', w.label);
    el.querySelectorAll('[data-w]').forEach((n) => { n.textContent = w[n.dataset.w]; });
    const said = document.getElementById('guide-said');
    said.textContent = '';
    const chars = Array.from(w.said);
    const step = 2.0 / Math.max(chars.length, 1);            // typed out over 3.0–5.0 s
    chars.forEach((ch, i) => {
      const t = document.createElementNS('http://www.w3.org/2000/svg', 'tspan');
      t.setAttribute('class', 'g-ch');
      t.style.setProperty('--d', (3 + i * step).toFixed(3) + 's');
      t.textContent = ch;
      said.appendChild(t);
    });
    document.getElementById('guide-board').textContent = chars.slice(0, 16).join('') + '…';
  }

  function play(lang, done) {
    const still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    const timers = [];
    let closed = false;
    function close() {
      if (closed) return;
      closed = true;
      timers.forEach(clearTimeout);
      markSeen();
      el.classList.add('guide-out');
      setTimeout(() => { el.remove(); document.body.classList.remove('guide-open'); }, still ? 0 : 450);
      done();
    }
    fill(lang);
    document.getElementById('guide-skip').onclick = close;
    document.getElementById('guide-start').onclick = close;
    el.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
    if (still) el.classList.add('guide-still');
    document.body.classList.add('guide-open');
    el.hidden = false;                                          // the CSS animations start now
    document.getElementById('guide-skip').focus({ preventScroll: true });
    if (still) {
      timers.push(setTimeout(close, 2000));                    // one still frame, then the app
    } else {
      // the film ends at 12 s: Start shows over the last frame (QR still scannable) for 3 s, then the app
      timers.push(setTimeout(() => { el.classList.add('guide-end'); markSeen(); }, 12000));
      timers.push(setTimeout(close, 15000));
    }
  }

  window.PSGuide = {
    shouldPlay: () => forced || (!seen() && !demoMode),
    play,
  };
})();
