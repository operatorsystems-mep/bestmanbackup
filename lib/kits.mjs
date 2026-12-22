/**
 * Shared kit metadata for checkout config (browser) and fulfillment (server).
 *
 * priceIdTest / priceIdLive must never be mixed: fulfillment picks by
 * Stripe Checkout Session `livemode`.
 *
 * Paid ZIPs live in a PRIVATE Vercel Blob store (never in this public git repo).
 *
 * PRICE_ID_LIVE is the current live Stripe Price ID for each kit. Keep it
 * identical to BMB_PRICE_ID_LIVE in assets/checkout-config.js. Payment Link
 * URLs are not stored here.
 *
 * PRICE_ID_LIVE_PREVIOUS lists live Price IDs from the previous Payment Links.
 * Fulfilment still accepts those IDs, at the amount those links charged, so a
 * checkout started before the price change can download. priceValue is the
 * amount the current live price must charge.
 */
export const PRICE_ID_LIVE = Object.freeze({
  speech: 'price_1UeLlORKrA7iXAzo7cMXh5od',
  duties: 'price_1UeLm0RKrA7iXAzoIFHfSgyP',
  playbook: 'price_1UeLmURKrA7iXAzo4HNzSZcM',
  bundle: 'price_1UcuyBRKrA7iXAzolGfl4aQX',
});

export const PRICE_ID_LIVE_PREVIOUS = Object.freeze({
  speech: Object.freeze([
    Object.freeze({ id: 'price_1UcuxdRKrA7iXAzo7Bpifs0D', amount: 698 }),
  ]),
  duties: Object.freeze([
    Object.freeze({ id: 'price_1UcuxsRKrA7iXAzoTZHCJEQo', amount: 599 }),
  ]),
  playbook: Object.freeze([
    Object.freeze({ id: 'price_1Ucuy1RKrA7iXAzo80f5IBDs', amount: 1199 }),
  ]),
});

function envPriceId(name) {
  const value = typeof process !== 'undefined' ? process.env?.[name] : '';
  return typeof value === 'string' ? value.trim() : '';
}

export const PRICE_ID_USD_TEST = Object.freeze({
  speech: envPriceId('BMB_PRICE_ID_USD_TEST_SPEECH'),
  duties: envPriceId('BMB_PRICE_ID_USD_TEST_DUTIES'),
  playbook: envPriceId('BMB_PRICE_ID_USD_TEST_PLAYBOOK'),
  bundle: envPriceId('BMB_PRICE_ID_USD_TEST_BUNDLE'),
});

export const PRICE_ID_USD_LIVE = Object.freeze({
  speech: envPriceId('BMB_PRICE_ID_USD_LIVE_SPEECH'),
  duties: envPriceId('BMB_PRICE_ID_USD_LIVE_DUTIES'),
  playbook: envPriceId('BMB_PRICE_ID_USD_LIVE_PLAYBOOK'),
  bundle: envPriceId('BMB_PRICE_ID_USD_LIVE_BUNDLE'),
});

export const KITS = Object.freeze({
  speech: Object.freeze({
    id: 'speech',
    name: 'Best Man Speech Kit',
    priceValue: 14.99,
    priceValueUSD: 14.99,
    currency: 'gbp',
    currencyUSD: 'usd',
    priceIdTest: 'price_1UhrV0RKrA7iXAzoRYJ9zwC0',
    priceIdLive: PRICE_ID_LIVE.speech,
    priceIdTestUSD: PRICE_ID_USD_TEST.speech,
    priceIdLiveUSD: PRICE_ID_USD_LIVE.speech,
    // Rollback: blobPath 'kits/v2026-11-28/<kit>.zip' (old v2.1.1). Older: 'kits/v2-2026-11-27/Best-Man-Speech-Kit.zip'
    blobPath: 'kits/v1.0/speech.zip',
    downloadName: 'Best-Man-Speech-Kit.zip',
    sources: Object.freeze(['Best_Man_Speech_Kit_Customer_Download_vC1.zip']),
  }),
  duties: Object.freeze({
    id: 'duties',
    name: 'Best Man Duties Kit',
    priceValue: 9.99,
    priceValueUSD: 9.99,
    currency: 'gbp',
    currencyUSD: 'usd',
    priceIdTest: 'price_1UhrV5RKrA7iXAzogI3QNQZb',
    priceIdLive: PRICE_ID_LIVE.duties,
    priceIdTestUSD: PRICE_ID_USD_TEST.duties,
    priceIdLiveUSD: PRICE_ID_USD_LIVE.duties,
    // Rollback: blobPath 'kits/v2026-11-28/<kit>.zip' (old v2.1.1). Older: 'kits/v2-2026-11-27/Best-Man-Duties-Kit.zip'
    blobPath: 'kits/v1.0/duties.zip',
    downloadName: 'Best-Man-Duties-Kit.zip',
    sources: Object.freeze([
      'Best_Man_Duties_Kit_A4.zip',
      'Best_Man_Duties_Kit_US_Letter.zip',
      'Best_Man_Duties_Kit_Editable_Files.zip',
    ]),
  }),
  playbook: Object.freeze({
    id: 'playbook',
    name: 'Bachelor Party Playbook',
    nameUK: 'Stag Do & Bachelor Party Playbook',
    priceValue: 9.99,
    priceValueUSD: 9.99,
    currency: 'gbp',
    currencyUSD: 'usd',
    priceIdTest: 'price_1UhrV7RKrA7iXAzoK2C3XIxN',
    priceIdLive: PRICE_ID_LIVE.playbook,
    priceIdTestUSD: PRICE_ID_USD_TEST.playbook,
    priceIdLiveUSD: PRICE_ID_USD_LIVE.playbook,
    // Rollback: blobPath 'kits/v2026-11-28/<kit>.zip' (old v2.1.1). Older: 'kits/v2-2026-11-27/Stag-and-Bachelor-Party-Playbook.zip'
    blobPath: 'kits/v1.0/playbook.zip',
    downloadName: 'Stag-and-Bachelor-Party-Playbook.zip',
    sources: Object.freeze(['BMB_Stag_Do_Playbook_v0.4.2.zip']),
  }),
  bundle: Object.freeze({
    id: 'bundle',
    name: 'The Complete Best Man Set',
    nameUK: 'The Best Man Set',
    priceValue: 19.99,
    priceValueUSD: 19.99,
    currency: 'gbp',
    currencyUSD: 'usd',
    priceIdTest: 'price_1UcuNqRKrA7iXAzo9Q853mBX',
    priceIdLive: PRICE_ID_LIVE.bundle,
    priceIdTestUSD: PRICE_ID_USD_TEST.bundle,
    priceIdLiveUSD: PRICE_ID_USD_LIVE.bundle,
    // Rollback: blobPath 'kits/v2026-11-28/<kit>.zip' (old v2.1.1). Older: 'kits/v2-2026-11-27/The-Best-Man-Set.zip'
    blobPath: 'kits/v1.0/bundle.zip',
    downloadName: 'The-Best-Man-Set.zip',
    includes: Object.freeze(['speech', 'duties', 'playbook']),
    sources: Object.freeze([
      'Best_Man_Speech_Kit_Customer_Download_vC1.zip',
      'Best_Man_Duties_Kit_A4.zip',
      'Best_Man_Duties_Kit_US_Letter.zip',
      'Best_Man_Duties_Kit_Editable_Files.zip',
      'BMB_Stag_Do_Playbook_v0.4.2.zip',
    ]),
  }),
});

export function normalizeKitId(raw) {
  if (!raw) return null;
  const id = String(raw).trim().toLowerCase();
  if (id === 'set') return 'bundle';
  return KITS[id] ? id : null;
}

export function getKit(raw) {
  const id = normalizeKitId(raw);
  return id ? KITS[id] : null;
}

/** Current Stripe price ID for a kit given session.livemode. */
export function priceIdForSession(kit, session) {
  if (!kit) return null;
  return session?.livemode === true ? kit.priceIdLive : kit.priceIdTest;
}

function usdPriceIds(kit, live) {
  const id = live ? kit.priceIdLiveUSD : kit.priceIdTestUSD;
  return id ? [id] : [];
}

/** Price IDs fulfilment will accept for this session mode. */
export function priceIdsForSession(kit, session) {
  if (!kit) return [];
  if (session?.livemode === true) {
    const previous = PRICE_ID_LIVE_PREVIOUS[kit.id] || [];
    return [kit.priceIdLive, ...usdPriceIds(kit, true), ...previous.map((entry) => entry.id)].filter(Boolean);
  }
  return [kit.priceIdTest, ...usdPriceIds(kit, false)].filter(Boolean);
}

/** Minor-unit amount that price ID must have charged. */
export function expectedAmountForPrice(kit, priceId) {
  const previous = (PRICE_ID_LIVE_PREVIOUS[kit.id] || []).find((entry) => entry.id === priceId);
  if (previous) return previous.amount;
  if (priceId && (priceId === kit.priceIdTestUSD || priceId === kit.priceIdLiveUSD)) {
    return Math.round((kit.priceValueUSD ?? kit.priceValue) * 100);
  }
  return Math.round(kit.priceValue * 100);
}

/** Currencies fulfilment will accept. GBP stays valid for existing Payment Links. */
export function acceptedCurrencies(kit) {
  if (!kit) return [];
  return [kit.currency, kit.currencyUSD].filter(Boolean);
}
