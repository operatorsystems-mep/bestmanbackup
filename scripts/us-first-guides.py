#!/usr/bin/env python3
"""US-first pass for the 50 guides. Never changes slugs, folders or canonicals."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ROOT / "guides"

UK_ONLY = {"cheap-stag-do-ideas", "stag-do-destinations"}

FIX_FIRST = {
    "how-to-write-a-best-man-speech": {
        "title": "How to Write a Best Man Speech: Step-by-Step Guide",
        "description": "A step-by-step guide to writing a best man speech: collect stories, build the structure, cut it to time and rehearse, plus sample opening lines and toasts.",
    },
    "best-man-toast": {
        "title": "Best Man Toast: Short, Funny and Heartfelt Examples",
        "description": "A best man toast asks the room to raise a glass to the couple. Short, funny and heartfelt examples, a simple four-line formula, and how to deliver it well.",
        "h1": "Best man toast: short, funny and heartfelt examples",
    },
    "funny-best-man-speech": {
        "title": "Funny Best Man Speech: How to Get Laughs (Full Example)",
    },
    "best-man-duties-checklist": {
        "title": "Best Man Duties Checklist: Before, During and After",
        "description": "Best man duties checklist: before, on the day and after. Support the groom, plan the bachelor party, mind the rings, give the speech and return the suits.",
    },
    "bachelor-party-checklist": {
        "description": "A bachelor party checklist for the best man: talk to the groom, set a budget, lock dates, book in order, collect money and run the weekend.",
    },
    "how-to-plan-a-stag-do": {
        "title": "How to Plan a Bachelor Party: Best Man's Step-by-Step Guide",
        "description": "How to plan a bachelor party step by step: agree it with the groom, pick the date, set a budget, choose the format, book in order and collect the money.",
        "h1": "How to plan a bachelor party",
    },
    "stag-do-budget": {
        "title": "Bachelor Party Budget: Set It and Collect the Money",
        "description": "How to set a bachelor party budget per person, collect money from the group and cover the groom fairly, with a fill-in budget table and cost-split tips.",
        "h1": "Bachelor party budget: how to set it and collect the money",
    },
}

STANDARD_META = {
    "asked-to-be-best-man": "Just asked to be best man? What to say yes to, the first questions to ask the groom, and a simple 30-day starter plan for duties, bachelor party and speech.",
    "best-man-checklist-week-before": "A best man checklist for the week before the wedding: speech, rings, outfits, travel, rehearsal and a calm day-before plan, in US English with UK notes.",
    "best-man-duties-timeline": "A month-by-month best man timeline: when to plan the bachelor party, sort outfits, write the speech and confirm the wedding-day jobs, plus a short-notice version.",
    "best-man-gift-ideas": "Best man gift ideas for the groom, from the groomsmen: what to buy, when to give it, budget ranges and thank-you gifts the other way round.",
    "best-man-outfit": "Best man outfit guide: match the groom without upstaging him, tuxedo vs suit vs black tie, rental timings, fittings and a day-of checklist.",
    "best-man-speech-cue-cards": "How to make best man speech cue cards: one card per section, large type, exact punchlines and toast, how to practice with them, and how they link to the Speech Kit.",
    "best-man-speech-for-a-best-friend": "How to write a best man speech for a best friend: childhood friends and friends you met later, stories to use, and one full example you can personalize.",
    "best-man-speech-nerves": "Practical ways to handle best man speech nerves: how to practice, what to do on the day, using cue cards, and what to do if you lose your place.",
    "best-man-speech-thanking-parents": "How a best man thanks parents and hosts in a wedding speech: who to name, sample lines, and what to skip.",
    "best-man-speech-without-notes": "How to give a best man speech without notes: chunk-and-anchor memory, what to memorize exactly, how to recover if you blank, and when cue cards are still smarter.",
    "best-mans-job": "The best man's job is to look after the groom: the bachelor party, the rings if asked, the speech and the problems on the day. What is yours, and what is not.",
    "heartfelt-best-man-speech": "How to write a heartfelt best man speech: find one true story, balance warmth with light humor, practice the emotional lines, with a full original example.",
    "how-long-should-a-best-man-speech-be": "How long should a best man speech be? Usually 3 to 5 minutes (about 390 to 650 words). Five to seven is fine for a main speaker. Word counts inside.",
    "non-drinking-stag-do-ideas": "15 non-drinking bachelor party ideas, from a day out to a weekend, plus how to plan a mixed group so nobody is left out. No pressure and no lectures.",
    "stag-do-games": "Bachelor party games that work with or without a drink: 12 ideas, from a groom quiz to awards, plus a running order for the night.",
    "wedding-speech-order": "Wedding speech order: who speaks when, modern variations, US toasts, and how long each speech should run.",
    "what-does-the-best-man-pay-for": "Does the best man pay for his suit? Who covers the bachelor party, travel and the gift, what the couple usually pays for in the US and UK, and how to raise it.",
    "what-not-to-say-in-a-best-man-speech": "What not to say in a best man speech: exes, sex, bachelor party stories, in-jokes, digs at the partner and money. Why each one backfires and what to say instead.",
}

STANDARD_TITLES = {
    "best-man-duties-timeline": "Best Man Timeline: Month by Month Before the Wedding",
    "best-man-speech-for-a-best-friend": "Best Man Speech for a Best Friend: How to Write It",
    "best-man-speech-for-a-brother": "Best Man Speech for a Brother: How to Write It",
    "best-man-speech-for-a-colleague": "Best Man Speech for a Colleague: Work Friend to Toast",
    "non-drinking-stag-do-ideas": "Non-Drinking Bachelor Party Ideas: 15 Plans for Everyone",
    "stag-do-games": "Bachelor Party Games: 12 Ideas With or Without Drink",
    "what-does-the-best-man-pay-for": "What Does the Best Man Pay For? Suit, Party and Gift",
    "what-not-to-say-in-a-best-man-speech": "What Not to Say in a Best Man Speech",
    "heartfelt-best-man-speech": "Heartfelt Best Man Speech: Sincere Without Cringe",
}

UK_NOTES = {
    "cheap-stag-do-ideas": (
        '<p class="guide-about">This guide is written for UK stag weekends. '
        "Planning a US bachelor party? Start with the "
        '<a href="/guides/bachelor-party-checklist/">bachelor party checklist</a> '
        "and the Bachelor Party Playbook.</p>"
    ),
    "stag-do-destinations": (
        '<p class="guide-about">This guide covers UK and European stag destinations. '
        "US bachelor parties often stay closer to home; the planning steps still apply. "
        'See the <a href="/guides/how-to-plan-a-stag-do/">bachelor party planning guide</a>.</p>'
    ),
}

SPELLING = [
    (r"\borganising\b", "organizing"),
    (r"\borganised\b", "organized"),
    (r"\borganises\b", "organizes"),
    (r"\borganise\b", "organize"),
    (r"\bpractising\b", "practicing"),
    (r"\bpractised\b", "practiced"),
    (r"\bpractise\b", "practice"),
    (r"\bapologising\b", "apologizing"),
    (r"\bapologise\b", "apologize"),
    (r"\bprioritise\b", "prioritize"),
    (r"\bfinalise\b", "finalize"),
    (r"\bsummarises\b", "summarizes"),
    (r"\bsummarised\b", "summarized"),
    (r"\bsummarise\b", "summarize"),
    (r"\brecognises\b", "recognizes"),
    (r"\brecognise\b", "recognize"),
    (r"\bpersonalise\b", "personalize"),
    (r"\bpersonalised\b", "personalized"),
    (r"\bmemorise\b", "memorize"),
    (r"\brealise\b", "realize"),
    (r"\brealises\b", "realizes"),
    (r"\brealised\b", "realized"),
    (r"\bhumourless\b", "humorless"),
    (r"\bhumour\b", "humor"),
    (r"\bhonoured\b", "honored"),
    (r"\bhonour\b", "honor"),
    (r"\bcoloured\b", "colored"),
    (r"\bcolour\b", "color"),
    (r"\bneighbours\b", "neighbors"),
    (r"\bneighbour\b", "neighbor"),
    (r"\bbehaviour\b", "behavior"),
    (r"\bgrey\b", "gray"),
    (r"\bcentre\b", "center"),
    (r"\btravelling\b", "traveling"),
    (r"\btravelled\b", "traveled"),
    (r"\btravellers\b", "travelers"),
    (r"\bprogramme\b", "program"),
    (r"\bprogrammes\b", "programs"),
    (r"\blicence\b", "license"),
    (r"\bdefence\b", "defense"),
    (r"\bwhilst\b", "while"),
    (r"\bfavourite\b", "favorite"),
]

TERM_REPLACEMENTS = [
    ("orders of service", "programs"),
    ("order of service", "program"),
    ("wedding breakfast", "reception"),
    ("ushers' brief", "groomsmen brief"),
    ("ushers’ brief", "groomsmen brief"),
    ("Ushers' Brief", "Groomsmen Brief"),
    ("Ushers’ Brief", "Groomsmen Brief"),
    ("captain the ushers", "lead the groomsmen"),
    ("the ushers", "the groomsmen"),
    ("The ushers", "The groomsmen"),
    ("ushers", "groomsmen"),
    ("Ushers", "Groomsmen"),
    ("an usher", "a groomsman"),
    ("An usher", "A groomsman"),
    ("toilets", "restrooms"),
    ("waistcoat", "vest"),
    ("trousers", "pants"),
    ("trainers", "sneakers"),
    ("car park", "parking lot"),
    ("fancy dress", "costume"),
    ("bank holidays", "holiday weekends"),
    ("bank holiday", "holiday weekend"),
    ("best mates", "best friends"),
    ("best mate", "best friend"),
    ("mates", "friends"),
    ("mum", "mom"),
    ("Mum", "Mom"),
]

STAG_REPLACEMENTS = [
    ("The Stag Playbook", "The Bachelor Party Playbook"),
    ("the Stag Playbook", "the Bachelor Party Playbook"),
    ("Stag Playbook", "Bachelor Party Playbook"),
    ("stag do starter", "bachelor party starter"),
    ("Stag do", "Bachelor party"),
    ("stag dos", "bachelor parties"),
    ("Stag dos", "Bachelor parties"),
    ("stag do", "bachelor party"),
    ("Stag Do", "Bachelor Party"),
    ("a stag night", "a bachelor party"),
    ("stag night", "bachelor party"),
]


def split_keep_urls(html: str) -> list[tuple[str, bool]]:
    parts: list[tuple[str, bool]] = []
    last = 0
    for match in re.finditer(r"<[^>]+>", html):
        if match.start() > last:
            parts.append((html[last : match.start()], False))
        parts.append((match.group(0), True))
        last = match.end()
    if last < len(html):
        parts.append((html[last:], False))
    return parts


def preserve_case(original: str, replacement: str) -> str:
    if original.isupper():
        return replacement.upper()
    if original[:1].isupper():
        return replacement[:1].upper() + replacement[1:]
    return replacement


def apply_text(text: str, uk_only: bool) -> str:
    held: list[str] = []

    def hold(match: re.Match[str]) -> str:
        held.append(match.group(0))
        return f"@@HOLD{len(held) - 1}@@"

    text = re.sub(r"https://bestmanbackup\.com/guides/[a-z0-9-]+/", hold, text)
    text = re.sub(r"/guides/[a-z0-9-]+/", hold, text)
    text = re.sub(r"/downloads/(?:letter/)?[a-z0-9-]+-checklist\.pdf", hold, text)

    for pattern, repl in SPELLING:
        text = re.sub(pattern, lambda m, r=repl: preserve_case(m.group(0), r), text, flags=re.I)
    if uk_only:
        return text
    for old, new in TERM_REPLACEMENTS:
        text = text.replace(old, new)
    for old, new in STAG_REPLACEMENTS:
        text = text.replace(old, new)
    # Remaining standalone "stag" in convertible guides.
    text = re.sub(r"\bstag\b", "bachelor party", text)
    text = re.sub(r"\bStag\b", "Bachelor party", text)
    text = text.replace("bachelor party party", "bachelor party")
    text = text.replace("Bachelor party party", "Bachelor party")
    for i, value in enumerate(held):
        text = text.replace(f"@@HOLD{i}@@", value)
    return text


def localize_visible(html: str, uk_only: bool) -> str:
    out = []
    for chunk, is_tag in split_keep_urls(html):
        if is_tag:
            # Localize human-readable attributes only.
            def attr_sub(match: re.Match[str]) -> str:
                name, quote, value = match.group(1), match.group(2), match.group(3)
                if name.lower() in {"href", "src", "id", "canonical", "action", "content"} and (
                    value.startswith("/") or value.startswith("http") or name.lower() in {"id", "canonical"}
                ):
                    return match.group(0)
                if name.lower() in {"href", "src", "id", "action"}:
                    return match.group(0)
                return f"{name}={quote}{apply_text(value, uk_only)}{quote}"

            chunk = re.sub(
                r'\b(alt|aria-label|title|placeholder|content)=([\'"])(.*?)\2',
                attr_sub,
                chunk,
            )
            out.append(chunk)
        else:
            out.append(apply_text(chunk, uk_only))
    return "".join(out)


def set_title_meta(html: str, title: str | None, description: str | None) -> str:
    if title:
        html = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html, count=1, flags=re.S)
        html = re.sub(
            r'(<meta property="og:title" content=")[^"]*(">)',
            rf"\1{title}\2",
            html,
            count=1,
        )
    if description:
        html = re.sub(
            r'(<meta name="description" content=")[^"]*(">)',
            rf"\1{description}\2",
            html,
            count=1,
        )
        html = re.sub(
            r'(<meta property="og:description" content=")[^"]*(">)',
            rf"\1{description}\2",
            html,
            count=1,
        )
        html = re.sub(
            r'("description": ")[^"]*(")',
            rf"\1{description}\2",
            html,
            count=1,
        )
    return html


def set_h1(html: str, h1: str | None) -> str:
    if not h1:
        return html
    html = re.sub(r"<h1>.*?</h1>", f"<h1>{h1}</h1>", html, count=1, flags=re.S)
    html = re.sub(r'("headline": ")[^"]*(")', rf"\1{h1}\2", html, count=1)
    html = re.sub(
        r'("name": ")[^"]*(", "item": "https://bestmanbackup.com/guides/)',
        rf"\1{h1}\2",
        html,
        count=1,
    )
    return html


def update_cta(html: str, slug: str) -> str:
    html = html.replace("FOR THIS JOB · £14.99", 'FOR THIS JOB · <span data-price="speech">$14.99</span>')
    html = html.replace("FOR THIS JOB · £9.99", 'FOR THIS JOB · <span data-price="duties">$9.99</span>')
    # Playbook guides also used £9.99; duties replacement above may have caught them.
    # Fix playbook CTA prices after the fact by kit mapping.
    html = html.replace("an ushers’ brief", "a groomsmen brief")
    html = html.replace("an ushers' brief", "a groomsmen brief")
    html = html.replace("UK and US editions", "US Letter and A4 editions")
    html = html.replace("Phone, A4 and US Letter", "Phone, US Letter and A4")
    html = html.replace("The Stag Playbook", "The Bachelor Party Playbook")
    html = html.replace("Get The Stag Playbook", "Get The Bachelor Party Playbook")
    html = html.replace("→ The Stag Playbook · £9.99", '→ The Bachelor Party Playbook · <span data-price="playbook">$9.99</span>')
    html = html.replace("→ The Speech Kit · £14.99", '→ The Speech Kit · <span data-price="speech">$14.99</span>')
    html = html.replace("→ The Duties Kit · £9.99", '→ The Duties Kit · <span data-price="duties">$9.99</span>')
    html = html.replace("Get The Speech Kit · £14.99", 'Get The Speech Kit · <span data-price="speech">$14.99</span>')
    html = html.replace("Get The Duties Kit · £9.99", 'Get The Duties Kit · <span data-price="duties">$9.99</span>')
    html = html.replace(
        "Get The Bachelor Party Playbook · £9.99",
        'Get The Bachelor Party Playbook · <span data-price="playbook">$9.99</span>',
    )
    html = html.replace(
        "Get all three · The Best Man Set · £19.99",
        'Get all three · The Best Man Set · <span data-price="bundle">$19.99</span>',
    )
    html = html.replace(
        "Worth £34.97 separately, save £14.98.",
        'Worth <span data-worth>$34.97</span> separately, save <span data-save>$14.98</span>.',
    )
    html = html.replace("Free stag card sign-up", "Free bachelor party card sign-up")
    # Playbook-led guides: top CTA still says duties price if both kits are £9.99.
    if slug in {
        "bachelor-party-checklist",
        "cheap-stag-do-ideas",
        "how-to-plan-a-stag-do",
        "non-drinking-stag-do-ideas",
        "stag-do-budget",
        "stag-do-destinations",
        "stag-do-games",
    }:
        html = html.replace(
            'FOR THIS JOB · <span data-price="duties">$9.99</span>',
            'FOR THIS JOB · <span data-price="playbook">$9.99</span>',
            1,
        )
        html = html.replace('aria-label="The Duties Kit"', 'aria-label="The Bachelor Party Playbook"', 1)
    return html


def update_free_download(html: str, slug: str) -> str:
    a4 = f'/downloads/{slug}-checklist.pdf'
    letter = f'/downloads/letter/{slug}-checklist.pdf'
    old = (
        f'<a class="button" href="{a4}" download>Get the free printable checklist (PDF)</a> '
        f'<a class="pdf-letter" href="{letter}" download>US Letter</a>'
    )
    new = (
        f'<a class="button" href="{letter}" download>Get the free US Letter checklist (PDF)</a> '
        f'<a class="pdf-letter" href="{a4}" download>A4</a>'
    )
    return html.replace(old, new)


def add_uk_note(html: str, slug: str) -> str:
    note = UK_NOTES.get(slug)
    if not note or note in html:
        return html
    return html.replace('<div class="answer">', note + '\n<div class="answer">', 1)


def process(slug: str, html: str) -> str:
    canonical = f'https://bestmanbackup.com/guides/{slug}/'
    if canonical not in html:
        raise SystemExit(f"{slug}: canonical missing or changed")
    uk_only = slug in UK_ONLY
    html = update_cta(html, slug)
    html = update_free_download(html, slug)
    spec = FIX_FIRST.get(slug, {})
    title = spec.get("title") or STANDARD_TITLES.get(slug)
    description = spec.get("description") or STANDARD_META.get(slug)
    html = set_title_meta(html, title, description)
    html = set_h1(html, spec.get("h1"))
    html = localize_visible(html, uk_only=uk_only)
    html = add_uk_note(html, slug)
    if f'rel="canonical" href="{canonical}"' not in html and f"rel=\"canonical\" href=\"{canonical}\"" not in html:
        # Keep whichever quoting the file uses.
        if canonical not in html:
            raise SystemExit(f"{slug}: canonical lost")
    return html


def main() -> None:
    pages = sorted(p for p in GUIDES.iterdir() if (p / "index.html").is_file())
    if len(pages) != 50:
        raise SystemExit(f"expected 50 guides, found {len(pages)}")
    for page in pages:
        path = page / "index.html"
        original = path.read_text(encoding="utf-8")
        updated = process(page.name, original)
        path.write_text(updated, encoding="utf-8")
        print(page.name)


if __name__ == "__main__":
    main()
