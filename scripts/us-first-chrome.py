#!/usr/bin/env python3
"""Apply US-first chrome to public HTML pages: lang, locale, toggle, footer, scripts."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {"node_modules", ".git", "tests", "social", "seo", "private", "freebies"}

HEADER_NAV = (
    '<nav aria-label="Main"><a href="/kits/">Kits</a><a href="/guides/">Guides</a>'
    '<a class="hide-m" href="/free/">Free samples</a><a class="hide-m" href="/gift/">Gift</a>'
    '<a class="navbtn" href="/kits/bundle/">Get the Set</a></nav>'
)
HEADER_NAV_TOGGLE = (
    '<nav aria-label="Main"><a href="/kits/">Kits</a><a href="/guides/">Guides</a>'
    '<a class="hide-m" href="/free/">Free samples</a><a class="hide-m" href="/gift/">Gift</a>'
    '<div class="region-toggle" data-region-toggle role="group" aria-label="Edition">'
    '<button type="button" data-region="us" aria-pressed="true">US</button>'
    '<button type="button" data-region="uk" aria-pressed="false">UK</button></div>'
    '<a class="navbtn" href="/kits/bundle/">Get the Set</a></nav>'
)

REGION_SCRIPT = '<script defer src="/assets/region.js"></script>'


def html_files() -> list[Path]:
    out: list[Path] = []
    for path in ROOT.rglob("*.html"):
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        out.append(path)
    return sorted(out)


def ensure_region_script(html: str) -> str:
    if "/assets/region.js" in html:
        return html
    if "/assets/checkout-config.js" in html:
        return html.replace(
            '<script defer src="/assets/checkout-config.js"></script>',
            REGION_SCRIPT + '\n<script defer src="/assets/checkout-config.js"></script>',
            1,
        )
    if "/assets/checkout.js" in html:
        return html.replace(
            '<script defer src="/assets/checkout.js"></script>',
            REGION_SCRIPT + '\n<script defer src="/assets/checkout.js"></script>',
            1,
        )
    if "</head>" in html:
        return html.replace("</head>", REGION_SCRIPT + "\n</head>", 1)
    return html


def update(html: str) -> str:
    html = html.replace('lang="en-GB"', 'lang="en-US"')
    html = html.replace('content="en_GB"', 'content="en_US"')
    html = html.replace("14-day no-quibble refund", "14-day no-questions refund")
    html = html.replace("No quibbles.", "No questions asked.")
    html = html.replace("no-quibble refund", "no-questions refund")
    html = html.replace(
        '<a href="/kits/playbook/">The Stag Playbook</a>',
        '<a href="/kits/playbook/" data-copy-us="The Bachelor Party Playbook" data-copy-uk="The Stag Playbook">The Bachelor Party Playbook</a>',
    )
    html = html.replace(HEADER_NAV, HEADER_NAV_TOGGLE)
    html = ensure_region_script(html)
    html = html.replace("Phone, A4 and US Letter", "Phone, US Letter and A4")
    html = html.replace("A4 and US Letter", "US Letter and A4")
    return html


def main() -> None:
    for path in html_files():
        original = path.read_text(encoding="utf-8")
        updated = update(original)
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            print(path.relative_to(ROOT))


if __name__ == "__main__":
    main()
