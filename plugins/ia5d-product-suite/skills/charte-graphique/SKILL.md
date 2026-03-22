---
name: charte-graphique
description: >
  This skill should be used when the user asks to "crée la charte graphique", "design system",
  "charte graphique", "identité visuelle", "palette de couleurs", "branding de mon app",
  "crée le branding", "génère la charte", "couleurs et typo de mon projet", or any request
  to create a visual identity and design system for a tech project. It requires a PRD in context
  to understand the project's sector, audience, and personality. It brainstorms design directions
  with the user, then generates a premium .docx brand guidelines document using the docx skill.
  The document is then converted to PDF. Always comes after the PRD skill in the workflow.
---

# Générateur de Charte Graphique — IA5D Consulting

## Objectif

Ce skill crée une charte graphique complète et premium pour un projet tech à partir de son PRD. Il brainstorme avec l'utilisateur sur la direction artistique, propose des palettes de couleurs et des polices adaptées au secteur, puis produit un document Word (.docx) professionnel et structuré en utilisant les compétences du skill docx. Le document est ensuite converti en PDF.

Le livrable final est un document de design system complet couvrant : direction artistique, palette de couleurs, typographie, iconographie, espacements, composants UI, et variables CSS — prêt à être transmis à un développeur ou utilisé dans le skill maquette.

## Prérequis

1. **Un PRD en contexte** — Le PRD est la source de vérité pour comprendre le secteur d'activité, le public cible, le positionnement, les fonctionnalités et le type d'application (web/mobile). Sans PRD, demander à l'utilisateur d'en créer un via le skill `prd-tech-writer`.

2. **Le skill docx** — Ce skill utilise les compétences du skill docx d'Anthropic pour produire le document final. Toujours invoquer le skill docx pour la génération du fichier Word. Ne jamais utiliser le skill pdf directement — on crée d'abord le .docx, puis on le convertit en PDF.

## Fichiers de référence

Avant de commencer le brainstorming, lire les fichiers de référence dans `references/`. Ce sont 3 chartes graphiques réalisées pour des projets réels, couvrant 3 univers visuels très différents :

| Fichier | Projet | Univers | Quand s'en inspirer |
|---------|--------|---------|---------------------|
| `references/01_charte-b2b-prospector.pdf` | AI B2B Prospector — SaaS veille commerciale | **Dark Premium** : noir profond, accents violet/cyan, Space Grotesk, futuriste tech | Projets SaaS B2B, IA, data, monitoring, outils tech, dashboards sombres |
| `references/02_charte-ia5d.pdf` | IA5D Consulting — Cabinet conseil IA | **Light Corporate Tech** : blanc/bleu profond, accents Electric Blue, Söhne/Inter, minimalisme radical | Projets corporate, consulting, SaaS B2B premium, services professionnels |
| `references/03_charte-eis-club.pdf` | EIS Club — Plateforme étudiante | **Institutionnel Chaleureux** : bleu profond/or, Poppins, piliers colorés, communautaire | Projets éducation, communauté, association, plateforme sociale, événementiel |

Ces fichiers définissent le niveau de qualité attendu et la structure du document final. Ne jamais copier une charte telle quelle — s'inspirer de la structure et du niveau de détail tout en étant original dans les propositions de couleurs et polices.

## Processus

### Étape 1 — Analyser le PRD

Lire le PRD en contexte et extraire :

- **Secteur d'activité** : tech, finance, santé, éducation, e-commerce, SaaS B2B, etc.
- **Public cible** : dirigeants, développeurs, étudiants, grand public, etc.
- **Positionnement** : premium, accessible, technique, chaleureux, institutionnel, etc.
- **Type d'application** : web dashboard, app mobile, plateforme communautaire, outil interne, etc.
- **Nom du projet** : pour personnaliser la charte
- **Mots-clés de marque** : valeurs, attributs, ton

### Étape 2 — Demander les préférences utilisateur

Avant de proposer quoi que ce soit, demander à l'utilisateur s'il a déjà des choix ou des préférences. Utiliser le widget AskUserQuestion :

**Question 1** : "As-tu déjà des préférences pour ta charte graphique ?"
- "J'ai déjà des choix (couleurs, police, logo)" → demander de les partager
- "J'ai une vague idée" → demander de la décrire
- "Aucune idée, propose-moi" → passer directement au brainstorming

**Question 2** (si aucune idée) : "Quel mode préfères-tu pour ton application ?"
- "Dark mode" → palette sombre en priorité
- "Light mode" → palette claire en priorité
- "Les deux" → proposer les deux variantes
- Laisser l'utilisateur s'exprimer librement aussi

### Étape 3 — Brainstormer la direction artistique

À partir du PRD et des préférences, proposer **2-3 directions artistiques** différentes. Pour chaque direction, présenter :

1. **Nom de la direction** (ex: "Dark Premium", "Clean Corporate", "Vibrant Modern")
2. **Positionnement** en une phrase
3. **Palette suggérée** : 3-4 couleurs principales avec hex
4. **Police suggérée** : 1 police principale + fallback
5. **Ambiance** en 3 mots

Présenter via AskUserQuestion avec des previews pour que l'utilisateur puisse comparer visuellement.

**Règles de proposition :**
- Ne jamais proposer les mêmes palettes que les chartes de référence — s'inspirer des structures mais être original sur les couleurs
- Adapter les polices au secteur : tech → géométriques (Space Grotesk, Outfit, Satoshi), corporate → classiques (Söhne, Inter, Plus Jakarta Sans), créatif → expressives (Cabinet Grotesk, General Sans, Switzer), éducation → conviviales (Poppins, Nunito, DM Sans)
- Proposer des combinaisons de couleurs harmonieuses — utiliser la théorie des couleurs (complémentaire, analogue, triadique)
- Toujours inclure des neutres et des sémantiques (success, warning, error)

### Étape 4 — Affiner avec l'utilisateur

Une fois la direction choisie, affiner les détails :

- Palette complète : primary (3-4 nuances), accent (3 nuances), neutres/surfaces (4-5), texte (4-5), sémantiques (4)
- Police confirmée avec hiérarchie typographique complète (Display → Caption)
- Principes directeurs (4 mots-clés)
- Attributs de marque (5 mots-clés)
- Mode (dark/light/les deux)

Valider chaque choix avec l'utilisateur avant de passer à la génération.

### Étape 5 — Générer le document avec le skill docx

Invoquer le skill docx pour créer un document Word premium. Le document doit suivre cette structure (8-10 sections) :

**Page de couverture :**
- Titre "Charte Graphique" (grand, bold)
- Nom du projet
- Tagline ou slogan si disponible
- Client + Auteur
- Date

**Table des matières :**
- Numérotée, avec numéros de pages

**Section 01 — Direction Artistique :**
- Citation/mantra du projet
- Description du positionnement
- Principes directeurs (4, avec descriptions)
- Attributs de marque (5 mots-clés)

**Section 02 — Palette de Couleurs :**
- Primary — avec 3-4 nuances, hex, noms, usages
- Accent — avec 3 nuances, hex, noms, usages
- Fond & Surfaces — 4 nuances
- Texte & Neutres — 4-5 nuances
- Sémantiques — success, warning, error, info avec hex
- Si le projet a des catégories/piliers/signaux colorés → section dédiée
- Règle de répartition (ex: "60/30/10")

**Section 03 — Typographie :**
- Police principale + alternative web
- Philosophie typographique
- Hiérarchie : Display, H1, H2, H3, Body, Caption (font, taille, poids, usage)
- Règles typographiques

**Section 04 — Iconographie :**
- Bibliothèque recommandée (Lucide Icons par défaut)
- Style (Outline, Stroke width)
- Tailles standards (16px, 20px, 24px, 32px) avec usages
- Icônes clés du projet (tableau fonction → icône)

**Section 05 — Espacements :**
- Système de spacing (base 4px)
- Tokens (space-1 à space-12) avec valeurs et usages
- Layout principal (sidebar, header, breakpoints)

**Section 06 — Composants UI :**
- Boutons : primary, secondary, CTA (avec bg, text, radius, height, hover)
- Cards (bg, border, radius, padding, shadow)
- Inputs (height, bg, border, radius, focus)
- Badges/Pills
- Exemple de card métier si pertinent

**Section 07 — Variables CSS :**
- Bloc :root complet avec toutes les variables organisées par catégorie
- Prêtes à copier-coller dans un projet Tailwind ou CSS

**Pied de page final :**
- "Référence design officielle — {Nom du projet}"
- Client + Date

### Étape 6 — Livrer et convertir

1. Générer le .docx via le skill docx
2. Convertir le .docx en PDF
3. Livrer les deux fichiers à l'utilisateur
4. Nommage : `CHARTE_GRAPHIQUE_{NOM_PROJET}.docx` et `.pdf`

## Règles

### Originalité

- Ne jamais copier une palette de référence telle quelle. Les 3 chartes de référence servent de modèle de structure et de qualité, pas de contenu à reproduire.
- Si le projet est dans le même secteur qu'une référence (ex: SaaS B2B comme Prospector), proposer quand même des couleurs différentes.
- Varier les polices entre les projets — ne pas toujours proposer Space Grotesk ou Inter.

### Production

- Toujours utiliser le skill docx pour la génération du document Word. Ne jamais utiliser le skill pdf directement pour créer la charte. Le workflow est : docx → conversion PDF.
- Le document doit être visuellement premium : sections bien espacées, tableaux propres, hiérarchie claire.
- Les couleurs doivent être présentées avec des tableaux (hex + nom + usage), pas en simple liste.

### Cohérence avec le PRD

- Les couleurs de catégories/signaux métier mentionnées dans le PRD doivent être intégrées dans la charte (section dédiée).
- Le mode (dark/light) doit être cohérent avec le type d'application décrit dans le PRD.
- Le nombre de composants UI documentés doit correspondre aux écrans décrits dans le PRD.

### Interaction

- Toujours demander d'abord si l'utilisateur a des préférences existantes. Ne jamais imposer une direction sans validation.
- Présenter 2-3 options pour que l'utilisateur ait le choix.
- Valider la palette complète avant de générer le document — les modifications post-génération sont coûteuses.
