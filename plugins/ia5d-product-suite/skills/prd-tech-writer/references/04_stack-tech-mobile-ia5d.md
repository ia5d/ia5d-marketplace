# Stack Mobile — IA5D Consulting

> Stack Senior-Level pour applications mobiles iOS + Android cross-platform.
> Basée sur la stack validée React Native + Expo avec architecture client-serveur moderne.
> Toute déviation doit être justifiée dans le PRD.

---

## Architecture globale

```
📱 React Native (Expo)          🖥️ Backend API (séparé)
├── Expo Router (Navigation)     ├── Next.js API Routes (JS)
├── Tamagui + NativeWind (UI)    │   ou FastAPI (Python)
├── React Query (Cache API)      │   ou ASP.NET Core (.NET)
├── Zustand (State global)       ├── PostgreSQL
├── Auth0 SDK (Auth mobile)      ├── Redis (Cache)
├── Expo Notifications           └── Services externes
└── API Calls → Backend
```

---

## Frontend Mobile — React Native + Expo

### Framework & Navigation

| Outil | Version | Rôle | Pourquoi |
|-------|---------|------|----------|
| **React Native** | Latest stable+ | Framework mobile cross-platform | iOS + Android depuis un seul codebase — écosystème JS riche |
| **Expo** | Latest stable | Toolchain React Native | EAS Build/Submit/Update, hot reload, zero config natif |
| **TypeScript** | Latest stable | Typage strict | `strict: true` obligatoire — standard pour apps professionnelles |
| **Expo Router** | 4+ | Navigation file-based | Même paradigme qu'App Router Next.js, deep linking automatique, type-safe |

### UI & Styling

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **NativeWind** | Latest stable | Tailwind CSS pour React Native | Cohérence avec les projets web IA5D, styling rapide |
| **Tamagui** | Latest stable | Design system cross-platform | Ultra-performant, composants modernes, animations natives fluides |
| **React Native Reanimated** | Latest stable | Animations performantes | Animations natives (pas JS thread) |
| **Lucide Icons** | Latest stable | Icônes | Collection moderne, optimisée mobile, tree-shaking |

### State Management & Data

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Zustand** | Latest stable | State global | Minimaliste, pas de boilerplate, API ultra-simple, parfait React Native |
| **TanStack Query** | Latest stable | Cache API + state serveur | Cache automatique, refetch, optimistic updates, offline-first possible |
| **MMKV** | Latest stable | Storage local persistant | 5x plus rapide qu'AsyncStorage — obligatoire, jamais AsyncStorage |

### Formulaires & Validation

| Outil | Version | Rôle |
|-------|---------|------|
| **React Hook Form** | Latest stable | Gestion formulaires |
| **Zod** | Latest stable | Validation schemas |

### Authentification

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Auth0 SDK (React Native)** | Latest | Auth mobile complète | OAuth2/OIDC, social login (Google, Apple, Facebook), MFA, RGPD, refresh tokens |
| **Expo SecureStore** | Native | Stockage sécurisé tokens | Équivalent Keychain iOS / Keystore Android |
| **Expo AuthSession** | Native | OAuth flows | Alternative si backend Better Auth ou FastAPI-Users |

### Notifications Push

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Expo Notifications** | Native | Push iOS + Android | Intégré Expo, gestion unifiée, notifications locales et push |
| **Firebase FCM** | Latest | Backend notifications | Backend → FCM → Expo → Devices, gratuit Google |

### Charts & Internationalisation

| Outil | Version | Rôle |
|-------|---------|------|
| **Victory Native** | Latest stable | Graphiques et dashboards — stable, performant mobile, animations fluides |
| **react-intl-universal** | Latest | i18n multi-langues — formatage dates/nombres, pluralisation |

### Médias & Fichiers

| Outil | Version | Rôle |
|-------|---------|------|
| **Expo Image Picker** | Native | Sélection photos/vidéos |
| **Expo Camera** | Native | Accès caméra |
| **Expo FileSystem** | Native | Gestion fichiers locaux |
| **AWS S3 / Cloudflare R2** | Latest | Upload fichiers vers le cloud |

### Temps réel

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Pusher** | Latest | WebSockets temps réel | Simple, scalable, latence faible, SDK React Native + Backend |
| **Supabase Realtime** | Latest | Alternative Pusher | Si le projet utilise déjà Supabase |

---

## Backend recommandé selon le projet

| Type de projet | Backend | Note |
|---------------|---------|------|
| **SaaS / App complexe (JS)** | Next.js 15 + Better Auth Latest stable | Stack IA5D standard |
| **SaaS / App IA-heavy (Python)** | FastAPI Latest stable + FastAPI-Users | Stack IA5D Python |
| **App enterprise** | ASP.NET Core (.NET 8) + Entity Framework | Performance extrême, sécurité enterprise |
| **App simple / CRUD** | Supabase | PostgreSQL + Auth + Storage intégré, zéro backend custom |
| **App temps réel** | Supabase Realtime ou Pusher | Selon complexité |

---

## Infrastructure & Déploiement

| Étape | Outil | Coût/mois | Note |
|-------|-------|-----------|------|
| **Build iOS + Android** | Expo EAS Build | ~$29-99 | Cloud builds — pas besoin de Mac pour iOS |
| **Publication stores** | Expo EAS Submit | Inclus EAS | Automatise App Store + Play Store |
| **OTA Updates** | Expo EAS Update | Inclus EAS | Mises à jour sans passer par les stores |
| **CI/CD** | GitHub Actions | ~$0 | Tests auto, build, deploy, gratuit projets publics |
| **Monitoring erreurs** | Sentry (React Native) | ~$0 | Crashes, stack traces, context utilisateur |
| **Analytics mobile** | AppCenter (Microsoft) | ~$0 | Crash analytics + analytics comportement |
| **Analytics avancés** | Mixpanel | Freemium | Funnels, cohortes, A/B testing |
| **Monitoring uptime** | UptimeRobot | ~$0 | Vérification 24/7 que l'API répond, alertes |

---

## Principes d'architecture validés

| Principe | Règle |
|----------|-------|
| **Expo Managed Workflow** | Rester en Expo Managed sauf besoin natif spécifique non couvrable |
| **Expo Router obligatoire** | Navigation file-based — cohérence avec Next.js, plus de Stack/Tab manuels |
| **MMKV > AsyncStorage** | Toujours — 5x plus rapide |
| **API first** | L'app mobile est un client — toute logique métier vit dans l'API backend |
| **TypeScript strict** | Zéro `any`, typage complet des routes Expo Router |
| **EAS obligatoire** | Jamais de build local pour la production — EAS Build uniquement |
| **Auth0 pour mobile** | Ne pas réinventer l'auth mobile — sécurité garantie, social login, MFA |

**Comparaison avec alternatives :**

| Choix retenu | Alternative | Raison du choix |
|-------------|-------------|-----------------|
| React Native + Expo | Flutter | Écosystème JS plus riche, Expo EAS, partage code avec web |
| Auth0 | Auth maison | Sécurité garantie, ne pas réinventer |
| AWS S3 | Stockage serveur | Scalabilité, CDN global |
| Pusher | SignalR | Scalabilité pour grosses charges mobile |
| Expo EAS | Fastlane | Automatisation complète cloud, pas besoin Mac |

---

## Structure type d'un projet Expo IA5D

```
.
├── app/
│   ├── (auth)/              ← Écrans publics (login, register)
│   ├── (tabs)/              ← Navigation principale
│   │   ├── index.tsx
│   │   ├── explore.tsx
│   │   └── profile.tsx
│   └── _layout.tsx
├── components/
│   ├── ui/                  ← Composants Tamagui/NativeWind
│   └── [feature]/
├── lib/
│   ├── api.ts               ← Client HTTP + endpoints
│   ├── store/               ← Zustand stores
│   └── [feature]/
├── assets/
│   ├── fonts/
│   └── images/
├── app.json
├── eas.json                 ← Config EAS Build/Submit
└── tsconfig.json
```

---

## Variables d'environnement standard (Expo)

```bash
# Préfixe EXPO_PUBLIC_ pour variables exposées côté client
EXPO_PUBLIC_API_URL=https://api.monapp.com
EXPO_PUBLIC_APP_ENV=production

# Variables privées — EAS Secrets uniquement, jamais dans le code
SENTRY_DSN=...
AUTH0_DOMAIN=...
AUTH0_CLIENT_ID=...
```

---

## Estimation des coûts mensuels (référence MVP)

| Service | Plan | Coût/mois |
|---------|------|-----------|
| Expo EAS | Basic ou Production | ~$29-99 |
| Sentry | Free | ~$0 |
| AppCenter | Free | ~$0 |
| UptimeRobot | Free | ~$0 |
| Backend (voir stack web) | Variable | ~$39-89 |
| **TOTAL infrastructure mobile** | | **~$29-99/mois** (hors backend) |
