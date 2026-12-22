import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { Readable } from 'node:stream';
import { describe, it } from 'node:test';
import { verifyDownloadToken } from '../../lib/fulfillment.mjs';
import {
  CONSENT_TEXT,
  FREE_CARDS,
  cardOrder,
  createCardGrant,
  defaultFormat,
  fileForCard,
  formatOrder,
  normalizeSource,
  paperForCountry,
  regionPayload,
  validateSignup,
  verifyCardGrant,
} from '../../lib/free-cards.mjs';
import { resendConfigured, sendCardEmail } from '../../lib/resend.mjs';
import freeCards from '../../api/free-cards.js';
import cardFile from '../../api/card-file.js';

const ROOT = process.cwd();
const SECRET = 'sk_test_unit_secret_for_signing_only';

function mockRes() {
  return {
    statusCode: 0,
    headers: {},
    body: Buffer.alloc(0),
    setHeader(key, value) {
      this.headers[key.toLowerCase()] = value;
    },
    end(payload) {
      this.body = Buffer.isBuffer(payload) ? payload : Buffer.from(payload || '');
    },
  };
}

function mockReq({ method = 'GET', url = '/api/free-cards/', headers = {}, body = '' } = {}) {
  const stream = Readable.from([Buffer.from(body)]);
  stream.method = method;
  stream.url = url;
  stream.headers = headers;
  return stream;
}

describe('free cards', () => {
  it('defaults US Letter for the US and unknown visitors, A4 for the UK, bachelor card first for US', () => {
    assert.equal(paperForCountry('GB'), 'a4');
    assert.equal(paperForCountry(''), 'letter');
    assert.equal(paperForCountry('US'), 'letter');
    assert.equal(paperForCountry('FR'), 'letter');
    assert.equal(defaultFormat('speech', 'GB'), 'a4');
    assert.equal(defaultFormat('speech', 'US'), 'letter');
    assert.equal(defaultFormat('speech', ''), 'letter');
    assert.equal(defaultFormat('bachelor', 'GB'), 'letter');
    assert.equal(defaultFormat('bachelor', 'US'), 'letter');
    assert.deepEqual(formatOrder('bachelor', 'GB'), ['letter', 'phone', 'a4']);
    assert.deepEqual(formatOrder('stag', 'GB'), ['a4', 'letter', 'phone']);
    assert.deepEqual(formatOrder('stag', 'US'), ['letter', 'a4', 'phone']);
    assert.deepEqual(cardOrder('GB'), ['speech', 'duties', 'stag', 'bachelor']);
    assert.deepEqual(cardOrder('US'), ['speech', 'duties', 'bachelor', 'stag']);
    assert.deepEqual(cardOrder(''), ['speech', 'duties', 'bachelor', 'stag']);
    const us = regionPayload('US');
    assert.equal(us.cards[2].id, 'bachelor');
    assert.equal(us.cards[2].defaultFormat, 'letter');
    const unknown = regionPayload('');
    assert.equal(unknown.paper, 'letter');
    assert.equal(unknown.order[2], 'bachelor');
  });

  it('points every card at the committed A4, Letter and Phone PDFs', () => {
    const expected = {
      speech: ['speech-a4.pdf', 'speech-letter.pdf', 'speech-phone.pdf', 2, 2, 4],
      duties: ['duties-a4.pdf', 'duties-letter.pdf', 'duties-phone.pdf', 2, 2, 4],
      stag: ['stag-uk-a4.pdf', 'stag-uk-letter.pdf', 'stag-uk-phone.pdf', 2, 2, 4],
      bachelor: ['bachelor-party-us-a4.pdf', 'bachelor-party-us-letter.pdf', 'bachelor-party-us-phone.pdf', 2, 2, 4],
    };
    for (const [id, [a4, letter, phone, a4Pages, letterPages, phonePages]] of Object.entries(expected)) {
      const card = FREE_CARDS[id];
      assert.equal(path.basename(card.files.a4), a4);
      assert.equal(path.basename(card.files.letter), letter);
      assert.equal(path.basename(card.files.phone), phone);
      for (const [format, pages] of [['a4', a4Pages], ['letter', letterPages], ['phone', phonePages]]) {
        const file = path.join(ROOT, 'private', 'cards', path.basename(card.files[format]));
        const bytes = fs.readFileSync(file);
        assert.equal(bytes.subarray(0, 5).toString(), '%PDF-', file);
        assert.ok(bytes.length > 50_000, file);
        const text = bytes.toString('latin1');
        assert.equal((text.match(/\/Type\s*\/Page(?!s)/g) || []).length, pages, file);
      }
    }
  });

  it('gives the card for an email alone and treats marketing consent as optional', () => {
    const ok = validateSignup({ email: ' Friend@Example.com ', card: 'speech', format: 'phone', consent: 'yes' }, 'GB');
    assert.equal(ok.ok, true);
    assert.equal(ok.email, 'friend@example.com');
    assert.equal(ok.consent, true);
    assert.equal(ok.file.urlPath, '/cards/speech-phone.pdf');
    const emailOnly = validateSignup({ email: 'a@b.co', card: 'speech' }, 'GB');
    assert.equal(emailOnly.ok, true);
    assert.equal(emailOnly.consent, false);
    assert.equal(emailOnly.format, 'a4');
    assert.equal(validateSignup({ email: 'a@b.co', card: 'speech' }, '').format, 'letter');
    assert.equal(validateSignup({ email: 'a@b.co', card: 'speech' }, 'US').format, 'letter');
    assert.equal(validateSignup({ email: 'a@b.co', card: 'speech', consent: '' }, 'GB').consent, false);
    assert.equal(validateSignup({ email: 'nope', card: 'speech', consent: 'yes' }, 'GB').code, 'bad_email');
    assert.equal(validateSignup({ email: 'a@b.co', card: 'nope', consent: 'yes' }, 'GB').code, 'bad_card');
    assert.equal(validateSignup({ email: 'a@b.co', card: 'speech', consent: 'yes', company: 'spam' }, 'GB').ok, false);
    assert.equal(CONSENT_TEXT, 'Send me occasional best man tips and offers.');

    const page = fs.readFileSync(path.join(ROOT, 'cards/index.html'), 'utf8');
    const boxes = page.match(/<input type="checkbox" name="consent" value="yes">/g) || [];
    assert.equal(boxes.length, 4);
    assert.equal(page.includes('name="consent" value="yes" required'), false);
    assert.equal(page.includes('name="consent" value="yes" checked'), false);
    assert.equal((page.match(/Get my free card/g) || []).length, 4);
    assert.equal(page.includes('Email me this card'), false);
    assert.equal((page.match(new RegExp(CONSENT_TEXT, 'g')) || []).length, 4);
  });

  it('stores the signup and does not mint a paid-kit download token', async () => {
    const stored = [];
    const req = mockReq({
      method: 'POST',
      headers: {
        accept: 'application/json',
        'content-type': 'application/json',
        host: 'bestmanbackup.com',
        origin: 'https://bestmanbackup.com',
        'x-vercel-ip-country': 'GB',
        'x-forwarded-proto': 'https',
      },
      body: JSON.stringify({ email: 'qa@bestmanbackup.com', card: 'duties', format: 'a4', consent: 'yes', company: '' }),
    });
    const res = mockRes();
    await freeCards(req, res, {
      secret: SECRET,
      putBlob: async (pathname, body, options) => {
        stored.push({ pathname, body: JSON.parse(body), options });
        return { pathname, url: 'https://example.blob/' + pathname };
      },
    });
    assert.equal(res.statusCode, 200);
    const payload = JSON.parse(res.body.toString());
    assert.equal(payload.ok, true);
    assert.equal(payload.downloadUrl, '/cards/duties-a4.pdf');
    assert.equal(payload.downloadName, 'The-Duties-Card-A4.pdf');
    assert.match(res.headers['set-cookie'], /bmb_card=/);
    assert.equal(stored.length, 1);
    assert.match(stored[0].pathname, /^signups\/free-cards\//);
    assert.equal(stored[0].options.access, 'private');
    assert.equal(stored[0].body.email, 'qa@bestmanbackup.com');
    assert.equal(stored[0].body.consent, true);
    assert.equal(stored[0].body.consentText, CONSENT_TEXT);
    assert.equal(stored[0].body.source, '/cards/');
    assert.equal(verifyDownloadToken(decodeURIComponent(res.headers['set-cookie'].split('=')[1].split(';')[0]), SECRET).ok, false);
    const grant = decodeURIComponent(res.headers['set-cookie'].split('=')[1].split(';')[0]);
    assert.equal(verifyCardGrant(grant, SECRET).cardId, 'duties');
  });

  it('stores a false consent flag when the optional box is left unticked', async () => {
    const stored = [];
    const req = mockReq({
      method: 'POST',
      headers: {
        accept: 'application/json',
        'content-type': 'application/json',
        host: 'bestmanbackup.com',
        origin: 'https://bestmanbackup.com',
      },
      body: JSON.stringify({ email: 'solo@bestmanbackup.com', card: 'speech', format: 'letter', company: '' }),
    });
    const res = mockRes();
    await freeCards(req, res, {
      secret: SECRET,
      putBlob: async (pathname, body) => {
        stored.push(JSON.parse(body));
        return { pathname };
      },
    });
    assert.equal(res.statusCode, 200);
    assert.equal(JSON.parse(res.body.toString()).downloadUrl, '/cards/speech-letter.pdf');
    assert.equal(stored[0].consent, false);
    assert.equal(stored[0].consentText, '');
    assert.equal(stored[0].email, 'solo@bestmanbackup.com');
  });

  it('serves the PDF only when the cookie matches that card', () => {
    const grant = createCardGrant({ cardId: 'speech', secret: SECRET });
    const file = fileForCard('speech', 'a4');
    const denied = mockRes();
    cardFile(mockReq({ url: `/api/card-file/?file=${file.filename}` }), denied, { secret: SECRET });
    assert.equal(denied.statusCode, 302);
    assert.equal(denied.headers.location, '/cards/?download=1#get');

    const allowed = mockRes();
    cardFile(
      mockReq({
        url: `/api/card-file/?file=${file.filename}`,
        headers: { cookie: `bmb_card=${encodeURIComponent(grant)}` },
      }),
      allowed,
      { secret: SECRET },
    );
    assert.equal(allowed.statusCode, 200);
    assert.equal(allowed.body.subarray(0, 5).toString(), '%PDF-');
    assert.match(allowed.headers['content-disposition'], /The-Speech-Card-A4\.pdf/);

    const other = mockRes();
    cardFile(
      mockReq({
        url: '/api/card-file/?file=duties-a4.pdf',
        headers: { cookie: `bmb_card=${encodeURIComponent(grant)}` },
      }),
      other,
      { secret: SECRET },
    );
    assert.equal(other.statusCode, 302);
  });

  it('records the caller source and still downloads when Resend is unset', async () => {
    assert.equal(normalizeSource('/guides/how-to-write-a-best-man-speech/'), '/guides/how-to-write-a-best-man-speech/');
    assert.equal(normalizeSource('/free/'), '/free/');
    assert.equal(normalizeSource('https://evil.example/steal'), '/cards/');
    assert.equal(resendConfigured({}), false);

    const stored = [];
    const emailed = [];
    const req = mockReq({
      method: 'POST',
      headers: {
        accept: 'application/json',
        'content-type': 'application/json',
        host: 'bestmanbackup.com',
        origin: 'https://bestmanbackup.com',
      },
      body: JSON.stringify({
        email: 'guide@bestmanbackup.com',
        card: 'speech',
        format: 'letter',
        source: '/guides/how-to-write-a-best-man-speech/',
        company: '',
      }),
    });
    const res = mockRes();
    await freeCards(req, res, {
      secret: SECRET,
      env: {},
      putBlob: async (pathname, body) => {
        stored.push(JSON.parse(body));
        return { pathname };
      },
      sendCardEmail: async (record, deps) => {
        emailed.push({ record, configured: resendConfigured(deps.env) });
        return sendCardEmail(record, deps);
      },
    });
    assert.equal(res.statusCode, 200);
    assert.equal(JSON.parse(res.body.toString()).downloadUrl, '/cards/speech-letter.pdf');
    assert.equal(stored[0].source, '/guides/how-to-write-a-best-man-speech/');
    assert.equal(emailed[0].configured, false);
  });
});
