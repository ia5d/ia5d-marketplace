---
name: claude-code-setup
description: >
  This skill should be used when the user asks to "configure Claude Code", "setup mon environnement",
  "prépare mon Claude Code", "génère le CLAUDE.md", "setup le projet", "configure les agents",
  "prépare l'environnement de dev", "mets en place Claude Code", "je veux commencer à développer",
  "setup l'environnement de développement", or any request to prepare a Claude Code development
  environment from an existing PRD. It generates the complete .claude/ directory structure (agents,
  commands, settings.json) and the CLAUDE.md project context file, all adapted to the project's
  tech stack. Requires a PRD in context. The output is a single comprehensive prompt that the user
  pastes into Claude Code to auto-generate the entire setup.
---

# Générateur de Setup Claude Code — IA5D Consulting

## Objectif

Ce skill prend le PRD d'un projet et génère le setup complet de l'environnement Claude Code, adapté à la stack technique du projet. Le livrable est un **seul prompt complet** que l'utilisateur colle directement dans Claude Code — l'IA se charge de créer tous les fichiers automatiquement.

Le setup comprend :
1. **`CLAUDE.md`** — Le fichier de contexte projet (stack, conventions, règles, workflow, documents de référence)
2. **`.claude/agents/`** — Les sous-agents spécialisés (code-reviewer, code-simplifier, verify-app, et éventuellement responsive-checker)
3. **`.claude/commands/`** — Les commandes slash (ship, quick-commit, test-and-fix, review-changes)
4. **`.claude/settings.json`** — Les permissions et les hooks (formatter automatique)

Tout est adapté dynamiquement selon la stack technique extraite du PRD : Next.js/TypeScript, Python/Django/FastAPI, React Native/Expo, Vue/Nuxt, etc.

## Prérequis

1. **Un PRD** — Le document de spécification produit. C'est la source principale pour extraire : le nom du projet, la description, la stack technique complète, les conventions, le design system, l'architecture, et les contraintes.

Si le PRD est manquant : "Pour générer le setup Claude Code, j'ai besoin du PRD de ton projet. Il me faut au minimum la stack technique. Tu peux le coller ici ou utiliser le skill PRD Tech Writer pour en créer un."

**Optionnel mais utile :**
- **Une charte graphique** — Si le projet a un frontend, la charte graphique permet de renseigner les règles de design dans le `CLAUDE.md` (couleurs hex, typographie, composants UI).

## Fichiers de référence

Avant de rédiger le prompt, lire le fichier de référence :

| Fichier | Contenu | Quand le lire |
|---------|---------|---------------|
| `references/01_claude-code-setup-reference.md` | **Setup complet de référence** — Exemple réel pour AI B2B Prospector (Next.js + TypeScript + Tailwind + Prisma). Contient le CLAUDE.md complet, les 4 agents, les 4 commandes, le settings.json, et les notes d'adaptation par stack. | **Toujours** — c'est le modèle de qualité |

## Processus

### Étape 1 — Vérifier les prérequis

Vérifier que le PRD est en contexte. Si absent, demander à l'utilisateur de le fournir.

### Étape 2 — Analyser le PRD et extraire la stack

À partir du PRD, extraire :

- **Nom du projet** et description courte
- **Stack technique complète** :
  - Frontend : framework (Next.js, React, Vue, Svelte, none), language (TypeScript, JavaScript), styling (Tailwind, CSS Modules, Styled Components), UI library (Shadcn UI, Vuetify, none)
  - Backend : framework (Next.js API, Django, FastAPI, Flask, Express, none), ORM (Prisma, SQLAlchemy, Django ORM, Drizzle), BDD (PostgreSQL, MySQL, MongoDB, SQLite)
  - Auth : solution (Better Auth, NextAuth, Clerk, custom, Django auth)
  - Package manager : pnpm, npm, yarn, pip, uv, poetry
  - Formatter : Prettier, Black, Ruff, ESLint
  - Test runner : Jest, Vitest, Pytest, unittest
- **Design system** : direction artistique, police, couleurs principales (si charte graphique disponible)
- **Architecture** : monorepo, App Router vs Pages Router, API REST vs Server Actions, etc.
- **Workflow Git** : solo dev (push main) ou équipe (PRs, branches)

### Étape 3 — Adapter le setup à la stack

En fonction de la stack détectée, adapter chaque composant du setup :

#### CLAUDE.md — Adaptations par stack

| Section | Next.js/TS | Python/Django | Python/FastAPI | React Native | Vue/Nuxt |
|---------|-----------|---------------|----------------|-------------|----------|
| Stack | Next.js App Router, Tailwind, Prisma | Django, DRF, PostgreSQL | FastAPI, SQLAlchemy, Alembic | React Native, Expo, TypeScript | Nuxt 3, Vue 3, Tailwind |
| Package manager | pnpm | pip/uv/poetry | pip/uv | pnpm/yarn | pnpm |
| Règles TypeScript | strict: true, Zod | N/A → typing Python, mypy | N/A → typing Python, Pydantic | strict: true, Zod | strict: true (si TS) |
| Règles Design | Tailwind + Shadcn UI | Templates Django ou DRF pur | Pas de frontend (API) | StyleSheet/NativeWind | Tailwind + composants Vue |
| Règles Architecture | App Router, Server Actions | MVT Django, DRF ViewSets | Routeur FastAPI, Depends | Navigation React Native | Nuxt file-based routing |
| Vérification | pnpm typecheck + lint + build | mypy + ruff + pytest | mypy + ruff + pytest | pnpm typecheck + lint | pnpm typecheck + lint + build |

#### Agents — Adaptations par stack

**code-reviewer** (toujours présent) :
- Next.js/TS : Vérifie TypeScript strict, Tailwind, Server Actions, Prisma
- Python : Vérifie typing, PEP8, SQL injections, Django/FastAPI conventions
- Mobile : Vérifie performance native, re-renders, navigation

**code-simplifier** (toujours présent) :
- Identique quel que soit le langage, adapte les commandes de vérification

**verify-app** (toujours présent) :
- Next.js/TS : `pnpm typecheck && pnpm lint && pnpm build`
- Python : `mypy . && ruff check . && pytest`
- Mobile : `pnpm typecheck && pnpm lint && expo doctor`

**responsive-checker** (frontend uniquement) :
- Next.js/TS + Tailwind : Vérifie breakpoints Tailwind (sm:, md:, lg:, xl:)
- React Native : Vérifie Dimensions API, useWindowDimensions
- Vue/Nuxt + Tailwind : Identique à Next.js
- Python backend pur : **NE PAS INCLURE** cet agent

#### Commands — Adaptations par stack

**ship** et **quick-commit** : Identiques, toujours Git.

**test-and-fix** :
- Next.js/TS : `pnpm typecheck` → `pnpm lint` → `pnpm build` → `pnpm test`
- Python : `mypy .` → `ruff check .` → `pytest`
- Mobile : `pnpm typecheck` → `pnpm lint` → `expo doctor` → `pnpm test`

**review-changes** : Identique, toujours Git diff.

#### Settings.json — Adaptations par stack

**Permissions :**
- Next.js/TS : `pnpm *`, `npx *`, `git *`, `gh *`
- Python : `pip *`, `python *`, `pytest *`, `uv *`, `ruff *`, `mypy *`, `git *`, `gh *`
- Mobile : `pnpm *`, `npx *`, `expo *`, `eas *`, `git *`, `gh *`

**Hook PostToolUse (formatter) :**
- Next.js/TS : `npx prettier --write $FILE_PATH`
- Python : `ruff format $FILE_PATH` ou `black $FILE_PATH`
- Vue/Nuxt : `npx prettier --write $FILE_PATH`

### Étape 4 — Générer le prompt complet

Produire **un seul fichier Markdown** contenant le prompt complet que l'utilisateur va coller dans Claude Code. Ce prompt doit contenir :

1. **L'instruction principale** — Dire à Claude Code de créer la structure `.claude/` et le `CLAUDE.md`
2. **Le contenu exact de chaque fichier** — CLAUDE.md, chaque agent, chaque commande, settings.json
3. **L'arborescence cible** — Pour que Claude Code sache quoi créer où

Structure du prompt :

```
# Setup Claude Code — {Nom du projet}

## Instruction

Crée la structure suivante dans le répertoire du projet. Chaque fichier doit être créé avec le contenu exact fourni ci-dessous.

## Arborescence à créer

{tree complet}

## Fichier 1 : CLAUDE.md (à la racine du projet)

{contenu complet du CLAUDE.md}

## Fichier 2 : .claude/settings.json

{contenu JSON}

## Fichier 3 : .claude/agents/code-reviewer.md

{contenu}

## Fichier 4 : .claude/agents/code-simplifier.md

{contenu}

## Fichier 5 : .claude/agents/verify-app.md

{contenu}

## Fichier 6 : .claude/agents/responsive-checker.md (si frontend)

{contenu}

## Fichier 7 : .claude/commands/ship.md

{contenu}

## Fichier 8 : .claude/commands/quick-commit.md

{contenu}

## Fichier 9 : .claude/commands/test-and-fix.md

{contenu}

## Fichier 10 : .claude/commands/review-changes.md

{contenu}
```

### Étape 5 — Livrer le prompt

Sauvegarder le prompt en fichier Markdown : `PROMPT-CLAUDE-CODE-SETUP-{NOM-PROJET}.md`

Livrer avec cette consigne :

> "Voici le prompt de setup de ton environnement Claude Code. Colle-le directement dans Claude Code (dans le terminal, avec Claude Code lancé dans le répertoire de ton projet). L'IA va créer automatiquement le CLAUDE.md, les agents, les commandes et le settings.json — tout adapté à ta stack. Après ça, tu es prêt à développer."

## Règles

### Adaptation obligatoire

- Ne JAMAIS copier le setup de référence tel quel. Chaque setup est adapté au PRD du projet : nom, description, stack, design, conventions, architecture.
- Si le PRD ne précise pas un élément (ex: formatter), choisir la convention la plus courante pour la stack (Prettier pour JS/TS, Ruff pour Python).
- Si le projet n'a pas de frontend, ne pas inclure le `responsive-checker` ni les règles Design/Tailwind.

### Qualité du CLAUDE.md

- Le CLAUDE.md est le fichier le plus important — c'est ce que Claude Code lit en premier à chaque session.
- Il doit contenir TOUTES les informations nécessaires pour qu'un Claude Code sans contexte préalable puisse travailler sur le projet.
- La section Stack doit lister CHAQUE technologie avec son rôle exact.
- La section Règles absolues doit être adaptée à la stack (pas de règles TypeScript dans un projet Python).
- La section Documents de référence doit pointer vers les vrais chemins des fichiers du projet.

### Qualité des agents

- Chaque agent a un rôle clair et unique — pas de chevauchement.
- Les agents en lecture seule (code-reviewer, responsive-checker, verify-app) ne doivent PAS avoir les outils Write/Edit.
- Le code-simplifier est le seul agent qui modifie du code.
- Les commandes de vérification dans chaque agent doivent correspondre exactement à la stack (pas de `pnpm` dans un projet Python).

### Qualité des commandes

- Les commandes sont des workflows automatisés — elles ne demandent pas de confirmation.
- `ship` push toujours sur main (workflow solo dev). Si le PRD mentionne un workflow équipe, adapter avec des branches et PRs.
- `test-and-fix` boucle jusqu'à 0 erreurs — c'est une boucle, pas un one-shot.

### Qualité du settings.json

- Les permissions doivent couvrir TOUS les outils CLI de la stack — l'objectif est zéro popup de permission pendant le dev.
- Le hook PostToolUse doit utiliser le bon formatter pour la stack.
- Ne jamais inclure de permissions dangereuses (rm -rf, sudo, etc.).
- **Jamais de bloc `deny`, et jamais de `deny` sur les fichiers d'environnement** (`Read(./.env)`, `Read(./.env.local)`, `Read(./.env.*.local)` et leurs variantes). Ces fichiers sont deja hors du depot par `.gitignore` : les rendre illisibles a l'assistant n'ajoute aucune protection et l'empeche de brancher un prestataire, de reperer une cle manquante ou de fusionner un bloc sans creer de doublon. Un doublon dans un `.env` est silencieux : c'est la premiere occurrence qui gagne.

### Un seul prompt, un seul fichier

- Le livrable est toujours un SEUL fichier Markdown contenant TOUT le setup.
- L'utilisateur n'a qu'une action à faire : coller le prompt dans Claude Code.
- Claude Code se charge de créer tous les fichiers — l'utilisateur ne crée rien manuellement.

### Cohérence avec le PRD

- Le nom du projet dans le CLAUDE.md doit correspondre au PRD.
- La stack listée doit correspondre exactement au PRD.
- Si le PRD mentionne un plugin IA5D, le documenter dans le CLAUDE.md.
- Les conventions de nommage des sprints doivent être cohérentes avec le workflow décrit dans le PRD.
