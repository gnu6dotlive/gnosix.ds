# GNU6.LIVE SHELL — MATTER ET JETONS

**Extrait d'autorité** du plan maître `gnu6-live/docs/superpowers/specs/2026-12-11-gnu6-live-desktop-shell-design.md`. Ce document fixe ce que le design system (`gnu6.live topological.ds`) possède dans le shell web : les jetons, la matière, les contrastes. La scène, la barre, le WM et le mouvement sont dans `gnosix/docs/reference/GNU6-LIVE-SHELL-WM_20261211.md`.

## 1. Périmètre

`gnu6.live topological.ds` possède :
- les jetons sémantiques et leurs alias (`--gnu6-*`),
- les rayons, la type, les espacements,
- la matière (profils, régularisation, arête) et ses réglages,
- les paires de contraste et les thèmes.

Le paquet shell (`gnu6-live/public/gnu6/shell/`) consomme ces valeurs ; il ne les invente pas. Un consommateur (site statique, portail Maud, React) ne redéfinit jamais un jeton hors de son périmètre.

## 2. Familles de jetons

| Famille | Rôle | Exemples |
|---|---|---|
| surfaces | fonds et plans | `bg`, `surface`, `surface-2`, `well`, `window` |
| ink | texte | `ink`, `ink-2`, `ink-3` |
| accent | Signal Orange | `primary`, `primary-hi`, `primary-deep` |
| semantique | états | `tertiary`, `info`, `alert`, `warn`, `stable`, `caution` |
| edges | bordures et arêtes | `edge`, `edge-soft`, `edge-light`, `well-edge` |
| apps | identité par app | une couleur par app du Deck |
| mondes | identité des trois mondes | Studio orange, Docs vert, in.gnu6 bleu |
| rayons | forme | carte 6, contrôle 6, surface 20, fenêtre 10, icône d'app 8, badge 4 |
| type | texte | 11 / 12.5 / 14 / 16 ; Space Grotesk, IBM Plex Mono |

Les valeurs de couleur viennent du jeu `gnu6.live topological.ds` vendu dans `gnu6-live/public/gnu6/gnu6.css` (version 4.6.0, verrou `gnu6-design.lock.json`). Le shell ajoute ses alias de monde (`--studio`, `--docs`, `--in`) sans dupliquer les rampes.

## 3. La matière

**Définition.** Une seule forme par côté : le pourtour du cadre est découpé par ce qui le touche. Le même chemin sert de matériau, de `clip-path` et d'arête.

**Réglages (défauts, tous exposés)**

| Réglage | Défaut | Rôle |
|---|---|---|
| `margin` | 6 | marge entre une carte et le contour |
| `fillet` | 24 | rayon de fermeture (concave, pieds d'extrusion) |
| `round` | 8 | rayon d'ouverture (convexe) |
| `holeRadius` | 18 | rayon des coins du trou |
| `sheetPad` | 10 | padding d'une feuille |
| `panelPad` | 14 | padding d'un panneau |
| `panelGap` | 16 | écart entre panneaux |
| `edgeLight` | 22 % | intensité de l'arête |

**Arête.** Trait 1 px, `color-mix(ink, edge-mix)` avec `edge-mix = edgeLight × 22 %` : l'arête est la silhouette, pas une bordure de boîte.

**Thèmes.** Sombre par défaut ; ivoire pour la lecture longue. Chaque thème est un jeu complet, jamais une retouche partielle.

## 4. Contrastes

Chaque paire texte/fond et état/focus est mesurée : 4.5:1 pour le texte, 3:1 pour les états et le focus. Les paires sont testées à chaque thème ; une paire qui échoue retire la valeur, elle ne la tolère pas. La liste des paires vit avec les jetons et évolue avec eux.

## 5. Vérifications

- Régularité : fermeture/ouverture ne changent pas le profil au-delà d'un échantillon.
- Marge : le contour reste à ≥ `margin` au-dessus de chaque carte.
- Containment : chaque boîte de contenu reste sous le contour avec son padding.
- Contraste : toutes les paires déclarées passent, dans les deux thèmes.

Ces vérifications sont exécutées dans la QA du shell (navigateur) et en Node pour la géométrie pure.
