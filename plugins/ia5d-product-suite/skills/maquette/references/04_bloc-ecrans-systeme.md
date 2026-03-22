# PROMPT — ÉCRANS SYSTÈME : SPLASH, LOADING DASHBOARD, 404
## Application : AI B2B Prospector

---

## CONTEXTE

Tu dois créer 3 écrans système pour AI B2B Prospector. Ces écrans sont vus par tous les utilisateurs — ils doivent être irréprochables et refléter le positionnement Dark Premium de l'app.

Stack : **React + Next.js (App Router) + TypeScript + Tailwind CSS**. Design system **Dark Premium**.

---

## DESIGN SYSTEM — RAPPEL

- **Fond :** black `#0A0A0B`
- **Surfaces :** dark `#18181B` / medium `#27272A` / light-gray `#3F3F46`
- **Primary :** `#1E40AF` (CTAs) / `#3B82F6` (liens)
- **Violet IA :** `#8B5CF6` / `#A855F7` / `#C084FC`
- **Cyan Tech :** `#06B6D4` / `#22D3EE` / `#67E8F9`
- **Texte :** white `#FAFAFA` / gray-300 `#D4D4D8` / gray-400 `#A1A1AA` / gray-500 `#71717A`
- **Police :** Space Grotesk (fallback Inter)
- **Icônes :** Lucide Icons, outline, stroke 1.5px

---

## ÉCRAN 1 — SPLASH SCREEN (première ouverture de l'app)

L'écran que l'utilisateur voit pendant 2-3 secondes au lancement de l'application, avant que le contenu ne soit prêt.

**Layout :** Plein écran 100vh, fond `#0A0A0B`, contenu centré verticalement et horizontalement.

**Contenu :**

1. **Logo principal** (centré) :
   - Icône Sparkles (32px) en `#A855F7` avec un léger glow (box-shadow `0 0 30px rgba(168, 85, 247, 0.3)`)
   - Texte "AI B2B" en 36px Bold white — "Prospector" en 36px Bold `#A855F7`
   - Espacement 4px entre l'icône et le texte
   - Animation d'entrée : fade-in + scale 0.95→1 (600ms ease-out)

2. **Tagline** (sous le logo, espacement 12px) :
   - "Veille commerciale intelligente" en 14px Regular `#71717A`
   - Animation : fade-in retardé 400ms après le logo

3. **Barre de chargement** (en bas, position absolute bottom 48px, centrée) :
   - Largeur : 200px
   - Height : 3px
   - Track : `#18181B` avec border-radius pill
   - Fill : gradient horizontal `#8B5CF6` → `#22D3EE` (violet vers cyan)
   - Animation : le fill progresse de gauche à droite (0% → 100%) en 2.5 secondes, ease-in-out
   - Glow subtil sous la barre : `0 2px 12px rgba(139, 92, 246, 0.2)`

4. **Barre décorative** (tout en bas, position absolute bottom 0) :
   - Pleine largeur
   - Height : 2px
   - Gradient horizontal : `#8B5CF6` (gauche) → `#22D3EE` (droite)
   - Opacité 40%

**Fond décoratif :**
- 2 cercles flous en arrière-plan (decoratifs, position absolute, z-index 0) :
  - Cercle 1 : 400px diameter, `#8B5CF6` à 4% opacité, position top-right (-100px, -100px), filter blur(120px)
  - Cercle 2 : 350px diameter, `#06B6D4` à 3% opacité, position bottom-left (-80px, -80px), filter blur(100px)

**Timing :**
- Affichage minimum 2 secondes (même si l'app est prête avant)
- Disparition : fade-out complet de l'écran (300ms) puis redirect vers login ou dashboard

---

## ÉCRAN 2 — LOADING DASHBOARD (chargement des données)

L'écran affiché dans le main content du dashboard pendant que les opportunités se chargent. La sidebar et le header sont déjà visibles — seul le contenu principal montre ce loading.

**Layout :** Occupe la zone main content du dashboard (sidebar + header déjà rendus). Centré verticalement et horizontalement dans cette zone.

**Contenu :**

1. **Animation de scan** (centrée) :
   - Cercle extérieur : 80px diameter, border 2px `#27272A`, border-radius 50%
   - Cercle intérieur (radar sweep) : même cercle, border-top 2px `#A855F7`, animation rotate 360° en 1.5s linear infinite
   - Icône Sparkles (24px) au centre, couleur `#A855F7`, animation pulse (opacity 0.5→1→0.5, 2s infinite)

2. **Texte principal** (sous l'animation, espacement 24px) :
   - "Analyse en cours..." en 18px Semibold white
   - Animation : les 3 points "..." clignotent séquentiellement (chaque point fade-in/out avec un décalage de 300ms)

3. **Texte secondaire** (espacement 8px) :
   - "Notre agent scanne vos entreprises cibles" en 14px Regular `#71717A`

4. **Skeleton preview** (optionnel — sous le texte, espacement 32px) :
   - 3 skeleton cards empilées (simulant les futures opportunity cards) :
   - Chaque skeleton : bg `#18181B`, border 1px `#27272A`, radius 12px, padding 16px, height 80px
   - Contenu skeleton : rectangles arrondis `#27272A` simulant badge (60px×20px), titre (200px×16px), métadonnées (150px×12px)
   - Animation shimmer : gradient `#27272A` → `#3F3F46` → `#27272A` qui se déplace de gauche à droite (1.5s infinite)
   - Opacité décroissante : card 1 opacity 0.6, card 2 opacity 0.4, card 3 opacity 0.2
   - Gap entre les cards : 12px

---

## ÉCRAN 3 — PAGE 404 (page non trouvée)

**Layout :** Plein écran 100vh, fond `#0A0A0B`, contenu centré verticalement et horizontalement.

**Contenu :**

1. **Code 404** (en grand, décoratif) :
   - "404" en 120px Bold
   - Couleur : gradient text `#8B5CF6` → `#22D3EE` (violet vers cyan)
   - Opacité 15% — en arrière-plan, position absolute derrière le contenu principal
   - Effet : léger blur (filter blur(1px))

2. **Icône** (au-dessus du texte principal) :
   - Cercle 64px bg `#18181B`, border 1px `#27272A`
   - Icône Compass (28px) en `#A855F7` au centre
   - Animation : rotation lente de l'icône (0→360°, 8s linear infinite) — comme une boussole qui cherche

3. **Titre** (espacement 24px sous l'icône) :
   - "Page introuvable" en 28px Semibold white

4. **Description** (espacement 8px) :
   - "La page que vous cherchez n'existe pas ou a été déplacée." en 16px Regular `#A1A1AA`
   - Max-width 400px, text-align center

5. **Boutons** (espacement 32px, flex row, gap 12px, centré) :
   - **Bouton Primary :** "Retour au dashboard" (icône ArrowLeft à gauche)
   - **Bouton Secondary :** "Page d'accueil" (icône Home à gauche)

6. **Barre décorative** (identique au splash — bottom 0, gradient violet→cyan, height 2px, opacité 40%)

---

## COMPOSANTS RÉUTILISABLES

1. **`SplashScreen`** — Écran de lancement complet
2. **`DashboardLoader`** — Loading state du main content (radar + skeleton)
3. **`NotFoundPage`** — Page 404
4. **`GradientBar`** — Barre décorative gradient violet→cyan (réutilisée sur splash et 404)
5. **`RadarSpinner`** — Animation de scan radar (réutilisable partout où il y a un chargement)

---

## ARBORESCENCE FICHIERS

```
app/
├── loading.tsx                   ← SplashScreen (root loading)
├── not-found.tsx                 ← NotFoundPage (404)
└── (app)/
    └── dashboard/
        └── loading.tsx           ← DashboardLoader

components/ui/
├── splash-screen.tsx
├── dashboard-loader.tsx
├── radar-spinner.tsx
└── gradient-bar.tsx
```

---

## ANIMATIONS DÉTAILLÉES

**Splash Screen :**
- Logo : opacity 0→1 + scale 0.95→1 (600ms ease-out, delay 0ms)
- Tagline : opacity 0→1 (400ms ease-out, delay 400ms)
- Barre chargement : width 0%→100% (2500ms ease-in-out, delay 200ms)
- Cercles décoratifs : déjà visibles au montage (pas d'animation)
- Exit : tout l'écran opacity 1→0 (300ms ease-in)

**Dashboard Loader :**
- Radar sweep : rotate 360° (1.5s linear infinite)
- Sparkles pulse : opacity 0.5→1→0.5 (2s ease-in-out infinite)
- Points "..." : chaque point opacity 0.3→1→0.3, décalés de 300ms
- Skeleton shimmer : background-position -200px→200px (1.5s ease-in-out infinite)

**404 :**
- "404" fond : déjà visible
- Icône boussole : rotate 360° (8s linear infinite)
- Contenu : fade-in + translateY 10px→0 (400ms ease-out)
- Boutons : fade-in retardé (delay 300ms)
