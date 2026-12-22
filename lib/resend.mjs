/**
 * Optional Resend delivery for free-card signups.
 * Skips sending when RESEND_API_KEY is unset so local/dev downloads still work.
 * Never throws to the caller: a failed email must not block the on-page download.
 */
const FROM = 'Best Man Backup <hello@bestmanbackup.com>';
const REPLY_TO = 'hello@bestmanbackup.com';

export function resendConfigured(env = process.env) {
  return Boolean(String(env?.RESEND_API_KEY || '').trim());
}

export function cardEmailPayload({ email, cardName, downloadUrl, downloadName }) {
  const href = downloadUrl.startsWith('http')
    ? downloadUrl
    : `https://bestmanbackup.com${downloadUrl}`;
  const subject = `Your free ${cardName} from Best Man Backup`;
  const text = [
    `Here is your free ${cardName}.`,
    '',
    `Download: ${href}`,
    downloadName ? `File: ${downloadName}` : '',
    '',
    'What are you most worried about for the wedding?',
    'Reply to this email and tell us. We read every reply.',
    '',
    'Best Man Backup',
    'https://bestmanbackup.com/',
  ]
    .filter((line) => line !== '')
    .join('\n');
  const html = `<p>Here is your free ${escapeHtml(cardName)}.</p>
<p><a href="${escapeHtml(href)}">Download ${escapeHtml(cardName)}</a></p>
<p>What are you most worried about for the wedding? Reply to this email and tell us. We read every reply.</p>
<p>Best Man Backup<br><a href="https://bestmanbackup.com/">bestmanbackup.com</a></p>`;
  return {
    from: FROM,
    to: [email],
    reply_to: REPLY_TO,
    subject,
    text,
    html,
  };
}

function escapeHtml(value) {
  return String(value || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

export async function sendCardEmail(record, deps = {}) {
  const env = deps.env || process.env;
  if (!resendConfigured(env)) {
    return { ok: true, skipped: true, reason: 'missing_api_key' };
  }
  const fetchImpl = deps.fetch || globalThis.fetch;
  if (typeof fetchImpl !== 'function') {
    return { ok: false, skipped: true, reason: 'no_fetch' };
  }
  const payload = cardEmailPayload(record);
  try {
    const res = await fetchImpl('https://api.resend.com/emails', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${String(env.RESEND_API_KEY).trim()}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(payload),
    });
    if (!res.ok) {
      return { ok: false, skipped: false, reason: `resend_${res.status}` };
    }
    return { ok: true, skipped: false };
  } catch (err) {
    return { ok: false, skipped: false, reason: err?.message || 'resend_error' };
  }
}
