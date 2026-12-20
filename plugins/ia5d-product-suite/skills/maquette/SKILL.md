---
name: maquette
description: >
  This skill should be used when the user asks to "génère les maquettes", "crée les écrans",
  "prompt UI", "blocs d'écrans", "génère l'interface", "UI de mon app", "les écrans de mon application",
  "passe à la maquette", or any request to generate UI screens from an existing PRD. It analyzes
  a PRD and a design system/charte graphique to detect all application screens, organize them into
  logical blocks, and generate pixel-perfect UI prompts for each block. Requires both a PRD and
  a charte graphique in context. Covers web (React/Next.js) and mobile (React Native).
---

# Générateur de Maquettes UI — IA5D Consulting

## Objectif

Ce skill analyse un PRD tech existant et une charte graphique pour détecter tous les écrans nécessaires à l'application, les organiser en blocs logiques, puis générer pour chaque bloc un prompt UI complet et détaillé. Le prompt généré est prêt à être collé dans n'importe quel outil de génération (Cursor, Claude Code, Lovable, v0) pour produire l'interface pixel-perfect.

Le skill ne génère pas le code UI lui-même — il produit le prompt qui permettra de le générer. Chaque prompt est un document autonome contenant tout le contexte nécessaire : design system complet, specs pixel-perfect de chaque composant, états, animations, responsive, arborescence fichiers, et données mock.

**IMPORTANT — Ordre de génération obligatoire :**
1. **D'abord le Design System** — Toujours générer le prompt du Design System en premier. C'est la fondation de tous les écrans. L'utilisateur doit le générer dans son outil de design AVANT de passer aux écrans.
2. **Ensuite les blocs d'écrans** — Chaque bloc référence le Design System déjà en place, sans le dupliquer intégralement.

## Prérequis — Ce qui doit être en contexte

Ce skill ne peut pas fonctionner sans ces deux éléments :

1. **Un PRD** — Le document de spécification produit (produit par le skill `conception-produit`, avec le TRD, l'App Flow et le reste du dossier de conception, ou fourni par l'utilisateur). C'est la source de vérité pour identifier les écrans, les parcours, les fonctionnalités et les données.

2. **Une charte graphique** — Le design system du projet (PDF, image, ou description textuelle). C'est la source de vérité pour les couleurs, la typographie, les espacements, les composants UI et la direction artistique.

Si l'un des deux est manquant, demander à l'utilisateur de le fournir avant de continuer. Ne jamais inventer une charte graphique ou un PRD.

## Fichiers de référence

Avant de rédiger tout prompt, lire les fichiers de référence dans `references/`. Ces fichiers sont des exemples réels de prompts UI générés pour le projet AI B2B Prospector — ils définissent le niveau de détail, la structure et le style attendu :

| Fichier | Contenu | Quand le lire |
|---------|---------|---------------|
| `references/00_design-system-reference.md` | **Prompt Design System de référence** — Exemple complet d'un prompt qui configure les fondations visuelles (palette couleurs avec tokens/hex/usages, specs composants, typographie, espacements, breakpoints). C'est LE modèle pour la génération du Design System. | **Toujours en premier** — c'est la fondation de tout |
| `references/01_bloc-auth.md` | Prompt de référence pour un bloc Authentification (4 écrans : Login, Register, Forgot Password, Reset Password). Exemple complet avec split layout, Google OAuth, validations, états d'erreur/succès. | Toujours — c'est le modèle de qualité principal pour les blocs |
| `references/02_bloc-onboarding.md` | Prompt de référence pour un bloc Onboarding (3 étapes wizard avec stepper, ajout dynamique d'items, grille de sélection, écran de transition succès). | Quand le projet a un onboarding ou un wizard multi-étapes |
| `references/03_bloc-dashboard.md` | Prompt de référence pour un bloc Dashboard (sidebar, header, stats, filtres, feed de cards, pagination, états vides). | Quand le projet a un dashboard ou une vue liste principale |
| `references/04_bloc-ecrans-systeme.md` | Prompt de référence pour les écrans système (Splash screen, Loading state, Page 404). | Toujours — tout projet a besoin d'écrans système |

## Processus

### Étape 1 — Vérifier les prérequis

Vérifier que le PRD et la charte graphique sont bien en contexte. Si l'un manque :

- PRD manquant : "Pour générer les blocs UI, j'ai besoin du PRD de ton projet. Tu peux le coller ici ou utiliser le skill PRD pour en créer un."
- Charte graphique manquante : "Pour respecter ton design system, j'ai besoin de ta charte graphique (PDF, image ou description). Partage-la et on commence."

### Étape 2 — Extraire le design system depuis la charte graphique

À partir de la charte graphique, extraire et structurer TOUTES les informations visuelles :

- **Direction artistique** : positionnement (Dark Premium, Light Clean, etc.), principes directeurs
- **Palette de couleurs** : fond/surfaces, primary/CTAs, accents, texte/neutres, sémantiques, couleurs spécifiques métier — chaque couleur avec son token, son hex et son usage
- **Typographie** : police principale + fallback, hiérarchie complète (Display → Caption)
- **Iconographie** : bibliothèque, style, tailles standards
- **Espacements** : système de spacing avec tokens
- **Composants de base** : boutons (primary, secondary, CTA), inputs, cards, badges — avec toutes les specs (bg, border, radius, height, hover, focus, disabled)
- **Variables CSS** : si fournies dans la charte
- **Layout** : breakpoints, structure (sidebar width, header height)

### Étape 3 — Générer le prompt Design System (OBLIGATOIRE, TOUJOURS EN PREMIER)

**C'est l'étape la plus critique.** Avant tout écran, générer un prompt Design System autonome et complet. Ce prompt sera le premier que l'utilisateur générera dans son outil de design. Il pose les fondations visuelles de toute l'application.

Le prompt Design System doit suivre cette structure (voir `references/00_design-system-reference.md` pour le modèle) :

```
# DESIGN SYSTEM — {DIRECTION ARTISTIQUE}

## Application : {Nom de l'app}

## Palette de couleurs

### Fond & Surfaces
| Token | Hex | Usage |
→ Toutes les couleurs de fond et surfaces avec token, hex exact, usage précis

### Primary — CTAs & Actions
| Token | Hex | Usage |
→ Couleurs primaires pour boutons et actions

### Accent {Nom} — {Rôle}
| Token | Hex | Usage |
→ Couleurs d'accent (une section par famille d'accent)

### Texte & Neutres
| Token | Hex | Usage |
→ Toutes les nuances de texte

### Sémantiques
| Token | Hex | Usage |
→ Success, Warning, Error, Info

### Couleurs métier (si applicable)
| Signal/Catégorie | Couleur | Hex |
→ Couleurs spécifiques au domaine métier (ex: signaux business, catégories)

## Specs communes
| Propriété | Valeur |
→ Police, icônes, espacements, bouton primary, bouton secondary, input, cards, breakpoints
→ Chaque composant avec TOUTES ses propriétés (bg, text, border, radius, height, hover, focus, disabled)
```

**Règles du prompt Design System :**
- Chaque couleur doit avoir son **token** (nom), son **hex exact**, et son **usage concret**
- Les specs des composants doivent être **pixel-perfect** : bg, text color, border, radius, height, hover state, focus state, disabled state
- Les breakpoints doivent être listés explicitement avec leurs valeurs en px
- Le prompt doit être 100% issu de la charte graphique — ne rien inventer
- Il doit être **autonome** : un développeur qui ne connaît pas le projet peut configurer tout le design system juste avec ce document

**Livraison :** Sauvegarder en fichier Markdown `PROMPT-00-DESIGN-SYSTEM.md` et le livrer à l'utilisateur avec cette consigne :

> "Voici le prompt de ton Design System. C'est la première chose à générer dans ton outil de design (v0, Lovable, Cursor, etc.) AVANT de générer le moindre écran. Il pose les fondations visuelles de toute ton application : palette de couleurs, typographie, composants de base, espacements. Une fois ce Design System en place, on passe aux écrans bloc par bloc."

### Étape 4 — Analyser le PRD et détecter les écrans

Parcourir le PRD en entier pour identifier :

1. **Les parcours utilisateur** → chaque étape = potentiellement un écran
2. **Les pages listées** → liste explicite des écrans
3. **Les fonctionnalités** → certaines impliquent des écrans dédiés
4. **Les écrans système** → toujours inclure : Splash, Loading, 404, état vide

### Étape 5 — Organiser en blocs logiques

Regrouper les écrans en blocs cohérents :

- **Authentification** : Login, Register, Forgot/Reset Password, Verify Email
- **Onboarding** : Wizard multi-étapes, configuration initiale
- **Dashboard / Vue principale** : Layout, stats, filtres, feed, pagination
- **Fiches détail** : Pages de détail
- **Notifications** : Centre de notifications
- **Paramètres** : Profil, préférences, sécurité
- **Écrans système** : Splash, Loading states, 404, états vides

Présenter la liste des blocs à l'utilisateur avec le nombre d'écrans par bloc et demander validation.

**Important :** Rappeler à l'utilisateur que le Design System a déjà été généré (étape 3) et que chaque bloc qui suit s'appuie sur cette fondation.

### Étape 6 — Générer les prompts bloc par bloc

Pour chaque bloc, à la demande de l'utilisateur, générer un prompt complet en suivant cette structure :

```
# PROMPT — BLOC {N} : {NOM DU BLOC}
## Application : {Nom de l'app}

## CONTEXTE
→ Rappel du projet, du bloc, des écrans concernés

## DESIGN SYSTEM — RAPPEL
→ Rappel condensé du Design System (pas la version intégrale, juste les éléments
   pertinents pour ce bloc : couleurs utilisées, composants concernés, specs des
   éléments spécifiques à ce bloc)
→ Mentionner : "Le Design System complet a été généré dans PROMPT-00-DESIGN-SYSTEM.md"

## LES {N} ÉCRANS À GÉNÉRER
### ÉCRAN {N} — {NOM} (`{route}`)
→ Specs pixel-perfect de chaque écran

## COMPOSANTS RÉUTILISABLES À CRÉER
## ARBORESCENCE FICHIERS
## ANIMATIONS & TRANSITIONS
## RESPONSIVE
## DONNÉES MOCK
## NOTES IMPORTANTES
```

### Étape 7 — Livrer chaque prompt en fichier .md

Sauvegarder chaque prompt en fichier Markdown avec cette nomenclature :

- `PROMPT-00-DESIGN-SYSTEM.md` — Toujours le premier
- `PROMPT-BLOC-01-{NOM}.md` — Premier bloc d'écrans
- `PROMPT-BLOC-02-{NOM}.md` — Deuxième bloc
- etc.

## Règles

### Design System obligatoire

- Le Design System est TOUJOURS le premier livrable. Aucun bloc d'écran ne peut être généré avant que le prompt Design System n'ait été produit et livré.
- Si l'utilisateur demande directement un bloc d'écran sans avoir le Design System, lui dire : "Avant de générer ce bloc, je dois d'abord produire le prompt de ton Design System — c'est la fondation de tous tes écrans. On commence par là."
- Le Design System n'est jamais dupliqué intégralement dans les prompts de blocs. Les blocs contiennent uniquement un rappel condensé des éléments pertinents + une référence vers `PROMPT-00-DESIGN-SYSTEM.md`.

### Qualité des prompts

- Chaque prompt doit être **autonome** — un développeur sans contexte supplémentaire doit pouvoir produire l'UI complète (le Design System ayant déjà été généré au préalable).
- **Pixel-perfect** — chaque couleur en hex, chaque taille en px, chaque espacement défini.
- **Tous les états** — default, hover, focus, active, loading, disabled, error, success.
- **Données réalistes** — adaptées au contexte métier du PRD, pas de Lorem ipsum.
- **Animations précisées** — type, durée en ms, easing, delay.
- **Responsive complet** — comportement à chaque breakpoint.

### Cohérence

- Le design system est extrait UNE FOIS (étape 2-3) et sert de fondation pour tous les blocs.
- Les composants réutilisables doivent être cohérents entre les blocs.
- Les données mock doivent être cohérentes entre les blocs.

### Adaptation

- Ne jamais copier les exemples de référence tels quels — le contenu est toujours adapté au PRD du projet.
- Si le PRD est pour une app mobile, adapter : pas de sidebar, bottom tabs, composants natifs.

### Interaction

- Toujours générer le Design System en premier, puis présenter la liste des blocs.
- Générer un bloc à la fois, à la demande de l'utilisateur.
- Si l'utilisateur fournit des maquettes existantes, adapter le prompt pour coller au design.
- Pour les ajustements, produire un mini prompt ciblé plutôt que regénérer tout le bloc.
