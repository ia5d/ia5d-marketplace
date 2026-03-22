# SPEC — Sprint 01 : Authentification

**Projet :** AI B2B Prospector
**Version :** 1.0
**Priorité :** 🔴 Critique
**Responsable spec :** Karamo Sylla — IA5D Consulting
**Responsable implémentation :** Claude Code
**Date :** Mars 2026

---

## 1. Objectif

Implémenter un système d'authentification complet et sécurisé avec Better Auth + Google OAuth : inscription, connexion, déconnexion, récupération de mot de passe, réinitialisation par token, vérification email non bloquante, protection des routes, et gestion des sessions. L'utilisateur doit pouvoir créer un compte (email/password ou Google), se connecter, et être redirigé vers la bonne destination selon son état (connecté/non connecté, onboarding complété/non complété).

---

## 2. User Stories (résumé)

| # | En tant que... | Je veux... | Afin de... |
|---|----------------|-----------|-----------|
| US-01 | Visiteur | m'inscrire avec email/password ou Google OAuth | créer un compte et accéder à la plateforme |
| US-02 | Visiteur | me connecter avec email/password ou Google | retrouver mon espace personnalisé |
| US-03 | Utilisateur connecté | me déconnecter | sécuriser mon compte quand je quitte |
| US-04 | Visiteur | demander un lien de réinitialisation de mot de passe | récupérer l'accès à mon compte |
| US-05 | Visiteur | réinitialiser mon mot de passe via le lien reçu par email | choisir un nouveau mot de passe |
| US-06 | Visiteur | être redirigé vers /login si j'accède à une page protégée | comprendre que je dois me connecter |
| US-07 | Utilisateur connecté | être redirigé vers /dashboard si j'accède à /login ou /register | ne pas voir des pages inutiles |
| US-08 | Nouvel inscrit | être redirigé vers /onboarding après inscription | compléter mon profil business |
| US-09 | Utilisateur | voir une banderole de vérification email dans le dashboard | sécuriser mon compte sans être bloqué |
| US-10 | Utilisateur | recevoir un email de vérification à l'inscription | confirmer que mon email est valide |

Le cahier de User Stories détaillé est dans le document compagnon `USER-STORIES-Sprint01-Authentification.md`.

---

## 3. Écrans concernés

| # | Écran | Route | Auth | Design |
|---|-------|-------|------|--------|
| 1 | Inscription | `/register` | Non | Split layout : formulaire (50%) + branding (50%) — Dark Premium |
| 2 | Connexion | `/login` | Non | Split layout identique |
| 3 | Mot de passe oublié | `/forgot-password` | Non | Card centrée sur fond `#0A0A0B` |
| 4 | Réinitialisation | `/reset-password` | Token URL | Card centrée sur fond `#0A0A0B` |

Le design suit la charte graphique **Dark Premium** : fond `#0A0A0B`, surfaces `#18181B`, primary `#1E40AF`, accent violet `#A855F7`, accent cyan `#22D3EE`, police Space Grotesk, icônes Lucide Icons outline 1.5px.

**Persona principal :** Youssef Ghalem — Fondateur de Miratti Bags (maroquinerie de luxe contemporaine, Casablanca/Fès, distribution internationale).

Les maquettes de référence (code HTML + images) sont dans le dossier `designs/sprint-01-auth/`. Chaque écran a son sous-dossier contenant le fichier HTML et la capture d'écran correspondante :

```
designs/
└── sprint-01-auth/
    ├── login/
    │   ├── login.html
    │   └── login.png
    ├── register/
    │   ├── register.html
    │   └── register.png
    ├── forgot-password/
    │   ├── forgot-password.html
    │   └── forgot-password.png
    └── reset-password/
        ├── reset-password.html
        └── reset-password.png
```

---

## 4. Livrables techniques

| # | Livrable | Fichier(s) | Description |
|---|----------|-----------|-------------|
| 4.1 | Configuration Better Auth | `src/lib/auth/auth.ts` | Setup complet : email/password + Google OAuth + reset password + email verification |
| 4.2 | Client Auth browser | `src/lib/auth/auth-client.ts` | Instance client Better Auth pour les composants React |
| 4.3 | Helpers session serveur | `src/lib/auth/session.ts` | `getSession()`, `requireAuth()`, `requireGuest()` côté serveur |
| 4.4 | Page Inscription | `src/app/(auth)/register/page.tsx` | Formulaire complet : nom, email, mot de passe, Google OAuth |
| 4.5 | Page Connexion | `src/app/(auth)/login/page.tsx` | Formulaire complet + redirections conditionnelles |
| 4.6 | Page Mot de passe oublié | `src/app/(auth)/forgot-password/page.tsx` | Formulaire email + état succès |
| 4.7 | Page Réinitialisation | `src/app/(auth)/reset-password/page.tsx` | Formulaire nouveau mdp avec token + états succès/erreur |
| 4.8 | Layout Auth | `src/app/(auth)/layout.tsx` | Split layout Dark Premium (formulaire + branding panel) |
| 4.9 | Middleware | `src/middleware.ts` | Routes protégées, redirections, logique onboarding |
| 4.10 | Server Actions auth | `src/actions/auth.ts` | Actions : register, login, forgot-password, reset-password, resend-verification |
| 4.11 | Validations Zod | `src/lib/validations/auth.ts` | Schemas : registerSchema, loginSchema, forgotPasswordSchema, resetPasswordSchema |
| 4.12 | Template email reset | `src/emails/reset-password.tsx` | Email React Email pour réinitialisation |
| 4.13 | Template email verify | `src/emails/verify-email.tsx` | Email React Email pour vérification |
| 4.14 | Composants auth | `src/components/auth/` | 7 composants réutilisables (voir §6) |
| 4.15 | Migration Prisma | `prisma/schema.prisma` | Tables User (avec google_id, email_verified) — Better Auth gère ses propres tables |

---

## 5. Comportements attendus

### 5.1 Page Inscription (`/register`)

**Layout :** Split — gauche formulaire (50%), droite branding panel (50%). Mobile : formulaire seul.

**Champs du formulaire :**

| Champ | Type | Obligatoire | Validation | Icône Lucide |
|-------|------|-------------|------------|-------------|
| Nom complet | Text | ✅ | Min 2 caractères | User |
| Email | Email | ✅ | Format email valide, unicité vérifiée | Mail |
| Mot de passe | Password | ✅ | Min 8 car., 1 majuscule, 1 chiffre | Lock |

**Éléments UI :**

- Bouton **Google OAuth** en haut (pleine largeur) : "S'inscrire avec Google" — bg `#27272A`, border `#3F3F46`, icône Google à gauche
- **Divider** "ou" entre Google et le formulaire email
- Toggle **visibilité mot de passe** (icône Eye/EyeOff)
- **Indicateur de force** du mot de passe : barre 4 segments (rouge → orange → jaune → vert) + texte "Min. 8 caractères, 1 majuscule, 1 chiffre"
- **Bouton Primary** pleine largeur : "Créer mon compte" — bg `#1E40AF`, height 44px, radius 8px
- **Texte légal** (caption 12px, `#71717A`) : "En créant un compte, vous acceptez nos Conditions d'utilisation"
- **Lien** : "Déjà un compte ? Se connecter" → `/login`

**Branding panel (droite) :**

- Fond dégradé sombre `#0A0A0B` → subtil violet en bas à droite
- Texte centré : "Ne ratez plus aucune" (white) + "opportunité B2B." (cyan `#22D3EE`)
- Sous-texte : "L'agent IA qui surveille le marché marocain pour vous." (`#71717A`)
- 3 badges flottants décoratifs avec animation float (LEVEE_FONDS violet, NOMINATION bleu, RECRUTEMENT vert)
- Barre décorative en bas : gradient `#8B5CF6` → `#22D3EE`

**Comportements :**

| Événement | Comportement |
|-----------|-------------|
| Google OAuth clic | Redirect vers Google → callback → création compte → auto-login → redirect `/onboarding` |
| Soumission valide (email) | Création compte Better Auth → envoi email vérification → auto-login → redirect `/onboarding` |
| Email déjà existant | Message erreur inline : "Cet email est déjà utilisé." + lien "Se connecter ?" |
| Mot de passe trop faible | Critères non remplis affichés en temps réel sous l'indicateur de force |
| Erreur serveur | Toast erreur : "Une erreur est survenue. Veuillez réessayer." |
| Loading | Bouton disabled + spinner + texte "Création en cours..." |

**Validation temps réel :**

- Nom : validation au blur → check vert si ≥ 2 caractères
- Email : validation au blur → check vert si format valide
- Mot de passe : indicateur de force mis à jour à chaque keystroke

### 5.2 Page Connexion (`/login`)

**Layout :** Identique à register (split layout).

**Champs :**

| Champ | Type | Obligatoire | Validation | Icône |
|-------|------|-------------|------------|-------|
| Email | Email | ✅ | Format email valide | Mail |
| Mot de passe | Password | ✅ | Non vide | Lock |

**Éléments UI :**

- Bouton **Google OAuth** : "Continuer avec Google"
- **Divider** "ou"
- Toggle **visibilité mot de passe**
- Lien **"Mot de passe oublié ?"** aligné à droite sous le champ mdp — `#3B82F6`, caption 12px
- **Bouton Primary** : "Se connecter"
- **Lien** : "Pas encore de compte ? Créer un compte" → `/register`

**Branding panel :**

- Texte : "Chaque opportunité visible." (white) + "Aucune ignorée." (violet `#A855F7`)
- Sous-texte : "Agent IA de veille commerciale pour le marché marocain."

**Comportements :**

| Événement | Comportement |
|-----------|-------------|
| Identifiants corrects + onboarding fait | Login → redirect `/dashboard` |
| Identifiants corrects + onboarding PAS fait | Login → redirect `/onboarding` |
| Identifiants corrects + `callbackUrl` dans l'URL | Login → redirect vers `callbackUrl` |
| Identifiants incorrects | Message erreur : "Email ou mot de passe incorrect" (ne jamais révéler lequel est faux) |
| Google OAuth (compte existe) | Redirect Google → callback → login → redirect selon état onboarding |
| Google OAuth (aucun compte) | Redirect Google → callback → **création compte automatique** (nom + email Google, `email_verified = true`) → auto-login → redirect `/onboarding` |
| Loading | Bouton disabled + spinner + "Connexion en cours..." |

### 5.3 Page Mot de passe oublié (`/forgot-password`)

**Layout :** Card centrée sur fond `#0A0A0B`. Pas de split layout.

**Contenu :**

- Card : bg `#18181B`, border `#27272A`, radius 16px, padding 32px, max-width 420px
- Icône en haut : cercle 64px bg `#27272A` avec icône KeyRound `#A855F7` (24px)
- Titre : "Mot de passe oublié ?" (H2, 28px, Semibold, white)
- Sous-titre : "Entrez votre email, nous vous enverrons un lien de réinitialisation." (Body, `#D4D4D8`)
- Champ Email + Bouton Primary "Envoyer le lien"
- Lien retour : icône ArrowLeft + "Retour à la connexion" → `/login`

**État succès (après envoi) :**

- Remplacer le formulaire par :
  - Icône : cercle bg `#27272A` + MailCheck `#10B981`
  - Titre : "Email envoyé !"
  - Texte : "Vérifiez votre boîte de réception à **{email}**. Le lien expire dans 1 heure."
  - Bouton Secondary : "Renvoyer l'email" (disabled 60s avec countdown)
  - Lien : "Retour à la connexion"

**Sécurité :** Toujours afficher le message de succès même si l'email n'existe pas en BDD — ne jamais révéler l'existence d'un compte.

### 5.4 Page Réinitialisation (`/reset-password`)

**Accès :** Via lien email contenant un token → `/reset-password?token=xxx`

**Layout :** Card centrée (identique forgot-password).

**Contenu :**

- Icône : cercle bg `#27272A` + ShieldCheck `#22D3EE`
- Titre : "Nouveau mot de passe"
- Champ "Nouveau mot de passe" + indicateur de force
- Champ "Confirmer le mot de passe" avec validation temps réel (match/mismatch)
- Bouton Primary : "Réinitialiser le mot de passe"

**États :**

| État | Comportement |
|------|-------------|
| Token valide + soumission OK | Mot de passe mis à jour → icône CheckCircle `#10B981` + "Mot de passe modifié !" → bouton "Se connecter" → redirect `/login` après 3s |
| Token expiré/invalide | Icône AlertTriangle `#EF4444` + "Lien expiré" + "Ce lien de réinitialisation a expiré ou est invalide." → bouton "Demander un nouveau lien" → `/forgot-password` |

### 5.5 Déconnexion

| Événement | Comportement |
|-----------|-------------|
| Clic "Se déconnecter" | Appel `signOut()` → suppression session → redirect `/login` |
| Emplacement | Sidebar : icône LogOut en bas à côté du profil utilisateur |

### 5.6 Vérification email (non bloquante)

| Événement | Comportement |
|-----------|-------------|
| Inscription par email | Email de vérification envoyé automatiquement via Resend |
| Inscription par Google | `email_verified = true` automatiquement (Google gère) |
| Email non vérifié | Banderole dans le dashboard : fond `#F59E0B` 10% opacité, texte warning, bouton "Renvoyer l'email" |
| Clic lien vérification | `/verify-email?token=xxx` → `email_verified = true` → redirect `/dashboard` |
| Banderole dismiss | Bouton X pour fermer temporairement (réapparaît au refresh) |

---

## 6. Composants réutilisables

| # | Composant | Fichier | Description |
|---|-----------|---------|-------------|
| 1 | AuthLayout | `src/components/auth/auth-layout.tsx` | Split layout (formulaire 50% + branding 50%) avec responsive |
| 2 | AuthCard | `src/components/auth/auth-card.tsx` | Card centrée pour forgot/reset password |
| 3 | FormInput | `src/components/auth/form-input.tsx` | Input stylisé : label, icône gauche, message erreur, toggle eye pour password |
| 4 | PasswordStrength | `src/components/auth/password-strength.tsx` | Barre de force 4 segments + texte critères |
| 5 | GoogleOAuthButton | `src/components/auth/google-oauth-button.tsx` | Bouton Google stylisé Dark Premium |
| 6 | AuthDivider | `src/components/auth/auth-divider.tsx` | Ligne horizontale avec texte "ou" centré |
| 7 | Logo | `src/components/shared/logo.tsx` | Logo "AI B2B Prospector" — wordmark texte uniquement, pas d'icône |

---

## 7. Middleware et redirections

### 7.1 Matrice de redirections

| Situation | URL demandée | Redirection |
|-----------|-------------|-------------|
| Non connecté | `/dashboard`, `/settings`, `/notifications`, `/opportunities/*`, `/companies/*`, `/onboarding` | → `/login?callbackUrl={url}` |
| Connecté | `/login`, `/register` | → `/dashboard` |
| Connecté + onboarding PAS fait | `/dashboard`, `/settings`, `/notifications` | → `/onboarding` |
| Connecté + onboarding fait | `/onboarding` | → `/dashboard` |

### 7.2 Routes protégées

```
/dashboard, /dashboard/*
/opportunities, /opportunities/*
/companies, /companies/*
/notifications, /notifications/*
/settings, /settings/*
/onboarding
```

### 7.3 Routes publiques

```
/login
/register
/forgot-password
/reset-password
/verify-email
/api/auth/*
```

---

## 8. Templates email

### 8.1 Email de réinitialisation de mot de passe

| Propriété | Valeur |
|-----------|--------|
| Sujet | "Réinitialiser votre mot de passe — AI B2B Prospector" |
| From | "AI B2B Prospector <noreply@{domaine}>" |
| Salutation | "Bonjour {nom}," |
| Lien | `{APP_URL}/reset-password?token={token}` |
| Bouton CTA | bg `#1E40AF`, text white, radius 8px |
| Footer | "AI B2B Prospector" |

**Corps complet de l'email :**

```
Bonjour {nom},

Vous avez demandé la réinitialisation de votre mot de passe
pour votre compte AI B2B Prospector.

Cliquez sur le bouton ci-dessous pour choisir un nouveau mot de passe :

[ Réinitialiser mon mot de passe ]

Ce lien expire dans 1 heure. Passé ce délai, vous devrez
faire une nouvelle demande.

Si vous n'avez pas demandé cette réinitialisation, vous pouvez
ignorer cet email en toute sécurité. Votre mot de passe ne sera
pas modifié.

— AI B2B Prospector
```

### 8.2 Email de vérification

| Propriété | Valeur |
|-----------|--------|
| Sujet | "Vérifiez votre adresse email — AI B2B Prospector" |
| From | "AI B2B Prospector <noreply@{domaine}>" |
| Bouton CTA | "Vérifier mon email" → `{APP_URL}/verify-email?token={token}` |
| Footer | "AI B2B Prospector" |

**Corps complet de l'email :**

```
Bonjour {nom},

Bienvenue sur AI B2B Prospector !

Pour sécuriser votre compte et activer toutes les fonctionnalités,
veuillez vérifier votre adresse email en cliquant sur le bouton ci-dessous :

[ Vérifier mon email ]

Ce lien expire dans 24 heures.

Si vous n'avez pas créé de compte sur AI B2B Prospector,
ignorez simplement cet email.

— AI B2B Prospector
```

---

## 9. Schémas Zod de validation

```typescript
// src/lib/validations/auth.ts

import { z } from 'zod';

export const registerSchema = z.object({
  name: z
    .string()
    .min(2, "Le nom doit contenir au moins 2 caractères")
    .max(100, "Le nom ne peut pas dépasser 100 caractères"),
  email: z
    .string()
    .email("Format d'email invalide")
    .toLowerCase(),
  password: z
    .string()
    .min(8, "Le mot de passe doit contenir au moins 8 caractères")
    .regex(/[A-Z]/, "Le mot de passe doit contenir au moins 1 majuscule")
    .regex(/[0-9]/, "Le mot de passe doit contenir au moins 1 chiffre"),
});

export const loginSchema = z.object({
  email: z
    .string()
    .email("Format d'email invalide")
    .toLowerCase(),
  password: z
    .string()
    .min(1, "Le mot de passe est requis"),
});

export const forgotPasswordSchema = z.object({
  email: z
    .string()
    .email("Format d'email invalide")
    .toLowerCase(),
});

export const resetPasswordSchema = z.object({
  token: z.string().min(1, "Token requis"),
  password: z
    .string()
    .min(8, "Le mot de passe doit contenir au moins 8 caractères")
    .regex(/[A-Z]/, "Le mot de passe doit contenir au moins 1 majuscule")
    .regex(/[0-9]/, "Le mot de passe doit contenir au moins 1 chiffre"),
  confirmPassword: z.string(),
}).refine((data) => data.password === data.confirmPassword, {
  message: "Les mots de passe ne correspondent pas",
  path: ["confirmPassword"],
});

export type RegisterInput = z.infer<typeof registerSchema>;
export type LoginInput = z.infer<typeof loginSchema>;
export type ForgotPasswordInput = z.infer<typeof forgotPasswordSchema>;
export type ResetPasswordInput = z.infer<typeof resetPasswordSchema>;
```

---

## 10. Server Actions

```typescript
// src/actions/auth.ts — Signatures des Server Actions

// Inscription email/password
registerAction(input: RegisterInput): Promise<{ success: boolean; error?: string }>
// 1. Valider avec registerSchema
// 2. Vérifier unicité email
// 3. Créer compte via Better Auth (hash bcrypt automatique)
// 4. Envoyer email vérification via Resend
// 5. Auto-login (créer session)
// 6. Retourner { success: true }

// Connexion
loginAction(input: LoginInput): Promise<{ success: boolean; error?: string; redirectTo?: string }>
// 1. Valider avec loginSchema
// 2. Authentifier via Better Auth
// 3. Créer session
// 4. Déterminer redirectTo : callbackUrl > /onboarding (si non fait) > /dashboard
// 5. Retourner { success: true, redirectTo }

// Mot de passe oublié
forgotPasswordAction(input: ForgotPasswordInput): Promise<{ success: boolean }>
// 1. Valider email
// 2. Si email existe : générer token + envoyer email via Resend
// 3. TOUJOURS retourner { success: true } (sécurité)

// Réinitialisation
resetPasswordAction(input: ResetPasswordInput): Promise<{ success: boolean; error?: string }>
// 1. Valider token + nouveau mot de passe
// 2. Si token valide : mettre à jour le mot de passe (hash bcrypt)
// 3. Invalider le token (usage unique)
// 4. Retourner { success: true }

// Renvoi email vérification
resendVerificationAction(): Promise<{ success: boolean }>
// 1. Récupérer session
// 2. Générer nouveau token + envoyer email
// 3. Rate limit : 1 envoi / 60 secondes

// Déconnexion
logoutAction(): Promise<void>
// 1. Supprimer session Better Auth
// 2. Redirect `/login`
```

---

## 11. Sécurité

| Aspect | Mesure | Implémentation |
|--------|--------|----------------|
| Mots de passe | Hashés bcrypt | Better Auth par défaut |
| Sessions | Cookie httpOnly, secure, sameSite=lax | Better Auth par défaut |
| Durée session | 7 jours, refresh automatique | Config Better Auth |
| Rate limiting | 5 req/min sur endpoints auth | Upstash Redis ratelimit |
| Erreurs login | Message générique "Email ou mot de passe incorrect" | Ne jamais révéler si l'email existe |
| Forgot password | Toujours répondre succès | Ne jamais révéler l'existence d'un compte |
| Token reset | Usage unique, expire après 1 heure | Better Auth |
| Token verify | Usage unique, expire après 24 heures | Better Auth |
| CSRF | Protection intégrée | Better Auth |
| Brute force | Après 5 échecs : "Trop de tentatives. Réessayez dans quelques minutes." | Upstash rate limiter |
| Google OAuth | PKCE flow, state parameter | Better Auth |
| Injection SQL | Prepared statements | Prisma (par défaut) |
| XSS | Sanitisation React | Next.js (par défaut) |

---

## 12. Animations et transitions

| Élément | Animation |
|---------|-----------|
| Page auth au montage | Formulaire fade-in (opacity 0→1, 300ms ease-out) |
| Focus input | Border-color transition 150ms |
| Boutons hover | Scale 1.01 + opacity transition 150ms |
| Badges flottants (register) | Float subtil translateY ±8px, 3s infinite, ease-in-out |
| Password strength | Width transition 200ms ease des segments |
| État succès (forgot/reset) | Scale-in du cercle check (0→1, 300ms spring) |
| Toast erreur | Slide-in depuis le haut + fade-in (200ms) |

---

## 13. Responsive

| Breakpoint | Comportement |
|-----------|-------------|
| Desktop (≥1280px) | Split layout 50/50 |
| Tablette (768px-1279px) | Split layout 45/55 (formulaire plus large) |
| Mobile (<768px) | Formulaire seul pleine page, pas de branding panel, logo centré en haut, card sans max-width (padding 16px latéral) |

---

## 14. Stack imposée

| Technologie | Usage |
|-------------|-------|
| Better Auth | Auth (email/password + Google OAuth + sessions + reset + verify) |
| Next Safe Action + Zod | Server Actions type-safe |
| React Hook Form + @hookform/resolvers/zod | Formulaires côté client |
| Shadcn UI | Button, Input, Label, Card, Toast |
| React Email + Resend | Templates et envoi email |
| Tailwind CSS | Styling Dark Premium |
| Lucide Icons | Eye, EyeOff, Mail, Lock, User, KeyRound, ShieldCheck, ArrowLeft, Check, AlertTriangle, LogOut |
| Upstash Redis | Rate limiting endpoints auth |
| Motion.dev | Animations (float badges, transitions) |

---

## 15. Arborescence fichiers

```
src/
├── app/
│   ├── (auth)/
│   │   ├── layout.tsx                    ← AuthLayout (split Dark Premium)
│   │   ├── login/page.tsx
│   │   ├── register/page.tsx
│   │   ├── forgot-password/page.tsx
│   │   └── reset-password/page.tsx
│   ├── verify-email/page.tsx             ← Vérification email (route publique)
│   └── api/auth/[...all]/route.ts        ← Better Auth catch-all
│
├── actions/
│   └── auth.ts                           ← Server Actions (register, login, forgot, reset, resend, logout)
│
├── lib/
│   ├── auth/
│   │   ├── auth.ts                       ← Config Better Auth serveur
│   │   ├── auth-client.ts                ← Client Better Auth browser
│   │   └── session.ts                    ← Helpers : getSession(), requireAuth(), requireGuest()
│   └── validations/
│       └── auth.ts                       ← Schemas Zod
│
├── components/
│   ├── auth/
│   │   ├── auth-layout.tsx               ← Split layout + branding panel
│   │   ├── auth-card.tsx                 ← Card centrée (forgot/reset)
│   │   ├── form-input.tsx                ← Input avec label, icône, erreur, toggle eye
│   │   ├── password-strength.tsx         ← Indicateur force mot de passe
│   │   ├── google-oauth-button.tsx       ← Bouton Google
│   │   └── auth-divider.tsx              ← Ligne "ou"
│   └── shared/
│       └── logo.tsx                      ← Logo AI B2B Prospector
│
├── emails/
│   ├── reset-password.tsx                ← Template email réinitialisation
│   └── verify-email.tsx                  ← Template email vérification
│
└── middleware.ts                          ← Routes protégées + redirections
```

---

## 16. Variables d'environnement requises

```bash
# Auth
BETTER_AUTH_SECRET=                    # Secret pour signer les sessions (32+ chars random)
BETTER_AUTH_URL=http://localhost:3000   # URL de l'app

# Google OAuth
GOOGLE_CLIENT_ID=                      # Console Google Cloud → Identifiants OAuth
GOOGLE_CLIENT_SECRET=

# Email
RESEND_API_KEY=re-                     # Resend dashboard → API Keys

# Rate limiting
UPSTASH_REDIS_REST_URL=                # Upstash console → Redis → REST API
UPSTASH_REDIS_REST_TOKEN=

# App
NEXT_PUBLIC_APP_URL=http://localhost:3000
DATABASE_URL=postgresql://             # Neon
```

---

## 17. Critères d'acceptation

### 17.1 Inscription

- [ ] Le formulaire affiche 3 champs (nom, email, mot de passe) + bouton Google OAuth
- [ ] La validation s'exécute au blur ET à la soumission
- [ ] Le mot de passe respecte : min 8 car., 1 majuscule, 1 chiffre
- [ ] L'indicateur de force fonctionne en temps réel
- [ ] Le toggle visibilité mot de passe fonctionne
- [ ] Un compte est créé en BDD (User via Better Auth)
- [ ] Un email de vérification est envoyé via Resend
- [ ] L'utilisateur est auto-connecté après inscription
- [ ] Redirect vers `/onboarding`
- [ ] Email existant → message erreur approprié
- [ ] Google OAuth → compte créé + auto-login + redirect `/onboarding`
- [ ] Loading state : bouton disabled + spinner

### 17.2 Connexion

- [ ] Le formulaire affiche 2 champs (email, mot de passe) + bouton Google OAuth
- [ ] Identifiants corrects + onboarding fait → redirect `/dashboard`
- [ ] Identifiants corrects + onboarding PAS fait → redirect `/onboarding`
- [ ] `callbackUrl` respecté si présent dans l'URL
- [ ] Identifiants incorrects → message générique
- [ ] Google OAuth → login + redirect selon état onboarding
- [ ] Lien "Mot de passe oublié ?" → `/forgot-password`
- [ ] Lien "Pas de compte ?" → `/register`

### 17.3 Mot de passe oublié

- [ ] Soumission → message de confirmation (même si email n'existe pas)
- [ ] Si email existe : email envoyé avec lien + token via Resend
- [ ] État succès : icône check + message + bouton renvoyer (disabled 60s)
- [ ] Lien "Retour à la connexion" fonctionne

### 17.4 Réinitialisation

- [ ] Token extrait de l'URL automatiquement
- [ ] Token valide → formulaire nouveau mot de passe + confirmation
- [ ] Token invalide/expiré → message erreur + lien vers `/forgot-password`
- [ ] Soumission valide → mot de passe mis à jour → succès → redirect `/login` après 3s
- [ ] Mêmes règles de mot de passe (8 car., majuscule, chiffre)
- [ ] Confirmation doit matcher en temps réel

### 17.5 Middleware

- [ ] Routes protégées sans session → redirect `/login?callbackUrl=...`
- [ ] Routes auth avec session → redirect `/dashboard`
- [ ] Connecté sans onboarding sur `/dashboard` → redirect `/onboarding`
- [ ] `/api/auth/*` jamais bloqué par le middleware

### 17.6 Vérification email

- [ ] Email envoyé automatiquement à l'inscription (email/password)
- [ ] Google OAuth → `email_verified = true` automatiquement
- [ ] Clic lien vérification → `email_verified = true` + redirect `/dashboard`
- [ ] Banderole visible dans le dashboard si non vérifié
- [ ] Bouton "Renvoyer l'email" fonctionne (rate limited 60s)

### 17.7 Déconnexion

- [ ] Session supprimée → redirect `/login`
- [ ] Après déconnexion, `/dashboard` redirige vers `/login`

### 17.8 Emails

- [ ] Email reset arrive dans la boîte de réception
- [ ] Email verify arrive dans la boîte de réception
- [ ] Boutons CTA contiennent les bons liens avec tokens
- [ ] Design respecte la charte (bouton `#1E40AF`, fond sombre)
- [ ] Liens expirent après leur durée respective (1h reset, 24h verify)

### 17.9 Qualité technique

- [ ] TypeScript strict : 0 erreurs
- [ ] ESLint : 0 erreurs
- [ ] Tous les composants en `.tsx` avec Tailwind CSS
- [ ] Composants Shadcn UI utilisés quand applicable
- [ ] Charte graphique Dark Premium respectée (couleurs, typo, espacements)
- [ ] Desktop-first (1280px) puis adapté mobile (640px)
- [ ] Rate limiting actif sur endpoints auth (5 req/min)
- [ ] Code propre, lisible, aux standards de l'industrie
- [ ] Pas de `any` TypeScript
- [ ] Animations fluides (transform + opacity, GPU accelerated)

---

## 18. Hors scope

| Élément | Raison | Prévu en |
|---------|--------|----------|
| Contenu onboarding | Sprint 02 | Sprint 02 |
| Sidebar / Header complet | Sprint 03 | Sprint 03 |
| 2FA / MFA | Pas prévu en V1 | V2 |
| OAuth LinkedIn | Pas prévu en V1 | V2 |
| Gestion sessions actives (settings) | Sprint paramètres | Sprint 05 |
| Page onboarding (wizard) | Sprint 02 | Sprint 02 |
| Vérification email bloquante | Non bloquante par choix — banderole | — |

---

## 19. Dépendances à installer

```bash
pnpm add better-auth @better-auth/client
pnpm add resend react-email @react-email/components
pnpm add @upstash/ratelimit @upstash/redis
pnpm add next-safe-action zod
pnpm add react-hook-form @hookform/resolvers
pnpm add motion
```

---

## 20. Références

- **PRD** : `PRD-AI-B2B-Prospector-v1.0.md` — §4.2 (Inscription), §8.1 (Endpoints auth), §9 (UI/UX), §10 (Auth), §13 (Stack)
- **Maquettes** : `designs/sprint-01-auth/` — Code HTML + images des 4 écrans Dark Premium
- **Charte graphique** : `CHARTE_GRAPHIQUE_B2B_PROSPECTOR_DP.pdf` — Design system Dark Premium complet
- **User Stories** : `USER-STORIES-Sprint01-Authentification.md` — Cahier de user stories détaillé
