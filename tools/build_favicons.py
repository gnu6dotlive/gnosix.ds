#!/usr/bin/env python3
"""Render the site's icon set from the gnu6.live topological.ds mark's vector masters.

Until the v2 identity (operator, 2026-12-20) the icons were cut from the v1
mark, a painted raster: a crop of the PNG, its dark field keyed to alpha by a
flood fill. The v2 mark is drawn, and it is drawn three times, because what
holds at 512 px is a blot at 16:

    16, 32, 48 px   gnosix-ds-mark-small-alpha.svg  (small, flat: the .ico set)
    180, 192 px     gnosix-ds-mark-mid-alpha.svg    (mid)
    512 px          gnosix-ds-mark-alpha.svg        (full)

The .ico sizes all come from the favicon variant (operator, 2026-12-20);
the guide's ranges (mid from 48 px) govern the other, interface icons.

So each icon is the master for its size, rendered by rsvg-convert at that
size, never a downscale of a larger one. The masters are transparent, so the
icons carry no field to key: a light tab shows the mark, not a dark square.

`--check` renders again and compares with the icons the site ships. The
comparison allows a small difference, because two builds of a rasteriser
need not antialias identically; a redrawn or re-coloured mark differs by far
more. Without rsvg-convert there is nothing to render with, and the gate
says so (exit 3) instead of passing; the suite still judges the shipped
icons without a renderer (tests/test_assets.py).

    python3 tools/build_favicons.py           # write site/favicon-*.png
    python3 tools/build_favicons.py --check   # compare, write nothing
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
IDENTITY = ROOT / "assets" / "identity"
SITE = ROOT / "site"

SIZES = (16, 32, 48, 180, 192, 512)

# The three sizes of the .ico (16, 32, 48) come from the favicon variant,
# the small master (operator, 2026-12-20): the guide's "48 to 255 px = mid"
# governs interface placements, not the .ico. The touch and PWA icons are
# interface placements and follow the guide's ranges (core/IDENTITY.md).
ICO = (16, 32, 48)


def master_for(size: int) -> Path:
    if size in ICO:
        return IDENTITY / "gnosix-ds-mark-small-alpha.svg"
    if size >= 256:
        return IDENTITY / "gnosix-ds-mark-alpha.svg"
    if size >= 48:
        return IDENTITY / "gnosix-ds-mark-mid-alpha.svg"
    return IDENTITY / "gnosix-ds-mark-small-alpha.svg"


# Largest per-channel difference allowed between a fresh render and the
# shipped icon, composited on black and on white, and the share of pixels
# that may differ at all.
TOLERANCE = 24
SHARE = 0.02

SKIP = 3


def render(size: int, out: Path) -> Image.Image:
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size),
                    "-o", str(out), str(master_for(size))], check=True)
    with Image.open(out) as handle:
        return handle.convert("RGBA")


def differs(fresh: Image.Image, shipped: Image.Image) -> str | None:
    if fresh.size != shipped.size:
        return f"size {shipped.size}, expected {fresh.size}"
    for ground in ((0, 0, 0), (255, 255, 255)):
        a = Image.new("RGBA", fresh.size, ground + (255,))
        b = a.copy()
        a.alpha_composite(fresh)
        b.alpha_composite(shipped)
        delta = ImageChops.difference(a.convert("RGB"), b.convert("RGB"))
        worst = max(high for _, high in delta.getextrema())
        moved = sum(1 for value in delta.convert("L").get_flattened_data() if value > 2)
        if worst > TOLERANCE or moved > SHARE * fresh.width * fresh.height:
            return f"differs from a fresh render (worst {worst}, {moved} pixels)"
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="compare with the shipped icons without writing")
    args = parser.parse_args()

    if not shutil.which("rsvg-convert"):
        print("SKIP: rsvg-convert is not installed, so there is nothing to render with")
        return SKIP

    problems = []
    with tempfile.TemporaryDirectory() as scratch:
        for size in SIZES:
            fresh = render(size, Path(scratch) / f"{size}.png")
            path = SITE / f"favicon-{size}.png"
            if args.check:
                if not path.is_file():
                    problems.append(f"{path.name}: missing")
                    continue
                with Image.open(path) as handle:
                    problem = differs(fresh, handle.convert("RGBA"))
                if problem:
                    problems.append(f"{path.name}: {problem}")
            else:
                fresh.save(path, optimize=True)
                # favicon.png stays the 32 px icon, so older references resolve.
                if size == 32:
                    fresh.save(SITE / "favicon.png", optimize=True)

    for problem in problems:
        print(f"FAIL: {problem}")
    if problems:
        return 1
    ranges = ", ".join(f"{size}:{master_for(size).stem.replace('gnosix-ds-mark-', '')}"
                       for size in SIZES)
    print(f"{'checked' if args.check else 'wrote'} {len(SIZES)} icons from the mark's "
          f"vector masters ({ranges})")
    if args.check:
        print("--check: nothing written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
