import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { describe, it } from 'node:test';
import { KITS } from '../../lib/kits.mjs';
import { FREE_CARDS, validateSignup } from '../../lib/free-cards.mjs';

const ROOT = process.cwd();
const read = (rel) => fs.readFileSync(path.join(ROOT, rel), 'utf8');
const exists = (rel) => fs.existsSync(path.join(ROOT, rel));
function htmlFiles(dir = ROOT, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (['node_modules', '.git', 'tests', 'social', 'seo', 'private', 'freebies'].includes(e.name)) continue;
    const p = path.join(dir, e.name);
    if (e.isDirectory()) htmlFiles(p, out);
    else if (e.name.endsWith('.html')) out.push(path.relative(ROOT, p));
  }
  return out;
}
const PAGES = { home: 'index.html', kits: 'kits/index.html', speech: 'kits/speech/index.html', duties: 'kits/duties/index.html', playbook: 'kits/playbook/index.html', bundle: 'kits/bundle/index.html', free: 'free/index.html', gift: 'gift/index.html' };
const PRICE = { speech: '14.99', duties: '9.99', playbook: '9.99', bundle: '19.99' };

describe('version 1.0 site', () => {
  it('keeps the four prices in fulfilment and on the pages', () => {
    for (const [id, p] of Object.entries(PRICE)) assert.equal(KITS[id].priceValue, Number(p), id);
    for (const id of Object.keys(PRICE)) {
      const page = read(PAGES[id]);
      assert.ok(page.includes(`$${PRICE[id]}`), `${id} shows its USD price`);
      assert.ok(page.includes(`data-product="${id}"`), `${id} has a buy button`);
      assert.ok(page.includes('"priceCurrency": "USD"') && page.includes(`"price": "${PRICE[id]}"`), `${id} has Product data`);
      assert.ok(page.includes('/assets/checkout.js'), `${id} loads checkout`);
      assert.ok(page.includes('class="buybar"'), `${id} has the mobile buy bar`);
    }
  });

  it('never shows old prices or old product names', () => {
    for (const f of [...Object.values(PAGES), 'assets/checkout-config.js']) {
      const s = read(f);
      for (const bad of ['£6.98', '£5.99', '£11.99', 'Best Man Bundle', 'Stag & Bachelor Party Kit', 'He’s got your back. We’ve got yours.']) {
        assert.equal(s.includes(bad), false, `${f} contains ${bad}`);
      }
    }
  });

  it('puts the shared header, footer and v1.css on every public page', () => {
    for (const f of htmlFiles()) {
      const s = read(f);
      if (!s.includes('<body')) continue;
      assert.ok(s.includes('<header class="site">'), `${f} header`);
      assert.ok(s.includes('<footer class="site">'), `${f} footer`);
      assert.ok(s.includes('/v1.css'), `${f} v1.css`);
      assert.ok(s.includes('lang="en-US"'), `${f} lang`);
      assert.ok(s.includes('/assets/region.js'), `${f} region script`);
      assert.ok(s.includes('data-region-toggle'), `${f} US/UK toggle`);
      assert.equal(s.includes('free-badge'), false, `${f} free badge`);
    }
  });

  it('keeps all 50 guides at their addresses', () => {
    const slugs = fs.readdirSync(path.join(ROOT, 'guides'), { withFileTypes: true }).filter((e) => e.isDirectory());
    assert.equal(slugs.length, 50);
    const sitemap = read('sitemap.xml');
    for (const e of slugs) assert.ok(sitemap.includes(`/guides/${e.name}/`), e.name);
    for (const p of ['/free/', '/gift/', '/kits/speech/']) assert.ok(sitemap.includes(`https://bestmanbackup.com${p}`), p);
  });

  it('defaults the storefront to US English, bachelor party wording and a UK toggle', () => {
    const home = read('index.html');
    assert.ok(home.includes('lang="en-US"'));
    assert.ok(home.includes('og:locale" content="en_US"'));
    assert.ok(home.includes('bachelor party'));
    assert.equal(home.includes('Written for UK weddings'), false);
    assert.ok(home.includes('data-region-toggle'));
    assert.ok(home.includes('$19.99'));
    const config = read('assets/checkout-config.js');
    assert.ok(config.includes("priceUSD: '$14.99'"));
    assert.ok(config.includes("priceGBP: '£14.99'"));
    assert.ok(config.includes("checkoutUrlLiveUSD: ''"));
    assert.ok(config.includes('https://buy.stripe.com/8x214p9jK0iqff9diQ0Fi04'));
  });

  it('offers three free samples, with files, through the existing signup', () => {
    for (const id of ['sample-speech', 'sample-duties', 'sample-stag']) {
      assert.ok(FREE_CARDS[id], id);
      for (const fmt of ['a4', 'letter', 'phone']) {
        const file = FREE_CARDS[id].files[fmt].replace('/cards/', 'private/cards/');
        assert.ok(exists(file), file);
      }
      assert.ok(read(PAGES.free).includes(`data-card="${id}"`), `free page form ${id}`);
      assert.equal(validateSignup({ card: id, email: 'test@example.com', format: 'phone' }, 'GB').ok, true);
    }
  });

  it('links every internal page and image that exists', () => {
    const missing = [];
    for (const f of htmlFiles()) {
      const s = read(f);
      for (const m of s.matchAll(/(?:href|src)="(\/[^"#?]*)"/g)) {
        const u = m[1];
        if (u.startsWith('/api/') || u.startsWith('/cards/') && u.endsWith('.pdf')) continue;
        const target = u.endsWith('/') ? path.join(u, 'index.html') : u;
        if (!exists(target.replace(/^\//, ''))) missing.push(`${f} → ${u}`);
      }
    }
    assert.deepEqual(missing, []);
  });
});
