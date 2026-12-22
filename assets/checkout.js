/**
 * Wire every [data-product] buy control to checkout-config.js.
 * Production host (bestmanbackup.com / www) → live Payment Links.
 * Preview / localhost / other hosts → test Payment Links.
 * US region uses USD links when they are filled in; otherwise the existing
 * GBP links stay in place so checkout and fulfillment keep working.
 * Empty URL → product section on /kits/. Never leaves a dead href.
 */
(() => {
  const config = window.BMB_CHECKOUT;
  if (!config || !config.products) return;
  const aliases = window.BMB_CHECKOUT_ALIASES || {};

  function region() {
    return window.BMB_REGION && window.BMB_REGION.get ? window.BMB_REGION.get() : 'us';
  }

  function isUK() {
    return region() === 'uk';
  }

  function isProductionHost(hostname) {
    const host = String(hostname || '').toLowerCase();
    return host === 'bestmanbackup.com' || host === 'www.bestmanbackup.com';
  }

  function usdUrl(product, live) {
    const url = live ? product.checkoutUrlLiveUSD : product.checkoutUrlTestUSD;
    return typeof url === 'string' ? url.trim() : '';
  }

  function gbpUrl(product, live) {
    const url = live ? product.checkoutUrlLive : product.checkoutUrlTest;
    return typeof url === 'string' ? url.trim() : '';
  }

  function checkoutUrlFor(product) {
    const live = isProductionHost(location.hostname);
    if (!isUK()) {
      const usd = usdUrl(product, live);
      if (usd) return usd;
    }
    return gbpUrl(product, live);
  }

  function priceFor(product) {
    if (!product) return '';
    return isUK() ? product.priceGBP || product.price : product.priceUSD || product.price;
  }

  function resolve(key) {
    const id = aliases[key] || key;
    return config.products[id] || null;
  }

  function isHttpCheckout(url) {
    return typeof url === 'string' && /^https:\/\//i.test(url);
  }

  const PAGE_NAME = {
    speech: 'The Speech Kit',
    duties: 'The Duties Kit',
    playbook: 'The Bachelor Party Playbook',
    bundle: 'The Best Man Set',
  };

  function visibleLabel(el, product) {
    const shown = (el.textContent || '').replace(/\s+/g, ' ').trim();
    return shown || PAGE_NAME[product.id] || '';
  }

  function applyLink(el, product) {
    const url = checkoutUrlFor(product);
    const live = isHttpCheckout(url);
    const href = live ? url : product.kitsPath;
    el.setAttribute('href', href);
    el.removeAttribute('target');
    el.removeAttribute('rel');
    const label = visibleLabel(el, product);
    if (label) el.setAttribute('aria-label', label);
    if (el.dataset.goatcounterClick) {
      el.dataset.goatcounterClick = el.dataset.goatcounterClick
        .replace(/^etsy-/, live ? 'checkout-' : 'kits-')
        .replace(/^kits-/, live ? 'checkout-' : 'kits-');
    }

    if (live) {
      document.querySelectorAll(`[data-checkout-pending="${product.id}"]`).forEach((node) => {
        node.hidden = true;
      });
    }
  }

  function wireButtons() {
    document.querySelectorAll('[data-product]').forEach((el) => {
      const product = resolve(el.dataset.product);
      if (!product) return;
      if (el.tagName === 'A') {
        applyLink(el, product);
        return;
      }
      if (el.tagName === 'BUTTON') {
        const link = document.createElement('a');
        link.className = el.className;
        link.textContent = el.dataset.label || product.buttonLabel;
        link.dataset.product = product.id;
        if (el.dataset.placement) link.dataset.placement = el.dataset.placement;
        if (el.dataset.label) link.dataset.label = el.dataset.label;
        applyLink(link, product);
        el.replaceWith(link);
      }
    });
  }

  function amountOf(label) {
    const amount = Number(String(label || '').replace(/[^0-9.]/g, ''));
    return Number.isFinite(amount) ? amount : null;
  }

  function applyPrices() {
    document.querySelectorAll('[data-price]').forEach((node) => {
      const product = resolve(node.getAttribute('data-price'));
      const price = priceFor(product);
      if (price) node.textContent = price;
    });

    document.querySelectorAll('[data-price-in]').forEach((node) => {
      const product = resolve(node.getAttribute('data-price-in'));
      const price = priceFor(product);
      if (!price) return;
      const template = node.getAttribute(isUK() ? 'data-template-uk' : 'data-template-us')
        || node.getAttribute('data-template')
        || '';
      if (template) node.textContent = template.replace('{price}', price);
    });

    document.querySelectorAll('[data-save]').forEach((node) => {
      const parts = ['speech', 'duties', 'playbook'].map((id) => amountOf(priceFor(resolve(id))));
      const set = amountOf(priceFor(resolve('bundle')));
      if (parts.some((amount) => amount == null) || set == null) return;
      const worth = parts.reduce((sum, amount) => sum + amount, 0);
      const save = Math.round((worth - set) * 100) / 100;
      const symbol = isUK() ? '£' : '$';
      node.textContent = `${symbol}${save.toFixed(2)}`;
    });

    document.querySelectorAll('[data-worth]').forEach((node) => {
      const parts = ['speech', 'duties', 'playbook'].map((id) => amountOf(priceFor(resolve(id))));
      if (parts.some((amount) => amount == null)) return;
      const worth = parts.reduce((sum, amount) => sum + amount, 0);
      const symbol = isUK() ? '£' : '$';
      node.textContent = `${symbol}${worth.toFixed(2)}`;
    });
  }

  function applyAll() {
    wireButtons();
    applyPrices();
    const allLive = Object.values(config.products).every((p) => isHttpCheckout(checkoutUrlFor(p)));
    if (allLive) {
      document.querySelectorAll('[data-checkout-pending="all"]').forEach((node) => {
        node.hidden = true;
      });
    }
  }

  applyAll();
  window.addEventListener('bmb:region', applyAll);
})();
