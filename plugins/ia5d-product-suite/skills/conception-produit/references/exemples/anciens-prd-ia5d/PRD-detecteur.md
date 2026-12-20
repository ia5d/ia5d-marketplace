# PRD COMPLET — DÉTECTEUR

> **Version** : 1.0 — MVP
> **Statut** : En cours de validation
> **Date** : Mars 2026
> **Client** : Marka Agency (Youssef Ghalem)
> **Auteur** : IA5D Consulting — Karamo Sylla

---

## CHANGELOG

| Version | Date | Changement | Détail |
|---------|------|------------|--------|
| v1.0 | Mars 2026 | Création initiale | PRD complet MVP — Engine OpenClaw, Deep Research onboarding, veille quotidienne multi-agent |

---

## TABLE DES MATIÈRES

1. [Contexte du Projet](#1-contexte-du-projet)
2. [Vision Produit](#2-vision-produit)
3. [Personas Utilisateurs](#3-personas-utilisateurs)
4. [Parcours Utilisateur](#4-parcours-utilisateur)
5. [Architecture du Système — Engine OpenClaw](#5-architecture-du-système--engine-openclaw)
6. [Spécifications Fonctionnelles MVP](#6-spécifications-fonctionnelles-mvp)
7. [Architecture des Données](#7-architecture-des-données)
8. [Endpoints API](#8-endpoints-api)
9. [Exigences UI/UX](#9-exigences-uiux)
10. [Authentification & Autorisations](#10-authentification--autorisations)
11. [Règles Métier](#11-règles-métier)
12. [Contraintes Techniques](#12-contraintes-techniques)
13. [Stack Technique](#13-stack-technique)
14. [Estimation des Coûts](#14-estimation-des-coûts)
15. [Phasage de l'Implémentation](#15-phasage-de-limplémentation)
16. [Indicateurs de Succès](#16-indicateurs-de-succès)
17. [Roadmap V2+](#17-roadmap-v2)

---

## 1. CONTEXTE DU PROJET

### 1.1 Résumé Exécutif

**Détecteur** est un outil de veille commerciale B2B propulsé par un agent IA autonome (OpenClaw). Il surveille quotidiennement les entreprises ciblées par l'utilisateur, explore le web, et détecte les signaux business exploitables — levées de fonds, nominations, ouvertures, événements à venir — pour les transformer en opportunités commerciales actionnables.

Contrairement aux approches classiques de scraping, Détecteur s'appuie sur un moteur d'agent IA complet (OpenClaw) capable de naviguer, comprendre et analyser le web comme un humain le ferait, avec la puissance de traitement d'un LLM.

### 1.2 Problème à Résoudre

Les entreprises B2B au Maroc identifient leurs opportunités commerciales de manière manuelle et réactive :

- Scrolling LinkedIn quotidien (1-2h/jour) sans méthodologie
- Lecture de la presse économique sans suivi structuré
- Découverte des mouvements des entreprises cibles trop tard — après les concurrents
- Aucune visibilité sur les événements à venir, les nominations ou les lancements chez les prospects
- Informations éparpillées sur des dizaines de sites web, impossibles à surveiller manuellement

Le problème fondamental : ce n'est pas un manque d'information — c'est un manque d'anticipation. Les outils existants réagissent à l'actualité publiée. Détecteur va chercher l'information directement à la source, sur les sites des entreprises cibles, avant que les médias ne la relaient.

### 1.3 Solution Proposée

Détecteur déploie un agent IA autonome qui :

- **Comprend le contexte business** de l'utilisateur via un Deep Research automatique à l'onboarding (pas de scraping limité au site web)
- **Surveille activement les entreprises cibles** — explore leurs sites web (pages événements, actualités, offres, équipe) pour détecter les mouvements
- **Explore le web au-delà des cibles** — presse économique, actualités sectorielles, annonces officielles pertinentes pour le profil utilisateur
- **Analyse et score chaque signal** selon le contexte business de l'utilisateur
- **Livre des opportunités actionnables** dans un dashboard avec scoring de pertinence et recommandations

### 1.4 Différence clé avec AI B2B Prospector

| Aspect | AI B2B Prospector | Détecteur |
|--------|-------------------|-----------|
| **Engine** | Firecrawl FIRE-1 (API cloud) | OpenClaw (agent IA autonome self-hosted) |
| **Onboarding** | 5 étapes manuelles | 3 étapes + Deep Research automatique |
| **Connaissance du profil** | Scraping du site utilisateur | Deep Research web complet (qualité supérieure) |
| **Surveillance** | Scan général web + sources RSS | Surveillance ciblée des entreprises cibles + exploration web |
| **Approche** | Réactive (collecte d'actus publiées) | Proactive (va chercher l'info à la source) |
| **Infrastructure** | Vercel-only serverless | VPS (OpenClaw) + Vercel (frontend) |
| **Sources utilisateur** | Max 10 sites web | Entreprises cibles illimitées |

### 1.5 Marché Cible

| Critère | Valeur |
|---------|--------|
| **Géographie** | Maroc (V1), puis UEMOA |
| **Segments** | PME (10-100 employés) |
| **Secteurs prioritaires** | ESN, Conseil, Agences marketing, Cadeaux d'entreprise, Hôtellerie, Immobilier, Formation, Recrutement |
| **Utilisateurs** | Dirigeants, Directeurs Commerciaux, Business Developers |

### 1.6 Positionnement

> **"Le premier outil de veille commerciale avec agent IA autonome qui surveille vos cibles et anticipe les opportunités — avant vos concurrents."**

Les outils internationaux (ZoomInfo, Cognism, Pharow) ne couvrent pas le Maroc. Les outils de veille classiques collectent des actualités publiées. Détecteur va directement sur les sites des entreprises cibles pour détecter les signaux en amont.

---

## 2. VISION PRODUIT

### 2.1 Proposition de Valeur

**Titre :** Anticipez chaque opportunité B2B au Maroc.

**Paragraphe explicatif :**
Détecteur déploie un agent IA autonome qui surveille quotidiennement les entreprises qui vous intéressent — leurs sites web, leurs pages événements, leurs actualités — et explore le web marocain pour détecter tout signal business pertinent. Vous êtes alerté dès qu'une entreprise cible prépare un événement, nomme un dirigeant, lance un produit ou ouvre de nouveaux locaux. Vous contactez les bons prospects au bon moment — avant vos concurrents.

**Formule de Steve Blank :**

> Nous aidons les entreprises B2B au Maroc à anticiper les opportunités commerciales en déployant un agent IA qui surveille leurs cibles, analyse leurs mouvements, et alerte dès qu'un signal business pertinent est détecté.

### 2.2 Bénéfices Clés

| Bénéfice | Description |
|----------|-------------|
| **Anticipez, ne réagissez plus** | L'agent va chercher l'info sur les sites des cibles avant que les médias ne la publient |
| **Zéro configuration complexe** | Donnez le nom de votre entreprise + votre site — le Deep Research fait le reste |
| **Surveillance ciblée** | Ajoutez les entreprises qui vous intéressent — l'agent les surveille pour vous |
| **Détection au-delà des cibles** | L'agent explore aussi le web pour trouver des opportunités que vous n'auriez pas cherchées |
| **100% adapté au Maroc** | Priorise les sources locales tout en explorant au-delà |

### 2.3 Scope MVP (V1)

| Inclus | Exclus (V2+) |
|--------|--------------|
| ✅ Agent IA OpenClaw (veille + Deep Research) | ❌ Enrichissement de données (OMPIC, LinkedIn) |
| ✅ Onboarding simplifié (3 étapes) | ❌ Outreach intégré |
| ✅ Deep Research automatique du profil entreprise | ❌ Multi-utilisateurs / équipes |
| ✅ Entreprises cibles illimitées | ❌ Intégrations CRM |
| ✅ 9 signaux business prédéfinis | ❌ API publique |
| ✅ Dashboard opportunités avec scoring | ❌ Signaux personnalisés (prompts) |
| ✅ Notifications in-app + email digest | ❌ Interface conversationnelle |
| ✅ Système de statuts | ❌ Watchlists personnalisées |
| ✅ Export CSV simple | ❌ Tags personnalisés |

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
> "Je connais les entreprises qui m'intéressent — hôtels qui ouvrent, boîtes qui grandissent, groupes qui organisent des événements. Mais je ne peux pas surveiller 50 sites web tous les jours pour voir ce qu'ils préparent. J'ai besoin d'un radar qui fait ça pour moi."

**Jobs to Be Done :**
1. Surveiller les mouvements des entreprises cibles (événements, recrutements, lancements)
2. Être le premier à contacter quand une opportunité se présente
3. Ne pas dépendre uniquement de l'actualité publiée — aller chercher l'info à la source
4. Gagner du temps en automatisant la veille quotidienne

**Pains :**
1. Les infos sur les entreprises cibles sont éparpillées sur leurs sites web
2. Découvre les mouvements des cibles trop tard (via la presse, après tout le monde)
3. Perd du temps à naviguer manuellement sur les sites de ses prospects
4. Pas de vision centralisée sur ce que préparent ses cibles

**Gains recherchés :**
1. Un radar automatique sur toutes ses entreprises cibles
2. Des alertes dès qu'une cible bouge (événement, nomination, lancement)
3. Un profil enrichi automatiquement de son entreprise pour du contexte IA pertinent
4. Des recommandations d'opportunités au-delà de ses cibles connues

### 3.2 Persona Secondaire : Le Directeur Commercial ESN

| Attribut | Valeur |
|----------|--------|
| **Poste** | Directeur Commercial |
| **Entreprise** | ESN de 30 personnes |
| **Équipe** | 3-5 commerciaux |
| **Objectif** | Signer 15-20 nouveaux clients/an |

**Besoin principal :** Alimenter ses commerciaux en leads qualifiés en surveillant les grands comptes cibles — détecter quand un prospect prépare un appel d'offres, nomme un nouveau DSI, ou lance un projet de transformation digitale.

---

## 4. PARCOURS UTILISATEUR

### 4.1 Vue d'Ensemble

```
INSCRIPTION (1 min)
  Google OAuth ou Email/Password
       │
       ▼
ONBOARDING SIMPLIFIÉ (3 min)
       │
       ├── Étape 1 : Votre entreprise (nom + site web)
       │              → Deep Research lancé en arrière-plan
       ├── Étape 2 : Entreprises cibles (noms + sites web)
       └── Étape 3 : Signaux business d'intérêt
       │
       ▼
DASHBOARD (Feed opportunités)
  Banderole "Vérifiez votre email" si non vérifié
  Résultats Deep Research visibles dans Paramètres
       │
       ▼
CONFIGURATION NOTIFICATIONS
  Fréquence rapports : quotidien / hebdomadaire
       │
       ▼
CYCLE QUOTIDIEN AUTOMATIQUE
  OpenClaw surveille → Analyse → Score → Livraison
```

### 4.2 Inscription

| Champ | Type | Obligatoire |
|-------|------|-------------|
| Nom complet | Text | ✅ |
| Email | Email | ✅ |
| Mot de passe | Password | ✅ (si email) |
| Google OAuth | Button | Alternative |

**Validations :**

| Champ | Règles |
|-------|--------|
| Nom complet | Min 2 caractères |
| Email | Format email valide, unicité |
| Mot de passe | Min 8 car., 1 majuscule, 1 chiffre |

**Vérification email :** Non bloquante. L'utilisateur accède directement au dashboard. Une banderole persistante en haut demande de vérifier l'email. L'email de vérification est envoyé automatiquement à l'inscription.

### 4.3 Onboarding Simplifié (3 étapes)

> **Objectif :** Comprendre le contexte business de l'utilisateur le plus rapidement possible, avec le minimum d'effort de sa part. Le Deep Research fait le gros du travail d'enrichissement.

---

**Étape 1 : Votre entreprise** ★ OBLIGATOIRE

| Champ | Type | Obligatoire | Description |
|-------|------|-------------|-------------|
| Nom de l'entreprise | Text | ✅ | Ex: "Marka Agency" |
| Site internet | URL | ☆ Optionnel | Ex: "https://marka.ma" |

**Comportement au submit :**
1. Les données sont stockées en BDD (CompanyProfile)
2. Un agent OpenClaw Deep Research est lancé en arrière-plan
3. Le Deep Research utilise le nom + le site pour rechercher sur le web : secteur d'activité, spécialisation, taille estimée, ville, produits/services, ICP probable, mots-clés métier, concurrents connus
4. Les résultats sont stockés dans CompanyProfile et DeepResearchResult
5. L'utilisateur passe immédiatement à l'étape 2 (pas d'attente)
6. Les résultats sont consultables et modifiables dans Paramètres

**Champs enrichis par le Deep Research :**

| Champ | Source | Modifiable |
|-------|--------|------------|
| Secteur d'activité | Deep Research | ✅ |
| Spécialisation | Deep Research | ✅ |
| Taille entreprise | Deep Research | ✅ |
| Ville principale | Deep Research | ✅ |
| Description | Deep Research | ✅ |
| Produits/Services vendus | Deep Research | ✅ |
| Problèmes résolus pour les clients | Deep Research | ✅ |
| Clients types / ICP | Deep Research | ✅ |
| Mots-clés métier | Deep Research | ✅ |
| Concurrents identifiés | Deep Research | ✅ |
| Secteurs cibles | Deep Research | ✅ |
| Tailles cibles | Deep Research | ✅ |
| Zones géographiques cibles | Deep Research | ✅ |
| Décideurs visés | Deep Research | ✅ |

---

**Étape 2 : Entreprises cibles** ★ OBLIGATOIRE (min 1)

> "Quelles entreprises voulez-vous surveiller ?"

| Champ | Type | Obligatoire | Description |
|-------|------|-------------|-------------|
| Nom de l'entreprise | Text | ✅ | Ex: "Royal Mansour Marrakech" |
| Site internet | URL | ☆ Optionnel | Ex: "https://royalmansour.com" |

**Interface :** Un formulaire en ligne avec bouton "+" pour ajouter des entreprises. Chaque entreprise ajoutée apparaît dans une liste en dessous avec possibilité de supprimer.

**Pas de limite** sur le nombre d'entreprises cibles en MVP.

---

**Étape 3 : Signaux business** ★ OBLIGATOIRE (min 1)

> "Quels événements business vous intéressent ?"

| Signal | Couleur | Description | Exemple |
|--------|---------|-------------|---------|
| Levées de fonds | `#8B5CF6` Violet | Entreprises qui lèvent des capitaux | "X lève 10M DH en Série A" |
| Nominations | `#3B82F6` Bleu | Nouveaux dirigeants (DG, DRH, DSI, DA) | "Y nommé DG de Z" |
| Recrutements | `#10B981` Vert | Recrutements massifs ou postes stratégiques | "Entreprise X recrute 50 personnes" |
| Ouvertures | `#F59E0B` Orange | Nouveaux locaux, bureaux, expansion | "Hôtel 5* ouvre à Marrakech" |
| Événements | `#EC4899` Rose | Inaugurations, séminaires, anniversaires, conférences | "Entreprise X organise son gala annuel" |
| Fusions-Acquisitions | `#EF4444` Rouge | Rachats, rapprochements, partenariats stratégiques | "X rachète Y" |
| Lancements produits | `#06B6D4` Cyan | Nouveaux produits, services, offres | "X lance sa nouvelle gamme" |
| Appels d'offres | `#84CC16` Lime | Marchés publics, consultations | "Appel d'offres ministère X" |
| Récompenses | `#FBBF24` Jaune | Entreprises primées, classements | "X dans le top 10 des ESN" |

**Interface :** Grille de 9 cards sélectionnables (toggle on/off). Chaque card affiche le nom du signal, son icône, sa couleur et un exemple. Minimum 1 signal requis.

---

### 4.4 Dashboard Principal

**Layout :**
- Sidebar gauche (260px, fond `#0F172A`)
- Header (64px, fond blanc)
- Contenu principal avec padding 32px

**Éléments affichés :**
- **Banderole email** (si non vérifié) : fond `#FEF3C7`, texte ambre, bouton "Renvoyer l'email"
- **Stats row** : Nouvelles, Sauvegardées, Contactées, Score moyen
- **Filtres** : Statut, Signal, Date, Score
- **Barre de recherche**
- **Feed d'opportunités** (cards chronologiques)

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
- Actions rapides au hover (sauvegarder, contacter, ignorer)

### 4.5 Fiche Opportunité (Détail)

**Sections :**
1. **Header** : Badge signal, Score, Nom entreprise (lien cliquable), Métadonnées
2. **Titre** : Titre complet de l'opportunité
3. **Résumé** : Résumé IA en 2-3 paragraphes
4. **Pourquoi cette opportunité** : Explication IA de la pertinence vs profil utilisateur
5. **Informations clés** : Montant, personne, lieu, date (selon le type de signal)
6. **Source** : Lien vers la page/article original
7. **Actions** : Sauvegarder, Marquer contacté, Ignorer, Partager
8. **Notes** : Zone de texte pour notes personnelles (max 2000 caractères)

### 4.6 Fiche Entreprise

**Sections :**
1. **Header** : Logo placeholder, Nom, Secteur, Ville, Site web
2. **À propos** : Description de l'entreprise (enrichie par OpenClaw)
3. **Informations** : Secteur, Taille, Ville, Site web
4. **Opportunités liées** : Liste des signaux détectés pour cette entreprise
5. **Est-ce une cible ?** : Badge indiquant si l'entreprise fait partie des TargetCompany de l'utilisateur
6. **Actions** : Ajouter note, Ajouter aux cibles, Exporter

### 4.7 Workflow des Statuts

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

### 4.8 Notifications

| Canal | Contenu | Fréquence |
|-------|---------|-----------|
| **In-app** | Badge + centre de notifications | Temps réel |
| **Email** | Digest des nouvelles opportunités | Quotidien (8h) ou Hebdo (Lundi 8h) |

**Configuration :** L'utilisateur paramètre ses notifications dès le premier accès au dashboard (prompt inline ou modal). Modifiable dans Paramètres > Notifications.

### 4.9 Paramètres

**5 onglets verticaux :**

| Onglet | Contenu |
|--------|---------|
| **Profil entreprise** | Tous les champs enrichis par Deep Research (modifiables) + bouton "Relancer le Deep Research" |
| **Entreprises cibles** | CRUD entreprises cibles (même interface que onboarding étape 2) |
| **Signaux** | Toggle on/off des 9 signaux (même interface que onboarding étape 3) |
| **Notifications** | Fréquence email, Score minimum, Toggle in-app |
| **Compte** | Photo, Nom, Email, Changer mot de passe, Sessions actives, Supprimer compte |

---

## 5. ARCHITECTURE DU SYSTÈME — ENGINE OPENCLAW

### 5.1 Décisions architecturales fondamentales

Cinq décisions fermes issues de l'analyse technique d'OpenClaw :

**Décision 1 — Engine : OpenClaw (agent IA autonome self-hosted)**

OpenClaw est un framework d'agent IA complet avec browser control (Playwright/CDP), scheduling natif (cron), orchestration multi-agent (sub-agents), et delivery par webhook. Il remplace Firecrawl FIRE-1 comme moteur de veille. Score d'évaluation comme engine : 8.5/10.

| Alternative | Rejetée car |
|-------------|-------------|
| Firecrawl FIRE-1 | API cloud, pas de contrôle de navigateur persistant, pas de session memory, coût par crédit |
| Crawl4AI self-hosted | Scraping pur, pas d'intelligence IA intégrée, pas de scheduling natif |
| n8n + Playwright | Orchestration manuelle, pas de LLM natif dans la boucle d'exécution |

**Décision 2 — Infrastructure hybride : VPS + Vercel**

OpenClaw nécessite un processus persistant (Gateway WebSocket, browser sessions, cron daemon). Incompatible avec le serverless pur. L'architecture sépare le moteur (VPS) du frontend (Vercel).

| Alternative | Rejetée car |
|-------------|-------------|
| Tout Vercel serverless | OpenClaw nécessite un serveur persistant — incompatible avec les fonctions serverless 60s |
| Tout VPS | Perd la DX et la simplicité de Vercel pour le frontend |

**Décision 3 — Deep Research à l'onboarding, pas de scraping**

Le scraping du site utilisateur produit des résultats de qualité variable (sites mal structurés, peu de contenu). Le Deep Research d'OpenClaw explore le web complet pour construire un profil riche et fiable.

| Alternative | Rejetée car |
|-------------|-------------|
| Scraping site utilisateur | Qualité variable, sites pauvres en contenu, données incomplètes |
| Formulaire manuel complet | 5 étapes, friction élevée, données déclaratives biaisées |

**Décision 4 — Multi-agent natif OpenClaw pour la veille**

Chaque groupe d'utilisateurs similaires est traité par un agent OpenClaw dédié. Les agents sont orchestrés nativement par le Gateway avec le système de cron intégré et les sessions persistantes.

**Décision 5 — Communication via Webhooks**

OpenClaw envoie les résultats via webhook HTTP vers le backend Vercel. Le backend traite (dédup, scoring, matching) et stocke en BDD. Pas de connexion WebSocket entre Vercel et OpenClaw.

### 5.2 Vue d'ensemble de l'Engine

```
┌──────────────────────────────────────────────────────────────────┐
│                        ENGINE OVERVIEW                           │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  2 WORKFLOWS PRINCIPAUX :                                        │
│                                                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ WORKFLOW 1 — DEEP RESEARCH (à l'onboarding)                ││
│  │                                                             ││
│  │  User soumet nom + site → Backend déclenche OpenClaw       ││
│  │  → Agent Deep Research explore le web complet              ││
│  │  → Résultats webhook → Backend stocke dans CompanyProfile  ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ WORKFLOW 2 — VEILLE QUOTIDIENNE (cron 6h Maroc)            ││
│  │                                                             ││
│  │  Cron OpenClaw → N agents par groupe d'utilisateurs        ││
│  │  → Surveillance TargetCompany (sites, événements, actus)   ││
│  │  → Exploration web (presse, actualités sectorielles)       ││
│  │  → Résultats webhook → Pipeline (dédup, scoring, matching) ││
│  │  → UserOpportunity créées + Notifications                  ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ WORKFLOW 3 — EMAIL DIGEST (cron 8h Maroc)                  ││
│  │                                                             ││
│  │  Vercel Cron → Digest email selon fréquence user           ││
│  └─────────────────────────────────────────────────────────────┘│
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 5.3 Infrastructure complète

```
┌──────────────────────────────────────────────────────────────────┐
│                 VPS HOSTINGER / HETZNER (16 GB RAM)              │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐ │
│  │                    DOCKER COMPOSE                          │ │
│  │                                                            │ │
│  │  ┌──────────────────────────────────────────────────────┐ │ │
│  │  │  OpenClaw Gateway (port 18789)                       │ │ │
│  │  │  ├── Agent: deep-research     (onboarding)           │ │ │
│  │  │  ├── Agent: veille-group-A    (cron quotidien)       │ │ │
│  │  │  ├── Agent: veille-group-B    (cron quotidien)       │ │ │
│  │  │  ├── Agent: veille-group-N    (cron quotidien)       │ │ │
│  │  │  │                                                   │ │ │
│  │  │  ├── Cron Jobs (scheduling natif)                    │ │ │
│  │  │  ├── Browser Control (Playwright/CDP)                │ │ │
│  │  │  ├── Sessions persistantes par agent                 │ │ │
│  │  │  └── Delivery webhook → Vercel backend               │ │ │
│  │  └──────────────────────────────────────────────────────┘ │ │
│  │                                                            │ │
│  │  ┌──────────────────────┐  ┌─────────────────────────┐   │ │
│  │  │  Nginx (reverse      │  │  Monitoring (Axiom      │   │ │
│  │  │  proxy + SSL)        │  │  + health checks)       │   │ │
│  │  └──────────────────────┘  └─────────────────────────┘   │ │
│  └────────────────────────────────────────────────────────────┘ │
└────────────────────────┬─────────────────────────────────────────┘
                         │ webhooks HTTPS
                         ▼
┌──────────────────────────────────────────────────────────────────┐
│                      VERCEL (Frontend + API)                     │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Next.js App (App Router)                                │   │
│  │  ├── Pages : Auth, Onboarding, Dashboard, Détails, etc.  │   │
│  │  ├── API Routes : CRUD, Engine webhooks, Digest           │   │
│  │  └── Server Actions : Mutations type-safe                 │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  vercel.json — Cron                                              │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  "0 7 * * *"   →  /api/notify/digest   (8h Maroc)       │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
└────────────────────────┬─────────────────────────────────────────┘
                         │ SQL
                         ▼
┌──────────────────────────────────────────────────────────────────┐
│  NEON PostgreSQL (via Prisma)                                    │
│  + Upstash Redis (cache optionnel)                               │
└──────────────────────────────────────────────────────────────────┘
```

### 5.4 Workflow 1 — Deep Research (Onboarding)

#### 5.4.1 Principe

Quand l'utilisateur soumet le nom de son entreprise et son site web, le backend envoie une requête HTTP au Gateway OpenClaw pour lancer un agent Deep Research. Cet agent explore le web complet (pas uniquement le site fourni) pour construire un profil business riche.

```
User soumet nom + site (Étape 1 onboarding)
    │
    ▼
Backend Vercel POST /api/onboarding/step/1
    │
    ├── Stocke nom + site en BDD (CompanyProfile)
    ├── Envoie requête HTTP au Gateway OpenClaw
    │   POST http://openclaw-vps:18789/v1/responses
    │   {
    │     model: "openclaw:deep-research",
    │     input: "Fais un Deep Research complet sur {company_name} ({website})..."
    │   }
    └── Retourne 200 immédiatement (async)
    │
    ▼
OpenClaw Agent "deep-research" s'exécute (3-10 min)
    ├── Brave Search : "{company_name} Maroc"
    ├── Browser : navigue sur {website} (accueil, à propos, services, équipe)
    ├── Brave Search : "{company_name} secteur activité concurrents"
    ├── Browser : LinkedIn, pages jaunes, annuaires sectoriels
    ├── LLM : synthétise et structure les résultats
    └── Delivery webhook → POST /api/engine/deep-research/callback
    │
    ▼
Backend reçoit les résultats
    ├── Valide avec Zod (DeepResearchOutputSchema)
    ├── Upsert CompanyProfile avec les champs enrichis
    ├── Stocke le résultat brut dans DeepResearchResult
    └── Notifie l'utilisateur (in-app) : "Votre profil a été enrichi"
```

#### 5.4.2 Agent Deep Research — Configuration OpenClaw

```json
{
  "agents": {
    "list": [
      {
        "id": "deep-research",
        "workspace": "~/.openclaw/workspace-deep-research",
        "agentDir": "~/.openclaw/agents/deep-research/agent"
      }
    ]
  }
}
```

**SOUL.md de l'agent deep-research :**

```markdown
Tu es un agent de recherche business spécialisé sur le marché marocain et africain.

## MISSION
Quand on te donne le nom d'une entreprise et optionnellement son site web,
tu dois produire un profil business complet et structuré.

## MÉTHODE
1. Commence par le site web s'il est fourni — explore l'accueil, à propos, services, équipe
2. Cherche sur le web : "{nom_entreprise} Maroc", "{nom_entreprise} secteur", "{nom_entreprise} concurrents"
3. Explore LinkedIn, annuaires sectoriels, presse économique
4. Synthétise toutes les informations trouvées

## QUALITÉ
- Privilégie les informations vérifiables et sourcées
- Si une information n'est pas trouvable, indique "Non identifié" plutôt qu'inventer
- Adapte le niveau de détail à ce qui est disponible sur le web
```

#### 5.4.3 Schema de sortie Deep Research (Zod)

```typescript
// lib/engine/schemas/deep-research.ts

import { z } from 'zod';

export const DeepResearchOutputSchema = z.object({
  company: z.object({
    sector: z.string().optional(),
    specialization: z.string().optional(),
    estimated_size: z.enum(['TPE', 'PME', 'ETI', 'GE']).optional(),
    city: z.string().optional(),
    description: z.string().max(1000).optional(),
    products_services: z.string().max(2000).optional(),
    problems_solved: z.string().max(1000).optional(),
    ideal_clients: z.string().max(1000).optional(),
    keywords: z.array(z.string()).max(20).optional(),
    competitors: z.array(z.string()).max(15).optional(),
  }),
  icp: z.object({
    target_sectors: z.array(z.string()).optional(),
    target_sizes: z.array(z.string()).optional(),
    target_locations: z.array(z.string()).optional(),
    target_decision_makers: z.array(z.string()).optional(),
  }).optional(),
  sources_consulted: z.array(z.string()).optional(),
  confidence_level: z.enum(['HIGH', 'MEDIUM', 'LOW']),
  research_summary: z.string().max(500),
});

export type DeepResearchOutput = z.infer<typeof DeepResearchOutputSchema>;
```

### 5.5 Workflow 2 — Veille Quotidienne

#### 5.5.1 Principe

Chaque jour à 6h (heure Maroc), OpenClaw déclenche N agents de veille — un par groupe d'utilisateurs similaires. Chaque agent reçoit un prompt dynamique construit depuis la BDD (contexte utilisateur + entreprises cibles + signaux). Il surveille les sites des entreprises cibles, explore le web, et renvoie les opportunités détectées via webhook.

```
6h00 Maroc — CRON OpenClaw déclenche les agents de veille
    │
    │  Pour chaque groupe d'utilisateurs :
    │
    ├─► Agent veille-group-{key}
    │     │
    │     ├── Pour chaque TargetCompany du groupe :
    │     │     ├── Browser : navigue sur le site web
    │     │     ├── Explore : pages événements, actualités, offres
    │     │     ├── Détecte : changements, nouveautés, signaux
    │     │     └── LLM : analyse pertinence vs profil utilisateur
    │     │
    │     ├── Exploration web générale :
    │     │     ├── Brave Search : actualités sectorielles du jour
    │     │     ├── Browser : presse marocaine (medias24, leconomiste...)
    │     │     └── LLM : filtre et qualifie les signaux pertinents
    │     │
    │     └── Delivery webhook → POST /api/engine/veille/callback
    │
    ▼
Backend reçoit les résultats (par groupe)
    │
    └── Pour chaque opportunité brute :
          ├── isDuplicate() → skip si doublon
          ├── resolveOrCreateCompany() → upsert DetectedCompany
          ├── db.signal.findUnique({ code }) → résolution signal
          ├── db.opportunity.create()
          └── matchAndStore(opportunity, groupUsers)
                ├── scoreOpportunity() → 0-100 par user
                ├── db.userOpportunity.upsert()
                └── db.notification.create() si score >= seuil
```

#### 5.5.2 Stratégie de mutualisation

**Problème :** 100 users × agent indépendant = charge serveur excessive et duplication des recherches.

**Solution :** Grouper les utilisateurs par profil similaire et lancer un seul agent par groupe. Les résultats sont ensuite scorés individuellement pour chaque membre du groupe.

La clé de groupement : `SORT(signals_of_interest) + "|" + secteur_activité`.

Lors de la fusion du groupe, on fusionne (union dédupliquée) : entreprises cibles, mots-clés, localisations, concurrents.

**Impact :** Si 15 users ont un profil similaire "Marketing + Nominations + Événements", on lance 1 agent au lieu de 15.

#### 5.5.3 Configuration multi-agent OpenClaw

Les agents de veille sont provisionnés dynamiquement par le backend. Quand le backend déclenche un scan pour un groupe, il utilise l'API OpenResponses d'OpenClaw :

```typescript
// lib/engine/openclaw-client.ts

const OPENCLAW_GATEWAY_URL = process.env.OPENCLAW_GATEWAY_URL!; // http://vps-ip:18789
const OPENCLAW_AUTH_TOKEN = process.env.OPENCLAW_AUTH_TOKEN!;

export async function triggerVeilleAgent(
  groupKey: string,
  prompt: string
): Promise<string> {
  const response = await fetch(`${OPENCLAW_GATEWAY_URL}/v1/responses`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${OPENCLAW_AUTH_TOKEN}`,
      'x-openclaw-agent-id': `veille-${groupKey}`,
      'x-openclaw-session-key': `veille-${groupKey}-${new Date().toISOString().split('T')[0]}`,
    },
    body: JSON.stringify({
      model: `openclaw:veille-${groupKey}`,
      input: prompt,
    }),
  });

  const data = await response.json();
  return data.id; // session ID pour tracking
}
```

#### 5.5.4 Prompt Template dynamique — Veille

```typescript
// lib/engine/prompt-builder.ts

export async function buildVeillePrompt(
  mergedProfile: MergedGroupProfile
): Promise<string> {
  const signals = await db.signal.findMany({
    where: { is_active: true, code: { in: mergedProfile.signals_of_interest } }
  });
  const activeSignals = signals
    .map(s => `- ${s.code} — ${s.name}: ${s.description}`)
    .join('\n');

  const targetCompaniesSection = mergedProfile.target_companies?.length
    ? mergedProfile.target_companies.map(tc =>
        `- ${tc.name}${tc.website ? ` (${tc.website})` : ''}`
      ).join('\n')
    : 'Aucune entreprise cible spécifique';

  const keywordsSection = mergedProfile.keywords?.length
    ? `\n## MOTS-CLÉS SPÉCIFIQUES\nSurveille aussi : ${mergedProfile.keywords.join(', ')}`
    : '';

  const competitorsSection = mergedProfile.competitors?.length
    ? `\n## CONCURRENTS DES UTILISATEURS\nSurveille aussi l'activité de : ${mergedProfile.competitors.join(', ')}`
    : '';

  return `
Tu es un agent de veille commerciale spécialisé sur le marché marocain.
Date d'aujourd'hui : ${new Date().toLocaleDateString('fr-MA')}

## CONTEXTE
Secteurs d'activité des utilisateurs : ${mergedProfile.user_sectors.join(', ')}
Secteurs cibles : ${mergedProfile.target_sectors.join(', ')}
Zones géographiques : ${mergedProfile.target_locations.join(', ')}
Décideurs visés : ${mergedProfile.target_decision_makers.join(', ')}
${keywordsSection}

## SIGNAUX À DÉTECTER
${activeSignals}

## ENTREPRISES CIBLES À SURVEILLER (PRIORITÉ MAXIMALE)
${targetCompaniesSection}

Pour chaque entreprise cible :
1. Navigue sur son site web (accueil, événements, actualités, offres, équipe)
2. Détecte tout mouvement récent : événement à venir, nomination, recrutement, lancement, expansion
3. Analyse si ce mouvement représente une opportunité commerciale

## EXPLORATION WEB COMPLÉMENTAIRE
En plus des entreprises cibles, explore :
- medias24.com | leconomiste.com | lematin.ma | lavieeco.com | challenge.ma | aujourdhui.ma
- Toute autre source pertinente du web marocain

Cherche les actualités des dernières 24h qui représentent une opportunité commerciale
pour des entreprises ciblant les secteurs ci-dessus.
${competitorsSection}

## IMPORTANT
- Priorise les entreprises cibles (70% de l'effort) puis l'exploration web (30%)
- Sois EXHAUSTIF sur les sites des entreprises cibles
- Pour l'exploration web, ne retourne que les signaux vraiment pertinents
- Retourne UNIQUEMENT un JSON valide selon le schéma fourni
  `.trim();
}
```

#### 5.5.5 Schema de sortie Veille (Zod)

```typescript
// lib/engine/schemas/veille.ts

import { z } from 'zod';

export const VeilleOpportunitySchema = z.object({
  opportunities: z.array(z.object({
    company_name: z.string(),
    signal_code: z.string(),
    title: z.string().max(200),
    summary: z.string().max(1000),
    details: z.object({
      amount: z.string().optional(),
      person_name: z.string().optional(),
      person_role: z.string().optional(),
      location: z.string().optional(),
      date: z.string().optional(),
      event_type: z.string().optional(),
    }).optional(),
    source_url: z.string().url(),
    source_name: z.string(),
    published_date: z.string(),
    is_from_target_company: z.boolean(),
    relevance_reason: z.string().max(500),
    confidence_score: z.number().min(0).max(100),
  }))
});

export type VeilleOpportunity = z.infer<typeof VeilleOpportunitySchema>;
```

#### 5.5.6 Cron OpenClaw — Configuration

Le cron de veille est configuré dans OpenClaw directement :

```bash
openclaw cron add \
  --name "Veille quotidienne - dispatch" \
  --cron "0 5 * * *" \
  --tz "Africa/Casablanca" \
  --session isolated \
  --message "DISPATCH_VEILLE" \
  --delivery webhook \
  --to "https://detecteur.vercel.app/api/engine/veille/trigger"
```

Le trigger reçu par Vercel déclenche ensuite le dispatch vers OpenClaw pour chaque groupe :

```typescript
// app/api/engine/veille/trigger/route.ts

export async function POST(request: Request) {
  // Vérifier la signature OpenClaw webhook
  if (!verifyOpenClawWebhook(request)) {
    return new Response('Unauthorized', { status: 401 });
  }

  // Construire les groupes d'utilisateurs
  const groups = await buildUserGroups();

  // Lancer un agent OpenClaw par groupe
  const results = await Promise.allSettled(
    groups.map(group =>
      triggerVeilleAgent(group.groupKey, await buildVeillePrompt(group.mergedProfile))
    )
  );

  return Response.json({
    dispatched: results.filter(r => r.status === 'fulfilled').length,
    failed: results.filter(r => r.status === 'rejected').length,
  });
}
```

### 5.6 Pipeline de Traitement (4 étapes)

```
Raw Data (webhook OpenClaw)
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

#### 5.6.1 Déduplication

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

#### 5.6.2 Scoring (0-100)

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
  profile: CompanyProfile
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

### 5.7 Flux complet bout en bout

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

ONBOARDING — DEEP RESEARCH
  │
  └─► User soumet nom + site
        │
        ├─► Backend POST → OpenClaw /v1/responses (agent: deep-research)
        ├─► User continue l'onboarding (étapes 2 et 3)
        │
        └─► OpenClaw Deep Research (3-10 min en arrière-plan)
              ├─► Brave Search + Browser exploration
              ├─► LLM synthèse
              └─► Webhook → POST /api/engine/deep-research/callback
                    ├─► Validation Zod
                    ├─► Upsert CompanyProfile
                    └─► Notification in-app "Profil enrichi ✓"

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

5h00 UTC = 6h00 Maroc — VEILLE QUOTIDIENNE
  │
  └─► Cron OpenClaw → webhook → GET /api/engine/veille/trigger
        │
        ▼
       buildUserGroups() → N groupes mutualisés
        │
        ▼
       Pour chaque groupe → triggerVeilleAgent(groupKey, prompt)
        │
        │  Chaque agent OpenClaw (en parallèle) :
        │
        ├─► Pour chaque TargetCompany :
        │     ├─► Browser → site web (événements, actus, offres, équipe)
        │     └─► LLM → détection signaux + analyse pertinence
        │
        ├─► Exploration web complémentaire :
        │     ├─► Brave Search → actualités sectorielles
        │     └─► Browser → presse marocaine
        │
        └─► Delivery webhook → POST /api/engine/veille/callback
              │
              └─► Pour chaque opportunité brute :
                    ├─► isDuplicate() → skip si doublon
                    ├─► resolveOrCreateCompany()
                    ├─► db.signal.findUnique({ code })
                    ├─► db.opportunity.create()
                    └─► matchAndStore(opportunity, groupUsers)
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
    ├── openclaw-client.ts              ← Client HTTP Gateway OpenClaw
    ├── types.ts                        ← Types TypeScript
    ├── schemas/
    │   ├── deep-research.ts            ← Zod schema Deep Research
    │   └── veille.ts                   ← Zod schema Veille
    ├── prompt-builder.ts               ← Prompts dynamiques (BDD + cibles)
    ├── mutualizer.ts                   ← Groupement users + fusion cibles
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
│   ├── deep-research/
│   │   └── callback/route.ts           ← Webhook Deep Research
│   └── veille/
│       ├── trigger/route.ts            ← Cron trigger → dispatch agents
│       └── callback/route.ts           ← Webhook résultats veille
└── notify/
    └── digest/route.ts
```

---

## 6. SPÉCIFICATIONS FONCTIONNELLES MVP

### 6.1 Liste des Fonctionnalités (9)

| # | Fonctionnalité | Priorité | Description |
|---|----------------|----------|-------------|
| F1 | Authentification | 🔴 Critique | Google OAuth + Email/Password, vérification email non bloquante |
| F2 | Onboarding simplifié | 🔴 Critique | 3 étapes : entreprise, cibles, signaux |
| F3 | Deep Research automatique | 🔴 Critique | Agent OpenClaw enrichit le profil entreprise à l'onboarding |
| F4 | Dashboard opportunités | 🔴 Critique | Feed personnalisé avec filtres, scores, stats |
| F5 | Engine de veille OpenClaw | 🔴 Critique | Cron quotidien, surveillance cibles, exploration web, pipeline |
| F6 | Fiche opportunité + fiche entreprise | 🟠 Haute | Détail complet, résumé IA, notes, source |
| F7 | Système de statuts | 🟠 Haute | NEW → VIEWED → SAVED → CONTACTED → IGNORED |
| F8 | Notifications | 🟠 Haute | In-app + email digest (quotidien/hebdo) |
| F9 | Paramètres | 🟠 Haute | Profil enrichi (modifiable), cibles, signaux, notifications, compte |

### 6.2 Fonctionnalités retirées du MVP

| Fonctionnalité | Raison | Prévu en |
|----------------|--------|----------|
| Signaux personnalisés (prompts) | Complexité technique, valider les 9 fixes d'abord | V2 |
| Watchlists personnalisées | Complexité UX | V2 |
| Tags personnalisés | Statuts suffisent | V2 |
| Multi-utilisateurs / équipes | Mono-user suffit pour validation marché | V2 |
| Intégrations CRM | Post-validation PMF | V2 |
| Export CSV avancé | Export simple suffit | V2 |
| Interface conversationnelle | Complexité technique | V3 |
| Admin panel | Accès BDD direct suffit en V1 | V2 |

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
  password_hash        String?
  name                 String
  avatar_url           String?
  google_id            String?   @unique
  email_verified       Boolean   @default(false)
  onboarding_completed Boolean   @default(false)
  onboarding_step      Int       @default(0)
  created_at           DateTime  @default(now())
  updated_at           DateTime  @updatedAt

  company_profile       CompanyProfile?
  target_companies      TargetCompany[]
  user_opportunities    UserOpportunity[]
  notifications         Notification[]
  notification_settings NotificationSettings?

  @@index([email])
  @@index([google_id])
}

// ============================================
// PROFIL ENTREPRISE (Enrichi par Deep Research)
// ============================================

model CompanyProfile {
  id      String @id @default(cuid())
  user_id String @unique

  // Données de base (saisies par l'utilisateur)
  company_name String
  website      String?

  // Données enrichies par Deep Research
  sector              String?
  specialization      String?
  estimated_size      CompanySize?
  city                String?
  description         String?       @db.Text
  products_services   String?       @db.Text
  problems_solved     String?       @db.Text
  ideal_clients       String?       @db.Text
  keywords            String[]
  competitors         String[]

  // ICP déduit par Deep Research
  target_sectors          String[]
  target_sizes            CompanySize[]
  target_locations        String[]
  target_decision_makers  DecisionMakerType[]

  // Signaux sélectionnés par l'utilisateur
  signals_of_interest SignalType[]

  // Deep Research metadata
  deep_research_status  DeepResearchStatus @default(PENDING)
  deep_research_at      DateTime?
  enrichment_confidence String?

  created_at DateTime @default(now())
  updated_at DateTime @updatedAt

  user                 User               @relation(fields: [user_id], references: [id], onDelete: Cascade)
  deep_research_result DeepResearchResult?
}

// ============================================
// RÉSULTATS DEEP RESEARCH (audit & debug)
// ============================================

model DeepResearchResult {
  id                 String   @id @default(cuid())
  company_profile_id String   @unique
  raw_output         Json
  sources_consulted  String[]
  confidence_level   String
  research_summary   String?  @db.Text
  openclaw_session_id String?
  duration_seconds   Int?
  created_at         DateTime @default(now())

  company_profile CompanyProfile @relation(fields: [company_profile_id], references: [id], onDelete: Cascade)
}

// ============================================
// ENTREPRISES CIBLES (saisies par l'utilisateur)
// ============================================

model TargetCompany {
  id      String @id @default(cuid())
  user_id String
  name    String
  website String?

  // Enrichissement optionnel par OpenClaw
  sector      String?
  city        String?
  description String?  @db.Text
  enriched    Boolean  @default(false)

  is_active  Boolean  @default(true)
  created_at DateTime @default(now())
  updated_at DateTime @updatedAt

  user User @relation(fields: [user_id], references: [id], onDelete: Cascade)

  @@index([user_id])
  @@index([is_active])
}

// ============================================
// SIGNAUX BUSINESS — ARCHITECTURE ABSTRAITE
// ============================================

model Signal {
  id          String        @id @default(cuid())
  code        String        @unique
  name        String
  description String?
  color       String
  icon        String?
  type        SignalCategory @default(SYSTEM)

  // Champs V2 — signaux personnalisés
  prompt_template String?   @db.Text
  created_by      String?
  config          Json?

  is_active  Boolean  @default(true)
  created_at DateTime @default(now())

  opportunities Opportunity[]

  @@index([type])
  @@index([code])
}

// ============================================
// ENTREPRISES DÉTECTÉES (par OpenClaw)
// ============================================

model DetectedCompany {
  id              String        @id @default(cuid())
  name            String
  normalized_name String
  sector          String?
  size            CompanySize?
  city            String?
  website         String?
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
  details_event_type  String?

  source_url           String
  source_name          String
  published_date       DateTime?
  is_from_target       Boolean    @default(false)
  relevance_reason     String?    @db.Text
  raw_data             Json?
  created_at           DateTime   @default(now())
  expires_at           DateTime

  detected_company   DetectedCompany  @relation(fields: [detected_company_id], references: [id])
  signal             Signal?          @relation(fields: [signal_id], references: [id])
  user_opportunities UserOpportunity[]

  @@index([detected_company_id])
  @@index([signal_type])
  @@index([created_at])
  @@index([is_from_target])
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
  in_app_enabled      Boolean        @default(true)
  min_score_to_notify Int            @default(50)

  user User @relation(fields: [user_id], references: [id], onDelete: Cascade)
}

// ============================================
// ENUMS
// ============================================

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
  DEEP_RESEARCH_COMPLETE
  SYSTEM
}

enum EmailFrequency {
  DAILY
  WEEKLY
  NEVER
}

enum DeepResearchStatus {
  PENDING
  IN_PROGRESS
  COMPLETED
  FAILED
}
```

### 7.2 Diagramme des relations

```
User
 │
 ├── 1:1 ── CompanyProfile (enrichi par Deep Research)
 │              │
 │              └── 1:1 ── DeepResearchResult
 │
 ├── 1:N ── TargetCompany (entreprises à surveiller, illimité)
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
| POST | `/api/auth/register` | Inscription email/password |
| POST | `/api/auth/login` | Connexion |
| POST | `/api/auth/logout` | Déconnexion |
| GET | `/api/auth/google` | OAuth Google — redirect |
| GET | `/api/auth/google/callback` | OAuth Google — callback |
| POST | `/api/auth/forgot-password` | Mot de passe oublié |
| POST | `/api/auth/reset-password` | Réinitialiser mot de passe |
| POST | `/api/auth/verify-email` | Vérifier email (lien depuis email) |
| POST | `/api/auth/resend-verification` | Renvoyer email de vérification |
| GET | `/api/auth/me` | Profil utilisateur connecté |

### 8.2 Onboarding

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/onboarding/status` | Statut de l'onboarding |
| POST | `/api/onboarding/step/1` | Sauvegarder entreprise + lancer Deep Research |
| POST | `/api/onboarding/step/2` | Sauvegarder entreprises cibles |
| POST | `/api/onboarding/step/3` | Sauvegarder signaux d'intérêt |
| POST | `/api/onboarding/complete` | Marquer comme terminé |

### 8.3 Opportunités

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/opportunities` | Liste paginée et filtrée |
| GET | `/api/opportunities/:id` | Détail d'une opportunité |
| PATCH | `/api/opportunities/:id/status` | Changer le statut |
| PATCH | `/api/opportunities/:id/notes` | Mettre à jour les notes |
| GET | `/api/opportunities/export` | Export CSV des sauvegardées |

### 8.4 Entreprises

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/companies/:id` | Détail d'une entreprise détectée |
| GET | `/api/companies/:id/opportunities` | Opportunités liées |

### 8.5 Entreprises Cibles

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/targets` | Liste des entreprises cibles |
| POST | `/api/targets` | Ajouter une entreprise cible |
| PATCH | `/api/targets/:id` | Modifier une cible |
| DELETE | `/api/targets/:id` | Supprimer une cible |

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
| POST | `/api/engine/deep-research/callback` | Webhook résultats Deep Research | OpenClaw signature |
| POST | `/api/engine/veille/trigger` | Cron trigger — dispatch agents | OpenClaw signature |
| POST | `/api/engine/veille/callback` | Webhook résultats veille | OpenClaw signature |
| GET | `/api/notify/digest` | Envoie les digests email | CRON_SECRET |

### 8.8 Paramètres

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET/PATCH | `/api/settings/profile` | Profil entreprise (enrichi par DR) |
| POST | `/api/settings/profile/refresh` | Relancer le Deep Research |
| GET/PATCH | `/api/settings/signals` | Signaux d'intérêt |
| GET/PATCH | `/api/settings/notifications` | Paramètres notifications |
| POST | `/api/settings/password` | Changer mot de passe |
| DELETE | `/api/settings/account` | Supprimer compte |

---

## 9. EXIGENCES UI/UX

### 9.1 Design System — Charte Graphique Light Mode

> **Reprise de la charte AI B2B Prospector — Light Mode (Tech & Bold)**

#### Direction Artistique

| Principe | Description |
|----------|-------------|
| **Précision** | L'information essentielle en un coup d'œil |
| **Vitesse** | Design optimisé pour la prise de décision en secondes |
| **Confiance** | Une esthétique premium qui inspire la crédibilité |
| **Action** | Chaque écran pousse vers le prochain geste commercial |

#### Palette de couleurs — Primary

| Nom | Hex | Usage |
|-----|-----|-------|
| Primary 900 | `#0F172A` | Textes forts, headers, sidebar |
| Primary 700 | `#1E3A5F` | Boutons primaires, CTAs |
| Primary 500 | `#2563EB` | Liens, éléments interactifs |
| Primary 100 | `#DBEAFE` | Backgrounds légers, hover |

#### Accent Cyan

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

### 9.2 Pages de l'application (10 écrans)

| # | Page | Route | Auth |
|---|------|-------|------|
| 1 | Login | `/login` | Non |
| 2 | Register | `/register` | Non |
| 3 | Forgot Password | `/forgot-password` | Non |
| 4 | Onboarding (3 étapes) | `/onboarding` | Oui |
| 5 | Dashboard | `/dashboard` | Oui |
| 6 | Opportunity Detail | `/opportunities/:id` | Oui |
| 7 | Company Detail | `/companies/:id` | Oui |
| 8 | Notifications | `/notifications` | Oui |
| 9 | Paramètres (5 onglets) | `/settings` | Oui |
| 10 | Verify Email | `/verify-email` | Token |

### 9.3 Navigation Sidebar

| Icône | Label | Route | Badge |
|-------|-------|-------|-------|
| LayoutDashboard | Dashboard | `/dashboard` | Nouvelles opps |
| Target | Entreprises cibles | `/settings?tab=targets` | — |
| Bell | Notifications | `/notifications` | Non lues |
| Settings | Paramètres | `/settings` | — |

---

## 10. AUTHENTIFICATION & AUTORISATIONS

### 10.1 Solution : Better Auth + Google OAuth

| Fonctionnalité | Support |
|----------------|---------|
| Email/Password | ✅ |
| Google OAuth | ✅ |
| Session-based | ✅ |
| Password hashing | ✅ (bcrypt) |
| CSRF Protection | ✅ |
| Email verification | ✅ (non bloquante) |

### 10.2 Règles d'accès

| Ressource | Règle |
|-----------|-------|
| CompanyProfile | User voit uniquement SON profil |
| TargetCompany | User voit uniquement SES cibles |
| UserOpportunity | User voit uniquement SES opportunités |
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

### 11.2 Déduplication

**Entreprise :** Clé = `normalized_name` (lowercase, sans accents, sans suffixes SA/SARL)

**Opportunité :** Clé = `signal_type` + `company_id` + `published_date` (±7 jours)

### 11.3 Fraîcheur des données

| Règle | Valeur |
|-------|--------|
| Nouvelles opportunités affichées | Derniers 30 jours par défaut |
| Archivage automatique | Après 90 jours (expires_at) |
| Scan veille OpenClaw | 1×/jour à 6h00 (heure Maroc) |
| Digest email | 8h00 (heure Maroc) |

### 11.4 Deep Research

| Règle | Valeur |
|-------|--------|
| Déclenchement | Automatique à l'onboarding (étape 1) |
| Durée estimée | 3-10 minutes |
| Refresh | Manuel depuis Paramètres (bouton "Relancer") |
| Stockage | CompanyProfile (champs enrichis) + DeepResearchResult (brut) |

### 11.5 Entreprises cibles

| Règle | Valeur |
|-------|--------|
| Limite par user | Aucune limite en MVP |
| Champs requis | Nom (obligatoire), Site web (optionnel) |
| Ajout | Onboarding étape 2 + Paramètres |

### 11.6 Notifications

| Règle | Description |
|-------|-------------|
| Heure d'envoi digest | 8h00 heure Maroc (UTC+1) |
| Pas d'email si 0 opportunité | Aucun email envoyé |
| Score minimum | Configurable (défaut: 50) |
| Groupage | Par digest, pas 1 email par opportunité |
| Max opps dans digest | 10 |

### 11.7 Directive — Architecture Abstraite

> **Principe hérité de Prospector :** Le code doit être abstrait et extensible. Ajouter un signal en V2 = un seul `INSERT INTO Signal` — zéro modification de code.

| Aspect | ❌ Hardcodé | ✅ Abstrait (ce qu'on fait) |
|--------|-------------|---------------------------|
| Signaux | `if signal === "LEVEE_FONDS"` | `db.signal.findMany()` |
| Couleurs | Hardcodées CSS | `Signal.color` depuis BDD |
| Prompts veille | Template fixe | `buildVeillePrompt()` depuis BDD |
| Scoring | Règles fixes | Config dans `WEIGHTS` |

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
| Users | 200 |
| TargetCompany | 5 000 |
| DetectedCompany | 8 000 |
| Opportunities | 30 000 |
| UserOpportunities | 150 000 |
| Notifications | 300 000 |
| DeepResearchResult | 200 |

### 12.3 Sécurité

| Aspect | Mesure |
|--------|--------|
| Auth | Better Auth (sessions sécurisées) + Google OAuth |
| Passwords | Hashés (bcrypt) |
| API publique | Routes protégées par middleware |
| Engine webhooks | Signature OpenClaw vérifiée |
| Engine digest cron | CRON_SECRET |
| Data isolation | Row Level filtering (Prisma) |
| Transport | HTTPS forcé (Vercel + Nginx/VPS) |
| OpenClaw Gateway | Auth token + bind loopback + Nginx reverse proxy |
| Secrets | Variables d'environnement uniquement |

### 12.4 Contraintes OpenClaw (VPS)

| Contrainte | Valeur | Contournement |
|------------|--------|---------------|
| RAM par session browser | ~300-500 MB | Staggering des crons, max 3-5 agents simultanés |
| Gateway process | Persistant, mono-instance | Docker restart policy |
| Sessions concurrentes | ~8 max (16GB RAM) | Mutualisation des groupes d'utilisateurs |
| Stockage sessions | Disque local | Backup régulier vers Neon |

---

## 13. STACK TECHNIQUE

### 13.1 Frontend

| Outil | Version | Rôle |
|-------|---------|------|
| **React** | Latest stable | Framework UI |
| **Next.js** | Latest stable (App Router) | Framework full-stack |
| **TypeScript** | Latest stable | Typage strict (`strict: true`) |
| **Tailwind CSS** | Latest stable | Styling |
| **Shadcn UI** | Latest stable | Composants UI |

### 13.2 Backend & Base de données

| Outil | Rôle |
|-------|------|
| **Next.js** | Server Actions + API Routes |
| **Prisma** | ORM type-safe |
| **Neon** | PostgreSQL serverless |
| **Better Auth** | Authentification (Email/Password + Google OAuth) |
| **Upstash Redis** | Cache optionnel |

### 13.3 Engine (OpenClaw)

| Outil | Rôle | Note |
|-------|------|------|
| **OpenClaw** | Agent IA autonome — Deep Research + Veille quotidienne | Self-hosted sur VPS Docker |
| **OpenClaw Gateway** | Orchestration, scheduling, browser control, webhooks | Port 18789, auth token |
| **OpenClaw Cron** | Scheduling natif (cron/every/at) | Persiste sur disque |
| **Brave Search** | Recherche web intégrée (built-in tool) | Via OpenClaw |
| **Playwright/CDP** | Browser control pour scraping intelligent | Via OpenClaw |

### 13.4 Librairies Internes

| Outil | Rôle |
|-------|------|
| **Nuqs** | State management URL |
| **Zustand** | State management global |
| **React Hook Form** | Formulaires |
| **Zod** | Validation schemas |
| **Motion.dev** | Animations |
| **Next Safe Action** | Server Actions type-safe |
| **React Email** | Templates email |
| **date-fns** | Manipulation dates |
| **TanStack Query** | State serveur, cache, synchronisation |

### 13.5 Services Externes

| Service | Rôle | Coût estimé/mois |
|---------|------|------------------|
| **VPS Hostinger/Hetzner** (16GB RAM) | OpenClaw Docker | ~$15-30 |
| **Vercel** (Pro) | Hosting frontend + API + Cron | ~$20 |
| **Neon** (Launch) | PostgreSQL serverless | ~$19 |
| **Resend** | Envoi emails | ~$0-20 |
| **Upstash** (Redis) | Cache | ~$0-10 |

### 13.6 Variables d'environnement

```bash
# Base de données
DATABASE_URL=postgresql://...

# Auth
BETTER_AUTH_SECRET=...
GOOGLE_CLIENT_ID=...
GOOGLE_CLIENT_SECRET=...

# OpenClaw
OPENCLAW_GATEWAY_URL=http://vps-ip:18789
OPENCLAW_AUTH_TOKEN=...
OPENCLAW_WEBHOOK_SECRET=...

# Resend
RESEND_API_KEY=re-...

# Sécurité
CRON_SECRET=...
VERCEL_URL=https://detecteur.vercel.app

# App
NEXT_PUBLIC_APP_URL=https://detecteur.vercel.app
```

---

## 14. ESTIMATION DES COÛTS

### 14.1 Coûts mensuels infrastructure

| Service | Coût/mois |
|---------|-----------|
| VPS Hostinger/Hetzner (16GB RAM, 8 vCPU) | ~$25 |
| Vercel Pro | $20 |
| Neon Launch | $19 |
| Upstash Redis | $10 |
| Resend | $20 |
| **TOTAL** | **~$94/mois** |

### 14.2 Coûts Engine OpenClaw

| Composant | Coût/mois |
|-----------|-----------|
| VPS (OpenClaw + Nginx + Docker) | ~$25 |
| LLM API (Claude/GPT via OpenClaw) | ~$30-80 (selon volume) |
| **TOTAL ENGINE** | **~$55-105/mois** |

**Note :** Le coût LLM dépend du provider configuré dans OpenClaw. Avec Claude Sonnet pour la veille et Haiku pour le Deep Research, estimation ~$50/mois pour 200 users.

### 14.3 Viabilité économique

| Métrique | Valeur |
|----------|--------|
| Coût infra total/mois | ~$150-200 |
| Prix abonnement cible | 2 000 DH (~$200/mois) |
| Seuil de rentabilité | **1 client payant** |
| Marge brute (10 clients) | ~$1 800/mois |
| Marge brute (50 clients) | ~$9 800/mois |

---

## 15. PHASAGE DE L'IMPLÉMENTATION

### Sprint 1 — Fondations & Auth (Semaine 1-2)
- Setup projet (Next.js + Tailwind + Shadcn UI + pnpm)
- Base de données (Neon + Prisma + migrations)
- Seed initial : 9 signaux en BDD (`Signal.type = 'SYSTEM'`)
- Authentification (Better Auth + Google OAuth)
- Vérification email non bloquante (banderole)
- Layout principal (Sidebar + Header)
- Pages auth (Login, Register, Forgot/Reset password)

### Sprint 2 — Onboarding & Deep Research (Semaine 3-4)
- Wizard 3 étapes (entreprise, cibles, signaux)
- Formulaires avec validations (Zod + React Hook Form)
- Setup VPS Docker : OpenClaw + Nginx + SSL
- Agent OpenClaw "deep-research" (SOUL.md + config)
- Webhook callback Deep Research → enrichissement CompanyProfile
- Persistence des données en BDD
- Redirection post-onboarding vers Dashboard

### Sprint 3 — Dashboard & Opportunités (Semaine 5-6)
- Dashboard feed (stats + filtres + cards)
- Fiche opportunité (détail complet)
- Fiche entreprise (avec badge "cible" si TargetCompany)
- Système de statuts (NEW → CONTACTED)
- Barre de recherche
- Export CSV simple

### Sprint 4 — Engine de Veille OpenClaw (Semaine 7-8)
- Agents veille OpenClaw (config multi-agent, SOUL.md)
- Prompt builder dynamique (BDD + entreprises cibles)
- Mutualisation des groupes d'utilisateurs
- Cron OpenClaw (veille quotidienne 6h)
- Webhook callback veille → pipeline complet
- Pipeline (dédup + company-resolver + scoring + matcher)
- Notifications in-app (création en temps réel)

### Sprint 5 — Notifications & Paramètres (Semaine 9-10)
- Centre notifications in-app
- Email Digest (React Email + Resend)
- Vercel Cron configuration (digest 8h)
- Paramètres complets (5 onglets : profil enrichi, cibles, signaux, notifications, compte)
- Bouton "Relancer Deep Research"

### Sprint 6 — Finalisation (Semaine 11-12)
- Tests end-to-end
- Performance + optimisations
- Monitoring (Axiom + health checks OpenClaw)
- Documentation technique
- Déploiement production

---

## 16. INDICATEURS DE SUCCÈS

### 16.1 KPIs Produit

| Métrique | Cible Mois 1 | Cible Mois 6 |
|----------|-------------|-------------|
| Utilisateurs inscrits | 30 | 200 |
| Utilisateurs actifs (WAU) | 20 | 150 |
| Opportunités détectées | 1 500 | 15 000 |
| Taux complétion onboarding | > 85% | > 90% |
| Deep Research réussis | > 95% | > 98% |

### 16.2 KPIs Engagement

| Métrique | Cible |
|----------|-------|
| Opportunités vues/user/semaine | > 15 |
| Opportunités sauvegardées/user/semaine | > 3 |
| Temps moyen par session | > 5 min |
| Taux ouverture email digest | > 40% |
| Entreprises cibles ajoutées/user | > 5 |

### 16.3 KPIs Business

| Métrique | Cible Année 1 |
|----------|---------------|
| MRR | 80 000 DH |
| Clients payants | 40 |
| Churn mensuel | < 5% |
| NPS | > 40 |

### 16.4 KPIs Engine

| Métrique | Cible |
|----------|-------|
| Opportunités détectées/user/jour | > 3 (score > 0) |
| Opportunités depuis TargetCompany/user/semaine | > 2 |
| Taux de succès agents veille OpenClaw | > 95% |
| Latence pipeline (webhook → UserOpportunity) | < 2 min |
| Uptime VPS OpenClaw | > 99% |
| Deep Research durée moyenne | < 8 min |

---

## 17. ROADMAP V2+

### 17.1 V2 — Signaux personnalisés & enrichissements

| Fonctionnalité | Description | Priorité |
|----------------|-------------|----------|
| **Signaux custom** | Créer ses propres signaux via prompts | Haute |
| **Enrichissement cibles** | OpenClaw enrichit automatiquement les TargetCompany (secteur, taille, contacts) | Haute |
| **Intégrations CRM** | Sync HubSpot, Pipedrive, Airtable | Haute |
| **Admin panel** | Back-office léger pour monitoring scans, users, engine | Moyenne |
| **Export avancé** | Choix des colonnes, formats multiples | Moyenne |
| **Scan 2×/jour** | Augmenter la fréquence de détection | Moyenne |

### 17.2 V2 — Signaux personnalisés : architecture

```
MVP (V1)
├── 9 signaux fixes (Signal.type = 'SYSTEM')
├── Architecture prête pour extension
└── prompt_template = null en BDD

V2
├── Interface création signal custom
├── Prompt utilisateur → Signal.prompt_template stocké
├── Signal.type = 'CUSTOM', created_by = user_id
└── buildVeillePrompt() injecte les signaux custom automatiquement
```

### 17.3 V3 — Scale & Intelligence

| Fonctionnalité | Description |
|----------------|-------------|
| **Interface conversationnelle** | Chat avec l'agent OpenClaw pour recherche ad-hoc |
| **Enrichissement automatique** | Données OMPIC, LinkedIn, Crunchbase |
| **Multi-utilisateurs / équipes** | Workspaces partagés |
| **API publique** | Intégration tierce via API REST documentée |
| **Scoring ML** | Modèle entraîné sur les actions utilisateur |
| **Multi-instances OpenClaw** | Kubernetes pour > 50 clients actifs |

---

## ANNEXES

### A. Sources prioritaires Agent Veille

| Source | URL | Signaux couverts |
|--------|-----|-----------------|
| Médias24 | medias24.com | Levées, nominations, économie |
| L'Économiste | leconomiste.com | Business, nominations, finance |
| Le Matin | lematin.ma | Actualités entreprises |
| La Vie Éco | lavieeco.com | Économie, finance |
| Challenge | challenge.ma | Entreprises, classements |
| Aujourd'hui le Maroc | aujourdhui.ma | Business |

### B. Décisions architecturales — Résumé

| Décision | Choix retenu | Alternative rejetée | Raison |
|----------|-------------|---------------------|--------|
| Engine | OpenClaw (agent IA self-hosted) | Firecrawl FIRE-1 | Agent autonome complet, browser control, scheduling natif, sessions persistantes, pas de coût par crédit |
| Infrastructure | VPS + Vercel (hybride) | Tout Vercel serverless | OpenClaw nécessite un serveur persistant |
| Onboarding profil | Deep Research (OpenClaw) | Scraping site utilisateur | Qualité supérieure, pas dépendant de la richesse du site |
| Onboarding UX | 3 étapes simplifiées | 5 étapes détaillées | Rapidité, le Deep Research fait le travail |
| Auth | Better Auth + Google OAuth | NextAuth | Meilleure DX, Google OAuth natif |
| DB | Neon (serverless PG) | Supabase | Cohérent Vercel + Prisma |
| Communication Engine↔Backend | Webhooks HTTP | WebSocket permanent | Stateless, compatible serverless Vercel |
| Mutualisation | Groupement users → 1 agent/groupe | 1 agent/user | Réduit la charge serveur et les coûts LLM |

### C. Configuration OpenClaw — Résumé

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
        "workspace": "~/.openclaw/workspace-deep-research"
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

---

## CHECKLIST PRÉ-IMPLÉMENTATION

- [ ] VPS Hostinger/Hetzner commandé (16GB RAM, 8 vCPU)
- [ ] Docker + Docker Compose installé sur VPS
- [ ] OpenClaw installé et configuré sur VPS
- [ ] Nginx configuré (reverse proxy + SSL Let's Encrypt)
- [ ] Agent "deep-research" créé et testé manuellement
- [ ] Compte Neon créé + Database URL (`DATABASE_URL`)
- [ ] Compte Vercel créé + projet configuré
- [ ] Google Cloud Console : OAuth credentials créées (`GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`)
- [ ] Compte Resend créé + API Key (`RESEND_API_KEY`)
- [ ] `OPENCLAW_AUTH_TOKEN` généré (random 32 chars)
- [ ] `OPENCLAW_WEBHOOK_SECRET` généré (random 32 chars)
- [ ] `CRON_SECRET` généré (random 32 chars)
- [ ] Domaine acheté + DNS configuré (Vercel + VPS)
- [ ] Test webhook OpenClaw → Vercel validé
- [ ] Seed BDD : 9 signaux insérés (`Signal.type = 'SYSTEM'`)
- [ ] Test Deep Research complet validé (nom entreprise → résultats structurés)
- [ ] Test veille quotidienne validé (cibles → opportunités)

---

**Fin du document**

*Détecteur — Marka Agency × IA5D Consulting — Mars 2026*
