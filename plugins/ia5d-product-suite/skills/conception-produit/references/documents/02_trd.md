# 02 — TRD, document d'exigences techniques

Exemple : `../exemples/fabara/02_TRD.md` (version 1.6, 21 sections, décidé en quatre blocs D-042 à D-045).

## Ce qu'il dit

Il dit **avec quoi et comment** le produit est construit. Chaque choix porte l'option écartée et sa
raison. Il ne détaille pas les tables (Backend Schema) et ne chiffre pas les montants (étude financière),
mais donne l'ordre de grandeur des coûts.

## Le principe qui le gouverne : aucune technologie par défaut

Le fondateur de Fabara l'a exigé (D-036) : aucune technologie n'est retenue parce qu'un projet existant
l'utilise ou parce qu'un outil de rédaction recommande une stack habituelle. Le TRD part des exigences
du PRD, compare les options et justifie. Le réemploi de l'existant est un critère parmi d'autres ; s'il
conduit au même choix après analyse, ce choix est retenu.

Le dossier `../stacks/` contient le catalogue IA5D (web JS/TS, web Python, mobile, frameworks d'IA) : il
sert de liste de candidates et de bonnes pratiques éprouvées (pnpm, Prisma avec index, serverless
d'abord, SDK direct plutôt que MCP dans un pipeline déterministe, Sanity pour le contenu éditorial).
Le lire, puis comparer sur les besoins du projet.

## Inventaire avant d'écrire

Les exigences du PRD qui commandent l'architecture : supports (web, mobile, hors ligne), droits et
cloisonnement, recherche, IA, fichiers, temps réel, volumes, échéance, budget, compétences de l'équipe,
existant réutilisable. Elles forment le tableau de la section 1.

## Brainstorming : par blocs

Présenter la stack par blocs cohérents, chacun avec recommandation, options écartées et raisons, validé
puis inscrit au registre avant le suivant. Sur Fabara :

1. **Socle** : architecture (cœur métier unique, API versionnée), langage, framework web, mobile.
2. **Données** : base, accès aux données, recherche, fichiers, tâches de fond, démonstration.
3. **IA, connexion, e-mails** : couche d'accès aux modèles, fournisseur, authentification, envoi.
4. **Hébergement et suivi** : hébergeur, base gérée, région, erreurs, usage.

Les détails qui précisent un bloc validé sans avoir été discutés un par un (outil de monorepo,
bibliothèque de formulaires, limites d'usage) sont marqués **(proposé)** et se confirment à la relecture.
Une recommandation forte que le fondateur rejette se note comme rejetée, avec son motif (Fabara, D-048).

## Structure

| N° | Section | Contenu |
|---|---|---|
| 1 | Ce que la technique doit garantir | Tableau : exigence du PRD → réponse technique → section |
| 2 | Architecture d'ensemble | Diagramme ASCII ; le principe (où vivent les règles) |
| 3 | Organisation du code | Arborescence du dépôt ; choix et écartés |
| 4 | Stack retenue | Tableau : couche, choix, écarté, raison, décision ou « (proposé) » |
| 5 | API | Forme, versionnement, règles communes (erreurs, pagination, idempotence) |
| 6 | Autorisation | Les conditions d'un droit ; leur mise en œuvre unique côté serveur ; la matrice de tests bloquante |
| 7 | IA | Couche d'accès, modèle par tâche, maîtrise du coût, qualité (jeux d'essai) |
| 8 | Recherche | Signaux, droits dans la requête, explications, montée en charge |
| 9+ | Sections propres au produit | Fabara : aide à la décision institutionnelle, CV et PDF |
| — | Fichiers | Stockage, liens temporaires, tailles |
| — | Tâches de fond, notifications, messages | Outil, liste des tâches, rejouabilité |
| — | Qualité de service | Cibles chiffrées (temps de réponse, disponibilité), téléphone et connexion modeste, accessibilité |
| — | Environnements et domaines | Local, test, prévisualisation, production |
| — | Mobile | Ce qui est préparé, même sans code |
| — | Réemploi de l'existant | Ce qui se reprend, sous quelle condition (inventaire vérifié, tests d'origine) |
| — | Sécurité | Authentification, secrets, journal, protections |
| — | Qualité logicielle | Types, linter, tests, intégration continue |
| — | Coûts | Ordre d'idée au lancement, par poste, avec la date du tarif |
| — | Risques techniques | Risque, effet, parade |
| — | Questions techniques ouvertes | `QT-nn` et le moment où elles se tranchent (essai comparatif, SPEC d'un lot) |
| — | Historique | Versions |

## Qualité attendue

- Chaque ligne du tableau de stack a son option écartée. Une raison du type « c'est populaire » ne suffit
  pas : elle renvoie à une exigence.
- Le diagramme montre où vivent les règles, où sont les données, qui appelle qui.
- Les versions exactes des bibliothèques sont arrêtées à la création du dépôt, sur les dernières stables :
  le TRD cite l'ordre de grandeur, et vérifie les faits récents (Context7, documentation officielle)
  avant d'affirmer une capacité.
- Les coûts sont datés et sourcés ; une estimation dit ses hypothèses.

## Vérification

Chaque exigence de qualité du PRD et chaque règle qui commande l'architecture apparaît au tableau de la
section 1 ; chaque `D-xxx` cité existe ; le script `verifier_tracabilite.py`.

## Après validation

Décision de validation « choix marqués proposé compris » ; prompt de reprise de l'App Flow.
