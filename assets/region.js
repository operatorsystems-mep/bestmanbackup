/**
 * US-first region switch. Default is US. A manual choice is stored in
 * localStorage as bmb_region = us|uk. UK wording, GBP prices and A4 paper
 * apply only after the visitor picks UK.
 */
(() => {
  const KEY = 'bmb_region';

  function readStored() {
    try {
      const value = String(localStorage.getItem(KEY) || '').toLowerCase();
      return value === 'uk' || value === 'us' ? value : '';
    } catch {
      return '';
    }
  }

  function writeStored(region) {
    try {
      localStorage.setItem(KEY, region);
    } catch {
      /* private mode */
    }
  }

  function current() {
    return readStored() || 'us';
  }

  function applyDocument(region) {
    const html = document.documentElement;
    html.lang = region === 'uk' ? 'en-GB' : 'en-US';
    html.dataset.region = region;
    document.querySelectorAll('[data-region-toggle] [data-region]').forEach((btn) => {
      const on = btn.getAttribute('data-region') === region;
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    document.querySelectorAll('[data-copy-us]').forEach((node) => {
      const us = node.getAttribute('data-copy-us');
      const uk = node.getAttribute('data-copy-uk');
      if (region === 'uk' && uk != null) node.textContent = uk;
      else if (us != null) node.textContent = us;
    });
    document.querySelectorAll('[data-html-us]').forEach((node) => {
      const us = node.getAttribute('data-html-us');
      const uk = node.getAttribute('data-html-uk');
      if (region === 'uk' && uk != null) node.innerHTML = uk;
      else if (us != null) node.innerHTML = us;
    });
    document.querySelectorAll('[data-show-region]').forEach((node) => {
      node.hidden = node.getAttribute('data-show-region') !== region;
    });
  }

  function setRegion(region) {
    const next = region === 'uk' ? 'uk' : 'us';
    writeStored(next);
    applyDocument(next);
    window.dispatchEvent(new CustomEvent('bmb:region', { detail: { region: next } }));
  }

  function ensureToggle() {
    if (document.querySelector('[data-region-toggle]')) return;
    const nav = document.querySelector('header.site nav');
    if (!nav) return;
    const wrap = document.createElement('div');
    wrap.className = 'region-toggle';
    wrap.setAttribute('data-region-toggle', '');
    wrap.setAttribute('role', 'group');
    wrap.setAttribute('aria-label', 'Edition');
    wrap.innerHTML =
      '<button type="button" data-region="us">US</button><button type="button" data-region="uk">UK</button>';
    const cta = nav.querySelector('.navbtn');
    if (cta) nav.insertBefore(wrap, cta);
    else nav.appendChild(wrap);
  }

  function bindToggle() {
    document.querySelectorAll('[data-region-toggle]').forEach((wrap) => {
      wrap.addEventListener('click', (event) => {
        const btn = event.target.closest('[data-region]');
        if (!btn) return;
        setRegion(btn.getAttribute('data-region'));
      });
    });
  }

  window.BMB_REGION = {
    key: KEY,
    get: current,
    set: setRegion,
    isUK: () => current() === 'uk',
    isUS: () => current() !== 'uk',
  };

  ensureToggle();
  bindToggle();
  applyDocument(current());
})();
