# PROMPT — BLOC 1 : AUTHENTIFICATION (4 écrans)
## Application : AI B2B Prospector

---

## CONTEXTE

Tu dois créer les 4 écrans d'authentification pour l'application **AI B2B Prospector** — un SaaS de veille commerciale B2B pour le marché marocain. Ces écrans sont les premiers points de contact de l'utilisateur avec le produit. Ils doivent respirer le premium, la confiance et l'intelligence artificielle.

L'application utilise **React + Next.js (App Router) + TypeScript + Tailwind CSS + Shadcn UI**. Chaque écran est un fichier `.tsx` dans `app/(auth)/`.

---

## DESIGN SYSTEM — DARK PREMIUM

### Direction Artistique
- **Positionnement :** Dark Premium — noir profond comme toile, accents lumineux comme signaux
- **Principes :** Précision, Vitesse, Confiance, Action
- **Attributs de marque :** Intelligent - Exhaustif - Rapide - Premium - Local

### Police
- **Font Family :** `Space Grotesk` (import Google Fonts)
- **Fallback :** `Inter`, system sans-serif

### Palette de couleurs

**Fond & Surfaces :**
| Token | Hex | Usage |
|-------|-----|-------|
| black | `#0A0A0B` | Fond principal de la page |
| dark | `#18181B` | Cards, conteneurs |
| medium | `#27272A` | Surfaces secondaires, inputs bg |
| light-gray | `#3F3F46` | Bordures, séparateurs |

**Primary — CTAs & Actions :**
| Token | Hex | Usage |
|-------|-----|-------|
| primary-900 | `#1E3A8A` | — |
| primary (800) | `#1E40AF` | Boutons primaires, CTAs |
| primary-light (500) | `#3B82F6` | Liens, focus rings, hover |

**Accent IA — Violet :**
| Token | Hex | Usage |
|-------|-----|-------|
| violet-600 | `#8B5CF6` | Accents IA, highlights |
| violet-500 | `#A855F7` | Badges, éléments IA |
| violet-400 | `#C084FC` | Hover, états légers |

**Accent Tech — Cyan :**
| Token | Hex | Usage |
|-------|-----|-------|
| cyan-600 | `#06B6D4` | Données, métriques |
| cyan-500 | `#22D3EE` | Accents tech |
| cyan-400 | `#67E8F9` | Highlights |

**Texte & Neutres :**
| Token | Hex | Usage |
|-------|-----|-------|
| white | `#FAFAFA` | Texte principal |
| gray-100 | `#F4F4F5` | Texte secondaire clair |
| gray-300 | `#D4D4D8` | Texte secondaire |
| gray-400 | `#A1A1AA` | Placeholders |
| gray-500 | `#71717A` | Texte désactivé |

**Sémantiques :**
| Token | Hex | Usage |
|-------|-----|-------|
| success | `#10B981` | Validations |
| warning | `#F59E0B` | Alertes |
| error | `#EF4444` | Erreurs, champs invalides |
| info | `#3B82F6` | Informations |

### Variables CSS à intégrer

```css
:root {
  /* Fond & Surfaces */
  --color-black: #0A0A0B;
  --color-dark: #18181B;
  --color-medium: #27272A;

  /* Primary (CTAs) */
  --color-primary: #1E40AF;
  --color-primary-light: #3B82F6;

  /* Accent IA */
  --color-violet: #A855F7;
  --color-violet-dark: #8B5CF6;

  /* Accent Tech */
  --color-cyan: #22D3EE;
}
```

### Typographie

| Style | Specs | Usage |
|-------|-------|-------|
| Display | 48px / Bold | — |
| Heading 1 | 36px / Bold | Titre de la page auth |
| Heading 2 | 28px / Semibold | Sous-titre |
| Heading 3 | 22px / Semibold | — |
| Body | 16px / Regular | Texte courant, labels |
| Caption | 12px / Medium | Liens, notes, erreurs |

### Icônes
- **Bibliothèque :** Lucide Icons (`lucide-react`)
- **Style :** Outline, stroke 1.5px
- **Tailles :** 16px (inline), 20px (boutons), 24px (headers)

### Espacements (base 4px)

| Token | Valeur | Usage |
|-------|--------|-------|
| space-1 | 4px | Micro-ajustements |
| space-2 | 8px | Entre éléments compacts |
| space-3 | 12px | Padding boutons, inputs |
| space-4 | 16px | Gaps standards |
| space-6 | 24px | Sections internes |
| space-8 | 32px | Entre sections |
| space-12 | 48px | Séparations majeures |

### Composants UI

**Boutons :**
- **Primary :** Background `#1E40AF`, text white, border-radius 8px, height 44px, font 16px medium, hover opacity 90%, transition 150ms
- **Secondary :** Background transparent, border 1px `#3F3F46`, text `#FAFAFA`, border-radius 8px, height 44px
- **Google OAuth :** Background `#27272A`, border 1px `#3F3F46`, text white, icône Google à gauche, border-radius 8px, height 44px

**Inputs :**
- Height 44px, background `#27272A`, border 1px `#3F3F46`, border-radius 8px, text `#FAFAFA`, placeholder `#A1A1AA`, focus: border 2px `#3B82F6`, padding 12px 16px

**Cards / Conteneurs auth :**
- Background `#18181B`, border 1px `#27272A`, border-radius 16px, padding 32px, max-width 420px, centered

---

## LES 4 ÉCRANS À GÉNÉRER

### ÉCRAN 1 — LOGIN (`/login`)

**Layout :**
- Page pleine hauteur (100vh), fond `#0A0A0B`
- Split layout : partie gauche = formulaire (50%), partie droite = illustration/branding (50%)
- Sur mobile (< 768px) : formulaire seul, pas de split

**Partie gauche — Formulaire :**
- Logo "AI B2B Prospector" en haut à gauche (texte stylisé, pas d'image) avec un petit badge violet "IA" ou une icône Sparkles violet
- Titre : "Bon retour." (H1, 36px, Bold, white)
- Sous-titre : "Connectez-vous pour accéder à vos opportunités." (Body, gray-300)
- Séparateur `space-8` (32px)
- **Bouton Google OAuth** (pleine largeur) : icône Google + "Continuer avec Google"
- **Divider** : ligne horizontale avec texte "ou" centré (gray-500)
- **Champ Email** : Label "Email professionnel", placeholder "nom@entreprise.ma", icône Mail à gauche
- **Champ Mot de passe** : Label "Mot de passe", placeholder "••••••••", icône Lock à gauche, toggle eye pour montrer/cacher
- **Lien "Mot de passe oublié ?"** aligné à droite sous le champ, couleur `#3B82F6`, caption 12px
- **Bouton Primary** (pleine largeur) : "Se connecter"
- **Texte bas de page** : "Pas encore de compte ? " + lien "Créer un compte" en `#3B82F6`

**Partie droite — Branding :**
- Fond dégradé sombre (du `#0A0A0B` vers un subtil violet/bleu en bas à droite)
- Formes géométriques subtiles (cercles, arcs) en `#27272A` avec 10-20% opacité — style futuriste discret
- Texte centré verticalement :
  - "Chaque opportunité visible." (H2, 28px, Semibold, white)
  - "Aucune ignorée." (H2, 28px, Semibold, accent violet `#A855F7`)
  - Sous-texte : "Agent IA de veille commerciale pour le marché marocain." (Body, gray-400)
- Barre décorative en bas : gradient horizontal violet `#8B5CF6` → cyan `#22D3EE` (hauteur 3px, largeur 40%)

**États :**
- **Loading** : Bouton "Se connecter" avec spinner, texte "Connexion...", disabled
- **Erreur email** : Bordure input rouge `#EF4444`, message "Format d'email invalide" en rouge sous le champ
- **Erreur auth** : Toast ou message inline au-dessus du formulaire : "Email ou mot de passe incorrect" (fond `#27272A`, bordure gauche rouge `#EF4444`)

---

### ÉCRAN 2 — REGISTER (`/register`)

**Layout :** Identique au login (split layout)

**Partie gauche — Formulaire :**
- Logo AI B2B Prospector (même style que login)
- Titre : "Commencez gratuitement." (H1, 36px, Bold, white)
- Sous-titre : "Créez votre compte et détectez vos premières opportunités." (Body, gray-300)
- Séparateur `space-8`
- **Bouton Google OAuth** (pleine largeur) : "S'inscrire avec Google"
- **Divider** : "ou"
- **Champ Nom complet** : Label "Nom complet", placeholder "Youssef Ghalem", icône User
- **Champ Email** : Label "Email professionnel", placeholder "nom@entreprise.ma", icône Mail
- **Champ Mot de passe** : Label "Mot de passe", placeholder "Min. 8 caractères", icône Lock, toggle eye
  - Sous le champ : indicateur de force du mot de passe (barre de progression 4 segments : rouge → orange → jaune → vert)
  - Texte : "Min. 8 caractères, 1 majuscule, 1 chiffre" (caption 12px, gray-500)
- **Bouton Primary** (pleine largeur) : "Créer mon compte"
- **Texte légal** (caption 12px, gray-500, centré) : "En créant un compte, vous acceptez nos " + lien "Conditions d'utilisation" + " et notre " + lien "Politique de confidentialité"
- **Texte bas de page** : "Déjà un compte ? " + lien "Se connecter" en `#3B82F6`

**Partie droite — Branding :**
- Même structure que login mais texte différent :
  - "Ne ratez plus aucune" (H2, white)
  - "opportunité B2B." (H2, accent cyan `#22D3EE`)
  - Sous-texte : "L'agent IA qui surveille le marché marocain pour vous." (Body, gray-400)
- 3 mini-badges flottants (décoratifs, animés subtils avec un léger float) :
  - Badge violet : "LEVEE_FONDS" (style badge signal)
  - Badge bleu : "NOMINATION"
  - Badge vert : "RECRUTEMENT"

**Validations temps réel :**
- Nom : min 2 caractères → check vert si valide
- Email : format valide → check vert
- Mot de passe : indicateur de force mis à jour en temps réel

**États :**
- **Loading** : "Création du compte...", spinner, disabled
- **Erreur email existant** : "Cet email est déjà utilisé. " + lien "Se connecter ?"
- **Erreur validation** : Messages rouges sous chaque champ invalide

---

### ÉCRAN 3 — FORGOT PASSWORD (`/forgot-password`)

**Layout :** Page centrée (pas de split), fond `#0A0A0B`

**Contenu :**
- Card centrée (max-width 420px, background `#18181B`, border `#27272A`, radius 16px, padding 32px)
- **Icône** en haut : cercle `#27272A` (64px) avec icône KeyRound en `#A855F7` (24px) centré
- Titre : "Mot de passe oublié ?" (H2, 28px, Semibold, white)
- Sous-titre : "Entrez votre email, nous vous enverrons un lien de réinitialisation." (Body, gray-300, centré)
- Séparateur `space-6`
- **Champ Email** : Label "Email professionnel", placeholder "nom@entreprise.ma", icône Mail
- **Bouton Primary** (pleine largeur) : "Envoyer le lien"
- **Lien retour** (centré, caption) : icône ArrowLeft + "Retour à la connexion" en `#3B82F6`

**État succès (après envoi) :**
- Remplacer le formulaire par :
  - Icône : cercle `#27272A` avec icône MailCheck en `#10B981` (vert success)
  - Titre : "Email envoyé !" (H2, white)
  - Texte : "Vérifiez votre boîte de réception à **{email}**. Le lien expire dans 1 heure." (Body, gray-300)
  - **Bouton Secondary** : "Renvoyer l'email" (disabled pendant 60 secondes, avec countdown "Renvoyer dans 58s")
  - Lien : "Retour à la connexion"

**État erreur :**
- "Aucun compte trouvé avec cet email." (message rouge inline)

---

### ÉCRAN 4 — RESET PASSWORD (`/reset-password`)

**Layout :** Page centrée (identique à forgot-password)

**Contenu :**
- Card centrée (même specs)
- **Icône** : cercle `#27272A` avec icône ShieldCheck en `#22D3EE` (cyan)
- Titre : "Nouveau mot de passe" (H2, 28px, Semibold, white)
- Sous-titre : "Choisissez un mot de passe sécurisé pour votre compte." (Body, gray-300, centré)
- Séparateur `space-6`
- **Champ Nouveau mot de passe** : Label "Nouveau mot de passe", placeholder "Min. 8 caractères", icône Lock, toggle eye
  - Indicateur de force (même composant que register)
- **Champ Confirmer mot de passe** : Label "Confirmer le mot de passe", placeholder "Retapez votre mot de passe", icône Lock, toggle eye
  - Validation temps réel : si différent → message rouge "Les mots de passe ne correspondent pas"
  - Si identique → check vert
- **Bouton Primary** (pleine largeur) : "Réinitialiser le mot de passe"

**État succès (après reset) :**
- Icône : cercle avec icône CheckCircle en `#10B981`
- Titre : "Mot de passe modifié !" (H2, white)
- Texte : "Votre mot de passe a été réinitialisé avec succès." (Body, gray-300)
- **Bouton Primary** : "Se connecter" (lien vers `/login`)

**État erreur token :**
- Icône : cercle avec icône AlertTriangle en `#EF4444`
- Titre : "Lien expiré" (H2, white)
- Texte : "Ce lien de réinitialisation a expiré ou est invalide." (Body, gray-300)
- **Bouton Primary** : "Demander un nouveau lien" (lien vers `/forgot-password`)

---

## COMPOSANTS RÉUTILISABLES À CRÉER

1. **`AuthLayout`** — Le split layout (gauche form / droite branding) avec responsive
2. **`AuthCard`** — Card centrée pour forgot/reset password
3. **`FormInput`** — Input stylisé avec label, icône, erreur, toggle eye
4. **`PasswordStrength`** — Indicateur de force (4 segments + texte)
5. **`GoogleOAuthButton`** — Bouton Google stylisé
6. **`AuthDivider`** — La ligne "ou" séparatrice
7. **`Logo`** — Le logo AI B2B Prospector (texte + badge IA)

---

## ARBORESCENCE FICHIERS

```
app/(auth)/
├── layout.tsx              ← AuthLayout (wraps all auth pages)
├── login/
│   └── page.tsx
├── register/
│   └── page.tsx
├── forgot-password/
│   └── page.tsx
└── reset-password/
    └── page.tsx

components/auth/
├── auth-layout.tsx         ← Split layout + branding panel
├── auth-card.tsx           ← Card centrée (forgot/reset)
├── form-input.tsx          ← Input avec label, icône, erreur
├── password-strength.tsx   ← Indicateur force mot de passe
├── google-oauth-button.tsx ← Bouton Google
├── auth-divider.tsx        ← Ligne "ou"
└── logo.tsx                ← Logo AI B2B Prospector
```

---

## ANIMATIONS & TRANSITIONS

- **Page transitions** : fade-in 300ms ease-out au montage du formulaire
- **Inputs** : transition border-color 150ms au focus
- **Boutons** : hover scale 1.01 + transition opacity 150ms
- **Badges flottants** (register branding) : animation float subtile (translateY ±8px, durée 3s, infinite, ease-in-out)
- **Password strength** : transition width 200ms ease des segments
- **État succès** : animation scale-in du cercle check (0 → 1, 300ms, spring)

---

## RESPONSIVE

- **Desktop (≥1280px)** : Split layout 50/50
- **Tablette (768px-1279px)** : Split layout 45/55 (formulaire légèrement plus large)
- **Mobile (<768px)** : Formulaire seul en pleine page, pas de branding panel. Logo centré en haut. Card sans max-width (padding 16px latéral)

---

## NOTES IMPORTANTES

- **TypeScript strict** : Pas de `any`, tous les types définis
- **Shadcn UI** : Utiliser les composants Shadcn (Button, Input, Label, Card) comme base et les customiser avec les tokens du design system
- **Accessibilité** : Labels liés aux inputs (htmlFor), aria-invalid sur les champs en erreur, aria-describedby pour les messages d'erreur, focus visible sur tous les éléments interactifs
- **Font import** : `Space Grotesk` via `next/font/google` dans le layout
- **Dark mode natif** : Pas de toggle light/dark — l'app est 100% dark
- **Pas de logique backend** : Juste le UI, les formulaires avec validation côté client (Zod + React Hook Form). Les actions serveur seront connectées après.
