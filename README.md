# localbiz-site-kit

Generate a fast, accessible, single-page website for a local business
(clinic, salon, cafe, repair shop) from one JSON config file.
No build step, no JavaScript framework, no tracking — just Python 3.10+
standard library in, one self-contained `index.html` out.

Built for the many local businesses in India that have a Google listing
and a WhatsApp number but no website: the generated page has a hero,
services with prices, opening hours, FAQs, and a floating WhatsApp
booking button, and works offline once loaded.

## Quick start

```bash
git clone https://github.com/stkrzj2b9r-stack/localbiz-site-kit
cd localbiz-site-kit
python3 -m localbiz_site_kit examples/clinic.json -o index.html
# open index.html in a browser, or deploy it to any static host
```

If the package is not installed, run it from the repo root with
`PYTHONPATH=src python3 -m localbiz_site_kit ...`, or install it:

```bash
pip install .
localbiz-site-kit examples/clinic.json -o index.html
```

## Config format

See [`examples/clinic.json`](examples/clinic.json). Required fields:
`name`, `tagline`, `phone` (WhatsApp number, digits with country code),
`address`, `hours`, `services` (list of `{name, price, description}`).
Optional: `owner`, `about`, `faqs` (list of `{question, answer}`),
`theme` (`teal`, `indigo`, `rose`, or `amber`), `currency` (default `₹`).

Validation is strict: unknown fields, missing required fields, malformed
phone numbers, and negative prices all fail with a clear error instead
of silently generating a broken page.

## Why

- **Zero dependencies** — nothing to break, audit, or pay for.
- **Accessible by default** — semantic HTML, skip link, focus states,
  `prefers-reduced-motion` respected, works without JavaScript.
- **Honest placeholders** — sample prices/reviews are never invented;
  only what is in your config appears on the page.

## Development

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Licence

MIT — see [LICENSE](LICENSE).
