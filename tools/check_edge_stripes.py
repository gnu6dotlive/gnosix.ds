#!/usr/bin/env python3
"""Check that no edge stripe survives the cascade (rule CMP-002).

An edge stripe is a solid colour on one edge of an element: a border on
one side, or an inset shadow pushed from one vertical edge with no blur,
straight, or bent into a bracket by a radius. The system prohibits it
under any name, because each use of it says something different (where
you are, what is open, which one among peers, what is in force, how
urgent) and each of those has its own sign.

The gate reads every stylesheet the system ships the way a browser would
read it to the end: for each selector, the last value of each side border
and of the shadow wins. That is what lets the field's sheet stay as the
field vendors it — its code block and its note still carry a stripe in
the field's vocabulary — while the amendment appended last (AMD-001)
replaces both: the stripe is written, and it does not survive.

The frozen legacy copy under packaging/gnu6-design/legacy/ is not read.
It is the sheet three repositories vendor byte for byte, kept as the
field has it; what the system ships is the sheet cut from it.

A 1 px hairline that divides two regions marks nothing and stays valid;
so does an underline, which is horizontal.

    python3 tools/check_edge_stripes.py
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# The sheets the system ships, in no particular order: each is read alone,
# because each is a cascade of its own.
SHEETS = (
    "packaging/gnu6-design/gnu6.css",
    "profiles/web",
    "site",
    "handoff/web-landing.css",
)
FROZEN = ("packaging/gnu6-design/legacy",)

SIDES = ("border-left", "border-right", "border-inline-start", "border-inline-end")
WIDTH = re.compile(r"(?<![\w.-])(\d+(?:\.\d+)?)px\b")
STYLE = re.compile(r"\b(solid|double|groove|ridge|inset|outset)\b")
# an inset shadow from a vertical edge, no vertical offset, no blur
SIDE_INSET = re.compile(r"\binset\s+-?([1-9]\d*(?:\.\d+)?)px\s+0(?:px)?\s+0(?:px)?\b"
                        r"|\b-?([1-9]\d*(?:\.\d+)?)px\s+0(?:px)?\s+0(?:px)?(?:\s+0(?:px)?)?\s+[^,;]*\binset\b")


def sheets() -> list[Path]:
    found = []
    for entry in SHEETS:
        path = ROOT / entry
        if path.is_file():
            found.append(path)
        elif path.is_dir():
            found.extend(sorted(p for p in path.rglob("*.css")
                                if not any(str(p.relative_to(ROOT)).startswith(f) for f in FROZEN)))
    return found


def blocks(css: str):
    """(selector, declarations) for every rule, in order; at-rule wrappers
    are opened, so a media query's rules join the cascade."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    depth, start, selector_start = 0, 0, 0
    out = []
    i = 0
    while i < len(css):
        c = css[i]
        if c == "{":
            head = css[selector_start:i].strip()
            if head.startswith("@"):
                selector_start = i + 1
            else:
                end = css.index("}", i)
                out.append((head, css[i + 1:end]))
                i = end
                selector_start = i + 1
        elif c == "}":
            selector_start = i + 1
        i += 1
    return out


def declarations(body: str):
    for part in body.split(";"):
        if ":" in part:
            name, value = part.split(":", 1)
            yield name.strip().lower(), value.strip()


def is_side_stripe(value: str) -> bool:
    widths = [float(w) for w in WIDTH.findall(value)]
    return bool(widths) and max(widths) >= 2 and bool(STYLE.search(value))


def stripes(css: str) -> list[str]:
    final: dict[tuple[str, str], str] = {}
    for head, body in blocks(css):
        for selector in (s.strip() for s in head.split(",")):
            for name, value in declarations(body):
                if name in SIDES or name == "box-shadow" or name == "border":
                    if name == "border":
                        # a full border resets both sides
                        for side in ("border-left", "border-right"):
                            final[(selector, side)] = value
                    else:
                        final[(selector, name)] = value
    found = []
    for (selector, name), value in final.items():
        if name in SIDES and is_side_stripe(value):
            found.append(f"{selector} {{ {name}: {value} }}")
        elif name == "box-shadow" and SIDE_INSET.search(value):
            found.append(f"{selector} {{ box-shadow: {value} }}")
    return found


def main() -> int:
    files = sheets()
    problems = []
    for path in files:
        for hit in stripes(path.read_text(encoding="utf-8")):
            problems.append(f"{path.relative_to(ROOT)}: {hit}")
    if problems:
        for line in problems:
            print(f"FAIL: an edge stripe survives the cascade: {line}")
        return 1
    print(f"PASS: no edge stripe survives the cascade ({len(files)} sheets)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
