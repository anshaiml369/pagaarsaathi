// First-visit card: four drawn frames (tap, speak, the sum, sealed), played once, then "Start".
// Pure inline SVG + CSS keyframes; no network. Shown once per browser session (sessionStorage).
(function () {
  const KEY = 'ps_onboarded';
  try { if (sessionStorage.getItem(KEY) === '1') return; } catch { /* storage blocked: show it */ }

  const TEXT = {
    hi: { caps: ['बोलो दबाइए', 'अपनी भाषा में बोलिए', 'हिसाब अपने आप', 'रिकॉर्ड पक्का'], start: 'शुरू करें', skip: 'छोड़ें' },
    en: { caps: ['Tap to speak', 'Speak in your language', 'The sum is worked out for you', 'The record is sealed'], start: 'Start', skip: 'Skip' },
    mr: { caps: ['बोला दाबा', 'तुमच्या भाषेत बोला', 'हिशोब आपोआप', 'रेकॉर्ड पक्का'], start: 'सुरू करा', skip: 'वगळा' },
    gu: { caps: ['બોલો દબાવો', 'તમારી ભાષામાં બોલો', 'હિસાબ આપોઆપ', 'રેકોર્ડ પાક્કો'], start: 'શરૂ કરો', skip: 'છોડો' },
  };
  // The session language: ?lang= if given, else the browser's; the five beta languages (and anything else) get Hindi.
  const q = new URLSearchParams(location.search).get('lang') || '';
  const nav = (navigator.language || '').toLowerCase();
  const pick = (c) => (c.startsWith('en') ? 'en' : c.startsWith('mr') ? 'mr' : c.startsWith('gu') ? 'gu' : c.startsWith('hi') ? 'hi' : null);
  const L = TEXT[pick(q.toLowerCase()) || pick(nav) || 'hi'];

  const S = 'fill="none" stroke="#1a1a1a" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"';
  const BTN = '<circle cx="60" cy="52" r="26" fill="#f0d7ff" stroke="#1a1a1a" stroke-width="3"/>' +
    '<rect x="54" y="38" width="12" height="20" rx="6" fill="#034f46"/><path d="M48 52a12 12 0 0 0 24 0M60 64v6" ' + S + '/>';
  const FRAMES = [
    // 1: a hand taps the round button
    '<svg viewBox="0 0 120 120" aria-hidden="true">' + BTN +
      '<g class="onb-hand"><path d="M70 112V82a6 6 0 0 1 12 0v14l14 3a7 7 0 0 1 5 8l-2 7" ' + S + ' fill="#ffffeb"/>' +
      '<path d="M82 92v-6M90 94v-4" ' + S + '/></g></svg>',
    // 2: three sound bars pulse from the button
    '<svg viewBox="0 0 120 120" aria-hidden="true">' + BTN +
      '<g fill="#ffa946" stroke="#1a1a1a" stroke-width="2"><rect class="onb-bar b1" x="94" y="42" width="6" height="20" rx="3"/>' +
      '<rect class="onb-bar b2" x="104" y="36" width="6" height="32" rx="3"/><rect class="onb-bar b3" x="14" y="40" width="6" height="24" rx="3"/></g></svg>',
    // 3: a rupee amount appears
    '<svg viewBox="0 0 120 120" aria-hidden="true"><rect x="8" y="34" width="104" height="48" rx="10" fill="rgba(3,79,70,0.15)" stroke="#034f46" stroke-width="3"/>' +
      '<text class="onb-sum" x="60" y="68" text-anchor="middle" font-family="Georgia, serif" font-size="26" font-weight="700" fill="#1a1a1a">₹5,498</text></svg>',
    // 4: a green check
    '<svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="58" r="36" fill="#e3f4e8" stroke="#1f8a4c" stroke-width="4"/>' +
      '<path class="onb-check" d="M42 59l12 12 24-26" fill="none" stroke="#1f8a4c" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>',
  ];

  const wrap = document.createElement('div');
  wrap.className = 'onb';
  wrap.setAttribute('role', 'dialog');
  wrap.setAttribute('aria-modal', 'true');
  wrap.setAttribute('aria-label', L.caps[0]);
  wrap.innerHTML =
    '<div class="onb-card">' +
      '<button type="button" class="onb-skip">' + L.skip + '</button>' +
      '<div class="onb-stage">' +
        FRAMES.map((svg, i) => '<figure class="onb-frame f' + (i + 1) + '">' + svg + '<figcaption>' + L.caps[i] + '</figcaption></figure>').join('') +
      '</div>' +
      '<button type="button" class="btn btn-primary onb-start">' + L.start + '</button>' +
    '</div>';

  function close() {
    try { sessionStorage.setItem(KEY, '1'); } catch { /* storage blocked */ }
    wrap.remove();
    document.body.classList.remove('onb-open');
    const bolo = document.getElementById('bolo');
    if (bolo) bolo.focus({ preventScroll: true });
  }
  wrap.querySelector('.onb-start').onclick = close;
  wrap.querySelector('.onb-skip').onclick = close;
  wrap.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });

  document.body.classList.add('onb-open');
  document.body.appendChild(wrap);
  wrap.querySelector('.onb-start').focus({ preventScroll: true });
})();
