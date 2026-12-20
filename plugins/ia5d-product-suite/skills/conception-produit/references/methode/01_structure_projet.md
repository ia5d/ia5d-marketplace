# Structure d'un projet

À créer quand le projet n'a pas encore de pilotage. Si le projet a déjà sa structure (dossiers numérotés
différents, registre ailleurs), la garder et s'y adapter : la méthode compte, pas les numéros.

## Arborescence

```
<projet>/
├── CLAUDE.md                     Contexte permanent : ordre de lecture, méthode, état de la conception
├── README.md                     Vue d'ensemble, pour un humain
├── 00_Pilotage/
│   ├── DECISIONS.md              Registre unique (D-xxx)
│   ├── QUESTIONS_OUVERTES.md     Ce qui n'est pas tranché (Q-xx)
│   └── STANDARD_REDACTIONNEL.md  Règles d'écriture et statut des informations
├── 01_Sources/                   Demandes du fondateur, copiées mot pour mot, datées
├── 02_Recherche/                 Études, preuves, sources
├── 03_Brainstorming/             Notes exploratoires, jamais validées par elles-mêmes
├── 06_Design/                    Inspirations, charte, logos, jetons
├── 10_Conception_produit/        Les six documents (Fabara : 12_Conception_produit)
│   ├── README.md                 État de chaque document
│   ├── 01_PRD.md
│   ├── 02_TRD.md
│   ├── 03_App_Flow/              00_INDEX.md + un fichier par parcours
│   ├── 04_UX_UI_Design.md
│   ├── 05_Backend_Schema.md      + 05_Backend_Schema/ (atelier : inventaire, questions, sources, outils)
│   └── 06_Implementation_Plan.md + 06_Implementation_Plan/ (atelier : carte des dépendances, questions)
└── tasks/
    ├── todo.md                   Une section par document, cochée au fil de l'eau
    ├── lessons.md                Corrections du fondateur sur la manière de travailler
    └── PROMPT_*.md               Prompts de reprise
```

Les dossiers sans contenu utile peuvent rester vides. Le code de l'application vit dans un autre dépôt,
créé au lot 0 du plan d'implémentation ; son `CLAUDE.md` dit où lire les documents de conception.

## `01_Sources/AAAA-MM-JJ_PROMPT_FONDATEUR.md`

```markdown
# Demande du fondateur — <objet>

Date : <date>. Nature : message du fondateur, reproduit tel quel, sans correction.

---

<texte intégral, même dicté, même bruité>
```

Ne jamais réécrire ni résumer ce texte à sa place : les décisions ultérieures le précisent ou le
corrigent, et le registre le dit.

## `00_Pilotage/DECISIONS.md`

```markdown
# Registre des décisions

Ce registre fait foi. Une décision ultérieure prime sur une antérieure quand elle le dit.
Lire le dernier numéro avant d'écrire.

## D-001 — <titre>
Date : <date>. Statut : <choix explicite du fondateur | recommandation de Claude validée | …>.

<La décision et ses conséquences.>
```

## `00_Pilotage/QUESTIONS_OUVERTES.md`

```markdown
# Questions ouvertes

| ID | Question | Pourquoi elle compte | Bloque | Statut |
|---|---|---|---|---|
| Q-01 | … | … | <document ou bloc> | Ouverte |
```

## `00_Pilotage/STANDARD_REDACTIONNEL.md`

Reprendre celui de Fabara (`../exemples/fabara/pilotage/STANDARD_REDACTIONNEL.md`) en l'adaptant :
ligne éditoriale, statut des informations, construction des documents, relecture avant livraison.

## `10_Conception_produit/README.md`

```markdown
# Conception produit

Six documents avant toute ligne de code (D-xxx), dans cet ordre.

| N° | Document | Fichier | État |
|---|---|---|---|
| 01 | PRD | `01_PRD.md` | À produire |
| 02 | TRD | `02_TRD.md` | À produire |
| 03 | App Flow | `03_App_Flow/` | À produire |
| 04 | UX/UI Design | `04_UX_UI_Design.md` | À produire |
| 05 | Backend Schema | `05_Backend_Schema.md` | À produire |
| 06 | Implementation Plan | `06_Implementation_Plan.md` | À produire |
```

États : À produire, En rédaction (version 0.x), Validé (D-xxx), Révisé en 1.n (D-xxx).

## `CLAUDE.md` du projet

```markdown
# Contexte permanent : <produit>

## Lecture avant tout travail
1. `01_Sources/<prompt fondateur>` : la demande originale, intacte.
2. `00_Pilotage/DECISIONS.md` : elles priment sur le prompt quand elles le précisent.
3. `00_Pilotage/QUESTIONS_OUVERTES.md` : ne pas les trancher à la place du fondateur.
4. `00_Pilotage/STANDARD_REDACTIONNEL.md`.
5. `tasks/lessons.md`.

## Le projet en une phrase
…

## Méthode
Six documents de conception avant toute ligne de code, dans `10_Conception_produit/`. Claude propose,
le fondateur tranche, chaque décision entre au registre. Aucune technologie retenue par défaut.

## État de la conception
| Document | État |
|---|---|
| PRD | … |

## Règles de travail du fondateur
<langue, ton, une question à la fois, pas de build sans demande, commits, etc.>
```

Mettre à jour la section « État de la conception » à chaque validation.
