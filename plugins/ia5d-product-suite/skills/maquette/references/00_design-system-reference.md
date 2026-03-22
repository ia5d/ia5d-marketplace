# DESIGN SYSTEM — DARK PREMIUM

## Référence : AI B2B Prospector

Ce fichier est un exemple de prompt Design System complet, prêt à être collé dans un outil de génération UI (Figma, v0, Lovable, Cursor, Claude Code) pour configurer les fondations visuelles du projet AVANT de générer le moindre écran.

---

## Palette de couleurs

### Fond & Surfaces

| Token | Hex | Usage |
|-------|-----|-------|
| black | `#0A0A0B` | Fond page, sidebar |
| dark | `#18181B` | Cards, conteneurs, sidebar items hover |
| medium | `#27272A` | Inputs bg, surfaces secondaires, avatars |
| light-gray | `#3F3F46` | Bordures, séparateurs |

### Primary — CTAs & Actions

| Token | Hex | Usage |
|-------|-----|-------|
| primary | `#1E40AF` | Boutons primaires, nav item actif (15% opacité bg) |
| primary-light | `#3B82F6` | Liens, focus rings, nav item actif texte, bordure gauche nav active |

### Accent IA — Violet

| Token | Hex | Usage |
|-------|-----|-------|
| violet-600 | `#8B5CF6` | Signal Levées de fonds, accents IA |
| violet-500 | `#A855F7` | Deep Research status, Sparkles |

### Accent Tech — Cyan

| Token | Hex | Usage |
|-------|-----|-------|
| cyan-600 | `#06B6D4` | Signal Lancements produits, badge "cible" |
| cyan-500 | `#22D3EE` | Accents tech |

### Texte & Neutres

| Token | Hex | Usage |
|-------|-----|-------|
| white | `#FAFAFA` | Texte principal, noms entreprises |
| gray-100 | `#F4F4F5` | Texte secondaire clair |
| gray-300 | `#D4D4D8` | Texte secondaire, descriptions |
| gray-400 | `#A1A1AA` | Placeholders, métadonnées, labels stats |
| gray-500 | `#71717A` | Texte désactivé, timestamps |

### Sémantiques

| Token | Hex | Usage |
|-------|-----|-------|
| success | `#10B981` | Contacté, validations |
| warning | `#F59E0B` | Sauvegardé, alertes |
| error | `#EF4444` | Ignoré, erreurs |

---

## Specs communes

| Propriété | Valeur |
|-----------|--------|
| **Police** | Space Grotesk (fallback Inter) |
| **Icônes** | Lucide Icons, outline, stroke 1.5px |
| **Espacements** | Base 4px (space-2: 8px, space-3: 12px, space-4: 16px, space-6: 24px, space-8: 32px, space-12: 48px) |
| **Bouton Primary** | bg `#1E40AF`, text white, radius 8px, h 44px |
| **Bouton Secondary** | bg transparent, border 1px `#3F3F46`, text white, radius 8px, h 44px |
| **Input** | h 44px, bg `#27272A`, border 1px `#3F3F46`, radius 8px, focus border 2px `#3B82F6` |
| **Cards** | bg `#18181B`, border 1px `#27272A`, radius 12px |
| **Breakpoints** | sm 640px, md 768px, lg 1024px, xl 1280px |
