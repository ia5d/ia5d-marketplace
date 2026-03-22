---
name: prd-tech-writer
description: >
  This skill should be used when the user asks to "rédige-moi un PRD", "spécifie ce projet",
  "crée les specs techniques", "prépare la doc technique", "j'ai un nouveau projet à spécifier",
  "on va documenter ce SaaS", "structure mon projet tech", "je veux lancer un SaaS de...",
  or "j'ai une idée d'app...". It transforms a raw idea or brief into a complete, professional
  PRD covering vision, personas, user journeys, architecture, data, API, UI/UX, business rules,
  costs, phasing, and roadmap. Covers web JS/TS, Python, mobile, and AI projects using
  IA5D Consulting validated stacks.
---

# Rédacteur de PRD Tech — IA5D Consulting

## Objectif

Ce skill transforme une idée brute ou un brief de projet tech en un PRD complet, structuré et professionnel, rédigé selon les standards IA5D Consulting. Le résultat couvre l'intégralité des dimensions d'un produit : contexte, vision, personas, parcours utilisateur, architecture technique, données, API, UI/UX, règles métier, estimation des coûts, phasage et roadmap.

Chaque PRD est unique — sa structure s'adapte au projet, pas l'inverse. Le PRD final est sauvegardé en document Markdown structuré, prêt à être transmis à une équipe de développement ou à Claude Code.

## Fichiers de référence

Avant de rédiger tout contenu, lire **TOUS** les fichiers de référence situés dans le dossier `references/` de ce skill. Ces fichiers sont la source de vérité pour les décisions techniques et le niveau de détail attendu :

| Fichier | Contenu | Quand le lire |
|---------|---------|---------------|
| `references/01_PRD-reference.md` | PRD de référence AI B2B Prospector — structure, niveau de détail, style rédactionnel attendu | Toujours — c'est le modèle de qualité |
| `references/02_stack-tech-web-js-ia5d.md` | Stack web JavaScript/TypeScript validée par IA5D | Si le projet est web JS/TS |
| `references/03_stack-tech-web-python-ia5d.md` | Stack web Python validée par IA5D | Si le projet est web Python |
| `references/04_stack-tech-mobile-ia5d.md` | Stack mobile validée par IA5D | Si le projet est mobile |
| `references/05_frameworks-ia-ia5d.md` | Technologies et frameworks IA de l'écosystème agentic IA5D | Si le projet implique de l'IA |
| `references/06_PRD-reference-eis-club.md` | PRD de référence Plateforme EIS Club — exemple d'architecture Prisma + Sanity CMS, vitrine + annuaire, charte graphique intégrée | Modèle de qualité complémentaire, surtout pour les projets avec contenu éditorial et Sanity |
| `references/07_PRD-reference-detecteur.md` | PRD de référence Détecteur — veille commerciale B2B avec agent IA OpenClaw self-hosted, architecture hybride VPS + Vercel, Deep Research onboarding, multi-agent, webhooks, pipeline scoring | Modèle de qualité pour les projets avec agent IA self-hosted (OpenClaw), architecture hybride VPS/serverless, et workflows async par webhooks |

La lecture de ces fichiers permet de recommander la bonne stack technique, d'adopter le bon niveau de détail dans le PRD, et de respecter les conventions IA5D (pnpm, Prisma avec index, SDK direct vs MCP, serverless first, etc.).

## Processus

### Etape 1 — Recueillir le brief complet

Demander à l'utilisateur de tout transmettre en une seule fois. Ne pas poser de liste de questions. Dire simplement :

> "Décris-moi ton projet — ce que tu veux faire, le problème que ça résout, les utilisateurs visés. Partage tout ce que tu as, même si c'est brouillon."

L'utilisateur peut envoyer : une description libre, une idée, un brief client, des documents existants, des maquettes, des contraintes. Tout est bon à prendre. Une fois le brief reçu, passer directement à l'étape 2 sans poser d'autres questions.

### Etape 2 — Lire tous les fichiers de référence

Lire les 7 fichiers de référence avant toute analyse ou suggestion. Ensuite :

- Identifier le type de projet : web JS/TS, web Python, mobile, ou combinaison.
- Identifier si le projet implique des composants IA (agents, RAG, LLM, voice, vision).
- Le PRD devra suivre le même niveau de détail que `01_PRD-reference.md`.

### Etape 3 — Déduire et valider les 9 dimensions clés du PRD

À partir du brief et des fichiers de référence, déduire les réponses aux 9 dimensions critiques. L'idée est de faire le gros du travail intellectuel pour l'utilisateur : ne jamais l'interroger à froid, toujours proposer une suggestion précise et lui demander de valider ou corriger. L'objectif est qu'il ait le moins de travail possible.

Présenter les dimensions par blocs de 2 à 3 via le widget Q&A pour ne pas submerger l'utilisateur.

#### Bloc A — Vision, Parcours & Fonctionnalités

Présenter simultanément les dimensions 1, 2 et 3 :

**Dimension 1 — Vision produit**
Formuler une proposition de valeur claire basée sur le brief : quel problème spécifique le produit résout-il, pour qui, et en quoi c'est différent. Proposer une formule de type "Nous aidons [cible] à [résoudre X] en [moyen]."

**Dimension 2 — Parcours utilisateur**
Décrire le parcours typique de bout en bout : comment un utilisateur découvre le produit, s'inscrit, réalise sa première action de valeur, revient. Identifier le "moment aha" clé.

**Dimension 3 — Fonctionnalités MVP**
Proposer une liste de 5 à 7 fonctionnalités indispensables classées par priorité (Critique / Haute / Moyenne), avec une phrase d'explication pour chacune. Se baser sur le brief et les patterns du PRD de référence.

Demander validation : "Est-ce que cette vision, ce parcours et ces fonctionnalités correspondent à ce que tu imagines ? Qu'est-ce que tu veux ajuster ?"

#### Bloc B — Données & Automatisation

**Dimension 4 — Modèle de données**
Déduire les principales entités du projet et proposer un schéma de relations simplifié avec les clés étrangères principales et les cardinalités. Se baser sur les fonctionnalités validées en Bloc A.

**Dimension 5 — Automatisation & Workflows**
Identifier les processus à automatiser : notifications, jobs planifiés (crons), traitements background, intégrations tierces, webhooks. Proposer les outils adaptés depuis `05_frameworks-ia-ia5d.md` (Inngest, QStash, Celery, n8n selon la stack).

Demander validation : "Voici les entités de données et les automatisations que j'ai identifiées — est-ce complet ? Y a-t-il des entités ou des workflows que j'aurais manqués ?"

#### Bloc C — UI/UX & Rôles

**Dimension 6 — UI/UX Design**
Proposer une direction visuelle cohérente avec le type de projet et la cible (B2B SaaS = Light mode sobre / Consumer = plus expressif). Lister les écrans principaux. Demander impérativement la charte graphique si elle existe, ou proposer un design system depuis les références IA5D.

**Dimension 7 — Rôles et permissions**
Déduire les types d'utilisateurs probables et proposer une matrice de permissions simplifiée : qui peut voir quoi, créer quoi, modifier quoi, administrer quoi.

Demander validation : "Voici la direction UI/UX et les rôles que je propose — est-ce que ça correspond à ce que tu imagines ?"

#### Bloc D — Règles métier & Scalabilité

**Dimension 8 — Règles métier**
Identifier les contraintes et règles spécifiques au domaine : limites (max X items par user), calculs (scoring, pondération), validations métier, conformité (RGPD, secteur réglementé).

**Dimension 9 — Scalabilité & Performance**
Proposer des estimations de volumétrie (users au lancement, à 6 mois, à 1 an) basées sur le marché cible et des cibles de performance réalistes (temps de réponse < 500ms, uptime 99%). Recommander l'infrastructure adaptée depuis les fichiers de référence.

Demander validation : "Voici les règles métier et les cibles de performance que j'ai identifiées — est-ce réaliste par rapport à tes ambitions ?"

### Etape 4 — Demander la charte graphique

Avant de rédiger la section UI/UX du PRD, si elle n'a pas encore été transmise :

> "Pour la section UI/UX, transmets-moi la charte graphique du projet (couleurs, typographie, logo, mode clair/sombre, références visuelles). Si elle n'existe pas encore, décris l'univers visuel que tu imagines — je proposerai un design system complet dans le PRD."

### Etape 5 — Proposer le plan de sections du PRD

À partir des 9 dimensions validées, construire le plan de sections adapté à CE projet spécifique. Chaque PRD est unique : adapter la structure, ne pas copier celle du PRD de référence (le PRD de référence sert de modèle de qualité et de niveau de détail, pas de template structurel).

Présenter le plan via Q&A pour validation avant de commencer à rédiger.

### Etape 6 — Rédiger le PRD section par section

Rédiger chaque section avec le niveau de détail du PRD de référence :

- **Tableaux structurés** pour toutes les données comparatives
- **Diagrammes ASCII** pour les flux et architectures
- **Blocs de code TypeScript/Prisma/Python** quand pertinent (schémas BDD, exemples d'API, services clés)
- **Changelogs versionnés** avec date et décisions prises
- **Checklists pré-implémentation** (comptes à créer, clés API, validations)

Appliquer la stack technique recommandée depuis les fichiers de référence sauf instruction contraire de l'utilisateur. Intégrer la charte graphique dans la section UI/UX avec palette complète, typographie, composants et principes visuels.

### Etape 7 — Valider les sections critiques

Soumettre via Q&A pour validation explicite avant de continuer :

1. **Architecture du système** — le diagramme d'architecture complet
2. **Stack technique retenue** — avec tableau "Alternative rejetée / Raison"
3. **Estimation des coûts** — coûts mensuels infrastructure détaillés

Ces trois sections engagent techniquement et financièrement le client. Ne pas les finaliser sans validation.

### Etape 8 — Finaliser et livrer

- Intégrer le changelog (version, date, décisions prises)
- Ajouter la checklist pré-implémentation (comptes à créer, clés API, validations)
- Produire le fichier `PRD-[nom-projet]-v1.0.md`
- Sauvegarder dans le dossier outputs
- Partager le lien avec l'utilisateur

## Règles

Ces règles existent pour garantir la qualité et la cohérence de chaque PRD produit. Elles découlent de l'expérience accumulée sur les projets IA5D.

### Interaction avec l'utilisateur

- Ne jamais interroger l'utilisateur sur les 9 dimensions à froid — toujours déduire, proposer, puis valider. L'utilisateur corrige plutôt que de créer à partir de zéro, ce qui est beaucoup plus rapide et efficace.
- Ne jamais présenter plus de 3 dimensions à la fois — toujours par blocs pour ne pas submerger.
- Toujours valider le plan de sections avant de rédiger.
- Toujours valider les sections critiques (architecture, stack, coûts) avant de continuer.

### Qualité du PRD

- Ne jamais produire un PRD générique — chaque PRD doit refléter le contexte business réel du client.
- Ne jamais commencer à rédiger sans avoir reçu ou proposé une charte graphique.
- Ne jamais omettre les sections Architecture des données, Endpoints API et Règles métier — ce sont les sections que les développeurs consultent le plus.
- Toujours numéroter les versions du PRD et maintenir le changelog.

### Décisions techniques

- Ne jamais hardcoder des décisions techniques sans les justifier — chaque choix doit avoir une colonne "Alternative rejetée" et "Raison". Cette transparence permet à l'équipe de comprendre les trade-offs et de remettre en question si nécessaire.
- Ne jamais proposer un VPS en V1 si une solution serverless suffit — la simplicité opérationnelle prime pour un MVP.
- Ne jamais utiliser le MCP Firecrawl dans les architectures déterministes — SDK direct. Le MCP est fait pour les agents autonomes qui choisissent leurs outils, pas pour les pipelines dont l'ordre est fixe.
- Toujours utiliser pnpm sur les projets web JS/TS — c'est le standard IA5D.
- Ne jamais produire un schéma Prisma sans les index appropriés — les performances en dépendent.
- Ne jamais omettre le diagramme des relations entre les modèles de données.
- Quand le projet inclut du contenu éditorial (événements, articles, pages marketing, vitrine, partenaires, équipe), recommander Sanity CMS plutôt qu'un admin CRUD custom. Sanity offre un Studio visuel prêt à l'emploi qui économise ~10-15h de développement et une bien meilleure UX pour les non-développeurs. Les données applicatives (users, auth, relations, transactions) restent dans Prisma/SQLAlchemy — ne jamais mélanger les deux couches.
- Toujours séparer clairement dans le PRD quelles entités relèvent de la BDD applicative (Prisma/SQLAlchemy) et lesquelles relèvent du CMS éditorial (Sanity), en expliquant pourquoi.

### Mises à jour progressives

Chaque fois qu'un utilisateur précise explicitement de ne plus faire quelque chose, ou qu'une nouvelle décision architecturale ou stack est validée par IA5D, mettre à jour la section Règles de ce fichier SKILL.md en conséquence. Les règles évoluent avec les projets.
