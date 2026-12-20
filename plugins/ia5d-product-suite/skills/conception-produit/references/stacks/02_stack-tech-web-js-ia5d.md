# Stack Web JavaScript / TypeScript — IA5D Consulting

> Stack validée pour les projets web full-stack avec Next.js.
> Basée sur la "Stack Ultime 2025" — 28 outils essentiels pour créer des SaaS modernes.
> Toute déviation doit être justifiée dans le PRD (colonne "Alternative rejetée" + "Raison").

---

## Philosophie de sélection

| Critère | Description |
|---------|-------------|
| **IA-friendly** | Chaque outil doit être bien maîtrisé par les LLMs — essentiel en 2025 |
| **Popularité** | Écosystème large, bugs déjà résolus, communauté active |
| **Simplicité** | Outils éprouvés, pas de nouvelles technos instables |
| **Universalité** | Une stack pour tous les types de projets (SaaS, landing, e-commerce) |

---

## Package Manager

| Outil | Rôle | Note |
|-------|------|------|
| **pnpm** | Package manager | Obligatoire sur tous les projets web JS/TS — plus rapide que npm/yarn, économise l'espace disque |

```bash
# Installation
npm install -g pnpm

# Usage
pnpm install
pnpm add [package]
pnpm dev
pnpm build
```

---

## Frontend

| Outil | Version | Rôle | Pourquoi |
|-------|---------|------|----------|
| **React** | Latest stable | Framework UI | Plus populaire depuis 2016, plus grand écosystème, excellente maîtrise par l'IA |
| **Next.js** | Latest stable | Framework full-stack | Routing simple, Server Components, Server Actions, performance enterprise |
| **TypeScript** | Latest stable | Typage strict | `strict: true` obligatoire, zéro `any` — standard industrie |
| **Tailwind CSS** | Latest stable | Styling utilitaire | IA-friendly (juste className, pas de fichiers séparés), en forte croissance |
| **Shadcn UI** | Latest stable | Composants UI | Tu gères ton propre code, pas d'abstraction, JavaScript Rising Star 2024 |
| **Motion.dev** | Latest stable | Animations | Anciennement Framer Motion — l'outil le plus poussé pour animations |

**À éviter :** Svelte (trop de changements récents), Vue.js (version majeure récente), Bootstrap (en déclin)

---

## State Management

| Outil | Version | Rôle | Quand l'utiliser |
|-------|---------|------|-----------------|
| **Zustand** | Latest stable | State global client | State partagé entre composants — Redux à la poubelle |
| **Nuqs** | Latest stable | State URL | Filtres, pagination, paramètres partageables via URL |
| **TanStack Query** | Latest stable | State serveur | Fetch, cache, synchronisation données serveur |

---

## Formulaires & Validation

| Outil | Version | Rôle |
|-------|---------|------|
| **React Hook Form** | Latest stable | Gestion formulaires performants (conseillé par Shadcn UI) |
| **Zod** | Latest stable | Validation schemas (client + serveur) |
| **Next Safe Action** | Latest stable | Server Actions type-safe avec middleware auth/permissions et Zod |
| **Next Zod Router** | Latest stable | API Routes type-safe — validation body, params, query params |

---

## Backend & Base de données

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Prisma** | Latest stable | ORM type-safe | 71% utilisation (State of DB Survey) — taguer le schéma = requêtes parfaites avec l'IA |
| **PostgreSQL** | 17+ | Base de données SQL | 96,5% des devs, open source, extensions, performance — jamais MongoDB pour SaaS |
| **Neon** | Latest | PostgreSQL serverless | Compatible Vercel, branching automatique par branche Git |
| **Better Auth** | Latest stable | Authentification | Open source, données chez toi, Email/Password + OAuth + 2FA + multi-tenant |
| **Upstash Redis** | Latest stable | Cache + Rate limiting | Serverless, dashboard excellent, 0$/mois |

**À éviter :** MongoDB (pour SaaS), Clerk (payant + données externes), Context API (Zustand existe)

---

## Jobs asynchrones & Scheduling

| Outil | Version | Rôle | Quand l'utiliser |
|-------|---------|------|-----------------|
| **Inngest** | Latest stable | Jobs + orchestration | Tâches background, cron jobs, workflows séquentiels — 0$ (50K actions incluses) |
| **QStash (Upstash)** | Latest stable | Queue de messages async | Tâches > 60s (limite Vercel serverless) |
| **Vercel Cron** | Native | Déclencheurs temporels | Jobs planifiés natifs Next.js |

---

## Emails & Notifications

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Resend** | Latest stable | Envoi emails transactionnels | Meilleurs prix du marché, DX 10/10, campagnes marketing + tracking |
| **React Email** | Latest stable | Templates email en JSX | Preview en dev mode, customisation facile |

---

## IA & LLM dans les projets web

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Vercel AI SDK** | Latest stable | Intégrations LLM unifiées | API unifiée Claude/GPT-4o/Gemini, switch en 1 ligne, streaming natif, hooks React |
| **Anthropic SDK** | Latest stable | Appels Claude directs | Pipelines déterministes — SDK direct préféré au MCP |
| **OpenAI SDK** | Latest stable | Appels GPT directs | Idem — SDK direct |

---

## CMS & Contenu Éditorial

| Outil | Version | Rôle | Note |
|-------|---------|------|------|
| **Sanity** | Latest stable | Headless CMS | Contenu structuré, GROQ queries, Studio visuel, temps réel, free tier généreux (100K documents) |
| **@sanity/client** | Latest stable | Client JS/TS | Fetch GROQ type-safe, compatible Server Components |
| **next-sanity** | Latest stable | Intégration Next.js | Preview mode, revalidation ISR, Visual Editing, App Router natif |
| **Sanity Studio** | Embedded | Interface d'édition | Embarqué dans Next.js à `/studio`, personnalisable, zéro hébergement séparé |

**Quand utiliser Sanity :**
- Contenu éditorial géré par des non-développeurs (événements, articles, projets vitrine, pages marketing, équipe, partenaires)
- Contenu qui change fréquemment sans nécessiter de redéploiement
- Besoin d'un back-office visuel sans construire un admin CRUD custom (économise ~10-15h de dev)

**Quand NE PAS utiliser Sanity :**
- Données applicatives liées à la logique métier (users, permissions, transactions, scoring) → Prisma/Neon
- Données relationnelles complexes avec jointures → PostgreSQL
- Données nécessitant des transactions ACID

**Architecture type Prisma + Sanity :**
```
Prisma/Neon  → Données applicatives (users, profiles, skills, auth, relations)
Sanity       → Contenu éditorial (events, articles, projets vitrine, pages, partenaires)
```

**Pattern ISR avec revalidation on-demand :**
```typescript
// app/api/sanity/revalidate/route.ts
import { revalidateTag } from 'next/cache'
import { parseBody } from 'next-sanity/webhook'

export async function POST(req: Request) {
  const { isValidSignature, body } = await parseBody<{ _type: string }>(
    req, process.env.SANITY_REVALIDATE_SECRET
  )
  if (!isValidSignature) return new Response('Invalid signature', { status: 401 })
  revalidateTag(body._type)
  return Response.json({ revalidated: true })
}
```

**À éviter :** Strapi (self-hosted lourd, nécessite un serveur dédié), Contentful (pricing agressif au-delà du free tier), admin CRUD custom (temps de dev x3 pour un résultat inférieur en UX éditeur)

---

## Charts & Visualisation

| Outil | Version | Rôle |
|-------|---------|------|
| **Recharts** | Latest stable | Charts et graphiques — conseillé par Shadcn UI, code propre |

---

## Utilitaires courants

| Outil | Version | Rôle |
|-------|---------|------|
| **date-fns** | Latest stable | Manipulation de dates |
| **zod-to-json-schema** | Latest stable | Conversion Zod → JSON Schema pour agents IA (Firecrawl, etc.) |
| **clsx / cn** | Latest stable | Classes conditionnelles Tailwind |
| **lucide-react** | Latest stable | Icônes |
| **axios** | Latest stable | Client HTTP |

---

## Infrastructure & Services externes

| Service | Outil | Coût/mois | Note |
|---------|-------|-----------|------|
| **Hosting** | Vercel Pro | ~$20-30 | Simple, fiable, < 1$/app, DX 10/10 |
| **Base de données** | Neon Scale | ~$19 | Serverless PostgreSQL, branching Git |
| **Emails** | Resend | ~$0-20 | |
| **Jobs/Orchestration** | Inngest | ~$0 | 50K actions gratuites/mois |
| **Redis/Queue** | Upstash | ~$0-10 | Pay-as-you-go |
| **Analytics produit** | PostHog | ~$0 | 1M events/mois gratuit, Session Replay, Feature Flags, A/B testing, Heatmaps |
| **Logs production** | Axiom | ~$0 | 500 GB/mois gratuit, alertes Slack/Email, connecté à Vercel |
| **CMS éditorial** | Sanity | ~$0 | Free tier 100K documents, 500K API requests/mois |
| **Monitoring erreurs** | Sentry | ~$0 | 5K events/mois gratuit |
| **Serveurs annexes** | Railway | ~$5-10 | Instances non-Vercel (Discord bots, scripts) |
| **Domaines** | Porkbun | Variable | Meilleurs prix du marché |
| **Modèles IA open source** | Fireworks AI | Pay-as-you-go | DeepSeek R1, Llama — parmi les plus rapides |

**Coût total infrastructure MVP : ~$39-79/mois** (hors services IA)

---

## Principes d'architecture validés

| Principe | Règle |
|----------|-------|
| **Serverless first** | Vercel en V1 — VPS uniquement si > 500 users actifs ou tâches > 15 min |
| **App Router uniquement** | Pas de Pages Router — Server Components par défaut |
| **SDK direct > MCP** | Pipelines déterministes → SDK direct (Anthropic SDK, Firecrawl SDK) |
| **TypeScript strict** | Zéro `any`, zéro type assertion non justifiée |
| **Zod partout** | Toute donnée entrante (formulaire, API, agent IA) validée par Zod |
| **Abstraction BDD** | Valeurs dynamiques (signaux, configs, prompts) depuis la BDD, jamais hardcodées |
| **Sanity pour l'éditorial** | Contenu géré par des non-devs → Sanity CMS. Données applicatives → Prisma. Ne jamais mélanger |
| **Desktop-first** | 1280px → 640px |
| **IA-friendly** | Choisir l'outil que l'IA maîtrise le mieux (React, Tailwind, Prisma, Shadcn) |

---

## Arborescence type d'un projet Next.js IA5D

```
.
├── app/
│   ├── (auth)/          ← Pages publiques (login, register)
│   ├── (app)/           ← Pages protégées
│   └── api/             ← API Routes + Server Actions
├── components/
│   ├── ui/              ← Shadcn UI
│   └── [feature]/       ← Composants métier
├── lib/
│   ├── db.ts            ← Prisma client singleton
│   ├── auth.ts          ← Better Auth config
│   └── [feature]/       ← Logique métier
├── emails/              ← React Email templates
├── prisma/
│   └── schema.prisma
├── sanity/
│   ├── sanity.config.ts  ← Config Sanity Studio
│   ├── schemas/           ← Document types Sanity
│   └── lib/
│       ├── client.ts      ← Sanity client singleton
│       └── queries.ts     ← GROQ queries centralisées
└── docs/
    └── sprints/
```

---

## Variables d'environnement standard

```bash
DATABASE_URL=postgresql://...
BETTER_AUTH_SECRET=...
NEXT_PUBLIC_APP_URL=https://...
VERCEL_URL=https://...
RESEND_API_KEY=re-...
QSTASH_TOKEN=...
QSTASH_CURRENT_SIGNING_KEY=...
QSTASH_NEXT_SIGNING_KEY=...
CRON_SECRET=...
UPSTASH_REDIS_REST_URL=...
UPSTASH_REDIS_REST_TOKEN=...
NEXT_PUBLIC_SANITY_PROJECT_ID=...
NEXT_PUBLIC_SANITY_DATASET=production
SANITY_API_TOKEN=...
SANITY_REVALIDATE_SECRET=...
```
