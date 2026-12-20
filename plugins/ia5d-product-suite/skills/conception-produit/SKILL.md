---
name: conception-produit
description: >
  Mène la conception complète d'un produit numérique avant toute ligne de code, selon la méthode
  éprouvée sur Fabara : six documents dans l'ordre (PRD, TRD, App Flow, UX/UI Design, Backend Schema,
  Implementation Plan), chacun précédé d'un brainstorming avec le fondateur, tracé dans un registre
  unique de décisions (D-xxx), vérifié en machine et clos par le prompt de reprise du document suivant.
  Utiliser ce skill dès que l'utilisateur veut « rédiger un PRD », « faire le TRD », « les specs du
  produit », « le document d'exigences », « la cartographie des parcours / l'app flow », « le schéma de
  la base / du backend », « le plan d'implémentation », « cadrer un projet », « les documents de
  conception », « préparer le développement », « structurer mon projet comme Fabara », ou lance un
  nouveau SaaS, une plateforme ou une application à spécifier, même s'il ne cite qu'un seul de ces
  documents ou reprend un projet déjà commencé. Remplace l'ancien skill prd-tech-writer.
---

# Conception produit : six documents avant le code

Ce skill transforme une vision de fondateur en un dossier de conception qu'une équipe (ou Claude Code)
peut développer sans inventer de choix produit pour combler des silences. Il reprend la méthode suivie
sur Fabara (`references/exemples/fabara/`), où elle a produit un PRD de 164 exigences, un App Flow de
233 étapes, 202 écrans, un schéma de 107 tables et un plan de 19 lots, tous reliés entre eux.

Le principe tient en une phrase : **Claude propose, le fondateur tranche, le registre retient, la machine
vérifie.** Chaque document a une fonction propre, renvoie aux autres au lieu de les recopier, et ne
devient une référence qu'une fois validé.

## Les six documents

| N° | Document | Il dit | Guide à lire |
|---|---|---|---|
| 01 | PRD | Ce que le produit doit faire et selon quelles règles (exigences vérifiables) | `references/documents/01_prd.md` |
| 02 | TRD | Avec quoi et comment il est construit (stack comparée, architecture, sécurité, coûts) | `references/documents/02_trd.md` |
| 03 | App Flow | Les étapes de chaque parcours, écran par écran, avec leur statut | `references/documents/03_app_flow.md` |
| 04 | UX/UI Design | La stratégie des écrans, le système de design, l'inventaire des écrans | `references/documents/04_ux_ui.md` |
| 05 | Backend Schema | Ce que le produit enregistre, dans quel état, et qui peut le lire ou l'écrire | `references/documents/05_backend_schema.md` |
| 06 | Implementation Plan | Les lots, leurs dépendances, leur ordre et la preuve de chacun | `references/documents/06_implementation_plan.md` |

L'ordre compte : chaque document prend les précédents validés comme entrées. On peut revenir sur un
document validé, mais par une nouvelle version tracée au registre, jamais en silence.

## Fichiers de référence

| Fichier | Quand le lire |
|---|---|
| `references/methode/00_methode.md` | Toujours, au début : statuts, identifiants, registre, brainstorming, vérification, validation |
| `references/methode/01_structure_projet.md` | Quand le projet n'a pas encore sa structure de pilotage (registre, sources, CLAUDE.md) |
| `references/methode/02_prompt_de_reprise.md` | À la fin de chaque document, pour écrire le prompt du suivant |
| `references/documents/0N_*.md` | Le guide du document en cours, en entier, avant d'écrire |
| `references/exemples/fabara/` | Le modèle de niveau : lire le document Fabara du même rang (voir son `LISEZMOI.md`) |
| `references/stacks/*.md` | Au TRD seulement : catalogue des stacks IA5D, candidates à comparer, jamais retenues par défaut |
| `scripts/verifier_tracabilite.py` | À la fin de chaque document, pour prouver les liens entre documents |

Les exemples Fabara servent à calibrer le niveau de détail, le ton et la forme. Leur contenu (boursiers
guinéens, recruteurs, institutions) appartient à Fabara : ne jamais le recopier dans un autre projet.

## Déroulé d'une session

Une conversation produit, en général, un document. Le travail est long : il vaut mieux un document
complet et validé qu'une ébauche de six.

### 1. Se situer

- Trouver la racine du projet et son dossier de conception (Fabara : `12_Conception_produit/`).
- Lire, dans cet ordre : le `CLAUDE.md` du projet, la demande originale du fondateur (`01_Sources/`),
  le registre (`00_Pilotage/DECISIONS.md`), les questions ouvertes, le standard rédactionnel, les leçons
  (`tasks/lessons.md`) s'il y en a, puis les documents de conception déjà validés.
- Établir quel document est le prochain, d'après le README du dossier de conception. Si l'utilisateur en
  demande un autre, vérifier que ses entrées existent ; sinon le dire en une phrase et proposer l'ordre.
- Sans structure de pilotage, la créer d'abord (`references/methode/01_structure_projet.md`), en
  copiant mot pour mot la demande du fondateur dans `01_Sources/`.

### 2. Lire en entier, puis inventorier

Lire le guide du document, l'exemple Fabara du même rang, puis toutes les entrées en entier avant de
proposer quoi que ce soit. Dresser ensuite l'inventaire propre au document (le guide dit lequel) : il
nourrit à la fois les questions et la vérification finale.

### 3. Brainstormer sur les seules vraies décisions

Relever ce qu'aucun document ni décision ne tranche. Puis trier :

- **Choix de méthode ou de détail technique** : Claude le prend lui-même, au mieux du produit, l'écrit
  comme « proposé » et le montre à la validation. Le fondateur prend presque toujours ces
  recommandations ; l'interroger dessus lui fait perdre du temps.
- **Vraie décision de produit** (périmètre, règle métier, ce que voit chaque acteur, ce qui est payant,
  la stack quand elle engage le projet) : la poser au fondateur, **une question à la fois**, avec la
  recommandation de Claude et sa raison en quelques phrases, et les options écartées.

Chaque réponse entre aussitôt au registre (`references/methode/00_methode.md`, section registre).
Le fondateur peut répondre en dictant : reformuler la décision en une phrase avant de l'écrire, et
conserver l'origine (choix explicite, recommandation validée, précision).

### 4. Rédiger

Suivre la structure du guide, adaptée au projet : une section qui ne sert pas ce produit disparaît, un
sujet propre au produit en gagne une. Chaque élément porte sa source (`D-xxx`, exigence, étape) ou sa
marque de statut. Ce qui n'est pas tranché devient une question ouverte visible à l'endroit où il pèse,
jamais un choix implicite.

### 5. Vérifier en machine, d'un seul bloc

Lancer `scripts/verifier_tracabilite.py` (et les contrôles propres au document que le guide indique),
montrer la sortie, puis dire clairement ce qui n'est pas vérifié. Un défaut se corrige à la racine avant
de présenter.

```bash
python3 <chemin-du-skill>/scripts/verifier_tracabilite.py --racine <racine-du-projet>
```

### 6. Présenter, puis clore après validation

Présenter le lien du document, ce qui a été décidé pendant la session, les choix marqués « proposé »
et ce qui reste ouvert. Après la validation du fondateur, et seulement après :

1. Le registre : la décision de validation (lire le dernier numéro juste avant d'écrire).
2. L'en-tête du document : version 1.0 « validée par le fondateur (D-xxx) », et son historique.
3. Le README du dossier de conception (état du document) et le `CLAUDE.md` (état de la conception).
4. Les leçons, si le fondateur a corrigé la manière de travailler.
5. Le prompt de reprise du document suivant, écrit dans `tasks/` et donné **en entier** dans un bloc
   de code (`references/methode/02_prompt_de_reprise.md`).

## Règles qui tiennent la méthode

- **Rien n'est inventé.** Ce qu'aucun document ne tranche est une question ou une proposition marquée,
  jamais un fait. Une hypothèse écrite dans une note n'est pas une décision.
- **Le registre est unique et prime.** Une exigence qui contredit une décision est une erreur du document.
  Une décision qui en remplace une autre le dit (« remplace D-043, dernier point »).
- **Un document validé ne se corrige pas en silence.** Un écart trouvé plus tard s'écrit, revient au
  fondateur ou se tranche en senior s'il ne touche qu'un libellé, puis passe par une nouvelle version et
  une ligne d'historique.
- **Aucune technologie par défaut.** Le TRD compare les options sur les besoins du projet ; le catalogue
  IA5D et l'existant sont des critères, pas des réponses (Fabara, D-036).
- **Pas de MVP imposé.** Le projet est décrit dans toute son ambition ; les phases ordonnent la
  réalisation sans rien retirer.
- **Le réglementaire ne freine pas la conception** (Fabara, D-037) : sécurité et règles d'accès restent
  des exigences produit ; les questions juridiques se notent et se traitent à part.
- **Aucune estimation en heures** dans le plan d'implémentation : un lot se décide sur son contenu, ses
  dépendances et ce qui se vérifie d'un bloc.
- **Aucune ligne de code de l'application** avant la validation du plan d'implémentation. Le schéma
  Prisma du Backend Schema est une annexe de référence, pas un dépôt.
- **Le design vise le premium.** L'UX/UI se prépare sur de vraies références regardées en grand
  (Dribbble, galeries de sites primés, produits exigeants), se montre en esquisses avant la production,
  et vaut pour chaque espace, outils internes compris.
- **Écrire pour un lecteur qui n'a pas suivi les échanges** : français précis et sobre, point essentiel
  d'abord, tableaux pour ce qui se compare, aucune répétition décorative, aucune promesse absolue.
- **Parler au fondateur simplement et court**, dans sa langue, à chaque message ; une seule question à
  la fois ; montrer la sortie qui prouve avant de dire qu'une chose est faite.

## Liens avec les autres skills de la suite

- `charte-graphique` (ou `document-premium` s'il est installé) : la charte et le livre de marque, après
  ou pendant l'UX/UI design.
- `maquette` : les planches d'écrans, à partir de l'inventaire de l'UX/UI et du système de design.
- `spec-stories` : la SPEC et les user stories de chaque lot, au premier temps du cycle d'un lot que
  fixe le plan d'implémentation.
- `claude-code-setup` : la préparation du dépôt, au lot 0 du plan.
