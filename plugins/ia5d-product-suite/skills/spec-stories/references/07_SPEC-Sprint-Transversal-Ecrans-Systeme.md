# SPEC — Sprint Transversal : États de l'Application

**Projet :** AI B2B Prospector
**Version :** 1.0
**Priorité :** 🟠 Haute
**Responsable spec :** Karamo Sylla — IA5D Consulting
**Responsable implémentation :** Claude Code
**Date :** Mars 2026

---

## 1. Objectif

Implémenter les 5 états visuels transversaux de l'application : page 404, écran de bienvenue post-onboarding, splash screen au chargement initial, skeleton loading du dashboard, et skeleton loading générique. Ces écrans sont vus par tous les utilisateurs et doivent refléter le positionnement Dark Premium de l'app. Ils sont implémentés comme des composants réutilisables.

---

## 2. User Stories (résumé)

| # | En tant que... | Je veux... | Afin de... |
|---|----------------|-----------|-----------|
| US-01 | Utilisateur | voir un splash screen premium au chargement initial | savoir que l'application charge et sentir le positionnement premium |
| US-02 | Utilisateur | voir des skeleton cards pendant le chargement du dashboard | comprendre que le contenu arrive sans voir un écran vide |
| US-03 | Utilisateur | voir des skeletons cohérents sur toute page protégée | avoir un feedback visuel cohérent dans toute l'application |
| US-04 | Utilisateur | voir une page 404 claire quand j'accède à une URL invalide | comprendre que la page n'existe pas et revenir au dashboard |
| US-05 | Visiteur | accéder à la 404 même sans être connecté | comprendre que le lien est cassé, pas que je dois me connecter |

**Note :** L'écran Welcome Celebration post-onboarding est documenté dans le Sprint 02 (`SPEC-Sprint02-Onboarding.md` §5.5).

Le cahier de User Stories détaillé est dans `USER-STORIES-Sprint-Transversal-Ecrans-Systeme.md`.

---

## 3. Écrans concernés

| # | Écran | Route / Usage | Description |
|---|-------|--------------|-------------|
| 1 | Page 404 | `not-found.tsx` (catch-all Next.js) | Page introuvable |
| 2 | Welcome Celebration | Après complétion onboarding | Écran de bienvenue avec récapitulatif |
| 3 | Splash Screen | Chargement initial de l'app | Écran plein écran fond sombre |
| 4 | Dashboard Skeleton | `dashboard/loading.tsx` | Skeleton du dashboard avec sidebar réelle |
| 5 | Skeleton Générique | `(app)/loading.tsx` | Skeleton layout pour toute page protégée |

Les maquettes de référence (code HTML + images) sont dans :

```
designs/
└── sprint-transversal-ecrans-systeme/
    ├── 404/
    │   ├── 404.html
    │   └── 404.png
    ├── welcome-celebration/
    │   ├── welcome.html
    │   └── welcome.png
    ├── splash-screen/
    │   ├── splash.html
    │   └── splash.png
    ├── dashboard-skeleton/
    │   ├── dashboard-skeleton.html
    │   └── dashboard-skeleton.png
    └── generic-skeleton/
        ├── generic-skeleton.html
        └── generic-skeleton.png
```

---

## 4. Livrables techniques

| # | Livrable | Fichier(s) | Description |
|---|----------|-----------|-------------|
| 4.1 | Page 404 | `src/app/not-found.tsx` | Page 404 globale Next.js |
| 4.2 | Welcome Celebration | `src/components/onboarding/onboarding-complete.tsx` | Écran bienvenue post-onboarding |
| 4.3 | Splash Screen | `src/components/shared/splash-screen.tsx` | Écran chargement initial |
| 4.4 | Dashboard Skeleton | `src/app/(app)/dashboard/loading.tsx` | Skeleton spécifique dashboard (stat cards + opportunity rows) |
| 4.5 | Skeleton Générique | `src/app/(app)/loading.tsx` | Skeleton layout toute page protégée |
| 4.6 | Primitives Skeleton | `src/components/shared/skeletons/` | Composants skeleton réutilisables |
| 4.7 | Barre gradient | `src/components/shared/gradient-bar.tsx` | Barre décorative violet→cyan |

---

## 5. Comportements attendus

### 5.1 Page 404 — Page introuvable

**Route :** `src/app/not-found.tsx` (convention Next.js, catch-all automatique)

**Layout :** Plein écran 100vh, fond `#0A0A0B`, contenu centré verticalement et horizontalement.

**Contenu :**

| Élément | Spec |
|---------|------|
| Logo | "AI B2B Prospector" — wordmark texte, en haut centré, bold, white |
| Code "404" | 120px Bold, gradient text `#8B5CF6` → `#22D3EE`, opacité 15%, position absolute derrière le contenu, léger blur (1px) |
| Icône | Cercle 64px bg `#18181B` border 1px `#27272A`, icône Compass 28px `#A855F7`, animation rotation lente (360°, 8s linear infinite) |
| Titre | "Page introuvable" — 28px Semibold white |
| Description | "La page que vous cherchez n'existe pas ou a été déplacée." — 16px Regular `#A1A1AA`, max-width 400px, centré |
| Bouton Primary | "Retour au dashboard" — icône ArrowLeft à gauche, bg `#1E40AF`, radius 8px, h 44px |
| Bouton Secondary | "Page d'accueil" — icône Home à gauche |
| Barre décorative | Bottom 0, gradient `#8B5CF6` → `#22D3EE`, height 2px, opacité 40%, pleine largeur |

**Comportements :**

| Événement | Comportement |
|-----------|-------------|
| Clic "Retour au dashboard" | Redirect vers `/dashboard` |
| Clic "Page d'accueil" | Redirect vers `/` |
| Accessibilité | Page accessible sans authentification (la 404 est publique) |

**Animations :**

- Icône boussole : rotation 360° (8s linear infinite)
- Contenu : fade-in + translateY 10px→0 (400ms ease-out)
- Boutons : fade-in retardé (delay 300ms)

**Responsive :**

| Breakpoint | Comportement |
|-----------|-------------|
| Desktop (≥1024px) | "404" en 120px |
| Tablette (768-1023px) | "404" en 100px |
| Mobile (<768px) | "404" en 80px, padding 24px |

---

### 5.2 Welcome Celebration — Bienvenue post-onboarding

**Note :** L'écran Welcome Celebration est entièrement documenté dans `SPEC-Sprint02-Onboarding.md` §5.5 (specs pixel-perfect, animations, stats dynamiques). Le composant `src/components/onboarding/onboarding-complete.tsx` est implémenté dans le Sprint 02.

Ce sprint transversal fournit uniquement la **barre gradient décorative** (`GradientBar`) que le Welcome Celebration réutilise — mais ne redocumente pas l'écran lui-même.

---

### 5.3 Splash Screen — Chargement initial

**Usage :** Affiché pendant le chargement initial de l'application (première visite, refresh complet). Durée minimum 800ms.

**Layout :** Plein écran 100vh, fond `#0A0A0B`, contenu centré, pas de scroll.

**Contenu :**

| Élément | Spec |
|---------|------|
| Logo | "AI B2B Prospector" — wordmark 28px Bold white, centré verticalement |
| Halo | Gradient radial subtil cyan autour du texte — `radial-gradient(circle, rgba(6,182,212,0.15) 0%, transparent 60%)` |
| Barre de progression | Sous le texte (espacement 24px), largeur 200px, height 3px |
| Barre track | `#18181B`, border-radius pill |
| Barre fill | Gradient `#8B5CF6` → `#22D3EE`, animation glissement gauche→droite en boucle (1.5s) |
| Glow barre | `0 2px 12px rgba(139, 92, 246, 0.2)` sous la barre |
| Barre décorative | Bottom 0, gradient `#8B5CF6` → `#22D3EE`, height 2px, opacité 40% |

**Fond décoratif :**

- Cercle 1 : 400px diameter, `#8B5CF6` à 4% opacité, top-right (-100px, -100px), blur 120px
- Cercle 2 : 350px diameter, `#06B6D4` à 3% opacité, bottom-left (-80px, -80px), blur 100px

**Animations :**

| Élément | Animation |
|---------|-----------|
| Logo | opacity 0→1 + scale 0.95→1 (600ms ease-out, delay 0ms) |
| Barre fill | Background-position glisse gauche→droite (1.5s ease-in-out infinite) |
| Cercles fond | Déjà visibles au montage (pas d'animation) |
| Exit | Tout l'écran opacity 1→0 (300ms ease-in) quand contenu prêt |

**Timing :**

- Affichage minimum **800ms** (même si l'app est prête avant)
- Disparition : fade-out (300ms) puis redirect vers login ou dashboard

**Intégration :** Via `src/app/loading.tsx` (convention Next.js root loading) ou via état `isLoading` dans le root layout.

---

### 5.4 Dashboard Skeleton — Chargement des données

**Usage :** Affiché dans `loading.tsx` du dashboard pendant le chargement des données depuis la BDD. La sidebar et le header sont déjà visibles avec le vrai contenu — seul le main content montre le skeleton.

**Important :** L'agent OpenClaw a déjà fait son travail (scan à 6h du matin). Les opportunités sont en BDD. Ce loading représente uniquement le temps de fetch SQL (< 1s). Pas de faux radar, pas de fausse animation de scan — c'est un skeleton classique, rapide et honnête.

**Layout :** Zone main content du dashboard (sidebar + header déjà rendus).

**Contenu :**

**Partie haute — 4 Stat cards skeleton (en ligne) :**

| Élément | Spec |
|---------|------|
| Card | bg `#18181B`, border 1px `#27272A`, radius 12px, padding 20px |
| Barre label | Rectangle `#27272A`, 60%×14px, radius 6px |
| Barre nombre | Rectangle `#27272A`, 40%×10px, radius 6px |
| Cercle icône | Cercle `#27272A`, 40px, aligné droite |
| Layout | 4 colonnes, gap 16px |

**Partie basse — 3 Opportunity row skeletons (espacement 24px) :**

| Élément | Spec |
|---------|------|
| Card | bg `#18181B`, border 1px `#27272A`, radius 12px, padding 16px, height 80px |
| Cercle gauche | Cercle `#27272A`, 40px |
| Barre titre | Rectangle `#27272A`, 200px×16px, radius 6px |
| Barre badge | Rectangle `#27272A`, 80px×20px, radius pill |
| Barre métadonnées | Rectangle `#27272A`, 150px×12px, radius 6px |
| Animation | Shimmer gradient `#27272A` → `#3F3F46` → `#27272A` glissant gauche→droite (1.5s infinite) |
| Opacité | Card 1 : 0.6, Card 2 : 0.4, Card 3 : 0.2 (décroissante) |
| Gap | 12px entre les cards |

---

### 5.5 Skeleton Générique — Toute page protégée

**Usage :** Affiché dans `src/app/(app)/loading.tsx` pour toute page du layout dashboard quand le contenu n'est pas encore chargé. Tout est en skeleton y compris la sidebar.

**Layout :** Plein layout (sidebar + header + content), tout en skeleton.

**Sidebar skeleton :**

| Élément | Spec |
|---------|------|
| Fond | `#0A0A0B`, largeur 260px |
| Logo | Barre skeleton 140px×20px en haut |
| Nav items | 4 barres skeleton de longueurs variées (100px, 120px, 80px, 110px), height 14px, gap 12px |
| Séparateur | Ligne 1px `#27272A` |
| Nav items bas | 2 barres skeleton (90px, 100px) |
| User | Cercle skeleton 32px + barre 100px×14px, en bas |

**Header skeleton :**

| Élément | Spec |
|---------|------|
| Gauche | Barre skeleton 160px×20px |
| Droite | 3 cercles skeleton 32px, gap 12px |

**Content skeleton :**

| Élément | Spec |
|---------|------|
| Fond | `#0A0A0B` |
| Section title | Barre skeleton 200px×20px |
| Section subtitle | Barre skeleton 300px×14px |
| Cards row | 4 skeleton cards (identiques aux stat cards : bg `#18181B`, border `#27272A`, radius 12px, padding 20px) avec barre 60%×14px + barre 40%×10px + cercle 40px |
| Section 2 title | Barre skeleton 180px×20px + barre 100px×14px alignée droite |
| List rows | 3 skeleton rows (identiques aux opportunity rows : cercle 40px + barre 60%×14px + barre 40%×10px + badge 80px×28px) |

**Animation shimmer commune :**

```css
@keyframes shimmer {
  0% { background-position: -200% 0; }
  100% { background-position: 200% 0; }
}

.animate-shimmer {
  background: linear-gradient(90deg, #27272A 25%, #3F3F46 50%, #27272A 75%);
  background-size: 200% 100%;
  animation: shimmer 1.5s ease-in-out infinite;
}
```

---

## 6. Composants réutilisables

### 6.1 Primitives Skeleton

| Composant | Fichier | Props | Description |
|-----------|---------|-------|-------------|
| SkeletonBar | `skeletons/skeleton-bar.tsx` | `width?: string` (default "100%"), `height?: number` (default 14), `rounded?: "sm"\|"md"\|"full"` (default "md") | Barre rectangulaire avec shimmer |
| SkeletonCircle | `skeletons/skeleton-circle.tsx` | `size?: number` (default 40) | Cercle avec shimmer |
| SkeletonCard | `skeletons/skeleton-card.tsx` | — | Card composée (barres + cercle) |
| SkeletonRow | `skeletons/skeleton-row.tsx` | — | Row type opportunité (cercle + barres + badge) |

### 6.2 Composants spécialisés

| Composant | Fichier | Description |
|-----------|---------|-------------|
| SplashScreen | `shared/splash-screen.tsx` | Écran lancement complet |
| NotFoundPage | Inline `not-found.tsx` | Page 404 |
| GradientBar | `shared/gradient-bar.tsx` | Barre décorative violet→cyan (réutilisée sur splash + 404) |

---

## 7. Arborescence fichiers

```
src/
├── app/
│   ├── loading.tsx                               ← Splash Screen (root loading)
│   ├── not-found.tsx                             ← Page 404 globale
│   └── (app)/
│       ├── loading.tsx                           ← Skeleton générique layout
│       └── dashboard/
│           └── loading.tsx                       ← Skeleton spécifique dashboard
│
├── components/
│   └── shared/
│       ├── splash-screen.tsx
│       ├── gradient-bar.tsx
│       └── skeletons/
│           ├── skeleton-bar.tsx
│           ├── skeleton-circle.tsx
│           ├── skeleton-card.tsx
│           ├── skeleton-row.tsx
│           ├── skeleton-sidebar.tsx
│           └── index.ts                          ← Barrel export
│
└── tailwind.config.ts                             ← Ajouter animation shimmer
```

---

## 8. Animation shimmer — Configuration Tailwind

Ajouter dans `tailwind.config.ts` si l'animation shimmer n'est pas déjà présente :

```typescript
// tailwind.config.ts — extrait
export default {
  theme: {
    extend: {
      keyframes: {
        shimmer: {
          '0%': { backgroundPosition: '-200% 0' },
          '100%': { backgroundPosition: '200% 0' },
        },
      },
      animation: {
        shimmer: 'shimmer 1.5s ease-in-out infinite',
      },
    },
  },
}
```

Les primitives skeleton utilisent ensuite `className="animate-shimmer"` avec le background gradient inline.

---

## 9. Intégration Next.js — Convention loading.tsx

Next.js affiche automatiquement le fichier `loading.tsx` d'un segment pendant le chargement via React Suspense :

| Fichier | Quand s'affiche | Contenu |
|---------|----------------|---------|
| `src/app/loading.tsx` | Chargement initial root | Splash Screen |
| `src/app/(app)/loading.tsx` | Navigation vers toute page protégée | Skeleton générique avec sidebar |
| `src/app/(app)/dashboard/loading.tsx` | Chargement données du dashboard | Radar spinner + skeleton cards |

**Splash Screen — Implémentation recommandée :**

Option A (via `loading.tsx` root) — convention Next.js Suspense. Automatique.
Option B (via état dans root layout) — plus de contrôle sur le timing minimum 800ms.

Recommandation : **Option B** pour garantir le timing minimum 800ms et le fade-out contrôlé.

```typescript
// src/app/layout.tsx — extrait
'use client';
import { useState, useEffect } from 'react';
import { SplashScreen } from '@/components/shared/splash-screen';

export default function RootLayout({ children }) {
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const timer = setTimeout(() => setIsLoading(false), 800);
    return () => clearTimeout(timer);
  }, []);

  if (isLoading) return <SplashScreen />;
  return <html>...</html>;
}
```

---

## 10. Responsive

### 10.1 Page 404

| Breakpoint | Comportement |
|-----------|-------------|
| Desktop (≥1024px) | "404" en 120px, boutons côte à côte |
| Tablette (768-1023px) | "404" en 100px |
| Mobile (<768px) | "404" en 80px, padding 24px, boutons empilés |

### 10.2 Welcome Celebration

| Breakpoint | Comportement |
|-----------|-------------|
| Desktop (≥1024px) | Stats 3 colonnes, gap 32px |
| Tablette (768-1023px) | Stats 3 colonnes, gap 24px |
| Mobile (<768px) | Stats en colonne (empilées), padding 24px |

### 10.3 Splash Screen

| Breakpoint | Comportement |
|-----------|-------------|
| Tous | Plein écran, centré, identique partout |

### 10.4 Skeletons

| Breakpoint | Comportement |
|-----------|-------------|
| Desktop (≥1024px) | Sidebar 260px + contenu, 4 skeleton cards en row |
| Tablette (768-1023px) | Sidebar 200px + contenu, 2 skeleton cards par row |
| Mobile (<768px) | Sidebar masquée, 1 skeleton card par row, rows simplifiées |

---

## 11. Stack imposée

| Technologie | Usage |
|-------------|-------|
| Tailwind CSS | Styling + animation shimmer (keyframes custom) |
| Lucide Icons | Compass (404), Check (Welcome), ArrowLeft, Home, ArrowRight, Sparkles, Target, Flame |
| Shadcn UI | Button (404 CTA, Welcome CTA) |
| Motion.dev / CSS | Animations (shimmer, fade, scale, rotation) |
| Next.js conventions | `not-found.tsx`, `loading.tsx` |

---

## 12. Critères d'acceptation

### 12.1 Page 404

- [ ] La page s'affiche pour toute URL invalide
- [ ] Le "404" est en grand avec gradient violet→cyan, opacité 15%
- [ ] L'icône boussole tourne lentement (8s)
- [ ] Le titre "Page introuvable" et la description sont affichés
- [ ] Le bouton "Retour au dashboard" redirige vers `/dashboard`
- [ ] Le bouton "Page d'accueil" fonctionne
- [ ] La barre gradient est en bas de page
- [ ] Le logo wordmark "AI B2B Prospector" est en haut
- [ ] La page est accessible sans authentification
- [ ] Responsive : le "404" scale sur mobile

### 12.2 Welcome Celebration

- [ ] Animation séquentielle staggered (icône → titre → sous-titre → stats → bouton)
- [ ] Icône check avec gradient bleu→violet
- [ ] Stats dynamiques correctes (entreprises, signaux, "En cours")
- [ ] Stats affichent 0 si aucune valeur (pas de crash)
- [ ] Bouton "Accéder au dashboard" redirige vers `/dashboard`
- [ ] Effet radar subtil en arrière-plan
- [ ] Responsive : stats en colonne sur mobile

### 12.3 Splash Screen

- [ ] Plein écran fond `#0A0A0B`
- [ ] Logo wordmark "AI B2B Prospector" centré, blanc, bold
- [ ] Halo cyan visible autour du texte
- [ ] Barre de progression animée sous le texte (glissement gauche→droite en boucle)
- [ ] Glow subtil sous la barre
- [ ] Barre gradient décorative en bas
- [ ] Cercles flous décoratifs en arrière-plan
- [ ] Durée minimum 800ms
- [ ] Fade-out quand le contenu est prêt
- [ ] Pas de scroll possible

### 12.4 Dashboard Skeleton

- [ ] 4 stat cards skeleton en haut avec shimmer
- [ ] 3 opportunity row skeletons en dessous avec shimmer
- [ ] Opacité décroissante sur les rows (0.6, 0.4, 0.2)
- [ ] Animation shimmer fluide et cohérente
- [ ] Sidebar et header réels affichés (pas en skeleton)
- [ ] Transition rapide vers le vrai contenu (< 1s)
- [ ] Pas de faux radar ou animation de scan

### 12.5 Skeleton Générique

- [ ] Sidebar entièrement en skeleton (barres grises)
- [ ] Header en skeleton
- [ ] Contenu en skeleton (cards + rows)
- [ ] Animation shimmer sur tous les éléments
- [ ] Utilisable comme loading pour toute page du layout dashboard

### 12.6 Qualité technique

- [ ] TypeScript strict : 0 erreurs
- [ ] ESLint : 0 erreurs
- [ ] Tous les composants en `.tsx` avec Tailwind CSS
- [ ] Les primitives skeleton sont réutilisables avec des props
- [ ] L'animation shimmer est définie une seule fois (Tailwind config)
- [ ] Shadcn UI utilisé pour les boutons
- [ ] Charte graphique Dark Premium respectée exactement
- [ ] Desktop-first puis adapté mobile
- [ ] Les `loading.tsx` suivent les conventions Next.js App Router

---

## 13. Hors scope

| Élément | Raison | Prévu en |
|---------|--------|----------|
| Skeleton pages spécifiques (opportunités, entreprises, settings) | Chaque sprint crée ses propres `loading.tsx` | Sprints respectifs |
| Page 500 / Error boundary | Ajouté ultérieurement | Sprint ultérieur |
| Animations complexes (Lottie) | CSS/Motion.dev suffisent | — |
| Dark mode toggle | L'app est 100% dark, pas de toggle | — |

---

## 14. Dépendances

```bash
# Aucune nouvelle dépendance — tout est déjà installé :
# Tailwind CSS, Lucide Icons, Shadcn UI, Motion.dev
```

---

## 15. Références

- **PRD** : `PRD-AI-B2B-Prospector-v1.0.md` — §9 (UI/UX), §9.3 (Navigation Sidebar), §4.4 (Dashboard layout)
- **Maquettes** : `designs/sprint-transversal-ecrans-systeme/` — Code HTML + images des 5 écrans
- **Charte graphique** : `CHARTE_GRAPHIQUE_B2B_PROSPECTOR_DP.pdf` — Couleurs, typographie, espacements
- **Sprint 02** : `SPEC-Sprint02-Onboarding.md` — Le Welcome Celebration est déclenché par l'onboarding §5.5
- **User Stories** : `USER-STORIES-Sprint-Transversal-Ecrans-Systeme.md`