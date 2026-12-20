# Plan d'implémentation de Fabara

**Lots, dépendances, ordre et vérification**

| | |
|---|---|
| Version | 1.3, validée par le fondateur (D-223) ; révisions D-224, D-225, D-254 |
| Date | 15 novembre 2026 |
| Produit | Fabara, fabara.tech |
| Entrées | [PRD, version 1.13](01_PRD.md), [TRD, version 1.6](02_TRD.md), [App Flow](03_App_Flow/00_INDEX.md) (index et dix parcours), [UX/UI, version 1.29](04_UX_UI_Design.md) et les planches validées, web et mobiles, [schéma du backend, version 1.0](05_Backend_Schema.md), le [registre des décisions](../00_Pilotage/DECISIONS.md) jusqu'à D-225 |
| Suite | Le développement, lot par lot : le cadrage de chaque lot avec Fable 5.2, son implémentation avec Opus 5.5 dans une conversation neuve (D-224) |

Ce document dit **dans quel ordre Fabara se construit, et comment chaque partie se prouve**. Il compte 19 lots. Chaque exigence de phase 1 du PRD (164), chaque étape de l'App Flow (233), chaque table du schéma (107) et chaque écran de l'inventaire (202) appartient à un lot, et aucun lot ne dépend d'un lot placé après lui : un script le vérifie sur ce document même. Il ne décide rien du produit : ce qu'aucun document ne tranche est une question pour le fondateur (chapitre 10). Il ne contient aucune charge horaire : un lot se décide sur son contenu, ses dépendances et la taille de ce qui se vérifie d'un bloc.

### Lire ce document

| Pour savoir | Aller au |
|---|---|
| Ce que le plan tient, règle par règle | chapitre 1 |
| Le dépôt, les environnements, les comptes à ouvrir et ce que le fondateur fait lui-même | chapitre 2 |
| Comment un lot se mène et ce que « fait » veut dire | chapitre 3 |
| La liste des lots et leurs dépendances d'un regard | chapitre 4 |
| Le détail d'un lot : ce qu'il livre, son périmètre, sa vérification, ses preuves | chapitre 5 |
| L'ordre de réalisation et ce qui se mène en parallèle | chapitre 6 |
| Ce qui est servi au concours, et ce qui suit | chapitre 7 |
| Où se prouve ce que le schéma n'a pas prouvé | chapitre 8 |
| Les risques et leurs parades | chapitre 9 |
| Ce qui revient au fondateur, et les réglages renvoyés à la SPEC d'un lot | chapitre 10 |
| Les décisions, les choix de méthode et les écarts | chapitre 11 |

---

## 1. Ce que le plan tient

| Règle | Ce qui la tient dans le plan | Source |
|---|---|---|
| Le chemin du pitch passe d'abord | Les lots 0 à 10 font tourner les trois temps du pitch en vrai, sur le jeu de démonstration ; un gel précède le concours | D-218, TRD 20 |
| Les quatre espaces réellement opérationnels restent la cible | Les lots 11 à 18 les complètent, jusqu'à la recette d'ouverture | D-038 |
| Rien de la phase 1 n'est oublié | Chaque exigence, chaque étape, chaque table et chaque écran a son lot ; le script le prouve | D-011, PRD 13 |
| Un lot ne dépend jamais de la suite | Dépendances déclarées, et recalculées à partir de ce que chaque étape lit et écrit | Inventaire des données |
| Un lot se vérifie d'un seul bloc, à la fin | Le bloc de vérification du chapitre 3, lancé une fois tout le lot écrit | Cycle du fondateur, TRD 18 |
| La matrice des droits est un critère de recette bloquant | Chaque lot passe les lignes de la matrice qu'il touche ; le dernier la passe entière | TRD 6.2, schéma 7.4 |
| Le réemploi commence par un inventaire vérifié | Chaque brique reprise de Fabara CV repasse ses tests d'origine avant toute adaptation | TRD 16 |
| Ce que le schéma n'a pas prouvé se prouve tôt | Neon et Prisma Migrate au lot 0 ; le masquage au lot 8 ; les volumes aux lots 5, 8 et 18 | D-216 |
| Le web d'abord, pensé pour le téléphone ; aucun code d'application mobile | Chaque lot se prouve à 390 px et sur ordinateur ; le dossier de l'application mobile n'est pas créé | D-039, Q-01 |
| Rien n'est payant ni bridé pour un talent | Une seule limite d'usage de l'IA, la même pour tous | D-010, RM-14 |
| Le bon modèle à chaque temps d'un lot | Fable 5.2 cadre, Opus 5.5 implémente, un écart de fond revient à Fable ; la session annonce son modèle en ouvrant le lot (3.6) | D-224 |
| Aucune estimation en heures | Le script refuse toute durée chiffrée dans ce document | Règle du fondateur |

---

## 2. Le socle

### 2.1 Le dépôt

Le dépôt de l'application est `Kaaramo/fabara`, privé (D-219). Il n'est créé qu'après la validation de ce plan (D-029). Son organisation est celle du TRD (section 3) : un dépôt unique géré avec pnpm et Turborepo, `apps/web`, et les paquets `core`, `contracts`, `db`, `client`, `rendu-cv`, `ia`, `emails`, `ui` et `config`. Le dossier `apps/mobile` n'est pas créé (D-039).

Sur le poste, le dépôt vit dans `<projets>\fabara-app`, à côté du dossier du projet : Windows ne distingue pas `fabara` de `Fabara`, et le dossier du projet n'est pas un dépôt (M-09). Les six documents de conception restent dans le dossier du projet ; le `CLAUDE.md` du dépôt dit où les lire. Le registre des décisions reste unique : `00_Pilotage/DECISIONS.md`.

| Dans le dépôt | Contenu |
|---|---|
| `CLAUDE.md` | Le contexte du dépôt : où sont les documents de conception, les règles du fondateur, l'état des lots |
| `docs/specs/lot-NN/` | La SPEC et les user stories du lot, toujours en couple |
| `docs/superpowers/plans/` | Le plan d'implémentation de chaque lot, daté |
| `docs/preuves/lot-NN/` | Les sorties, les captures et les relevés de la vérification du lot |
| `tasks/todo.md`, `tasks/lessons.md` | Le suivi coché au fil de l'eau, et les leçons |

Règles du dépôt, celles du fondateur : un commit local se fait librement ; pousser et mettre en ligne ne se font que sur sa demande écrite ; aucune compilation de production ne se lance sans sa demande ; aucun message de commit ne nomme un assistant, ce qui se contrôle avant la première poussée ; une vérification qui doit bloquer un commit se lance seule, et sa sortie se lit avant de commiter.

### 2.2 Les environnements

Ceux du TRD (section 14), sans instance de démonstration ni second compte chez un fournisseur (D-048).

| Environnement | Adresse | Base | Sert à |
|---|---|---|---|
| Local | localhost | Branche Neon de développement | Écrire un lot |
| Test | Aucune | Branche Neon de test, vidée à chaque lancement des parcours de bout en bout ; la suite refuse de tourner sur une autre base | Vérifier un lot |
| Essais à volume | Aucune | Branche Neon jetable, créée puis supprimée par l'essai | Mesurer la recherche et les calculs |
| Prévisualisation | Adresse Vercel par branche | Branche Neon par branche | Relire une modification |
| Production | fabara.tech | Base de production | Le jeu de démonstration pour le concours, les comptes réels ensuite |

La production reste fermée aux moteurs de recherche jusqu'à l'ouverture. Ses secrets ne sont jamais ceux du poste : le contrôle des variables, repris de Fabara CV, refuse une mise en ligne qui les confondrait.

### 2.3 Ce que le fondateur fait lui-même

Aucun secret n'est saisi par Claude ni écrit dans le dépôt : chaque clé est posée par le fondateur, dans Vercel et dans le fichier d'environnement du poste. Ce tableau part du choix M-10, validé avec le document : les comptes déjà ouverts pour Fabara CV servent aussi à Fabara, avec un projet neuf dans chacun.

| Service | Sert à | Ce que le fondateur fait | Attendu au lot |
|---|---|---|---|
| GitHub | Le dépôt et l'intégration continue | Créer `Kaaramo/fabara`, privé | 0 |
| Domaine fabara.tech | L'adresse du service et l'envoi des e-mails | L'acheter s'il ne l'est pas ; le relier à Vercel | 0 |
| Vercel | Le site et l'API ; la formule Pro pour un usage commercial (TRD 19) | Créer le projet, y poser les variables d'environnement | 0 |
| Neon | La base PostgreSQL et ses branches | Créer le projet et ses branches de production, de développement et de test | 0 |
| Cloudflare R2 | Les fichiers privés | Créer le seau et ses clés | 0 |
| Upstash Redis | Les limites d'usage | Créer la base | 0 |
| Sentry, PostHog | Les erreurs, l'usage | Créer les deux projets | 0 |
| Inngest | Les tâches de fond | Créer l'application et la relier à Vercel | 0 |
| Anthropic | L'IA ; la clé du compte qui porte les crédits (D-044) | Créer la clé | 0 |
| Resend | Les e-mails, depuis fabara.tech authentifié | Authentifier le domaine d'envoi, créer la clé | 1 |
| Cloudflare Turnstile | La protection de l'inscription et de la connexion | Créer les clés | 1 |
| Google | La connexion par Google | Créer le client de connexion | 1 |
| Application d'authentification | La double vérification de l'administrateur | L'installer sur son téléphone, y inscrire son compte | 1 |
| Apify | L'import d'un profil LinkedIn | Créer le jeton | 2 |
| Voyage ou OpenAI | La recherche par sens, selon l'essai comparatif (QT-01) | Ouvrir le compte retenu, créer la clé | 5 |

À chaque lot, il lui revient aussi de valider la SPEC et les user stories, de lire les preuves, puis de demander par écrit la poussée et la mise en ligne. Pour le concours : les répétitions, la vidéo de secours et le partage de connexion (DMO-12).

### 2.4 L'intégration continue

GitHub Actions, à chaque poussée : les types, le linter, les tests du cœur (TRD 18). Les parcours de bout en bout tournent contre la branche de test. La mise en ligne n'est jamais déclenchée par l'intégration continue seule : elle suit la demande écrite du fondateur.

---

## 3. Le cycle d'un lot

### 3.1 Six temps, en deux conversations

Chaque lot suit le cycle du fondateur, sans raccourci, à partir de son prompt de reprise. Les trois premiers temps font le cadrage, les trois derniers l'implémentation, dans une conversation neuve (3.6).

| Temps | Ce qui se fait | Où cela s'écrit | Modèle |
|---|---|---|---|
| 1. SPEC et user stories | Le couple, avec le skill `ia5d-product-suite:spec-stories`, à partir du périmètre du lot (chapitre 5) et des documents validés | `docs/specs/lot-NN/` | Fable 5.2 |
| 2. Plan | Avec le skill `superpowers:writing-plans`, son cycle adapté : le code et les tests d'une tâche s'écrivent ensemble, la tâche est marquée « écrite, non testée » | `docs/superpowers/plans/` | Fable 5.2 |
| 3. To-do | Des cases à cocher, cochées au fil de l'eau ; le prompt d'implémentation, donné en entier | `tasks/todo.md`, `tasks/` | Fable 5.2 |
| 4. Implémentation | Tout le lot | Le dépôt | Opus 5.5 |
| 5. Vérification | D'un seul bloc, une fois la dernière tâche écrite (3.3) | `docs/preuves/lot-NN/` | Opus 5.5 |
| 6. Preuves et leçons | Les sorties rangées, les leçons écrites, le prompt de cadrage du lot suivant donné en entier | `tasks/lessons.md`, `tasks/` | Opus 5.5 |

Un lot commence par relire ses entrées : son périmètre dans ce plan, les étapes de l'App Flow et les tables du schéma qu'il cite, les planches de ses écrans et leurs cahiers. Quand un document validé et le code se contredisent, l'écart se constate en machine, se corrige à la racine et s'écrit au registre.

### 3.2 Ce que « fait » veut dire, pour tout lot

Chaque lot ajoute ses propres critères (chapitre 5). Ceux-ci valent pour tous.

1. Chaque étape du lot se joue de bout en bout, à 390 px et sur ordinateur, là où l'UX/UI (1.4) prévoit l'écran.
2. Chaque exigence du lot a un test qui porte son identifiant et vérifie son critère d'acceptation.
3. Chaque table du lot a ses lignes de la matrice des droits : pour chaque acteur, le cas permis et le cas refusé.
4. Chaque passage d'état que le lot ouvre est joué ; un passage absent du schéma (chapitre 5) est refusé.
5. Chaque tâche de fond du lot est rejouée sans effet double.
6. Chaque écran du lot est comparé aux captures validées de ses deux planches, sur les données de son cahier : son plan web sur ordinateur, son plan mobile à 390 px (la vue d'arrivée et la pleine hauteur) et à 360 px ; chaque écart a sa cause écrite.
7. Le to-do est coché, les preuves sont rangées, les leçons sont écrites, et ce qui n'est pas couvert est dit.

### 3.3 Le bloc de vérification

Lancé une seule fois, quand tout le lot est écrit. Chaque commande se lance seule, sa sortie se lit, puis se range dans les preuves. Aucune compilation de production n'en fait partie.

| N° | Contrôle | Outil |
|---|---|---|
| 1 | Les types | TypeScript strict |
| 2 | Le style et les erreurs courantes | ESLint |
| 3 | Le cœur métier et les lignes de la matrice des droits du lot | Vitest |
| 4 | La base : contraintes, déclencheurs et passages d'état du lot, contre la branche Neon de test | Vitest, PostgreSQL |
| 5 | Les parcours de bout en bout du lot, à 390 px et sur ordinateur | Playwright |
| 6 | L'accessibilité de chaque écran du lot | axe, dans Playwright |
| 7 | La fidélité de chaque écran à sa planche | Comparaison de captures |
| 8 | Les jeux d'essai de l'IA, quand le lot en emploie | Jeux d'essai fictifs (TRD 7.4) |

### 3.4 Les écrans et leurs planches

Un écran se construit depuis sa planche validée et son cahier de textes, pas depuis une description. Les composants du système de design sont portés dans le dépôt en gardant leur feuille de styles validée ; chaque lot porte ceux de ses écrans (M-04). Chaque écran a deux sources, sa planche web et sa planche mobile : les douze planches mobiles sont validées (D-249), et le code les rend à l'identique, sur ordinateur et sur téléphone (D-251). Sous 1 024 px, un écran reprend la disposition de son plan mobile, pas une réduction de l'écran d'ordinateur ; les écrans que l'inventaire laisse sur l'ordinateur (l'institution, l'administration) suivent le rendu sous 1 024 px du système, contrôlé à 390 et 360 px (D-245). Chaque lot rend ses écrans fidèles à leurs deux planches : aucun ne remet le téléphone à plus tard. Ce que les planches ne dessinent pas (un passage, un état, un écran intermédiaire) se construit à l'implémentation, dans leur direction, avec les composants du système ; il s'écrit au journal du lot comme composé, et sa capture va aux preuves (D-253). Ce qu'aucune machine ne prouve, le comportement sur un vrai téléphone, se joue au lot 17. Les planches et le système de design ne se modifient pas depuis un lot.

### 3.5 Rien n'est en ligne sans preuve

La production ne sert que des lots vérifiés. Un écran d'un lot en cours n'a ni entrée dans la navigation, ni route ouverte (M-07). Un visiteur qui crée un compte pendant le concours ne rencontre donc que ce qui a passé sa vérification.

### 3.6 Le modèle de chaque temps

Décidé par le fondateur (D-224). Les décisions d'architecture, de données et de design sont prises : le cadrage d'un lot demande le plus de jugement, son implémentation suit un plan écrit.

| Phase | Temps | Modèle | Conversation |
|---|---|---|---|
| Cadrage | SPEC et user stories, plan, to-do | Fable 5.2 | La première du lot |
| Implémentation | Implémentation, vérification, preuves et leçons | Opus 5.5 | Une conversation neuve, qui repart du plan et de son prompt |

Trois règles tiennent ce partage.

1. **La session annonce son modèle.** En ouvrant un lot, avant d'écrire une ligne, elle lit son modèle dans son propre contexte et le dit. S'il n'est pas celui de la phase demandée, elle le signale au fondateur et attend sa réponse. Si elle ne peut pas le lire, elle le dit aussi.
2. **Le plan se suffit.** La conversation d'implémentation ne connaît que ce que le cadrage a écrit : la SPEC, les user stories, le plan, le to-do et le prompt d'implémentation, donné en entier à la fin du cadrage.
3. **Un écart revient à Fable.** Quand l'implémentation fait paraître un écart qui touche un document validé, un droit ou le schéma, ou quand une vérification échoue deux fois au même endroit, Opus s'arrête : il écrit ce qu'il a constaté, en machine, et donne au fondateur le prompt d'une conversation Fable qui tranche. Les autres écarts, Opus les corrige à la racine et les écrit.

---

## 4. La carte des lots

| N° | Lot | Dépend de | Exigences | Étapes | Tables | Écrans |
|---|---|---|---|---|---|---|
| 0 | Socle | rien | 9 | 0 | 13 | 0 |
| 1 | Comptes, espaces et droits | 0 | 19 | 11 | 16 | 15 |
| 2 | Profil, import et visibilité | 1 | 25 | 22 | 14 | 21 |
| 3 | CV | 2 | 12 | 10 | 4 | 11 |
| 4 | Organisations et offres | 1 | 20 | 28 | 14 | 26 |
| 5 | Recherche de talents | 2, 4 | 10 | 8 | 6 | 5 |
| 6 | Sollicitation et fil d'une démarche | 5 | 16 | 21 | 10 | 21 |
| 7 | Partenariats et habilitations | 4 | 9 | 12 | 6 | 11 |
| 8 | Analyses institutionnelles | 2, 4, 7 | 16 | 14 | 3 | 11 |
| 9 | Assistant institutionnel | 8 | 1 | 5 | 2 | 4 |
| 10 | **Jeu de démonstration et déroulé du pitch** | 3, 6, 9 | 9 | 15 | 2 | 3 |
| 11 | Pages publiques | 4, 10 | 6 | 19 | 1 | 11 |
| 12 | Offres côté talent et candidature | 3, 6 | 13 | 24 | 3 | 15 |
| 13 | Démarches complètes | 8, 12 | 13 | 16 | 5 | 18 |
| 14 | Portfolio | 2, 11 | 10 | 9 | 4 | 11 |
| 15 | Équipes et services | 7, 11 | 5 | 5 | 0 | 3 |
| 16 | Administration | 9, 14, 15 | 10 | 13 | 4 | 15 |
| 17 | Recette du téléphone sur de vrais appareils | 13, 16 | 2 | 0 | 0 | 0 |
| 18 | Conservation, suppression et recette d'ouverture | 17 | 4 | 1 | 0 | 1 |
| | **Total** | | | **233** | **107** | **202** |

Les colonnes comptent ce qui est attaché au lot. Une exigence tenue par plusieurs lots est comptée dans chacun ; une étape, une table et un écran n'ont qu'un lot d'attache. Un lot peut compléter une étape attachée à un lot antérieur : il le dit dans son périmètre.

```mermaid
flowchart LR
  L0["0. Socle"]
  L1["1. Comptes, espaces et droits"]
  L2["2. Profil, import et visibilité"]
  L3["3. CV"]
  L4["4. Organisations et offres"]
  L5["5. Recherche de talents"]
  L6["6. Sollicitation et fil d'une démarche"]
  L7["7. Partenariats et habilitations"]
  L8["8. Analyses institutionnelles"]
  L9["9. Assistant institutionnel"]
  L10(["10. Jeu de démonstration et déroulé du pitch"])
  L11["11. Pages publiques"]
  L12["12. Offres côté talent et candidature"]
  L13["13. Démarches complètes"]
  L14["14. Portfolio"]
  L15["15. Équipes et services"]
  L16["16. Administration"]
  L17["17. Recette du téléphone sur de vrais appareils"]
  L18["18. Conservation, suppression et recette d'ouverture"]
  L0 ==> L1
  L1 --> L2
  L2 --> L3
  L1 ==> L4
  L2 --> L5
  L4 --> L5
  L5 --> L6
  L4 ==> L7
  L2 --> L8
  L7 ==> L8
  L8 ==> L9
  L3 --> L10
  L6 --> L10
  L9 ==> L10
  L10 --> L11
  L3 --> L12
  L6 --> L12
  L8 --> L13
  L12 --> L13
  L11 --> L14
  L11 --> L15
  L14 --> L16
  L15 --> L16
  L13 --> L17
  L16 --> L17
  L17 --> L18
```

Le trait épais suit la plus longue suite de lots jusqu'au jalon du pitch. Le lot 10 ferme le chemin du pitch.

---

## 5. Les lots

Chaque lot se lit de la même façon : ce qu'il livre ; son périmètre, dans les identifiants du PRD, de l'App Flow et du schéma ; ce que « fait » veut dire en plus des critères communs (3.2) ; sa vérification propre, en plus du bloc commun (3.3) ; les preuves attendues ; les réglages que sa SPEC doit fixer. Une table appartient au lot qui l'emploie le premier : il écrit son accès, ses droits et ses essais ; les lots suivants s'en servent.

### Lot 0. Socle

Le dépôt `Kaaramo/fabara` et son organisation (TRD 3), les trois environnements (TRD 14), l'intégration continue, et la base : le schéma du backend appliqué en entier sur Neon, avec son SQL en deux temps, puis semé de ses référentiels. La coquille de l'application dans l'identité de Fabara : jetons, polices, feuille de styles et composants de base du système de design. Les briques transverses reprises de Fabara CV, relancées avec leurs tests avant d'être adaptées : fichiers, envoi d'e-mails, accès à l'IA, limites d'usage, erreurs et usage, sécurité des pages. Le cœur métier naît vide, avec sa fonction d'autorisation, son journal et son format d'erreur ; le contrat de l'API et son client typé se génèrent.

**Dépend de** : rien.

| Périmètre | |
|---|---|
| Exigences du PRD | F-ADM-09, RM-14, Q-01, Q-03, Q-04, Q-06, Q-08 à Q-10 |
| Étapes de l'App Flow | Aucune |
| Tables du schéma | `JournalAudit`, `CleIdempotence`, `ParametreService`, `AppelIa`, `PaysFormation`, `Secteur`, `DomaineFormation`, `TypeDiplome`, `TypeEtablissement`, `Etablissement`, `Competence`, `LibelleCompetence`, `CompetenceSecteur` |
| Écrans | Aucun |
| Reprise de Fabara CV | Fichiers ; E-mails (envoi, transport de test, contrôles) ; Accès à l'IA ; Limites d'usage ; Erreurs et usage ; Sécurité des pages ; Outillage de mise en ligne |

**« Fait » veut dire, en plus des critères communs**

- Sur un poste neuf et dans l'intégration continue, l'installation puis les commandes de vérification passent.
- La migration initiale crée les 107 tables et les 80 listes fermées sur une branche Neon vide ; le SQL d'avant les tables, puis celui d'après, s'appliquent dans cet ordre par la même commande ; rejouée, elle ne change rien.
- Les essais du schéma, ceux de `05_Backend_Schema/outils/executer.mjs`, passent contre Neon et plus seulement en mémoire ; les deux rôles de base (application, maintenance) existent, et le rôle de l'application ne peut qu'ajouter au journal.
- Les référentiels sont semés et se rejouent sans doublon : le Maroc, les huit secteurs, les domaines, les diplômes, les types d'établissement et les établissements de la planche du bloc 6, les compétences d'ESCO avec leurs libellés en français et en anglais.
- Les jetons du dépôt sont ceux de `06_Design/jetons/`, comparés en machine ; les polices sont servies ; la coquille vide se rend à 390 px et sur ordinateur sans débordement.
- Chaque brique reprise de Fabara CV passe ses tests d'origine dans le dépôt, puis ceux de son adaptation ; ce qui n'a pas passé est réparé à la racine ou réécrit, et le journal du lot le dit.
- L'application vide répond sur une adresse de prévisualisation ; fabara.tech reste fermée aux moteurs de recherche.

**Vérification propre au lot**

- La migration appliquée deux fois de suite sur une branche Neon jetable, puis les essais du schéma contre cette branche.
- Un essai qui tente de modifier puis d'effacer une ligne du journal sous le rôle de l'application : les deux sont refusés.
- Les tests d'origine de chaque brique reprise, lancés avant toute adaptation.
- Le contrôle des variables d'environnement, repris de Fabara CV : il refuse une production qui emploierait une base ou un secret du poste.

**Preuves attendues**

- La sortie de la migration et celle des essais du schéma sur Neon.
- La sortie de l'intégration continue sur le premier commit vérifié.
- Le relevé de l'inventaire vérifié : brique par brique, tests d'origine passés, réparés ou réécrits.
- Deux captures de la coquille, à 390 px et sur ordinateur.

### Lot 1. Comptes, espaces et droits

Une personne crée son compte, de talent ou de représentant, vérifie son adresse, se connecte, récupère son accès et règle son compte. Le compte porte sa nature (D-126) ; l'espace actif voyage avec chaque requête et se relit à chaque action. La fonction d'autorisation tient ses deux premières conditions, le compte et l'espace. Les notifications et les e-mails ont leur socle : le centre de notifications, le gabarit des e-mails, les préférences par catégorie. Le premier administrateur de Fabara existe, avec sa double vérification.

**Dépend de** : lot 0 (Socle).

| Périmètre | |
|---|---|
| Exigences du PRD | F-CPT-01 à F-CPT-06, F-INS-01 à F-INS-05, F-INS-07, F-ADM-11, F-NOT-01, F-NOT-05, F-NOT-06, RM-03, RM-09, Q-05 |
| Étapes de l'App Flow | INS-02 à INS-06, INS-11, INS-12, INS-15 à INS-18 |
| Tables du schéma | `Compte`, `Session`, `IdentifiantConnexion`, `CodeVerification`, `DoubleFacteur`, `AppareilConnu`, `ChangementAdresse`, `TexteLegal`, `AcceptationTexteLegal`, `PreferenceEmail`, `MembreAdministration`, `ProfilTalent`, `DeclarationBourse`, `Notification`, `EnvoiEmail`, `Fichier` |
| Tâches de fond | E-mails |
| Écrans | Bloc 10 : Situation ; Pays de formation ; Périmètre actuel ; Création du compte ; Vérification de l'e-mail ; Connexion (complété au lot 7) ; Double vérification à la connexion ; Mot de passe oublié ; Paramètres du compte (complété au lot 16)<br>Bloc 13 : Centre de notifications ; Gabarit des e-mails ; Code de vérification ; Code de connexion ; Nouveau mot de passe ; Alerte de sécurité |
| Reprise de Fabara CV | Connexion (flux du code par e-mail, retour sûr, limites de débit) |

**« Fait » veut dire, en plus des critères communs**

- Un boursier ou un ancien boursier formé au Maroc crée son compte sans justificatif, par e-mail ou par Google ; son profil et sa première déclaration de bourse naissent avec lui, comme déclaration.
- Un non-boursier, ou un autre pays, lit le périmètre actuel et peut corriger sa réponse ; rien n'est conservé.
- Un représentant crée un compte qui ne porte aucun profil de talent ; la base refuse elle-même l'inverse.
- Connexion par mot de passe, par code et par Google ; double vérification exigée par le rôle ; mot de passe oublié qui répond de la même façon que l'adresse existe ou non.
- Un compte dont l'adresse n'est pas vérifiée ne peut ni candidater, ni solliciter, ni publier : le cœur le refuse.
- Paramètres du compte : adresse, mot de passe, sessions, préférences d'e-mail ; les messages de sécurité partent toujours.
- Le centre de notifications et le gabarit des e-mails sont ceux du bloc 13 ; les e-mails de ce lot partent une seule fois, même si la tâche est rejouée.
- Le texte des conditions d'utilisation et de la politique de confidentialité existe en version 1 ; son acceptation est datée.

**Vérification propre au lot**

- La matrice des droits, pour les lignes « compte » du schéma (7.4) : chaque acteur, cas permis et cas refusé.
- Les trois refus de la base sur la nature du compte, rejoués contre Neon.
- Un parcours de bout en bout par entrée : talent, représentant, non-boursier, connexion par code, mot de passe oublié.
- Les e-mails rendus dans le transport de test, comparés au cahier du bloc 13.

**Preuves attendues**

- Les sorties des quatre commandes de vérification.
- Les e-mails reçus par le transport de test, un par gabarit.
- Les captures des écrans du lot, à 390 px et sur ordinateur, et leur écart aux planches.

### Lot 2. Profil, import et visibilité

Le talent constitue son profil sans tout saisir : il dépose son CV ou colle le lien de son profil LinkedIn, relit ce qui a été lu, confirme. Il complète ensuite ses rubriques, déclare ses bourses, choisit ses compétences dans le référentiel ou propose un terme, dit ce qu'il cherche et quand. Il voit ce qu'un recruteur verra, choisit ses rubriques, active ou retire sa visibilité. C'est le début du temps 1 du pitch.

**Dépend de** : lot 1 (Comptes, espaces et droits).

| Périmètre | |
|---|---|
| Exigences du PRD | F-INS-06, F-PRO-01 à F-PRO-12, F-CV-09 à F-CV-11, F-VIS-01 à F-VIS-04, F-NOT-02, RM-01, RM-02, RM-04, Q-02 |
| Étapes de l'App Flow | INS-08, INS-09, PRO-01 à PRO-06, PRO-08 à PRO-17, PRO-34 à PRO-36, PRO-38 |
| Tables du schéma | `TermePropose`, `Formation`, `LienBourseFormation`, `Experience`, `PieceExperience`, `CompetenceProfil`, `IllustrationCompetence`, `LangueProfil`, `Certification`, `IntentionRecherche`, `IntentionSecteur`, `ImportProfil`, `PropositionImport`, `RappelActualisation` |
| Tâches de fond | Lecture d'un import ; Invitations à actualiser |
| Écrans | Bloc 2 : Premier pas : importer ; Import, échec ; Revue des informations lues ; Revue, profil déjà rempli ; Confirmation et suite (complété au lot 3) ; Accueil du talent (complété au lot 11) ; Profil ; Formation ; Bourses ; Compétences ; Expérience ou réalisation ; Langues et certifications ; Situation actuelle ; Préférences et disponibilité ; Actualisation ; Visibilité : ce que voit un recruteur ; Rubriques visibles ; Activation ; Retrait de la visibilité<br>Bloc 13 : Bienvenue ; Invitation à actualiser |
| Reprise de Fabara CV | Import d'un CV ; Import d'un profil LinkedIn |

**« Fait » veut dire, en plus des critères communs**

- Un PDF texte ou un Word se lit sans IA ; un scan se lit par la lecture optique ; le texte est pseudonymisé avant l'envoi au modèle ; le fichier reste privé.
- La lecture tourne en tâche de fond, avec sa progression ; rejouée, elle ne propose pas deux fois les mêmes éléments ; un échec dit pourquoi et laisse la saisie.
- Rien n'entre au profil sans confirmation : un élément incertain reste hors du profil tant qu'il n'est pas corrigé ; un doublon possible est signalé, jamais fusionné.
- Chaque rubrique est facultative ; une date prévue ne produit jamais un fait ; la confirmation d'une disponibilité ne bouge ni à la connexion ni à la modification d'une autre rubrique.
- Un terme de compétence absent du référentiel reste en attente, sans doublon silencieux, et se montre tel que le talent l'a écrit.
- L'aperçu de la visibilité est exactement ce que lira un recruteur ; les coordonnées n'y sont jamais ; le retrait est immédiat.
- Les brouillons de saisie survivent à une coupure de connexion.

**Vérification propre au lot**

- Les tests d'origine de la chaîne d'import, puis le jeu d'essai de CV fictifs passé de bout en bout jusqu'aux propositions.
- L'essai du connecteur LinkedIn sur le profil du fondateur, avec son accord (QT-07).
- La lecture optique lancée dans une tâche de fond sur l'environnement de prévisualisation : elle n'a tourné jusqu'ici que dans une route de Fabara CV.
- La matrice des droits, pour les lignes du profil : le talent lit tout, un autre talent rien.
- Le parcours du temps 1 jusqu'à l'activation de la visibilité, à 390 px, avec le CV d'exemple de la démonstration.

**Preuves attendues**

- La sortie du jeu d'essai de l'import, avec le nombre d'éléments lus, incertains et écartés.
- Le relevé de l'essai LinkedIn, sans donnée personnelle.
- Les captures des écrans du bloc 2 et leur écart aux planches web et mobile.

### Lot 3. CV

Le talent tire de son profil un CV soigné : un premier CV d'un geste après l'import, l'éditeur avec son aperçu fidèle, les trois modèles (D-091), l'aide à la rédaction, l'export en PDF figé et l'historique des versions. Le profil reste la source : le CV sélectionne et reformule, sans jamais le modifier d'office. C'est la fin du temps 1 du pitch.

**Dépend de** : lot 2 (Profil, import et visibilité).

| Périmètre | |
|---|---|
| Exigences du PRD | F-CV-01 à F-CV-08, RM-05, RM-08, RM-14, Q-07 |
| Étapes de l'App Flow | PRO-07, PRO-18 à PRO-25, PRO-39 |
| Étapes complétées | INS-09 (lot 2) |
| Tables du schéma | `Cv`, `RubriqueCv`, `ElementCv`, `VersionCv` |
| Écrans | Bloc 3 : Modèle de CV Repère, par défaut ; Modèle de CV Direction ; Modèle de CV Institutionnel<br>Bloc 4 : Mes CV ; Éditeur de CV ; Aide à la rédaction ; Mise en forme ; Report vers le profil ; Mise à jour depuis le profil ; Export ; Historique des versions |
| Reprise de Fabara CV | Moteur de mise en page et de PDF ; Éditeur de CV ; Aide à la rédaction |

**« Fait » veut dire, en plus des critères communs**

- Le moteur de rendu et ses correctifs de dépendances tournent dans le dépôt et passent leurs tests d'origine, dont l'épreuve de lecture des trois modèles par deux extracteurs de texte.
- Un convertisseur mène d'un CV de Fabara (rubriques, éléments, réglages) au contenu que lit le moteur ; ses tests couvrent chaque type de rubrique.
- L'aperçu et le PDF sortent du même calcul : le texte du PDF est celui de l'aperçu, sélectionnable, sans contenu coupé ni superposé, en français et en anglais, sur les trois modèles.
- Modifier une phrase dans un CV ne touche ni le profil ni un autre CV ; le report vers le profil est un geste ; un changement du profil se signale dans le CV, élément par élément, sans le réécrire.
- Une version exportée est figée, datée et rangée dans l'historique ; la base refuse de la réécrire.
- L'aide à la rédaction propose sans inventer, sous la même limite quotidienne pour tous ; la limite atteinte, la saisie et l'export restent possibles.
- Après le premier export, la visibilité est proposée, jamais activée d'office.

**Vérification propre au lot**

- Les tests d'origine du moteur et de ses modèles, avant toute adaptation.
- L'épreuve de lecture : chaque modèle exporté en français et en anglais, sur une et deux pages, relu par les deux extracteurs.
- Le jeu d'essai de l'aide à la rédaction : aucune proposition ne contient un diplôme, une compétence, un employeur ou un chiffre absent du profil.
- Le parcours du temps 1 en entier, à 390 px : import, deux corrections, CV, export, proposition de visibilité.

**Preuves attendues**

- Les PDF exportés des trois modèles et le texte que chaque extracteur en tire.
- La sortie du jeu d'essai de l'aide à la rédaction.
- Les captures des écrans des blocs 3 et 4 et leur écart aux planches web et mobile.

### Lot 4. Organisations et offres

Un représentant cherche son organisation, la crée ou demande à la rejoindre, compose sa page de profil, invite ses collègues, dépose sa demande de confirmation. L'administration l'examine et décide ; la confirmation ouvre le service de recrutement. Un recruteur rédige une offre ou un besoin, avec l'aide de l'IA s'il le veut, la publie, la modifie par versions, la clôt. C'est ce que le temps 2 du pitch suppose déjà en place.

**Dépend de** : lot 1 (Comptes, espaces et droits).

| Périmètre | |
|---|---|
| Exigences du PRD | F-OPP-01 à F-OPP-10, F-OPP-12, F-ORG-01 à F-ORG-06, F-ADM-01, F-NOT-03, RM-15 |
| Étapes de l'App Flow | INS-13, ORG-01 à ORG-14, ORG-18 à ORG-26, ORG-28, ADM-02 à ADM-04 |
| Étapes complétées | INS-15 (lot 1), INS-16 (lot 1) |
| Tables du schéma | `Organisation`, `Implantation`, `PhotoOrganisation`, `DemandeConfirmation`, `EtapeConfirmation`, `Appartenance`, `RoleAppartenance`, `Invitation`, `DemandeAdhesion`, `HabilitationService`, `Opportunite`, `VersionOpportunite`, `CompetenceOpportunite`, `LangueOpportunite` |
| Tâches de fond | Clôture d'une offre à l'échéance ; Constat des expirations |
| Écrans | Bloc 9 : Créer ou rejoindre ; Informations de départ ; Accueil de l'organisation ; Page de profil, édition ; Aperçu de la page ; Demande de confirmation ; Complément demandé ; Décision ; Membres (complété au lot 7) ; Invitation reçue ; Demandes à rejoindre ; Opportunités de l'organisation ; Aide à la rédaction d'une offre ; Contenu de l'offre ; Aperçu de l'offre ; Publication ; Modification d'une offre ouverte ; Clôture<br>Bloc 10 : Suite du représentant<br>Bloc 12 : File de confirmation ; Examen d'une demande ; Décision de confirmation<br>Bloc 13 : Invitation à rejoindre une organisation ; Demande à rejoindre ; Résultat de la confirmation ; Complément demandé |

**« Fait » veut dire, en plus des critères communs**

- Avant sa confirmation, une organisation prépare sa page, ses offres en brouillon et ses invitations ; elle ne publie, ne cherche ni ne sollicite : le cœur le refuse, y compris par l'API.
- La demande de confirmation suit ses états (en examen, complément demandé, confirmée, refusée) ; chaque décision de l'administration est motivée, datée, attribuée et inscrite au journal ; la lecture du justificatif aussi.
- La confirmation crée le service de recrutement de l'organisation, sans terme, une seule fois.
- Une invitation n'accorde rien avant d'être acceptée, ni plus que l'enveloppe du moment ; un compte de talent ne peut pas l'accepter ; sans réponse au terme décidé, elle expire.
- Une offre ne s'ouvre que si ses champs exigés sont remplis ; indispensable et souhaité sont deux listes ; sans rémunération, elle dit « rémunération non précisée ».
- Modifier une offre ouverte crée une version et laisse la précédente intacte ; clôturer une offre ne touche aucune démarche ; à l'échéance, la clôture est faite par la tâche et le recruteur prévenu.
- L'aide à la rédaction d'une offre structure le besoin exprimé ; elle n'invente ni mission, ni condition, ni rémunération.

**Vérification propre au lot**

- La matrice des droits, pour les lignes de l'organisation, de ses membres et de ses offres : responsable, recruteur, représentant sans rôle, autre organisation, talent, administration.
- La machine à états de la confirmation et celle de l'offre : chaque passage listé au schéma (5.5, 5.7) joué, chaque passage absent refusé.
- Le jeu d'essai de l'aide à la rédaction d'une offre.
- Un parcours de bout en bout : création, page, demande, décision de l'administration, publication, modification, clôture.

**Preuves attendues**

- La sortie des tests de la matrice et des machines à états.
- Les e-mails de la décision de confirmation et du complément demandé, dans le transport de test.
- Les captures des écrans du lot (blocs 9 et 12) et leur écart aux planches.

### Lot 5. Recherche de talents

Un recruteur d'une organisation confirmée cherche des talents par texte libre et par filtres, comprend pourquoi un profil ressort et ce qui reste à confirmer, ouvre sa fiche, le range dans une sélection, et ouvre les profils suggérés pour une de ses offres. La recherche vit dans la base : les droits sont dans la requête. C'est l'ouverture du temps 2 du pitch.

**Dépend de** : lot 2 (Profil, import et visibilité), lot 4 (Organisations et offres).

| Périmètre | |
|---|---|
| Exigences du PRD | F-VIS-04, F-REC-02 à F-REC-10 |
| Étapes de l'App Flow | SOL-01 à SOL-07, ORG-27 |
| Étapes complétées | PRO-38 (lot 2) |
| Tables du schéma | `IndexProfil`, `IndexOpportunite`, `MotRecherche`, `Selection`, `SelectionProfil`, `Blocage` |
| Tâches de fond | Index de recherche ; Lexique de la recherche |
| Écrans | Bloc 1 : Talents : recherche et résultats (complété au lot 15) ; Aucun résultat ; Profils suggérés pour une offre ; Fiche profil (complété au lot 6) ; Sélections |

**« Fait » veut dire, en plus des critères communs**

- Les trois signaux répondent : « génie civil » trouve « Génie Civil », « pyhton » trouve « Python », « analyse de données » trouve « data analysis ».
- Un profil non visible, hors du périmètre, ou qui a bloqué l'organisation n'entre dans aucun classement ; une réponse vide est la même qu'un profil masqué existe ou non.
- Un talent qui retire sa visibilité disparaît à la requête suivante, des résultats, des suggestions, des compteurs et des sélections.
- Chaque rapprochement affiche ses raisons et ses points à confirmer, calculés à partir des données ; aucun pourcentage ; une information manquante se dit inconnue.
- La fiche ne montre que les rubriques que le talent a choisies, jamais ses coordonnées ; l'ouvrir ne crée aucune démarche et ne prévient pas le talent.
- L'index et le lexique se recalculent à chaque modification d'un profil, d'une offre ou du référentiel ; rejouée, la tâche ne recalcule pas ce qui est à jour.

**Vérification propre au lot**

- La requête de recherche du schéma (6.4), jouée contre Neon sur chaque condition de droit : visibilité, blocage, confirmation, suspension, service, périmètre.
- L'essai comparatif des modèles de représentation par sens sur des profils fictifs en français (QT-01), puis les exemples du TRD (8.1).
- La recherche à volume : des profils de synthèse sur une branche Neon jetable, mesurés contre la cible du TRD (13.1).
- Le début du temps 2, sur ordinateur : recherche par compétence et disponibilité, fiche de la talent de la démonstration.

**Preuves attendues**

- La sortie des essais de droits de la requête.
- Le tableau de l'essai comparatif des modèles de sens.
- Les mesures de la recherche à volume, avec le plan d'exécution.
- Les captures des écrans du bloc 1 concernés et leur écart aux planches.

### Lot 6. Sollicitation et fil d'une démarche

Le recruteur sollicite un talent pour une offre ou un besoin précis ; le talent répond en un geste, pose une question, décline, ou se dit disponible plus tard. La démarche naît, se lit des deux côtés ; son fil porte les messages, et du côté de l'organisation ses notes internes. Le talent peut bloquer l'organisation ou signaler la sollicitation. C'est la fin du temps 2 du pitch.

**Dépend de** : lot 5 (Recherche de talents).

| Périmètre | |
|---|---|
| Exigences du PRD | F-VIS-07, F-DEM-01, F-DEM-02, F-DEM-05 à F-DEM-10, F-DEM-12, F-DEM-14, F-NOT-02, F-NOT-03, RM-06, RM-07, RM-10 |
| Étapes de l'App Flow | PRO-37, SOL-08 à SOL-21, DEM-01 à DEM-04, DEM-07, DEM-08 |
| Étapes complétées | ORG-28 (lot 4), SOL-06 (lot 5) |
| Tables du schéma | `Demarche`, `AffectationDemarche`, `Sollicitation`, `ReponseSollicitation`, `Message`, `NoteInterne`, `ProchaineAction`, `EvenementDemarche`, `LectureDemarche`, `Signalement` |
| Tâches de fond | Rappel d'une sollicitation |
| Écrans | Bloc 1 : Opportunité de la sollicitation ; Rédaction ; Aperçu avant envoi ; Sollicitation envoyée ; Sollicitation reçue ; Répondre ; Intéressé ; J'ai une question ; Pas intéressé ; Disponible plus tard ; Bloquer ou signaler<br>Bloc 2 : Organisations bloquées<br>Bloc 5 : Démarches du talent (complété au lot 12) ; Démarches de l'organisation (complété au lot 13) ; Fil de la démarche, talent (complété au lot 13) ; Fil de la démarche, organisation<br>Bloc 13 : Nouvelle sollicitation ; Rappel de sollicitation ; Réponse à une sollicitation ; Nouveaux messages ; Avancée d'une démarche (complété au lot 13) |

**« Fait » veut dire, en plus des critères communs**

- Une sollicitation sans offre ni besoin est impossible ; un double envoi n'en crée qu'une ; deux recruteurs qui visent le même talent pour le même poste partagent la démarche.
- La version de l'offre ou du besoin présentée est figée avec la sollicitation.
- Les quatre réponses du talent s'enregistrent ; aucune ne crée de candidature ; « pas intéressé » clôt la démarche, les autres la laissent ouverte.
- Le silence ne change rien : un seul rappel part, et la tâche rejouée n'en envoie pas un second.
- Chaque organisation ne lit que ses démarches : par l'identifiant d'une autre, la page répond « Cette page n'est pas disponible ».
- Le fil se rafraîchit seul tant qu'il est ouvert ; le repère passe à « échanges en cours » quand l'autre partie répond.
- Une note interne n'est jamais servie au talent : aucune lecture de son côté ne joint cette table.
- Le blocage n'est jamais notifié à l'organisation ; le signalement est enregistré pour l'administration.

**Vérification propre au lot**

- La matrice des droits, pour les lignes de la démarche : le talent, les recruteurs de l'organisation, une autre organisation, un responsable sans rôle de recruteur, l'administration.
- Les passages de repère et de clôture du schéma (5.8) que ce lot ouvre, et le refus des autres.
- L'idempotence de l'envoi et du rappel, rejoués.
- Le temps 2 en entier : sollicitation sur ordinateur, réponse « Intéressée » à 390 px, la démarche lue des deux côtés.

**Preuves attendues**

- La sortie des tests de la matrice et des passages.
- Les e-mails de la sollicitation, de son rappel, de la réponse et des messages, dans le transport de test.
- Les captures des écrans des blocs 1 et 5 concernés et leur écart aux planches web et mobile.

### Lot 7. Partenariats et habilitations

L'administration crée l'espace d'une institution ou reprend l'organisation qui existe, tient la fiche du partenariat, prépare en brouillon les services, la population et les catégories de données, relit les effets, puis active. Le responsable de l'institution entre par son invitation, avec sa double vérification, et invite ses analystes et ses recruteurs. Seule l'activation crée un droit.

**Dépend de** : lot 4 (Organisations et offres).

| Périmètre | |
|---|---|
| Exigences du PRD | F-INST-01, F-ADM-02 à F-ADM-04, F-ADM-06, F-ADM-12, F-NOT-04, RM-11, RM-12 |
| Étapes de l'App Flow | INS-21 à INS-25, INST-21, INST-22, ADM-06 à ADM-10 |
| Tables du schéma | `Partenariat`, `ConfigurationPartenariat`, `ConfigurationPays`, `ConfigurationDomaine`, `ConfigurationSecteur`, `EnsemblePermissions` |
| Écrans | Bloc 9 : Services (complété au lot 15)<br>Bloc 10 : Invitation d'une institution ; Mise en place de la double vérification ; Acceptation de l'invitation<br>Bloc 12 : Fiche de partenariat ; Configuration des services ; Invitation du responsable ; Relecture des effets ; Activation<br>Bloc 13 : Invitation du responsable d'une institution ; Service activé, modifié ou expiré (complété au lot 8, 15) |

**« Fait » veut dire, en plus des critères communs**

- Modifier un brouillon ne change aucun droit actif ; l'activation montre les ajouts et les retraits avant d'être faite.
- L'activation s'applique d'un seul tenant : la configuration activée, la précédente remplacée et les services écrits ensemble, ou rien ; rejouée avec la même clé, elle ne s'applique pas deux fois.
- Une organisation privée ne peut pas recevoir les analyses ni l'assistant : le cœur le refuse à la configuration, et la base aussi.
- Un service dont la date d'effet est à venir se lit « en préparation », jamais actif ; aucun paiement n'entre dans l'activation.
- Le rôle d'analyste ne s'attribue que si le service d'analyse est actif ; la double vérification est exigée des responsables et des analystes.

**Vérification propre au lot**

- La matrice des droits, pour les lignes du partenariat, de sa configuration et des services.
- Les passages du schéma (5.9) : brouillon, activée, remplacée ; l'activation interrompue qui ne laisse rien d'actif.
- Un parcours de bout en bout : fiche, configuration, relecture, activation, invitation du responsable, acceptation, invitation d'une analyste.

**Preuves attendues**

- La sortie des tests de la matrice et des passages.
- Le relevé des deux refus de la base pour une organisation privée.
- Les captures des écrans du lot (blocs 9, 10 et 12) et leur écart aux planches.

### Lot 8. Analyses institutionnelles

L'analyste d'une institution dont le service est actif lit le vivier de son périmètre : vue d'ensemble, compétences et parcours, disponibilités à venir, besoins publiés face au vivier, qualité des données, le tout par grand secteur. Chaque chiffre dit sa population et sa date ; les petits groupes sont masqués ; aucun clic ne mène à un nom. C'est le premier moment du temps 3 du pitch, et l'endroit où l'algorithme de masquage se code et se prouve.

**Dépend de** : lot 2 (Profil, import et visibilité), lot 4 (Organisations et offres), lot 7 (Partenariats et habilitations).

| Périmètre | |
|---|---|
| Exigences du PRD | F-INST-01 à F-INST-05, F-INST-07 à F-INST-11, F-INST-14, F-ADM-05, F-NOT-04, RM-01, RM-02, RM-11 |
| Étapes de l'App Flow | INST-01 à INST-09, INST-11 à INST-13, INST-19, INST-23 |
| Étapes complétées | ADM-10 (lot 7) |
| Tables du schéma | `DefinitionIndicateur`, `ExecutionCalcul`, `ResultatAgrege` |
| Tâches de fond | Indicateurs |
| Écrans | Bloc 6 : Vue d'ensemble ; Filtres ; Compétences et parcours ; Disponibilités à venir ; Besoins publiés et vivier ; Qualité des données ; Définition d'un indicateur ; Masqué, inconnu et zéro ; Pas de liste nominative ; Vue imprimable ; Analyses fermées |

**« Fait » veut dire, en plus des critères communs**

- Chaque indicateur a sa définition versionnée : ce qu'il compte, sa formule, sa population, ses exclusions, sa règle de masquage ; la fiche de l'écran lit cette définition.
- Un calcul naît chaque nuit, à l'activation d'une configuration et à la demande d'une coupe ; deux calculs planifiés pour la même date sont impossibles ; une vue ne lit qu'un calcul terminé.
- Le masquage est appliqué pendant le calcul, au seuil décidé (D-063) : un résultat masqué ne garde pas son chiffre ; masqué, inconnu et zéro sont trois affichages.
- Le masquage complémentaire tient contre la soustraction : dans une répartition dont le total est montré, et entre un résultat filtré et le même sans filtre.
- Un filtre restreint le périmètre accordé, jamais ne l'étend ; une institution ne lit jamais le résultat d'un autre partenariat ni d'une configuration remplacée.
- Une fin de formation prévue n'est ni un diplôme ni une disponibilité ; une projection se dit projection.
- Le service d'analyse expiré ferme les vues à la requête suivante ; la tâche du jour constate, prévient et supprime les calculs, sans couper un recrutement encore autorisé.

**Vérification propre au lot**

- Les essais du masquage : sur des répartitions tirées au sort, aucune valeur masquée ne se retrouve par soustraction, ni dans une répartition, ni entre deux filtres.
- Le vivier composé de la planche du bloc 6 (`06_Design_atelier/planches/bloc6_web/vivier.py`) pris pour oracle : les chiffres calculés par l'application sur ce vivier sont ceux de la planche, masquage compris.
- La matrice des droits, pour les lignes des calculs et des résultats : analyste, recruteur sans rôle d'analyste, organisation privée, autre institution.
- Les calculs à volume : des profils de synthèse sur une branche Neon jetable, la durée d'un calcul complet et d'une coupe à la demande.
- Le premier moment du temps 3, sur ordinateur : le vivier par secteur, les disponibilités à venir, l'offre que le vivier couvre mal.

**Preuves attendues**

- La sortie des essais du masquage, avec le nombre de répartitions tirées.
- La comparaison, chiffre par chiffre, entre les vues calculées et la planche du bloc 6.
- Les mesures des calculs à volume.
- Les captures des écrans du bloc 6 concernés et leur écart à la planche ; le rendu de contrôle à 390 px.

### Lot 9. Assistant institutionnel

L'analyste pose sa question en français. L'assistant écrit ses requêtes, en lecture seule, sur une copie des données sans noms, restreinte au périmètre du partenariat ; le chiffre vient de la requête exécutée, qui reste consultable ; tout résultat passe par le masquage. C'est le dernier moment du temps 3 du pitch.

**Dépend de** : lot 8 (Analyses institutionnelles).

| Périmètre | |
|---|---|
| Exigences du PRD | F-INST-12 |
| Étapes de l'App Flow | INST-14 à INST-18 |
| Tables du schéma | `QuestionAssistant`, `RequeteAssistant` |
| Tâches de fond | Copie d'analyse |
| Écrans | Bloc 6 : Assistant ; Question et réponse ; Question qui viserait des personnes ; Historique des questions |

**« Fait » veut dire, en plus des critères communs**

- La copie d'analyse se reconstruit chaque nuit et à l'activation : elle ne contient ni nom, ni coordonnée, ni texte libre ; ses identifiants sont tirés au sort à chaque reconstruction.
- Les requêtes s'exécutent sous un rôle de base propre au partenariat : aucun droit sur les tables métier, lecture seule, délai et volume limités, et la sécurité par ligne ne lui montre que sa configuration.
- Une question qui vise des personnes ou un groupe trop petit est refusée, avec le résultat agrégé le plus proche ; rien n'est inventé.
- Le modèle ne reçoit que la structure de la copie, les définitions des indicateurs et des résultats déjà masqués.
- Chaque question est journalisée ; son auteur seul la relit ; une projection est marquée comme telle.
- L'assistant indisponible ou la limite d'usage atteinte laisse les vues utilisables, et le dit.

**Vérification propre au lot**

- La création, sur Neon, d'un rôle de lecture par partenariat et sa sécurité par ligne : c'est la part du schéma que la mémoire n'a pas pu prouver.
- Les essais d'attaque : requêtes hors périmètre, écriture, table métier, jointure qui isolerait une personne, question qui demande des noms ; toutes rendent un refus ou une table vide.
- Un contrôle de la copie reconstruite : aucune colonne de nom, de coordonnée ni de texte libre.
- Les questions prêtes du pitch, dont « Combien de talents de la finance seront disponibles l'an prochain ? », comparées au chiffre de la planche.

**Preuves attendues**

- La sortie des essais d'attaque.
- Le relevé du contenu envoyé au modèle pour une question, sans donnée personnelle.
- Les réponses aux questions prêtes, avec leur requête et leur date des données.
- Les captures des écrans du bloc 6 concernés et leur écart à la planche.

### Lot 10. Jeu de démonstration et déroulé du pitch

Le script qui génère, réinitialise et supprime le jeu de démonstration, d'un seul geste, en passant par les services du cœur comme un utilisateur ; son registre ; l'écran de l'administration ; la mention « Exemple de démonstration » ; les comptes prêts à l'emploi. Le jeu reprend la distribution des planches (UX/UI 1.9) et le vivier composé du bloc 6 : le jury voit en direct l'histoire du prototype. Les trois temps du pitch se rejouent de bout en bout, en machine : c'est le jalon du pitch.

**Dépend de** : lot 3 (CV), lot 6 (Sollicitation et fil d'une démarche), lot 9 (Assistant institutionnel).

| Périmètre | |
|---|---|
| Exigences du PRD | F-ADM-10, RM-13, F-DEMO-01 à F-DEMO-07 |
| Étapes de l'App Flow | ADM-21, DMO-01 à DMO-14 |
| Tables du schéma | `JeuDemonstration`, `ObjetDemonstration` |
| Tâches de fond | Jeu de démonstration |
| Écrans | Bloc 7 : Déroulé du concours en trois temps<br>Bloc 12 : Données de démonstration ; Démarche retirée avec une offre du jeu de démonstration |

**« Fait » veut dire, en plus des critères communs**

- Générer crée les comptes, les profils, les CV, les organisations, les offres, les démarches et le partenariat que les lots livrés savent créer, consigne chaque ligne, puis lance le calcul des indicateurs.
- Réinitialiser remet le jeu dans son état de départ : la démonstration se rejoue à l'identique.
- Supprimer efface chaque ligne du registre et ce qui en dépend, les calculs, la copie d'analyse et son rôle de lecture, puis contrôle qu'il ne reste rien et l'écrit.
- Les comptes du jeu ont des adresses sous fabara.tech : aucun e-mail ne part vers un inconnu ; aucun accès n'est écrit dans un document ni dans le dépôt.
- Chaque page d'une organisation, d'une offre ou d'un portfolio du jeu porte la mention tant que le réglage la demande ; une offre du jeu est servie avec l'interdiction d'indexer.
- Un compte réel créé pendant le concours reste ; sa démarche sur une offre du jeu disparaît avec elle, et un message le lui dit.
- Les personnes du jeu sont celles des cahiers des planches, inventées et déjà vérifiées ; aucun logo, aucune personne réelle.

**Vérification propre au lot**

- Générer, réinitialiser, générer de nouveau, supprimer, sur une branche Neon jetable : le contrôle final rend zéro ligne.
- Les trois temps du pitch, rejoués de bout en bout sur le jeu : le temps 1 à 390 px, le temps 2 sur ordinateur et à 390 px pour la réponse, le temps 3 sur ordinateur ; puis réinitialisés et rejoués.
- Une comparaison du jeu généré à la distribution des planches : les personnes, les organisations, les dates et les chiffres du vivier.
- Un contrôle des adresses : aucun compte du jeu hors du domaine du service.

**Preuves attendues**

- La sortie du contrôle final après suppression.
- L'enregistrement des trois temps rejoués en machine.
- Le relevé de la comparaison à la distribution.

### Lot 11. Pages publiques

Ce qu'un visiteur rencontre sans compte : l'accueil en deux rives et ses trois entrées, la liste et la fiche des offres publiées, la page d'une organisation confirmée, « Devenir partenaire », les pages légales, la page indisponible, le partage d'une offre, les données structurées pour les moteurs de recherche et l'installation sur l'écran d'accueil.

**Dépend de** : lot 4 (Organisations et offres), lot 10 (Jeu de démonstration et déroulé du pitch).

| Périmètre | |
|---|---|
| Exigences du PRD | F-INS-07, F-OPP-11, F-ORG-03, F-PUB-01, F-PUB-02, F-PUB-04 |
| Étapes de l'App Flow | INS-01, INS-10, INS-20, PUB-01 à PUB-10, PUB-13 à PUB-18 |
| Tables du schéma | `DemandePartenariat` |
| Écrans | Bloc 11 : Accueil ; Liste des offres ; Fiche d'offre publique ; Partager une offre ; Offre clôturée ; Page d'une organisation ; Signaler ; Devenir partenaire ; Pages légales ; Page indisponible<br>Bloc 13 : Demande de partenariat reçue |

**« Fait » veut dire, en plus des critères communs**

- Les pages publiques sont rendues côté serveur et tiennent leur budget de poids sur un téléphone moyen.
- Seules les offres ouvertes et publiées, d'organisations confirmées et sans suspension, paraissent ; un besoin non publié n'a pas de page.
- Candidater demande un compte, puis ramène à l'offre ; le lien vers une procédure externe est ouvert à tous ; ce clic n'est pas une candidature.
- Une ressource privée ou absente répond « Cette page n'est pas disponible », sans confirmer qu'elle existe.
- Aucun compteur n'est affiché ; la rubrique des dernières offres disparaît s'il n'y en a pas.
- Les offres et les pages d'organisation sont indexables, les offres avec leurs données structurées ; celles du jeu de démonstration ne le sont pas et portent la mention.
- La demande de partenariat arrive à l'équipe ; aucune inscription d'institution n'est possible.

**Vérification propre au lot**

- Un contrôle de chaque page sans session : aucune donnée d'un profil, d'une démarche ou d'un brouillon ne sort.
- La mesure de l'affichage du contenu principal contre la cible du TRD (13.1), téléphone moyen.
- Le contrôle des balises : indexation ouverte ou fermée selon la page, données structurées valides, aperçu de partage.
- Un parcours de bout en bout, à 390 px et sur ordinateur : accueil, offres, fiche, inscription, retour à l'offre.

**Preuves attendues**

- Les mesures de poids et d'affichage, page par page.
- Le relevé des balises d'indexation, avec et sans jeu de démonstration.
- Les captures des écrans du bloc 11 et leur écart aux planches.

### Lot 12. Offres côté talent et candidature

Le talent trouve des offres, par suggestions expliquées, recherche et filtres, lit une fiche face à son profil, puis candidate : il choisit un CV ou l'adapte à l'offre, joint ses documents, voit exactement ce qui partira, confirme. Pour une procédure externe, il suit le lien et déclare son dépôt.

**Dépend de** : lot 3 (CV), lot 6 (Sollicitation et fil d'une démarche).

| Périmètre | |
|---|---|
| Exigences du PRD | F-VIS-06, F-REC-01, F-REC-03, F-REC-04, F-REC-08, F-REC-10, F-DEM-03, F-DEM-04, F-NOT-02, F-NOT-03, RM-05, RM-06, RM-08 |
| Étapes de l'App Flow | PRO-26, CAN-01 à CAN-23 |
| Étapes complétées | PRO-25 (lot 3), DEM-01 (lot 6), DEM-02 (lot 6), DEM-03 (lot 6), ORG-24 (lot 4) |
| Tables du schéma | `Candidature`, `PieceCandidature`, `PartageDocument` |
| Écrans | Bloc 8 : Opportunités pour vous ; Recherche et résultats ; Filtres ; Aucun résultat ; Fiche d'offre ; Candidature : vérifier l'envoi ; Choix du CV ; Ajout d'un document ; Candidature transmise ; Adapter mon CV ; Propositions d'adaptation ; Avez-vous déposé votre candidature ?<br>Bloc 13 : Candidature transmise ; Nouvelle candidature ; Offre clôturée |

**« Fait » veut dire, en plus des critères communs**

- La recherche d'offres répond aux mêmes trois signaux que celle des profils ; un besoin non publié n'y paraît jamais ; le blocage d'une organisation ne cache pas ses offres au talent.
- Un double appui ne crée qu'une candidature ; un échec n'affiche jamais « transmise » ; la version de CV transmise est figée à l'envoi.
- Une pièce de vérification de bourse n'est jamais proposée ni acceptée dans une candidature.
- L'adaptation d'un CV se fait sur une copie ; une compétence demandée absente du profil est dite absente, jamais ajoutée.
- Un clic vers une procédure externe n'est pas une candidature ; la déclaration d'un dépôt en crée une, marquée déclarée.
- Après un retrait, une nouvelle candidature est possible tant que l'offre est ouverte ; après une candidature non retenue, le cœur la refuse.
- Une offre modifiée après la candidature laisse au talent la version à laquelle il a répondu, et le prévient.

**Vérification propre au lot**

- La matrice des droits, pour les lignes de la candidature et des pièces : le talent, les recruteurs de l'organisation, une autre organisation.
- L'idempotence de l'envoi, et l'échec d'envoi simulé.
- Le jeu d'essai de l'adaptation d'un CV à une offre.
- Un parcours de bout en bout, à 390 px : recherche, fiche, candidature, confirmation ; puis la procédure externe et sa déclaration.

**Preuves attendues**

- La sortie des tests de la matrice et de l'idempotence.
- Les e-mails de la candidature transmise et de la nouvelle candidature, dans le transport de test.
- Les captures des écrans du bloc 8 et leur écart aux planches web et mobile.

### Lot 13. Démarches complètes

La démarche va jusqu'au bout : documents partagés, coordonnées partagées par le talent, prochaine action, entretien et son rappel, proposition, acceptation, prise de fonction déclarée puis confirmée, clôture avec son issue, retrait, réouverture, affectation, candidature externe confirmée. L'accueil de l'organisation et ses indicateurs d'activité se remplissent, et l'espace institution reçoit sa vue des suites professionnelles.

**Dépend de** : lot 8 (Analyses institutionnelles), lot 12 (Offres côté talent et candidature).

| Périmètre | |
|---|---|
| Exigences du PRD | F-VIS-05, F-DEM-07, F-DEM-09 à F-DEM-11, F-DEM-13, F-DEM-15, F-ORG-08, F-INST-06, F-NOT-02, F-NOT-03, RM-06, RM-07 |
| Étapes de l'App Flow | DEM-05, DEM-06, DEM-09 à DEM-20, ORG-29, INST-10 |
| Étapes complétées | ORG-28 (lot 4), DEM-03 (lot 6) |
| Tables du schéma | `Entretien`, `PresentEntretien`, `Proposition`, `DeclarationResultat`, `PartageCoordonnees` |
| Tâches de fond | Rappel d'un entretien, et son constat ; Question sur la prise de fonction |
| Écrans | Bloc 5 : Partage d'un document ; Partager mes coordonnées ; Prochaine action ; Entretien, enregistrement ; Entretien, côté talent ; Proposition, enregistrement ; Proposition reçue ; Prise de fonction ; Clôture par l'organisation ; Retrait de candidature ; Clôture par le talent ; Démarche clôturée et réouverture ; Affectation<br>Bloc 6 : Suites professionnelles<br>Bloc 9 : Indicateurs de son activité<br>Bloc 13 : Candidature retirée ou démarche close par le talent ; Rappel d'entretien ; Prise de fonction |

**« Fait » veut dire, en plus des critères communs**

- Une démarche ne se clôt jamais seule : aucune tâche n'écrit son état, ni sur un silence, ni sur un refus de proposition, ni sur une date.
- Les coordonnées ne paraissent que si le talent les partage, pour cette démarche seulement.
- Une proposition acceptée n'est pas une prise de fonction ; deux réponses contraires affichent « issue à clarifier » ; chaque correction est une déclaration de plus.
- Seule la partie qui a clos rouvre ; la réouverture garde son auteur et sa date.
- Le rappel d'un entretien part une fois, aux deux parties ; l'heure passée, le fil le dit.
- Les indicateurs d'activité d'une organisation ne portent que sur ses démarches ; aucune statistique du vivier.
- Les suites professionnelles comptent à part les démarches, les propositions acceptées et les prises de fonction déclarées ou confirmées, sans rien attribuer à Fabara.
- Tous les recruteurs d'une organisation ouvrent ses démarches ; « Suivie par » dit qui en a la charge.

**Vérification propre au lot**

- La machine à états de la démarche, de la candidature, de l'entretien, de la proposition et de la prise de fonction (schéma 5.8) : chaque passage joué, chaque passage absent refusé.
- Un essai qui parcourt toutes les tâches de fond et constate qu'aucune n'écrit l'état d'une démarche.
- La matrice des droits, pour les coordonnées et les documents partagés.
- La démarche de la talent de la démonstration rejouée jusqu'à la prise de fonction, des deux côtés.

**Preuves attendues**

- La sortie des tests des machines à états.
- Les e-mails de l'entretien, de la proposition, de la prise de fonction et de la clôture, dans le transport de test.
- Les captures des écrans du bloc 5 concernés et leur écart aux planches web et mobile.

### Lot 14. Portfolio

Le talent compose son portfolio à partir de ses réalisations, avec les quatre gabarits, le prévisualise sur téléphone et sur ordinateur, choisit son adresse et le publie ; il le republie ou le retire. La page publique se lit sans compte.

**Dépend de** : lot 2 (Profil, import et visibilité), lot 11 (Pages publiques).

| Périmètre | |
|---|---|
| Exigences du PRD | F-PFL-01 à F-PFL-08, F-PUB-03, RM-08 |
| Étapes de l'App Flow | PRO-27 à PRO-33, PUB-11, PUB-12 |
| Étapes complétées | PUB-13 (lot 11), PUB-16 (lot 11), SOL-06 (lot 5) |
| Tables du schéma | `Portfolio`, `ElementPortfolio`, `PublicationPortfolio`, `PiecePublication` |
| Écrans | Bloc 3 : Portfolio publié ; Réalisation : projet technique ; Réalisation : étude ; Réalisation : recherche ; Réalisation : terrain<br>Bloc 4 : Portfolio, brouillon ; Réalisation du portfolio ; En-tête du portfolio ; Aperçu du portfolio ; Publication ; Dépublication |

**« Fait » veut dire, en plus des critères communs**

- Rien n'est publié sans le geste de publier ; la publication porte son propre contenu : modifier le profil ou le brouillon ne change pas la page.
- Publier et être visible des recruteurs sont deux états sans lien : l'un ne change jamais l'autre.
- Retirer la publication rend la page et ses fichiers inaccessibles au même instant, y compris par un lien direct vers un fichier.
- Aucune coordonnée ne paraît sans choix du talent ; la page n'est indexable que s'il l'a choisi.
- Une seule publication en ligne par portfolio, une seule par adresse : la base le tient.
- Une figure publiée a son format pour le téléphone, composé des mêmes données que celui de l'ordinateur : elle tient la largeur de l'écran, ses libellés lisibles sans agrandir (F-PFL-08).

**Vérification propre au lot**

- Les passages de la publication (schéma 5.2) et les deux unicités, contre Neon.
- Un essai qui retire une publication puis demande chacun de ses fichiers par son adresse.
- Un parcours de bout en bout, à 390 px : réalisation, aperçu, publication, lecture sans compte, retrait.

**Preuves attendues**

- La sortie des tests de publication et de retrait.
- Les captures des écrans des blocs 3 et 4 concernés et leur écart aux planches web et mobile.

### Lot 15. Équipes et services

Le responsable tient son équipe dans la durée : il change les rôles d'un membre ou le retire, lit les droits effectifs de chacun, désigne un autre responsable, consulte ses services et demande une extension. Le recruteur d'une institution mobilise dans le périmètre que son partenariat accorde.

**Dépend de** : lot 7 (Partenariats et habilitations), lot 11 (Pages publiques).

| Périmètre | |
|---|---|
| Exigences du PRD | F-REC-02, F-DEM-13, F-ORG-05, F-ORG-07, F-ORG-09 |
| Étapes de l'App Flow | ORG-15 à ORG-17, ORG-30, INST-20 |
| Étapes complétées | SOL-02 (lot 5) |
| Tables du schéma | Aucune |
| Écrans | Bloc 9 : Rôles et retrait ; Droits effectifs ; Responsables |

**« Fait » veut dire, en plus des critères communs**

- Un membre retiré perd l'accès à l'action suivante, écran resté ouvert compris ; ses démarches attendent d'être confiées.
- Le responsable ne s'attribue ni un service ni un périmètre qui n'ont pas été accordés.
- Une organisation garde toujours un responsable en cours ; le cœur refuse le retrait du dernier.
- La synthèse des droits effectifs dit, pour chaque membre, le service, le rôle, le périmètre et la période.
- Un recruteur d'une institution ne trouve que les profils de la population de sa configuration : pays, domaines et secteurs.

**Vérification propre au lot**

- Un essai qui retire un membre pendant qu'une de ses requêtes est en cours, puis rejoue la requête.
- La matrice des droits, pour les lignes des membres et des rôles, périodes passées comprises.
- La requête de recherche rejouée sous un service de recrutement accordé par partenariat, critère par critère.
- Un parcours de bout en bout sur ordinateur : rôles, retrait, second responsable, services.

**Preuves attendues**

- La sortie des tests de retrait et de la matrice.
- Les captures des écrans du bloc 9 concernés et leur écart à la planche.

### Lot 16. Administration

L'équipe Fabara fait tourner le service sans accès universel : tableau de bord des files, demandes de partenariat, évolutions d'un partenariat, signalements, suspension et sa levée, termes de compétence proposés, secteurs, pays de formation, journal, accès d'assistance, remplacement d'un responsable, rôles internes.

**Dépend de** : lot 9 (Assistant institutionnel), lot 14 (Portfolio), lot 15 (Équipes et services).

| Périmètre | |
|---|---|
| Exigences du PRD | F-DEM-14, F-ORG-09, F-ADM-05, F-ADM-07 à F-ADM-09, F-ADM-11, F-NOT-04, RM-15, Q-09 |
| Étapes de l'App Flow | ADM-01, ADM-05, ADM-11 à ADM-20, ADM-22 |
| Étapes complétées | INS-18 (lot 1), INS-21 (lot 7) |
| Tables du schéma | `AutorisationAssistance`, `SuspensionOrganisation`, `DemandeRemplacementResponsable`, `PieceRemplacement` |
| Écrans | Bloc 12 : Tableau de bord ; Demandes de partenariat ; Évolutions du partenariat ; Signalements ; Décision sur un signalement ; Suspension d'une organisation ; Termes proposés ; Secteurs ; Pays de formation ; Journal ; Accès d'assistance ; Remplacement d'un responsable ; Rôles internes<br>Bloc 13 : Suspension ; Nouvelle demande à traiter |

**« Fait » veut dire, en plus des critères communs**

- L'administration ne lit ni profil, ni CV, ni démarche par son seul rôle : il faut l'autorisation que l'utilisateur ouvre lui-même, en lecture seule, bornée dans le temps, et chaque page ouverte s'écrit au journal.
- Devant un signalement, elle ne voit que le contenu signalé ; sa décision est motivée et datée ; l'auteur apprend qu'il a été traité, sans détail.
- Une organisation suspendue garde ses démarches en cours ; elle ne publie, ne cherche ni ne sollicite ; ses offres sortent de la recherche et sa page publique ne répond plus ; la levée rétablit tout.
- Un terme proposé se rattache ou devient une compétence par un geste, jamais par une fusion automatique ; le lexique de la recherche se reconstruit ; le talent est prévenu.
- Ouvrir un pays de formation est une ligne de plus, sans mise en ligne.
- Le journal se consulte et se filtre ; il ne se modifie pas.

**Vérification propre au lot**

- La matrice des droits, pour l'administration et ses quatre rôles internes, sur chaque famille de tables : ce qu'elle lit dans ses files, ce qu'elle ne lit pas sans assistance.
- Les effets d'une suspension et de sa levée, sur la recherche, la publication, les pages publiques et les démarches.
- L'extension, la réduction, le renouvellement et l'expiration d'un partenariat, chacun avec son effet sur les droits.
- Un parcours de bout en bout sur ordinateur par file : signalement, terme proposé, remplacement d'un responsable.

**Preuves attendues**

- La sortie des tests de la matrice de l'administration.
- Le relevé du journal après un accès d'assistance.
- Les captures des écrans du bloc 12 concernés et leur écart à la planche ; le rendu de contrôle à 390 px.

### Lot 17. Recette du téléphone sur de vrais appareils

Chaque lot rend ses écrans fidèles à leur planche mobile et le prouve en machine (D-251). Ce lot joue ce qu'aucune machine ne prouve : les parcours des espaces du talent et de l'organisation sur de vrais téléphones, le clavier réel, le défilement, la barre du navigateur, l'installation sur l'écran d'accueil, et les e-mails lus dans de vrais logiciels de messagerie. Rien ne s'y rattrape : un défaut trouvé se corrige dans le lot de son écran, à la racine, et se reprouve.

**Dépend de** : lot 13 (Démarches complètes), lot 16 (Administration).

| Périmètre | |
|---|---|
| Exigences du PRD | Q-01, Q-03 |
| Étapes de l'App Flow | Aucune |
| Tables du schéma | Aucune |
| Écrans | Aucun |

**« Fait » veut dire, en plus des critères communs**

- Chaque parcours que l'UX/UI (1.4) prévoit sur téléphone est joué de bout en bout sur deux vrais téléphones au moins, un grand et un petit, dans leur navigateur.
- Clavier ouvert, sur chaque écran de saisie, le geste reste au-dessus du clavier et le champ qui a le focus reste en vue.
- Chaque e-mail de Fabara est lu dans deux vrais logiciels de messagerie au moins, sur téléphone, en mode clair et en mode sombre.
- La comparaison de chaque écran de téléphone aux captures de sa planche mobile est rejouée d'un seul bloc, sur la dernière version du système.
- Entre 391 et 1 023 px, aucun écran ne déborde ni ne se coupe ; chaque défaut trouvé a sa cause écrite : corrigé dans le lot de son écran, ou gardé avec son motif.

**Vérification propre au lot**

- La liste de recette, écran par écran, jouée sur chaque appareil, avec son résultat.
- La comparaison de tous les écrans de téléphone à leurs captures, d'un seul bloc.
- Le contrôle de débordement à 768 et à 1 023 px, sur tous les écrans.

**Preuves attendues**

- La liste de recette remplie, les appareils et les navigateurs nommés.
- Une capture par écran et par appareil ; un e-mail par gabarit et par logiciel de messagerie.
- Le relevé des défauts, avec leur cause et leur sort.

### Lot 18. Conservation, suppression et recette d'ouverture

Ce qui se garde et ce qui s'efface : la suppression d'un compte de talent et d'un compte de représentant, l'effacement d'une démarche au terme décidé, les purges du jour. Puis la recette générale avant l'ouverture aux vrais comptes : la matrice des droits entière, les parcours des quatre espaces, les performances à volume, l'accessibilité.

**Dépend de** : lot 17 (Recette du téléphone sur de vrais appareils).

| Périmètre | |
|---|---|
| Exigences du PRD | F-CPT-05, Q-02, Q-04, Q-05 |
| Étapes de l'App Flow | INS-19 |
| Tables du schéma | Aucune |
| Tâches de fond | Conservation |
| Écrans | Bloc 10 : Suppression du compte |

**« Fait » veut dire, en plus des critères communs**

- La suppression du compte d'un talent suit l'ordre du schéma (12.2), dans une transaction : démarches closes, découverte fermée, profil et fichiers supprimés, compte vidé ; l'écran dit avant ce qui subsiste.
- Le seul responsable d'une organisation ne peut pas supprimer son compte avant d'avoir transmis ce rôle.
- Au terme décidé (D-209), le contenu personnel d'une démarche s'efface et la ligne qui se compte reste ; seul le rôle de maintenance efface ce qui est figé ; chaque effacement s'inscrit au journal.
- Chaque durée du schéma (12.1) est un réglage de la tâche, pas une colonne.
- La matrice des droits passe en entier : chaque famille de tables du schéma (7.4), chaque acteur, le cas permis et le cas refusé.
- Les cibles du TRD (13.1) sont mesurées, à volume, et tenues ou dites.

**Vérification propre au lot**

- La suppression d'un compte jouée contre Neon, puis un contrôle de ce qui reste, table par table, contre le schéma (12.5).
- La tâche de conservation jouée sur des démarches closes à des dates passées, puis rejouée : elle n'efface rien de plus.
- La matrice des droits entière, d'un seul bloc.
- Les parcours de bout en bout des dix parcours de l'App Flow, à 390 px et sur ordinateur.
- Les mesures à volume de la recherche, des calculs et des lectures courantes, sur des données de synthèse.
- Le contrôle d'accessibilité de tous les écrans.

**Preuves attendues**

- Le relevé de ce qui reste après une suppression, table par table.
- La sortie de la matrice entière.
- Le tableau des mesures contre les cibles du TRD.
- La liste honnête de ce qui n'est pas couvert.

---

## 6. L'ordre de réalisation et ce qui se mène en parallèle

### 6.1 Les suites dont dépend le pitch

Un lot ne commence pas avant la vérification de ceux dont il dépend. Les suites de lots qui s'attendent l'un l'autre jusqu'au jalon du pitch, la plus longue d'abord :

| Suite | Lots |
|---|---|
| 0 → 1 → 4 → 7 → 8 → 9 → 10 | Socle ; Comptes, espaces et droits ; Organisations et offres ; Partenariats et habilitations ; Analyses institutionnelles ; Assistant institutionnel ; Jeu de démonstration et déroulé du pitch |
| 0 → 1 → 2 → 5 → 6 → 10 | Socle ; Comptes, espaces et droits ; Profil, import et visibilité ; Recherche de talents ; Sollicitation et fil d'une démarche ; Jeu de démonstration et déroulé du pitch |
| 0 → 1 → 2 → 8 → 9 → 10 | Socle ; Comptes, espaces et droits ; Profil, import et visibilité ; Analyses institutionnelles ; Assistant institutionnel ; Jeu de démonstration et déroulé du pitch |
| 0 → 1 → 4 → 5 → 6 → 10 | Socle ; Comptes, espaces et droits ; Organisations et offres ; Recherche de talents ; Sollicitation et fil d'une démarche ; Jeu de démonstration et déroulé du pitch |
| 0 → 1 → 2 → 3 → 10 | Socle ; Comptes, espaces et droits ; Profil, import et visibilité ; CV ; Jeu de démonstration et déroulé du pitch |

La plus longue passe par l'institution : c'est elle qui se commence le plus tôt possible après le lot 4.

### 6.2 Trois voies après le lot 1

Le schéma s'applique en entier au lot 0 : deux lots menés en même temps ne créent donc pas deux migrations concurrentes. Après le lot 1, trois voies avancent sans se lire l'une l'autre.

| Voie | Lots | Rejoint les autres au |
|---|---|---|
| Talent | 2, puis 3 | Lot 5 (la recherche lit les profils) |
| Organisation | 4 | Lot 5 (la recherche lit les organisations et leurs offres) |
| Institution | 7, puis 8, puis 9 ; le lot 7 attend le lot 4, le lot 8 attend aussi le lot 2 | Lot 10 |

Après le jalon du pitch, quatre suites sont indépendantes : les pages publiques (11) ; la candidature puis les démarches complètes (12, 13) ; le portfolio (14, après le 11) ; les équipes puis l'administration (15, 16).

### 6.3 Règles du travail en parallèle

- Une conversation et une branche par lot, dans son propre arbre de travail.
- Un lot rejoint la branche principale après sa vérification ; les lots en cours se remettent à jour sur elle avant leur propre vérification.
- Une correction du schéma passe seule, par la branche principale, avec sa migration, son essai et sa ligne au registre.
- Ce que plusieurs lots touchent (la fonction d'autorisation, la navigation, le script de démonstration, les composants portés) se modifie par ajout.
- Le nombre de voies menées de front est le choix du fondateur : chacune demande sa lecture des preuves.

### 6.4 Ce que chaque lot rend montrable

| Après le lot | Ce qui peut se montrer en direct |
|---|---|
| 3 | Le temps 1 : import, corrections, CV, visibilité |
| 5 | La recherche d'un recruteur et la fiche d'un profil |
| 6 | Le temps 2 en entier : sollicitation, réponse, démarche des deux côtés |
| 8 | Le temps 3 sans l'assistant : le vivier par secteur, les disponibilités, l'offre mal couverte |
| 9 | Le temps 3 en entier |
| 10 | Les trois temps sur le jeu de démonstration, rejouables et réinitialisables : le pitch en direct |

Les lots du chemin du pitch sont coupés pour que chacun ajoute un moment montrable : si l'un manque au gel, ceux qui le précèdent se montrent quand même (M-12).

---

## 7. Ce qui est servi au concours, et ce qui suit

### 7.1 Le jalon du pitch

| Temps du pitch (PRD 13) | Lots | Ce que voit le jury (DMO-08 à DMO-10) | Si un lot manque au gel |
|---|---|---|---|
| 1, la talent | 1, 2, 3 | Sur son téléphone, elle importe son ancien CV, corrige deux informations, en tire un CV soigné et devient visible | Le temps 1 se joue sur le prototype sur téléphone (bloc 7 mobile) |
| 2, l'organisation | 4, 5, 6 | L'équipe de recrutement de la banque cherche, comprend pourquoi le profil ressort, sollicite ; la talent répond ; la démarche paraît des deux côtés | Le temps 2 se joue sur le prototype ; la recherche se montre en direct si le lot 5 est vérifié |
| 3, l'institution | 7, 8, 9 | L'analyste lit le vivier par secteur et les disponibilités à venir, repère une offre mal couverte, pose sa question à l'assistant | Les vues se montrent sans l'assistant si le lot 9 manque ; sinon le prototype |
| Les données | 10 | Le jeu de démonstration, sur les organisations réelles des écrans, dites démo (D-137) | Sans ce lot, rien ne se montre en direct : c'est lui qui met l'histoire des planches en ligne |

Le reste des quatre espaces (lots 11 à 18) avance aussi loin que possible avant le concours, dans l'ordre du chapitre 6 (D-218).

### 7.2 Le gel, le mardi 24 novembre 2026 au soir

Ce soir-là, l'état de chaque lot est lu : vérifié, ou non. Ce qui est vérifié est mis en ligne, à la demande écrite du fondateur ; le jeu de démonstration est généré sur fabara.tech. Ce qui ne l'est pas ne se montre pas en direct : le prototype validé, web et téléphone, et ses secours en PDF le couvrent (D-218).

Les 25 et 26 novembre sont aux répétitions : le jeu se réinitialise entre deux (DMO-05), les questions à l'assistant sont choisies et répétées (DMO-11), la vidéo de secours s'enregistre à la dernière répétition (DMO-12). Les sessions des comptes prêts à l'emploi sont ouvertes avant le pitch : le jury ne regarde pas une connexion.

### 7.3 Les 27 et 28 novembre

Chaque page du jeu porte la mention « Exemple de démonstration » ; ses offres ne sont pas indexées. Un visiteur peut créer un compte réel (parcours 10, cas particuliers) : il ne rencontre que des lots vérifiés (3.5).

### 7.4 Le dimanche 29 novembre

Le jeu est supprimé par le script, avec ses indicateurs, sa copie d'analyse et son rôle de lecture ; le contrôle final dit qu'il ne reste rien (DMO-13). Un compte réel créé pendant le concours reste ; sa démarche sur une offre du jeu disparaît, et il en est prévenu (DMO-14).

### 7.5 Ensuite

Les lots restants reprennent dans l'ordre du chapitre 6, jusqu'à la recette d'ouverture (lot 18). La date de l'ouverture aux vrais comptes est une décision du fondateur (chapitre 10).

---

## 8. Où se prouve ce que le schéma n'a pas prouvé

Le schéma du backend dit lui-même ce que sa vérification ne couvre pas (D-216). L'inventaire de Fabara CV y ajoute deux points.

| Ce qui n'est pas prouvé | Lot | Comment cela se prouve |
|---|---|---|
| Neon et Prisma Migrate dans un vrai dépôt ; le SQL en deux temps, les extensions avant les tables | 0 | La migration initiale appliquée deux fois sur une branche Neon vide, puis les essais du schéma rejoués contre elle |
| Les rôles de base de l'application et de la maintenance, sur Neon | 0 | Un essai d'écriture interdite sous chaque rôle |
| Un rôle de lecture par partenariat et sa sécurité par ligne, créés à l'activation | 9 | La création du rôle sur Neon, puis les essais d'attaque de l'assistant |
| Les performances de la recherche à volume réel, index de sens compris | 5 | Des profils de synthèse sur une branche jetable, mesurés contre la cible du TRD (13.1), plan d'exécution gardé |
| Les performances des calculs d'indicateurs à volume réel | 8 | La durée d'un calcul complet et d'une coupe à la demande, sur les mêmes données de synthèse |
| Les performances de l'ensemble | 18 | Les cibles du TRD (13.1) mesurées une à une avant l'ouverture |
| L'algorithme de masquage complémentaire, décrit et non codé | 8 | Codé dans le cœur ; éprouvé sur des répartitions tirées au sort ; comparé au vivier composé de la planche du bloc 6, pris pour oracle |
| Les passages des machines à états, complets au regard des écrans | Chaque lot ; 13 pour la démarche | Chaque passage du schéma joué par un parcours de bout en bout, chaque passage absent refusé |
| Le moteur de rendu et ses correctifs de dépendances, dans un dépôt à plusieurs paquets | 3 | Ses tests d'origine et l'épreuve de lecture des trois modèles, avant toute adaptation |
| La lecture optique dans une tâche de fond, hors de la route où elle tourne dans Fabara CV | 2 | Un scan lu de bout en bout sur l'environnement de prévisualisation |

Le volume des essais est de cent mille profils de synthèse, l'ordre de grandeur que le TRD (8.5) donne pour ce dispositif (M-11). Le rendu du diagramme du chapitre 3 du schéma n'est pas l'affaire de ce plan.

---

## 9. Les risques et leurs parades

Ceux du TRD (section 20), précisés, et ceux que ce plan fait paraître.

| Risque | Effet | Parade | Lots |
|---|---|---|---|
| L'échéance du concours | Des fonctions manquent le 27 novembre | Le chemin du pitch d'abord, des lots qui ajoutent chacun un moment montrable, le gel, le prototype et ses secours | 0 à 10 |
| Une fuite de droits | Un recruteur lit un profil masqué, une organisation lit la démarche d'une autre | Une seule fonction d'autorisation, des accès aux données qui exigent leur contexte, la matrice des droits à chaque lot et entière à la fin | Tous |
| Le réemploi de Fabara CV plus lourd que prévu, l'éditeur surtout | La voie du talent prend du retard | L'inventaire vérifié en premier ; le moteur de rendu séparé de l'éditeur ; ce qui ne passe pas ses tests se réécrit | 2, 3 |
| Les correctifs du moteur de rendu ne s'appliquent plus | Le PDF ne sort pas | Versions figées, correctifs copiés avec le moteur, épreuve de lecture dès le début du lot | 3 |
| La lecture optique ne tourne pas dans une tâche de fond | Un scan ne se lit pas | Essai tôt dans le lot ; à défaut, la lecture reste dans une route, comme dans Fabara CV ; un PDF texte et un Word se lisent sans elle | 2 |
| Le connecteur LinkedIn bloqué ou modifié | L'import LinkedIn indisponible | L'import de CV et la saisie restent ; le type de profil est neutre, un autre connecteur le rend | 2 |
| Le coût de l'IA au-delà des crédits | La gratuité sous pression | Modèle par tâche, cache, limite quotidienne identique pour tous, coût suivi par appel | 0, 2, 3, 9 |
| La recherche par sens faible en français | Des rapprochements pauvres | L'essai comparatif des modèles avant de choisir ; les mots et le lexique répondent sans elle | 5 |
| Une question à l'assistant qui cherche une personne | La confiance des talents | Copie sans noms, rôle de base par partenariat, masquage de tout résultat, essais d'attaque, journal | 9 |
| Le masquage se contourne par soustraction | Une personne reconnaissable dans un chiffre | Essais sur des répartitions tirées au sort ; le vivier de la planche pour oracle | 8 |
| Un passage que les planches ne dessinent pas se compose à l'implémentation | Un écran composé s'écarte de la direction des planches | Les seuls composants du système et les textes des cahiers ; le journal du lot le dit composé ; sa capture va aux preuves, que le fondateur relit (D-253) | Tous les lots à écrans |
| Un écran juste en machine se comporte mal sur un vrai téléphone | Le clavier cache le geste, le défilement accroche, un e-mail se déforme dans une messagerie | La recette sur de vrais appareils | 17 |
| Deux lots menés de front touchent les mêmes fichiers | Des fusions qui cassent | Le schéma appliqué en entier au socle, les règles du chapitre 6.3 | Tous |
| Un compte ou une clé manque au moment d'un lot | Le lot attend | Le tableau du chapitre 2.3 dit quoi ouvrir, et pour quel lot | 0, 1, 2, 5 |
| Le réseau de la salle | La démonstration s'arrête | La vidéo de la dernière répétition, le partage de connexion, les secours en PDF (DMO-12) | 10 |
| Une organisation réelle se voit sur un site public sans l'avoir demandé | Une réclamation | La mention sur chaque page, les offres non indexées, la suppression le 29 novembre (D-137) | 10, 11 |
| La dépendance à un fournisseur | Une hausse de prix | Les couches d'accès séparées du TRD : IA, fichiers, PostgreSQL standard | 0 |

---

## 10. Ce qui revient au fondateur, et ce qui se règle à la SPEC d'un lot

### 10.1 Ce qui revient au fondateur

Ces points ne bloquent pas la validation du plan. Chacun se pose à son lot, avec une recommandation.

| Point | Pourquoi aucun document ne le tranche | Attendu au lot |
|---|---|---|
| Le rattachement initial des compétences d'ESCO aux huit secteurs | Le TRD (8.4) et le schéma (13.4) retiennent ESCO et confient le rattachement à l'administration (ADM-16), sans dire d'où part la première correspondance | 0 |
| L'éditeur du site, et le texte des conditions d'utilisation et de la politique de confidentialité | PUB-15 les demande courts et clairs ; D-037 écarte le réglementaire de la conception ; personne ne les a rédigés | 1 |
| Les questions prêtes de l'assistant, et la durée de la démonstration dans le pitch | Parcours 10 : choisies à l'avance, durée à fixer avec la préparation du pitch | 10 |
| Le texte des pages légales complètes et de la page sur les statistiques | Parcours 09, points ouverts | 11 |
| La date de l'ouverture aux vrais comptes | Aucun document ne la fixe | 18 |

Hors de ce plan, comme hors du schéma : les offres commerciales et leurs tarifs (QO-01), les partenariats à conclure, le réglementaire et l'hébergement des données (D-037).

### 10.2 Les réglages renvoyés à la SPEC d'un lot

Le TRD, l'App Flow et le schéma (13.6) renvoient ces valeurs aux spécifications. Aucune ne change une table.

| Lot | Réglage |
|---|---|
| 0 | Versions exactes de la stack, arrêtées à la création du dépôt (TRD 4). |
| 1 | Nombre d'envois et d'essais d'un code (parcours 01, cas particuliers). |
| 2 | Connecteur LinkedIn retenu après l'essai (QT-07). |
| 2 | Taille maximale d'un fichier et durée d'un lien temporaire (QT-03). |
| 2 | Fréquence des invitations à actualiser (QO-09). |
| 3 | Limite quotidienne de l'aide à la rédaction (RM-14). |
| 4 | Délais et contestation d'une confirmation (QO-03) : la revue manuelle suffit au lancement. |
| 5 | Modèle de représentation par sens et sa dimension (QT-01). |
| 5 | Règles fines de classement (parcours 03, points ouverts). |
| 6 | Limite de sollicitations par organisation et par jour (SOL-13). |
| 6 | Délai du rappel d'une sollicitation sans réponse (SOL-20). |
| 8 | Rendu des graphiques (QT-04) : ceux du système de design, ou une bibliothèque ; à fixer à la SPEC du lot. |
| 9 | Identifiants exacts des modèles (D-062 nomme Sonnet, et Opus pour les questions difficiles). |
| 9 | Délai et volume d'une requête de l'assistant. |

---

## 11. Décisions, choix de méthode et écarts

### 11.1 Décisions du fondateur prises pour ce plan

| Décision | Ce qu'elle tranche | Où elle s'applique |
|---|---|---|
| D-218 | Le chemin du pitch d'abord ; le gel du mardi 24 novembre 2026 au soir ; D-038 reste la cible de l'ouverture | Chapitres 4, 6 et 7 |
| D-219 | Le dépôt `Kaaramo/fabara`, privé | Chapitre 2 |
| D-220 | Le report des écarts : les documents dans la conversation du plan après sa validation, les cahiers des planches à la passe mobile | 11.3 |
| D-223 | La validation de ce plan, version 1.0, avec ses choix de méthode | Tout le document |
| D-224 | Le modèle de chaque temps d'un lot : Fable 5.2 pour le cadrage, Opus 5.5 pour l'implémentation, un écart de fond revient à Fable ; la session annonce son modèle | 3.1, 3.6 |

### 11.2 Choix de méthode

Pris à la rédaction, sur la consigne du fondateur, et inscrits au registre (D-221) ; ils lui ont été montrés à la validation, et validés avec le document (D-223).

| N° | Choix | Raison |
|---|---|---|
| M-01 | Le schéma s'applique en entier au lot 0 ; les lots écrivent les services | La carte des dépendances montre que les domaines 1 à 8 du schéma se tiennent tous entre eux : leurs tables naissent ensemble. Cela prouve Neon et Prisma Migrate dès le premier lot, et rend le travail en parallèle possible |
| M-02 | Une étape a un seul lot d'attache ; un lot ultérieur peut la compléter, et le dit | L'accueil d'une organisation existe dès sa création, et ne montre ses candidatures que plus tard : l'attacher deux fois fausserait le compte |
| M-03 | Chaque lot livre les notifications et les e-mails de ses événements ; le centre de notifications et le gabarit sont au lot 1 | Un e-mail se prouve avec l'événement qui le déclenche |
| M-04 | Les composants du système de design se portent dans le dépôt en gardant leur feuille de styles validée ; Tailwind sert à la mise en page de l'application | Le TRD (4) laisse ce point « proposé ». La feuille de styles est celle des planches validées : la garder est le plus court chemin vers des écrans identiques |
| M-05 | La fidélité d'un écran se prouve contre la capture validée de sa planche, sur les données de son cahier | C'est la méthode de l'atelier de design, où chaque écart a sa cause ; un écran juste en machine n'est pas encore un écran fidèle |
| M-06 | Le jeu de démonstration grandit avec les lots : le script naît au lot 10 pour le chemin du pitch, chaque lot suivant y ajoute ce qu'il sait créer | Le script passe par les services du cœur (schéma 11.1) : il ne peut créer que ce qu'un lot a livré |
| M-07 | La production ne sert que des lots vérifiés | Un visiteur peut créer un compte pendant le concours |
| M-08 | Retirée le 17 novembre 2026 (D-254). Elle faisait rendre à 390 px, par les règles du système, un écran sans planche mobile validée, pour l'aligner plus tard | Les douze planches mobiles sont validées (D-249) : chaque lot rend ses écrans fidèles à leurs deux planches (D-251, section 3.4) |
| M-09 | Le dépôt vit sur le poste dans `projets\fabara-app` ; les six documents restent dans le dossier du projet ; le registre reste unique | Windows ne distingue pas `fabara` de `Fabara` ; D-035 veut un seul registre |
| M-10 | Les comptes déjà ouverts chez les fournisseurs pour Fabara CV servent à Fabara, avec un projet neuf dans chacun | D-048 : un seul compte par service |
| M-11 | Les essais à volume portent sur cent mille profils de synthèse | L'ordre de grandeur du TRD (8.5) ; le jeu de démonstration, lui, ne prouve aucune performance |
| M-12 | Les lots du chemin du pitch sont coupés pour que chacun ajoute un moment montrable | Au gel, un lot qui manque ne doit pas emporter ceux qui le précèdent |
| M-13 | Une table appartient au lot qui l'emploie le premier | Le blocage se lit dans la recherche avant que le talent ait l'écran pour bloquer |
| M-14 | Le rattachement des démarches aux analyses (suites professionnelles) attend les démarches complètes, au lot 13 | La vue compte des propositions et des prises de fonction : elle n'a rien à compter avant |

### 11.3 Écarts et reports

Selon D-220, les écarts E-04, E-05, E-07, E-08 et E-11 du schéma du backend (chapitre 13.5), les décisions D-209, D-210, D-213 et D-218, et l'écart E-12 ci-dessous ont été reportés le 15 novembre 2026 dans le PRD (version 1.11), le TRD (version 1.5), l'App Flow et l'UX/UI (version 1.27). L'écart E-13, relevé pendant ce report, l'a été le même jour sur l'accord du fondateur (D-225) : PRD, version 1.12 ; TRD, version 1.6 ; parcours 04 et 08 de l'App Flow. Les six écarts qui sont dans les cahiers des planches (E-01, E-02, E-03, E-06, E-09, E-10) restent à la passe mobile, à sa clôture. L'inventaire de Fabara CV a ajouté un écart, et le report en a fait paraître un autre :

| N° | Écart | Où | Ce que suit le plan |
|---|---|---|---|
| E-12 | Le TRD écrivait « lecture d'image par Claude » pour un CV scanné ; la chaîne d'import reprise de Fabara CV, que D-044 désigne, lit l'image par Tesseract sur le serveur, sans envoyer l'image au modèle | TRD 7.2 | La chaîne reprise ; reporté au TRD, version 1.5 |
| E-13 | Trois questions tranchées se lisaient encore ouvertes, hors de la liste de D-220 : QO-11 au PRD (les rôles internes, tranchés par D-212), QT-05 et QT-06 au TRD (tranchées par le schéma, 13.4), et la nouvelle sollicitation après clôture dans les points ouverts du parcours 04 (tranchée par D-060) | PRD 17, TRD 21, App Flow 04 et 08 | Le registre et le schéma ; reporté le 15 novembre 2026 (D-225) |

Le contrôle de l'ordre des lots a fait ranger cinq étapes ailleurs que le premier découpage ne les mettait : la suite du représentant (INS-13) va avec la création de l'organisation ; le blocage d'une organisation (PRO-37) avec la sollicitation, là où une organisation existe à bloquer ; les profils suggérés pour une offre (ORG-27) avec la recherche ; la mobilisation par une institution (INST-20) avec les équipes ; les suites professionnelles (INST-10) avec les démarches complètes. Aucune étape n'est modifiée.

### 11.4 Ce que la vérification de ce plan prouve, et ce qu'elle ne prouve pas

`python outils/verifier.py`, dans `06_Implementation_Plan/`, relit ce document contre le PRD, l'inventaire des données, les sources du schéma et l'inventaire des écrans.

Elle prouve : que chaque exigence de phase 1 du PRD, chaque étape de l'App Flow, chaque table du schéma, chaque tâche de fond et chaque écran de l'inventaire appartient à un lot ; qu'aucune étape, table ni écran n'a deux lots d'attache ; qu'aucun lot ne déclare dépendre d'un lot placé après lui ; que chaque étape ne lit et n'écrit que des tables de son lot, d'un lot dont il dépend, ou d'un lot ultérieur qui dit la compléter ; que les dépendances déclarées couvrent celles que les données montrent ; que le document ne contient aucune durée chiffrée ni aucun tiret cadratin ; que chaque lot dit ce qu'il livre, ce que « fait » veut dire, sa vérification et ses preuves.

Elle ne prouve pas : que le découpage est le meilleur ; que chaque lot tient en une seule vérification à la taille voulue ; que les écrans se comportent bien sur un vrai téléphone ; que les comptes des fournisseurs existent ; que le chemin du pitch sera vérifié avant le gel. Elle ne lit pas les critères d'acceptation : qu'une exigence soit dans un lot ne dit pas que ses critères y sont tous couverts, ce que la SPEC du lot doit établir.

---

## Historique

| Version | Date | Changements |
|---|---|---|
| 0.1 | 15 novembre 2026 | Première rédaction, à partir de l'inventaire de Fabara CV, de la carte des dépendances et des décisions D-218 à D-220 |
| 1.0 | 15 novembre 2026 | Validation du fondateur (D-223), choix de méthode compris ; écarts reportés dans le PRD, le TRD, l'App Flow et l'UX/UI selon D-220 ; écart E-13 relevé |
| 1.1 | 15 novembre 2026 | Le modèle de chaque temps d'un lot (D-224) : chapitre 1, sections 3.1 et 3.6 |
| 1.2 | 15 novembre 2026 | Écart E-13 reporté dans le PRD, le TRD et l'App Flow (D-225) : entrées et section 11.3 |
| 1.3 | 17 novembre 2026 | Les planches mobiles sont toutes validées (D-249) et chaque lot rend ses écrans fidèles à leurs deux planches (D-251, D-253, D-254) : section 3.4, critère commun 6 de la section 3.2, risques, hypothèse M-08 retirée, lot 17 devenu la recette du téléphone sur de vrais appareils. L'exigence F-PFL-08, entrée au PRD 1.13 (D-190), est attachée au lot 14 ; entrées : PRD 1.13, UX/UI 1.29 |
