#!/usr/bin/env python3
"""Best Man Backup — version 1.0 site pages.

Builds the homepage, the collection, the four kit pages, the free downloads page
and the gift page, then re-skins every other page (guides, legal, cards, thank-you)
with the shared header, footer and v1.css.

Run from the repo root:  python3 scripts/build-v1-pages.py
Edit the copy in KITS / HOME below, then re-run. Buy buttons use data-product,
so assets/checkout.js wires them to Stripe exactly as before.
"""
import json, re, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://bestmanbackup.com"

# ----------------------------------------------------------------- content
KITS = {
    "speech": dict(
        path="/kits/speech/", name="The Speech Kit", price="14.99", tag="Say it.",
        oneliner="Write a five-minute speech that sounds like you, gets real laughs and ends with a toast people stand up for.",
        promise="Your stories. A speech that works. A room on its feet.",
        lede="Everything you need to write and deliver a best man speech, even if you’ve never spoken in public in your life. Five complete sample speeches show you exactly how it’s done.",
        gets=["A 42-page speech guide in ten short chapters: the brief, the shape, finding your stories, how to be funny and the sincere bit",
              "Five complete sample speeches, every line explained: best mate, brother, barely know the partner, short and sincere, big laughs",
              "40 openers, bridges and toasts to adapt",
              "Special situations: dad as best man, second marriages, drifted friends and more",
              "A real first draft, edited line by line",
              "The 60-minute speech: an emergency route for when the wedding is days away",
              "Speech Builder (Word and print), pocket-size cue cards and a rehearsal card"],
        gallery=[("speech-cover", "The Speech Kit guide"), ("speech-routes", "Pick your route: 60 minutes, a weekend or the full job"),
                 ("speech-sample", "Five sample speeches, every line explained"), ("speech-edit", "Watch a first draft get edited"),
                 ("speech-cards", "Pocket-size cue cards, four to a page"), ("speech-lines", "40 openers, bridges and toasts")],
        who="For the best man whose next job is the speech.", free="sample-speech",
        faq=[("Do I write the speech myself?", "Yes, in your own words. The kit gives you the shape, the prompts, five complete sample speeches to learn from, and a fill-in-the-blanks route if you’re short of time."),
             ("What if the wedding is this week?", "Go straight to The 60-minute speech. Five questions, a fill-in-the-blanks template and two read-throughs. You’ll have a short, warm speech within the hour."),
             ("Can I read it on my phone?", "Yes. Every kit includes a phone edition: one column, big text, made for reading on the train. A4 and US Letter editions are included for printing."),
             ("Is it for UK or US weddings?", "Both. It’s written for UK weddings, and the US Letter edition uses US terms and covers the rehearsal dinner toast.")],
    ),
    "duties": dict(
        path="/kits/duties/", name="The Duties Kit", price="9.99", tag="Plan it.",
        oneliner="Calm head, rings in pocket. Everything a best man does, from the day he asks to the day after.",
        promise="Calm head. Rings in pocket. His day runs like clockwork.",
        lede="What to do, when to do it, and exactly what to do when something goes wrong.",
        gets=["An 18-page guide: the countdown, the money talk, the final week, the ceremony and the reception",
              "The wedding morning, hour by hour",
              "20 things that go wrong on the day, and the fix for each",
              "15 questions every best man asks, answered",
              "The best man’s kit list: what’s in your pocket and what’s in the bag",
              "Planner, Wedding Day Sheet, Ushers’ Brief and four pocket cards, printable and in Word"],
        gallery=[("duties-cover", "The Duties Kit guide"), ("duties-morning", "The wedding morning, hour by hour"),
                 ("duties-wrong", "20 things that go wrong, and the fix"), ("duties-faq", "15 questions every best man asks"),
                 ("duties-pocket", "Four pocket cards for the day itself")],
        who="For the best man who wants the day to run like clockwork.", free="sample-duties",
        faq=[("What does a best man actually do?", "Five jobs: support the groom, captain the ushers, keep the rings, run the wedding morning and give the speech. The kit covers all five, month by month."),
             ("What if something goes wrong on the day?", "Chapter 7 covers 20 of the most common problems, from forgotten rings to a hungover groom, with exactly what to do."),
             ("Can I share the planner with the ushers?", "Yes. The Planner, Day Sheet and Ushers’ Brief come in Word, so you can fill them in and send them round."),
             ("Can I read it on my phone?", "Yes. The phone edition is made for reading on a phone. A4 and US Letter editions are included for printing.")],
    ),
    "playbook": dict(
        path="/kits/playbook/", name="The Stag Playbook", price="9.99", tag="Run it.",
        oneliner="A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown.",
        promise="A stag do he’d have planned himself. Without the group chat meltdown.",
        lede="How to plan it, pay for it and run it, from the first message to the morning after. Plus ten games that make the night about him and turn a mixed group into a team.",
        gets=["A guide to the brief, the budget and the format, with five ready-made plans by budget",
              "Five copy-and-paste group chat messages that get people to commit and pay",
              "A sample itinerary, and how to keep the day on track",
              "Ten games built around the groom, with a 20-page Games Pack ready to print",
              "Money Tracker spreadsheet: who’s in, who’s paid, what’s left",
              "UK stag do and US bachelor party editions"],
        gallery=[("stag-cover", "The Stag Playbook guide"), ("stag-plans", "Five ready-made plans by budget"),
                 ("stag-chat", "Group chat messages that get people to pay"), ("stag-bingo", "Stag Bingo and nine more games"),
                 ("stag-challenges", "Challenge cards, ready to cut")],
        who="For the best man running the stag do.", free="sample-stag",
        faq=[("Is it for a stag do or a bachelor party?", "Both. The A4 edition is the UK stag do edition. The US Letter edition is the bachelor party edition, in dollars and US terms."),
             ("Do the games need alcohol?", "No. Every game works with any drink, or none."),
             ("How does the Money Tracker work?", "Enter the costs and the group. It works out the price per person with a buffer, and shows who has paid and who still owes."),
             ("Can I edit the quiz and challenges?", "Yes. The Games Pack comes in Word too, so you can make every question about him.")],
    ),
    "bundle": dict(
        path="/kits/bundle/", name="The Best Man Set", price="19.99", tag="The complete set.",
        oneliner="All three kits: the speech, the duties and the stag do. From the day he asks to the last song.",
        promise="The words, the jobs and the celebration. All of it, handled.",
        lede="All three kits together, plus a one-page plan for your year as best man that tells you which kit to open, and when.",
        gets=["The Speech Kit, complete",
              "The Duties Kit, complete",
              "The Stag Playbook, complete",
              "Your year as best man, on one page",
              "Every printable, Word and Excel tool, in A4, US Letter and phone editions",
              "Worth £34.97 separately. Save £14.98."],
        gallery=[("set-cover", "The Best Man Set"), ("set-year", "Your year as best man, on one page"),
                 ("speech-sample", "Five sample speeches"), ("duties-morning", "The wedding morning, hour by hour"),
                 ("stag-bingo", "Ten stag do games")],
        who="For the best man who wants all of it handled. Or the groom giving it to him.", free=None,
        faq=[("Is this everything in the three kits?", "Yes. Every file from The Speech Kit, The Duties Kit and The Stag Playbook, plus a Start Here with a one-page plan for the year."),
             ("Can I give it as a gift?", "Yes. Buy it, download it and send him the files, or print the Start Here and put it in a card. It’s the most useful “will you be my best man?” gift there is."),
             ("Can I read it on my phone?", "Yes. Every guide has a phone edition. A4 and US Letter editions are included for printing."),
             ("What if it doesn’t help?", "Email hello@bestmanbackup.com within 14 days of buying it and we’ll refund you. No quibbles.")],
    ),
}
ORDER = ["speech", "duties", "playbook"]
FREE = {
    "sample-speech": dict(title="The 60-minute speech", kit="speech", img="speech-routes", blurb="Wedding this week and nothing written? Five questions, a fill-in-the-blanks template and a complete short speech."),
    "sample-duties": dict(title="The wedding morning", kit="duties", img="duties-morning", blurb="The best man’s morning, hour by hour, plus the fixes for the eight most common problems."),
    "sample-stag": dict(title="The stag do starter", kit="playbook", img="stag-chat", blurb="Five copy-and-paste group chat messages that get people to pay, and a worked budget."),
}
TRUST = "Instant download · Phone, A4 and US Letter · 14-day no-quibble refund"

# ----------------------------------------------------------------- shared parts
def head(title, desc, path, extra="", og_image="/assets/og-card.png", noindex=False):
    t = html.escape(title); d = html.escape(desc)
    robots = '<meta name="robots" content="noindex">' if noindex else ""
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#101b2b">
<title>{t}</title>
<meta name="description" content="{d}">
{robots}<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Best Man Backup">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{og_image}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/assets/bmb-icon-navy.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/NimbusRoman-Bold.otf" as="font" type="font/otf" crossorigin>
<link rel="stylesheet" href="/style.css">
<link rel="stylesheet" href="/v1.css">
<script defer src="/analytics.js"></script>
{extra}
</head>"""

HEADER = """<a class="skip" href="#main">Skip to content</a><header class="site"><div class="in"><a class="brand" href="/" aria-label="Best Man Backup home"><img src="/assets/bmb-horizontal-navy.svg" alt="Best Man Backup" width="150" height="42"></a><nav aria-label="Main"><a href="/kits/">Kits</a><a href="/guides/">Guides</a><a class="hide-m" href="/free/">Free samples</a><a class="hide-m" href="/gift/">Gift</a><a class="navbtn" href="/kits/bundle/">Get the Set</a></nav></div></header>"""

FOOTER = """<footer class="site"><div class="in"><div class="cols"><div><img src="/assets/bmb-stacked-ivory.svg" alt="Best Man Backup" width="120" height="80"><p class="tagline">You’ve got his back.<br>We’ve got yours.</p></div><div><h4>The kits</h4><nav><a href="/kits/speech/">The Speech Kit</a><a href="/kits/duties/">The Duties Kit</a><a href="/kits/playbook/">The Stag Playbook</a><a href="/kits/bundle/">The Best Man Set</a><a href="/gift/">Give it as a gift</a></nav></div><div><h4>Free</h4><nav><a href="/free/">Free samples</a><a href="/guides/">Best man guides</a><a href="/checklist/">Pocket checklist</a><a href="/cards/">Free cards</a></nav></div><div><h4>Help</h4><nav><a href="/contact/">Contact</a><a href="/refunds/">Refunds</a><a href="/terms/">Terms</a><a href="/privacy/">Privacy</a><a href="mailto:hello@bestmanbackup.com">hello@bestmanbackup.com</a></nav></div></div><div class="legal"><span>© 2026 Best Man Backup</span><span>Secure checkout by Stripe · 14-day no-quibble refund</span></div></div></footer>"""

CHECKOUT = '<script defer src="/assets/checkout-config.js"></script>\n<script defer src="/assets/checkout.js"></script>'

def img(name, alt, cls=""):
    return f'<img src="/assets/v1/{name}.webp" alt="{html.escape(alt)}" loading="lazy"{f" class={cls!r}" if cls else ""}>'

def buy(kid, label=None, cls="btn"):
    k = KITS[kid]; label = label or f"Buy {k['name']} · £{k['price']}"
    return f'<a class="{cls}" data-product="{kid}" href="{k["path"]}" aria-label="{html.escape(label)}">{html.escape(label)}</a>'

def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in items) + "</div>"

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'

def page(path, title, desc, body, extra="", bodycls="", noindex=False):
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head(title, desc, path, extra, noindex=noindex) + f'\n<body class="{bodycls}">{HEADER}<main id="main">{body}</main>{FOOTER}</body>\n</html>\n')
    print("built", out.relative_to(ROOT))

def free_form(fid):
    f = FREE[fid]
    return f"""<form class="card-form" method="post" action="/api/free-cards/" data-card="{fid}" aria-labelledby="t-{fid}">
<h3 id="t-{fid}">{f['title']}</h3><p class="small">{f['blurb']}</p>
<label for="email-{fid}">Email</label><input id="email-{fid}" type="email" name="email" required autocomplete="email" maxlength="254" inputmode="email">
<fieldset><legend>Size</legend><label><input type="radio" name="format" value="phone" checked> Phone</label><label><input type="radio" name="format" value="a4"> A4</label><label><input type="radio" name="format" value="letter"> US Letter</label></fieldset>
<label class="consent"><input type="checkbox" name="consent" value="yes"> Send me occasional best man tips and offers</label>
<p class="hp"><label>Company <input name="company" tabindex="-1" autocomplete="off"></label></p>
<input type="hidden" name="card" value="{fid}">
<button class="btn" type="submit">Get it free</button><p class="status" data-status role="status"></p></form>"""

# ----------------------------------------------------------------- pages
def home():
    routes = [("Wedding this week?", "Nothing written yet? The 60-minute speech gets you a short, warm speech tonight.", "/free/#sample-speech", "Get the free 60-minute speech"),
              ("Just been asked?", "Congratulations. Here’s what the job really is, and what to do first.", "/kits/duties/", "See the Duties Kit"),
              ("Planning the stag do?", "Get everyone in, everyone paid and a night he’d have planned himself.", "/kits/playbook/", "See the Stag Playbook")]
    r = "".join(f'<a class="route3" href="{h}"><span class="when">{w}</span><p>{d}</p><span class="go">{g} →</span></a>' for w, d, h, g in routes)
    cards = "".join(f'<a class="kitcard" href="{KITS[k]["path"]}"><div class="art">{img(k.replace("playbook","stag")+"-cover", KITS[k]["name"])}</div><div class="body"><span class="eyebrow">{KITS[k]["tag"]}</span><h3>{KITS[k]["name"]}</h3><p class="price">£{KITS[k]["price"]}</p><p>{KITS[k]["oneliner"]}</p><span class="more">Look inside →</span></div></a>' for k in ORDER)
    strip = [("speech-routes", "Pick your route"), ("speech-sample", "Five sample speeches, annotated"), ("speech-edit", "A first draft, edited"),
             ("duties-morning", "The wedding morning"), ("duties-wrong", "When it goes wrong"), ("stag-plans", "Five ready-made plans"), ("stag-bingo", "Ten games for the stag do")]
    s = "".join(f"<figure>{img(n, c)}<figcaption>{c}</figcaption></figure>" for n, c in strip)
    faqs = [("What do I get?", "Instant downloads: a guide to read, printables to use, and Word and Excel files you can edit. Every guide comes as a phone edition and in A4 and US Letter."),
            ("Is it just templates?", "No. Each kit is a proper guide with real substance: five complete sample speeches, 20 fixes for when things go wrong on the day, ten stag do games and more."),
            ("Which kit do I need?", "The speech worries most best men, so start with The Speech Kit. If you want all of it handled, The Best Man Set is all three for £19.99."),
            ("What if it doesn’t help?", "Email hello@bestmanbackup.com within 14 days of buying and we’ll refund you. No quibbles."),
            ("UK or US?", "Both. Written for UK weddings, with US Letter editions that use US terms, including a bachelor party edition of the Stag Playbook.")]
    body = f"""
<section class="hero1"><div class="copy"><span class="eyebrow">For the best man</span><h1>Be the best man he’ll never forget.</h1><p class="lede">The speech, the duties and the stag do. Everything you need, from the day he asks to the last song.</p><div class="btns">{buy("bundle","Get the Best Man Set · £19.99")}<a class="btn ghost" href="/free/">Try it free</a></div><p class="trustline">{TRUST}</p></div><div class="photo" role="img" aria-label="A best man slips speech cards into his jacket pocket" style="background-image:url(/assets/v1/photo-speech.webp)"></div></section>
<section class="sec"><div class="in"><span class="eyebrow">Where are you up to?</span><h2>Start with the job in front of you.</h2><div class="routes3">{r}</div></div></section>
<section class="sec navy"><div class="in setfeat"><div class="covers">{img("speech-cover","The Speech Kit")}{img("set-cover","The Best Man Set")}{img("duties-cover","The Duties Kit")}</div><div><span class="eyebrow">Best value</span><h2>The Best Man Set.</h2><p class="lede">All three kits. The words, the jobs and the celebration, all of it handled.</p><ul class="ticks"><li>The Speech Kit: five sample speeches, 40 lines and a 60-minute route</li><li>The Duties Kit: the countdown, the morning and 20 fixes</li><li>The Stag Playbook: five plans, ten games and a money tracker</li><li>Phone, A4 and US Letter editions of everything</li></ul><p class="price">£19.99</p><p class="was">Worth £34.97 separately. Save £14.98.</p><div class="btns">{buy("bundle","Get the Best Man Set · £19.99","btn gold")}<a class="btn ghost" href="/gift/">Give it as a gift</a></div></div></div></section>
<section class="sec"><div class="in"><span class="eyebrow">The kits</span><h2>Or just the one you need.</h2><div class="kits4">{cards}</div></div></section>
<section class="sec tint"><div class="in"><span class="eyebrow">Look inside</span><h2>Real pages, not promises.</h2><p class="lede">Every kit is a proper guide in plain English, with real substance on every page.</p><div class="strip">{s}</div></div></section>
<section class="sec"><div class="in phonewrap"><div><span class="eyebrow">Made for your phone</span><h2>Read it on the train. Print it for the day.</h2><p class="lede">Every guide comes as a phone edition: one column, big text, with chapter bookmarks that take you straight to the bit you need. A4 and US Letter editions are included for printing.</p></div><div class="phones"><div class="phone">{img("phone-start","Phone edition: the start page")}</div><div class="phone">{img("phone-sample","Phone edition: a sample speech")}</div></div></div></section>
<section class="sec navy"><div class="in promise"><p class="big">If the kit doesn’t help you, we’ll refund you. Email us within 14 days of buying it. No quibbles.</p><a class="btn gold" href="/kits/">Find your kit</a></div></section>
<section class="sec"><div class="in" style="max-width:820px"><span class="eyebrow">Questions</span><h2>Before you buy.</h2>{faq_html(faqs)}</div></section>"""
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "Best Man Backup", "url": SITE + "/", "logo": SITE + "/assets/og-card.png", "sameAs": ["https://www.instagram.com/bestmanbackup/"]}
    page("/", "Best Man Speech, Duties and Stag Do Kits | Best Man Backup", "Best man kits for the speech, the duties and the stag do. Five sample speeches, a 60-minute speech route, ten stag games. Phone, A4 and US Letter. Try it free.", body, CHECKOUT + "\n" + ld(org) + "\n" + ld(faq_ld(faqs)))

def collection():
    cards = "".join(f'<a class="kitcard" href="{KITS[k]["path"]}"><div class="art">{img(k.replace("playbook","stag")+"-cover", KITS[k]["name"])}</div><div class="body"><span class="eyebrow">{KITS[k]["tag"]}</span><h3>{KITS[k]["name"]}</h3><p class="price">£{KITS[k]["price"]}</p><p>{KITS[k]["oneliner"]}</p><span class="more">Look inside →</span></div></a>' for k in ORDER)
    b = KITS["bundle"]
    body = f"""<section class="sec"><div class="in"><p class="crumbs"><a href="/">Home</a> / Kits</p><span class="eyebrow">The kits</span><h1>Everything a best man needs.</h1><p class="lede">Three kits, one job each. Or all three together in The Best Man Set.</p></div></section>
<section class="sec navy" style="padding-top:3rem"><div class="in setfeat"><div class="covers">{img("speech-cover","The Speech Kit")}{img("set-cover","The Best Man Set")}{img("stag-cover","The Stag Playbook")}</div><div><span class="eyebrow">Best value</span><h2>{b['name']}.</h2><p class="lede">{b['oneliner']}</p><p class="price">£{b['price']}</p><p class="was">Worth £34.97 separately. Save £14.98.</p><div class="btns">{buy("bundle","Get the Best Man Set · £19.99","btn gold")}<a class="btn ghost" href="/kits/bundle/">Look inside</a></div></div></div></section>
<section class="sec"><div class="in"><div class="kits4">{cards}</div><p class="trustline" style="text-align:center;margin-top:2rem">{TRUST}</p></div></section>"""
    page("/kits/", "Best Man Kits: Speech, Duties and Stag Do | Best Man Backup", "The Speech Kit, The Duties Kit, The Stag Playbook and The Best Man Set. Instant downloads in phone, A4 and US Letter editions.", body, CHECKOUT)

def kit_page(kid):
    k = KITS[kid]
    g = k["gallery"]
    thumbs = "".join(f'<a href="#look-inside" aria-label="{html.escape(c)}">{img(n, c)}</a>' for n, c in g[1:5])
    strip = "".join(f"<figure>{img(n, c)}<figcaption>{c}</figcaption></figure>" for n, c in g)
    gets = "".join(f"<li>{html.escape(x)}</li>" for x in k["gets"])
    free = ""
    if k["free"]:
        f = FREE[k["free"]]
        free = f'<section class="sec tint"><div class="in tryfree"><div><span class="eyebrow">Try it free</span><h2>{f["title"]}.</h2><p class="lede">{f["blurb"]} A real chapter from the kit, free.</p></div><div class="freecard">{free_form(k["free"])}</div></div></section>'
    upsell = "" if kid == "bundle" else f'<section class="sec navy"><div class="in promise"><p class="big">Get all three kits for £19.99 in The Best Man Set. Worth £34.97.</p>{buy("bundle","Get the Best Man Set · £19.99","btn gold")}</div></section>'
    others = "".join(f'<a class="kitcard" href="{KITS[o]["path"]}"><div class="body"><span class="eyebrow">{KITS[o]["tag"]}</span><h3>{KITS[o]["name"]}</h3><p class="price">£{KITS[o]["price"]}</p><p>{KITS[o]["oneliner"]}</p><span class="more">Look inside →</span></div></a>' for o in ORDER if o != kid)
    body = f"""<div class="in"><p class="crumbs"><a href="/">Home</a> / <a href="/kits/">Kits</a> / {k['name']}</p>
<section class="kithero"><div class="gallery"><div class="main">{img(g[0][0], g[0][1])}</div><div class="thumbs">{thumbs}</div></div>
<div class="kitoffer"><span class="eyebrow">{k['tag']}</span><h1>{k['name']}</h1><p class="lede" style="font-family:Roman,Georgia,serif;font-style:italic;color:var(--ink)">{k['promise']}</p><p>{k['lede']}</p><p class="price">£{k['price']}</p><div class="btns" style="margin-top:.6rem">{buy(kid)}</div><p class="trustline">{TRUST} · Secure Stripe checkout</p><div class="formats"><span>PHONE EDITION</span><span>A4</span><span>US LETTER</span><span>WORD</span>{"<span>EXCEL</span>" if kid in ("playbook","bundle") else ""}</div><h3 style="margin-top:2rem">What you get</h3><ul class="ticks">{gets}</ul><p class="small">{k['who']}</p></div></section></div>
<section class="sec tint" id="look-inside"><div class="in"><span class="eyebrow">Look inside</span><h2>Real pages from the kit.</h2><div class="strip">{strip}</div></div></section>
{free}{upsell}
<section class="sec"><div class="in" style="max-width:820px"><span class="eyebrow">Questions</span><h2>Before you buy.</h2>{faq_html(k['faq'] + [("How do I get the files?", "Straight after payment, the thank-you page gives you a private download link. If anything goes wrong, email hello@bestmanbackup.com and we’ll sort it.")])}</div></section>
<section class="sec tint"><div class="in"><span class="eyebrow">The other kits</span><h2>Everything else he needs from you.</h2><div class="kits4">{others}</div></div></section>
<div class="buybar"><b>£{k['price']}</b><span style="font-size:.85rem;flex:1">{k['name']}</span>{buy(kid, "Buy now", "btn")}</div>"""
    prod = {"@context": "https://schema.org", "@type": "Product", "name": k["name"], "description": k["oneliner"], "image": f"{SITE}/assets/v1/{g[0][0]}.webp",
            "brand": {"@type": "Brand", "name": "Best Man Backup"},
            "offers": {"@type": "Offer", "price": k["price"], "priceCurrency": "GBP", "availability": "https://schema.org/InStock", "url": SITE + k["path"]}}
    extra = CHECKOUT + "\n" + ld(prod) + "\n" + ld(faq_ld(k["faq"])) + ('\n<script defer src="/assets/free-cards.js"></script>' if k["free"] else "")
    page(k["path"], f"{k['name']} | Best Man Backup", f"{k['name']} (£{k['price']}): {k['oneliner']}", body, extra, bodycls="haskit")

def free_page():
    cards = "".join(f'<div class="freecard" id="{fid}"><div class="art">{img(f["img"], f["title"])}</div>{free_form(fid)}</div>' for fid, f in FREE.items())
    body = f"""<section class="sec"><div class="in"><p class="crumbs"><a href="/">Home</a> / Free samples</p><span class="eyebrow">Free samples</span><h1>Try a real chapter, free.</h1><p class="lede">One free sample from each kit. Pick your size, enter your email and it downloads straight away. No spam: tick the box only if you want the odd tip.</p><div class="free3">{cards}</div><p class="trustline" style="margin-top:2rem">Want everything? <a href="/kits/bundle/">The Best Man Set</a> is all three kits for £19.99.</p></div></section>"""
    page("/free/", "Free Best Man Samples: Speech, Duties and Stag Do | Best Man Backup", "Three free samples: the 60-minute best man speech, the wedding morning hour by hour, and the stag do starter. Phone, A4 and US Letter.", body, '<script defer src="/assets/free-cards.js"></script>')

def gift_page():
    body = f"""<section class="hero1"><div class="copy"><span class="eyebrow">For the groom</span><h1>Asking him to be best man? Give him backup.</h1><p class="lede">The most useful “will you be my best man?” gift there is: the speech, the duties and the stag do, all handled. He’ll thank you at the reception.</p><div class="btns">{buy("bundle","Give the Best Man Set · £19.99")}</div><p class="trustline">{TRUST}</p></div><div class="photo" role="img" aria-label="A navy suit pocket with a buttonhole and cards" style="background-image:url(/assets/v1/photo-set.webp)"></div></section>
<section class="sec"><div class="in"><span class="eyebrow">How it works</span><h2>Three steps. Two minutes.</h2><div class="routes3"><div class="route3"><span class="when">1. Buy the Set</span><p>Secure checkout. The download link appears straight away.</p></div><div class="route3"><span class="when">2. Send it, or print it</span><p>Forward him the files, or print the one-page Start Here and put it inside his card.</p></div><div class="route3"><span class="when">3. Ask the question</span><p>He says yes. He’s already got everything he needs to do it properly.</p></div></div></div></section>
<section class="sec navy"><div class="in promise"><p class="big">If it doesn’t help him, we’ll refund you. Email us within 14 days. No quibbles.</p>{buy("bundle","Give the Best Man Set · £19.99","btn gold")}</div></section>"""
    page("/gift/", "Will You Be My Best Man Gift | Best Man Backup", "The best “will you be my best man?” gift: The Best Man Set, with the speech, the duties and the stag do all handled. Instant download, £19.99.", body, CHECKOUT)

# ----------------------------------------------------------------- re-skin everything else
GUIDE_CTA = {
    "speech": "The Speech Kit: five complete sample speeches, 40 openers and toasts, a 60-minute emergency route, cue cards and a Speech Builder. Phone, A4 and US Letter.",
    "duties": "The Duties Kit: the wedding morning hour by hour, 20 things that go wrong and the fix, a planner, an ushers’ brief and pocket cards. Phone, A4 and US Letter.",
    "playbook": "The Stag Playbook: five ready-made plans, group chat messages that get people to pay, ten games and a money tracker. UK and US editions.",
}
NEW = {"index.html", "kits/index.html", "kits/speech/index.html", "kits/duties/index.html", "kits/playbook/index.html", "kits/bundle/index.html", "free/index.html", "gift/index.html"}

def reskin():
    n = 0
    for f in ROOT.rglob("*.html"):
        rel = f.relative_to(ROOT).as_posix()
        if rel in NEW or rel.startswith(("node_modules/", "tests/", "social/", "seo/", "freebies/")):
            continue
        s = f.read_text()
        o = s
        s = re.sub(r'<a class="skip"[^>]*>Skip to content</a>\s*<header>.*?</header>', HEADER, s, count=1, flags=re.S)
        s = re.sub(r'<header>.*?</header>', HEADER.split("</a>", 1)[1] if "<a class=\"skip\"" in s else HEADER, s, count=1, flags=re.S)
        s = re.sub(r'<footer>.*?</footer>', FOOTER, s, count=1, flags=re.S)
        if '/v1.css' not in s:
            s = s.replace('<link rel="stylesheet" href="/style.css">', '<link rel="stylesheet" href="/style.css">\n<link rel="stylesheet" href="/v1.css">', 1)
        # guide kit boxes: version 1.0 descriptions
        def fix_cta(m):
            block = m.group(0)
            prod = re.search(r'data-product="(speech|duties|playbook)"', block)
            if not prod:
                return block
            return re.sub(r'(<p class="eyebrow">[^<]*</p><p>)(The (?:Speech|Duties) Kit|The Stag Playbook)[^<]*(</p>)', lambda x: x.group(1) + GUIDE_CTA[prod.group(1)] + x.group(3), block, count=1)
        s = re.sub(r'<aside class="kit-cta[^"]*".*?</aside>', fix_cta, s, flags=re.S)
        s = s.replace("<span class=\"free-badge\">Free</span>", "")
        if s != o:
            f.write_text(s); n += 1
    print("re-skinned", n, "pages")

def sitemap():
    p = ROOT / "sitemap.xml"; s = p.read_text()
    for path in ("/free/", "/gift/"):
        if f"{SITE}{path}<" not in s:
            s = s.replace("</urlset>", f"  <url><loc>{SITE}{path}</loc></url>\n</urlset>")
    p.write_text(s)

if __name__ == "__main__":
    home(); collection()
    for k in KITS: kit_page(k)
    free_page(); gift_page(); reskin(); sitemap()
