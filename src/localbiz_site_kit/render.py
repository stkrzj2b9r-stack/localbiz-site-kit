"""Render a BusinessConfig to one self-contained, accessible HTML page."""

from __future__ import annotations

import html

from .config import BusinessConfig

_THEME_COLOURS = {
    "teal": "#0f766e",
    "indigo": "#4338ca",
    "rose": "#be123c",
    "amber": "#b45309",
}


def _price(config: BusinessConfig, value: float) -> str:
    amount = f"{value:,.0f}" if value == int(value) else f"{value:,.2f}"
    return f"{config.currency}{amount}"


def render_html(config: BusinessConfig) -> str:
    esc = html.escape
    accent = _THEME_COLOURS[config.theme]
    services = "\n".join(
        f"""        <li class="card">
          <h3>{esc(s.name)}</h3>
          <p class="price">{esc(_price(config, s.price))}</p>
          {f'<p>{esc(s.description)}</p>' if s.description else ''}
        </li>"""
        for s in config.services
    )
    faqs = "\n".join(
        f"""        <details>
          <summary>{esc(f.question)}</summary>
          <p>{esc(f.answer)}</p>
        </details>"""
        for f in config.faqs
    )
    owner = f'<p class="owner">{esc(config.owner)}</p>' if config.owner else ""
    about = (
        f"""    <section aria-labelledby="about-heading">
      <h2 id="about-heading">About</h2>
      <p>{esc(config.about)}</p>
    </section>"""
        if config.about
        else ""
    )
    faq_section = (
        f"""    <section aria-labelledby="faq-heading">
      <h2 id="faq-heading">Frequently asked questions</h2>
{faqs}
    </section>"""
        if config.faqs
        else ""
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(config.name)} — {esc(config.tagline)}</title>
<meta name="description" content="{esc(config.tagline)}">
<style>
  :root {{ --accent: {accent}; --ink: #1f2937; --bg: #ffffff; --muted: #6b7280; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: system-ui, -apple-system, sans-serif; color: var(--ink); background: var(--bg); line-height: 1.6; }}
  .skip-link {{ position: absolute; left: -9999px; }}
  .skip-link:focus {{ left: 1rem; top: 1rem; background: var(--accent); color: #fff; padding: .5rem 1rem; border-radius: .5rem; }}
  header, main, footer {{ max-width: 56rem; margin: 0 auto; padding: 1.5rem 1rem; }}
  header {{ text-align: center; padding-top: 3rem; }}
  h1 {{ margin: 0 0 .5rem; font-size: 2.25rem; }}
  .tagline {{ color: var(--muted); font-size: 1.125rem; margin: 0; }}
  .owner {{ color: var(--accent); font-weight: 600; }}
  .cta {{ display: inline-block; margin-top: 1.25rem; background: var(--accent); color: #fff; padding: .75rem 1.5rem; border-radius: 999px; text-decoration: none; font-weight: 600; }}
  .cta:focus-visible, a:focus-visible, summary:focus-visible {{ outline: 3px solid var(--accent); outline-offset: 2px; }}
  ul.services {{ list-style: none; padding: 0; display: grid; gap: 1rem; grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr)); }}
  .card {{ border: 1px solid #e5e7eb; border-radius: .75rem; padding: 1rem; }}
  .card h3 {{ margin: 0 0 .25rem; }}
  .price {{ color: var(--accent); font-weight: 700; margin: 0 0 .5rem; }}
  details {{ border-bottom: 1px solid #e5e7eb; padding: .75rem 0; }}
  summary {{ cursor: pointer; font-weight: 600; }}
  footer {{ color: var(--muted); border-top: 1px solid #e5e7eb; }}
  .whatsapp {{ position: fixed; right: 1rem; bottom: 1rem; background: #25d366; color: #062e16; padding: .75rem 1.25rem; border-radius: 999px; font-weight: 700; text-decoration: none; box-shadow: 0 4px 16px rgba(0,0,0,.2); }}
  @media (prefers-reduced-motion: reduce) {{ * {{ transition: none !important; animation: none !important; }} }}
</style>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header>
  <h1>{esc(config.name)}</h1>
  <p class="tagline">{esc(config.tagline)}</p>
  {owner}
  <a class="cta" href="{config.whatsapp_url}">Book on WhatsApp</a>
</header>
<main id="main">
{about}
    <section aria-labelledby="services-heading">
      <h2 id="services-heading">Services</h2>
      <ul class="services">
{services}
      </ul>
    </section>
{faq_section}
    <section aria-labelledby="visit-heading">
      <h2 id="visit-heading">Visit us</h2>
      <p>{esc(config.address)}</p>
      <p><strong>Hours:</strong> {esc(config.hours)}</p>
    </section>
</main>
<footer>
  <p>{esc(config.name)} · {esc(config.address)}</p>
</footer>
<a class="whatsapp" href="{config.whatsapp_url}" aria-label="Chat with {esc(config.name)} on WhatsApp">WhatsApp us</a>
</body>
</html>
"""
