"""Command-line interface: config JSON in, index.html out."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .config import ConfigError, load_config
from .render import render_html


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="localbiz-site-kit",
        description="Generate a single-page website for a local business from a JSON config.",
    )
    parser.add_argument("config", help="path to the business config JSON")
    parser.add_argument("-o", "--output", default="index.html", help="output HTML path")
    args = parser.parse_args(argv)
    try:
        config = load_config(args.config)
    except ConfigError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    Path(args.output).write_text(render_html(config), encoding="utf-8")
    print(f"Wrote {args.output} for {config.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
