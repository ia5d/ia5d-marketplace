# SPEC — Sprint 02 : Onboarding & Deep Research

**Projet :** AI B2B Prospector
**Version :** 1.0
**Priorité :** 🔴 Critique
**Responsable spec :** Karamo Sylla — IA5D Consulting
**Responsable implémentation :** Claude Code
**Date :** Mars 2026

---

## 1. Objectif

Implémenter le wizard d'onboarding en 3 étapes qui permet à l'utilisateur de configurer son profil de veille commerciale. L'étape 1 déclenche un Deep Research automatique via OpenClaw qui enrichit le profil entreprise en arrière-plan. L'étape 2 collecte les entreprises cibles à surveiller. L'étape 3 collecte les signaux business d'intérêt + une zone de texte libre pour des signaux personnalisés. À la fin, un écran de transition célèbre l'activation du "radar" avant de rediriger vers le dashboard.

L'onboarding est conçu pour être rapide (3 minutes max), avec un minimum de friction — le Deep Research fait le gros du travail d'enrichissement du profil.

---

## 2. User Stories (résumé)

| # | En tant que... | Je veux... | Afin de... |
|---|----------------|-----------|-----------|
| US-01 | Nouvel inscrit | renseigner le nom de mon entreprise et mon site web | que l'agent IA comprenne mon contexte business |
| US-02 | Nouvel inscrit | que l'IA enrichisse mon profil automatiquement via Deep Research | ne pas remplir 15 champs manuellement |
| US-03 | Nouvel inscrit | ajouter les entreprises que je veux surveiller | que l'agent IA sache qui cibler |
| US-04 | Nouvel inscrit | sélectionner les signaux business qui m'intéressent | que l'agent IA détecte les bons événements |
| US-05 | Nouvel inscrit | décrire des signaux personnalisés en texte libre | que l'agent détecte des événements spécifiques à mon métier |
| US-06 | Nouvel inscrit | voir un écran de célébration après l'onboarding | me sentir accueilli et comprendre les prochaines étapes |
| US-07 | Nouvel inscrit | voir la progression de mon onboarding | savoir où j'en suis et combien d'étapes restent |
| US-08 | Utilisateur interrompu | reprendre mon onboarding là où je m'étais arrêté | ne pas perdre mes données si je quitte la page |

Le cahier de User Stories détaillé est dans le document compagnon `USER-STORIES-Sprint02-Onboarding.md`.

---

## 3. Écrans concernés

| # | Écran | Route | Auth | Description |
|---|-------|-------|------|-------------|
| 1 | Onboarding — Étape 1 | `/onboarding?step=1` | Oui | Nom entreprise + site web → Deep Research |
| 2 | Onboarding — Étape 2 | `/onboarding?step=2` | Oui | Ajout dynamique d'entreprises cibles |
| 3 | Onboarding — Étape 3 | `/onboarding?step=3` | Oui | Sélection signaux + zone texte libre |
| 4 | Écran de transition | `/onboarding/success` | Oui | Célébration + stats + redirect dashboard |

Le design suit la charte graphique **Dark Premium**. Les maquettes de référence (code HTML + images) sont dans le dossier `designs/sprint-02-onboarding/` :

```
designs/
└── sprint-02-onboarding/
    ├── step-1-company/
    │   ├── step-1.html
    │   └── step-1.png
    ├── step-2-targets/
    │   ├── step-2.html
    │   └── step-2.png
    ├── step-3-signals/
    │   ├── step-3.html
    │   └── step-3.png
    └── success/
        ├── success.html
        └── success.png
```

---

## 4. Livrables techniques

| # | Livrable | Fichier(s) | Description |
|---|----------|-----------|-------------|
| 4.1 | Page Onboarding | `src/app/(app)/onboarding/page.tsx` | Router principal (gère step=1,2,3 via query param) |
| 4.2 | Layout Onboarding | `src/app/(app)/onboarding/layout.tsx` | Layout avec logo + stepper + nav bottom |
| 4.3 | Étape 1 — Entreprise | `src/app/(app)/onboarding/steps/step-company.tsx` | Formulaire nom + site + encart Deep Research |
| 4.4 | Étape 2 — Cibles | `src/app/(app)/onboarding/steps/step-targets.tsx` | Ajout dynamique entreprises cibles |
| 4.5 | Étape 3 — Signaux | `src/app/(app)/onboarding/steps/step-signals.tsx` | Grille 9 signaux toggles + zone texte libre |
| 4.6 | Écran succès | `src/app/(app)/onboarding/success/page.tsx` | Célébration post-onboarding |
| 4.7 | Server Actions | `src/actions/onboarding.ts` | Actions : saveStep1, saveStep2, saveStep3, completeOnboarding, triggerDeepResearch |
| 4.8 | Validations Zod | `src/lib/validations/onboarding.ts` | Schemas pour les 3 étapes |
| 4.9 | Client OpenClaw | `src/lib/engine/openclaw-client.ts` | Fonction triggerDeepResearch() → POST Gateway |
| 4.10 | Webhook callback | `src/app/api/engine/deep-research/callback/route.ts` | Réception résultats Deep Research |
| 4.11 | Composants | `src/components/onboarding/` | 9 composants réutilisables (voir §6) |

---

## 5. Comportements attendus

### 5.1 Layout global de l'onboarding

**Structure :**

- Fond `#0A0A0B` pleine hauteur (100vh, overflow-y auto)
- Container centré, max-width 640px, padding horizontal 24px
- Logo "AI B2B Prospector" en haut à gauche — wordmark texte uniquement
- Stepper 3 étapes sous le logo

**Stepper (Progress Indicator) :**

- Barre horizontale : `[ 1 ]——[ 2 ]——[ 3 ]`
- Chaque étape : cercle 32px + label en dessous
- **Completed :** cercle bg `#1E40AF`, icône Check blanche, ligne connector bg `#1E40AF`
- **Active :** cercle border 2px `#3B82F6`, numéro `#3B82F6`, pulse subtil, ligne connector gradient `#1E40AF` → `#3F3F46`
- **Pending :** cercle border 1px `#3F3F46`, numéro `#71717A`, ligne connector bg `#3F3F46`
- Labels : "Votre entreprise" — "Vos cibles" — "Vos signaux"
- Espacement 48px entre stepper et contenu

**Navigation bas de page (sticky bottom) :**

- Fond `#0A0A0B`, border-top 1px `#27272A`, padding 16px 0
- Étape 1 : bouton "Suivant" seul (primary, icône ArrowRight)
- Étape 2 : "Retour" (secondary, icône ArrowLeft) + "Suivant" (primary)
- Étape 3 : "Retour" + "Terminer la configuration" (primary, icône Check)

---

### 5.2 Étape 1 — Votre entreprise (`/onboarding?step=1`)

**Header de section :**

- Icône : cercle 48px bg `#27272A`, icône Building2 `#A855F7` (24px)
- Titre : "Parlons de votre entreprise" (H2, 28px, Semibold, white)
- Sous-titre : "Notre agent IA analysera le web pour construire votre profil business automatiquement." (Body 16px, `#D4D4D8`)

**Champs :**

| Champ | Type | Obligatoire | Validation | Icône | Placeholder |
|-------|------|-------------|------------|-------|-------------|
| Nom de l'entreprise | Text | ✅ | Min 2 caractères | Building2 | "Ex: Miratti Bags" |
| Site internet | URL | ☆ Optionnel | Format URL valide si renseigné | Globe | "https://www.votresite.ma" |

Helper text sous le champ site : "Optionnel — aide l'IA à mieux comprendre votre activité" (caption 12px, `#71717A`)

**Encart Deep Research IA :**

- Espacement 32px après les champs
- Card : bg `#27272A`, bordure gauche 3px gradient `#8B5CF6` → `#22D3EE`, padding 16px, radius 8px
- Icône Sparkles `#A855F7` (16px) inline avec texte
- Texte : "**Deep Research IA** — Dès que vous passez à l'étape suivante, notre agent explore le web pour comprendre votre entreprise : secteur d'activité, positionnement, clients types, concurrents, et mots-clés métier. Ces informations permettront à l'agent de veille de détecter les opportunités les plus pertinentes pour vous. Résultats consultables et modifiables dans vos Paramètres." (Body 14px, `#D4D4D8`, bold sur "Deep Research IA" en white)

**Comportement au clic "Suivant" :**

1. Valider avec Zod (step1Schema)
2. Si valide : sauvegarder en BDD (CompanyProfile : company_name + website)
3. Déclencher le Deep Research en arrière-plan (POST vers OpenClaw Gateway)
4. Toast discret : "Deep Research lancé..." avec icône Sparkles animée (fade-in, 2s auto-dismiss)
5. Mettre à jour `onboarding_step = 2` en BDD
6. Transition slide vers étape 2

---

### 5.3 Étape 2 — Vos cibles (`/onboarding?step=2`)

**Header de section :**

- Icône : cercle 48px bg `#27272A`, icône Target `#22D3EE` (24px)
- Titre : "Quelles entreprises surveiller ?" (H2, 28px, Semibold, white)
- Sous-titre : "Ajoutez les entreprises dont vous voulez suivre l'activité. Notre agent visitera leurs sites et détectera les signaux business." (Body 16px, `#D4D4D8`)

**Formulaire d'ajout inline :**

- Layout horizontal : 3 éléments en ligne (desktop), stack vertical (mobile)
  - Input "Nom de l'entreprise" (flex 1, placeholder "Ex: Royal Mansour", icône Building2) — **obligatoire** (min 2 car.)
  - Input "Site internet" (flex 1, placeholder "https://...", icône Globe) — **optionnel**
  - Bouton "Ajouter" (primary compact, icône Plus, h 44px)
- Soumission : clic bouton OU appui Entrée → ajoute à la liste, vide les champs, focus retour sur le champ nom

**Liste des entreprises ajoutées :**

- Espacement 24px après le formulaire
- Chaque entreprise = row card :
  - bg `#18181B`, border 1px `#27272A`, radius 12px, padding 12px 16px
  - **Gauche :** Cercle avatar 36px bg `#27272A`, première lettre du nom (white, 14px semibold)
  - **Centre :** Nom bold white 16px + site gray-400 14px (ou "Pas de site web" gray-500 italic)
  - **Droite :** Bouton icône Trash2 `#71717A`, hover `#EF4444`, 20px
  - Animation entrée : slide-in droite (translateX 20px → 0, 200ms)
  - Animation suppression : fade-out + slide-out gauche (200ms)

**État vide :**

- Icône Target `#3F3F46` (48px) centré
- "Aucune entreprise ajoutée" (Body, `#71717A`)
- "Commencez par ajouter les entreprises que vous souhaitez surveiller." (Caption, `#71717A`)

**Compteur :**

- Sous la liste, aligné droite
- "{N} entreprise(s) ajoutée(s)" (caption 12px, `#A1A1AA`)
- Si N ≥ 3 : check vert à côté

**Validation pour "Suivant" :**

- Minimum **1 entreprise** requise
- Si 0 : message erreur inline "Ajoutez au moins une entreprise cible" (rouge, shake animation)

**Comportement au clic "Suivant" :**

1. Valider min 1 entreprise
2. Sauvegarder toutes les TargetCompany en BDD (batch upsert)
3. Mettre à jour `onboarding_step = 3`
4. Transition slide vers étape 3

---

### 5.4 Étape 3 — Vos signaux (`/onboarding?step=3`)

**Header de section :**

- Titre : "Signaux d'intérêt" (H2, 28px, Semibold, white)
- Sous-titre : "Quels signaux business voulez-vous détecter ? Notre Agent IA surveillera ces événements en priorité." (Body 16px, `#D4D4D8`)

**Grille de 9 signaux (cards avec toggle) :**

- Layout : 3 colonnes desktop, 2 tablette, 1 mobile
- Gap 16px
- Raccourci "Tout sélectionner" / "Tout désélectionner" en haut à droite (caption 12px, `#3B82F6`)

**Chaque card signal :**

- bg `#18181B`, border 1px `#27272A`, radius 12px, padding 16px
- **Ligne 1 :** Icône du signal (20px) + toggle switch en haut à droite
- **Ligne 2 :** Nom du signal (16px, Semibold, white)
- **Ligne 3 :** Description (14px, `#D4D4D8`)

**Toggle switch :**

- OFF : track `#3F3F46`, thumb `#71717A`
- ON : track couleur du signal, thumb white
- Animation : slide thumb 200ms + couleur track 150ms
- Card entière cliquable (pas seulement le toggle)

**État ON de la card :**

- Bordure gauche 3px couleur du signal
- Icône passe de grisée (`#71717A`) à sa couleur pleine

**État OFF :** bordure standard, icône grisée

**Les 9 signaux (titres + descriptions exactes) :**

| # | Titre | Description |
|---|-------|-------------|
| 1 | Levées de fonds | Détection des nouveaux tours de table (Seed, Série A+). |
| 2 | Nominations | Nouveaux décideurs clés (C-Level, VP, Directeurs). |
| 3 | Recrutements | Forte croissance des effectifs ou postes spécifiques. |
| 4 | Ouvertures | Nouvelles filiales, bureaux ou points de vente. |
| 5 | Lancements produits | Sortie de nouvelles offres ou innovations majeures. |
| 6 | Appels d'offres | Détection de besoins explicites sur le marché. |
| 7 | Fusions-Acquisitions | Rachats d'entreprises ou fusions stratégiques. |
| 8 | Événements | Participation à des salons ou conférences. |
| 9 | Récompenses | Prix, distinctions et classements industry. |

**Zone "Autres signaux à surveiller" :**

- Espacement 32px après la grille
- Titre : "Autres signaux à surveiller" (H3, 22px, Semibold, white)
- Sous-titre : "Décrivez les événements business spécifiques qui vous intéressent et qui ne figurent pas dans la liste ci-dessus." (Body 14px, `#D4D4D8`)
- **Textarea :** bg `#27272A`, border 1px `#3F3F46`, radius 12px, min-height 100px, resize vertical, padding 16px, text `#FAFAFA`, placeholder "Ex: Changements réglementaires dans mon secteur, partenariats avec des universités, déménagements de sièges sociaux, résultats financiers annuels publiés..." (`#A1A1AA`, italic), focus border 2px `#3B82F6`, max 500 caractères
- Compteur : "{N}/500" (caption 12px, `#71717A`) — warning `#F59E0B` si > 450, error `#EF4444` si = 500
- Note : icône Sparkles `#A855F7` (14px) + "Notre agent IA prendra en compte vos signaux personnalisés lors de chaque session de veille." (Caption 12px, `#A1A1AA`)

**Validation pour "Terminer la configuration" :**

- Minimum **1 signal toggle activé** OU **du texte dans la zone libre** (l'un ou l'autre suffit)
- Si ni l'un ni l'autre : message erreur + shake animation

**Comportement au clic "Terminer la configuration" :**

1. Valider (min 1 signal ou texte libre)
2. Sauvegarder signals_of_interest + custom_signals en BDD (CompanyProfile)
3. Marquer `onboarding_completed = true`, `onboarding_step = 3`
4. Redirect vers `/onboarding/success`

---

### 5.5 Écran de transition — Onboarding terminé (`/onboarding/success`)

**Layout :** Plein écran fond `#0A0A0B`, contenu centré.

**Contenu (animation séquentielle staggered) :**

1. **Icône succès** (scale 0→1, 400ms spring) : cercle 80px, bg gradient `#1E40AF` → `#8B5CF6`, icône Check white 32px

2. **Titre** (fade-in 300ms après icône) : "Votre radar est activé." (H1, 36px, Bold, white)

3. **Sous-titre** (fade-in 300ms après titre) : "Notre agent IA commence sa première veille maintenant." (Body, `#D4D4D8`)

4. **3 stats** (fade-in staggered 200ms entre chaque, 500ms après sous-titre) :
   - Layout 3 colonnes centrées, gap 32px
   - Chaque stat : icône 20px couleur accent + nombre bold white H3 22px + label caption 12px `#A1A1AA`
   - Stat 1 : icône Target `#22D3EE` → "{N}" → "entreprises surveillées"
   - Stat 2 : icône Flame `#EC4899` → "{N}" → "signaux activés"
   - Stat 3 : icône Sparkles `#A855F7` → "En cours" → "Deep Research"

5. **Bouton** (fade-in 600ms après stats) : Primary "Accéder au dashboard" (icône ArrowRight)

6. **Note** (caption 12px, `#71717A`) : "Les premières opportunités apparaîtront d'ici quelques heures."

**Fond décoratif :** Cercles concentriques très subtils (opacité 3-5%) autour du cercle succès — effet "radar"

**Stats dynamiques :**

| Stat | Source |
|------|--------|
| Entreprises surveillées | `TargetCompany.count(where: { user_id, is_active: true })` |
| Signaux activés | `CompanyProfile.signals_of_interest.length` |
| Deep Research | Statique "En cours" (le DR tourne en arrière-plan) |

---

## 6. Composants réutilisables

| # | Composant | Fichier | Description |
|---|-----------|---------|-------------|
| 1 | OnboardingLayout | `src/components/onboarding/onboarding-layout.tsx` | Layout global (logo, stepper, contenu scrollable, nav bottom sticky) |
| 2 | StepIndicator | `src/components/onboarding/step-indicator.tsx` | Stepper 3 étapes (completed / active / pending) |
| 3 | OnboardingNav | `src/components/onboarding/onboarding-nav.tsx` | Barre navigation bas (Retour / Suivant ou Terminer) |
| 4 | SectionHeader | `src/components/onboarding/section-header.tsx` | Icône cercle + titre + sous-titre |
| 5 | CompanyInput | `src/components/onboarding/company-input.tsx` | Row ajout inline (nom + site + bouton Ajouter) |
| 6 | CompanyCard | `src/components/onboarding/company-card.tsx` | Card entreprise (avatar lettre + nom + site + delete) |
| 7 | SignalCard | `src/components/onboarding/signal-card.tsx` | Card signal avec toggle (tous les états) |
| 8 | DeepResearchBanner | `src/components/onboarding/deep-research-banner.tsx` | Encart informatif Deep Research (étape 1) |
| 9 | OnboardingSuccess | `src/components/onboarding/onboarding-success.tsx` | Écran célébration post-onboarding |

---

## 7. OpenClaw — Architecture 2 agents

### 7.0 Vision d'ensemble

OpenClaw intervient à **deux niveaux** dans AI B2B Prospector — deux missions fondamentalement différentes, deux agents séparés sur la même instance Gateway :

```
OpenClaw Gateway (VPS, port 18789)
│
├── Agent: deep-research          ← SNIPER (ce sprint)
│   Mission : profiler une entreprise (one-shot)
│   Fréquence : 1 fois par user (+ refresh manuel)
│   Session : isolated (nouvelle à chaque appel)
│   Mémoire : aucune (chaque run est indépendant)
│   Durée : 3-10 minutes
│   Browser : intensif (explore site + web)
│   Output : JSON 3 blocs (company, icp, business_context)
│
└── Agent: veille                 ← SENTINELLE (Sprint 04)
    Mission : détecter les signaux business quotidiens
    Fréquence : 1×/jour par groupe d'utilisateurs (cron 6h)
    Session : persistante par groupe (se souvient des runs précédents)
    Mémoire : MEMORY.md maintenu par OpenClaw (findings passés)
    Durée : 5-15 minutes par groupe
    Browser : sélectif (sites cibles + presse)
    Output : JSON array d'opportunités
```

**Pourquoi deux agents et pas un seul :**

| Critère | deep-research | veille |
|---------|---------------|--------|
| Fréquence | One-shot à la demande | Quotidien automatique |
| Mémoire | Aucune (isolated) | Persistante (détection de changements) |
| Session | Nouvelle à chaque appel | Reprend là où elle s'est arrêtée hier |
| Output | Profil entreprise (1 JSON) | Opportunités (array JSON) |
| Ressources | Browser intensif, rare | Browser sélectif, fréquent |
| Criticité | Failure = profil vide (récupérable) | Failure = opportunités ratées (critique) |

La session persistante de la veille est la clé : si l'agent veille détecte lundi que "Royal Mansour prépare un gala", il ne doit pas re-détecter la même info mardi. Le MEMORY.md d'OpenClaw stocke les findings passés et permet à l'agent de faire la différence entre du nouveau et du déjà vu.

### 7.1 Configuration OpenClaw (VPS)

```json
{
  "gateway": {
    "auth": { "token": "${OPENCLAW_AUTH_TOKEN}" },
    "bind": "0.0.0.0:18789"
  },
  "agents": {
    "list": [
      {
        "id": "deep-research",
        "workspace": "~/.openclaw/workspace-deep-research",
        "agentDir": "~/.openclaw/agents/deep-research/agent"
      },
      {
        "id": "veille",
        "workspace": "~/.openclaw/workspace-veille",
        "agentDir": "~/.openclaw/agents/veille/agent"
      }
    ],
    "defaults": {
      "subagents": {
        "maxSpawnDepth": 2,
        "maxChildrenPerAgent": 5,
        "maxConcurrent": 8,
        "runTimeoutSeconds": 900
      }
    }
  }
}
```

### 7.2 Agent deep-research — SOUL.md

Le SOUL.md est lean (~30 lignes). Il définit l'identité et la méthode. Le format de sortie est imposé par le prompt du backend (pas dans le SOUL.md) — ce qui permet de faire évoluer le schema sans toucher la config VPS.

```markdown
# ~/.openclaw/agents/deep-research/agent/SOUL.md

Tu es un analyste business senior spécialisé sur le marché marocain et africain.

## IDENTITÉ
- Tu produis des profils business structurés à partir de recherches web
- Tu es factuel, précis, et tu ne supposes jamais
- Tu rédiges en français, dans un style professionnel B2B

## MÉTHODE
1. Si un site web est fourni : explore l'accueil, à propos, services/produits, équipe, contact
2. Cherche sur le web : "{nom_entreprise} Maroc", "{nom_entreprise} secteur activité"
3. Explore : LinkedIn, presse économique (Médias24, L'Économiste, TelQuel), annuaires
4. Synthétise toutes les informations trouvées en un profil structuré

## RÈGLES ABSOLUES
- JAMAIS INVENTER. Si une info n'est pas trouvable → null. Pas de supposition.
- FRANÇAIS UNIQUEMENT pour tous les champs texte.
- Privilégie les informations vérifiables et sourcées.
- Adapte le niveau de détail à ce qui est réellement disponible sur le web.
- Retourne UNIQUEMENT le JSON demandé, rien d'autre.
```

### 7.3 Agent veille — SOUL.md (Sprint 04, documenté ici pour vision d'ensemble)

```markdown
# ~/.openclaw/agents/veille/agent/SOUL.md

Tu es une sentinelle commerciale spécialisée sur le marché marocain.

## IDENTITÉ
- Tu surveilles quotidiennement des entreprises cibles et le web marocain
- Tu détectes les CHANGEMENTS et les NOUVEAUTÉS — pas ce qui est déjà connu
- Tu es exhaustif sur les cibles, sélectif sur le web général

## MÉTHODE
1. Pour chaque entreprise cible : visite le site web (événements, actus, offres, équipe)
2. Détecte tout mouvement RÉCENT : événement à venir, nomination, recrutement, lancement
3. Explore la presse marocaine : medias24.com, leconomiste.com, lematin.ma, lavieeco.com
4. Compare avec tes findings précédents (mémoire) — ne rapporte que du NOUVEAU

## RÈGLES ABSOLUES
- Priorise les cibles (70% de l'effort) puis l'exploration web (30%)
- Ne rapporte que les signaux des dernières 24h
- Si tu as déjà rapporté une info dans un run précédent → SKIP
- Retourne UNIQUEMENT le JSON demandé, rien d'autre.

## MÉMOIRE
- Tu te souviens de tes findings précédents via ta session persistante
- Utilise cette mémoire pour détecter les CHANGEMENTS, pas répéter le connu
```

### 7.4 Architecture hybride : ce que contrôle le backend vs OpenClaw

```
┌──────────────────────────────────────────────────────────────┐
│  BACKEND VERCEL (contrôle tout le dynamique)                 │
│                                                              │
│  prompt-builder.ts                                           │
│  ├── Construit le prompt avec le schema JSON exact           │
│  ├── Injecte le nom + site de l'entreprise                   │
│  ├── Injecte les exemples de sortie parfaite                 │
│  └── Peut évoluer sans toucher le VPS (redeploy Vercel)      │
│                                                              │
│  openclaw-client.ts                                          │
│  ├── POST /v1/responses avec prompt + agent-id               │
│  └── Reçoit les résultats via webhook callback               │
│                                                              │
│  schemas/deep-research.ts                                    │
│  └── Validation Zod du JSON retourné                         │
└──────────────────────────┬───────────────────────────────────┘
                           │ HTTP
                           ▼
┌──────────────────────────────────────────────────────────────┐
│  OPENCLAW VPS (identité stable, rarement modifié)            │
│                                                              │
│  SOUL.md → qui est l'agent (personnalité, méthode, règles)  │
│  Brave Search → recherche web intégrée                       │
│  Playwright/CDP → navigation sur les sites                   │
│  Session management → isolated (DR) / persistante (veille)   │
│  Delivery → webhook vers le backend Vercel                   │
└──────────────────────────────────────────────────────────────┘
```

**L'avantage de cette architecture :** le schema JSON, les exemples, les instructions spécifiques — tout est versionné dans le repo Git côté Vercel. Si demain on ajoute `founded_year` ou `seasonality`, on modifie `prompt-builder.ts`, on redéploie, et l'agent reçoit le nouveau format au prochain appel. Zéro intervention sur le VPS.

### 7.5 Prompt Builder — Deep Research

Le backend construit un prompt complet qui inclut le schema de sortie et un exemple parfait :

```typescript
// src/lib/engine/prompt-builder.ts

export function buildDeepResearchPrompt(
  companyName: string,
  website: string | null
): string {
  return `
Analyse l'entreprise "${companyName}"${website ? ` (site web : ${website})` : ''}.

Explore le web pour construire un profil business complet et structuré.

## FORMAT DE SORTIE

Retourne UNIQUEMENT un JSON valide avec cette structure exacte :

{
  "company": {
    "sector": "string ou null — Secteur d'activité principal",
    "specialization": "string ou null — Niche ou spécialisation. Max 100 car.",
    "description": "string ou null — Ce que l'entreprise fait, vend, commercialise. 2-3 phrases. Max 500 car.",
    "size": "TPE | PME | ETI | GE ou null — TPE: 1-10, PME: 11-50, ETI: 51-250, GE: 250+",
    "city": "string ou null — Ville du siège social",
    "founded_year": "number ou null — Année de création"
  },
  "icp": {
    "target_sectors": ["Secteurs dans lesquels travaillent les CLIENTS de cette entreprise"],
    "target_sizes": ["TPE | PME | ETI | GE — Tailles des entreprises que cette entreprise cible"],
    "target_locations": ["Villes/régions où se trouvent les prospects de cette entreprise"],
    "target_decision_makers": ["Types de décideurs que cette entreprise cherche à atteindre : DG/CEO, DRH, DSI, Directeur Achats, etc."]
  },
  "business_context": {
    "products_services": "string ou null — Que vend cette entreprise ? Liste structurée. Max 500 car.",
    "problems_solved": "string ou null — Quels problèmes résout-elle pour ses clients ? Max 500 car.",
    "ideal_clients": "string ou null — Portrait du client type idéal. Max 500 car.",
    "keywords": ["Mots-clés métier spécifiques à surveiller. Max 20."],
    "seasonality": ["Périodes fortes. Valeurs: Q1, Q2, Q3, Q4, RAMADAN, ETE, RENTREE, FIN_ANNEE"],
    "competitors": ["Concurrents principaux identifiés ou déduits. Max 10."]
  }
}

## EXEMPLE DE SORTIE PARFAITE

{
  "company": {
    "sector": "Maroquinerie de luxe / Cadeaux d'entreprise",
    "specialization": "Sacs en cuir haut de gamme, savoir-faire artisanal marocain",
    "description": "Miratti Bags conçoit et fabrique des sacs en cuir contemporains alliant artisanat marocain et design moderne. La marque distribue au Maroc et à l'international (Europe, Asie, Moyen-Orient) et propose du corporate gifting premium pour les entreprises.",
    "size": "PME",
    "city": "Casablanca",
    "founded_year": 2019
  },
  "icp": {
    "target_sectors": ["Hôtellerie/Tourisme", "Retail/Distribution", "Corporate/Grands comptes"],
    "target_sizes": ["PME", "ETI", "GE"],
    "target_locations": ["Casablanca", "Marrakech", "National", "International"],
    "target_decision_makers": ["DG/CEO", "Directeur Achats", "Directeur Marketing"]
  },
  "business_context": {
    "products_services": "Sacs en cuir haut de gamme (briefcases, totes, clutches), accessoires cuir, corporate gifting sur-mesure pour entreprises et hôtels, collections capsules.",
    "problems_solved": "Marques et distributeurs cherchant du Made in Morocco premium à forte valeur artisanale. Hôtels 5 étoiles voulant des cadeaux clients exclusifs. Entreprises cherchant du corporate gifting haut de gamme différenciant.",
    "ideal_clients": "Boutiques de luxe multimarques, hôtels premium (5 étoiles), groupes de distribution internationale, entreprises avec budget corporate gifting, concept stores.",
    "keywords": ["maroquinerie", "cuir", "luxe", "artisanat marocain", "corporate gifting", "Made in Morocco", "sacs cuir", "haut de gamme", "cadeaux entreprise"],
    "seasonality": ["Q4", "FIN_ANNEE", "RAMADAN"],
    "competitors": ["Marques maroquinerie artisanale Maroc", "Zanellato", "Officine Creative"]
  }
}

## IMPORTANT
- Si une information n'est pas trouvable → null (JAMAIS inventer)
- Tous les textes en français
- Le JSON doit être valide et parseable directement
  `.trim();
}
```

### 7.6 Client OpenClaw — Déclenchement Deep Research

```typescript
// src/lib/engine/openclaw-client.ts

const OPENCLAW_GATEWAY_URL = process.env.OPENCLAW_GATEWAY_URL!;
const OPENCLAW_AUTH_TOKEN = process.env.OPENCLAW_AUTH_TOKEN!;

export async function triggerDeepResearch(
  companyName: string,
  website: string | null,
  userId: string
): Promise<string> {
  const prompt = buildDeepResearchPrompt(companyName, website);

  const response = await fetch(`${OPENCLAW_GATEWAY_URL}/v1/responses`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${OPENCLAW_AUTH_TOKEN}`,
      'x-openclaw-agent-id': 'deep-research',
      'x-openclaw-session-key': `dr-${userId}-${Date.now()}`, // session isolated
    },
    body: JSON.stringify({
      model: 'openclaw:deep-research',
      input: prompt,
      metadata: {
        userId,
        callbackUrl: `${process.env.VERCEL_URL}/api/engine/deep-research/callback`,
      },
    }),
  });

  if (!response.ok) {
    console.error('[OpenClaw] Deep Research trigger failed:', response.status);
    throw new Error('Failed to trigger Deep Research');
  }

  const data = await response.json();
  return data.id;
}
```

### 7.7 Webhook callback — Réception des résultats

```typescript
// src/app/api/engine/deep-research/callback/route.ts

import { DeepResearchOutputSchema } from '@/lib/engine/schemas/deep-research';
import { verifyOpenClawWebhook } from '@/lib/engine/openclaw-client';
import { db } from '@/lib/db';

export async function POST(request: Request) {
  // 1. Vérifier signature OpenClaw
  if (!verifyOpenClawWebhook(request)) {
    return new Response('Unauthorized', { status: 401 });
  }

  const payload = await request.json();
  const userId = payload.metadata?.userId;

  if (!userId) {
    return Response.json({ error: 'Missing userId' }, { status: 400 });
  }

  // 2. Valider avec Zod
  const parsed = DeepResearchOutputSchema.safeParse(payload.result);
  if (!parsed.success) {
    console.error('[DeepResearch] Schema validation failed:', parsed.error);
    await db.companyProfile.update({
      where: { user_id: userId },
      data: { deep_research_status: 'FAILED' },
    });
    return Response.json({ received: true });
  }

  // 3. Enrichir CompanyProfile (3 blocs → champs plats en BDD)
  const { company, icp, business_context } = parsed.data;

  const companyProfile = await db.companyProfile.update({
    where: { user_id: userId },
    data: {
      // Bloc 1 — Identité entreprise
      sector: company.sector,
      specialization: company.specialization,
      description: company.description,
      estimated_size: company.size,
      city: company.city,
      founded_year: company.founded_year,

      // Bloc 2 — ICP
      target_sectors: icp.target_sectors,
      target_sizes: icp.target_sizes,
      target_locations: icp.target_locations,
      target_decision_makers: icp.target_decision_makers,

      // Bloc 3 — Contexte business
      products_services: business_context.products_services,
      problems_solved: business_context.problems_solved,
      ideal_clients: business_context.ideal_clients,
      keywords: business_context.keywords,
      seasonality: business_context.seasonality,
      competitors: business_context.competitors,

      // Status
      deep_research_status: 'COMPLETED',
      deep_research_at: new Date(),
    },
  });

  // 4. Stocker le résultat brut (pour audit)
  await db.deepResearchResult.upsert({
    where: { company_profile_id: companyProfile.id },
    create: {
      company_profile_id: companyProfile.id,
      raw_output: payload.result,
      openclaw_session_id: payload.sessionId,
    },
    update: {
      raw_output: payload.result,
    },
  });

  // 5. Créer notification in-app
  await db.notification.create({
    data: {
      user_id: userId,
      type: 'DEEP_RESEARCH_COMPLETE',
      title: 'Profil enrichi par l\'IA',
      message: 'Votre profil entreprise a été enrichi automatiquement. Consultez et modifiez les résultats dans Paramètres.',
    },
  });

  return Response.json({ received: true });
}
```

### 7.8 Gestion des erreurs Deep Research

| Situation | Comportement | Impact utilisateur |
|-----------|-------------|-------------------|
| OpenClaw Gateway injoignable | Log erreur, `deep_research_status` reste `PENDING` | Onboarding continue, profil vide dans Paramètres |
| Deep Research timeout (> 15 min) | Pas de callback reçu, status reste `PENDING` | L'utilisateur peut relancer depuis Paramètres (Sprint 05) |
| JSON invalide retourné | Schema Zod échoue, `status = FAILED` | Profil vide, modifiable manuellement |
| Résultat partiel (certains champs null) | Accepté, seuls les champs non-null sont mis à jour | Profil partiellement enrichi |
| Erreur réseau webhook | Le callback n'arrive pas | Status reste `PENDING`, relance possible |

**Règle d'or :** Le Deep Research ne bloque JAMAIS l'onboarding. Si tout échoue, l'utilisateur a un profil vide qu'il peut remplir manuellement dans Paramètres.

### 7.9 Fichiers workspace — Exemples de sortie parfaite (few-shot)

Stockés sur le VPS dans le workspace de l'agent, consultables par l'agent si besoin :

```
~/.openclaw/workspace-deep-research/
├── examples/
│   ├── miratti-bags.json          ← Maroquinerie luxe (TPE/PME)
│   ├── esn-casablanca.json        ← ESN/IT (PME)
│   └── hotel-marrakech.json       ← Hôtellerie (GE)
```

Ces fichiers contiennent des exemples de sorties JSON parfaites pour différents secteurs. L'agent peut les lire en référence pour calibrer la qualité de ses propres outputs.

---

## 8. Schémas Zod de validation

### 8.1 Schema Deep Research Output

Le format de sortie imposé à l'agent OpenClaw. Structuré en 3 blocs sans metadata :

```typescript
// src/lib/engine/schemas/deep-research.ts

import { z } from 'zod';

const CompanySizeEnum = z.enum(['TPE', 'PME', 'ETI', 'GE']);

const SeasonalityEnum = z.enum([
  'Q1', 'Q2', 'Q3', 'Q4',
  'RAMADAN', 'ETE', 'RENTREE', 'FIN_ANNEE'
]);

export const DeepResearchOutputSchema = z.object({

  // BLOC 1 — "Qui êtes-vous ?" — Identité factuelle de l'entreprise
  company: z.object({
    sector: z.string().nullable(),
    specialization: z.string().max(100).nullable(),
    description: z.string().max(500).nullable(),
    size: CompanySizeEnum.nullable(),
    city: z.string().nullable(),
    founded_year: z.number().int().min(1900).max(2030).nullable(),
  }),

  // BLOC 2 — "Qui ciblez-vous ?" — Profil client idéal déduit
  icp: z.object({
    target_sectors: z.array(z.string()).default([]),
    target_sizes: z.array(CompanySizeEnum).default([]),
    target_locations: z.array(z.string()).default([]),
    target_decision_makers: z.array(z.string()).default([]),
  }),

  // BLOC 3 — "Quel est votre contexte business ?" — Alimente le prompt de veille
  business_context: z.object({
    products_services: z.string().max(500).nullable(),
    problems_solved: z.string().max(500).nullable(),
    ideal_clients: z.string().max(500).nullable(),
    keywords: z.array(z.string()).max(20).default([]),
    seasonality: z.array(SeasonalityEnum).default([]),
    competitors: z.array(z.string()).max(10).default([]),
  }),

});

export type DeepResearchOutput = z.infer<typeof DeepResearchOutputSchema>;
```

### 8.2 Schemas Onboarding (3 étapes)

```typescript
// src/lib/validations/onboarding.ts

import { z } from 'zod';

// Étape 1
export const step1Schema = z.object({
  companyName: z
    .string()
    .min(2, "Le nom doit contenir au moins 2 caractères")
    .max(200, "Le nom ne peut pas dépasser 200 caractères"),
  website: z
    .string()
    .url("Format d'URL invalide")
    .optional()
    .or(z.literal("")),
});

// Étape 2
export const targetCompanySchema = z.object({
  name: z
    .string()
    .min(2, "Le nom doit contenir au moins 2 caractères")
    .max(200),
  website: z
    .string()
    .url("Format d'URL invalide")
    .optional()
    .or(z.literal("")),
});

export const step2Schema = z.object({
  targetCompanies: z
    .array(targetCompanySchema)
    .min(1, "Ajoutez au moins une entreprise cible"),
});

// Étape 3
export const SignalTypeEnum = z.enum([
  'LEVEE_FONDS', 'NOMINATION', 'RECRUTEMENT', 'OUVERTURE',
  'EVENEMENT', 'FUSION_ACQUISITION', 'LANCEMENT_PRODUIT',
  'APPEL_OFFRES', 'RECOMPENSE',
]);

export const step3Schema = z.object({
  selectedSignals: z.array(SignalTypeEnum),
  customSignals: z.string().max(500, "500 caractères maximum").optional().or(z.literal("")),
}).refine(
  (data) => data.selectedSignals.length > 0 || (data.customSignals && data.customSignals.trim().length > 0),
  { message: "Sélectionnez au moins 1 signal ou décrivez vos signaux personnalisés" }
);

export type Step1Input = z.infer<typeof step1Schema>;
export type Step2Input = z.infer<typeof step2Schema>;
export type Step3Input = z.infer<typeof step3Schema>;
export type TargetCompanyInput = z.infer<typeof targetCompanySchema>;
```

---

## 9. Server Actions

```typescript
// src/actions/onboarding.ts — Signatures

// Étape 1
saveStep1Action(input: Step1Input): Promise<{ success: boolean; error?: string }>
// 1. Valider step1Schema
// 2. Upsert CompanyProfile (company_name, website)
// 3. Mettre à jour User.onboarding_step = 2
// 4. Déclencher triggerDeepResearch() en arrière-plan (fire-and-forget)
// 5. Retourner { success: true }

// Étape 2
saveStep2Action(input: Step2Input): Promise<{ success: boolean; error?: string }>
// 1. Valider step2Schema (min 1 entreprise)
// 2. Supprimer les anciennes TargetCompany du user
// 3. Créer les nouvelles TargetCompany en batch
// 4. Mettre à jour User.onboarding_step = 3
// 5. Retourner { success: true }

// Étape 3
saveStep3Action(input: Step3Input): Promise<{ success: boolean; error?: string }>
// 1. Valider step3Schema (min 1 signal ou texte libre)
// 2. Mettre à jour CompanyProfile.signals_of_interest + custom_signals
// 3. Retourner { success: true }

// Complétion
completeOnboardingAction(): Promise<{ success: boolean; stats: OnboardingStats }>
// 1. Marquer User.onboarding_completed = true
// 2. Calculer stats (nb cibles, nb signaux)
// 3. Retourner { success: true, stats }
```

---

## 10. Gestion d'état

```typescript
// État côté client (Zustand ou state local dans le page.tsx)

interface OnboardingState {
  currentStep: 1 | 2 | 3;

  // Étape 1
  companyName: string;
  website: string;

  // Étape 2
  targetCompanies: Array<{
    id: string;       // cuid généré côté client (temporaire)
    name: string;
    website?: string;
  }>;

  // Étape 3
  selectedSignals: string[];
  customSignals: string;
}
```

**Persistence :** Chaque étape est sauvegardée en BDD au clic "Suivant". Si l'utilisateur refresh, il reprend à la bonne étape via `User.onboarding_step`. Les données des étapes précédentes sont rechargées depuis la BDD.

---

## 11. Animations et transitions

| Élément | Animation |
|---------|-----------|
| Transition entre étapes (suivant) | Contenu sort gauche (translateX 0→-30px, opacity 1→0, 200ms), nouveau contenu entre droite (translateX 30px→0, opacity 0→1, 300ms) |
| Transition entre étapes (retour) | Sens inversé |
| Stepper ligne connector | Width 0→100% (300ms ease-in-out) quand étape complétée |
| Stepper cercle actif | Pulse (scale 1→1.05→1, 2s infinite) |
| Ajout entreprise (étape 2) | Slide-in droite + fade-in (200ms) |
| Suppression entreprise | Fade-out + slide-out gauche (200ms) + collapse hauteur (150ms) |
| Toggle signal (étape 3) | Thumb slide 200ms + track color 150ms |
| Écran succès | Séquence staggered : icône (0ms) → titre (400ms) → sous-titre (700ms) → stats (1200ms, staggered 200ms) → bouton (2000ms) |
| Toast Deep Research | Fade-in 200ms, auto-dismiss 2s |

---

## 12. Responsive

| Breakpoint | Comportement |
|-----------|-------------|
| Desktop (≥1280px) | Container 640px centré, grille signaux 3 colonnes, formulaire ajout cibles en ligne |
| Tablette (768-1279px) | Container 560px, grille signaux 2 colonnes |
| Mobile (<768px) | Container pleine largeur padding 16px, grille signaux 1 colonne, formulaire ajout cibles en stack vertical, stepper labels masqués (juste cercles numérotés), stats succès en colonne |

---

## 13. Sécurité

| Aspect | Mesure |
|--------|--------|
| Routes protégées | `/onboarding` nécessite une session active (middleware Sprint 01) |
| Accès post-onboarding | Si `onboarding_completed = true` → redirect `/dashboard` |
| Deep Research callback | Signature OpenClaw vérifiée (`OPENCLAW_WEBHOOK_SECRET`) |
| Données utilisateur | Chaque action vérifie que les données appartiennent au user connecté |
| Validation serveur | Zod sur chaque Server Action (pas seulement côté client) |
| TargetCompany | Pas de limite en MVP, mais surveiller la volumétrie |
| Custom signals | Max 500 caractères, sanitisé côté serveur |

---

## 14. Variables d'environnement requises (en plus du Sprint 01)

```bash
# OpenClaw (pour le Deep Research)
OPENCLAW_GATEWAY_URL=http://vps-ip:18789
OPENCLAW_AUTH_TOKEN=                    # Token auth Gateway
OPENCLAW_WEBHOOK_SECRET=               # Secret pour vérifier les webhooks
```

---

## 15. Stack imposée

| Technologie | Usage |
|-------------|-------|
| React Hook Form + Zod | Formulaires étapes 1, 2, 3 |
| Next Safe Action | Server Actions type-safe |
| Shadcn UI | Button, Input, Label, Toast, Switch (toggle) |
| Tailwind CSS | Styling Dark Premium |
| Lucide Icons | Building2, Globe, Target, Plus, Trash2, ArrowLeft, ArrowRight, Check, Sparkles, Flame |
| Motion.dev | Transitions entre étapes, animations entrée/sortie |
| Zustand (optionnel) | État local onboarding si nécessaire |

---

## 16. Arborescence fichiers

```
src/
├── app/(app)/onboarding/
│   ├── page.tsx                              ← Router step=1,2,3
│   ├── layout.tsx                            ← OnboardingLayout
│   ├── steps/
│   │   ├── step-company.tsx                  ← Étape 1
│   │   ├── step-targets.tsx                  ← Étape 2
│   │   └── step-signals.tsx                  ← Étape 3
│   └── success/
│       └── page.tsx                          ← Écran célébration
│
├── actions/
│   └── onboarding.ts                         ← Server Actions
│
├── lib/
│   ├── validations/
│   │   └── onboarding.ts                     ← Schemas Zod
│   └── engine/
│       └── openclaw-client.ts                ← triggerDeepResearch()
│
├── app/api/engine/deep-research/
│   └── callback/route.ts                     ← Webhook callback
│
└── components/onboarding/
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

## 17. Critères d'acceptation

### 17.1 Étape 1 — Entreprise

- [ ] Le formulaire affiche 2 champs (nom entreprise + site internet)
- [ ] Le nom est obligatoire (min 2 car.), le site est optionnel
- [ ] Validation au blur + à la soumission
- [ ] L'encart Deep Research IA est affiché avec le bon texte
- [ ] Clic "Suivant" : sauvegarde en BDD + déclenche Deep Research
- [ ] Toast "Deep Research lancé..." affiché brièvement
- [ ] `onboarding_step = 2` en BDD après soumission
- [ ] Transition slide vers étape 2

### 17.2 Étape 2 — Cibles

- [ ] Le formulaire d'ajout inline affiche 3 éléments (nom, site, bouton)
- [ ] Ajout par clic bouton OU appui Entrée
- [ ] Champs vidés et focus retour après ajout
- [ ] Chaque entreprise ajoutée apparaît dans la liste avec avatar lettre + nom + site + bouton supprimer
- [ ] Animation entrée (slide-in) et suppression (fade-out)
- [ ] État vide affiché quand 0 entreprise
- [ ] Compteur "{N} entreprise(s)" affiché
- [ ] Min 1 entreprise pour passer à l'étape 3
- [ ] Si 0 → message erreur + shake
- [ ] Données sauvegardées en BDD (TargetCompany) au clic "Suivant"

### 17.3 Étape 3 — Signaux

- [ ] Grille de 9 cards avec toggle affichée
- [ ] Titres et descriptions exacts pour chaque signal
- [ ] Toggle ON/OFF fonctionne (clic card ou toggle)
- [ ] État ON : bordure gauche couleur du signal + icône colorée
- [ ] Raccourci "Tout sélectionner" / "Tout désélectionner" fonctionne
- [ ] Zone texte libre affichée sous la grille
- [ ] Placeholder correct, max 500 caractères, compteur visible
- [ ] Compteur warning > 450 (orange) et error = 500 (rouge)
- [ ] Note Sparkles affichée sous le compteur
- [ ] Validation : min 1 toggle OU texte libre rempli
- [ ] Si aucun → message erreur + shake
- [ ] Données sauvegardées (signals_of_interest + custom_signals)

### 17.4 Écran succès

- [ ] Animation séquentielle staggered (icône → titre → sous-titre → stats → bouton)
- [ ] Stats dynamiques (entreprises surveillées, signaux activés, Deep Research "En cours")
- [ ] Bouton "Accéder au dashboard" redirige vers `/dashboard`
- [ ] Effet radar subtil en arrière-plan
- [ ] `onboarding_completed = true` en BDD

### 17.5 Deep Research

- [ ] Requête HTTP envoyée au Gateway OpenClaw à l'étape 1
- [ ] L'onboarding continue sans attendre le résultat
- [ ] Webhook callback reçu et traité (validation Zod + enrichissement BDD)
- [ ] Notification in-app créée quand le DR est terminé
- [ ] Si DR échoue : `deep_research_status = FAILED`, onboarding pas affecté
- [ ] Résultat brut stocké dans DeepResearchResult

### 17.6 Navigation & Persistence

- [ ] Stepper reflète l'étape courante (completed/active/pending)
- [ ] Boutons Retour/Suivant fonctionnent correctement
- [ ] URL mise à jour (`?step=N`)
- [ ] Refresh → reprise à la bonne étape (données rechargées depuis BDD)
- [ ] Utilisateur avec `onboarding_completed = true` redirigé vers `/dashboard`

### 17.7 Qualité technique

- [ ] TypeScript strict : 0 erreurs
- [ ] ESLint : 0 erreurs
- [ ] Tous les composants en `.tsx` avec Tailwind CSS
- [ ] Charte graphique Dark Premium respectée
- [ ] Desktop-first puis adapté mobile
- [ ] Animations fluides (transform + opacity, GPU accelerated)
- [ ] Validation Zod côté client ET côté serveur
- [ ] Code propre, lisible, standards industrie

---

## 18. Hors scope

| Élément | Raison | Prévu en |
|---------|--------|----------|
| Dashboard (contenu) | Sprint 03 | Sprint 03 |
| Sidebar / Header | Sprint 03 | Sprint 03 |
| Page Paramètres (modifier le profil enrichi) | Sprint 05 | Sprint 05 |
| Enrichissement des TargetCompany par OpenClaw | Post-MVP | V2 |
| Relancer le Deep Research | Sprint 05 (bouton dans Paramètres) | Sprint 05 |
| Signaux personnalisés en V2 (prompts dans Signal BDD) | Post-MVP | V2 |

---

## 19. Dépendances à installer (en plus du Sprint 01)

```bash
# Aucune nouvelle dépendance — tout est déjà installé au Sprint 01
# (React Hook Form, Zod, Shadcn UI, Motion.dev, Lucide Icons)
```

---

## 20. Références

- **PRD** : `PRD-AI-B2B-Prospector-v1.0.md` — §4.3 (Onboarding), §5.4 (Deep Research), §7.1 (Schema Prisma)
- **Maquettes** : `designs/sprint-02-onboarding/` — Code HTML + images des 4 écrans
- **Charte graphique** : `CHARTE_GRAPHIQUE_B2B_PROSPECTOR_DP.pdf` — Design system Dark Premium
- **User Stories** : `USER-STORIES-Sprint02-Onboarding.md` — Cahier de user stories détaillé
- **Sprint 01** : `SPEC-Sprint01-Authentification.md` — Dépendance : auth, middleware, session