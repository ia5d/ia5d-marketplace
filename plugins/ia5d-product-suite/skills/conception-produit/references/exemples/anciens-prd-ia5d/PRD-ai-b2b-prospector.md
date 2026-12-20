# PRD COMPLET — AI B2B PROSPECTOR

> **Version** : 5.0 — MVP  
> **Statut** : Validé  
> **Date** : Mars 2026  
> **Client** : Marka Agency (Youssef Ghalem)  
> **Auteur** : IA5D Consulting — Karamo Sylla

---

## CHANGELOG v4.0 → v5.0

| Changement | Détail |
|------------|--------|
| **Pilier 2 RSS supprimé** | Le pipeline RSS indépendant (rss-parser + Claude Haiku) est supprimé |
| **Architecture unifiée** | Un seul pilier de collecte : Firecrawl Agent FIRE-1 avec sources utilisateur injectées dans le prompt |
| **Sources renommées** | Concept de "Sources surveillées" (sites web quelconques, pas de flux RSS technique requis) |
| **Dépendances réduites** | rss-parser, Anthropic SDK (Claude Haiku), p-map supprimés de la stack |
| **Routes simplifiées** | `/api/rss/trigger` et `/api/rss/process` supprimées |
| **Crons simplifiés** | 2 Crons au lieu de 3 (scan quotidien + digest email) |
| **Coûts réduits** | ~$2-5/mois Claude Haiku économisés, ANTHROPIC_API_KEY supprimée |
| **ProcessedRSSItem supprimé** | Modèle Prisma plus nécessaire (dédup RSS par GUID supprimée) |
| **Estimation dev révisée** | Sprint Engine : ~48h au lieu de ~60h |

---

## TABLE DES MATIÈRES

1. [Contexte du Projet](#1-contexte-du-projet)
2. [Vision Produit](#2-vision-produit)
3. [Personas Utilisateurs](#3-personas-utilisateurs)
4. [Parcours Utilisateur](#4-parcours-utilisateur)
5. [Architecture du Système de Veille — Engine](#5-architecture-du-système-de-veille--engine)
6. [Spécifications Fonctionnelles MVP](#6-spécifications-fonctionnelles-mvp)
7. [Architecture des Données](#7-architecture-des-données)
8. [Endpoints API](#8-endpoints-api)
9. [Exigences UI/UX](#9-exigences-uiux)
10. [Authentification & Autorisations](#10-authentification--autorisations)
11. [Règles Métier](#11-règles-métier)
12. [Contraintes Techniques](#12-contraintes-techniques)
13. [Stack Technique](#13-stack-technique)
14. [Estimation des Coûts](#14-estimation-des-coûts)
15. [Méthodologie de Développement](#15-méthodologie-de-développement)
16. [Phasage de l'Implémentation](#16-phasage-de-limplémentation)
17. [Indicateurs de Succès](#17-indicateurs-de-succès)
18. [Roadmap V2+](#18-roadmap-v2)

---

## 1. CONTEXTE DU PROJET

### 1.1 Résumé Exécutif

**AI B2B Prospector** est un SaaS de veille et détection d'opportunités commerciales B2B conçu spécifiquement pour le marché marocain. La plateforme utilise un **agent IA autonome** qui scanne l'ensemble du web pour détecter et alerter les utilisateurs dès qu'une opportunité correspond à leur profil — **sans qu'aucune opportunité ne soit ratée**.

### 1.2 Problème à Résoudre

Les entreprises B2B au Maroc identifient leurs opportunités commerciales de manière manuelle :

- Scrolling LinkedIn quotidien (1-2h/jour)
- Lecture de la presse économique
- Bouche-à-oreille et réseau personnel

**Conséquences :**

- Opportunités découvertes trop tard (ou jamais)
- Concurrents qui signent des deals avant eux
- Temps perdu en veille non structurée
- Aucune visibilité sur le marché
- Opportunités éparpillées sur le web = impossibles à toutes capter manuellement

### 1.3 Solution Proposée

Une plateforme qui :

- **Scanne l'ensemble du web** avec un agent IA autonome (Firecrawl FIRE-1)
- Comprend le contexte business de l'utilisateur via un onboarding intelligent
- Détecte les signaux business (levées de fonds, nominations, recrutements, événements...)
- **Ne rate aucune opportunité** — priorise les sources connues mais explore au-delà
- Permet de surveiller des sites spécifiques via des sources personnalisées injectées dans l'agent
- Alerte l'utilisateur selon ses critères
- Permet d'organiser et suivre les opportunités

### 1.4 Marché Cible

| Critère | Valeur |
|---------|--------|
| **Géographie** | Maroc (V1), puis UEMOA |
| **Segments** | PME (10-100 employés) |
| **Secteurs prioritaires** | ESN, Conseil, Agences marketing, Cadeaux d'entreprise, Hôtellerie, Immobilier, Formation, Recrutement |
| **Utilisateurs** | Dirigeants, Directeurs Commerciaux, Business Developers |

### 1.5 Positionnement

> **"Le premier outil de Sales Intelligence avec agent IA conçu pour le marché marocain — qui scanne tout le web pour que vous ne ratiez aucune opportunité."**

Les outils internationaux (ZoomInfo, Cognism, Pharow, Nomination) ne couvrent pas le Maroc. AI B2B Prospector occupe cet espace vacant avec une approche **proactive et exhaustive** alimentée par l'IA.

---

## 2. VISION PRODUIT

### 2.1 Proposition de Valeur

**Titre :** Ne ratez plus AUCUNE opportunité B2B au Maroc.

**Paragraphe explicatif :**
AI B2B Prospector déploie un agent IA qui scanne quotidiennement l'ensemble du web pour vous — presse économique, sites d'entreprises, annonces officielles — et vous alerte dès qu'une entreprise lève des fonds, nomme un nouveau dirigeant, ou prépare un événement. Vous surveillez aussi les sites de vos concurrents et vos sources préférées. Vous contactez les bons prospects au bon moment — avant vos concurrents.

**Formule de Steve Blank :**

> Nous aidons les entreprises B2B au Maroc à ne rater aucune opportunité commerciale en déployant un agent IA qui scanne tout le web quotidiennement selon leur contexte business pour leur envoyer des alertes personnalisées sur les signaux pertinents.

### 2.2 Bénéfices Clés

| Bénéfice | Description |
|----------|-------------|
| **Ne ratez rien** | L'agent scanne tout le web, pas seulement quelques sources fixes |
| **Détectez en premier** | Soyez alerté dans les 24-48h quand une entreprise lève des fonds, nomme un dirigeant, ou prépare un événement |
| **Économisez 2h/jour** | Fini le scrolling LinkedIn et la lecture de presse. Tout est centralisé et filtré |
| **Surveillance personnalisée** | Ajoutez les sites de vos concurrents pour être alerté de leurs mouvements |
| **100% adapté au Maroc** | L'agent priorise les sources locales (Médias24, L'Économiste, OMPIC) tout en explorant au-delà |

### 2.3 Scope MVP (V1)

| Inclus | Exclus (V2+) |
|--------|--------------|
| ✅ Agent IA de veille exhaustive (FIRE-1) | ❌ Enrichissement de données |
| ✅ Onboarding intelligent (contexte business) | ❌ Outreach intégré |
| ✅ Alertes personnalisées | ❌ Multi-utilisateurs / équipes |
| ✅ Sources surveillées personnalisées (max 10) | ❌ Intégrations CRM |
| ✅ Organisation par statuts | ❌ API publique |
| ✅ Export CSV simple | ❌ Intelligence artificielle conversationnelle |
| ✅ Notifications in-app + email | ❌ Watchlists personnalisées |
| ✅ 9 signaux business prédéfinis | ❌ Tags personnalisés |
| | ❌ Signaux personnalisés via prompts |

---

## 3. PERSONAS UTILISATEURS

### 3.1 Persona Principal : Youssef Ghalem

| Attribut | Valeur |
|----------|--------|
| **Nom** | Youssef Ghalem |
| **Poste** | Fondateur & CEO |
| **Entreprise** | Marka Agency — Agence Marketing |
| **Secteur** | Marketing B2B |
| **Localisation** | Casablanca |
| **Taille entreprise** | TPE/PME |

**Citation :**
> "Je sais qu'il y a des entreprises qui préparent leurs cadeaux de fin d'année, des hôtels qui ouvrent et qui vont avoir besoin de produits personnalisés, des boîtes qui lèvent des fonds et veulent offrir du premium... mais les infos sont partout sur le web et je les découvre trop tard."

**Jobs to Be Done :**
1. Ne rater aucune opportunité, peu importe où elle est publiée
2. Être le premier à contacter
3. Surveiller les mouvements des concurrents et des clients potentiels
4. Se sentir en contrôle du marché

**Pains :**
1. Les infos sont éparpillées partout sur le web
2. Découvre les opportunités trop tard
3. Perd du temps en veille manuelle inefficace
4. Ne sait pas ce que font ses concurrents

**Gains recherchés :**
1. Avoir une couverture exhaustive du marché
2. Automatiser complètement la veille
3. Recevoir des alertes contextualisées à son business
4. Augmenter le taux de conversion

### 3.2 Persona Secondaire : Le Directeur Commercial ESN

| Attribut | Valeur |
|----------|--------|
| **Poste** | Directeur Commercial |
| **Entreprise** | ESN de 30 personnes |
| **Équipe** | 3-5 commerciaux |
| **Objectif** | Signer 15-20 nouveaux clients/an |

**Besoin principal :** Alimenter ses commerciaux en leads qualifiés et contextualisés, provenant de sources qu'ils n'auraient jamais trouvées seuls.

---

## 4. PARCOURS UTILISATEUR

### 4.1 Vue d'Ensemble

```
INSCRIPTION (2 min)
       │
       ▼
ONBOARDING INTELLIGENT (5 min)
       │
       ├── Étape 1 : Votre entreprise
       ├── Étape 2 : Votre cible idéale
       ├── Étape 3 : Vos signaux d'intérêt
       ├── Étape 4 : Votre contexte business (optionnel)
       └── Étape 5 : Sources à surveiller (optionnel)
       │
       ▼
DASHBOARD (Feed opportunités)
       │
       ▼
ACTION (Sauvegarder → Contacter → Ignorer)
       │
       ▼
NOTIFICATIONS (In-app + Email)
```

### 4.2 Inscription

| Champ | Type | Obligatoire |
|-------|------|-------------|
| Nom complet | Text | ✅ |
| Email professionnel | Email | ✅ |
| Mot de passe | Password | ✅ |
| Nom de l'entreprise | Text | ✅ |
| Téléphone | Phone | ❌ |

**Validations :**

| Champ | Règles |
|-------|--------|
| Nom complet | Min 2 caractères |
| Email | Format email valide |
| Mot de passe | Min 8 car., 1 majuscule, 1 chiffre |
| Nom entreprise | Min 2 caractères |

### 4.3 Onboarding Intelligent (5 étapes)

> **Objectif :** Comprendre profondément le contexte business de l'utilisateur pour que l'agent IA puisse rechercher les opportunités les plus pertinentes.

---

**Étape 1 : Profil de votre entreprise** ★ OBLIGATOIRE

| Champ | Type | Options / Description |
|-------|------|----------------------|
| Secteur d'activité | Select | ESN/IT, Conseil, Agence marketing/communication, Cadeaux d'entreprise, Hôtellerie/Tourisme, Immobilier, Formation, Recrutement, Finance/Assurance, Industrie, Import/Export, Santé, Retail, Autre |
| Spécialisation | Text | Ex: "Maroquinerie luxe", "Conseil RH", "DevOps" |
| Taille entreprise | Select | TPE (1-10), PME (11-50), ETI (51-200), GE (200+) |
| Ville principale | Select | Casablanca, Rabat, Tanger, Marrakech, Fès, Agadir, Autre |
| Site web | URL | Optionnel |
| Description courte | Textarea | Max 300 caractères |

---

**Étape 2 : Votre cible idéale (ICP)** ★ OBLIGATOIRE

| Champ | Type | Description |
|-------|------|-------------|
| Secteurs cibles | Multi-select | Quels secteurs d'entreprises voulez-vous cibler ? |
| Tailles cibles | Multi-select | TPE (1-10), PME (11-50), ETI (51-250), Grand compte (250+) |
| Zones géographiques | Multi-select | Casablanca, Rabat, Tanger, Marrakech, Fès, Agadir, Autres villes, National |
| Type de décideurs visés | Multi-select | DG/CEO, Directeur Achats, DRH, DSI, Directeur Marketing, Directeur Commercial, DAF |

---

**Étape 3 : Signaux d'intérêt** ★ OBLIGATOIRE (min 1)

> "Quels événements business vous intéressent ?"

| Signal | Couleur | Description | Exemple |
|--------|---------|-------------|---------|
| Levées de fonds | `#8B5CF6` Violet | Entreprises qui viennent de lever des capitaux | "X lève 10M DH en Série A" |
| Nominations | `#3B82F6` Bleu | Nouveaux dirigeants (DG, DRH, DSI, Directeur Achats) | "Y nommé DG de Z" |
| Recrutements | `#10B981` Vert | Entreprises qui recrutent massivement | "Entreprise X recrute 50 personnes" |
| Ouvertures | `#F59E0B` Orange | Nouveaux locaux, nouveaux bureaux, expansion | "Hôtel 5* ouvre à Marrakech" |
| Événements | `#EC4899` Rose | Inaugurations, anniversaires d'entreprise, séminaires | "Entreprise X fête ses 20 ans" |
| Fusions-Acquisitions | `#EF4444` Rouge | Rachats, rapprochements, partenariats stratégiques | "X rachète Y" |
| Lancements produits | `#06B6D4` Cyan | Nouveaux produits, services, offres | "Entreprise X lance sa nouvelle gamme" |
| Appels d'offres | `#84CC16` Lime | Marchés publics, consultations | "Appel d'offres ministère X" |
| Récompenses | `#FBBF24` Jaune | Entreprises primées, classements sectoriels | "X dans le top 10 des ESN" |

---

**Étape 4 : Votre contexte business** ☆ OPTIONNEL

> "Aidez notre agent IA à mieux comprendre votre activité"

| Champ | Type | Description |
|-------|------|-------------|
| Produits/Services vendus | Textarea | "Décrivez ce que vous vendez" |
| Problèmes que vous résolvez | Textarea | "Quels problèmes résolvez-vous pour vos clients ?" |
| Clients types | Textarea | "Décrivez vos clients idéaux" |
| Mots-clés métier | Tags input | Mots-clés spécifiques à surveiller (max 20) |
| Saisonnalité | Multi-select | Périodes fortes — Q1, Q2, Q3, Q4, Ramadan, Fin d'année |
| Concurrents connus | Textarea | "Listez vos principaux concurrents" (max 10) |

---

**Étape 5 : Sources à surveiller** ☆ OPTIONNEL

> "Ajoutez des sites web spécifiques que notre agent doit consulter"

| Champ | Type | Description |
|-------|------|-------------|
| Nom de la source | Text | Ex: "Medias24", "Site concurrent" |
| URL du site | URL | Ex: "https://medias24.com", "https://concurrent.ma" |

**Note :** L'utilisateur renseigne simplement l'URL d'un site web. Pas besoin de flux RSS technique — l'agent FIRE-1 navigue directement sur le site pour consulter les derniers contenus.

**Limites MVP :** Maximum **10 sources** personnalisées par utilisateur.

---

### 4.4 Dashboard Principal

**Layout :**
- Sidebar gauche (260px, fond `#0F172A`)
- Header (64px, fond blanc)
- Contenu principal avec padding 32px

**Éléments affichés :**
- Stats row : Nouvelles, Sauvegardées, Contactées, Score moyen
- Filtres : Statut, Signal, Date, Score
- Barre de recherche
- Feed d'opportunités (cards chronologiques)

**Filtres disponibles :**

| Filtre | Type | Options |
|--------|------|---------|
| Statut | Multi-select | NEW, VIEWED, SAVED, CONTACTED, IGNORED |
| Signal | Multi-select | Les 9 types de signaux |
| Date | Date range | Aujourd'hui, 7j, 30j, Custom |
| Score | Range slider | 0-100 |

**Card opportunité :**
- Badge signal coloré (pill shape)
- Nom entreprise (bold)
- Titre de l'opportunité
- Source + date + ville
- Score de pertinence (cercle 0-100)
- Actions rapides au hover

### 4.5 Fiche Opportunité (Détail)

**Sections :**
1. **Header** : Badge signal, Score, Nom entreprise (lien cliquable), Métadonnées
2. **Titre** : Titre complet de l'opportunité
3. **Résumé** : Résumé IA en 2-3 paragraphes
4. **Pourquoi cette opportunité** : Explication IA de la pertinence vs profil utilisateur
5. **Informations clés** : Montant, personne, lieu, date (selon le type de signal)
6. **Source** : Lien vers l'article original
7. **Actions** : Sauvegarder, Marquer contacté, Ignorer, Partager
8. **Notes** : Zone de texte pour notes personnelles (max 2000 caractères)

### 4.6 Fiche Entreprise

**Sections :**
1. **Header** : Logo placeholder, Nom, Secteur, Ville, Site web
2. **À propos** : Description de l'entreprise
3. **Informations** : Secteur, Taille, Ville, Site web
4. **Opportunités liées** : Liste des signaux détectés pour cette entreprise
5. **Actions** : Ajouter note, Exporter

### 4.7 Actions Utilisateur

| Action | Description | Déclencheur |
|--------|-------------|-------------|
| Voir détails | Ouvre la fiche complète | Clic sur card |
| Sauvegarder | Ajoute aux sauvegardés | Bouton ★ |
| Ajouter note | Commentaire personnel | Zone texte |
| Marquer contacté | Change le statut | Bouton ✓ |
| Ignorer | Masque l'opportunité | Bouton ✗ |
| Exporter CSV | Export des sauvegardées | Bouton Export |
| Voir source | Lien vers article original | Lien externe |

### 4.8 Workflow des Statuts

```
NEW ──► VIEWED ──► SAVED ──► CONTACTED
                     │
                     └──► IGNORED
```

| Statut | Couleur | Description | Déclencheur |
|--------|---------|-------------|-------------|
| NEW | `#3B82F6` Bleu | Jamais consultée | Création automatique |
| VIEWED | `#64748B` Gris | Opportunité ouverte | Clic sur la card |
| SAVED | `#F59E0B` Orange | Sauvegardée pour suivi | Clic bouton ★ |
| CONTACTED | `#10B981` Vert | Prospect contacté | Action manuelle |
| IGNORED | `#EF4444` Rouge | Opportunité écartée | Clic bouton ✗ |

### 4.9 Gestion des Sources Surveillées

**Page dédiée : `/sources`**

| Fonctionnalité | Description |
|----------------|-------------|
| Ajouter | Nom + URL du site web |
| Lister | Tableau avec : nom, URL, statut, date d'ajout |
| Activer/Désactiver | Toggle on/off |
| Modifier | Éditer nom/URL |
| Supprimer | Suppression avec confirmation |

**États des sources :**
- `ACTIVE` (vert) : Source prise en compte par l'agent
- `PAUSED` (gris) : Désactivé par l'utilisateur

**Note :** Pas de statut `ERROR` lié au parsing RSS puisque les sources sont consultées nativement par l'agent FIRE-1 lors de son scan web.

### 4.10 Notifications

| Canal | Contenu | Fréquence |
|-------|---------|-----------|
| **In-app** | Badge + centre de notifications | Temps réel |
| **Email** | Digest des nouvelles opportunités | Quotidien (8h) ou Hebdo (Lundi 8h) |

**Types de notifications :**
- Nouvelles opportunités (score > seuil configuré)
- Résumé hebdomadaire

### 4.11 Paramètres

**5 onglets verticaux :**

| Onglet | Contenu |
|--------|---------|
| **Profil** | Photo, Nom, Email, Téléphone |
| **Entreprise** | Mêmes champs que Onboarding Étape 1 |
| **Contexte business** | Mêmes champs que Onboarding Étapes 2-4 |
| **Notifications** | Fréquence email, Score minimum, Toggle in-app |
| **Sécurité** | Changer mot de passe, Sessions actives, Supprimer compte |

---

## 5. ARCHITECTURE DU SYSTÈME DE VEILLE — ENGINE

### 5.1 Décisions architecturales fondamentales

Quatre décisions fermes issues de la conception technique :

**Décision 1 — Infrastructure : Vercel uniquement (Option A)**

Tout tourne sur Vercel : frontend Next.js, API Routes, et engine. Le VPS séparé (Hetzner + Crawl4AI self-hosted) est une évolution V2. Pour le MVP, la simplicité opérationnelle prime — zéro DevOps, un seul déploiement, une seule infra à gérer.

**Décision 2 — Firecrawl SDK direct, pas de MCP**

Le MCP (Model Context Protocol) résout un problème précis : permettre à un agent IA qui prend des décisions de choisir autonomement quel outil appeler. L'engine de ce SaaS est un **pipeline déterministe** — chaque étape est connue à l'avance, l'ordre est fixe. Le MCP n'apporte aucune valeur dans ce contexte. On appelle le **SDK Firecrawl JS directement**.

**Décision 3 — Orchestration : Vercel Cron + QStash**

Vercel limite les fonctions serverless à **60 secondes**. Un scan Firecrawl Agent pour 100 utilisateurs dure 5-15 minutes. QStash (Upstash) découpe le travail : 1 Cron déclenche N messages indépendants, chacun traité isolément en < 60s avec retry automatique.

**Décision 4 — Architecture unifiée : un seul pilier FIRE-1**

L'agent FIRE-1 est le **seul moteur de collecte**. Les sources personnalisées des utilisateurs sont injectées directement dans le prompt de l'agent, qui les consulte nativement lors de son scan web. Il n'y a pas de pipeline RSS séparé.

**Justification :** FIRE-1 sait déjà naviguer sur n'importe quel site web et comprendre le contenu. Un pipeline RSS (parse XML → classification LLM) dupliquerait cette capacité avec une stack inférieure, plus de complexité, et un coût supplémentaire (Claude Haiku).

### 5.2 Vue d'ensemble de l'Engine

```
┌──────────────────────────────────────────────────────────────────┐
│                        ENGINE OVERVIEW                           │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  VERCEL CRON (Trigger) — 1×/jour à 6h00 Maroc                   │
│     │                                                            │
│     └──► Firecrawl Agent FIRE-1                                  │
│              │                                                   │
│              │  Veille exhaustive web                             │
│              │  + sources personnalisées user                     │
│              │  + concurrents                                     │
│              │  + presse marocaine                                │
│              │                                                   │
│              ▼                                                   │
│         [PIPELINE DE TRAITEMENT]                                 │
│           Déduplication → Company Resolver → Scoring → Matching  │
│              │                                                   │
│              ▼                                                   │
│         [DELIVERY]                                               │
│           Dashboard Feed + Email Digest + Notifications In-App   │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 5.3 Infrastructure complète

```
┌──────────────────────────────────────────────────────────────────┐
│                    VERCEL INFRASTRUCTURE                         │
│                                                                  │
│  vercel.json — Crons                                             │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │  "0 5 * * *"   →  /api/engine/trigger  (6h Maroc = 5h UTC)│ │
│  │  "0 7 * * *"   →  /api/notify/digest   (8h Maroc = 7h UTC)│ │
│  └────────────────────────────────────────────────────────────┘ │
│                                                                  │
└──────────────────┬───────────────────────────────────────────────┘
                   │
        ┌──────────┴──────────┐
        ▼                     ▼
┌───────────────┐    ┌──────────────────┐
│  QStash       │    │  Firecrawl API   │
│  (Upstash)    │    │  (Cloud)         │
│               │    │                  │
│  Queue async  │    │  Agent FIRE-1    │
│  Retry × 3    │    │  SDK JS direct   │
│  Dead letter  │    │  asyncScrapeUrl  │
└───────────────┘    └──────────────────┘
        │
        ▼
┌──────────────────────────────────────┐
│  NEON PostgreSQL (via Prisma)        │
│  + Upstash Redis (cache optionnel)   │
└──────────────────────────────────────┘
```

### 5.4 Firecrawl Agent FIRE-1 — Pilier unique

#### 5.4.1 Principe

L'agent FIRE-1 est un **agent IA autonome** qui reçoit un contexte business complet et scanne le web de manière autonome. Il navigue, clique, explore les pages et retourne des données structurées selon un schema JSON fourni. Les sources personnalisées de l'utilisateur sont injectées dans le prompt : l'agent les consulte nativement en plus de son exploration libre du web.

```
UserProfile + WatchedSources (BDD)
    │
    ▼
buildAgentPrompt()        ← Prompt dynamique : ICP + signaux + sources perso
    │
    ▼
firecrawl.asyncScrapeUrl  ← Agent FIRE-1 lancé en asynchrone
    │
    ▼ (polling 15s)
Résultats JSON structurés
    │
    ▼
Pipeline de traitement
```

#### 5.4.2 Stratégie de mutualisation

**Problème :** 100 users × 75 crédits/scan × 30j = coût prohibitif.

**Solution :** Grouper les utilisateurs par profil similaire (même secteurs cibles + mêmes signaux) et lancer **un seul agent pour le groupe**. Les résultats sont ensuite dispatchés à chaque membre selon son score individuel.

La clé de groupement est : `SORT(target_sectors) + "|" + SORT(signals_of_interest)`.

Lors de la fusion du groupe, on fusionne (union dédupliquée) : mots-clés, localisations, concurrents, et **sources surveillées** de chaque membre.

**Impact :** Si 20 users ont le même profil "ESN + Nominations + Recrutements", on lance **1 agent** au lieu de 20. Réduction de coût : **80-95%**.

#### 5.4.3 Prompt Template dynamique

Le prompt est construit entièrement depuis la BDD. Aucun signal n'est hardcodé dans le code — conformément à l'exigence d'abstraction (§11.6). Les sources personnalisées sont injectées dans une section dédiée du prompt.

```typescript
// lib/engine/prompt-builder.ts

export async function buildAgentPrompt(profile: MergedGroupProfile): Promise<string> {
  // Signaux lus depuis la BDD — abstrait, pas hardcodé
  const signals = await db.signal.findMany({
    where: { is_active: true, code: { in: profile.signals_of_interest } }
  });
  const activeSignals = signals
    .map(s => `- ${s.code} — ${s.name}: ${s.description}`)
    .join('\n');

  const keywordsSection = profile.keywords?.length
    ? `\n## MOTS-CLÉS SPÉCIFIQUES\nSurveille: ${profile.keywords.join(', ')}`
    : '';

  const competitorsSection = profile.competitors?.length
    ? `\n## CONCURRENTS À SURVEILLER\nSurveille l'activité de : ${profile.competitors.join(', ')}`
    : '';

  const watchedSourcesSection = profile.watched_sources?.length
    ? `\n\nSOURCES PERSONNALISÉES (consulte spécifiquement ces sites) :\n${profile.watched_sources.map(s => `- ${s.name}: ${s.url}`).join('\n')}`
    : '';

  return `
Tu es un agent de veille business spécialisé sur le marché marocain.
Date d'aujourd'hui : ${new Date().toLocaleDateString('fr-MA')}

## CIBLE IDÉALE (ICP)
- Secteurs cibles : ${profile.target_sectors.join(', ')}
- Tailles : ${profile.target_sizes.join(', ')}
- Zones géographiques : ${profile.target_locations.join(', ')}
- Décideurs visés : ${profile.target_decision_makers.join(', ')}
${keywordsSection}

## SIGNAUX À DÉTECTER
${activeSignals}

## MISSION
Scanne TOUTES les actualités business des dernières 24h qui représentent
une OPPORTUNITÉ COMMERCIALE pour des entreprises ciblant les secteurs ci-dessus.
Tu dois être EXHAUSTIF : ne rate aucune opportunité.
${competitorsSection}

## SOURCES À CONSULTER
Sources prioritaires (presse économique marocaine) :
medias24.com | leconomiste.com | lematin.ma | lavieeco.com | challenge.ma | aujourdhui.ma
${watchedSourcesSection}

IMPORTANT : Ces sources sont prioritaires mais ne te limite PAS à elles.
Explore aussi tout autre site pertinent du web marocain.

## FORMAT DE SORTIE
Retourne UNIQUEMENT un JSON valide selon le schéma fourni, sans texte autour.
  `.trim();
}
```

#### 5.4.4 Schema de sortie Zod

```typescript
// lib/engine/schemas.ts

import { z } from 'zod';

export const OpportunityOutputSchema = z.object({
  opportunities: z.array(z.object({
    company_name: z.string(),
    signal_code: z.string(),   // Validé contre BDD post-parsing — pas d'enum hardcodé
    title: z.string().max(200),
    summary: z.string().max(1000),
    details: z.object({
      amount: z.string().optional(),
      person_name: z.string().optional(),
      person_role: z.string().optional(),
      location: z.string().optional(),
      date: z.string().optional(),
    }).optional(),
    source_url: z.string().url(),
    source_name: z.string(),
    published_date: z.string(),
    relevance_reason: z.string().max(500),
    confidence_score: z.number().min(0).max(100),
  }))
});

export type OpportunityOutput = z.infer<typeof OpportunityOutputSchema>;
```

#### 5.4.5 Service Agent Firecrawl

```typescript
// lib/engine/firecrawl-agent.service.ts

import FirecrawlApp from '@mendable/firecrawl-js';
import { zodToJsonSchema } from 'zod-to-json-schema';
import { OpportunityOutputSchema } from './schemas';
import { buildAgentPrompt } from './prompt-builder';

const firecrawl = new FirecrawlApp({ apiKey: process.env.FIRECRAWL_API_KEY! });

export async function runGroupScan(mergedProfile: MergedGroupProfile): Promise<OpportunityOutput> {
  const prompt = await buildAgentPrompt(mergedProfile);

  // SDK direct — pas de MCP
  const agentJob = await firecrawl.asyncScrapeUrl('', {
    agent: {
      model: 'FIRE-1',
      prompt,
      schema: zodToJsonSchema(OpportunityOutputSchema),
    }
  });

  // Polling jusqu'à completion (max 10 minutes)
  const result = await pollAgentUntilDone(agentJob.id, {
    maxAttempts: 40,
    intervalMs: 15_000,
  });

  const parsed = OpportunityOutputSchema.safeParse(result.data);
  if (!parsed.success) {
    console.error('[Engine] Schema validation failed:', parsed.error);
    return { opportunities: [] };
  }

  return parsed.data;
}
```

### 5.5 Pipeline de Traitement (4 étapes)

```
Raw Data (Agent FIRE-1)
    │
    ▼
[1] DÉDUPLICATION
    └─ signal_type + company + date ±7j = doublon → skip
    │
    ▼
[2] NORMALISATION ENTREPRISE
    └─ resolveOrCreateCompany() → upsert DetectedCompany
    │
    ▼
[3] SCORING (0-100 par user)
    └─ Comparaison opportunité vs profil ICP user
    │
    ▼
[4] MATCHING & STOCKAGE
    └─ UserOpportunity créée pour chaque user pertinent
    └─ Notification créée si score >= seuil configuré
```

#### 5.5.1 Déduplication

```typescript
// lib/engine/pipeline/deduplication.ts

export async function isDuplicate(raw: RawOpportunity): Promise<boolean> {
  const company = await db.detectedCompany.findFirst({
    where: { normalized_name: normalizeCompanyName(raw.company_name) }
  });
  if (!company) return false;

  const publishedDate = new Date(raw.published_date);

  const existing = await db.opportunity.findFirst({
    where: {
      detected_company_id: company.id,
      signal_type: raw.signal_code,
      published_date: {
        gte: subDays(publishedDate, 7),
        lte: addDays(publishedDate, 7)
      }
    }
  });
  return !!existing;
}

export function normalizeCompanyName(name: string): string {
  return name
    .toLowerCase()
    .normalize('NFD').replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9\s]/g, '')
    .replace(/\s+(sa|sarl|sas|sasu|ltd|inc|group|groupe|holding|ste|societe)$/i, '')
    .replace(/\s+/g, ' ')
    .trim();
}
```

#### 5.5.2 Scoring (0-100)

```typescript
// lib/engine/pipeline/scoring.ts

const WEIGHTS = {
  sector_match:   30,
  signal_match:   25,
  size_match:     20,
  location_match: 15,
  keywords_match: 10,
} as const;

export function scoreOpportunity(
  opportunity: Opportunity & { detected_company: DetectedCompany },
  profile: UserProfile
): number {
  let score = 0;

  // Secteur : 30 pts (15 si inconnu — bénéfice du doute)
  if (opportunity.detected_company.sector) {
    if (profile.target_sectors.includes(opportunity.detected_company.sector))
      score += WEIGHTS.sector_match;
  } else {
    score += 15;
  }

  // Signal : 25 pts
  if (profile.signals_of_interest.includes(opportunity.signal_type))
    score += WEIGHTS.signal_match;

  // Taille : 20 pts (10 si inconnue)
  if (opportunity.detected_company.size) {
    if (profile.target_sizes.includes(opportunity.detected_company.size))
      score += WEIGHTS.size_match;
  } else {
    score += 10;
  }

  // Localisation : 15 pts ("National" = match auto)
  const oppLocation = opportunity.details_location ?? opportunity.detected_company.city;
  if (oppLocation) {
    const isNational = profile.target_locations.some(l => l.toLowerCase() === 'national');
    if (isNational || profile.target_locations.some(loc =>
      oppLocation.toLowerCase().includes(loc.toLowerCase())))
      score += WEIGHTS.location_match;
  }

  // Mots-clés : 10 pts
  if (profile.keywords?.length) {
    const content = `${opportunity.title} ${opportunity.summary}`.toLowerCase();
    if (profile.keywords.some(kw => content.includes(kw.toLowerCase())))
      score += WEIGHTS.keywords_match;
  }

  return Math.min(score, 100);
}
```

### 5.6 API Routes Engine

#### Route Trigger — Cron Entry Point

```typescript
// app/api/engine/trigger/route.ts
// Déclenché par Vercel Cron : "0 5 * * *"

import { Client } from '@upstash/qstash';
import { buildUserGroups } from '@/lib/engine/mutualizer';

const qstash = new Client({ token: process.env.QSTASH_TOKEN! });

export async function GET(request: Request) {
  if (request.headers.get('authorization') !== `Bearer ${process.env.CRON_SECRET}`) {
    return new Response('Unauthorized', { status: 401 });
  }

  const groups = await buildUserGroups();

  // Un message QStash par GROUPE (pas par user) — mutualisation
  await qstash.batchPublish(groups.map(group => ({
    url: `${process.env.VERCEL_URL}/api/engine/process`,
    body: JSON.stringify({
      groupKey: group.groupKey,
      userIds: group.userIds,
      mergedProfile: group.mergedProfile,
    }),
    headers: { 'Content-Type': 'application/json' },
    retries: 3,
    timeout: '900s',
  })));

  return Response.json({ dispatched: groups.length });
}
```

#### Route Process — QStash Worker

```typescript
// app/api/engine/process/route.ts
// Reçoit les messages QStash — un groupe à la fois

import { verifySignatureAppRouter } from '@upstash/qstash/nextjs';

async function handler(request: Request) {
  const { groupKey, userIds, mergedProfile } = await request.json();

  const rawResult = await runGroupScan(mergedProfile);

  const allUsers = await db.user.findMany({
    where: { onboarding_completed: true },
    include: { user_profile: true, notification_settings: true }
  });

  for (const raw of rawResult.opportunities) {
    if (await isDuplicate(raw)) continue;

    const company = await resolveOrCreateCompany(raw.company_name, raw.details?.location);
    const signal = await db.signal.findUnique({ where: { code: raw.signal_code } });

    const opportunity = await db.opportunity.create({
      data: {
        detected_company_id: company.id,
        signal_id: signal?.id,
        signal_type: raw.signal_code,
        title: raw.title,
        summary: raw.summary,
        details_amount:      raw.details?.amount,
        details_person_name: raw.details?.person_name,
        details_person_role: raw.details?.person_role,
        details_location:    raw.details?.location,
        source_url:          raw.source_url,
        source_name:         raw.source_name,
        published_date:      new Date(raw.published_date),
        relevance_reason:    raw.relevance_reason,
        expires_at:          addDays(new Date(), 90),
      },
      include: { detected_company: true }
    });

    await matchAndStore(opportunity, allUsers);
  }

  return Response.json({ processed: rawResult.opportunities.length });
}

export const POST = verifySignatureAppRouter(handler);
```

### 5.7 Flux complet bout en bout

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

5h00 UTC = 6h00 Maroc — SCAN QUOTIDIEN
  │
  └─► Vercel Cron → GET /api/engine/trigger
        │
        ▼
       buildUserGroups() → N groupes mutualisés
        │
        ▼
       QStash.batchPublish(N messages) → parallèle
        │
        │  Pour chaque groupe (POST /api/engine/process) :
        │
        ├─► buildAgentPrompt(mergedProfile)    ← depuis BDD + sources perso
        ├─► firecrawl.asyncScrapeUrl (FIRE-1)  ← SDK direct
        ├─► polling 15s × max 40
        │
        └─► Pour chaque raw opportunity :
              ├─► isDuplicate() → skip si oui
              ├─► resolveOrCreateCompany()
              ├─► db.signal.findUnique({ code }) ← abstrait
              ├─► db.opportunity.create()
              └─► matchAndStore(opportunity, allUsers)
                    ├─► scoreOpportunity() → 0-100
                    ├─► db.userOpportunity.upsert()
                    └─► db.notification.create() si score >= seuil

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

7h00 UTC = 8h00 Maroc — EMAIL DIGEST
  │
  └─► Vercel Cron → GET /api/notify/digest
        │
        ▼
       Users avec email_frequency = DAILY (ou WEEKLY le lundi)
         ├─► Nouvelles opps avec score >= min_score
         ├─► Skip si 0 opps
         └─► Resend.emails.send(OpportunityDigestEmail)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 5.8 Arborescence des fichiers Engine

```
lib/
└── engine/
    ├── index.ts
    ├── config.ts                       ← Constantes configurables
    ├── constants.ts                    ← Sources prédéfinies (6 médias marocains)
    ├── schemas.ts                      ← Zod schemas partagés
    ├── types.ts                        ← Types TypeScript
    ├── auth.ts                         ← verifyCronSecret()
    ├── prompt-builder.ts               ← Prompts dynamiques (BDD + sources user)
    ├── mutualizer.ts                   ← Groupement users + fusion sources
    ├── firecrawl-agent.service.ts      ← Scan FIRE-1 via SDK
    ├── pipeline/
    │   ├── index.ts                    ← processRawOpportunity()
    │   ├── deduplication.ts
    │   ├── company-resolver.ts
    │   ├── scoring.ts
    │   └── matcher.ts
    └── delivery/
        └── email-digest.service.ts

app/api/
├── engine/
│   ├── trigger/route.ts               ← Cron → QStash dispatch (groupes)
│   └── process/route.ts               ← QStash worker
└── notify/
    └── digest/route.ts
```

---

## 6. SPÉCIFICATIONS FONCTIONNELLES MVP

### 6.1 Liste des Fonctionnalités (10)

| # | Fonctionnalité | Priorité | Description |
|---|----------------|----------|-------------|
| F1 | Authentification | 🔴 Critique | Inscription, connexion, déconnexion, mot de passe oublié |
| F2 | Onboarding intelligent | 🔴 Critique | Wizard 5 étapes : entreprise, cible, signaux, contexte, sources |
| F3 | Dashboard opportunités | 🔴 Critique | Feed personnalisé avec filtres (statut, signal, date, score) |
| F4 | Fiche opportunité | 🔴 Critique | Détail complet avec notes |
| F5 | Fiche entreprise | 🔴 Critique | Profil entreprise avec timeline signaux |
| F6 | Système de statuts | 🔴 Critique | NEW → VIEWED → SAVED → CONTACTED → IGNORED |
| F7 | Notifications in-app | 🟠 Haute | Centre de notifications + badges |
| F8 | Notifications email | 🟠 Haute | Digest quotidien/hebdomadaire |
| F9 | Gestion sources surveillées | 🟠 Haute | CRUD sources personnalisées (max 10) |
| F10 | Paramètres utilisateur | 🟠 Haute | Profil, entreprise, contexte, notifications, sécurité |

### 6.2 Fonctionnalités retirées du MVP

| Fonctionnalité | Raison | Prévu en |
|----------------|--------|----------|
| Watchlists personnalisées | Complexité UX, validation concept d'abord | V2 |
| Tags personnalisés | Simplifie l'interface, statuts suffisent | V2 |
| Filtre Secteur | Redondant avec le profiling automatique | — |
| Signaux personnalisés (prompts) | Complexité technique, valider les 9 fixes d'abord | V2 |
| Export CSV avancé | Export simple suffit pour MVP | V2 |
| Pipeline RSS indépendant | Sources intégrées dans l'agent FIRE-1 | Supprimé |
| MCP Firecrawl | Pipeline déterministe → SDK direct suffisant | V3 |
| VPS self-hosted (Crawl4AI) | Option A retenue, VPS en V2 | V2 |

---

## 7. ARCHITECTURE DES DONNÉES

### 7.1 Schéma Prisma complet

```prisma
// prisma/schema.prisma

generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

// ============================================
// UTILISATEURS & AUTHENTIFICATION
// ============================================

model User {
  id                   String    @id @default(cuid())
  email                String    @unique
  password_hash        String
  name                 String
  phone                String?
  avatar_url           String?
  email_verified       Boolean   @default(false)
  onboarding_completed Boolean   @default(false)
  onboarding_step      Int       @default(0)
  created_at           DateTime  @default(now())
  updated_at           DateTime  @updatedAt

  company               Company?
  user_profile          UserProfile?
  user_opportunities    UserOpportunity[]
  notifications         Notification[]
  notification_settings NotificationSettings?
  watched_sources       WatchedSource[]

  @@index([email])
}

model Company {
  id             String        @id @default(cuid())
  user_id        String        @unique
  name           String
  sector         CompanySector
  specialization String?
  size           CompanySize
  city           String
  website        String?
  description    String?
  created_at     DateTime      @default(now())
  updated_at     DateTime      @updatedAt

  user User @relation(fields: [user_id], references: [id], onDelete: Cascade)
}

// ============================================
// PROFIL UTILISATEUR (Onboarding enrichi)
// ============================================

model UserProfile {
  id      String @id @default(cuid())
  user_id String @unique

  target_sectors          CompanySector[]
  target_sizes            CompanySize[]
  target_locations        String[]
  target_decision_makers  DecisionMakerType[]
  signals_of_interest     SignalType[]

  // Contexte Business (Étape 4 — Optionnel)
  products_services String?           @db.Text
  problems_solved   String?           @db.Text
  ideal_clients     String?           @db.Text
  keywords          String[]
  seasonality       SeasonalityPeriod[]
  competitors       String[]

  created_at DateTime @default(now())
  updated_at DateTime @updatedAt

  user User @relation(fields: [user_id], references: [id], onDelete: Cascade)
}

// ============================================
// SOURCES SURVEILLÉES (sites web personnalisés)
// ============================================

model WatchedSource {
  id         String       @id @default(cuid())
  user_id    String
  name       String
  url        String
  is_active  Boolean      @default(true)
  created_at DateTime     @default(now())
  updated_at DateTime     @updatedAt

  user User @relation(fields: [user_id], references: [id], onDelete: Cascade)

  @@index([user_id])
  @@index([is_active])
}

// ============================================
// SIGNAUX BUSINESS — ARCHITECTURE ABSTRAITE
// Préparé pour signaux custom V2
// ============================================

model Signal {
  id          String        @id @default(cuid())
  code        String        @unique
  name        String
  description String?
  color       String
  icon        String?
  type        SignalCategory @default(SYSTEM)

  // Champs V2 — signaux personnalisés (non utilisés en V1)
  prompt_template String?   @db.Text
  created_by      String?
  company_id      String?
  config          Json?

  is_active  Boolean  @default(true)
  created_at DateTime @default(now())

  opportunities Opportunity[]

  @@index([type])
  @@index([code])
}

// ============================================
// ENTREPRISES DÉTECTÉES
// ============================================

model DetectedCompany {
  id              String        @id @default(cuid())
  name            String
  normalized_name String
  sector          CompanySector?
  size            CompanySize?
  city            String?
  website         String?
  linkedin_url    String?
  logo_url        String?
  description     String?       @db.Text
  created_at      DateTime      @default(now())
  updated_at      DateTime      @updatedAt

  opportunities Opportunity[]

  @@unique([normalized_name, city])
  @@index([normalized_name])
  @@index([sector])
}

// ============================================
// OPPORTUNITÉS
// ============================================

model Opportunity {
  id                  String     @id @default(cuid())
  detected_company_id String
  signal_id           String?
  signal_type         SignalType
  title               String
  summary             String     @db.Text

  details_amount      String?
  details_person_name String?
  details_person_role String?
  details_location    String?
  details_date        String?

  source_url      String
  source_name     String
  published_date  DateTime?
  relevance_reason String?  @db.Text
  raw_data         Json?
  created_at       DateTime @default(now())
  expires_at       DateTime

  detected_company   DetectedCompany  @relation(fields: [detected_company_id], references: [id])
  signal             Signal?          @relation(fields: [signal_id], references: [id])
  user_opportunities UserOpportunity[]

  @@index([detected_company_id])
  @@index([signal_type])
  @@index([created_at])
}

// ============================================
// RELATION USER <-> OPPORTUNITY
// ============================================

model UserOpportunity {
  id             String            @id @default(cuid())
  user_id        String
  opportunity_id String
  status         OpportunityStatus @default(NEW)
  score          Int               @default(0)
  notes          String?           @db.Text
  viewed_at      DateTime?
  saved_at       DateTime?
  contacted_at   DateTime?
  ignored_at     DateTime?
  created_at     DateTime          @default(now())
  updated_at     DateTime          @updatedAt

  user        User        @relation(fields: [user_id], references: [id], onDelete: Cascade)
  opportunity Opportunity @relation(fields: [opportunity_id], references: [id], onDelete: Cascade)

  @@unique([user_id, opportunity_id])
  @@index([user_id, status])
  @@index([user_id, score])
  @@index([created_at])
}

// ============================================
// NOTIFICATIONS
// ============================================

model Notification {
  id         String           @id @default(cuid())
  user_id    String
  type       NotificationType
  title      String
  message    String
  data       Json?
  read       Boolean          @default(false)
  read_at    DateTime?
  created_at DateTime         @default(now())

  user User @relation(fields: [user_id], references: [id], onDelete: Cascade)

  @@index([user_id, read])
  @@index([created_at])
}

model NotificationSettings {
  id                  String         @id @default(cuid())
  user_id             String         @unique
  email_enabled       Boolean        @default(true)
  email_frequency     EmailFrequency @default(DAILY)
  email_time          String         @default("08:00")
  in_app_enabled      Boolean        @default(true)
  min_score_to_notify Int            @default(50)

  user User @relation(fields: [user_id], references: [id], onDelete: Cascade)
}

// ============================================
// ENUMS
// ============================================

enum CompanySector {
  ESN_IT
  CONSEIL
  AGENCE_MARKETING
  CADEAUX_ENTREPRISE
  HOTELLERIE_TOURISME
  IMMOBILIER
  FORMATION
  RECRUTEMENT
  FINANCE_ASSURANCE
  INDUSTRIE
  IMPORT_EXPORT
  SANTE
  RETAIL
  BTP
  SERVICES
  EDUCATION
  AUTRE
}

enum CompanySize {
  TPE
  PME
  ETI
  GE
}

enum SignalType {
  LEVEE_FONDS
  NOMINATION
  RECRUTEMENT
  OUVERTURE
  EVENEMENT
  FUSION_ACQUISITION
  LANCEMENT_PRODUIT
  APPEL_OFFRES
  RECOMPENSE
}

enum SignalCategory {
  SYSTEM
  CUSTOM
}

enum DecisionMakerType {
  DG_CEO
  DIRECTEUR_ACHATS
  DRH
  DSI
  DIRECTEUR_MARKETING
  DIRECTEUR_COMMERCIAL
  DAF
}

enum SeasonalityPeriod {
  Q1
  Q2
  Q3
  Q4
  RAMADAN
  ETE
  RENTREE
  FIN_ANNEE
}

enum OpportunityStatus {
  NEW
  VIEWED
  SAVED
  CONTACTED
  IGNORED
}

enum NotificationType {
  NEW_OPPORTUNITY
  DAILY_DIGEST
  WEEKLY_DIGEST
  SYSTEM
}

enum EmailFrequency {
  REALTIME
  DAILY
  WEEKLY
  NEVER
}
```

### 7.2 Diagramme des relations

```
User
 │
 ├── 1:1 ── Company
 │
 ├── 1:1 ── UserProfile (ICP + Contexte)
 │
 ├── 1:N ── WatchedSource (max 10)
 │
 ├── 1:1 ── NotificationSettings
 │
 ├── 1:N ── Notification
 │
 └── 1:N ── UserOpportunity
                 │
                 └── N:1 ── Opportunity
                                │
                                ├── N:1 ── DetectedCompany
                                │
                                └── N:1 ── Signal
```

---

## 8. ENDPOINTS API

### 8.1 Authentification

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/auth/register` | Inscription |
| POST | `/api/auth/login` | Connexion |
| POST | `/api/auth/logout` | Déconnexion |
| POST | `/api/auth/forgot-password` | Mot de passe oublié |
| POST | `/api/auth/reset-password` | Réinitialiser mot de passe |
| GET | `/api/auth/me` | Profil utilisateur connecté |

### 8.2 Onboarding

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/onboarding/status` | Statut de l'onboarding |
| POST | `/api/onboarding/step/1` | Sauvegarder étape 1 (Entreprise) |
| POST | `/api/onboarding/step/2` | Sauvegarder étape 2 (ICP) |
| POST | `/api/onboarding/step/3` | Sauvegarder étape 3 (Signaux) |
| POST | `/api/onboarding/step/4` | Sauvegarder étape 4 (Contexte) |
| POST | `/api/onboarding/step/5` | Sauvegarder étape 5 (Sources) |
| POST | `/api/onboarding/complete` | Marquer comme terminé |

### 8.3 Opportunités

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/opportunities` | Liste paginée et filtrée |
| GET | `/api/opportunities/:id` | Détail d'une opportunité |
| PATCH | `/api/opportunities/:id/status` | Changer le statut |
| PATCH | `/api/opportunities/:id/notes` | Mettre à jour les notes |
| GET | `/api/opportunities/export` | Export CSV des sauvegardées |

### 8.4 Entreprises détectées

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/companies/:id` | Détail d'une entreprise |
| GET | `/api/companies/:id/opportunities` | Opportunités liées |

### 8.5 Sources surveillées

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/sources` | Liste des sources |
| POST | `/api/sources` | Ajouter une source |
| PATCH | `/api/sources/:id` | Modifier une source |
| DELETE | `/api/sources/:id` | Supprimer une source |
| POST | `/api/sources/:id/toggle` | Activer/désactiver |

### 8.6 Notifications

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/notifications` | Liste des notifications |
| PATCH | `/api/notifications/:id/read` | Marquer comme lue |
| POST | `/api/notifications/read-all` | Tout marquer comme lu |
| GET | `/api/notifications/settings` | Paramètres notifications |
| PATCH | `/api/notifications/settings` | Modifier paramètres |

### 8.7 Engine (internal)

| Méthode | Endpoint | Description | Auth |
|---------|----------|-------------|------|
| GET | `/api/engine/trigger` | Déclenche les scans (Cron) | CRON_SECRET |
| POST | `/api/engine/process` | Process un groupe (QStash) | QStash signature |
| GET | `/api/notify/digest` | Envoie les digests email | CRON_SECRET |

### 8.8 Paramètres

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET/PATCH | `/api/settings/profile` | Profil utilisateur |
| GET/PATCH | `/api/settings/company` | Infos entreprise |
| GET/PATCH | `/api/settings/business-context` | Contexte business |
| POST | `/api/settings/password` | Changer mot de passe |
| DELETE | `/api/settings/account` | Supprimer compte |

---

## 9. EXIGENCES UI/UX

### 9.1 Design System — Charte Graphique Light Mode

> **Version validée :** Light Mode (Tech & Bold)

#### Direction Artistique

| Principe | Description |
|----------|-------------|
| **Précision** | L'information essentielle en un coup d'œil |
| **Vitesse** | Design optimisé pour la prise de décision en secondes |
| **Confiance** | Une esthétique premium qui inspire la crédibilité |
| **Action** | Chaque écran pousse vers le prochain geste commercial |

#### Palette de couleurs — Primary (CTAs & Actions)

| Nom | Hex | Usage |
|-----|-----|-------|
| Primary 900 | `#0F172A` | Textes forts, headers |
| Primary 700 | `#1E3A5F` | Boutons primaires, CTAs |
| Primary 500 | `#2563EB` | Liens, éléments interactifs |
| Primary 100 | `#DBEAFE` | Backgrounds légers, hover |

#### Accent Tech — Cyan

| Nom | Hex | Usage |
|-----|-----|-------|
| Cyan 600 | `#0891B2` | Accents forts |
| Cyan 500 | `#06B6D4` | Badges tech, highlights |
| Cyan 400 | `#22D3EE` | Hover states |
| Cyan 100 | `#CFFAFE` | Backgrounds subtils |

#### Fond & Surfaces

| Nom | Hex | Usage |
|-----|-----|-------|
| White | `#FFFFFF` | Fond principal |
| Slate 50 | `#F8FAFC` | Fond alternatif |
| Slate 100 | `#F1F5F9` | Cards, sections |
| Slate 200 | `#E2E8F0` | Bordures, séparateurs |

#### Texte & Neutres

| Nom | Hex | Usage |
|-----|-----|-------|
| Slate 900 | `#0F172A` | Texte principal |
| Slate 700 | `#334155` | Texte secondaire |
| Slate 500 | `#64748B` | Texte désactivé |
| Slate 300 | `#CBD5E1` | Placeholders |

#### Sémantiques

| Nom | Hex | Usage |
|-----|-----|-------|
| Success | `#10B981` | Validations |
| Warning | `#F59E0B` | Alertes |
| Error | `#EF4444` | Erreurs |
| Info | `#3B82F6` | Informations |

#### Couleurs des 9 signaux

| Signal | Couleur | Hex |
|--------|---------|-----|
| LEVEE_FONDS | Violet | `#8B5CF6` |
| NOMINATION | Bleu | `#3B82F6` |
| RECRUTEMENT | Vert | `#10B981` |
| OUVERTURE | Orange | `#F59E0B` |
| EVENEMENT | Rose | `#EC4899` |
| FUSION_ACQUISITION | Rouge | `#EF4444` |
| LANCEMENT_PRODUIT | Cyan | `#06B6D4` |
| APPEL_OFFRES | Lime | `#84CC16` |
| RECOMPENSE | Jaune | `#FBBF24` |

#### Typographie

| Style | Specs | Usage |
|-------|-------|-------|
| Display | 48px / Bold | Titres hero |
| Heading 1 | 36px / Bold | Titres de page |
| Heading 2 | 28px / Semibold | Titres de section |
| Heading 3 | 22px / Semibold | Sous-sections, cards |
| Body | 16px / Regular | Texte courant |
| Caption | 12px / Medium | Labels, badges |

**Police :** Inter (system sans-serif fallback)

#### Composants UI

**Boutons** — Primary : Background `#1E3A5F`, text white, radius 8px, height 44px | Secondary : Background transparent, border `#CBD5E1`, radius 8px, height 44px

**Cards** — Background White, Border 1px `#E2E8F0`, Border-radius 12px, Padding 20px, Shadow 0 1px 3px rgba(0,0,0,0.1)

**Inputs** — Height 44px, Border 1px `#E2E8F0`, Border-radius 8px, Focus 2px `#2563EB` outline

**Badges signaux** — Padding 4px 12px, Border-radius pill (9999px), Font 12px Medium

### 9.2 Pages de l'application (15 écrans)

| # | Page | Route | Auth |
|---|------|-------|------|
| 1 | Login | `/login` | Non |
| 2 | Register | `/register` | Non |
| 3 | Forgot Password | `/forgot-password` | Non |
| 4 | Reset Password | `/reset-password` | Token |
| 5 | Onboarding (5 étapes) | `/onboarding` | Oui |
| 6 | Dashboard | `/dashboard` | Oui |
| 7 | Opportunity Detail | `/opportunities/:id` | Oui |
| 8 | Company Detail | `/companies/:id` | Oui |
| 9 | Sources surveillées | `/sources` | Oui |
| 10 | Notifications | `/notifications` | Oui |
| 11 | Settings Profil | `/settings/profile` | Oui |
| 12 | Settings Entreprise | `/settings/company` | Oui |
| 13 | Settings Contexte | `/settings/context` | Oui |
| 14 | Settings Notifications | `/settings/notifications` | Oui |
| 15 | Settings Sécurité | `/settings/security` | Oui |

### 9.3 Navigation Sidebar

| Icône | Label | Route | Badge |
|-------|-------|-------|-------|
| LayoutDashboard | Dashboard | `/dashboard` | Nouvelles opps |
| Building2 | Entreprises | `/companies` | — |
| Globe | Sources | `/sources` | — |
| Bell | Notifications | `/notifications` | Non lues |
| Settings | Paramètres | `/settings` | — |

---

## 10. AUTHENTIFICATION & AUTORISATIONS

### 10.1 Solution : Better Auth

| Fonctionnalité | Support |
|----------------|---------|
| Email/Password | ✅ |
| Session-based | ✅ |
| Password hashing | ✅ (bcrypt) |
| CSRF Protection | ✅ |
| Remember me | ✅ |

### 10.2 Règles d'accès

| Ressource | Règle |
|-----------|-------|
| Opportunités | User voit uniquement SES UserOpportunity |
| Sources surveillées | User voit uniquement SES sources |
| Company | User voit uniquement SA company |
| Notifications | User voit uniquement SES notifications |
| Settings | User modifie uniquement SES paramètres |

---

## 11. RÈGLES MÉTIER

### 11.1 Scoring des opportunités

| Critère | Points max | Description |
|---------|------------|-------------|
| Match secteur | 30 | Secteur de l'entreprise = secteur cible (15 si inconnu) |
| Match signal | 25 | Type de signal dans les signaux d'intérêt |
| Match taille | 20 | Taille de l'entreprise = taille cible (10 si inconnue) |
| Match localisation | 15 | Ville = zone géographique cible ("National" = auto) |
| Match mots-clés | 10 | Mots-clés du profil présents dans l'opportunité |

**Score total = somme des critères matchés (0-100)**

### 11.2 Déduplication

**Entreprise :**
- Clé : `normalized_name` (lowercase, sans accents, sans ponctuation, sans suffixes SA/SARL)

**Opportunité :**
- Clé : `signal_type` + `company_id` + `published_date` (±7 jours)

### 11.3 Fraîcheur des données

| Règle | Valeur |
|-------|--------|
| Nouvelles opportunités affichées | Derniers 30 jours par défaut |
| Archivage automatique | Après 90 jours (expires_at) |
| Scan Agent Firecrawl | 1×/jour à 6h00 (heure Maroc) |
| Digest email | 8h00 (heure Maroc) |

### 11.4 Limites MVP

| Ressource | Limite |
|-----------|--------|
| Sources surveillées par user | 10 |
| Notes par opportunité | 2 000 caractères |
| Mots-clés profil | 20 |
| Concurrents listés | 10 |
| Opportunités dans digest email | 10 max |

### 11.5 Notifications

| Règle | Description |
|-------|-------------|
| Heure d'envoi | 8h00 heure Maroc (UTC+1) |
| Pas d'email si 0 opportunité | Aucun email envoyé |
| Score minimum | Configurable (défaut: 50) |
| Groupage | Par digest, pas 1 email par opportunité |

### 11.6 Directive Client — Architecture Abstraite

> **Citation Youssef Ghalem :** *"Possible que l'entreprise définisse ses propres événements à travers des prompts. Prends en compte cet aspect pour les next steps du SaaS — le plus le code est abstrait, le mieux c'est."*

**Principe d'abstraction appliqué au code :**

| Aspect | ❌ Hardcodé | ✅ Abstrait (ce qu'on fait) |
|--------|-------------|---------------------------|
| Signaux | `if signal === "LEVEE_FONDS"` | `db.signal.findMany()` |
| Couleurs | Hardcodées CSS | `Signal.color` depuis BDD |
| Prompts Agent | Template fixe | `buildAgentPrompt()` depuis BDD |
| Sources user | Hardcodées | Injectées dans le prompt depuis BDD |
| Scoring | Règles fixes | Config dans `WEIGHTS` |

**Ajouter un signal en V2 = un seul `INSERT INTO Signal` — zéro modification de code.**

---

## 12. CONTRAINTES TECHNIQUES

### 12.1 Performance

| Métrique | Cible |
|----------|-------|
| Temps chargement page | < 2 secondes |
| Temps réponse API | < 500ms |
| Disponibilité | 99% uptime |
| Utilisateurs simultanés | 100 |

### 12.2 Volumétrie Année 1

| Entité | Volume estimé |
|--------|---------------|
| Users | 500 |
| Detected_Companies | 10 000 |
| Opportunities | 50 000 |
| User_Opportunities | 250 000 |
| Notifications | 500 000 |
| Watched_Sources | 2 500 |

### 12.3 Sécurité

| Aspect | Mesure |
|--------|--------|
| Auth | Better Auth (sessions sécurisées) |
| Passwords | Hashés (bcrypt) |
| API publique | Routes protégées par middleware |
| Engine routes | CRON_SECRET + QStash signature |
| Data isolation | Row Level filtering (Prisma) |
| Transport | HTTPS forcé (Vercel) |
| Secrets | Variables d'environnement uniquement |

### 12.4 Limites Vercel à connaître

| Limite | Valeur | Contournement |
|--------|--------|---------------|
| Durée fonction serverless | 60s (Pro) | QStash découpe en micro-tâches |
| Taille payload | 4.5MB | Pagination des résultats |
| Crons simultanés | 2 | OK pour notre usage |

---

## 13. STACK TECHNIQUE

### 13.1 Frontend

| Outil | Version | Rôle |
|-------|---------|------|
| **React** | 18+ | Framework UI |
| **Next.js** | 14 (App Router) | Framework full-stack |
| **Tailwind CSS** | 3+ | Styling |
| **Shadcn UI** | Latest | Composants UI |

### 13.2 Backend & Base de données

| Outil | Rôle |
|-------|------|
| **Next.js** | Server Actions + API Routes |
| **Prisma** | ORM — type-safe |
| **Neon** | PostgreSQL serverless |
| **Better Auth** | Authentification |

### 13.3 Engine (Collecte & Traitement)

| Outil | Rôle | Note |
|-------|------|------|
| **Firecrawl JS SDK** | Agent FIRE-1 — veille web + sources user | SDK direct, **pas de MCP** |
| **QStash (Upstash)** | Queue de messages async | Résout timeout Vercel 60s |
| **Vercel Cron** | Déclencheurs temporels | Natif Next.js |

### 13.4 Librairies Internes

| Outil | Rôle |
|-------|------|
| **Nuqs** | State management URL |
| **Zustand** | State management global |
| **React Hook Form** | Formulaires |
| **Zod** | Validation schemas |
| **zod-to-json-schema** | Conversion Zod → JSON Schema pour Firecrawl |
| **Motion.dev** | Animations |
| **Next Safe Action** | Server Actions type-safe |
| **React Email** | Templates email |
| **date-fns** | Manipulation dates |

### 13.5 Services Externes

| Service | Rôle | Coût estimé/mois |
|---------|------|------------------|
| **Firecrawl** (Standard) | Agent FIRE-1 + scraping | ~$40-83 |
| **Resend** | Envoi emails transactionnels | ~$0-20 |
| **Vercel** (Pro) | Hosting + Cron + Functions | ~$20 |
| **Neon** (Launch) | PostgreSQL serverless | ~$19 |
| **Upstash** (QStash + Redis) | Queue + cache | ~$0-10 |

### 13.6 Variables d'environnement complètes

```bash
# Base de données
DATABASE_URL=postgresql://...

# Auth
BETTER_AUTH_SECRET=...

# Firecrawl — SDK direct
FIRECRAWL_API_KEY=fc-your-key

# QStash (Upstash)
QSTASH_TOKEN=...
QSTASH_CURRENT_SIGNING_KEY=...
QSTASH_NEXT_SIGNING_KEY=...

# Resend
RESEND_API_KEY=re-...

# Sécurité
CRON_SECRET=...
VERCEL_URL=https://ton-saas.vercel.app

# App
NEXT_PUBLIC_APP_URL=https://ton-saas.vercel.app
```

---

## 14. ESTIMATION DES COÛTS

### 14.1 Coûts mensuels infrastructure

| Service | Coût/mois |
|---------|-----------|
| Firecrawl Standard | $83 (sans mutualisation) / **~$40** (avec mutualisation ×5) |
| Vercel Pro | $20 |
| Neon Launch | $19 |
| Upstash (QStash + Redis) | $10 |
| Resend | $20 |
| **TOTAL** | **~$109-152/mois** |

### 14.2 Détail coûts Engine (100 users)

| Composant | Volume | Coût/mois |
|-----------|--------|-----------|
| Firecrawl Agent (avec mutualisation) | ~20 groupes × 75 crédits × 30j | **~$40** |
| QStash messages | ~1 000 messages/mois | $0 (free tier) |
| Resend emails | ~3 000 emails/mois | ~$10 |
| Vercel Cron | 2 crons/jour | Inclus Pro |
| **TOTAL ENGINE** | | **~$50/mois** |

### 14.3 Viabilité économique

| Métrique | Valeur |
|----------|--------|
| Coût infra/mois | ~$109-152 |
| Prix abonnement | 2 000 DH (~$200/mois) |
| Seuil rentabilité | **1 client payant** |
| Marge brute (10 clients) | ~$1 850/mois |
| Marge brute (50 clients) | ~$9 850/mois |

---

## 15. MÉTHODOLOGIE DE DÉVELOPPEMENT

### 15.1 Processus en 4 phases

```
PHASE 1 — SPÉCIFICATION (Karamo)
    └── Livrable : SPEC.md

PHASE 2 — DESIGN (Karamo)
    └── Livrable : Maquettes Figma + prototype HTML/CSS

PHASE 3 — PLANIFICATION (Claude Code)
    └── Livrable : PLAN.md (après relecture PRD)

PHASE 4 — IMPLÉMENTATION (Claude Code)
    └── Livrable : Code React/Next.js final
```

### 15.2 Règles d'or

1. **Charte graphique non-négociable** — Light Mode validé, palette complète
2. **Pas de code sans spec** — SPEC → DESIGN → PLAN → CODE
3. **Maquettes Figma font foi** — Résultat identique au design validé
4. **Zéro HTML/CSS classique** — React (.tsx) + Tailwind uniquement
5. **TypeScript strict** — `strict: true`, pas de `any`
6. **Desktop-first** — 1280px puis 640px
7. **PRD = boussole** — Toujours relire avant chaque sprint
8. **Code aux standards de l'industrie** — Propre, lisible, maintenable
9. **Planifier puis exécuter** — Jamais d'implémentation sans PLAN.md
10. **SDK direct sur MCP** — L'engine est déterministe, pas besoin d'abstraction MCP

### 15.3 Arborescence du projet

```
.
├── app/
│   ├── (auth)/
│   │   ├── login/
│   │   ├── register/
│   │   └── forgot-password/
│   ├── (app)/
│   │   ├── dashboard/
│   │   ├── opportunities/[id]/
│   │   ├── companies/[id]/
│   │   ├── sources/
│   │   ├── notifications/
│   │   └── settings/
│   └── api/
│       ├── auth/
│       ├── onboarding/
│       ├── opportunities/
│       ├── companies/
│       ├── sources/
│       ├── notifications/
│       ├── settings/
│       ├── engine/          ← trigger + process
│       └── notify/          ← digest
│
├── lib/
│   ├── db.ts                ← Prisma client
│   ├── auth.ts              ← Better Auth config
│   └── engine/              ← Tout le moteur de veille
│       ├── index.ts
│       ├── config.ts
│       ├── constants.ts
│       ├── schemas.ts
│       ├── types.ts
│       ├── auth.ts
│       ├── prompt-builder.ts
│       ├── mutualizer.ts
│       ├── firecrawl-agent.service.ts
│       ├── pipeline/
│       │   ├── index.ts
│       │   ├── deduplication.ts
│       │   ├── company-resolver.ts
│       │   ├── scoring.ts
│       │   └── matcher.ts
│       └── delivery/
│           └── email-digest.service.ts
│
├── components/
│   ├── ui/                  ← Shadcn UI
│   ├── dashboard/
│   ├── opportunities/
│   └── onboarding/
│
├── emails/                  ← React Email templates
├── prisma/
│   └── schema.prisma
│
└── docs/
    └── sprints/
        ├── sprint-01-auth/
        ├── sprint-02-onboarding/
        ├── sprint-03-dashboard/
        ├── sprint-04-engine/
        └── sprint-05-notifications/
```

---

## 16. PHASAGE DE L'IMPLÉMENTATION

### Sprint 1 — Fondations & Auth (Semaine 1-2)
- Setup projet (Next.js 14 + Tailwind + Shadcn UI)
- Base de données (Neon + Prisma + migrations)
- Seed initial : 9 signaux en BDD (`Signal.type = 'SYSTEM'`)
- Authentification (Better Auth)
- Layout principal (Sidebar + Header)
- Pages auth (Login, Register, Forgot/Reset password)

### Sprint 2 — Onboarding Intelligent (Semaine 3)
- Wizard 5 étapes avec navigation + progression
- Formulaires avec validations (Zod + React Hook Form)
- Persistence des données en BDD
- Redirection post-onboarding vers Dashboard

### Sprint 3 — Dashboard & Opportunités (Semaine 4-5)
- Dashboard feed (stats + filtres + cards)
- Fiche opportunité (détail complet)
- Fiche entreprise
- Système de statuts (NEW → CONTACTED)
- Barre de recherche

### Sprint 4 — Engine de Veille (Semaine 5-6)
- Firecrawl Agent service (SDK direct, polling, schema Zod)
- Prompt builder dynamique (BDD + sources user injectées)
- Mutualisation des groupes d'utilisateurs
- QStash integration (trigger + process)
- Pipeline complet (dédup + company-resolver + scoring + matcher)
- Vercel Cron configuration (vercel.json)
- Notifications in-app (création en temps réel)

### Sprint 5 — Notifications & Sources (Semaine 7)
- Centre notifications in-app
- Email Digest (React Email + Resend)
- Paramètres notifications (fréquence, score min)
- Gestion sources surveillées (CRUD + toggle)

### Sprint 6 — Paramètres & Finalisation (Semaine 8-9)
- Paramètres complets (5 onglets)
- Export CSV simple
- Tests + fixes
- Performance + cache (Upstash Redis optionnel)
- Documentation technique

---

## 17. INDICATEURS DE SUCCÈS

### 17.1 KPIs Produit

| Métrique | Cible Mois 1 | Cible Mois 6 |
|----------|-------------|-------------|
| Utilisateurs inscrits | 50 | 300 |
| Utilisateurs actifs (WAU) | 30 | 200 |
| Opportunités détectées | 2 000 | 20 000 |
| Taux complétion onboarding | > 80% | > 85% |
| Taux rétention J7 | > 50% | > 60% |
| Taux rétention J30 | > 30% | > 40% |

### 17.2 KPIs Engagement

| Métrique | Cible |
|----------|-------|
| Opportunités vues/user/semaine | > 20 |
| Opportunités sauvegardées/user/semaine | > 5 |
| Temps moyen par session | > 5 min |
| Taux ouverture email digest | > 40% |
| Sources surveillées ajoutées/user | > 2 |

### 17.3 KPIs Business

| Métrique | Cible Année 1 |
|----------|---------------|
| MRR | 100 000 DH |
| Clients payants | 50 |
| Churn mensuel | < 5% |
| NPS | > 40 |

### 17.4 KPIs Engine

| Métrique | Cible |
|----------|-------|
| Opportunités détectées/user/jour | > 5 (score > 0) |
| Taux de faux positifs (signaux mal classifiés) | < 10% |
| Taux de succès Firecrawl Agent | > 95% |
| Latence pipeline (raw → UserOpportunity) | < 2 min |

---

## 18. ROADMAP V2+

### 18.1 V2 — Signaux personnalisés & enrichissements

| Fonctionnalité | Description | Priorité |
|----------------|-------------|----------|
| **Signaux custom** | Créer ses propres signaux via prompts | Haute |
| **Watchlists** | Profils de veille personnalisés | Haute |
| **Tags personnalisés** | Labels custom pour organiser | Moyenne |
| **Intégrations CRM** | Sync HubSpot, Pipedrive, Airtable | Haute |
| **Export avancé** | Choix des colonnes, formats multiples | Moyenne |
| **Scan 2×/jour** | Augmenter la fréquence de détection | Moyenne |

### 18.2 V2 — Infrastructure Engine (VPS)

Quand le volume dépasse 500 users actifs, migrer l'engine vers un VPS Hetzner :

```
Vercel (frontend only)
    │
    │  HTTP REST
    ▼
VPS Hetzner CX31 (11€/mois)
├── n8n (orchestrateur workflows)
├── Crawl4AI Docker (scraping self-hosted, fallback si Firecrawl down)
└── Firecrawl (fallback sites protégés)
```

**Avantage :** À partir de 50 000 pages/mois, Crawl4AI self-hosted est 5x moins cher que Firecrawl Standard. Ajoute aussi une redondance en cas de panne Firecrawl (single point of failure résolu).

### 18.3 V2 — Signaux personnalisés : architecture

```
MVP (V1)
├── 9 signaux fixes (Signal.type = 'SYSTEM')
├── Architecture prête pour extension
└── prompt_template = null en BDD

V2
├── Interface création signal custom
├── Prompt utilisateur → Signal.prompt_template stocké
├── Signal.type = 'CUSTOM', created_by = user_id
└── buildAgentPrompt() injecte les signaux custom automatiquement
```

### 18.4 V3 — Scale & Intelligence

| Fonctionnalité | Description |
|----------------|-------------|
| **Interface conversationnelle** | Agent Claude + MCP Firecrawl pour recherche ad-hoc |
| **Enrichissement automatique** | Données OMPIC, LinkedIn, Crunchbase |
| **Multi-utilisateurs / équipes** | Workspaces partagés |
| **API publique** | Intégration tierce via API REST documentée |
| **Scoring ML** | Modèle de scoring entraîné sur les actions utilisateur |

---

## ANNEXES

### A. Sources prioritaires Agent Firecrawl

| Source | URL | Signaux couverts |
|--------|-----|-----------------|
| Médias24 | medias24.com | Levées, nominations, économie |
| L'Économiste | leconomiste.com | Business, nominations, finance |
| Le Matin | lematin.ma | Actualités entreprises |
| La Vie Éco | lavieeco.com | Économie, finance |
| Challenge | challenge.ma | Entreprises, classements |
| Aujourd'hui le Maroc | aujourdhui.ma | Business |
| OMPIC | ompic.ma | Créations entreprises |

### B. Décisions architecturales — Résumé

| Décision | Choix retenu | Alternative rejetée | Raison |
|----------|-------------|---------------------|--------|
| Infrastructure | Vercel uniquement (Option A) | VPS Hetzner (Option B) | Simplicité opérationnelle MVP |
| Scraping | Firecrawl SDK direct | MCP Firecrawl | Pipeline déterministe ≠ agent autonome |
| Collecte | Pilier unique FIRE-1 | Pipeline RSS séparé | FIRE-1 consulte nativement les sites web |
| Orchestration | QStash + Vercel Cron | BullMQ sur VPS | Cohérent avec Option A |
| Auth | Better Auth | NextAuth | Meilleure DX, plus moderne |
| DB | Neon (serverless PG) | PlanetScale, Supabase | Cohérent Vercel + Prisma |

### C. Changelog complet

| Version | Changement | Détail |
|---------|------------|--------|
| v4.0 | Engine documenté | Architecture engine complète ajoutée (§5) |
| v4.0 | Décision MCP | MCP Firecrawl explicitement rejeté — SDK direct |
| v4.0 | Décision infrastructure | Option A confirmée (Vercel), Option B (VPS) en V2 |
| v4.0 | QStash justifié | Problème timeout Vercel 60s documenté + solution |
| v4.0 | Mutualisation | Stratégie de groupement users (réduction coûts 80-95%) |
| v5.0 | **Pilier RSS supprimé** | Pipeline RSS indépendant supprimé (rss-parser + Claude Haiku) |
| v5.0 | **Architecture unifiée** | Un seul pilier : FIRE-1 avec sources user injectées dans le prompt |
| v5.0 | **Sources renommées** | RSSSource → WatchedSource (sites web, pas flux RSS) |
| v5.0 | **Dépendances réduites** | rss-parser, Anthropic SDK, p-map supprimés |
| v5.0 | **Crons simplifiés** | 2 au lieu de 3 |
| v5.0 | **ProcessedRSSItem supprimé** | Modèle Prisma plus nécessaire |
| v5.0 | **Coûts réduits** | Claude Haiku économisé (~$2-5/mois) |

---

## CHECKLIST PRÉ-IMPLÉMENTATION

- [ ] Compte Firecrawl créé + API Key (`FIRECRAWL_API_KEY`)
- [ ] Compte Neon créé + Database URL (`DATABASE_URL`)
- [ ] Compte Vercel créé + projet configuré
- [ ] Compte Resend créé + API Key (`RESEND_API_KEY`)
- [ ] Compte Upstash créé + QStash tokens (`QSTASH_TOKEN`, `QSTASH_CURRENT_SIGNING_KEY`, `QSTASH_NEXT_SIGNING_KEY`)
- [ ] `CRON_SECRET` généré (random 32 chars)
- [ ] Domaine acheté + DNS configuré sur Vercel
- [ ] Design system finalisé (Figma)
- [ ] Test Firecrawl Agent validé sur medias24.com + leconomiste.com
- [ ] Seed BDD : 9 signaux insérés (`Signal.type = 'SYSTEM'`)

---

**Fin du document**

*AI B2B Prospector — Marka Agency × IA5D Consulting — Mars 2026*