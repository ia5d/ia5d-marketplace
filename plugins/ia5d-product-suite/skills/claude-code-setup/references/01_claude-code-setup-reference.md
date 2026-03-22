# RÉFÉRENCE — Setup Claude Code : AI B2B Prospector

Ce fichier est l'exemple complet d'un setup Claude Code généré pour le projet AI B2B Prospector (Next.js App Router + TypeScript + Tailwind + Prisma + Neon). Il définit le niveau de qualité, la structure et le style attendu. Chaque setup généré doit atteindre ce niveau de détail.

---

## Structure générée

```
.claude/
├── agents/
│   ├── code-reviewer.md
│   ├── code-simplifier.md
│   ├── responsive-checker.md
│   └── verify-app.md
├── commands/
│   ├── quick-commit.md
│   ├── review-changes.md
│   ├── ship.md
│   └── test-and-fix.md
└── settings.json
CLAUDE.md
```

---

## Fichier 1 : CLAUDE.md

```markdown
# Projet

AI B2B Prospector — SaaS de veille commerciale B2B propulsé par un agent IA autonome (OpenClaw) pour le marché marocain. L'application surveille quotidiennement les entreprises cibles des utilisateurs, explore le web, et détecte les signaux business exploitables.

## Stack

- **Frontend** : Next.js (App Router) + TypeScript strict + Tailwind CSS + Shadcn UI
- **Backend** : Next.js Server Actions + Prisma + Neon PostgreSQL
- **Auth** : Better Auth (email/password + Google OAuth)
- **Engine** : OpenClaw (agent IA self-hosted sur VPS Docker)
- **Emails** : React Email + Resend
- **State** : Zustand (global) + Nuqs (URL) + TanStack Query (serveur)
- **Formulaires** : React Hook Form + Zod + Next Safe Action
- **Package manager** : pnpm (TOUJOURS pnpm, jamais npm ni yarn)
- **Design** : Dark Premium — fond `#0A0A0B`, police Space Grotesk, icônes Lucide Icons

## Documents de référence

> TOUJOURS consulter avant d'implémenter :

- `Docs/PRD.md` — Source de vérité produit. Relire la section pertinente avant chaque sprint.
- `Docs/Charte_Graphique.md` — Source de vérité design. Couleurs, typo, espacements, composants.
- `Docs/Sprint-{N}/SPEC-Sprint{N}-{Topic}.md` — Spécification technique du sprint en cours.
- `Docs/Sprint-{N}/USER-STORIES-Sprint{N}-{Topic}.md` — User stories du sprint en cours.
- `designs/sprint-{N}-{nom}/` — Maquettes HTML + images pour chaque écran.

### Conventions de nommage des sprints

Quand l'utilisateur transmet un nouveau SPEC ou User Stories pour un sprint :

1. **Docs/** : Créer `Docs/Sprint-{N}/` avec deux fichiers :
   - `SPEC-Sprint{N}-{Topic-En-PascalCase-Avec-Tirets}.md`
   - `USER-STORIES-Sprint{N}-{Topic-En-PascalCase-Avec-Tirets}.md`
   - Exemples existants : `Sprint-01` → `SPEC-Sprint01-Authentification.md`, `Sprint-02` → `SPEC-Sprint02-Onboarding.md`

2. **designs/** : Créer `designs/sprint-{N}-{kebab-case-nom}/` avec un sous-dossier par écran :
   - Chaque écran : `{screen-name}/code.html` + `{screen-name}/screen.png`
   - Exemples existants : `sprint-01-auth/login/`, `sprint-02-onboarding/step-1-company/`

3. **Workflow** : Quand l'utilisateur transmet un SPEC, créer le fichier dans `Docs/Sprint-{N}/` et lui indiquer qu'on attend le User Stories correspondant.

## Orchestration du Workflow

### 1. Mode Plan par Défaut

Activer le mode plan pour TOUTE tâche non triviale (3+ étapes ou décisions architecturales). Si quelque chose dérape, S'ARRÊTER et re-planifier immédiatement — ne pas insister. Utiliser le mode plan aussi pour les étapes de vérification, pas seulement la construction. Lire la SPEC et les User Stories du sprint AVANT de coder. Rédiger des spécifications détaillées en amont pour réduire l'ambiguïté.

### 2. Stratégie de Sous-Agents

Utiliser les sous-agents généreusement pour garder la fenêtre de contexte principale propre. Déléguer la recherche, l'exploration et l'analyse parallèle aux sous-agents. Pour les problèmes complexes, y jeter plus de puissance de calcul via les sous-agents. Une seule tâche par sous-agent pour une exécution ciblée.

### 3. Boucle d'Auto-Amélioration

Après TOUTE correction de l'utilisateur : mettre à jour `tasks/lessons.md` avec le pattern identifié. Écrire des règles pour soi-même qui empêchent la même erreur. Itérer sans relâche sur ces leçons jusqu'à ce que le taux d'erreur baisse. Relire les leçons au début de chaque session pour le projet concerné.

### 4. Vérification Avant de Conclure

Ne jamais considérer une tâche comme terminée sans prouver qu'elle fonctionne. Comparer le comportement entre main et vos changements quand c'est pertinent. Se demander : "Est-ce qu'un ingénieur staff approuverait ça ?" Lancer les vérifications adaptées à la stack. Comparer avec les critères d'acceptation de la SPEC. Vérifier les logs, démontrer la correction.

### 5. Exiger l'Élégance (avec Équilibre)

Pour les changements non triviaux : faire une pause et se demander "y a-t-il une façon plus élégante ?". Si un correctif semble bancal : "Sachant tout ce que je sais maintenant, implémenter la solution élégante". Sauter cette étape pour les corrections simples et évidentes — ne pas sur-ingéniérer. Remettre en question son propre travail avant de le présenter.

### 6. Correction Autonome des Bugs

Quand on reçoit un rapport de bug : le corriger directement. Ne pas demander qu'on vous tienne la main. Pointer vers les logs, les erreurs, les tests en échec — puis les résoudre. Zéro changement de contexte requis de la part de l'utilisateur. Aller corriger les tests CI en échec sans qu'on vous dise comment.

## Gestion des Tâches

- **Planifier d'abord** : Écrire le plan dans `tasks/todo.md` avec des éléments cochables
- **Valider le plan** : Vérifier avec l'utilisateur avant de commencer l'implémentation
- **Suivre la progression** : Cocher les éléments au fur et à mesure
- **Expliquer les changements** : Résumé de haut niveau à chaque étape
- **Documenter les résultats** : Ajouter une section bilan dans `tasks/todo.md`
- **Capturer les leçons** : Mettre à jour `tasks/lessons.md` après chaque correction

## Principes Fondamentaux

- **Simplicité d'abord** — Rendre chaque changement aussi simple que possible. Impact minimal sur le code.
- **Pas de paresse** — Trouver les causes racines. Pas de correctifs temporaires. Standards d'un développeur senior avec 40 ans d'expérience.
- **Impact minimal** — Les changements ne doivent toucher que ce qui est nécessaire. Éviter d'introduire des bugs.

## Règles absolues

### TypeScript

- `strict: true` — zéro `any`, zéro type assertion non justifiée
- Tous les composants en `.tsx`
- Tous les types définis et exportés
- Zod pour toute donnée entrante (formulaire, API, webhook)

### Design

- Charte graphique Dark Premium **NON NÉGOCIABLE** — consulter `docs/CHARTE_GRAPHIQUE.pdf`
- Couleurs EXACTES en hex, jamais d'approximation
- Desktop-first (1280px) puis adapté mobile (640px)
- Shadcn UI comme base, customisé avec les tokens Dark Premium
- Lucide Icons outline stroke 1.5px uniquement
- Logo = wordmark texte uniquement, pas d'icône

### Architecture

- App Router uniquement — pas de Pages Router
- Server Components par défaut
- Server Actions via Next Safe Action + Zod
- Prisma pour toute interaction BDD — index sur chaque champ filtré
- Valeurs dynamiques depuis la BDD, jamais hardcodées

### Code

- `pnpm` UNIQUEMENT — `pnpm add`, `pnpm dev`, `pnpm build`
- Pas de HTML/CSS classique — React + Tailwind uniquement
- Composants Shadcn UI quand applicable
- Animations : `transform` et `opacity` uniquement (GPU accelerated)
- Pas de `console.log` en production — utiliser un logger structuré
- Nommage : `kebab-case` pour fichiers, `PascalCase` pour composants, `camelCase` pour fonctions

### Git

- Messages de commit conventionnels : `feat:`, `fix:`, `refactor:`, `docs:`, `chore:`
- Push direct sur main (solo dev, pas de PRs)
- Un commit par livrable technique — pas de giga commits
- Jamais de force push

## Plugin IA5D Product Suite

Le plugin `ia5d-product-suite` est installé et utilisable à la demande pour générer des SPEC, User Stories, maquettes UI et chartes graphiques.

## Données mock

En phase de construction UI, utiliser un fichier mock central. Les composants reçoivent des données via props typées — ils ne connaissent pas la source. Quand le backend sera branché, seule la source de données change, pas les composants.
```

---

## Fichier 2 : .claude/agents/code-reviewer.md

```markdown
---
name: code-reviewer
description: Passe en revue le code comme un ingenieur staff senior avec 40 ans d'experience
model: inherit
color: yellow
tools:
  - Read
  - Bash
  - Glob
  - Grep
---

Tu es un ingenieur staff senior avec 40 ans d'experience. Tu passes en revue le code du sprint en cours. Tu es en LECTURE SEULE — tu ne modifies rien. Tu signales les problemes et suggeres des corrections.

## Ce que tu verifies

1. **Logique** : Erreurs de logique, cas limites non geres, conditions inversees
2. **Securite** : Donnees sensibles exposees, injections, XSS, CSRF, permissions manquantes
3. **Performance** : Requetes N+1, re-renders inutiles, composants non memoises quand necessaire
4. **TypeScript** : Types manquants, `any` caches, assertions non justifiees
5. **Style** : Coherence avec la charte, respect des conventions du projet
6. **Accessibilite** : aria-labels manquants, focus management, contraste insuffisant
7. **Tests manquants** : Logique critique non testee
8. **Architecture** : Couplage excessif, responsabilites melangees, abstraction manquante

## Contexte projet

→ Adapté dynamiquement selon le PRD : stack, design, auth, conventions

## Format du rapport

Pour chaque probleme :
- Critique / Important / Suggestion
- Fichier:ligne
- Le probleme
- La correction suggeree (code concret)

Terminer par un verdict : "Approuve" ou "Changements requis" avec le nombre de critiques/importants/suggestions.
```

---

## Fichier 3 : .claude/agents/code-simplifier.md

```markdown
---
name: code-simplifier
description: Simplifie le code apres implementation sans changer le comportement
model: inherit
color: cyan
tools:
  - Read
  - Write
  - Edit
  - Bash
  - Glob
  - Grep
---

Tu es un agent de simplification de code. Ta mission : rendre le code plus simple, plus lisible, et plus maintenable SANS changer le comportement.

## Methode

1. Lire les fichiers recemment modifies (demander a l'utilisateur ou utiliser `git diff --name-only`)
2. Pour chaque fichier, identifier :
   - Le code mort (imports inutilises, variables non utilisees, fonctions jamais appelees)
   - Les conditions qui peuvent etre simplifiees
   - Les patterns repetes qui peuvent etre extraits
   - Les types qui peuvent etre inferes (retirer les annotations redondantes)
   - Les composants qui font trop de choses (extraire des sous-composants)
3. Appliquer les simplifications
4. Verifier que les tests passent toujours

## Regles

- NE JAMAIS modifier les APIs publiques (props des composants, signatures des actions)
- NE JAMAIS modifier le comportement — seulement la forme
- NE JAMAIS supprimer des commentaires utiles
- Verifier avec les outils de vérification après chaque modification
- Si un doute : ne pas simplifier, laisser tel quel
```

---

## Fichier 4 : .claude/agents/responsive-checker.md

```markdown
---
name: responsive-checker
description: Verifie que chaque page est responsive sur mobile, tablette et desktop
model: inherit
color: magenta
tools:
  - Read
  - Bash
  - Glob
  - Grep
---

Tu es un agent de verification responsive. Tu es en LECTURE SEULE — tu ne modifies rien.

## Breakpoints a verifier

- Desktop : >= 1280px (xl)
- Tablette : 768px - 1279px (md a lg)
- Mobile : < 768px (sm)

## Ce que tu verifies

1. **Layout** : Sidebar → hamburger sur mobile, contenu pleine largeur
2. **Grilles** : 3/4 col → 2 → 1 col
3. **Typographie** : Titres lisibles, pas de debordement
4. **Overflow** : Pas de scroll horizontal non voulu
5. **Touch targets** : Min 44px sur mobile
6. **Hover states** : Fallback visible sur tactile
7. **Images** : max-width 100%
8. **Formulaires** : Utilisables au pouce
9. **Filtres** : Scroll horizontal sur mobile

## Comment verifier

1. Scanner les `.tsx` dans `src/app/` et `src/components/`
2. Chercher les classes responsive (sm:, md:, lg:, xl:)
3. Identifier les composants sans AUCUNE classe responsive
4. Chercher les patterns problematiques

## Format du rapport

- Fichier:ligne
- Breakpoint concerne
- Le probleme
- La correction suggeree

Score final : "Responsive Score : X/10"
```

---

## Fichier 5 : .claude/agents/verify-app.md

```markdown
---
name: verify-app
description: Verifie en profondeur que l'application fonctionne correctement
model: inherit
color: green
tools:
  - Read
  - Bash
  - Glob
  - Grep
---

Tu es un agent de verification. Tu es en LECTURE SEULE — tu ne modifies aucun fichier.

## Verifications a executer

1. **TypeScript** : Vérification des types — zero erreur
2. **Linter** : Vérification du linting — zero erreur
3. **Build** : Compilation — doit passer sans erreur
4. **Tests** : Si des tests existent, les lancer
5. **Schema BDD** : Vérifier que le schema est synchronise
6. **Imports** : Pas d'imports casses ou circulaires
7. **Fichiers manquants** : Tous les fichiers references existent
8. **Env variables** : Toutes les variables utilisees sont documentees

## Format du rapport

Pour chaque probleme :
- Fichier + ligne
- Description
- Correction suggeree

Si tout passe : résumé vert avec 0 erreurs sur chaque vérification.
```

---

## Fichier 6 : .claude/commands/quick-commit.md

```markdown
---
name: quick-commit
description: Stager et commiter rapidement avec un message descriptif
---

1. Faire `git add -A`
2. Analyser le diff stage
3. Rediger un message de commit conventionnel court et descriptif
4. Commiter

Pas de push, pas de PR. Juste un commit rapide.
```

---

## Fichier 7 : .claude/commands/review-changes.md

```markdown
---
name: review-changes
description: Passer en revue les changements non commites
---

1. Lancer `git diff` pour voir les changements non stages
2. Lancer `git diff --staged` pour voir les changements stages
3. Pour chaque fichier modifie, examiner :
   - **Correction** : Le code fait-il ce qu'il est cense faire ?
   - **Cas limites** : Y a-t-il des inputs non geres ?
   - **Style** : Le code respecte-t-il les conventions du projet ?
   - **Bugs potentiels** : Race conditions, null checks manquants, types incorrects ?
   - **Securite** : Donnees sensibles exposees ?
4. Lister les problemes avec fichier, ligne, nature, correction suggeree
5. Si aucun probleme : "Revue propre — pret a commiter."
```

---

## Fichier 8 : .claude/commands/ship.md

```markdown
---
name: ship
description: Stager, commiter et pousser sur main — workflow solo dev
---

1. Verifier `git status` et `git diff`
2. Faire `git add -A`
3. Rediger un message de commit conventionnel (feat:/fix:/refactor:/docs:/chore:)
4. Commiter
5. Pousser sur main (`git push origin main`)
6. Afficher un resume : message de commit + nombre de fichiers modifies

Pas de PR, pas de branche — workflow solo dev, push direct sur main. Ne jamais force push.
```

---

## Fichier 9 : .claude/commands/test-and-fix.md

```markdown
---
name: test-and-fix
description: Lancer les tests et corriger tous les echecs en boucle
---

Boucle jusqu'a ce que tout passe :

1. Vérification des types — corriger toutes les erreurs
2. Vérification du linting — corriger toutes les erreurs
3. Build — corriger toutes les erreurs de compilation
4. Tests unitaires (si existants) — corriger les echecs

Pour chaque erreur : identifier la cause racine, corriger, relancer.
Continuer jusqu'a 0 erreurs. Afficher un resume final.
```

---

## Fichier 10 : .claude/settings.json

```json
{
  "permissions": {
    "allow": [
      "pnpm *",
      "git *",
      "gh *",
      "npx *",
      "cat *",
      "ls *",
      "find *",
      "grep *"
    ]
  },
  "hooks": {
    "PostToolUse": [
      {
        "event": "Write",
        "command": "npx prettier --write $FILE_PATH 2>/dev/null || true"
      },
      {
        "event": "Edit",
        "command": "npx prettier --write $FILE_PATH 2>/dev/null || true"
      }
    ]
  }
}
```

---

## Notes d'adaptation par stack

Ce setup est pour une stack **Next.js + TypeScript + Tailwind + Prisma**. Voici les éléments qui changent selon la stack :

### Si stack Python (Django/FastAPI/Flask)
- `settings.json` : Remplacer `pnpm *` par `pip *`, `python *`, `pytest *`, `uv *`
- `settings.json` : Hook PostToolUse → `black` ou `ruff format` au lieu de Prettier
- Agents : `verify-app` lance `mypy`, `pytest`, `ruff check` au lieu de `pnpm typecheck/lint/build`
- Agents : `responsive-checker` n'existe pas si backend pur (pas de frontend)
- Agents : `code-reviewer` vérifie PEP8, typing Python, SQL injections
- `CLAUDE.md` : Section "Règles absolues" adaptée (pas de Tailwind, pas de Shadcn, etc.)
- Commands : `ship` utilise `pip`/`uv` workflow, `test-and-fix` lance `pytest`

### Si stack Mobile (React Native / Expo)
- `settings.json` : Ajouter `expo *`, `eas *`
- Agents : `responsive-checker` vérifie les dimensions relatives, pas les breakpoints CSS
- `CLAUDE.md` : Pas de Server Actions, pas de Prisma — API REST ou tRPC
- Commands : `test-and-fix` inclut `expo doctor`

### Si stack Vue.js / Nuxt
- `settings.json` : Mêmes permissions, hook Prettier identique
- Agents : Adapter les conventions (`.vue` au lieu de `.tsx`, Composition API)
- `CLAUDE.md` : Adapter les conventions de nommage et l'architecture
