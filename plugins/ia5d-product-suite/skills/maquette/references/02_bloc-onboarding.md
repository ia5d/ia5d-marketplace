# PROMPT — BLOC 2 : ONBOARDING (3 étapes)
## Application : AI B2B Prospector

---

## CONTEXTE

Tu dois créer le flux d'onboarding en **3 étapes** pour l'application **AI B2B Prospector**. C'est le moment critique où l'utilisateur configure son profil pour que l'agent IA sache quoi surveiller. L'UX doit être rapide, fluide et donner le sentiment que l'IA va faire le gros du travail. L'utilisateur doit sentir qu'il configure un radar intelligent, pas qu'il remplit un formulaire administratif.

L'application utilise **React + Next.js (App Router) + TypeScript + Tailwind CSS + Shadcn UI + React Hook Form + Zod**.

Le design system est **Dark Premium** — identique au Bloc 1 Auth (même charte graphique).

---

## DESIGN SYSTEM — RAPPEL COMPLET

### Police
- **Font Family :** `Space Grotesk` (Google Fonts), fallback `Inter`

### Palette de couleurs

**Fond & Surfaces :**
| Token | Hex | Usage |
|-------|-----|-------|
| black | `#0A0A0B` | Fond principal |
| dark | `#18181B` | Cards, conteneurs, wizard container |
| medium | `#27272A` | Surfaces secondaires, inputs bg |
| light-gray | `#3F3F46` | Bordures, séparateurs |

**Primary — CTAs & Actions :**
| Token | Hex | Usage |
|-------|-----|-------|
| primary | `#1E40AF` | Boutons primaires, CTAs |
| primary-light | `#3B82F6` | Liens, focus rings, progress active |

**Accent IA — Violet :**
| Token | Hex | Usage |
|-------|-----|-------|
| violet-600 | `#8B5CF6` | Accents IA, indicateur Deep Research |
| violet-500 | `#A855F7` | Badges, éléments IA actifs |
| violet-400 | `#C084FC` | Hover, glows subtils |

**Accent Tech — Cyan :**
| Token | Hex | Usage |
|-------|-----|-------|
| cyan-600 | `#06B6D4` | Données, métriques |
| cyan-500 | `#22D3EE` | Accents tech, step indicators |

**Texte & Neutres :**
| Token | Hex | Usage |
|-------|-----|-------|
| white | `#FAFAFA` | Texte principal |
| gray-100 | `#F4F4F5` | Texte secondaire clair |
| gray-300 | `#D4D4D8` | Texte secondaire |
| gray-400 | `#A1A1AA` | Placeholders |
| gray-500 | `#71717A` | Texte désactivé |

**Sémantiques :**
| Token | Hex |
|-------|-----|
| success | `#10B981` |
| warning | `#F59E0B` |
| error | `#EF4444` |

**Couleurs des 9 signaux business :**
| Signal | Hex | Label |
|--------|-----|-------|
| LEVEE_FONDS | `#8B5CF6` | Levées de fonds |
| NOMINATION | `#3B82F6` | Nominations |
| RECRUTEMENT | `#10B981` | Recrutements |
| OUVERTURE | `#F59E0B` | Ouvertures |
| EVENEMENT | `#EC4899` | Événements |
| FUSION_ACQUISITION | `#EF4444` | Fusions-Acquisitions |
| LANCEMENT_PRODUIT | `#06B6D4` | Lancements produits |
| APPEL_OFFRES | `#84CC16` | Appels d'offres |
| RECOMPENSE | `#FBBF24` | Récompenses |

### Composants UI (rappel)
- **Bouton Primary :** bg `#1E40AF`, text white, radius 8px, h 44px, hover opacity 90%
- **Bouton Secondary :** bg transparent, border 1px `#3F3F46`, text white, radius 8px, h 44px
- **Input :** h 44px, bg `#27272A`, border 1px `#3F3F46`, radius 8px, text `#FAFAFA`, placeholder `#A1A1AA`, focus border 2px `#3B82F6`
- **Icônes :** Lucide Icons, outline, stroke 1.5px

### Espacements (base 4px)
| Token | Valeur |
|-------|--------|
| space-2 | 8px |
| space-3 | 12px |
| space-4 | 16px |
| space-6 | 24px |
| space-8 | 32px |
| space-12 | 48px |

---

## LAYOUT GLOBAL DE L'ONBOARDING

**Structure de page :**
- Fond `#0A0A0B` pleine hauteur (100vh, overflow-y auto)
- Container centré, max-width **640px**, padding horizontal 24px
- Logo "AI B2B Prospector" en haut à gauche (position fixed ou sticky top), même composant `Logo` que le Bloc 1 Auth
- **Progress indicator** en haut sous le logo

**Progress Indicator (Stepper) :**
- Barre horizontale avec 3 étapes numérotées
- Layout : `[ 1 ]——[ 2 ]——[ 3 ]`
- Chaque étape : cercle 32px avec numéro centré + label en dessous
- **État completed :** cercle bg `#1E40AF`, icône Check blanche, ligne connector bg `#1E40AF`
- **État active :** cercle border 2px `#3B82F6`, numéro `#3B82F6`, pulse subtil (animation), ligne connector gradient `#1E40AF` → `#3F3F46`
- **État pending :** cercle border 1px `#3F3F46`, numéro `#71717A`, ligne connector bg `#3F3F46`
- Labels sous les cercles :
  - Étape 1 : "Votre entreprise"
  - Étape 2 : "Vos cibles"
  - Étape 3 : "Vos signaux"
- Espacement : `space-12` (48px) entre le stepper et le contenu

**Navigation bas de page :**
- Fixée en bas du container (sticky bottom), fond `#0A0A0B` avec border-top 1px `#27272A`, padding 16px 0
- Boutons alignés :
  - **Gauche :** "Retour" (bouton secondary, icône ArrowLeft, visible à partir de l'étape 2)
  - **Droite :** "Suivant" ou "Terminer" (bouton primary, icône ArrowRight ou Check)
- Étape 1 : pas de bouton Retour, juste "Suivant"
- Étape 3 : bouton droite = "Terminer la configuration" (icône Check)

---

## ÉTAPE 1 — VOTRE ENTREPRISE (`/onboarding?step=1`)

### Objectif
Récupérer le minimum vital (nom + site web) pour lancer le Deep Research IA en arrière-plan. L'utilisateur doit comprendre que l'IA va enrichir son profil automatiquement.

### Contenu

**Header de section :**
- Icône : cercle 48px bg `#27272A` avec icône Building2 en `#A855F7` (violet) 24px
- Titre : "Parlons de votre entreprise" (H2, 28px, Semibold, white)
- Sous-titre : "Notre agent IA analysera le web pour construire votre profil business automatiquement." (Body 16px, gray-300)
- Espacement `space-8` après le sous-titre

**Formulaire :**

**Champ 1 — Nom de l'entreprise** ★ OBLIGATOIRE
- Label : "Nom de votre entreprise"
- Placeholder : "Ex: Marka Agency"
- Icône gauche : Building2
- Validation : min 2 caractères

**Champ 2 — Site internet** ☆ OPTIONNEL
- Label : "Site internet"
- Helper text sous le label : "Optionnel — aide l'IA à mieux comprendre votre activité" (caption 12px, gray-500)
- Placeholder : "https://www.votresite.ma"
- Icône gauche : Globe
- Validation : format URL valide si renseigné (doit commencer par http:// ou https://)

**Encart informatif Deep Research :**
- Espacement `space-8` après les champs
- Card compacte : bg `#27272A` avec bordure gauche 3px gradient violet→cyan (`#8B5CF6` → `#22D3EE`)
- Padding 16px
- Icône Sparkles en `#A855F7` (16px) inline avec le texte
- Texte : "**Deep Research IA** — Dès que vous passez à l'étape suivante, notre agent explore le web pour identifier votre secteur, vos concurrents, vos clients types et votre positionnement. Résultats disponibles dans vos Paramètres." (Body 14px, gray-300, bold sur "Deep Research IA" en white)

### Comportement au clic "Suivant"
1. Valider le formulaire (Zod)
2. Si valide : sauvegarder en BDD + déclencher le Deep Research en arrière-plan
3. Afficher un toast de confirmation discret : "Deep Research lancé..." avec icône Sparkles animée
4. Transition vers l'étape 2

---

## ÉTAPE 2 — VOS CIBLES (`/onboarding?step=2`)

### Objectif
L'utilisateur ajoute les entreprises qu'il veut surveiller. Interface dynamique d'ajout avec feedback visuel immédiat. Pas de limite sur le nombre d'entreprises.

### Contenu

**Header de section :**
- Icône : cercle 48px bg `#27272A` avec icône Target en `#22D3EE` (cyan) 24px
- Titre : "Quelles entreprises surveiller ?" (H2, 28px, Semibold, white)
- Sous-titre : "Ajoutez les entreprises dont vous voulez suivre l'activité. Notre agent visitera leurs sites et détectera les signaux business." (Body 16px, gray-300)
- Espacement `space-8`

**Formulaire d'ajout inline :**
- Layout : une rangée horizontale avec 3 éléments
  - Input "Nom de l'entreprise" (flex 1, placeholder "Ex: Royal Mansour", icône Building2)
  - Input "Site internet" (flex 1, placeholder "https://...", icône Globe)
  - Bouton "Ajouter" (bouton primary compact, icône Plus, hauteur 44px)
- Sur mobile : les 3 éléments passent en stack vertical
- Le site internet est optionnel (on peut ajouter une entreprise sans site)
- Validation : le nom est requis (min 2 caractères)
- Au clic "Ajouter" ou appui Entrée : l'entreprise s'ajoute à la liste, les champs se vident, le focus revient sur le champ nom

**Liste des entreprises ajoutées :**
- Espacement `space-6` entre le formulaire d'ajout et la liste
- Chaque entreprise = une row card :
  - Background `#18181B`, border 1px `#27272A`, radius 12px, padding 12px 16px
  - Layout horizontal :
    - **Gauche :** Cercle avatar 36px bg `#27272A` avec la première lettre du nom (text `#FAFAFA`, font 14px semibold)
    - **Centre :** Nom en bold white (16px) + site en gray-400 (14px) en dessous (ou "Pas de site web" en gray-500 italic si absent)
    - **Droite :** Bouton icône Trash2 en `#71717A`, hover `#EF4444`, 20px
  - Animation d'entrée : slide-in depuis la droite (translateX 20px → 0, 200ms ease-out)
  - Animation de suppression : fade-out + slide-out vers la gauche (200ms)
- Si liste vide : état vide centré
  - Icône Target en `#3F3F46` (48px)
  - Texte : "Aucune entreprise ajoutée" (Body, gray-500)
  - Sous-texte : "Commencez par ajouter les entreprises que vous souhaitez surveiller." (Caption, gray-500)

**Compteur :**
- En dessous de la liste, aligné à droite
- Texte : "{N} entreprise(s) ajoutée(s)" (caption 12px, gray-400)
- Si N ≥ 3 : afficher un check vert à côté du compteur

**Exemples suggérés (optionnel — aide au démarrage) :**
- Si la liste est vide, afficher sous le formulaire d'ajout :
- Texte : "Suggestions pour le marché marocain :" (caption 12px, gray-500)
- 3-4 chips cliquables : "Inwi", "CDG", "OCP", "BMCE Bank"
- Style chip : bg `#27272A`, border 1px `#3F3F46`, radius pill, padding 4px 12px, text gray-300, hover border `#3B82F6`
- Au clic sur un chip : le nom se pré-remplit dans le champ nom

### Validation pour passer à l'étape 3
- Minimum **1 entreprise** requise
- Si 0 entreprise et clic "Suivant" : message d'erreur inline "Ajoutez au moins une entreprise cible" (rouge, shake animation sur le formulaire d'ajout)

---

## ÉTAPE 3 — VOS SIGNAUX (`/onboarding?step=3`)

### Objectif
L'utilisateur sélectionne les types de signaux business qui l'intéressent. Interface visuelle avec des cards sélectionnables. Au moins 1 signal requis.

### Contenu

**Header de section :**
- Icône : cercle 48px bg `#27272A` avec icône Flame en `#EC4899` (rose) 24px
- Titre : "Quels signaux vous intéressent ?" (H2, 28px, Semibold, white)
- Sous-titre : "Sélectionnez les événements business que notre agent doit détecter chez vos cibles et sur le web." (Body 16px, gray-300)
- Espacement `space-8`

**Grille de signaux (9 cards) :**
- Layout : grille 3 colonnes sur desktop, 2 colonnes sur tablette, 1 colonne sur mobile
- Gap : `space-4` (16px)

**Chaque card signal :**
- Dimensions : auto height, min-height ~120px
- Background : `#18181B`
- Border : 1px `#27272A`
- Border-radius : 12px
- Padding : 16px
- Cursor : pointer
- Transition : border-color 150ms, transform 100ms

**Contenu de chaque card :**
- **Ligne 1 :** Icône du signal (20px) dans sa couleur + Badge pill avec le nom du signal (bg de la couleur du signal à 15% opacité, texte de la couleur du signal, radius pill, padding 4px 10px, caption 12px)
- **Ligne 2 :** Description courte (Body 14px, gray-300)
- **Ligne 3 :** Exemple concret (Caption 12px, gray-500, italic)

**Les 9 cards :**

| Signal | Couleur | Icône Lucide | Description | Exemple |
|--------|---------|-------------|-------------|---------|
| Levées de fonds | `#8B5CF6` | TrendingUp | Capitaux levés, financements | "Chari Maroc lève 15M MAD" |
| Nominations | `#3B82F6` | UserPlus | Nouveaux dirigeants | "Nouveau CTO chez Inwi" |
| Recrutements | `#10B981` | Briefcase | Embauches massives | "12 postes ouverts • CDG" |
| Ouvertures | `#F59E0B` | MapPin | Nouveaux locaux, expansion | "Hôtel 5★ ouvre à Marrakech" |
| Événements | `#EC4899` | Calendar | Séminaires, inaugurations | "Gala annuel OCP 2026" |
| Fusions-Acquisitions | `#EF4444` | GitMerge | Rachats, partenariats | "AtlantaSanad rachète X" |
| Lancements produits | `#06B6D4` | Rocket | Nouveaux produits/services | "Inwi lance la 5G Business" |
| Appels d'offres | `#84CC16` | FileText | Marchés publics | "AO Ministère de l'Industrie" |
| Récompenses | `#FBBF24` | Trophy | Prix, classements | "Top 10 ESN au Maroc" |

**États des cards :**

- **Non sélectionnée (default) :**
  - bg `#18181B`, border 1px `#27272A`
  - Icône et badge en couleur du signal
  - Pas de glow

- **Hover :**
  - border 1px couleur du signal (à 50% opacité)
  - Légère élévation : translateY -2px
  - Transition 150ms

- **Sélectionnée :**
  - border 2px couleur du signal
  - bg : couleur du signal à 5% opacité (ex: `rgba(139, 92, 246, 0.05)` pour violet)
  - Check icon (CheckCircle2) en haut à droite de la card (16px, couleur du signal)
  - Glow subtil : box-shadow `0 0 20px {couleur du signal à 10% opacité}`
  - Animation d'apparition du check : scale 0→1 (200ms, spring)

- **Désélection :** re-clic sur une card sélectionnée = retour à l'état default (animation check scale 1→0)

**Compteur de sélection :**
- Sous la grille, aligné à droite
- Texte : "{N} signal(aux) sélectionné(s)" (caption 12px, gray-400)
- Si N = 0 : texte en `#EF4444` "Sélectionnez au moins 1 signal"
- Si N ≥ 1 : check vert à côté

**Raccourci "Tout sélectionner" :**
- Bouton texte discret en haut à droite de la grille : "Tout sélectionner" / "Tout désélectionner" (caption 12px, `#3B82F6`, hover underline)

### Validation pour clic "Terminer la configuration"
- Minimum **1 signal** sélectionné
- Si 0 : shake animation sur la grille + message rouge

### Comportement au clic "Terminer la configuration"
1. Valider la sélection (Zod)
2. Sauvegarder les signaux en BDD
3. Marquer l'onboarding comme terminé
4. **Écran de transition / succès** (voir ci-dessous)
5. Redirection vers `/dashboard` après 3 secondes (ou clic sur bouton)

---

## ÉCRAN DE TRANSITION — ONBOARDING TERMINÉ

**Layout :** Plein écran, fond `#0A0A0B`, contenu centré verticalement et horizontalement

**Contenu (animation séquentielle) :**

1. **Icône succès** (apparaît en premier, scale 0→1, 400ms spring) :
   - Cercle 80px, bg gradient radial `#1E40AF` → `#8B5CF6`
   - Icône Check en white, 32px, stroke 2px

2. **Titre** (fade-in 300ms après l'icône) :
   - "Votre radar est activé." (H1, 36px, Bold, white)

3. **Sous-titre** (fade-in 300ms après le titre) :
   - "Notre agent IA commence sa première veille maintenant." (Body, gray-300)

4. **3 mini-infos** (fade-in staggered, 200ms entre chaque, 500ms après le sous-titre) :
   - Layout : 3 colonnes centrées, gap 32px
   - Chaque info :
     - Icône 20px en couleur accent
     - Nombre en bold white (H3, 22px)
     - Label en gray-400 (caption 12px)
   - Info 1 : icône Target cyan → "{N}" → "entreprises surveillées"
   - Info 2 : icône Flame rose → "{N}" → "signaux activés"
   - Info 3 : icône Sparkles violet → "En cours" → "Deep Research"

5. **Bouton** (fade-in 600ms après les infos) :
   - Primary : "Accéder au dashboard" (icône ArrowRight)

6. **Note** (caption 12px, gray-500, centré) :
   - "Les premières opportunités apparaîtront d'ici quelques heures."

**Animation de fond :** Très subtils cercles concentriques qui pulsent lentement (opacité 3-5%) autour du cercle succès central — effet "radar" cohérent avec le message "radar activé"

---

## COMPOSANTS RÉUTILISABLES À CRÉER

1. **`OnboardingLayout`** — Layout global (logo, stepper, contenu scrollable, nav bottom sticky)
2. **`StepIndicator`** — Le stepper 3 étapes (completed / active / pending)
3. **`OnboardingNav`** — Barre de navigation bas (Retour / Suivant ou Terminer)
4. **`SectionHeader`** — Icône cercle + titre + sous-titre (réutilisé sur chaque étape)
5. **`CompanyInput`** — La row d'ajout inline (nom + site + bouton ajouter)
6. **`CompanyCard`** — Card d'une entreprise ajoutée (avatar lettre + nom + site + delete)
7. **`SignalCard`** — Card d'un signal business (sélectionnable, avec tous les états)
8. **`DeepResearchBanner`** — L'encart informatif Deep Research (étape 1)
9. **`OnboardingSuccess`** — L'écran de transition post-onboarding

---

## ARBORESCENCE FICHIERS

```
app/(app)/onboarding/
├── page.tsx                      ← Router principal (gère step=1,2,3 via query param)
├── layout.tsx                    ← OnboardingLayout (logo + stepper + nav)
├── steps/
│   ├── step-company.tsx          ← Étape 1 : Votre entreprise
│   ├── step-targets.tsx          ← Étape 2 : Vos cibles
│   └── step-signals.tsx          ← Étape 3 : Vos signaux
└── success/
    └── page.tsx                  ← Écran de transition post-onboarding

components/onboarding/
├── onboarding-layout.tsx
├── step-indicator.tsx
├── onboarding-nav.tsx
├── section-header.tsx
├── company-input.tsx
├── company-card.tsx
├── signal-card.tsx
├── deep-research-banner.tsx
└── onboarding-success.tsx
```

---

## ANIMATIONS & TRANSITIONS

**Transitions entre étapes :**
- Slide-in du contenu : l'étape suivante entre par la droite (translateX 30px → 0, opacity 0→1, 300ms ease-out)
- L'étape précédente sort par la gauche (translateX 0 → -30px, opacity 1→0, 200ms)
- Retour : sens inversé (entre par la gauche, sort par la droite)

**Stepper :**
- Transition de la ligne connector : width animée de 0 à 100% (300ms ease-in-out) quand une étape est complétée
- Cercle active : pulse animation (scale 1→1.05→1, 2s infinite, ease-in-out)

**Étape 2 — Entreprises :**
- Ajout : slide-in depuis la droite + fade-in (200ms)
- Suppression : fade-out + slide-out vers la gauche (200ms) + collapse de la hauteur (150ms)

**Étape 3 — Signaux :**
- Sélection : scale léger 1→0.97→1 (100ms) + apparition check (200ms spring)
- Hover : translateY -2px (150ms)

**Écran succès :**
- Séquence staggered : icône (0ms) → titre (400ms) → sous-titre (700ms) → infos (1200ms, staggered 200ms) → bouton (2000ms)

---

## RESPONSIVE

- **Desktop (≥1280px) :** Container 640px centré. Grille signaux 3 colonnes. Formulaire ajout cibles en ligne.
- **Tablette (768px-1279px) :** Container 560px. Grille signaux 2 colonnes. Formulaire ajout cibles en ligne.
- **Mobile (<768px) :** Container pleine largeur padding 16px. Grille signaux 1 colonne. Formulaire ajout cibles en stack vertical (3 lignes). Stepper : labels masqués, juste les cercles numérotés.

---

## GESTION D'ÉTAT

```typescript
// État global de l'onboarding (Zustand ou state local)
interface OnboardingState {
  currentStep: 1 | 2 | 3;

  // Étape 1
  companyName: string;
  website: string;
  deepResearchTriggered: boolean;

  // Étape 2
  targetCompanies: Array<{
    id: string;       // cuid généré côté client
    name: string;
    website?: string;
  }>;

  // Étape 3
  selectedSignals: SignalType[];
}

type SignalType =
  | 'LEVEE_FONDS'
  | 'NOMINATION'
  | 'RECRUTEMENT'
  | 'OUVERTURE'
  | 'EVENEMENT'
  | 'FUSION_ACQUISITION'
  | 'LANCEMENT_PRODUIT'
  | 'APPEL_OFFRES'
  | 'RECOMPENSE';
```

---

## SCHEMAS ZOD

```typescript
// Étape 1
const step1Schema = z.object({
  companyName: z.string().min(2, "Le nom doit contenir au moins 2 caractères"),
  website: z.string().url("Format d'URL invalide").optional().or(z.literal("")),
});

// Étape 2 — validation de la liste
const targetCompanySchema = z.object({
  name: z.string().min(2, "Le nom doit contenir au moins 2 caractères"),
  website: z.string().url("Format d'URL invalide").optional().or(z.literal("")),
});

const step2Schema = z.object({
  targetCompanies: z.array(targetCompanySchema).min(1, "Ajoutez au moins une entreprise cible"),
});

// Étape 3
const step3Schema = z.object({
  selectedSignals: z.array(z.nativeEnum(SignalType)).min(1, "Sélectionnez au moins 1 signal"),
});
```

---

## NOTES IMPORTANTES

- **TypeScript strict** : Pas de `any`, tous les types définis
- **Shadcn UI** : Utiliser Button, Input, Label comme base, customiser avec les tokens Dark Premium
- **Accessibilité** : Focus trap dans chaque étape, aria-current="step" sur le stepper, rôle de grille pour les signaux, annonces screen reader sur ajout/suppression d'entreprise
- **Persistence** : Si l'utilisateur refresh, l'état de l'onboarding doit persister (query param `?step=N` + données sauvegardées en BDD à chaque étape)
- **Deep Research** : Le déclenchement est simulé côté UI (toast + indicateur). Le vrai appel API sera connecté après.
- **Pas de logique backend** : UI uniquement avec validation côté client. Les Server Actions seront connectées après.
- **Performance** : Les 9 signal cards doivent être rendues en une seule frame (pas de lazy loading nécessaire). Les animations doivent utiliser `transform` et `opacity` uniquement (GPU accelerated).
