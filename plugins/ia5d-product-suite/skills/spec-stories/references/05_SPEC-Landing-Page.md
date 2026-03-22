# SPEC — Landing Page

**Projet :** AI B2B Prospector
**Version :** 1.0
**Priorité :** 🔴 Critique
**Responsable spec :** Karamo Sylla — IA5D Consulting
**Responsable implémentation :** Claude Code
**Date :** Mars 2026

---

## 1. Objectif

Implémenter la landing page commerciale d'AI B2B Prospector — une page long scroll, single page, Dark Premium, qui convertit les visiteurs en inscrits sur la liste d'attente. La page présente le produit, explique le problème résolu, montre les signaux détectés, et collecte les emails des futurs utilisateurs. Pas de pricing affiché — le produit est en pré-lancement.

---

## 2. User Stories (résumé)

| # | En tant que... | Je veux... | Afin de... |
|---|----------------|-----------|-----------|
| US-01 | Visiteur | comprendre ce que fait AI B2B Prospector en 10 secondes | décider si ça me concerne |
| US-02 | Visiteur | voir comment ça marche en 3 étapes | comprendre que c'est simple |
| US-03 | Visiteur | voir les types de signaux détectés | comprendre la valeur concrète |
| US-04 | Visiteur intéressé | m'inscrire sur la liste d'attente avec mon email | être notifié au lancement |
| US-05 | Visiteur sur mobile | naviguer la page sans friction | avoir la même expérience que sur desktop |

Le cahier de User Stories détaillé est dans `USER-STORIES-Landing-Page.md`.

---

## 3. Page concernée

| Page | Route | Auth | Description |
|------|-------|------|-------------|
| Landing Page | `/` | Non | Page publique, long scroll, 8 sections |

Les maquettes de référence (code HTML + images) sont dans :

```
designs/
└── landing-page/
    ├── landing-page.html
    └── landing-page.png
```

---

## 4. Livrables techniques

| # | Livrable | Fichier(s) | Description |
|---|----------|-----------|-------------|
| 4.1 | Page Landing | `src/app/page.tsx` | Page principale route `/` |
| 4.2 | Navigation | `src/components/landing/landing-nav.tsx` | Sticky glassmorphism nav |
| 4.3 | Hero | `src/components/landing/hero-section.tsx` | Titre gradient + CTAs + screenshot placeholder |
| 4.4 | Problème | `src/components/landing/problem-section.tsx` | 3 pain cards |
| 4.5 | Comment ça marche | `src/components/landing/how-it-works-section.tsx` | 3 étapes numérotées |
| 4.6 | Signaux | `src/components/landing/signals-section.tsx` | Grille 9 signaux + floating cards |
| 4.7 | Sources | `src/components/landing/sources-section.tsx` | Logos presse marocaine |
| 4.8 | Accès anticipé | `src/components/landing/early-access-section.tsx` | Formulaire email liste d'attente |
| 4.9 | CTA final | `src/components/landing/cta-section.tsx` | Dernier appel à l'action |
| 4.10 | Footer | `src/components/landing/landing-footer.tsx` | Liens + copyright |
| 4.11 | Server Action | `src/actions/waitlist.ts` | Collecte email liste d'attente |
| 4.12 | Validation Zod | `src/lib/validations/waitlist.ts` | Schema email |

---

## 5. Structure de la page (8 sections)

### 5.1 Navigation (sticky top)

**Fond :** `#0A0A0B` opacity 95% + backdrop-blur-lg (glassmorphism), border-bottom 1px `#18181B`
**Height :** 72px, sticky top, z-50

| Position | Contenu |
|----------|---------|
| Gauche | Logo wordmark "AI B2B Prospector" — 18px Bold white |
| Centre | "Fonctionnalités", "Comment ça marche", "Contact" — 14px `#A1A1AA`, hover white, scroll-to-section |
| Droite | "Se connecter" (text button 14px `#3B82F6`) + "Rejoindre la liste d'attente" (CTA primary compact h 40px) |

**Mobile (<768px) :** Centre masqué, hamburger à droite, overlay full-screen

---

### 5.2 Hero

**Fond :** `#0A0A0B` + cercles flous décoratifs (violet 5% opacité top-center, cyan 4% bottom-right)
**Padding :** 120px top, 80px bottom desktop / 80px top, 48px bottom mobile

**Contenu (centré, max-width 800px) :**

1. **Badge** : pill `#A855F7` 10% opacité, border `#A855F7` 30%, icône Sparkles 14px `#A855F7` + "Propulsé par Agent IA" 13px `#A855F7`

2. **Titre** (espacement 24px) :
   - "Anticipez chaque" — 56px Bold white
   - "opportunité B2B" — 56px Bold gradient text `#A855F7` → `#22D3EE`
   - "au Maroc" — 56px Bold white

3. **Sous-titre** (espacement 24px) : "Notre agent IA surveille quotidiennement vos entreprises cibles, explore le web marocain, et vous alerte dès qu'un signal business pertinent est détecté — levées de fonds, nominations, ouvertures, événements." — 18px `#A1A1AA`, max-width 640px

4. **CTA Row** (espacement 32px, flex row centré, gap 16px) :
   - Primary : "Rejoindre la liste d'attente" — h 52px, icône ArrowRight
   - Secondary : "En savoir plus" — h 52px, scroll vers section "Comment ça marche"

5. **Note** : "Lancement prévu Q2 2026 • Accès prioritaire aux premiers inscrits" — 13px `#71717A`

6. **Screenshot placeholder** (espacement 48px) : container max-width 1000px, bg `#18181B`, border `#27272A`, radius 16px, padding 8px, shadow `0 20px 60px rgba(0,0,0,0.5)`, perspective `rotateX(2deg)`, placeholder "[ Screenshot Dashboard ]" 600px height — remplacé par une vraie capture plus tard

---

### 5.3 Le problème

**Fond :** `#0A0A0B`

**Contenu :**
- Badge : "LE PROBLÈME" 12px uppercase bold `#EF4444`
- Titre : "Vous passez 2h par jour à chercher des opportunités." — 36px Bold white
- Sous-titre : "Et vous les découvrez quand même trop tard." — 18px `#A1A1AA`

**3 pain cards** (grille 3 colonnes, gap 24px) :

| # | Icône | Couleur | Titre | Description |
|---|-------|---------|-------|-------------|
| 1 | Clock | `#EF4444` | Scrolling sans fin | "LinkedIn, Médias24, L'Économiste, les sites de vos prospects... Vous passez des heures à chercher manuellement." |
| 2 | AlertTriangle | `#F59E0B` | Découverte trop tardive | "Quand vous trouvez une opportunité, vos concurrents l'ont déjà vue. Le deal est souvent déjà signé." |
| 3 | Layers | `#71717A` | Infos éparpillées | "Les données critiques sont noyées dans des dizaines de sources locales inaccessibles en un coup d'œil." |

Cards : bg `#18181B`, border-bottom 2px transparent, hover border-bottom `#EF4444` 30%, radius 16px, padding 32px

---

### 5.4 Comment ça marche

**Fond :** `#18181B`

**Contenu :**
- Badge : "COMMENT ÇA MARCHE" 12px uppercase bold `#22D3EE`
- Titre : "3 minutes pour activer votre radar IA." — 36px Bold white

**3 étapes** (grille 3 colonnes, gap 32px) :

| # | Titre | Description |
|---|-------|-------------|
| 01 | Donnez le nom de votre entreprise | "Notre agent IA explore le web pour comprendre votre activité, vos clients, vos concurrents. Tout est automatique." |
| 02 | Ajoutez vos entreprises cibles | "Quels prospects, concurrents ou partenaires voulez-vous surveiller ? Ajoutez-les en un clic." |
| 03 | Recevez des opportunités chaque matin | "L'agent scanne quotidiennement vos cibles et le web marocain. Vous vous réveillez avec les bons signaux." |

Chaque étape : cercle 80px border 2px couleur (primary/secondary/tertiary), numéro 30px Bold, hover scale 1.1, titre 20px Semibold, description 15px `#A1A1AA`
Connecteur horizontal entre les cercles (desktop uniquement) : trait gradient 2px `#27272A`

---

### 5.5 Les signaux détectés

**Fond :** `#0A0A0B`

**Contenu :**
- Badge : "SIGNAUX BUSINESS" 12px uppercase bold `#A855F7`
- Titre : "9 types de signaux détectés automatiquement." — 36px Bold white
- Sous-titre : "Notre agent IA identifie ces événements chez vos cibles et dans l'actualité marocaine." — 16px `#A1A1AA`

**Grille 9 signaux** (3 colonnes desktop, 2 tablette, 1 mobile, gap 16px) :

| Signal | Titre |
|--------|-------|
| LEVEE_FONDS | Levées de fonds |
| NOMINATION | Nominations |
| RECRUTEMENT | Recrutements |
| OUVERTURE | Ouvertures |
| EVENEMENT | Événements |
| FUSION_ACQUISITION | Fusions-Acquisitions |
| LANCEMENT_PRODUIT | Lancements produits |
| APPEL_OFFRES | Appels d'offres |
| RECOMPENSE | Récompenses |

Cards : bg `#18181B`, hover bg `#27272A`, radius 12px, padding 24px, barre couleur en bas (12px width → full width au hover)

**3 floating signal cards** (sous la grille, espacement 32px) :
- "LEVÉE DE FONDS" — "Chari Maroc • 15M MAD"
- "NOMINATION" — "Nouveau CTO chez Inwi"
- "RECRUTEMENT" — "12 postes ouverts • CDG"
- Style glass : bg `#201F20` 70%, backdrop-blur, border white 10%, radius 12px, animation float translateY ±6px 3s infinite (chaque card décalée 1s)

---

### 5.6 Sources surveillées

**Fond :** border-y white 5%

- Titre : "L'agent surveille les sources qui comptent." — 12px uppercase bold `#71717A`, tracking wide
- Logos : Médias24, L'Économiste, Le Matin, La Vie Éco, Challenge — 24px Bold `#71717A`, flex row centré, gap 48px, grayscale, hover grayscale-0

---

### 5.7 Accès anticipé (remplace Pricing)

**Fond :** `#0A0A0B`, cercle flou primary 10% top-right

**Contenu :**
- Titre : "Soyez parmi les premiers." — 36px Bold white
- Sous-titre : "Inscrivez-vous pour un accès prioritaire au lancement." — 16px `#A1A1AA`

**Card centrée** (max-width 480px, bg `#18181B`, border `#3B82F6` 20%, radius 16px, padding 40px, shadow) :
- Icône Rocket 32px `#3B82F6` centré en haut
- Titre card : "Accès anticipé" — 24px Bold white
- Description : "Recevez une invitation dès le lancement et bénéficiez d'un tarif early-adopter exclusif." — 14px `#A1A1AA`
- **Formulaire** (espacement 24px) :
  - Input email : pleine largeur, h 48px, bg `#27272A`, border `#3F3F46`, radius 8px, placeholder "votre@email.com", icône Mail
  - Bouton : pleine largeur, h 48px, bg `#1E40AF`, "Rejoindre la liste d'attente"
- **Social proof** (espacement 16px) : "🟢 127 professionnels déjà inscrits" — 14px `#10B981` (nombre statique pour le moment)
- **Note** : "Nous respectons votre vie privée. Pas de spam." — 12px `#71717A`

**État succès** (remplace le formulaire après soumission) :
- Icône CheckCircle 32px `#10B981`
- "Vous êtes sur la liste !" — 20px Bold white
- "Nous vous enverrons une invitation dès le lancement." — 14px `#A1A1AA`

**État erreur** :
- Email invalide : bordure rouge + message "Format d'email invalide"
- Email déjà inscrit : "Cet email est déjà sur la liste d'attente."

---

### 5.8 CTA final + Footer

**CTA final :**
- Card bg `#27272A`, border white 5%, radius 24px, padding 48px, centré
- Titre : "Votre première veille démarre dans 3 minutes." — 40px Bold white
- Sous-titre : "Rejoignez 127+ professionnels B2B qui attendent le lancement." — 18px `#A1A1AA`
- Bouton : "Rejoindre la liste d'attente" — bg white, text black, h 52px, Bold, hover bg white 90%
- Barre gradient `#8B5CF6` → `#22D3EE`, height 2px, opacité 40%, espacement 48px après

**Footer :**
- Layout 4 colonnes (logo + Produit + Légal + Social), text 12px `#A1A1AA`
- Logo : "AI B2B Prospector" + "Veille commerciale IA pour le marché marocain."
- Produit : "Fonctionnalités"
- Légal : "Confidentialité", "Conditions"
- Social : "LinkedIn", "Twitter"
- Copyright : "© 2026 AI B2B Prospector. Tous droits réservés."

---

## 6. Server Action — Collecte emails via Resend Audiences

Pas de modèle Prisma, pas de table en BDD. Les emails de la liste d'attente sont stockés directement dans **Resend Audiences** — le service qu'on utilise déjà pour les emails transactionnels. Le jour du lancement, on envoie un broadcast à toute l'audience depuis le dashboard Resend.

```typescript
// src/actions/waitlist.ts

import { Resend } from 'resend';

const resend = new Resend(process.env.RESEND_API_KEY);

export async function joinWaitlistAction(input: { email: string }): Promise<{ success: boolean; error?: string }> {
  // 1. Valider email (Zod)
  const parsed = waitlistSchema.safeParse(input);
  if (!parsed.success) {
    return { success: false, error: "Format d'email invalide" };
  }

  try {
    // 2. Ajouter le contact dans l'audience Resend "waitlist"
    await resend.contacts.create({
      email: parsed.data.email,
      audienceId: process.env.RESEND_WAITLIST_AUDIENCE_ID!,
    });

    return { success: true };
  } catch (error: any) {
    // 3. Si email déjà dans l'audience → Resend retourne une erreur
    if (error?.message?.includes('already exists')) {
      return { success: false, error: "Cet email est déjà sur la liste d'attente." };
    }
    return { success: false, error: "Une erreur est survenue. Réessayez." };
  }
}
```

```typescript
// src/lib/validations/waitlist.ts

import { z } from 'zod';

export const waitlistSchema = z.object({
  email: z.string().email("Format d'email invalide").toLowerCase(),
});
```

**Pourquoi Resend Audiences et pas Neon :**
- Zéro modèle Prisma, zéro migration, zéro maintenance
- Resend gère la déduplication automatiquement
- Le jour du lancement : un broadcast depuis le dashboard Resend → email de masse à toute la liste
- La waitlist est une feature temporaire qui disparaîtra — pas besoin de la mettre dans la BDD applicative

---

## 7. Composants réutilisables

| # | Composant | Fichier |
|---|-----------|---------|
| 1 | LandingNav | `components/landing/landing-nav.tsx` |
| 2 | HeroSection | `components/landing/hero-section.tsx` |
| 3 | ProblemSection | `components/landing/problem-section.tsx` |
| 4 | HowItWorksSection | `components/landing/how-it-works-section.tsx` |
| 5 | SignalsSection | `components/landing/signals-section.tsx` |
| 6 | FloatingSignalCards | `components/landing/floating-signal-cards.tsx` |
| 7 | SourcesSection | `components/landing/sources-section.tsx` |
| 8 | EarlyAccessSection | `components/landing/early-access-section.tsx` |
| 9 | CTASection | `components/landing/cta-section.tsx` |
| 10 | LandingFooter | `components/landing/landing-footer.tsx` |
| 11 | SectionBadge | `components/landing/section-badge.tsx` |

---

## 8. Arborescence fichiers

```
src/
├── app/
│   └── page.tsx                              ← Landing page (route /)
├── actions/
│   └── waitlist.ts                           ← Server Action → Resend Audiences
├── lib/validations/
│   └── waitlist.ts                           ← Schema Zod email
├── components/landing/
│   ├── landing-nav.tsx
│   ├── hero-section.tsx
│   ├── problem-section.tsx
│   ├── how-it-works-section.tsx
│   ├── signals-section.tsx
│   ├── floating-signal-cards.tsx
│   ├── sources-section.tsx
│   ├── early-access-section.tsx
│   ├── cta-section.tsx
│   ├── landing-footer.tsx
│   └── section-badge.tsx
└── .env                                      ← Ajouter RESEND_WAITLIST_AUDIENCE_ID
```

---

## 9. Animations

| Élément | Animation |
|---------|-----------|
| Nav | Transparent → glassmorphism au scroll (> 50px) |
| Hero badge | Fade-in + translateY -10px→0 (400ms) |
| Hero titre | Fade-in + translateY 10px→0 (500ms, delay 200ms) |
| Hero CTAs | Fade-in (400ms, delay 600ms) |
| Screenshot placeholder | Scale 0.98→1 (500ms, delay 800ms) |
| Pain cards | Staggered fade-in au scroll (IntersectionObserver, 200ms entre chaque) |
| Étapes | Staggered fade-in au scroll, connecteurs width 0→100% |
| Signal cards | Staggered fade-in au scroll (100ms entre chaque) |
| Floating cards | Float translateY ±6px (3s infinite, décalé 1s) |
| Accès anticipé card | Scale 0.95→1 au scroll (400ms) |
| CTA final | Fade-in au scroll |
| État succès formulaire | Scale 0→1 (300ms spring) sur l'icône check |

Toutes les animations au scroll utilisent **IntersectionObserver** ou motion.dev `useInView`, threshold 0.2.

---

## 10. Responsive

| Breakpoint | Comportement |
|-----------|-------------|
| Desktop ≥1280px | Max-width 1200px, grilles 3 col, titre hero 56px |
| Tablette 768-1279px | Grilles 2 col, titre hero 44px, espacement sections 64px |
| Mobile <768px | 1 col, titre hero 36px, nav hamburger, CTAs empilés, floating cards masquées, espacement 48px |

---

## 11. SEO & Meta

```typescript
export const metadata = {
  title: "AI B2B Prospector — Veille commerciale IA pour le marché marocain",
  description: "Agent IA qui surveille vos entreprises cibles au Maroc et détecte les opportunités B2B — levées de fonds, nominations, ouvertures, événements.",
  openGraph: {
    title: "AI B2B Prospector — Anticipez chaque opportunité B2B au Maroc",
    description: "Notre agent IA surveille le web marocain pour vous.",
    type: "website",
    locale: "fr_MA",
  },
};
```

---

## 12. Sécurité

| Aspect | Mesure |
|--------|--------|
| Formulaire email | Validation Zod côté serveur |
| Rate limiting | 3 inscriptions/minute par IP (Upstash) |
| Spam | Pas de CAPTCHA MVP — rate limiting suffit |
| Données | Email stocké dans Resend Audiences, pas en BDD |
| Page publique | Pas d'auth, pas de middleware |

---

## 13. Critères d'acceptation

### 13.1 Navigation
- [ ] Sticky top avec glassmorphism au scroll
- [ ] Logo "AI B2B Prospector" wordmark
- [ ] Liens scroll-to-section fonctionnels
- [ ] "Se connecter" → `/login`
- [ ] "Rejoindre la liste d'attente" scroll vers section Accès anticipé
- [ ] Hamburger menu sur mobile

### 13.2 Hero
- [ ] Badge "Propulsé par Agent IA" avec Sparkles violet
- [ ] Titre avec gradient violet→cyan sur "opportunité B2B"
- [ ] CTA "Rejoindre la liste d'attente" scroll vers formulaire
- [ ] CTA "En savoir plus" scroll vers "Comment ça marche"
- [ ] Note "Lancement prévu Q2 2026"
- [ ] Screenshot placeholder avec perspective
- [ ] Cercles flous décoratifs

### 13.3 Le problème
- [ ] 3 pain cards avec bonnes icônes et couleurs
- [ ] Hover border-bottom rouge
- [ ] Responsive 3→1 col

### 13.4 Comment ça marche
- [ ] 3 étapes numérotées 01/02/03
- [ ] Connecteurs entre cercles (desktop)
- [ ] Cercles hover scale
- [ ] Responsive 3→1 col

### 13.5 Signaux
- [ ] 9 cards avec les bons titres
- [ ] Barre couleur qui s'étend au hover
- [ ] 3 floating cards avec animation float
- [ ] Exemples marocains (Chari, Inwi, CDG)

### 13.6 Sources
- [ ] 5 noms de presse (Médias24, L'Économiste, Le Matin, La Vie Éco, Challenge)
- [ ] Grayscale → couleur au hover

### 13.7 Accès anticipé
- [ ] Formulaire email fonctionnel
- [ ] Validation Zod (format email)
- [ ] État succès après inscription (icône check + message)
- [ ] État erreur (email invalide, email déjà inscrit)
- [ ] Social proof "127 professionnels déjà inscrits"
- [ ] Email stocké dans Resend Audiences (pas en BDD)

### 13.8 CTA final + Footer
- [ ] Titre "Votre première veille démarre dans 3 minutes."
- [ ] Bouton blanc sur fond sombre
- [ ] Barre gradient décorative
- [ ] Footer 4 colonnes
- [ ] Copyright "© 2026 AI B2B Prospector"
- [ ] Tous les liens fonctionnels

### 13.9 Qualité technique
- [ ] TypeScript strict : 0 erreurs
- [ ] Animations au scroll (IntersectionObserver)
- [ ] Scroll smooth entre sections
- [ ] Responsive complet (desktop/tablette/mobile)
- [ ] Performance : lazy loading images, pas de JS blocking
- [ ] SEO meta tags correctes
- [ ] Page publique sans auth

---

## 14. Hors scope

| Élément | Raison | Prévu en |
|---------|--------|----------|
| Section Pricing | Pré-lancement, pas de prix affiché | Lancement |
| Vidéo demo | Trop tôt en MVP | Post-lancement |
| Blog | Hors scope MVP | V2 |
| Chatbot | Hors scope | V2 |
| Email de confirmation inscription liste d'attente | Optionnel MVP | V1.1 |

---

## 15. Références

- **PRD** : `PRD-AI-B2B-Prospector-v1.0.md` — §1 (Contexte), §2 (Vision), §1.5 (Marché cible)
- **Maquettes** : `designs/landing-page/` — Code HTML + image
- **Charte graphique** : `CHARTE_GRAPHIQUE_B2B_PROSPECTOR_DP.pdf`
- **User Stories** : `USER-STORIES-Landing-Page.md`
- **Prompt maquette** : `PROMPT-BLOC-LANDING-PAGE.md` + `PROMPT-AMELIORATION-LANDING-PAGE.md`