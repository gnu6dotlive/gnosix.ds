# GNU6 SURFACE EXPRESSION

**Statut :** proposition structurée par les décisions opérateur du 2026-12-11 (périmètre natif + web, langage commun ; capture du Filtre acceptée en mémoire avec repli Voile). Ce document fait autorité sur l'expression des surfaces d'identité et de session. Les contrats d'enveloppe restent dans `gnu6.live topological.ds/core/ENVELOPE.md` ; le verrou natif se décide dans `gnosix/docs/reference/LOCK-01-SURFACE-STYLES_20261211.md`.

## 1. Le primitif

Une surface est décrite par six propriétés, jamais par sa seule taille :

| Propriété | Valeurs | Rôle |
|---|---|---|
| **portée** | bulle, popup, panneau, fenêtre, modale, plein | ce qu'elle occupe et ce qu'elle bloque |
| **attache** | module, carte, output, cadre, pointeur | d'où elle sort, où elle rentre |
| **focus** | libre, rendu, piégé | qui tient le clavier |
| **durée** | transitoire, collante, persistante | quand elle se retire |
| **pile** | rang dans la pile Escape de l'output | l'ordre de fermeture |
| **matière** | profondeur par côté, porte / découvre | la forme, unique |

Une surface sans occupation déclarée est invalide : l'occupation ne se déduit jamais des dimensions (SUR-005).

## 2. Portées

| Portée | Exemple | Focus | Occupation |
|---|---|---|---|
| bulle | info-bulle, statut, badge | libre | minimale, ancrée au pointeur |
| popup | enveloppe de barre, feuille de carte, menu | rendu | ancrée, light dismiss |
| panneau | réglages rapides, AppStack, sélecteur de session | piégé | une région du cadre |
| fenêtre | app, doc, page | propre | persistante, tuilée ou flottante |
| modale | plaque de connexion, confirmation | piégé | bloque son scope (output ou fenêtre) |
| plein | verrou, écran de compte | piégé | possède l'output |

## 3. Polyvalence : promotion et démotion

`surface.promote(id, portée)` est une transaction de topologie, pas un remontage. La surface garde son identité, son contenu et son état ; seule sa portée change. Les ressorts `retarget` conservent position et vitesse, donc la matière grandit ou rentre sans coupure.

Exemples canoniques :
- bulle épinglée → popup ;
- popup détachée → fenêtre ;
- fenêtre repliée → carte du Deck ;
- plaque de connexion promue → verrou plein ;
- verrou rétrogradé → plaque (déverrouillage).

Un contenu qui change de portée ne perd ni son focus mémorisé ni sa pile.

## 4. Matière et occupation

- Une seule silhouette par output : le cadre est découpé par les surfaces qui le touchent ; le même chemin sert de matériau, de clip et d'arête.
- Chaque surface est un bloc contributeur sur le côté qu'elle touche ; le col est sa jonction à l'origine, le filet son ouverture.
- L'occupation est déclarée (`normal`, `maximisé`, `plein`, `flottant`) et la politique (workarea, fullscreen, overlap) est résolue par output, jamais déduite de la topologie (SUR-005, SUR-008).
- Une surface réglée se reconstruit depuis l'état canonique, pas depuis l'animation (SUR-004).
- Une surface supprimée ne peint rien (SUR-009) : aucun reste de frontière.

## 5. Focus et retrait

Un seul propriétaire du focus par output. Pointeur survol → clavier ; clavier → épingle. `pointerdown` referme les surfaces légères hors de leur arbre. Escape ferme la surface la plus haute de la pile et rend le focus à l'ouvreur. Une surface modale piège le focus dans son scope ; une surface pleine le piège dans l'output.

## 6. La famille identité

| Surface | Portée | Rôle |
|---|---|---|
| **plaque** | modale | connexion, création de compte (web et compte local) |
| **sélecteur de compte** | panneau | comptes locaux, bascule |
| **verrou** | plein | verrouillage de session, PAM, reprise |
| **session** | panneau | verrouiller, dormir, déconnexion, éteindre |

La même plaque sert à `in.gnu6.live` et sur le bureau : modale extrudée du module Connexion sur le web ; au verrouillage, la même surface est promue en plein. La continuité est dans la matière et la composition, pas dans une redirection.

**État de l'arbre (2026-12-11) :** `gnos-lock` existe (LOCK-01 : cœur pur + `gnos-lockd`, `ext-session-lock-v1`, une surface par output, PAM `gnosix-lock`, réglages bornés). Je ne trouve aucune surface d'accueil ou de compte local dans l'arbre actuel : le sélecteur de compte et la plaque locale sont à construire. Sur le web, la plaque existe dans le prototype redesign.

## 7. Le verrou : trois styles

Invariant commun : une surface de verrou par output, PAM `gnosix-lock`, échecs et attente affichés, écrans éteints après délai. L'identité (horloge, date, message, utilisateur, invite) est composée **sur chaque output**, identique : sous `ext-session-lock-v1` le client ne sait pas de façon fiable quel output a le clavier, et une invite identique partout garantit que le retour est visible où que le focus atterrisse.

| Style | Fond | Composition | Multi-moniteur / multi-config | Prérequis |
|---|---|---|---|---|
| **Voile** (défaut) | matière pleine | identité à même la matière | identique sur tous les outputs | aucun |
| **Panneau** | matière pleine | identité portée par une plaque extrudée (surface dans la surface), ancrée au bord | une plaque par output, même composition | aucun |
| **Filtre** | capture de chaque output au verrouillage, floutée et teintée | la plaque du Panneau flotte sur la capture | une capture par output à son échelle ; output apparu après coup, capture échouée ou résolution changée → Voile pour cet output | spike screencopy |

Le style est un réglage global (jamais par output), appliqué à tous les outputs. Il ne change que la peinture et la composition : ni la topologie, ni l'autorité, ni la machine d'état de `gnos-lock` (SUR-008). Trois styles offerts, un seul actif ; Voile par défaut.

## 8. Capture du Filtre (décision)

- Capture au moment du verrouillage, pendant la phase `Locking`, avant que le compositeur ne confirme le verrou (après, plus rien n'est visible).
- Par output, à son échelle et sa résolution ; floutage et teinte appliqués une fois, en mémoire.
- Jamais écrites sur disque ; effacées (mémoire remise à zéro) au déverrouillage ou à la destruction de la surface.
- Repli Voile par output : capture refusée ou échouée, output ajouté après le verrouillage, changement de configuration pendant le verrou.
- La capture est purement visuelle : elle ne porte aucune donnée d'autorisation et ne peut pas être exposée par une API du daemon.

## 9. Preuves à fournir

- Un test de styles : quel que soit le style, la `Machine` de `gnos-lock` prend les mêmes événements et produit les mêmes effets (peinture seule).
- Un test multi-output : N outputs → N surfaces ; capture par output ; repli Voile par output indépendant.
- Un test de capture : échec → Voile ; succès → mémoire effacée au déverrouillage.
- La QA web : la plaque modale et le verrou plein partagent la même silhouette (même chemin, même arête).

## 10. Ouverts

- Le sélecteur de compte local : un panneau promu ou une plaque multi-comptes ?
- Le style Filtre sur un output sans capture disponible : Voile teinté ou Voile nu ?
- La langue de l'écran de verrou (FR/EN, réglage existant).
