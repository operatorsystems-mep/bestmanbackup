#!/usr/bin/env python3
"""Finish US-first copy on kits hub, gift, free, checklist, guides index."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def patch(rel: str, pairs: list[tuple[str, str]]) -> None:
    path = ROOT / rel
    html = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in html:
            print(f"MISSING {rel}: {old[:90]!r}")
        html = html.replace(old, new)
    path.write_text(html, encoding="utf-8")
    print("updated", rel)


def main() -> None:
    patch(
        "kits/index.html",
        [
            ("Best Man Kits: Speech, Duties and Stag Do | Best Man Backup", "Best Man Kits: Speech, Duties and Bachelor Party | Best Man Backup"),
            ("The Speech Kit, The Duties Kit, The Stag Playbook and The Best Man Set.", "The Speech Kit, The Duties Kit, The Bachelor Party Playbook and The Complete Best Man Set."),
            ('alt="The Stag Playbook"', 'alt="The Bachelor Party Playbook"'),
            ("<h2>The Best Man Set.</h2>", '<h2 data-copy-us="The Complete Best Man Set." data-copy-uk="The Best Man Set.">The Complete Best Man Set.</h2>'),
            ("All three kits: the speech, the duties and the stag do.", "All three kits: the speech, the duties and the bachelor party."),
            ('<p class="price">£19.99</p>', '<p class="price" data-price="bundle">$19.99</p>'),
            ("Worth £34.97 separately. Save £14.98.", 'Worth <span data-worth>$34.97</span> separately. Save <span data-save>$14.98</span>.'),
            (
                'aria-label="Get the Best Man Set · £19.99">Get the Best Man Set · £19.99',
                'aria-label="Get the Complete Best Man Set · $19.99">Get the Complete Best Man Set · <span data-price="bundle">$19.99</span>',
            ),
            ('<p class="price">£14.99</p>', '<p class="price" data-price="speech">$14.99</p>'),
            ('<h3>The Duties Kit</h3><p class="price">£9.99</p>', '<h3>The Duties Kit</h3><p class="price" data-price="duties">$9.99</p>'),
            (
                '<h3>The Stag Playbook</h3><p class="price">£9.99</p><p>A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown.</p>',
                '<h3 data-copy-us="The Bachelor Party Playbook" data-copy-uk="The Stag Playbook">The Bachelor Party Playbook</h3><p class="price" data-price="playbook">$9.99</p><p data-copy-us="A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown." data-copy-uk="A stag do he’d have planned himself, planned, paid for and run without the group chat meltdown.">A bachelor party he’d have planned himself, planned, paid for and run without the group chat meltdown.</p>',
            ),
        ],
    )
    patch(
        "gift/index.html",
        [
            ("the speech, the duties and the stag do all handled. Instant download, £19.99.", "the speech, the duties and the bachelor party all handled. Instant download, $19.99."),
            ("the speech, the duties and the stag do, all handled.", "the speech, the duties and the bachelor party, all handled."),
            (
                'aria-label="Give the Best Man Set · £19.99">Give the Best Man Set · £19.99',
                'aria-label="Give the Complete Best Man Set · $19.99">Give the Complete Best Man Set · <span data-price="bundle">$19.99</span>',
            ),
        ],
    )
    patch(
        "free/index.html",
        [
            ("Free Best Man Samples: Speech, Duties and Stag Do | Best Man Backup", "Free Best Man Samples: Speech, Duties and Bachelor Party | Best Man Backup"),
            ("the stag do starter", "the bachelor party starter"),
            ("The stag do starter", "The bachelor party starter"),
            ("The Best Man Set</a> is all three kits for £19.99.", 'The Complete Best Man Set</a> is all three kits for <span data-price="bundle">$19.99</span>.'),
        ],
    )
    patch(
        "checklist/index.html",
        [
            ("in A4 and US Letter", "in US Letter and A4"),
            (
                '<a class="btn" href="/downloads/pocket-a4.pdf">Download A4 PDF</a><p class="small">1 page · PDF</p><a class="btn" href="/downloads/pocket-letter.pdf">Download US Letter PDF</a>',
                '<a class="btn" href="/downloads/pocket-letter.pdf">Download US Letter PDF</a><p class="small">1 page · PDF</p><a class="btn" href="/downloads/pocket-a4.pdf">Download A4 PDF</a>',
            ),
            ("Free cards for the speech, the duties and the stag", "Free cards for the speech, the duties and the bachelor party"),
            ('<span data-price="duties">£9.99</span>', '<span data-price="duties">$9.99</span>'),
            ("Save £14.98.", 'Save <span data-save>$14.98</span>.'),
        ],
    )
    patch(
        "guides/index.html",
        [
            ("Best man guide: speech, duties and the stag do | Best Man Backup", "Best man guide: speech, duties and the bachelor party | Best Man Backup"),
            ("50 free best man guides to the speech, the duties, the wedding day and the stag do, in UK English. Read them online.", "50 free best man guides to the speech, the duties, the wedding day and the bachelor party. Read them online."),
            ("Best Man Backup guides to the speech, the duties and the stag do.", "Best Man Backup guides to the speech, the duties and the bachelor party."),
            ("50 free guides to the speech, the duties and the stag do.", "50 free guides to the speech, the duties and the bachelor party."),
            ('<span class="t">How to plan a stag do</span>', '<span class="t">How to plan a bachelor party</span>'),
            ("Try speech, duties or stag", "Try speech, duties or bachelor party"),
            ("Try speech, duties or stag, or email", "Try speech, duties or bachelor party, or email"),
            ('<span data-price="speech">£14.99</span>', '<span data-price="speech">$14.99</span>'),
            ('<span data-save>£14.98</span>', '<span data-save>$14.98</span>'),
            ('<span data-price="duties">£9.99</span>', '<span data-price="duties">$9.99</span>'),
            ("Stag do planning", "Bachelor party planning"),
            ('<span class="t">Stag do budget: how to set it and collect the money</span>', '<span class="t">Bachelor party budget: how to set it and collect the money</span>'),
            ('<span class="t">Stag do games: 12 ideas that work with or without a drink</span>', '<span class="t">Bachelor party games: 12 ideas that work with or without a drink</span>'),
            ('<span class="t">Non-drinking stag do ideas: 15 plans everyone can enjoy</span>', '<span class="t">Non-drinking bachelor party ideas: 15 plans everyone can enjoy</span>'),
            (
                'The Stag Playbook · <span data-price="playbook">£9.99</span>',
                'The Bachelor Party Playbook · <span data-price="playbook">$9.99</span>',
            ),
            ('<span class="t">What does the best man pay for? Suits, stag do and gifts</span>', '<span class="t">What does the best man pay for? Suits, bachelor party and gifts</span>'),
            ("set in the UK running order", "set in a clear running order"),
        ],
    )


if __name__ == "__main__":
    main()
