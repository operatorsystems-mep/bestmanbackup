# Best Man Backup

Static site for [bestmanbackup.com](https://bestmanbackup.com/). Guides, kits and free printable checklists. Deployed on Vercel from `main`.

## Stripe checkout

Buy buttons read from [`assets/checkout-config.js`](assets/checkout-config.js) — **one file** holding both test and live Payment Links.

[`assets/checkout.js`](assets/checkout.js) picks the URL by hostname:

- `bestmanbackup.com` / `www.bestmanbackup.com` → **live** Payment Links
- Preview, localhost, and any other host → **test** Payment Links

After payment, each Payment Link must redirect to:
`https://bestmanbackup.com/thank-you/?kit=<speech|duties|playbook|bundle>&session_id={CHECKOUT_SESSION_ID}`

`/api/fulfillment` matches Stripe **test** price IDs when `session.livemode === false`, and **live** price IDs when `livemode === true` (never mixed). See `lib/kits.mjs`.

### Server env vars (required for downloads)

| Variable | Environments | Purpose |
|---|---|---|
| `STRIPE_SECRET_KEY` | Preview: `sk_test_…` · Production: `sk_live_…` | Retrieve Checkout Sessions + sign download tokens. **Never commit.** |
| `BLOB_READ_WRITE_TOKEN` | Preview + Production + Development | Private Blob store `bmb-paid-products` (auto-created when the store was connected). |

Without either variable, `/thank-you/` shows a friendly error and points buyers to `hello@bestmanbackup.com`.

### Paid file delivery (private Blob — never in git)

This repository is **public**. Paid kit ZIPs must **never** be committed.

Files are stored in private Vercel Blob store **`bmb-paid-products`** on the `bestmanbackup` project (`operator-systems-mep`, region `lhr1`):

| Kit | Blob pathname | Saved download name |
|---|---|---|
| Speech | `kits/v1.0/speech.zip` | `Best-Man-Speech-Kit.zip` |
| Duties | `kits/v1.0/duties.zip` | `Best-Man-Duties-Kit.zip` |
| Playbook | `kits/v1.0/playbook.zip` | `Stag-and-Bachelor-Party-Playbook.zip` |
| The Best Man Set | `kits/v1.0/bundle.zip` | `The-Best-Man-Set.zip` |

Do not merge this path change until those four zips are in the private store. Nothing in git should be named `Best-Man-Bundle.zip`.

Flow: `/thank-you/` → `/api/fulfillment` (paid + matching price ID) → short-lived token → `/api/download` → short-lived signed Blob GET URL.

## Free cards

`/cards/` asks for an email address. An optional, unticked box records consent for occasional tips and offers; the download does not depend on it. Signups go to the private Blob store at `signups/free-cards/` (the same `BLOB_READ_WRITE_TOKEN` as the kits), with the consent flag and caller `source` on the record. If `RESEND_API_KEY` is set, the card link is emailed from `bestmanbackup.com`; if the key is unset, the card still downloads on the page. US visitors, and anyone who cannot be placed, default to US Letter. UK visitors default to A4. The bachelor party card defaults to US Letter, and US/default visitors see it before the stag card. Phone size is always offered. A short-lived cookie from that form is what `/api/card-file` checks, so guessing a PDF address sends you back to the form.

## US-first default and UK toggle

The public site defaults to US English, USD prices, bachelor party wording and US Letter. A small US / UK toggle in the header stores `bmb_region` and switches UK buyers to GBP labels, A4 and stag wording. Existing GBP Stripe Payment Links stay in `assets/checkout-config.js`. USD Payment Links can be dropped into `checkoutUrlTestUSD` / `checkoutUrlLiveUSD` when they exist; until then checkout keeps using the GBP links.

## Free printable PDFs

```bash
pip install -r scripts/requirements-pdf.txt
python3 scripts/generate-guide-pdfs.py
```

## Bio / thank-you pages

`/links/` and `/thank-you/` are `noindex` and are not in `sitemap.xml`.

## Tests

```bash
npm ci
npx playwright install chromium
npm test
```
