# Contributing

Thanks for helping local businesses get a decent website.

- Keep it dependency-free: Python standard library only.
- Run tests before opening a PR:
  `PYTHONPATH=src python3 -m unittest discover -s tests -v`
- New config fields need validation in `config.py`, rendering in
  `render.py`, a test, and a README mention.
- Accessibility is a feature: semantic HTML, keyboard focus visible,
  no JavaScript required for core content.
