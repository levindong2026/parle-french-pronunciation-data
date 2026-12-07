#!/usr/bin/env python3
"""Build the downloadable IPA comparator from the published web sources."""

import argparse
from base64 import b64encode
from hashlib import sha256
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read_source(name):
    return (ROOT / "docs" / name).read_text(encoding="utf-8").rstrip("\n")


def replace_once(source, before, after):
    if source.count(before) != 1:
        raise ValueError(f"Expected one occurrence of {before!r}")
    return source.replace(before, after, 1)


def csp_hash(text):
    return "'sha256-" + b64encode(sha256(text.encode("utf-8")).digest()).decode("ascii") + "'"


def build():
    html = read_source("index.html")
    css = read_source("style.css")
    chart = replace_once(read_source("chart.mjs"), "export const chart", "const chart")
    inventory = read_source("inventory.mjs")
    for name in ("parseLabels", "compareLabels"):
        inventory = replace_once(inventory, f"export function {name}", f"function {name}")
    controller = read_source("compare.mjs")
    for line in (
        "import { chart } from './chart.mjs';\n",
        "import { compareLabels, parseLabels } from './inventory.mjs';\n",
    ):
        controller = replace_once(controller, line, "")
    script = "\n\n".join(('"use strict";', chart, inventory, controller.strip()))
    if "</script" in script.casefold() or "</style" in css.casefold():
        raise ValueError("Cannot safely embed the current JavaScript or CSS sources")
    policy = (
        f"default-src 'none'; script-src {csp_hash(script)}; "
        f"style-src {csp_hash(css)}; base-uri 'none'; form-action 'none'"
    )
    html = replace_once(html, '<meta charset="utf-8">',
                        f'<meta charset="utf-8">\n  <meta http-equiv="Content-Security-Policy" content="{policy}">')
    html = replace_once(html, '<link rel="stylesheet" href="./style.css">', f"<style>{css}</style>")
    html = replace_once(html, '<script type="module" src="./compare.mjs"></script>', f"<script>{script}</script>")
    return replace_once(html, "Your input stays here.",
                        "Your input stays here. You can use this file offline. Source links open when you are online.") + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.write_text(build(), encoding="utf-8")


if __name__ == "__main__":
    main()
