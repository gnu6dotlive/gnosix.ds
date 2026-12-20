#!/usr/bin/env python3
"""The identity masters are native vectors, and they say only what they draw.

The v1 masters were painted rasters in SVG containers, and their gates
judged containers: one payload, straight alpha, the right crop. The v2
masters (operator, 2026-12-20) are drawn as paths, so those gates have
nothing to judge in them. This gate judges what a vector master has to
hold instead:

- it is self-contained: only drawing elements, no raster, no script, no
  link, no URL other than the SVG namespace;
- it declares an intrinsic size and a viewBox;
- it carries no provenance manifest; the identity belongs to the studio,
  not to the tools that drew it;
- its palette is the one recorded below from the files themselves, so a
  re-export that shifts a colour fails here rather than in a consumer;
- the small size, which is flat, draws each brand with the guide's own
  tones (assets/identity/palette.json), and the dark face sits where the brand says: right for gnosix,
  left for gnu6.live, top for gnu.in.labs (ID-001);
- a logotype writes its name in the prompt white or the terminal colour,
  never in the colour of the brand;
- the record of how the v2 tones differ from the interface tokens still
  quotes the tokens as they are.

The PNG files left in the identity tree (the retired v1 masters and the
guide's plates) are held to the same rule about provenance: a PNG may
carry only the chunks a picture needs.

    python3 tools/check_identity.py
"""

from __future__ import annotations

import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IDENTITY = ROOT / "assets" / "identity"

BRANDS = ("gnosix-cube", "gnu6-live-cube", "gnuinlabs-cube", "gnosix-ds-mark")
SIZES = ("", "-alpha", "-mid-alpha", "-small-alpha")
MASTERS = [f"{brand}{size}.svg" for brand in BRANDS for size in SIZES]
LOGOS = [f"{name}-logo-{layout}-{ground}.svg"
         for name in ("gnosix", "gnu6-live", "gnuinlabs", "gnosix-ds")
         for layout in ("horizontal", "vertical")
         for ground in ("clair", "sombre")]

# The colours live with the artwork, in assets/identity/palette.json: they
# are the guide's and the masters' colours, not the system's tokens, and a
# tool that quoted them would be a second copy of the record (and a file the
# token gate rightly refuses).
RECORD = json.loads((IDENTITY / "palette.json").read_text(encoding="utf-8"))


def _entries(section: str) -> dict:
    return {key: value for key, value in RECORD[section].items() if key != "about"}


TONES = _entries("tones")
NEUTRALS = set(_entries("neutrals").values())
SMALL_TERMINAL = _entries("small_terminal")
NAME_COLOUR = _entries("name_colour")
PALETTES = {stem: set(colours) for stem, colours in _entries("palettes").items()}

# Which face is the terminal, in the order the small master draws its faces
# (top, left, right).
DARK_FACE = {"gnosix-cube": "right", "gnu6-live-cube": "left", "gnuinlabs-cube": "top"}
FACES = ("top", "left", "right")
FACE_TONE = {"top": "clair", "left": "base", "right": "ombre"}

# The drawing vocabulary the masters and logotypes use, and nothing else.
ELEMENTS = {"svg", "title", "desc", "defs", "linearGradient", "radialGradient",
            "stop", "clipPath", "filter", "feGaussianBlur", "g", "path", "rect",
            "circle", "ellipse"}
NAMESPACE = "http://www.w3.org/2000/svg"
# What a provenance manifest leaves behind, named by the standards that
# define it rather than by any vendor: a C2PA store or claim, an XMP packet
# or creator tool, a software agent, a source type. Any <metadata> block is
# refused outright: a master carries its drawing, its title and its
# description, and nothing about how it was made.
PROVENANCE = re.compile(r"c2pa|contentauth|claim_generator|softwareAgent|CreatorTool"
                        r"|digitalSourceType|xmpmeta|x:xmpmeta|<metadata", re.I)
# The chunks a PNG needs to be a picture. A text chunk or a C2PA box is a
# statement about the file, not part of the picture.
PNG_CHUNKS = {b"IHDR", b"PLTE", b"tRNS", b"IDAT", b"IEND", b"gAMA", b"cHRM",
              b"sRGB", b"iCCP", b"pHYs", b"sBIT", b"bKGD"}
HEX = re.compile(r"#[0-9A-Fa-f]{6}\b|#[0-9A-Fa-f]{3}\b")
# A base64 payload is noise to a word search: four letters of an image can
# spell anything. The v1 containers are searched with their payload removed;
# the payload itself is a PNG and is judged by its chunks.
PAYLOAD = re.compile(r"data:image/png;base64,[A-Za-z0-9+/=]+")


def palette(text: str) -> set[str]:
    return {colour.upper() for colour in HEX.findall(text)}


def vector_problems(name: str, text: str) -> list[str]:
    out = []
    for element in set(re.findall(r"<([A-Za-z][\w:-]*)", text)):
        if element not in ELEMENTS:
            out.append(f"{name}: <{element}> is not a drawing element")
    if "data:" in text:
        out.append(f"{name}: embeds a data URI")
    if re.search(r"\bhref\s*=|\bon[a-z]+\s*=|@import|<style", text, re.I):
        out.append(f"{name}: carries a link, a handler or a stylesheet")
    for url in re.findall(r"[a-z][a-z0-9+.-]*://[^\s\"')]+", text, re.I):
        if url != NAMESPACE:
            out.append(f"{name}: names a URL other than the SVG namespace ({url})")
    if PROVENANCE.search(text):
        out.append(f"{name}: carries provenance metadata")
    head = re.search(r"<svg\b[^>]*>", text)
    if not head or not re.search(r'\bwidth="[\d.]+"', head.group(0)) \
            or not re.search(r'\bheight="[\d.]+"', head.group(0)) \
            or "viewBox=" not in head.group(0):
        out.append(f"{name}: declares no intrinsic size and viewBox")
    return out


def master_problems() -> list[str]:
    out = []
    for name in MASTERS:
        path = IDENTITY / name
        if not path.is_file():
            out.append(f"{name}: missing")
            continue
        text = path.read_text(encoding="utf-8")
        out += vector_problems(name, text)
        stem = name[:-4]
        if 'width="1024" height="1024" viewBox="0 0 1024 1024"' not in text[:300]:
            out.append(f"{name}: is not drawn on the 1024 square")
        if palette(text) != PALETTES[stem]:
            extra = sorted(palette(text) - PALETTES[stem])
            lost = sorted(PALETTES[stem] - palette(text))
            out.append(f"{name}: palette moved (new {extra}, gone {lost})")
        # An opaque master stands on the night ground; an alpha one does not.
        night = _entries("neutrals")["fondNuit"]
        grounded = f'<rect width="1024" height="1024" fill="{night}"/>' in text
        if grounded != (not stem.endswith("-alpha")):
            out.append(f"{name}: ground does not match its variant")
    for brand, tones in TONES.items():
        small = (IDENTITY / f"{brand}-small-alpha.svg").read_text(encoding="utf-8")
        fills = [colour.upper() for colour in
                 re.findall(r'<path[^>]*fill="(#[0-9A-Fa-f]{6})"', small)]
        if len(fills) != 4:
            out.append(f"{brand}-small-alpha.svg: expected three faces and a prompt")
            continue
        for face, colour in zip(FACES, fills[:3]):
            want = SMALL_TERMINAL[brand] if face == DARK_FACE[brand] else tones[FACE_TONE[face]]
            if colour != want:
                out.append(f"{brand}-small-alpha.svg: {face} face is {colour}, expected {want}")
        if fills[3] != _entries("neutrals")["blancInvite"]:
            out.append(f"{brand}-small-alpha.svg: the prompt is not prompt white")
        # The flat size is the brand's own tones and the guide's prompt
        # white: no colour of another brand.
        for other, other_tones in TONES.items():
            if other != brand and palette(small) & set(other_tones.values()):
                out.append(f"{brand}-small-alpha.svg: carries a tone of {other}")
    ds_small = (IDENTITY / "gnosix-ds-mark-small-alpha.svg").read_text(encoding="utf-8")
    if palette(ds_small) != {c for tones in TONES.values() for c in tones.values()}:
        out.append("gnosix-ds-mark-small-alpha.svg: is not the three brands' tones")
    return out


def logo_problems() -> list[str]:
    out = []
    brand_tones = {c for tones in TONES.values() for c in tones.values()}
    for name in LOGOS:
        path = IDENTITY / "logos" / name
        if not path.is_file():
            out.append(f"logos/{name}: missing")
            continue
        text = path.read_text(encoding="utf-8")
        out += vector_problems(f"logos/{name}", text)
        ground = name.rsplit("-", 1)[1][:-4]
        paths = re.findall(r"<path\b[^>]*>", text)
        fill = re.search(r'\bfill="(#[0-9A-Fa-f]{6})"', paths[-1]) if paths else None
        if not fill or fill.group(1).upper() != NAME_COLOUR[ground]:
            out.append(f"logos/{name}: the name is not written in {NAME_COLOUR[ground]}")
        elif fill.group(1).upper() in brand_tones:
            out.append(f"logos/{name}: the name is written in a brand colour")
    return out


def token_record_problems() -> list[str]:
    """The record of how the v2 tones differ from the tokens must not rot.

    The tokens stay as they are until the operator decides; if they change,
    the record has to change with them, or it would describe a difference
    that no longer exists.
    """
    out = []
    tokens = json.loads((ROOT / "core" / "TOKENS.json").read_text(encoding="utf-8"))["color"]
    tones = {f"{brand}.{tone}": value for brand, entry in TONES.items()
             for tone, value in entry.items()}
    tones.update({f"neutrals.{name}": value for name, value in _entries("neutrals").items()})
    for name, entry in _entries("token_differences").items():
        _, family, step = name.split(".")
        if tokens.get(family, {}).get(step) != entry["token"]:
            out.append(f"palette.json: {name} is no longer {entry['token']} in core/TOKENS.json")
        quoted = entry["v2"] if isinstance(entry["v2"], list) else [entry["v2"]]
        named = [tones.get(key.strip()) for key in entry["tone"].split(",")]
        if quoted != named:
            out.append(f"palette.json: {name} quotes {quoted}, the tones it names are {named}")
    return out


def provenance_problems() -> list[str]:
    out = []
    for path in sorted(IDENTITY.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if path.suffix == ".png":
            data = path.read_bytes()
            index = 8
            while index < len(data):
                length = struct.unpack(">I", data[index:index + 4])[0]
                kind = data[index + 4:index + 8]
                if kind not in PNG_CHUNKS:
                    out.append(f"{rel}: carries a {kind.decode('latin-1')} chunk")
                index += 12 + length
        elif path.suffix == ".svg":
            text = PAYLOAD.sub("", path.read_text(encoding="utf-8"))
            if PROVENANCE.search(text):
                out.append(f"{rel}: carries provenance metadata")
    return out


def main() -> int:
    problems = (master_problems() + logo_problems() + token_record_problems()
                + provenance_problems())
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        return 1
    print(f"PASS: the identity masters are native vectors "
          f"({len(MASTERS)} masters, {len(LOGOS)} logotypes, no provenance)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
