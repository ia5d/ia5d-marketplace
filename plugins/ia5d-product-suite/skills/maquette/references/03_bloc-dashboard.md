# PROMPT — BLOC 3 : DASHBOARD PRINCIPAL
## Application : AI B2B Prospector

---

## CONTEXTE

Tu dois créer le **dashboard principal** de l'application AI B2B Prospector — l'écran central où l'utilisateur consulte ses opportunités détectées par l'agent IA. C'est l'écran le plus important de l'app, celui où l'utilisateur passe 80% de son temps.

Stack : **React + Next.js (App Router) + TypeScript + Tailwind CSS + Shadcn UI**. Design system **Dark Premium**.

---

## DESIGN SYSTEM — RAPPEL

### Couleurs

**Fond & Surfaces :**
- black `#0A0A0B` — fond page
- dark `#18181B` — sidebar, cards
- medium `#27272A` — inputs, surfaces secondaires
- light-gray `#3F3F46` — bordures

**Primary :** `#1E40AF` (CTAs) / `#3B82F6` (liens, focus)
**Violet IA :** `#8B5CF6` / `#A855F7` / `#C084FC`
**Cyan Tech :** `#06B6D4` / `#22D3EE` / `#67E8F9`
**Texte :** white `#FAFAFA` / gray-100 `#F4F4F5` / gray-300 `#D4D4D8` / gray-400 `#A1A1AA` / gray-500 `#71717A`
**Sémantiques :** success `#10B981` / warning `#F59E0B` / error `#EF4444`

**Signaux :**
- Levées de fonds `#8B5CF6`
- Nominations `#3B82F6`
- Recrutements `#10B981`
- Ouvertures `#F59E0B`
- Lancements produits `#06B6D4`
- Appels d'offres `#84CC16`
- Fusions-Acquisitions `#EF4444`
- Événements `#EC4899`
- Récompenses `#FBBF24`

### Specs
- Police : Space Grotesk (fallback Inter)
- Icônes : Lucide Icons, outline, stroke 1.5px
- Espacements base 4px
- Bouton Primary : bg `#1E40AF`, h 44px, radius 8px
- Bouton Secondary : bg transparent, border 1px `#3F3F46`, h 44px, radius 8px
- Input : h 44px, bg `#27272A`, border 1px `#3F3F46`, radius 8px

---

## LAYOUT PRINCIPAL

```
┌─────────────────────────────────────────────────────────┐
│                     HEADER (64px)                       │
├──────────┬──────────────────────────────────────────────┤
│          │                                              │
│ SIDEBAR  │              MAIN CONTENT                    │
│  260px   │              (scrollable)                    │
│          │                                              │
│          │                                              │
└──────────┴──────────────────────────────────────────────┘
```

Breakpoints : sm 640px | md 768px | lg 1024px | xl 1280px

---

## SIDEBAR (260px, fixe)

**Fond :** `#0A0A0B` avec border-right 1px `#18181B`
**Padding :** 16px

**Contenu de haut en bas :**

1. **Logo** (padding-bottom 32px)
   - "AI B2B Prospector" — même composant Logo que les blocs Auth/Onboarding
   - Icône Sparkles `#A855F7` à gauche du texte

2. **Navigation principale** (gap 4px entre les items)

   Chaque nav item :
   - Height 40px, padding 8px 12px, radius 8px
   - Icône Lucide 20px à gauche + label 14px medium
   - **Default :** text `#A1A1AA`, bg transparent
   - **Hover :** bg `#18181B`, text `#FAFAFA`
   - **Active :** bg `#1E40AF` à 15% opacité, text `#3B82F6`, bordure gauche 3px `#3B82F6`

   Items :
   - LayoutDashboard — "Dashboard" (badge count nouvelles opps, pill bg `#EF4444`, text white, 12px)
   - Target — "Entreprises cibles"
   - Bell — "Notifications" (badge count non lues)
   - Settings — "Paramètres"

3. **Séparateur** (border-top 1px `#27272A`, margin 16px 0)

4. **Encart Deep Research** (en bas de la sidebar)
   - Card compacte : bg `#18181B`, radius 8px, padding 12px
   - Icône Sparkles `#A855F7` 16px + "Deep Research" bold white 12px
   - Status : "Terminé ✓" (success `#10B981`) ou "En cours..." (violet `#A855F7` + spinner)
   - Texte : "Dernière analyse : il y a 2h" (caption 11px, gray-500)

5. **Profil utilisateur** (tout en bas, sticky)
   - Avatar cercle 32px bg `#27272A` avec initiales
   - Nom (14px, white) + email (12px, gray-500)
   - Icône LogOut à droite (20px, gray-500, hover `#EF4444`)

**Responsive mobile (<768px) :**
- Sidebar masquée, remplacée par un hamburger menu en haut à gauche du header
- Sidebar s'ouvre en overlay (slide-in depuis la gauche, 280px, fond `#0A0A0B`, z-index 50, backdrop blur)

---

## HEADER (64px, fixe)

**Fond :** `#0A0A0B` avec border-bottom 1px `#18181B`
**Padding :** 0 24px

**Contenu (flex row, space-between, align-center) :**

**Gauche :**
- Titre de la page : "Dashboard" (H2, 22px, Semibold, white)

**Droite (flex row, gap 12px) :**
- **Barre de recherche** : Input compact (h 36px, width 280px, bg `#18181B`, border 1px `#27272A`, radius 8px, icône Search 16px à gauche, placeholder "Rechercher une opportunité..." gray-500)
- **Bouton notifications** : Icône Bell 20px, gray-400, hover white, badge rouge si non lues (cercle 8px bg `#EF4444`, position absolute top-right)
- **Avatar** : Cercle 32px bg `#27272A`, initiales white

---

## BANDEROLE VÉRIFICATION EMAIL (conditionnelle)

Si l'email n'est pas vérifié, afficher en haut du main content (au-dessus des stats) :

- Pleine largeur du main content
- Fond `#F59E0B` à 10% opacité, border 1px `#F59E0B` à 30% opacité, radius 8px
- Padding 12px 16px
- Icône AlertTriangle `#F59E0B` 16px + texte "Vérifiez votre adresse email pour sécuriser votre compte." (14px, `#F59E0B`)
- Bouton à droite : "Renvoyer l'email" (text button, 12px, `#F59E0B`, underline hover)
- Bouton fermer (X) à l'extrême droite (16px, gray-500)

---

## MAIN CONTENT

**Padding :** 24px (desktop), 16px (mobile)

### Section 1 — Stats Row

4 cards en ligne (grille 4 colonnes, gap 16px) :

Chaque stat card :
- bg `#18181B`, border 1px `#27272A`, radius 12px, padding 20px
- Ligne 1 : Icône 20px dans un cercle 36px bg `#27272A` + label (14px, gray-400) alignés horizontalement
- Ligne 2 : Nombre (H2, 28px, Bold, white)
- Ligne 3 (optionnel) : Variation "+12% vs semaine dernière" (12px, success `#10B981` si positif, error `#EF4444` si négatif)

Les 4 stats :
- **Nouvelles** : icône Zap `#3B82F6`, count des opps status NEW
- **Sauvegardées** : icône Bookmark `#F59E0B`, count status SAVED
- **Contactées** : icône CheckCircle `#10B981`, count status CONTACTED
- **Score moyen** : icône Target `#A855F7`, moyenne des scores (affichage "72/100")

**Responsive :** 4 col desktop → 2 col tablette → 2 col mobile (2x2 grid)

---

### Section 2 — Filtres & Recherche

Espacement `space-8` (32px) après les stats.

**Barre de filtres** (flex row, gap 12px, wrap) :

- **Filtre Statut** : Dropdown multi-select (Shadcn Popover + Command)
  - Label : "Statut"
  - Options : Nouvelles, Consultées, Sauvegardées, Contactées, Ignorées
  - Style : bg `#18181B`, border 1px `#27272A`, radius 8px, h 36px

- **Filtre Signal** : Dropdown multi-select
  - Label : "Signal"
  - Options : les 9 signaux avec leur badge couleur à gauche de chaque option

- **Filtre Date** : Dropdown single-select
  - Label : "Période"
  - Options : Aujourd'hui, 7 derniers jours, 30 derniers jours, Personnalisé (ouvre un date picker)

- **Filtre Score** : Range slider
  - Label : "Score min."
  - Slider de 0 à 100, avec la valeur affichée (ex: "≥ 60")
  - Track bg `#3F3F46`, filled bg `#3B82F6`, thumb blanc

- **Bouton "Réinitialiser"** (text button, 12px, gray-400, apparaît seulement si un filtre est actif)

**Chips actifs :** Sous la barre de filtres, afficher les filtres actifs comme des chips amovibles :
- Chip : bg `#27272A`, radius pill, padding 4px 10px, text 12px white, icône X à droite (12px, gray-400, hover white)
- Ex : "Signal: Levées de fonds ×", "Score ≥ 60 ×"

---

### Section 3 — Feed d'opportunités

Espacement `space-6` (24px) après les filtres.

**En-tête du feed :**
- Texte : "{N} opportunités" (14px, gray-400) aligné à gauche
- Bouton "Exporter CSV" aligné à droite (secondary, compact h 36px, icône Download 16px)

**Liste de cards** (flex column, gap 12px) :

#### Card Opportunité

Chaque card :
- bg `#18181B`, border 1px `#27272A`, radius 12px, padding 16px 20px
- Hover : border 1px `#3F3F46`, translateY -1px, transition 150ms
- Cursor pointer
- Layout :

```
┌──────────────────────────────────────────────────────────────┐
│  [BADGE SIGNAL]                                    [SCORE]  │
│                                                     85      │
│  Nom de l'entreprise                                        │
│  Titre de l'opportunité qui peut être assez long             │
│                                                              │
│  Source • il y a 2h • Casablanca          [★] [✓] [✗]      │
└──────────────────────────────────────────────────────────────┘
```

- **Badge signal** (top-left) : pill shape, bg couleur du signal à 15% opacité, text couleur du signal, 12px medium, padding 4px 10px, radius pill
  - Ex : "LEVÉE DE FONDS" en violet, "NOMINATION" en bleu

- **Score** (top-right) : Cercle 40px, border 2px couleur selon score :
  - ≥80 : `#10B981` (vert)
  - 60-79 : `#3B82F6` (bleu)
  - 40-59 : `#F59E0B` (orange)
  - <40 : `#71717A` (gris)
  - Nombre centré dedans (16px, Bold, même couleur)

- **Nom entreprise** : 16px, Semibold, white
- **Titre opportunité** : 14px, Regular, gray-300, max 2 lignes (line-clamp-2)
- **Métadonnées** (bottom-left) : caption 12px, gray-500
  - Format : "{source_name} • {temps relatif} • {ville}"
  - Ex : "Médias24 • il y a 2h • Casablanca"

- **Actions rapides** (bottom-right, apparaissent au hover uniquement) :
  - 3 icônes buttons (24px chacun, gap 8px) :
    - Bookmark (★) : gray-400, hover `#F59E0B` (sauvegarder)
    - CheckCircle (✓) : gray-400, hover `#10B981` (contacté)
    - XCircle (✗) : gray-400, hover `#EF4444` (ignorer)

- **Indicateur "depuis une cible"** (optionnel) : si l'opportunité vient d'une TargetCompany, petit icône Target 12px en `#22D3EE` à côté du nom de l'entreprise

**Card avec statut VIEWED :** Opacité légèrement réduite (opacity 0.85) sur le titre
**Card avec statut SAVED :** Bordure gauche 3px `#F59E0B`
**Card avec statut CONTACTED :** Bordure gauche 3px `#10B981`
**Card avec statut IGNORED :** opacity 0.5, display none par défaut (visible seulement si filtre "Ignorées" actif)

---

### Section 4 — État vide

Si aucune opportunité n'est disponible :

- Centré dans le main content
- Icône Target 48px en `#3F3F46`
- Titre : "Aucune opportunité pour le moment" (H3, 22px, gray-300)
- Sous-titre : "Notre agent IA est en train de scanner le web. Les premières opportunités apparaîtront bientôt." (Body 14px, gray-500, max-width 400px, centré)
- Animation : petite pulse sur l'icône (scale 1→1.05→1, 2s infinite) pour indiquer que le système travaille

---

### Section 5 — Pagination

En bas du feed, espacement `space-8` :

- Layout centré, flex row, gap 8px
- Boutons page : cercles 36px, bg `#18181B`, border 1px `#27272A`, text gray-400
  - **Active :** bg `#1E40AF`, text white, border none
  - **Hover :** bg `#27272A`
- Boutons Prev/Next : icônes ChevronLeft / ChevronRight, mêmes specs
- Texte : "Page {N} sur {total}" (caption 12px, gray-500)
- 20 opportunités par page

---

## COMPOSANTS RÉUTILISABLES

1. **`AppLayout`** — Layout principal (sidebar + header + main content)
2. **`Sidebar`** — Navigation + profil + Deep Research status
3. **`Header`** — Titre page + recherche + notifications + avatar
4. **`EmailBanner`** — Banderole vérification email (dismissable)
5. **`StatCard`** — Card statistique (icône + label + nombre + variation)
6. **`FilterBar`** — Barre de filtres avec chips actifs
7. **`OpportunityCard`** — Card opportunité (badge + score + métadonnées + actions hover)
8. **`ScoreBadge`** — Cercle score coloré dynamiquement
9. **`SignalBadge`** — Badge pill signal coloré
10. **`EmptyState`** — État vide avec icône + texte + animation
11. **`Pagination`** — Navigation pages

---

## ARBORESCENCE FICHIERS

```
app/(app)/
├── layout.tsx                    ← AppLayout (sidebar + header)
├── dashboard/
│   └── page.tsx                  ← Dashboard principal

components/layout/
├── app-layout.tsx
├── sidebar.tsx
├── header.tsx
├── email-banner.tsx
└── mobile-menu.tsx

components/dashboard/
├── stats-row.tsx
├── stat-card.tsx
├── filter-bar.tsx
├── opportunity-feed.tsx
├── opportunity-card.tsx
├── score-badge.tsx
├── signal-badge.tsx
├── empty-state.tsx
└── pagination.tsx
```

---

## ANIMATIONS

- **Cards hover :** translateY -1px + border-color transition (150ms)
- **Actions rapides :** fade-in (opacity 0→1, 150ms) au hover de la card
- **Stats row :** Nombre count-up animé au chargement (0 → valeur finale, 600ms ease-out)
- **Filtres chips :** slide-in au ajout (translateX -10px→0, 150ms), fade-out au retrait
- **Empty state :** pulse icône (2s infinite)
- **Page load :** skeleton loading (shimmer animation) sur les cards pendant le chargement

---

## RESPONSIVE

- **Desktop (≥1280px) :** Sidebar visible, stats 4 colonnes, cards pleine largeur
- **Tablette (768-1279px) :** Sidebar visible (200px), stats 2 colonnes, filtres wrap
- **Mobile (<768px) :** Sidebar hamburger overlay, stats 2x2, filtres scrollables horizontalement, score badge réduit à 32px, actions rapides toujours visibles (pas seulement au hover)

---

## DONNÉES MOCK POUR LE DÉVELOPPEMENT

```typescript
const mockOpportunities = [
  {
    id: "1",
    company_name: "Chari Maroc",
    signal_type: "LEVEE_FONDS",
    title: "Chari Maroc lève 15M MAD en Série A pour accélérer son expansion",
    summary: "La startup de distribution B2B...",
    source_name: "Médias24",
    published_date: "2026-03-17T08:00:00Z",
    location: "Casablanca",
    score: 85,
    status: "NEW",
    is_from_target: true,
  },
  {
    id: "2",
    company_name: "Inwi",
    signal_type: "NOMINATION",
    title: "Nouveau CTO nommé chez Inwi pour piloter la transformation 5G",
    summary: "L'opérateur télécom marocain...",
    source_name: "L'Économiste",
    published_date: "2026-03-16T14:00:00Z",
    location: "Rabat",
    score: 72,
    status: "NEW",
    is_from_target: true,
  },
  {
    id: "3",
    company_name: "CDG",
    signal_type: "RECRUTEMENT",
    title: "La CDG ouvre 12 postes stratégiques dans le digital",
    summary: "La Caisse de Dépôt et de Gestion...",
    source_name: "Le Matin",
    published_date: "2026-03-16T10:00:00Z",
    location: "Rabat",
    score: 68,
    status: "VIEWED",
    is_from_target: false,
  },
  {
    id: "4",
    company_name: "Royal Mansour",
    signal_type: "EVENEMENT",
    title: "Royal Mansour Marrakech prépare son gala annuel 2026",
    summary: "Le palace marrakchi organise...",
    source_name: "Challenge",
    published_date: "2026-03-15T16:00:00Z",
    location: "Marrakech",
    score: 91,
    status: "SAVED",
    is_from_target: true,
  },
  {
    id: "5",
    company_name: "OCP Group",
    signal_type: "LANCEMENT_PRODUIT",
    title: "OCP lance une nouvelle gamme d'engrais intelligents",
    summary: "Le groupe Office Chérifien des Phosphates...",
    source_name: "La Vie Éco",
    published_date: "2026-03-15T09:00:00Z",
    location: "Casablanca",
    score: 55,
    status: "NEW",
    is_from_target: false,
  },
];
```

---

## NOTES IMPORTANTES

- **TypeScript strict** : Pas de `any`
- **Shadcn UI** : base Button, Input, Popover, Command, Slider customisés Dark Premium
- **State URL** : Filtres synchronisés avec l'URL via Nuqs (ex: `?status=NEW&signal=LEVEE_FONDS&score=60`)
- **Accessibilité** : Navigation sidebar avec aria-current, cards cliquables avec role button, filtres avec aria-label
- **Pas de logique backend** : données mock, les API seront connectées après
- **Performance** : skeleton loading au chargement, virtualized list si > 50 cards (optionnel MVP)
