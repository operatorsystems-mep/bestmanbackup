import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { describe, it } from 'node:test';

const ROOT = process.cwd();

function read(rel) {
  return fs.readFileSync(path.join(ROOT, rel), 'utf8');
}

function titleOf(html) {
  return html.match(/<title>([^<]*)<\/title>/)[1];
}

describe('climbing guides sell the matching kit', () => {
  it('matches the roles query and offers the Duties kit plus the free card', () => {
    const html = read('guides/best-man-vs-groomsmen-vs-ushers/index.html');
    assert.equal(titleOf(html), 'Difference Between Best Man and Groomsmen');
    assert.match(html, /The difference between a best man and groomsmen/);
    assert.match(html, /kit-cta-top" aria-label="The Duties Kit"/);
    assert.match(html, /class="kit-cta kit-cta-end"/);
    assert.match(html, /data-product="duties" href="\/kits\/duties\/"/);
    const article = html.slice(html.indexOf('<article'), html.indexOf('</article>'));
    assert.equal((article.match(/href="\/cards\/"/g) || []).length, 2);
    assert.match(html, /<footer>[\s\S]*href="\/cards\/">Free cards<\/a>/);
  });

  it('puts a Playbook box after the short answer and before the FAQ, plus the stag card', () => {
    const html = read('guides/how-to-plan-a-stag-do/index.html');
    const article = html.slice(html.indexOf('<article'), html.indexOf('</article>'));
    const answer = article.indexOf('class="answer"');
    const top = article.indexOf('kit-cta-top');
    const end = article.indexOf('kit-cta-end');
    const faq = article.indexOf('id="faq-title"');
    assert.ok(answer < top && top < end && end < faq);
    assert.equal((article.match(/kit-cta-end/g) || []).length, 1);
    assert.match(article, /data-product="playbook" href="\/kits\/playbook\/"/);
    assert.match(article, /The Stag Playbook · £9\.99/);
    assert.equal((article.match(/href="\/cards\/"/g) || []).length, 2);
  });

  it('names the speech queries and links both length guides from the hub', () => {
    const expected = [
      ['short-best-man-speech', 'Short Best Man Speech Examples (1, 2 and 3 Minutes)'],
      ['how-long-should-a-best-man-speech-be', 'How Long Should a Best Man Speech Be? 3 to 5 Minutes'],
    ];
    for (const [slug, title] of expected) {
      const html = read(`guides/${slug}/index.html`);
      assert.equal(titleOf(html), title);
      assert.match(html, /kit-cta-top" aria-label="The Speech Kit"/);
      assert.match(html, /class="kit-cta kit-cta-end"/);
      assert.match(html, /data-product="speech" href="\/kits\/speech\/"/);
    }
    const hub = read('guides/index.html');
    const featured = hub.slice(hub.indexOf('start-here'), hub.indexOf('id="entries"'));
    assert.match(featured, /href="\/guides\/short-best-man-speech\/"/);
    assert.match(featured, /href="\/guides\/how-long-should-a-best-man-speech-be\/"/);
  });

  it('keeps links to the stag planning guide from budget, destinations and games', () => {
    for (const slug of ['stag-do-budget', 'stag-do-destinations', 'stag-do-games']) {
      const html = read(`guides/${slug}/index.html`);
      assert.match(html, /href="\/guides\/how-to-plan-a-stag-do\/"/);
    }
  });

  it('writes click-through titles for the rings guide and the homepage', () => {
    const rings = read('guides/best-man-rings/index.html');
    assert.equal(titleOf(rings), 'Best Man Rings: Where to Keep Them on the Day');
    assert.match(rings, /The best man usually holds both wedding rings/);
    const home = read('index.html');
    const title = 'Best Man Speech, Duties and Stag Kits | Best Man Backup';
    assert.equal(titleOf(home), title);
    assert.ok(title.length <= 60);
    assert.match(home, /property="og:title" content="Best Man Speech, Duties and Stag Kits \| Best Man Backup"/);
    assert.match(home, /content="50 free best man guides for the speech, the duties and the stag do\./);
  });
});
