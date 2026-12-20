# 04 — UX/UI Design

Exemple : `../exemples/fabara/04_UX_UI_Design.md` (version 1.29 : stratégie des écrans, système de design
de 222 composants, 13 blocs, 202 écrans, 358 plans web, 256 plans mobiles).

## Ce qu'il dit

Il dit **comment les écrans montrent les étapes de l'App Flow** : les règles de composition, le système
de design, les supports par espace, l'ordre des blocs et l'inventaire de chaque écran avec ses états.
Un écran montre une étape validée et n'invente aucune fonction ; il porte l'identifiant de son étape.

## Trois livrables qui avancent ensemble

1. **La charte et l'identité** (logo, couleurs, typographie, voix) : skill `charte-graphique` de la suite,
   ou `document-premium` pour un livre de marque en PDF haut de gamme.
2. **Ce document**, qui fixe la stratégie et l'inventaire.
3. **Les planches** : une par bloc et par support (web, puis mobile), avec le système de design installé
   (Fabara : Claude Design, types Design System et Design ; skill `maquette` de la suite).

## La recherche d'inspiration, avant toute forme

Le fondateur de Fabara l'a placée au cœur du travail et l'a resserrée deux fois après des versions
refusées. À chaque bloc qui pose une forme nouvelle, et dès qu'un écran reste commun :

- Prendre le contrôle du navigateur et regarder **en grand** de vraies références : Dribbble et Behance
  pour la composition, galeries de sites primés pour les pages publiques, les meilleures applications
  du domaine pour le mobile, les chartes réelles publiées par de grandes marques pour l'identité.
- Pour chaque référence, noter ce qu'on prend et ce qu'on écarte ; jamais en reprendre le fond.
- Remplacer une source qui ne rend presque rien au lieu de s'en contenter.

## Montrer la direction avant de produire

Avant de produire un bloc : deux ou trois partis nommés, en **esquisses au texte réel**, à taille réelle.
Le fondateur choisit, puis la production commence. Une direction décrite en mots ne suffit pas.

## Structure du document

| Partie | Contenu |
|---|---|
| 1.1 Ce que montre un écran | Les règles de composition, chacune avec sa source : téléphone d'abord (390 puis 360 px), hiérarchie et taille minimale des textes, contrastes calculés, rôle de chaque couleur (qui structure, qui agit, qui signale), un seul bouton principal, hauteurs bornées par nature de page, état dit par une icône et un mot, donnée absente écrite « non renseigné » |
| 1.2 Outil de dessin | Où vivent le système et les planches ; supports et dimensions des plans de travail ; nommage `<ÉTAPE>-<support>[-<état>]` ; statique ou cliquable |
| 1.3 Système de design | Livre de marque, jetons, polices, ressources, familles de composants avec leurs états ; règle : un composant absent s'ajoute au système, jamais dessiné à la main |
| 1.4 Supports par espace | Tableau espace × téléphone × ordinateur ; ordre des passes (web puis mobile, ou l'inverse) |
| 1.5 Blocs et ordre | Les blocs de planches, leurs parcours, supports et nombre d'écrans ; ordre dicté par l'échéance (le chemin de la démonstration d'abord) |
| 1.6 Méthode d'un bloc | Préparer (contenus réels, sources) → dessiner → **relire en machine** → présenter → corriger et valider |
| 1.7 Inventaire | Par bloc : écran, étapes servies, supports, états ajoutés |
| 1.8 Étapes sans écran | Celles qui n'ont pas d'écran, et pourquoi |
| 1.9 Distribution des données | Personnes et organisations des écrans : réelles ou inventées, sourcées, sans logo ni personne réelle |
| 1.10 Suivi | Où se coche l'avancement |
| Historique | Versions et décisions de chaque bloc |

## Relire en machine

Chaque plan de travail se rend à taille réelle et se mesure : débordements, plus petit texte, contrastes,
hauteur contre sa borne, part de la couleur d'action, cibles d'au moins 44 px sur téléphone. Le
fondateur de Fabara l'a exigé ; sa faisabilité se prouve sur le bloc pilote. Mais une page sans défaut
mesuré n'est pas encore une page de vrai produit : avant de montrer, se demander si elle pourrait être
celle de n'importe quelle startup, et la refaire si oui.

## Brainstorming

La direction (esquisses), la couleur d'action (demander d'abord si le fondateur a une teinte en tête,
mesurer chaque famille avant d'en écarter une), la typographie, les supports par espace, l'ordre des
blocs, le bloc pilote. Le reste suit les règles du document et se montre à la validation.

## Vérification

`verifier_tracabilite.py` : chaque étape de l'App Flow apparaît dans l'inventaire ou dans les étapes sans
écran ; chaque écran de l'inventaire cite des étapes qui existent. Plus la relecture en machine des
planches, bloc par bloc.

## Après validation

Une décision par bloc validé ; le document se valide d'abord dans sa stratégie (partie 1), puis s'enrichit
à chaque bloc ; prompt de reprise du Backend Schema quand les planches web sont validées (le mobile peut
continuer en parallèle : il ne change ni les données ni les droits).
