---
name: spec-stories
description: >
  This skill should be used when the user asks to "rédige les specs", "crée les user stories",
  "spécifications techniques du sprint", "stories du sprint", "specs et user stories",
  "prépare les specs", "rédige les stories", "specs fonctionnelles", "cahier de user stories",
  "découpe en user stories", "prépare le sprint", or any request to produce detailed technical
  specifications and/or user stories from an existing PRD. Specs and User Stories are ALWAYS
  delivered together as a pair — requesting one automatically produces the other. Requires a PRD
  and a charte graphique in context. Covers web JS/TS, Python, mobile, and AI projects.
---

# Rédacteur de Specs & User Stories — IA5D Consulting

## Objectif

Ce skill transforme un PRD existant en spécifications techniques détaillées (SPEC) et user stories narratives (USER-STORIES) pour un sprint, un module ou une feature donnée. Les deux documents sont **toujours produits ensemble** — ils forment un couple indissociable. La SPEC est le document de référence technique pour le développeur ; les User Stories sont le document narratif qui raconte l'expérience utilisateur attendue.

Le résultat est un duo de fichiers Markdown prêts à être transmis à un développeur ou à Claude Code pour l'implémentation.

## Prérequis — Ce qui doit être en contexte

Ce skill ne peut pas fonctionner sans ces deux éléments :

1. **Un PRD** — Le document de spécification produit (produit par le skill `conception-produit`, avec le TRD, l'App Flow et le reste du dossier de conception, ou fourni par l'utilisateur). C'est la source de vérité pour les fonctionnalités, l'architecture, le modèle de données, les parcours utilisateur et la stack technique.

2. **Une charte graphique** — Le design system du projet (PDF, image ou document). C'est la source de vérité pour les couleurs (hex), la typographie, les espacements, les composants UI, les animations et la direction artistique. Indispensable pour rédiger les specs pixel-perfect des écrans.

Si l'un des deux est manquant, demander à l'utilisateur de le fournir avant de continuer :

- PRD manquant : "Pour rédiger les specs et user stories, j'ai besoin du PRD de ton projet. Tu peux le coller ici ou utiliser le skill PRD Tech Writer pour en créer un."
- Charte graphique manquante : "Pour les specs visuelles détaillées, j'ai besoin de ta charte graphique. Partage-la ou utilise le skill Charte Graphique pour en créer une."

**Optionnel mais recommandé :**
- **Des maquettes** — Si des prompts maquettes ont été générés (via le skill `maquette`), les utiliser comme source de vérité pour le design pixel-perfect des écrans. Cela garantit une cohérence totale entre maquettes, specs et stories.

## Fichiers de référence

Avant de rédiger tout contenu, lire **TOUS** les fichiers de référence situés dans le dossier `references/` de ce skill. Ces fichiers sont des exemples réels de specs et user stories produits pour le projet AI B2B Prospector — ils définissent le niveau de qualité, la structure, le style rédactionnel et le degré de détail attendu :

| Fichier | Contenu | Quand le lire |
|---------|---------|---------------|
| `references/01_SPEC-Sprint01-Authentification.md` | SPEC de référence pour un sprint Authentification (inscription, connexion, mot de passe oublié, réinitialisation, middleware, vérification email). Exemple complet avec comportements détaillés par écran, composants, schémas Zod, server actions, sécurité, animations, responsive, critères d'acceptation. | **Toujours** — c'est le modèle de qualité principal pour les SPECs |
| `references/02_USER-STORIES-Sprint01-Authentification.md` | User Stories narratives pour le même sprint Auth. Exemple complet avec préambule persona, 3 epics, 14 user stories détaillées avec scénarios immersifs et critères d'acceptation. | **Toujours** — c'est le modèle de qualité principal pour les User Stories |
| `references/03_SPEC-Sprint02-Onboarding.md` | SPEC pour un sprint Onboarding (wizard 3 étapes, Deep Research IA, ajout dynamique d'items, grille de sélection, écran de transition). Exemple d'intégration backend complexe (webhooks, API externe). | Toujours — modèle pour les sprints avec wizard/onboarding et intégrations backend |
| `references/04_USER-STORIES-Sprint02-Onboarding.md` | User Stories pour le sprint Onboarding. Exemple de narration fluide couvrant un parcours multi-étapes avec enrichissement IA. | Toujours — modèle complémentaire pour les parcours multi-étapes |
| `references/05_SPEC-Landing-Page.md` | SPEC pour une landing page marketing (8 sections, long scroll, formulaire liste d'attente, animations scroll). Exemple de spec pour page publique sans auth. | Quand le sprint concerne une page marketing/publique |
| `references/06_USER-STORIES-Landing-Page.md` | User Stories pour la landing page. Exemple de narration axée conversion/marketing. | Quand le sprint concerne une page marketing/publique |
| `references/07_SPEC-Sprint-Transversal-Ecrans-Systeme.md` | SPEC pour des écrans transversaux (404, splash screen, skeletons loading). Exemple de spec pour composants réutilisables et états système. | Quand le sprint concerne des composants système/transversaux |
| `references/08_USER-STORIES-Sprint-Transversal-Ecrans-Systeme.md` | User Stories pour les écrans système. Exemple de narration sur les "moments entre les écrans". | Quand le sprint concerne des composants système/transversaux |

La lecture de ces fichiers est **obligatoire** avant toute rédaction. C'est ce qui garantit que chaque paire SPEC + User Stories atteint le niveau de qualité IA5D.

## Les deux documents — Structure de référence

### Document 1 : SPEC (Spécification technique)

La SPEC est le document de référence technique destiné au développeur. Elle doit contenir **tout** ce dont un développeur a besoin pour implémenter sans poser de questions. Structure type :

```
# SPEC — {Sprint/Module} : {Nom}

**Projet / Version / Priorité / Responsable spec / Responsable implémentation / Date**

## 1. Objectif
   → 1 paragraphe clair expliquant ce que ce sprint implémente

## 2. User Stories (résumé)
   → Tableau synthétique | # | En tant que... | Je veux... | Afin de... |
   → Référence vers le document compagnon USER-STORIES

## 3. Écrans concernés
   → Tableau | # | Écran | Route | Auth | Design |
   → Référence aux maquettes si elles existent
   → Persona principal

## 4. Livrables techniques
   → Tableau | # | Livrable | Fichier(s) | Description |
   → Chaque fichier à créer/modifier est listé explicitement

## 5. Comportements attendus
   → Section la plus importante et la plus longue
   → Un sous-chapitre par écran/composant : §5.1, §5.2, §5.3...
   → Pour chaque écran :
     - Layout (structure visuelle, dimensions, couleurs hex)
     - Champs du formulaire (tableau : champ, type, obligatoire, validation, icône)
     - Éléments UI (liste exhaustive avec specs pixel-perfect)
     - Comportements (tableau : événement → comportement attendu)
     - Validations temps réel (quand et comment)
     - États (default, hover, focus, loading, success, error)

## 6. Composants réutilisables
   → Tableau | # | Composant | Fichier | Description |

## 7. Middleware / Redirections (si applicable)
   → Matrice de redirections
   → Routes protégées / publiques

## 8. Templates email (si applicable)
   → Sujet, From, contenu complet, bouton CTA

## 9. Schémas Zod de validation
   → Code TypeScript complet des schemas

## 10. Server Actions
   → Signatures + pseudocode étape par étape

## 11. Sécurité
   → Tableau | Aspect | Mesure | Implémentation |

## 12. Animations et transitions
   → Tableau | Élément | Animation (type, durée, easing) |

## 13. Responsive
   → Tableau | Breakpoint | Comportement |

## 14. Stack imposée
   → Tableau | Technologie | Usage |

## 15. Arborescence fichiers
   → Tree complet des fichiers à créer

## 16. Variables d'environnement requises (si applicable)
   → Liste avec commentaires

## 17. Critères d'acceptation
   → Checkboxes [ ] par sous-section fonctionnelle
   → Section "Qualité technique" avec critères transversaux

## 18. Hors scope
   → Tableau | Élément | Raison | Prévu en |

## 19. Dépendances à installer (si applicable)
   → Commandes pnpm add

## 20. Références
   → PRD (sections spécifiques), Maquettes, Charte graphique, User Stories
```

**Important :** Cette structure est un modèle, pas un template rigide. Adapter les sections selon le type de sprint :
- Sprint auth → sections middleware, email templates, sécurité renforcée
- Sprint landing page → sections SEO, animations scroll, server actions simplifiées
- Sprint écrans système → sections primitives composants, intégration Next.js conventions
- Sprint dashboard → sections filtres, pagination, états vides, données mock

### Document 2 : USER-STORIES (Cahier de User Stories)

Les User Stories racontent l'expérience utilisateur du point de vue du persona principal. Elles sont **narratives, immersives et concrètes**. Structure type :

```
# USER STORIES — {Sprint/Module} : {Nom}

**Projet / Date**

## PRÉAMBULE — {TITRE NARRATIF}
   → Présentation du persona principal (nom, métier, contexte, motivations)
   → Situation dans laquelle il va utiliser cette fonctionnalité
   → Ton narratif, immersif, concret (pas corporate)

## EPIC 1 — {TITRE THÉMATIQUE}
   → 1-2 phrases de contexte narratif pour l'epic

### US-{CODE}{NN} : {Titre action}

**En tant que** {persona}, {contexte émotionnel ou situationnel}

**Je veux** {action concrète}

**Afin de** {bénéfice concret}.

**Scénario :**
   → Récit narratif à la 3e personne, temps présent
   → Décrit seconde par seconde ce que le persona voit et fait
   → Mentionne les éléments UI spécifiques (couleurs, icônes, textes exacts)
   → Inclut les temps de réponse ("2 secondes plus tard...")
   → Inclut les pensées du persona ("Il pense : ...")
   → Inclut les détails d'interaction (clic, hover, transition)

**Critères d'acceptation :**
   → Liste à puces exhaustive
   → Chaque critère est testable (oui/non)
   → Inclut les cas limites et les comportements de sécurité
```

**Principes narratifs des User Stories :**
- Le persona a un nom, un métier, une entreprise — il est réel
- Chaque scénario est une mini-histoire immersive (pas un tableau froid)
- On décrit ce que le persona VOIT, FAIT, RESSENT et PENSE
- Les temps de réponse sont mentionnés (réalistes)
- Les textes exacts affichés dans l'UI sont entre guillemets
- Les critères d'acceptation sont la traduction technique du scénario
- Les epics regroupent les stories par thématique (L'arrivée, Le retour, La sécurité, etc.)
- Le préambule pose le décor narratif — c'est un court chapitre littéraire

## Processus

### Étape 1 — Vérifier les prérequis

Vérifier que le PRD et la charte graphique sont bien en contexte. Si l'un manque, demander à l'utilisateur de le fournir.

### Étape 2 — Lire tous les fichiers de référence

Lire les 8 fichiers de référence avant toute rédaction. Identifier celui/ceux qui ressemblent le plus au sprint à rédiger pour calibrer le niveau de détail.

### Étape 3 — Identifier le périmètre

Demander à l'utilisateur via AskUserQuestion :

**Question :** "Quel sprint, module ou feature veux-tu spécifier ?"
- Si l'utilisateur donne un nom de sprint → identifier les fonctionnalités correspondantes dans le PRD
- Si l'utilisateur décrit une feature → la situer dans le PRD et identifier les écrans concernés
- Si l'utilisateur dit "tout" → proposer un découpage en sprints logiques et demander par lequel commencer

Puis confirmer le périmètre en présentant :
1. Les fonctionnalités couvertes (extraites du PRD)
2. Les écrans concernés
3. Le persona principal
4. Les dépendances avec d'autres sprints
5. Le nombre estimé de user stories

Demander validation avant de rédiger.

### Étape 4 — Extraire les éléments du PRD et de la charte

À partir du PRD, extraire pour le sprint ciblé :
- Les sections fonctionnelles pertinentes
- Le modèle de données concerné
- Les endpoints API impliqués
- Les règles métier applicables
- Les parcours utilisateur
- La stack technique imposée
- Les contraintes de sécurité

À partir de la charte graphique, extraire :
- La palette de couleurs (hex exacts)
- La typographie (police, tailles, poids)
- Les composants UI (boutons, inputs, cards — specs pixel-perfect)
- Les animations et transitions
- Les breakpoints responsive
- L'iconographie

Si des maquettes existent pour ce sprint, les utiliser comme source de vérité visuelle.

### Étape 5 — Rédiger la SPEC

Rédiger la spécification technique complète en suivant la structure de référence. Points critiques :

- **Section 5 (Comportements attendus)** : C'est la section la plus importante. Y consacrer 60% de l'effort. Chaque écran doit être spécifié pixel-perfect avec tous les états, toutes les interactions, toutes les validations.
- **Tableaux partout** : Champs de formulaire, comportements, sécurité, responsive, animations — tout ce qui peut être structuré en tableau l'est.
- **Code quand pertinent** : Schémas Zod complets, signatures de Server Actions avec pseudocode, arborescence fichiers en tree.
- **Critères d'acceptation** : Checkboxes testables, organisées par sous-fonctionnalité.
- **Aucune ambiguïté** : Un développeur ne doit jamais avoir à deviner. Si un texte est affiché, il est écrit mot pour mot. Si une couleur est utilisée, le hex est donné. Si une animation joue, la durée et l'easing sont précisés.

### Étape 6 — Rédiger les User Stories

Rédiger le cahier de user stories en suivant la structure de référence. Points critiques :

- **Préambule narratif** : Poser le décor — qui est le persona, dans quelle situation il se trouve, pourquoi il utilise cette fonctionnalité maintenant. C'est de la narration, pas de la documentation.
- **Epics thématiques** : Regrouper les stories par thème d'expérience, pas par composant technique. Ex : "L'arrivée" (inscription), "Le retour" (connexion), "La sécurité" (reset password) — pas "Formulaires", "API", "Middleware".
- **Scénarios immersifs** : Chaque scénario raconte une micro-histoire. Le persona clique, voit, attend, pense, réagit. On mentionne l'heure, le contexte (café en main, dans un coworking), les éléments UI par leur nom.
- **Critères d'acceptation techniques** : La traduction froide et testable du scénario narratif. Chaque critère est un oui/non.
- **Codification des stories** : Utiliser un préfixe cohérent par sprint. Ex : US-A (Auth), US-O (Onboarding), US-L (Landing), US-S (Système). 2 lettres max.

### Étape 7 — Valider les références croisées

Vérifier que :
1. La SPEC référence le document USER-STORIES dans sa section 2
2. Les USER-STORIES référencent la SPEC dans leur en-tête ou préambule
3. Le tableau résumé des User Stories dans la SPEC correspond exactement aux stories rédigées
4. Les critères d'acceptation de la SPEC couvrent tous les scénarios des User Stories
5. Les écrans mentionnés dans les User Stories correspondent aux écrans spécifiés dans la SPEC

### Étape 8 — Livrer les deux documents

1. Sauvegarder la SPEC en fichier Markdown : `SPEC-{Sprint/Module}-{Nom}.md`
2. Sauvegarder les User Stories en fichier Markdown : `USER-STORIES-{Sprint/Module}-{Nom}.md`
3. Livrer les deux fichiers ensemble
4. Rappeler à l'utilisateur que ces documents sont prêts pour l'implémentation (Claude Code ou équipe dev)

## Règles

### Couple indissociable SPEC + User Stories

- Ne JAMAIS produire une SPEC sans ses User Stories. Ne JAMAIS produire des User Stories sans leur SPEC. Les deux documents sont toujours livrés ensemble, en même temps.
- Si l'utilisateur demande uniquement "les specs" → produire aussi les User Stories. Si l'utilisateur demande uniquement "les user stories" → produire aussi la SPEC. Informer l'utilisateur : "Chez IA5D, les specs et les user stories vont toujours ensemble — je produis les deux."
- Chaque SPEC mentionne son document compagnon USER-STORIES. Chaque USER-STORIES mentionne sa SPEC compagnon.

### Qualité des SPECs

- Ne jamais rédiger une spec vague ou ambiguë. Si un texte est affiché dans l'UI, il est écrit mot pour mot. Si une couleur est utilisée, le hex est donné. Si un espacement est défini, la valeur en px est donnée.
- Ne jamais omettre les sections Sécurité, Critères d'acceptation et Hors scope — elles cadrent le travail du développeur.
- Ne jamais produire de schéma Zod incomplet — toutes les validations doivent être couvertes avec les messages d'erreur en français.
- Ne jamais oublier les états : default, hover, focus, active, loading, disabled, error, success. Un écran n'est complet que quand tous ses états sont spécifiés.
- Le responsive est obligatoire : Desktop (>=1280px), Tablette (768-1279px), Mobile (<768px).
- Les animations sont obligatoires : chaque transition doit avoir son type, sa durée (ms) et son easing.

### Qualité des User Stories

- Ne jamais écrire des user stories froides et corporates. Le persona a un nom, un contexte, des émotions. Les scénarios sont des mini-histoires immersives.
- Ne jamais omettre les pensées du persona dans les scénarios. Ex : "Il pense : 'Même moi je peux faire ça.'" — ça révèle si l'UX atteint son objectif.
- Ne jamais produire des critères d'acceptation vagues. Chaque critère est testable en oui/non par un QA.
- Les textes UI exacts (boutons, messages d'erreur, toasts, placeholders) doivent apparaître dans les scénarios entre guillemets.
- Les temps de réponse attendus doivent être mentionnés dans les scénarios (réalistes).

### Cohérence avec le PRD

- Toute décision technique dans la SPEC doit être traçable vers le PRD. Ne jamais inventer une technologie, un pattern ou un endpoint qui n'est pas dans le PRD sans le signaler explicitement.
- Le persona principal des User Stories doit être celui du PRD. Si le PRD définit plusieurs personas, utiliser le persona principal et mentionner les autres quand pertinent.
- La stack technique imposée dans la SPEC doit correspondre exactement à celle du PRD.
- Les routes et l'arborescence fichiers doivent être cohérentes avec la structure décrite dans le PRD.

### Cohérence avec la charte graphique

- Toutes les couleurs mentionnées dans la SPEC doivent être en hex et provenir de la charte graphique. Ne jamais inventer une couleur.
- La typographie (police, tailles, poids) doit correspondre exactement à la hiérarchie définie dans la charte.
- Les composants UI (boutons, inputs, cards) doivent respecter les specs de la charte (bg, border, radius, height, hover states).
- L'iconographie doit utiliser la bibliothèque définie dans la charte (Lucide Icons par défaut).

### Découpage en sprints

- Proposer un découpage logique si l'utilisateur demande "tout". Un sprint = un module fonctionnel cohérent (Auth, Onboarding, Dashboard, Landing, Settings, etc.).
- Chaque sprint a ses propres dépendances et son propre hors scope — les documenter explicitement.
- Numéroter les sprints : Sprint 01, Sprint 02, etc. Les sprints transversaux (écrans système, composants partagés) sont nommés "Sprint Transversal".

### Interaction avec l'utilisateur

- Toujours confirmer le périmètre avant de rédiger. Ne jamais commencer à écrire sans validation du scope.
- Si le PRD est ambigu sur un point, demander une clarification plutôt que de deviner.
- Livrer les deux documents ensemble avec un résumé de ce qui a été couvert.

### Mises à jour progressives

Chaque fois qu'un utilisateur précise explicitement de ne plus faire quelque chose, ou qu'une nouvelle convention de rédaction est validée par IA5D, mettre à jour la section Règles de ce fichier SKILL.md en conséquence. Les règles évoluent avec les projets.
