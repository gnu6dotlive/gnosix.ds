# Identity contract

## Canonical public names

Use these spellings in user-facing copy and authored reference material: `gnosix`, `gnos.ux`, `agnosix`, `gnu6.live`, `gnu.in.labs`, and `gnu6.live topological.ds`. `agnosix` is the web shell and `gnosix` the native desktop; `gnosix/NAMING.md` is the naming authority for the pair. Programming-language identifiers may use platform-appropriate casing such as `GnosixColors`; those identifiers are not display-name authority. The former name `gnosix_DS` remains only in machine schema identifiers, technical filenames, identity artwork and historical records. The retired all-caps dotted spelling must not re-enter current surfaces.

`core/rules.json` provides stable rule IDs. Interface color tokens remain in `TOKENS.json`; the identity masters below are authored artwork, and their colours are recorded with them in `assets/identity/palette.json`, not in the tokens.

## The v2 identity: one cube, one door, one prompt

The operator adopted the v2 identity on 2026-12-20. Every brand is the same cube seen from the same angle, in its own colour. One of its faces is a dark terminal, and the prompt written on it says who you are when you enter. Three things change from one brand to the next — the colour, the side of the dark face and the prompt — and everything else (angle, proportions, stroke, light) is shared. A brand can therefore be recognised by its colour from afar, or by the position of its dark face even in black and white.

| Identity | Colour family | Dark face | Prompt | Masters |
|---|---|---|---|---|
| gnosix | Signal Orange | right | `>_` | `assets/identity/gnosix-cube{,-alpha,-mid-alpha,-small-alpha}.svg` |
| gnu6.live | Royal Blue | left | `>$` | `assets/identity/gnu6-live-cube{,-alpha,-mid-alpha,-small-alpha}.svg` |
| gnu.in.labs | Beret Green | top | `>#` | `assets/identity/gnuinlabs-cube{,-alpha,-mid-alpha,-small-alpha}.svg` |
| gnu6.live topological.ds | the three | — | — | `assets/identity/gnosix-ds-mark{,-alpha,-mid-alpha,-small-alpha}.svg` |

The guide reads each prompt by Unix convention (`>_` a cursor waiting, `>$` a user's shell, `>#` a root shell where one experiments at the heart of the system). **The guide itself marks these roles as a proposed reading, to be confirmed against what each brand actually does**; they are not part of this contract until the operator confirms them.

The masters are **native vectors**: paths, gradients and clips, drawn on a 1024 square, with no embedded raster, no live text and no font. The glyphs are drawn for the identity with a round pen and come from no typeface, so nothing changes from one renderer to another. This replaces the v1 rule that the painted rasters were the appearance authority "until a separately proven vector trace is ratified": the v2 drawing is that vector, adopted by the operator, and it is the appearance authority now. `ID-001` and `ID-003` apply to it unchanged: preserve each master as drawn, and never regenerate, re-typeset, perspective-transform or normalise it as a shortcut. Uniform scaling and choosing the master for the size are the only transformations.

### Names of the files

Each brand ships four masters. The full opaque master takes the brand's plain name (`gnosix-cube.svg`), so the name a reader reaches for first is the current mark. The full transparent master takes `-alpha`, the suffix the v1 alpha variants already used. The two smaller sizes take the guide's `-mid-alpha` and `-small-alpha`. The guide's source files are named `-full`, `-full-alpha`, `-mid-alpha`, `-small-alpha`; only `-full` was renamed, and only by dropping the word.

## Construction: one module, one stroke

Everything is measured in modules. A module (m) is a twelfth of the cube's edge.

- **Projection**: true isometric, vertical edges and faces at 30°, on a 1 m construction grid.
- **Edge**: 12 m. The whole cube is a hexagon 20.8 m wide and 24 m high.
- **Stroke**: 1 m. It is the width of the Y-shaped channel between the faces and the weight of every glyph: the channel reads as a stroke drawn in negative with the same pen as the prompt. That single rule is what ties the cube and the text together.
- **Corners**: ½ m at the edge of the channel and at the centre, the radius of a stroke's round cap; 2 m at the three outer corners.
- **Glyphs**: 5 m high on every face, upright, centred on the centre of the dark face. The chevron's arms sit at 30°, the angle of the cube; the dollar is two equal loops with two short spurs instead of a crossing bar; the hash has vertical bars; the underscore sits on the baseline, one sign wide. The finish is round, answering the cube's rounded corners.

The guide's plates in `assets/identity/guide/` show the construction (`construction.svg`, `mark-construction.svg`), the glyph finishes studied (`glyphes-styles.svg`, `glyphes-avant-apres.png`) and the logotype grid (`logotype-grille.svg`).

## Light and bevel

One light, top left, for every brand, so the faces never contradict each other from one mark to the next (`guide/lumiere.svg`).

- **Top**: the light tone, with a soft reflection towards the back.
- **Left**: the base tone, darkening downwards.
- **Right**: the shadow tone.
- **Edges**: an inner bevel, light on the lit edges and dark on the opposite ones. The bevel is a band of 0.6 m inside each face, 0.8 m in the mid size, absent in the small size. It works inside the faces only: the channel, the protection zone and the silhouette stay exactly the same. Of the three treatments studied (`guide/contours/`), the bevel is the one retained.
- **Terminal**: dark glass, a very discreet light outline, a soft glow behind the prompt.
- **Drop shadow**: only on the versions with a dark ground.

## Three sizes

A mark that keeps all its detail at 16 px becomes a blot. Each size drops what the eye no longer sees, and thickens the stroke so that "channel = stroke" stays visible.

| Size | Range on screen | Range in print | Master | What it keeps |
|---|---|---|---|---|
| full | 256 px and up | 30 mm and up | `*.svg`, `*-alpha.svg` | all the volume: gradients, light edge, reflection, glow behind the prompt, drop shadow on dark grounds; stroke 1 m |
| mid | 48 to 255 px | 12 to 30 mm | `*-mid-alpha.svg` | one gradient per face, no light edge, reflection or shadow; stroke 1.25 m |
| small | 16 to 47 px | — | `*-small-alpha.svg` | three flat fills; only the chevron of the prompt remains, because `$`, `#` and `_` become illegible; stroke 1.6 m. The brand is recognised by its colour and the side of its dark face |

Never below 16 px. **The guide marks the print thresholds as a proposal to be checked on a proof**; they are recorded here as the guide states them, not as a verified fact.

## Grounds: opaque or alpha

Each master exists opaque (on its own square of the guide's night ground, with a soft lift) and transparent (`-alpha`); the mid and small sizes ship transparent only. The v1 rule carries over as `ID-004`: the transparent version goes on a neutral ground, the opaque version goes everywhere else, brand colours included. On the night ground either works; on a light neutral ground the transparent version is used, and the dark terminal reads better there than on night. Over Signal Orange, Royal Blue or Beret Green only the opaque version is used, because a chromatic ground collapses the dark face into the brand hue.

The sanctioned neutral grounds remain the `neutral` ramp: `anthracite`, `shellWhite`, `pureWhite`, `hairline`, `quietDivider`, `muted`, `slate` (`references/identity.json`). The guide also names a light neutral ground (`neutrals.fondClair` in `assets/identity/palette.json`) that is not a token.

## Protection zone

Keep at least 3 modules clear around the cube, a quarter of its edge. No text, edge or other mark enters that zone (`guide/protection.svg`). The logotype files already include it in their frame.

## Colours

Each brand colour comes in three tones that follow the light: light (`clair`) for the top, base (`base`) for the left face, shadow (`ombre`) for the right face. The names come from v1; the values are those of the v2 files. Beret Green was **brightened** so that it holds next to the orange and the blue. The guide also names four neutrals: the night ground, the terminal, the prompt white and a light ground.

The values live with the artwork, in `assets/identity/palette.json` (`tones`, `neutrals`): they are identity colours, not interface tokens, and the token gate keeps every other file of the package to the tokens. `tools/check_identity.py` holds the masters to that record:

- Only the small size paints the guide's exact tones, two per cube, because the dark face takes the place of the third. The full and mid sizes paint gradients with values of their own, recorded per master under `palettes`.
- The small masters paint their dark face with a per-brand terminal colour (`small_terminal`): only gnu6.live uses the guide's terminal neutral exactly; gnosix and gnu.in.labs carry a tinted dark of their own.

The guide's contrast notes, checked: prompt white on the terminal is 14.7:1; every base tone exceeds 3:1 on the night ground, the graphical threshold, and only Royal Blue's shadow falls below (2.8:1, base 3.9:1); the terminal is 1.2:1 against night, which is why it carries a discreet outline.

### The v2 colours and the interface tokens

The identity's tones are not the interface tokens, and this change does not touch `core/TOKENS.json`. The two differ on every brand step — the three steps of `signalOrange`, `royalBlue` and `beretGreen` read as `300`/`base`/`700` against light/base/shadow — and on `neutral.anthracite` (night ground and terminal) and `neutral.shellWhite` (prompt white). The exact pairs are recorded in `assets/identity/palette.json` under `token_differences`, and the gate checks that the record still quotes the current tokens. The step mapping is a reading, not a statement of the guide.

**Brand is not interface (operator decision, 2026-12-20):** the cubes' brand colours and the interface tokens are two objects; the v2 tones stay the artwork's, in `palette.json`, the interface tokens do not move, and any later alignment will be decided token by token.

## gnu6.live topological.ds mark

v1 stacked three flat squares in the language of an app icon, far from the cubes. v2 keeps the idea of stacked layers but draws them as plates of the same cube: same grid, same stroke between the layers, same corners, same light. The three colours are those of the three brands; the design system is literally made of their layers.

- **Plates**: 2 m thick, 1 m apart.
- **Order**: green at the bottom, blue in the middle, orange on top, as in v1.
- **Size**: inscribed in the cube's silhouette, so it aligns with the cubes.

The mark and the three cubes are distinct identity objects. Do not fuse them into a rainbow cube or substitute Syster for either.

## Logotype

The names are written in a rounded monospace drawn for the identity, with the round pen of the terminal glyphs; every letter takes the same width, as in a terminal.

- **Stroke**: 1 m in the full logo, the same as the channel and the glyphs.
- **Height**: cap height 7 m, x-height 4.3 m; the stroke is a seventh of the cap.
- **Advance**: fixed, 0.64 cap per letter; dots and underscores take a whole cell, as on screen.
- **Letters**: geometric — stadium bowls, single-storey a and g, a 6 with a slanted stroke, an l with a rounded foot.
- **Case**: names are written as they are, lower case except DS.

Sixteen logotypes ship in `assets/identity/logos/`: four brands × horizontal and vertical × light (`-clair`) and dark (`-sombre`) grounds. Horizontal: 5 m between the cube and the name, the name centred on the cube's height. Vertical: 4 m under the cube, the name centred. Each frame includes the protection zone.

**The name is never in the brand's colour**, which stays with the cube: prompt white on a dark ground, a terminal dark on a light ground (`name_colour` in `assets/identity/palette.json`).

## Icons

`site/favicon-*.png` are the gnu6.live topological.ds mark rendered by `tools/build_favicons.py` at 16, 32, 48, 180, 192 and 512 px, each from its own master: `-small-alpha` for 16, 32 and 48, `-mid-alpha` for 180 and 192, `-alpha` for 512. The three sizes of the `.ico` (16, 32, 48) all come from the favicon variant (operator decision, 2026-12-20): the guide's "48 to 255 px = mid" governs interface placements, not the `.ico`. None is a downscale of a larger one. The masters are transparent, so the icons carry no field. The site also ships `site.webmanifest` and an `apple-touch-icon`.

## What the package does not carry

The guide lists files that are not in the package the operator handed over, and they are not invented here: the PNG exports (16 to 4096 px), the `.ico` favicons, the mid and small **opaque** variants (the guide announces 24 SVG per set; 16 arrived), the logotypes in PNG, and the generator sources. The guide page itself is not packaged either: its plates are, and this contract carries its text.

## Retired: the v1 masters

The v1 identity — three painted cube rasters (`gnosix-cube.png`, `gnu6-live-cube.png`, `gnuinlabs-cube.png`), the layered-plate mark (`gnosix-ds-mark.png`), their alpha compositing variants (`*-cube-alpha.png`) and the exact-fidelity SVG containers around them — was the identity from V3.4 to 2026-12-20. It stays in the package under `assets/identity/v1/`, with its file names, as provenance. No new surface may place it.

The v1 rules about those files still hold for them, because they protect what the provenance is: the PNGs are byte-exact against their recorded hashes; each container embeds its PNG exactly once; the alpha variants are the opaque master with the authored field carried as straight (unmatted) alpha, with a continuous coverage ramp, so they never darken on a light substrate. `tests/test_assets.py`, `tools/rekey_alpha.py` and `tools/rebuild_svg_wrappers.py` hold them.

The four opaque v1 PNGs carried a C2PA provenance box naming the tool that generated them. It was removed on 2026-12-20 with the decoded pixels left identical, and their recorded hashes changed with it.

**Still placing v1.** The package's own demonstration surfaces — `site/index.html`, `site/reference.html` (its header mark), `profiles/web/demo.html`, `references/identity.svg` and the FigCraft projection — still show the v1 masters, now from `assets/identity/v1/`. Moving them to v2 changes the pictures the eye carries and is the next change; until then they are a known exception to the rule above, not a sanction of it.

## Mascot

`assets/mascot/` holds the three Syster references. Their alpha channels are straight alpha with a genuinely opaque body and a thin antialiased outline. A body that sits just below full opacity is a defect, not a style: it lays a film of the substrate over the whole character. The suite asserts the body is opaque rather than asserting a particular edge hardness, so an authored soft shadow would still pass.

Syster remains a mascot reference. Artwork defines appearance only; it says nothing about runtime behavior or authority.

## Agnosix mark

`assets/identity/agnosix-hand.svg` is the mark of Agnosix, the web shell. It is
authored geometry in system tokens: a hand of three `shellWhite` cards on an
`anthracite` ground, the two side cards tilted behind the front one and parted
from it by an anthracite seam; a crescent on the left card, a four-point star on
the right, and on the front card an anthracite ring around one `signalOrange`
dot. The operator chose the hand on 2026-12-20, after it had already become the
project's mark on the forge; this file is the authored master.

It is vector-native, like the v2 masters, and unlike them it is drawn in the
system's interface tokens rather than in an identity palette of its own. The
generated raster it follows (the forge avatar of `gnu6/desk`) is ideation
material and is not package content.

`assets/identity/agnosix-hand-mark.svg` is a display crop of the same artwork:
the viewBox is tightened around the hand for small UI slots, and no pixel is
redrawn. It is the form the shell places in its bar and its About tile; the
grounded master is the favicon and app icon. At 16 px the crescent and the star
fall below a pixel; the orange dot and the three cards carry the mark there.

The mark is an identity object of its own, not a variant of the cubes. It
carries no glyph from the icon set, and it ships grounded only. It has no alpha
variant: the off-white cards would vanish on a light substrate, and the inverted
treatment that would fix that is not authored. Do not recolour it, re-seam it,
or substitute it for a cube.

**Retired: the cube mark.** `assets/identity/agnosix-cube.svg` and its crop
`agnosix-mark.svg` were the Agnosix mark from 2026-12-13 to 2026-12-20 (three
rhombi, three seams, one orange dot). They stay in the package as provenance,
and no current surface may place them.

## Interface glyphs are not identity artwork

The identity masters and the interface icon set are different things, and the boundary is `ICON-001`. The cube's terminal prompts are drawn into the artwork and are not live glyphs. The interface icons under `assets/icons/` are Tabler, vendored and pinned, and they are never mixed into an identity master. A mark is not a component, and a component is not a mark.

`core/IDENTITY.md` governs the first; `ICON-001` governs the second. Neither permits a glyph to be substituted for the other.
