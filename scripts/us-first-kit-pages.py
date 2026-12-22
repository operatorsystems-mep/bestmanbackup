#!/usr/bin/env python3
"""US-first copy, USD prices and JSON-LD on the four kit pages, kits hub, gift, thank-you."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def write(rel: str, html: str) -> None:
    (ROOT / rel).write_text(html, encoding="utf-8")
    print(rel)


def patch(rel: str, replacements: list[tuple[str, str]]) -> None:
    path = ROOT / rel
    html = path.read_text(encoding="utf-8")
    for old, new in replacements:
        if old not in html:
            print(f"MISSING in {rel}: {old[:80]!r}")
        html = html.replace(old, new)
    path.write_text(html, encoding="utf-8")
    print(rel)


def main() -> None:
    patch(
        "kits/speech/index.html",
        [
            (
                'content="The Speech Kit (£14.99): Write a five-minute speech that sounds like you, gets real laughs and ends with a toast people stand up for."',
                'content="The Speech Kit ($14.99): Write a toast that sounds like you, gets real laughs and ends with the room on its feet."',
            ),
            ('"priceCurrency": "GBP"', '"priceCurrency": "USD"'),
            (
                "Both. It’s written for UK weddings, and the US Letter edition uses US terms and covers the rehearsal dinner toast.",
                "Both. This page shows the US edition, with US Letter printables and US terms, including the rehearsal dinner toast. UK buyers can switch with the US / UK toggle.",
            ),
            ('<p class="price">£14.99</p>', '<p class="price" data-price="speech">$14.99</p>'),
            (
                'aria-label="Buy The Speech Kit · £14.99">Buy The Speech Kit · £14.99',
                'aria-label="Buy The Speech Kit · $14.99">Buy The Speech Kit · <span data-price="speech">$14.99</span>',
            ),
            (
                "Get all three kits for £19.99 in The Best Man Set. Worth £34.97.",
                'Get all three kits for <span data-price="bundle">$19.99</span> in The Complete Best Man Set. Worth <span data-worth>$34.97</span>.',
            ),
            (
                'aria-label="Get the Best Man Set · £19.99">Get the Best Man Set · £19.99',
                'aria-label="Get the Complete Best Man Set · $19.99">Get the Complete Best Man Set · <span data-price="bundle">$19.99</span>',
            ),
            (
                '<h3>The Stag Playbook</h3><p class="price">£9.99</p><p>A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown.</p>',
                '<h3 data-copy-us="The Bachelor Party Playbook" data-copy-uk="The Stag Playbook">The Bachelor Party Playbook</h3><p class="price" data-price="playbook">$9.99</p><p data-copy-us="A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown." data-copy-uk="A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown.">A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown.</p>',
            ),
            ('<p class="price">£9.99</p>', '<p class="price" data-price="duties">$9.99</p>'),
            ("<b>£14.99</b>", '<b data-price="speech">$14.99</b>'),
            (
                "made for reading on the train. US Letter and A4 editions are included for printing.",
                "made for reading on a phone. US Letter editions are included for printing.",
            ),
            ("best mate, brother", "best friend, brother"),
        ],
    )

    patch(
        "kits/duties/index.html",
        [
            (
                'content="The Duties Kit (£9.99): Calm head, rings in pocket. Everything a best man does, from the day he asks to the day after."',
                'content="The Duties Kit ($9.99): Calm head, rings in pocket. Everything a best man does, from the day he asks to the day after."',
            ),
            ('"priceCurrency": "GBP"', '"priceCurrency": "USD"'),
            (
                "Five jobs: support the groom, captain the ushers, keep the rings, run the wedding morning and give the speech. The kit covers all five, month by month.",
                "Five jobs: support the groom, lead the groomsmen, keep the rings, run the wedding morning and give the speech. The kit covers all five, month by month.",
            ),
            (
                "Yes. The Planner, Day Sheet and Ushers’ Brief come in Word, so you can fill them in and send them round.",
                "Yes. The Planner, Day Sheet and Groomsmen Brief come in Word, so you can fill them in and send them round.",
            ),
            ('<p class="price">£9.99</p>', '<p class="price" data-price="duties">$9.99</p>'),
            (
                'aria-label="Buy The Duties Kit · £9.99">Buy The Duties Kit · £9.99',
                'aria-label="Buy The Duties Kit · $9.99">Buy The Duties Kit · <span data-price="duties">$9.99</span>',
            ),
            (
                "Planner, Wedding Day Sheet, Ushers’ Brief and four pocket cards, printable and in Word",
                "Planner, Wedding Day Sheet, Groomsmen Brief and four pocket cards, printable and in Word",
            ),
            (
                "Get all three kits for £19.99 in The Best Man Set. Worth £34.97.",
                'Get all three kits for <span data-price="bundle">$19.99</span> in The Complete Best Man Set. Worth <span data-worth>$34.97</span>.',
            ),
            (
                'aria-label="Get the Best Man Set · £19.99">Get the Best Man Set · £19.99',
                'aria-label="Get the Complete Best Man Set · $19.99">Get the Complete Best Man Set · <span data-price="bundle">$19.99</span>',
            ),
            (
                "Can I share the planner with the ushers?",
                "Can I share the planner with the groomsmen?",
            ),
            (
                '<p class="price">£14.99</p>',
                '<p class="price" data-price="speech">$14.99</p>',
            ),
            (
                '<h3>The Stag Playbook</h3><p class="price">£9.99</p><p>A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown.</p>',
                '<h3 data-copy-us="The Bachelor Party Playbook" data-copy-uk="The Stag Playbook">The Bachelor Party Playbook</h3><p class="price" data-price="playbook">$9.99</p><p data-copy-us="A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown." data-copy-uk="A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown.">A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown.</p>',
            ),
            ("<b>£9.99</b>", '<b data-price="duties">$9.99</b>'),
        ],
    )

    patch(
        "kits/playbook/index.html",
        [
            ("<title>The Stag Playbook | Best Man Backup</title>", "<title>The Bachelor Party Playbook | Best Man Backup</title>"),
            (
                'content="The Stag Playbook (£9.99): A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown."',
                'content="The Bachelor Party Playbook ($9.99): A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown."',
            ),
            ('content="The Stag Playbook | Best Man Backup"', 'content="The Bachelor Party Playbook | Best Man Backup"'),
            ('"name": "The Stag Playbook"', '"name": "The Bachelor Party Playbook"'),
            (
                '"description": "A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown."',
                '"description": "A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown."',
            ),
            ('"priceCurrency": "GBP"', '"priceCurrency": "USD"'),
            (
                "Both. The A4 edition is the UK stag do edition. The US Letter edition is the bachelor party edition, in dollars and US terms.",
                "This page shows the bachelor party edition, in dollars and US terms, with US Letter printables. UK buyers can switch to the stag do edition with the US / UK toggle.",
            ),
            ("/ The Stag Playbook</p>", "/ The Bachelor Party Playbook</p>"),
            ('alt="The Stag Playbook guide"', 'alt="The Bachelor Party Playbook guide"'),
            ("<h1>The Stag Playbook</h1>", '<h1 data-copy-us="The Bachelor Party Playbook" data-copy-uk="The Stag Playbook">The Bachelor Party Playbook</h1>'),
            (
                "A stag do he’d have planned himself. Without the group chat meltdown.",
                "A bachelor party he’d have planned himself. Without the group chat meltdown.",
            ),
            ('<p class="price">£9.99</p>', '<p class="price" data-price="playbook">$9.99</p>'),
            (
                'aria-label="Buy The Stag Playbook · £9.99">Buy The Stag Playbook · £9.99',
                'aria-label="Buy The Bachelor Party Playbook · $9.99">Buy The Bachelor Party Playbook · <span data-price="playbook">$9.99</span>',
            ),
            ("UK stag do and US bachelor party editions", "US bachelor party edition, with a UK stag do edition behind the UK toggle"),
            ("For the best man running the stag do.", "For the best man running the bachelor party."),
            ("The stag do starter", "The bachelor party starter"),
            (
                "Get all three kits for £19.99 in The Best Man Set. Worth £34.97.",
                'Get all three kits for <span data-price="bundle">$19.99</span> in The Complete Best Man Set. Worth <span data-worth>$34.97</span>.',
            ),
            (
                'aria-label="Get the Best Man Set · £19.99">Get the Best Man Set · £19.99',
                'aria-label="Get the Complete Best Man Set · $19.99">Get the Complete Best Man Set · <span data-price="bundle">$19.99</span>',
            ),
            ("Is it for a stag do or a bachelor party?", "Is it for a bachelor party or a stag do?"),
            (
                '<p class="price">£14.99</p>',
                '<p class="price" data-price="speech">$14.99</p>',
            ),
            (
                '<h3>The Duties Kit</h3><p class="price">£9.99</p>',
                '<h3>The Duties Kit</h3><p class="price" data-price="duties">$9.99</p>',
            ),
            ("<b>£9.99</b><span style=\"font-size:.85rem;flex:1\">The Stag Playbook</span>", '<b data-price="playbook">$9.99</b><span style="font-size:.85rem;flex:1">The Bachelor Party Playbook</span>'),
            ("Stag Bingo and nine more games", "Bachelor party bingo and nine more games"),
        ],
    )

    patch(
        "kits/bundle/index.html",
        [
            ("<title>The Best Man Set | Best Man Backup</title>", "<title>The Complete Best Man Set | Best Man Backup</title>"),
            (
                'content="The Best Man Set (£19.99): All three kits: the speech, the duties and the stag do. From the day he asks to the last song."',
                'content="The Complete Best Man Set ($19.99): All three kits: the speech, the duties and the bachelor party. From the day he asks to the last song."',
            ),
            ('content="The Best Man Set | Best Man Backup"', 'content="The Complete Best Man Set | Best Man Backup"'),
            ('"name": "The Best Man Set"', '"name": "The Complete Best Man Set"'),
            (
                '"description": "All three kits: the speech, the duties and the stag do. From the day he asks to the last song."',
                '"description": "All three kits: the speech, the duties and the bachelor party. From the day he asks to the last song."',
            ),
            ('"priceCurrency": "GBP"', '"priceCurrency": "USD"'),
            (
                "Yes. Every file from The Speech Kit, The Duties Kit and The Stag Playbook, plus a Start Here with a one-page plan for the year.",
                "Yes. Every file from The Speech Kit, The Duties Kit and The Bachelor Party Playbook, plus a Start Here with a one-page plan for the year.",
            ),
            ("/ The Best Man Set</p>", "/ The Complete Best Man Set</p>"),
            ("<h1>The Best Man Set</h1>", '<h1 data-copy-us="The Complete Best Man Set" data-copy-uk="The Best Man Set">The Complete Best Man Set</h1>'),
            ('<p class="price">£19.99</p>', '<p class="price" data-price="bundle">$19.99</p>'),
            (
                'aria-label="Buy The Best Man Set · £19.99">Buy The Best Man Set · £19.99',
                'aria-label="Buy The Complete Best Man Set · $19.99">Buy The Complete Best Man Set · <span data-price="bundle">$19.99</span>',
            ),
            ("<li>The Stag Playbook, complete</li>", '<li data-copy-us="The Bachelor Party Playbook, complete" data-copy-uk="The Stag Playbook, complete">The Bachelor Party Playbook, complete</li>'),
            (
                "Every printable, Word and Excel tool, in A4, US Letter and phone editions",
                "Every printable, Word and Excel tool, in US Letter, A4 and phone editions",
            ),
            (
                "Worth £34.97 separately. Save £14.98.",
                'Worth <span data-worth>$34.97</span> separately. Save <span data-save>$14.98</span>.',
            ),
            ("Ten stag do games", "Ten bachelor party games"),
            (
                '<p class="price">£14.99</p>',
                '<p class="price" data-price="speech">$14.99</p>',
            ),
            (
                '<h3>The Duties Kit</h3><p class="price">£9.99</p>',
                '<h3>The Duties Kit</h3><p class="price" data-price="duties">$9.99</p>',
            ),
            (
                '<h3>The Stag Playbook</h3><p class="price">£9.99</p><p>A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown.</p>',
                '<h3 data-copy-us="The Bachelor Party Playbook" data-copy-uk="The Stag Playbook">The Bachelor Party Playbook</h3><p class="price" data-price="playbook">$9.99</p><p data-copy-us="A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown." data-copy-uk="A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown.">A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown.</p>',
            ),
            ("<b>£19.99</b>", '<b data-price="bundle">$19.99</b>'),
        ],
    )


if __name__ == "__main__":
    main()
