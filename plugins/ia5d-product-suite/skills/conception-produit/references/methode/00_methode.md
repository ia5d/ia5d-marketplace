# La méthode, commune aux six documents

Tirée du projet Fabara (novembre 2026), où elle a été appliquée de bout en bout. Les numéros cités
(D-035, D-036…) renvoient au registre de Fabara ; un extrait est dans `../exemples/fabara/pilotage/`.

## Sommaire

1. Statut des informations
2. Identifiants
3. Le registre des décisions
4. Les questions ouvertes
5. En-tête, version et historique d'un document
6. Le brainstorming
7. La vérification en machine
8. La validation
9. Les leçons
10. Ce que le fondateur a corrigé sur Fabara, et qui vaut partout

---

## 1. Statut des informations

Chaque élément d'un document dit d'où il vient. Le lecteur doit pouvoir distinguer en un regard ce qui
est acquis de ce qui reste à confirmer.

| Marque | Sens | Exemple |
|---|---|---|
| `D-xxx` | Décision validée par le fondateur, inscrite au registre | `D-126` |
| `A-xx` | Arbitrage pris pendant la rédaction d'un document et validé avec lui | `A-04` (PRD, section des arbitrages) |
| `P` ou **(proposé)** | Proposition de Claude ou reprise du corpus, retenue en attendant confirmation | « Monorepo pnpm et Turborepo **(proposé)** » |
| `QO-xx`, `QT-xx` | Question ouverte, produit ou technique, rangée en fin de document | `QO-03` |
| Témoignage | Ce que dit le fondateur, attribué, non généralisé | « selon le fondateur » |
| Fait sourcé | Source, date et limites | « au tarif affiché le 8 novembre 2026 » |

Dans l'App Flow, une étape porte en plus un statut : **Décidée** (découle d'une décision ou d'une
exigence validée, citée), **Proposée** (ajoutée par Claude pour combler un manque), **Ouverte**
(question sans réponse). Une étape peut être décidée dans son principe et proposée dans son détail.

## 2. Identifiants

Un identifiant n'est jamais réutilisé. Un élément retiré reste mentionné dans l'historique.

| Objet | Forme | Où il est défini |
|---|---|---|
| Décision | `D-001`, `D-002`… | Registre |
| Question ouverte du projet | `Q-01`… | `00_Pilotage/QUESTIONS_OUVERTES.md` |
| Exigence fonctionnelle | `F-<DOMAINE>-nn` : `F-CPT-01`, `F-OPP-12` | PRD, section des exigences |
| Règle métier transverse | `RM-nn` | PRD |
| Exigence de qualité | `Q-nn` dans le PRD (ou `REQ-Q-nn` si `Q-` sert déjà aux questions du projet) | PRD |
| Arbitrage du PRD | `A-nn` | PRD |
| Question ouverte d'un document | `QO-nn` (PRD), `QT-nn` (TRD) | Fin du document |
| Étape de parcours | `<PARCOURS>-nn` : `INS-02`, `CAN-13`, `SOL-06` | Fichier du parcours, App Flow |
| Écran ou plan d'écran | `<ÉTAPE>-<support>[-<état>]` : `SOL-06-t` | UX/UI, inventaire |
| Table | Nom de modèle du domaine : `ProfilTalent`, `Demarche` | Backend Schema, chapitre des tables |
| Lot | `Lot 0`, `Lot 1`… | Plan d'implémentation |
| Choix de méthode | `M-nn` | Document qui le prend |

Préfixes de domaine : courts (3 à 5 lettres), en majuscules, tirés du vocabulaire du produit, fixés au
PRD et repris partout. Les identifiants vivent dans le texte, en `code`, pour que la machine les trouve.

## 3. Le registre des décisions

Un seul registre par projet : `00_Pilotage/DECISIONS.md`. Il fait foi. Il grandit vite (Fabara : plus de
250 décisions en un mois) ; c'est normal, chaque document validé y ajoute ses arbitrages.

Forme d'une entrée :

```markdown
## D-042 — Socle technique : un backend unique pour le web et le mobile
Date : 8 novembre 2026. Statut : recommandation de Claude validée par le fondateur (TRD, bloc 1).

Ce qui est décidé, en quelques phrases, avec ses conséquences concrètes.

Écartés : les options rejetées et pourquoi, en une phrase chacune.
```

Statuts usuels : « choix explicite du fondateur » ; « recommandation de Claude validée par le
fondateur » ; « précision explicite du fondateur » ; « validation explicite du fondateur » (d'un document
ou d'un parcours) ; « exigence explicite du fondateur ». Une décision qui en remplace une autre le dit
dans son statut, et l'ancienne reçoit en italique : *Ce point est remplacé par D-048.*

Règles :
- Lire le dernier numéro juste avant d'écrire : une autre conversation peut écrire en même temps.
- Ajouter par l'outil d'édition, sans réécrire le fichier par un script (fins de ligne, écritures
  concurrentes).
- Ne jamais créer une décision au nom du fondateur. Ce qu'il n'a pas tranché reste proposé.
- Une décision dit ce qui change dans quels documents (« PRD 1.2, section 11 et TRD 1.1 »).

## 4. Les questions ouvertes

Une question ouverte reste visible jusqu'à sa réponse. Elle dit ce qu'elle bloque.

| ID | Question | Bloc concerné | Bloque la phase 1 ? |
|---|---|---|---|
| QO-03 | Méthode précise de confirmation : justificatifs, délais, contestation | Organisations | Non, la revue manuelle suffit au lancement |

Une question tranchée garde sa ligne : « Tranchée : … (D-063) ». Elle ne disparaît pas.

## 5. En-tête, version et historique d'un document

Chaque document commence par un tableau d'en-tête, puis une phrase en gras qui dit sa fonction :

```markdown
# PRD — <Produit>

**Document d'exigences produit**

| | |
|---|---|
| Version | 1.0 — validée par le fondateur (D-041) |
| Date | 8 novembre 2026 |
| Produit | <Nom> — <domaine> |
| Entrées | <documents et décisions lus, avec leurs versions> |
| Documents suivants | TRD, App Flow, UX/UI design, schéma du backend, plan d'implémentation |

Ce document dit **ce que le produit doit faire et selon quelles règles**. Il ne choisit ni technologie,
ni schéma de base de données, ni apparence : ces choix ont chacun leur document.
```

Versions : `0.x` en rédaction, `1.0` à la validation, puis `1.1`, `1.2`… à chaque révision validée.
Le document finit par son historique :

```markdown
## Historique

| Version | Date | Changements |
|---|---|---|
| 0.1 | 8 novembre 2026 | Première rédaction à partir du corpus et des arbitrages A-01 à A-13 |
| 1.0 | 8 novembre 2026 | Validation du fondateur (D-041) |
| 1.1 | 8 novembre 2026 | Démonstration sur le service réel (D-048) : section 11 réécrite |
```

Un document cite les versions qu'il a lues. Quand un document amont change, l'aval note la nouvelle
version dans son en-tête au prochain passage.

## 6. Le brainstorming

Avant chaque document, Claude relève ce que les entrées ne tranchent pas et le règle avec le fondateur.
Le but est d'arriver à un document qu'il valide sans surprise.

Comment préparer :
- Lire les entrées en entier ; dresser l'inventaire du document (son guide dit lequel).
- Lister les points ouverts. Pour chacun, chercher d'abord la réponse dans le registre, le corpus et
  les documents validés : une question dont la réponse est écrite quelque part irrite à juste titre.
- Trier : choix de méthode ou détail technique (Claude décide, marque « proposé », montre à la
  validation) ; vraie décision de produit (au fondateur).

Comment poser une question :
- Une seule à la fois, dans un message court.
- Le contexte en une ou deux phrases, la recommandation de Claude, sa raison, les options écartées.
- Quand il y a plusieurs options, les nommer clairement pour qu'il puisse répondre d'un mot.
- Par blocs cohérents pour les gros sujets (le TRD de Fabara s'est décidé en quatre blocs : socle,
  données, IA et connexion, hébergement), chaque bloc validé entrant au registre avant le suivant.

Ce que Claude ne fait pas : relancer un questionnaire général, demander ce qu'il peut décider en senior,
reposer une question à laquelle le fondateur n'a pas répondu, présenter une hypothèse comme une décision.

## 7. La vérification en machine

Un document de conception se vérifie comme du code : par un script, d'un seul bloc, à la fin.

- `scripts/verifier_tracabilite.py` contrôle les liens entre documents : identifiants uniques,
  exigences couvertes par les parcours, étapes couvertes par l'inventaire des écrans, l'inventaire des
  données et les lots, tables affectées à un lot, décisions citées présentes au registre, absence
  d'estimation en heures dans le plan.
- Chaque guide ajoute ses contrôles propres (Fabara : `prisma validate` dans un dossier jetable pour le
  schéma, exécution du SQL sur un PostgreSQL en mémoire, comptage des renvois entre étapes).
- Montrer la sortie au fondateur. Puis dire ce que la vérification **ne prouve pas** : c'est une partie
  du livrable, pas une excuse (Fabara, schéma : « elle ne prouve pas le comportement sur Neon, les
  performances à volume réel, l'algorithme de masquage, qui est décrit et non codé »).

## 8. La validation

Le fondateur valide un document, un parcours ou un bloc de décisions par un message explicite. Alors :
1. Décision de validation au registre, avec ce qui a été validé « propositions comprises » le cas échéant.
2. Version 1.0 dans l'en-tête, ligne d'historique.
3. README du dossier de conception : le document passe à « Validé (D-xxx) ».
4. `CLAUDE.md` du projet, section « État de la conception ».
5. Prompt de reprise du document suivant, écrit dans `tasks/` et donné en entier.

Une validation partielle se trace aussi : un parcours de l'App Flow, un bloc du TRD, une partie de l'UX.

## 9. Les leçons

Chaque correction du fondateur sur la manière de travailler entre dans `tasks/lessons.md` :

```markdown
## 14 novembre 2026 : <la leçon, en une phrase>
<Ce qui s'est passé, avec ses mots entre guillemets quand ils sont parlants.>
Application : <la règle qui en découle, formulée pour la prochaine fois>.
```

On relit les leçons au début de chaque session. Une rechute se note comme telle.

## 10. Ce que le fondateur a corrigé sur Fabara, et qui vaut partout

- **Trancher en senior.** Un écart entre un écran et un document se tranche au mieux du produit (le PRD,
  l'App Flow et le registre priment sur un libellé), s'écrit et se montre à la validation ; seules les
  vraies décisions de produit remontent.
- **Les recommandations sont presque toujours prises.** Donner le choix et sa raison, puis avancer sur ce
  qui n'est qu'un choix de méthode ; ce que le fondateur s'est réservé lui est toujours montré.
- **Une question pratique appelle une réponse pratique** : les étapes, dans l'ordre, simplement.
- **Ne pas alourdir la conception de réglementaire.**
- **Une tâche reportée prend un moment proche**, avec une case dans son sprint, pas un rappel recopié de
  prompt en prompt.
- **Le premium vaut partout.** Un outil interne n'excuse pas une forme commune ; une page qui pourrait
  être celle de n'importe quelle startup se refait. Une direction visuelle se montre en esquisses avant
  la production. Une piste de couleur ne s'écarte qu'après la même mesure et la même esquisse que les
  autres ; demander d'abord au fondateur s'il a une teinte en tête.
- **Un écran sans défaut n'est pas encore un écran de vrai produit** : la barre est le niveau des
  meilleures applications regardées en grand, pas l'absence d'erreur mesurée.
- **Tous les messages dans la langue du fondateur**, même au milieu d'une passe technique.
