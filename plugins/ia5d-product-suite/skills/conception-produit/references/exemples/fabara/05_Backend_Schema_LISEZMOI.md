# Dossier de travail du schéma du backend

Atelier du document `../05_Backend_Schema.md`, version 1.0 validée le 15 novembre 2026 (D-216). Le document se lit seul ; ce dossier garde ses sources, son inventaire, ses questions et ses preuves. Aucune ligne de l'application n'est ici (D-029).

## Où est quoi

| Chemin | Contenu |
|---|---|
| `INVENTAIRE_DES_DONNEES.md` | Pour chaque étape de l'App Flow (233) et chaque exigence du PRD (167) : ce qui est lu, écrit, et par qui |
| `QUESTIONS.md` | Questions posées au fondateur et leurs réponses, choix de méthode, écarts relevés dans les documents validés |
| `ecrans/BLOC_01.md` à `BLOC_13.md` | Relevé des données de chaque planche web, écran par écran |
| `schema/01` à `13_*.prisma` | Sources du schéma, une par domaine, en forme courte : rôle, source et règles de chaque table en commentaires |
| `schema.prisma` | Le schéma Prisma assemblé, celui de l'annexe A. Ne pas le modifier à la main |
| `sql/1_avant_les_tables.sql`, `sql/2_apres_les_tables.sql` | Le SQL complémentaire de l'annexe B, dans l'ordre où il s'applique |
| `sql/exemples/recherche_profils.sql` | La requête de recherche de profils du chapitre 6, exécutée par le banc d'essai |
| `chapitres/00` à `14_*.md` | Le texte du document, chapitre par chapitre ; les repères `{{…}}` sont remplis à l'assemblage |
| `outils/construire.py` | Assemble `schema.prisma`, les fiches du chapitre 4 et le document |
| `outils/executer.mjs` | Exécute le schéma dans un PostgreSQL en mémoire et éprouve chaque règle |
| `outils/verifier.py` | Lance tout et compte les défauts |
| `outils/prisma_jetable/` | Dossier jetable : Prisma et PGlite, sans projet ni base |
| `construit/` | Sorties : `tables.md`, `prisma.sql`, `execution.txt`, `verification.txt` |

## Forme courte des sources

Dans `schema/*.prisma`, une table s'écrit ainsi :

```
model Nom {
  // @role Ce qu'elle est.
  // @source D-xxx, F-…, étape
  // @regle Une règle à tenir (plusieurs lignes possibles).
  champ Type attributs // Sens du champ
  lien Autre @rel(lienId, Cascade, nomInverse)
  @@index([champ])
}
```

`Uuid`, `Instant`, `Date` et `Montant` sont des types courts que l'assemblage traduit. `@rel(clé, action, inverse)` écrit la relation et son inverse. Les noms de tables et de colonnes en base sont produits par l'assemblage.

## Modifier et vérifier

1. Modifier une source (`schema/`, `sql/`, `chapitres/`, l'inventaire).
2. Assembler : `python outils/construire.py --doc`.
3. Vérifier d'un seul bloc : `python outils/verifier.py`. Le total doit être 0 ; la sortie est gardée dans `construit/verification.txt`, celle des essais dans `construit/execution.txt`.

Le vérificateur demande Python avec `pglast`, et Node avec le contenu de `outils/prisma_jetable/` (`npm install` dans ce dossier s'il manque).

## Ce que la vérification prouve, et ce qu'elle ne prouve pas

Elle prouve : que chaque étape de l'App Flow et chaque exigence du PRD a sa ligne à l'inventaire ; que chaque table sert au moins l'une d'elles et porte une source qui existe ; que le schéma est valide pour Prisma ; que le schéma et son SQL s'exécutent sur PostgreSQL 17 et refusent, pour la bonne raison, chaque écriture que les règles interdisent ; que la requête de recherche ne rend que les profils admis ; que le document décrit chaque table, donne à chacune une règle d'accès et un sort, nomme chaque état dans une machine à états, et reprend mot pour mot le schéma et le SQL exécutés.

Elle ne prouve pas : le comportement sur Neon et avec Prisma Migrate dans un vrai dépôt ; les performances à volume réel (index de sens, calculs d'indicateurs) ; l'algorithme de masquage complémentaire, qui est décrit et non codé ; que les passages des machines à états sont complets au regard des écrans, au-delà de la présence de chaque état ; le rendu du diagramme du chapitre 3.
