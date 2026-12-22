/**
 * Best Man Backup — checkout URLs and kit metadata (one file).
 *
 * Each product has GBP Payment Links (checkoutUrlTest / checkoutUrlLive) and
 * optional USD Payment Links (checkoutUrlTestUSD / checkoutUrlLiveUSD).
 * Leave the USD URLs empty until the matching Stripe Payment Links exist;
 * checkout.js then keeps using the GBP links so existing fulfillment still
 * works. Drop live USD links straight into this file when they are ready.
 *
 * assets/checkout.js picks Live only on bestmanbackup.com / www;
 * Preview, localhost and other hosts keep Test links.
 *
 * After payment, each Payment Link must redirect to:
 *   https://bestmanbackup.com/thank-you/?kit=<speech|duties|playbook|bundle>&session_id={CHECKOUT_SESSION_ID}
 *
 * Server fulfillment matches Stripe price IDs by session.livemode
 * (test vs live) in lib/kits.mjs — never mix modes.
 *
 * BMB_PRICE_ID_LIVE is the current live GBP Price ID map in this file. Keep it
 * identical to PRICE_ID_LIVE in lib/kits.mjs. Payment Link URLs stay below.
 *
 * Optional USD Price IDs can be filled here and in lib/kits.mjs, or supplied
 * on the server as:
 *   BMB_PRICE_ID_USD_TEST_SPEECH / _DUTIES / _PLAYBOOK / _BUNDLE
 *   BMB_PRICE_ID_USD_LIVE_SPEECH / _DUTIES / _PLAYBOOK / _BUNDLE
 */
const BMB_PRICE_ID_LIVE = Object.freeze({
  speech: 'price_1UeLlORKrA7iXAzo7cMXh5od',
  duties: 'price_1UeLm0RKrA7iXAzoIFHfSgyP',
  playbook: 'price_1UeLmURKrA7iXAzo4HNzSZcM',
  bundle: 'price_1UcuyBRKrA7iXAzolGfl4aQX',
});

window.BMB_CHECKOUT = Object.freeze({
  products: Object.freeze({
    speech: Object.freeze({
      id: 'speech',
      name: 'Best Man Speech Kit',
      shortName: 'Speech Kit',
      price: '$14.99',
      priceGBP: '£14.99',
      priceUSD: '$14.99',
      currency: 'USD',
      currencyGBP: 'GBP',
      currencyUSD: 'USD',
      priceValue: 14.99,
      priceValueUSD: 14.99,
      priceIdTest: 'price_1UhrV0RKrA7iXAzoRYJ9zwC0',
      priceIdLive: BMB_PRICE_ID_LIVE.speech,
      priceIdTestUSD: '',
      priceIdLiveUSD: '',
      description:
        'A speech guide with five complete sample speeches, 40 openers and toasts, a 60-minute emergency route, a Speech Builder and pocket-size cue cards. Phone, US Letter and A4. Digital download.',
      checkoutUrlTest: 'https://buy.stripe.com/test_28E9AVfI87KS6ID6Us0Fi0k',
      checkoutUrlLive: 'https://buy.stripe.com/8x214p9jK0iqff9diQ0Fi04',
      checkoutUrlTestUSD: '',
      checkoutUrlLiveUSD: '',
      kitsPath: '/kits/#speech',
      buttonLabel: 'Get the Speech Kit',
    }),
    duties: Object.freeze({
      id: 'duties',
      name: 'Best Man Duties Kit',
      shortName: 'Duties Kit',
      price: '$9.99',
      priceGBP: '£9.99',
      priceUSD: '$9.99',
      currency: 'USD',
      currencyGBP: 'GBP',
      currencyUSD: 'USD',
      priceValue: 9.99,
      priceValueUSD: 9.99,
      priceIdTest: 'price_1UhrV5RKrA7iXAzogI3QNQZb',
      priceIdLive: BMB_PRICE_ID_LIVE.duties,
      priceIdTestUSD: '',
      priceIdLiveUSD: '',
      description:
        'A duties guide: the countdown, the wedding morning hour by hour, 20 fixes for when it goes wrong and 15 FAQs, plus a planner, day sheet, groomsmen brief and pocket cards. Phone, US Letter and A4. Digital download.',
      checkoutUrlTest: 'https://buy.stripe.com/test_14A3cx1Ri5CK8QL6Us0Fi0l',
      checkoutUrlLive: 'https://buy.stripe.com/6oU3cx2VmaX4d71gv20Fi05',
      checkoutUrlTestUSD: '',
      checkoutUrlLiveUSD: '',
      kitsPath: '/kits/#duties',
      buttonLabel: 'Get the Duties Kit',
    }),
    playbook: Object.freeze({
      id: 'playbook',
      name: 'Bachelor Party Playbook',
      nameUK: 'Stag Do & Bachelor Party Playbook',
      shortName: 'Playbook',
      price: '$9.99',
      priceGBP: '£9.99',
      priceUSD: '$9.99',
      currency: 'USD',
      currencyGBP: 'GBP',
      currencyUSD: 'USD',
      priceValue: 9.99,
      priceValueUSD: 9.99,
      priceIdTest: 'price_1UhrV7RKrA7iXAzoK2C3XIxN',
      priceIdLive: BMB_PRICE_ID_LIVE.playbook,
      priceIdTestUSD: '',
      priceIdLiveUSD: '',
      description:
        'A bachelor party guide with five ready-made plans and group chat messages, ten games with a 20-page Games Pack, and a Money Tracker spreadsheet. US Letter and A4 editions. Digital download.',
      checkoutUrlTest: 'https://buy.stripe.com/test_14A5kFbrSd5c3wrdiQ0Fi0m',
      checkoutUrlLive: 'https://buy.stripe.com/5kQ3cxgMce9geb52Ec0Fi06',
      checkoutUrlTestUSD: '',
      checkoutUrlLiveUSD: '',
      kitsPath: '/kits/#playbook',
      buttonLabel: 'Get the Playbook',
    }),
    bundle: Object.freeze({
      id: 'bundle',
      name: 'The Complete Best Man Set',
      nameUK: 'The Best Man Set',
      shortName: 'The Best Man Set',
      price: '$19.99',
      priceGBP: '£19.99',
      priceUSD: '$19.99',
      currency: 'USD',
      currencyGBP: 'GBP',
      currencyUSD: 'USD',
      priceValue: 19.99,
      priceValueUSD: 19.99,
      priceIdTest: 'price_1UcuNqRKrA7iXAzo9Q853mBX',
      priceIdLive: BMB_PRICE_ID_LIVE.bundle,
      priceIdTestUSD: '',
      priceIdLiveUSD: '',
      description:
        'The Speech Kit, The Duties Kit and The Bachelor Party Playbook in one download, with a one-page plan for your year as best man. Worth $34.97 separately.',
      checkoutUrlTest: 'https://buy.stripe.com/test_aFa7sN1Ric18gjd4Mk0Fi0j',
      checkoutUrlLive: 'https://buy.stripe.com/dRmbJ3brSe9g7MHbaI0Fi03',
      checkoutUrlTestUSD: '',
      checkoutUrlLiveUSD: '',
      kitsPath: '/kits/#bundle',
      buttonLabel: 'Get The Best Man Set',
    }),
  }),
});

/* Alias used on the homepage buy button */
window.BMB_CHECKOUT_ALIASES = Object.freeze({ set: 'bundle' });
