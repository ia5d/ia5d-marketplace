# PRD COMPLET — PLATEFORME EIS CLUB

**Version :** 1.1 — MVP
**Statut :** En cours de validation
**Date :** Mars 2026
**Client :** EIS Club — ENSATE International Students
**Auteur :** IA5D Consulting — Karamo Sylla

---

## CHANGELOG

| Version | Date | Changement |
|---------|------|------------|
| v1.0 | Mars 2026 | Version initiale — MVP complet |
| v1.1 | Mars 2026 | Ajout des projets personnels au profil membre, intégration Sanity CMS pour le contenu dynamique, suppression 2FA/Magic Link de la roadmap |

---

## TABLE DES MATIÈRES

1. Contexte du Projet
2. Vision Produit
3. Personas Utilisateurs
4. Parcours Utilisateur
5. Spécifications Fonctionnelles MVP
6. Architecture des Données
7. Endpoints API
8. Exigences UI/UX
9. Authentification & Autorisations
10. Règles Métier
11. Stack Technique
12. Contraintes Techniques
13. Estimation des Coûts
14. Phasage de l'Implémentation
15. Indicateurs de Succès
16. Roadmap V2+

---

## 1. CONTEXTE DU PROJET

### 1.1 Résumé Exécutif

La Plateforme EIS Club est la présence web officielle du club des étudiants internationaux de l'ENSATE (École Nationale des Sciences Appliquées de Tétouan). Elle combine une vitrine numérique premium mettant en avant l'identité, les activités et les réalisations du club, avec un annuaire professionnel interne — un mini-LinkedIn dédié — permettant aux membres de se rendre visibles auprès des entreprises partenaires.

### 1.2 Problème à Résoudre

Les étudiants internationaux de l'ENSATE font face à deux problèmes distincts mais liés :

**Problème 1 — Invisibilité professionnelle :** Les étudiants internationaux (Guinée, Sénégal, Côte d'Ivoire, Cameroun, Burkina Faso, Mali, Maroc) n'ont pas de vitrine structurée pour montrer leurs compétences aux entreprises locales. Leurs profils sont dispersés (LinkedIn personnel, CV papier) et le club ne dispose d'aucun outil pour les présenter collectivement comme un vivier de talents.

**Problème 2 — Absence de présence web :** Le club EIS n'a pas de site web officiel. Quand un partenaire potentiel, un sponsor ou un futur membre veut découvrir le club, il n'y a aucune destination web professionnelle. Les événements (Iftar Collectif, GITEX Africa, Mercredi Traditionnel, Recensement Général), les projets réalisés et la vision du club ne sont visibles que sur les réseaux sociaux — éphémères et non structurés.

### 1.3 Solution Proposée

Une plateforme web unique qui :

- Sert de vitrine officielle du club EIS : accueil, vision, piliers, bureau, événements, projets réalisés, partenaires
- Offre un annuaire professionnel où chaque membre crée un profil complet (compétences, filière, année, stages, projets)
- Permet aux entreprises partenaires de consulter l'annuaire et d'identifier des talents
- Donne au bureau EIS un dashboard d'administration pour gérer les membres, et Sanity Studio pour gérer les événements, challenges, partenaires et contenu vitrine

### 1.4 Positionnement

"La plateforme qui connecte les ambassadeurs de demain aux opportunités d'aujourd'hui — vitrine officielle et annuaire professionnel du club EIS de l'ENSATE."

Il n'existe aucune plateforme dédiée aux clubs d'étudiants internationaux des ENSA au Maroc. La Plateforme EIS Club pose les fondations d'un outil qui pourrait être répliqué dans l'ensemble du réseau ENSA.

---

## 2. VISION PRODUIT

### 2.1 Proposition de Valeur

**Formule de Steve Blank :**

> Nous aidons **les étudiants internationaux de l'ENSATE** à **se connecter aux opportunités professionnelles** en leur offrant **un annuaire de compétences accessible par les entreprises partenaires**, adossé à la vitrine numérique officielle du club EIS.

### 2.2 Bénéfices Clés

| Bénéfice | Description |
|----------|-------------|
| **Visibilité professionnelle** | Chaque membre dispose d'un profil structuré visible par les entreprises partenaires — fini l'invisibilité |
| **Vitrine premium** | Le club a enfin une présence web à la hauteur de ses ambitions — institutionnelle, chaleureuse, professionnelle |
| **Pont entreprises-étudiants** | Les partenaires accèdent directement au vivier de talents — filtré par compétences, filière, année |
| **Crédibilité du club** | Lors du démarchage partenaires, le bureau peut montrer la plateforme comme preuve de sérieux et d'organisation |
| **Mémoire institutionnelle** | Les événements et projets passés sont documentés et accessibles — le mandat suivant hérite d'un historique complet |

### 2.3 Scope MVP (V1)

| Inclus | Exclus (V2+) |
|--------|--------------|
| ✅ Vitrine publique complète (accueil, about, événements, projets, challenges, partenaires) | ❌ Messagerie interne entre membres |
| ✅ Inscription et authentification membres | ❌ Système de candidature à des offres |
| ✅ Profils membres complets | ❌ Blog / articles |
| ✅ Annuaire professionnel avec recherche et filtres | ❌ Forum de discussion |
| ✅ Accès partenaires à l'annuaire | ❌ Notifications push |
| ✅ Gestion événements (passés et à venir) | ❌ Intégration réseaux sociaux |
| ✅ Dashboard admin (bureau EIS) | ❌ Multi-langue (FR/EN/AR) |
| ✅ Design responsive (desktop-first) | ❌ Application mobile native |

---

## 3. PERSONAS UTILISATEURS

### 3.1 Persona Principal : L'Étudiant International Membre

| Attribut | Valeur |
|----------|--------|
| **Profil type** | Étudiant(e) international(e), 20-25 ans |
| **Origine** | Guinée, Sénégal, Côte d'Ivoire, Cameroun, Burkina Faso, Mali |
| **École** | ENSATE — Tétouan |
| **Filière** | Génie Informatique, Génie Industriel, Génie Civil, etc. |
| **Statut** | Membre actif du club EIS |

**Citation :**

> "Je suis en 4ème année Génie Informatique, j'ai fait un stage chez une ESN à Casablanca et je maîtrise React et Python. Mais les entreprises de Tétouan ne savent même pas que j'existe."

**Jobs to Be Done :**
1. Se rendre visible professionnellement auprès des entreprises partenaires
2. Montrer ses compétences, stages et projets de manière structurée
3. Découvrir les profils et compétences des autres membres du club
4. Suivre les événements et activités du club

**Pains :**
1. Pas de plateforme dédiée pour se présenter aux entreprises locales
2. CV classiques qui ne transmettent pas la richesse du parcours
3. Sentiment d'invisibilité en tant qu'étudiant international

**Gains recherchés :**
1. Un profil professionnel mis en avant auprès des recruteurs partenaires
2. Appartenance à une communauté visible et crédible
3. Accès facilité aux opportunités professionnelles

### 3.2 Persona Secondaire : L'Entreprise Partenaire

| Attribut | Valeur |
|----------|--------|
| **Profil type** | RH ou manager d'entreprise partenaire du club |
| **Objectif** | Identifier des talents pour stages, PFE ou recrutement |
| **Besoin** | Consulter l'annuaire, filtrer par compétences et filière |

**Besoin principal :** Accéder rapidement à un vivier de talents qualifiés, filtrés par compétences techniques et filière.

### 3.3 Persona Tertiaire : Le Bureau EIS (Admin)

| Attribut | Valeur |
|----------|--------|
| **Profil type** | Membre du bureau exécutif du club |
| **Rôle** | Président, VP, Secrétaire Général, Responsable comm' |
| **Objectif** | Gérer le contenu de la plateforme et piloter la communauté |

**Besoin principal :** Administrer la plateforme : valider les inscriptions, publier des événements, gérer les partenaires, mettre à jour le contenu vitrine.

---

## 4. PARCOURS UTILISATEUR

### 4.1 Vue d'Ensemble

```
VISITEUR (vitrine publique)
       │
       ├──► Découvre le club (Accueil, About, Events, Projets, Partenaires)
       │
       └──► Décide de rejoindre
              │
              ▼
INSCRIPTION (2 min)
       │
       ▼
COMPLÉTION DU PROFIL (5-10 min)
       │
       ├── Infos personnelles (nom, prénom, photo, bio)
       ├── Formation (filière, année)
       ├── Compétences (max 15)
       ├── Expériences (stages, emplois)
       ├── Projets réalisés (projets personnels, académiques, associatifs)
       └── Centres d'intérêt
       │
       ▼
PROFIL 100% COMPLÉTÉ → VISIBLE DANS L'ANNUAIRE
       │
       ▼
ESPACE MEMBRE (annuaire, profils, événements)
```

### 4.2 Flux Visiteur (Public)

Le visiteur arrive sur la plateforme (lien partagé par le club, réseaux sociaux, recherche Google). Il découvre :

1. **Page d'accueil** — Hero section, chiffres clés, présentation rapide du club, CTA "Découvrir" et "Rejoindre"
2. **À propos** — Vision du club, les 3 piliers (Opportunités, Communauté, Réseau), le bureau exécutif avec photos
3. **Événements** — Grille des événements passés et à venir (Iftar Collectif, GITEX Africa, Mercredi Traditionnel, etc.)
4. **Projets réalisés** — Cards des projets du mandat (Recensement Général, recherche d'encadrante, etc.)
5. **Partenaires** — Logos et descriptions des entreprises partenaires

Le visiteur peut ensuite cliquer "Rejoindre le club" pour s'inscrire.

### 4.3 Flux Membre

**Inscription :**

| Champ | Type | Obligatoire |
|-------|------|-------------|
| Prénom | Text | ✅ |
| Nom | Text | ✅ |
| Email | Email | ✅ |
| Mot de passe | Password | ✅ |

**Validations :**

| Champ | Règles |
|-------|--------|
| Prénom / Nom | Min 2 caractères |
| Email | Format email valide |
| Mot de passe | Min 8 caractères, 1 majuscule, 1 chiffre |

Après inscription, le membre accède à son espace personnel. Son profil n'est pas encore visible dans l'annuaire tant qu'il n'est pas 100% complété.

**Complétion du profil :**

| Section | Champs | Obligatoire pour apparaître dans l'annuaire |
|---------|--------|----------------------------------------------|
| Infos personnelles | Photo, bio, téléphone, LinkedIn, GitHub | ✅ |
| Formation | Filière, année d'études, pays d'origine | ✅ |
| Compétences | Liste de compétences (min 1, max 15) | ✅ |
| Expériences | Au moins 1 expérience (stage, emploi, autre) | ✅ |
| Projets réalisés | Au moins 1 projet (personnel, académique, associatif) | ✅ |
| Centres d'intérêt | Tags libres | ✅ |

**Moment aha :** Le membre voit son profil apparaître dans l'annuaire aux côtés de ses pairs, prêt à être découvert par des entreprises.

### 4.4 Flux Partenaire

L'entreprise partenaire reçoit un lien ou des identifiants du bureau EIS :

1. Se connecte avec son compte partenaire
2. Accède à l'annuaire des membres
3. Filtre par compétences, filière, année
4. Consulte les profils détaillés des membres

Le partenaire ne peut pas modifier de profils ni accéder à l'administration.

### 4.5 Flux Admin (Bureau EIS)

Le bureau EIS a accès à deux outils d'administration :

**Dashboard Next.js (`/admin`)** — pour les données applicatives :
1. **Dashboard** — Stats globales (nb membres, profils complétés, événements, partenaires)
2. **Gestion membres** — Liste, validation, suspension, suppression

**Sanity Studio (`/studio`)** — pour le contenu éditorial :
3. **Événements** — Créer, modifier, publier des événements avec images et galeries
4. **Projets du club** — Documenter les réalisations du mandat
5. **Challenges** — Gérer les défis et compétitions
6. **Partenaires** — Ajouter et gérer les entreprises partenaires
7. **Bureau** — Mettre à jour les membres du bureau exécutif
8. **Contenu vitrine** — Modifier les textes et images de la vitrine

---

## 5. SPÉCIFICATIONS FONCTIONNELLES MVP

### 5.1 Vitrine Publique

**Page d'accueil**

| Élément | Contenu |
|---------|---------|
| Hero section | Titre accrocheur, sous-titre, CTA "Découvrir le club" + "Rejoindre", image/illustration |
| Chiffres clés | Nombre de membres, pays représentés, événements organisés, partenaires |
| Présentation rapide | 3 cards pour les 3 piliers (Opportunités, Communauté, Réseau) |
| Événements à la une | 3 derniers événements en cards |
| Partenaires | Carrousel de logos |
| CTA final | "Rejoindre le club EIS" |

**Page À propos**

| Élément | Contenu |
|---------|---------|
| Vision & Mission | Texte de présentation du club |
| Les 3 piliers | Détail de chaque pilier avec icône et description |
| Le bureau | Grille de cards avec photo, nom, poste de chaque membre du bureau |
| Chiffres | Pays, filières, promotions représentés |

**Page Événements**

| Élément | Contenu |
|---------|---------|
| Filtre | Onglets "Tous" / "À venir" / "Passés" |
| Cards | Image, titre, date, lieu, catégorie (badge coloré), description courte |
| Page détail | Description complète, galerie photos, infos pratiques |

**Page Projets Réalisés**

| Élément | Contenu |
|---------|---------|
| Cards | Image, titre, date, description courte, badge catégorie |
| Page détail | Description complète, images, impact, participants |

Projets à documenter (mandat actuel) :
- Iftar Collectif du Ramadan 2026
- Recensement Général des Étudiants
- Recherche d'encadrante
- Participation au GITEX Africa
- Mercredi Traditionnel

**Page Challenges**

| Élément | Contenu |
|---------|---------|
| Cards | Image, titre, dates (début/fin), description courte, statut (en cours/terminé) |
| Page détail | Description complète, règles, récompenses, dates |

**Page Partenaires**

| Élément | Contenu |
|---------|---------|
| Grille | Logo, nom, description courte, site web |
| Niveau | Badge partenaire (Platine, Or, Argent — géré via Sanity) |

### 5.2 Annuaire Professionnel

| Fonctionnalité | Description |
|----------------|-------------|
| Liste des profils | Grille de cards avec photo, nom, filière, année, top 3 compétences |
| Recherche | Barre de recherche textuelle (nom, compétence, filière) |
| Filtres | Filière, année, compétences, pays d'origine |
| Page profil | Profil complet : bio, formation, compétences, expériences, projets réalisés, centres d'intérêt, liens (LinkedIn, GitHub) |
| Visibilité | Seuls les profils 100% complétés apparaissent |

### 5.3 Espace Membre

| Fonctionnalité | Description |
|----------------|-------------|
| Mon profil (édition) | Formulaire de complétion/modification du profil |
| Jauge de complétion | Barre de progression indiquant le % de profil complété |
| Prévisualisation | Voir son profil tel qu'il apparaîtra dans l'annuaire |
| Paramètres de visibilité | Choisir si le téléphone et l'email sont publics ou masqués |

### 5.4 Dashboard Admin

| Fonctionnalité | Description |
|----------------|-------------|
| Stats globales | Cards : nb membres, profils complétés (%), événements, partenaires |
| Gestion membres | Tableau : nom, filière, année, statut profil, date inscription. Actions : valider, suspendre, supprimer |
| Lien Sanity Studio | Bouton d'accès direct à Sanity Studio (`/studio`) pour gérer le contenu éditorial |

### 5.5 Sanity Studio — Gestion du contenu éditorial

Le bureau EIS utilise Sanity Studio (accessible via `/studio` sur la plateforme) pour gérer tout le contenu dynamique de la vitrine. L'interface est visuelle, avec preview en temps réel et historique des modifications.

| Contenu | Actions | Interface |
|---------|---------|-----------|
| Événements | Créer, modifier, publier, supprimer. Upload images, galerie, catégorisation | Formulaire Sanity avec rich text |
| Projets du club | Créer, modifier, publier. Images, description de l'impact | Formulaire Sanity avec rich text |
| Challenges | Créer, modifier, publier. Règles, dates, récompenses | Formulaire Sanity avec rich text |
| Partenaires | Ajouter, modifier, désactiver. Logo, site web, niveau (Platine/Or/Argent) | Formulaire Sanity |
| Bureau | Ajouter, modifier, réordonner. Photo, poste, LinkedIn | Formulaire Sanity avec drag & drop |
| Contenu vitrine | Modifier les textes (hero, about, vision, piliers, chiffres) | Formulaire Sanity avec rich text |

---

## 6. ARCHITECTURE DES DONNÉES

### 6.1 Diagramme des Relations

```
User (1) ──────────────── (1) MemberProfile
  │                              │
  │                              ├── (N) MemberSkill ──── (1) Skill
  │                              │
  │                              ├── (N) Experience
  │                              │
  │                              ├── (N) MemberProject
  │                              │
  │                              └── (N) MemberInterest ──── (1) Interest
  │
  └── role: MEMBER | PARTNER | ADMIN

─── CONTENU DYNAMIQUE (Sanity CMS) ───

Event          → Sanity document type
Project        → Sanity document type (réalisations du club)
Partner        → Sanity document type
BureauMember   → Sanity document type
ClubContent    → Sanity document type (textes vitrine)
Challenge      → Sanity document type
```

### 6.2 Schéma Prisma

```prisma
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

// ==========================================
// AUTH & USERS
// ==========================================

enum UserRole {
  MEMBER
  PARTNER
  ADMIN
}

enum UserStatus {
  PENDING    // En attente de validation admin
  ACTIVE     // Validé
  SUSPENDED  // Suspendu par un admin
}

model User {
  id            String    @id @default(cuid())
  email         String    @unique
  name          String
  password      String
  role          UserRole  @default(MEMBER)
  status        UserStatus @default(PENDING)
  emailVerified Boolean   @default(false)
  createdAt     DateTime  @default(now())
  updatedAt     DateTime  @updatedAt

  profile       MemberProfile?
  sessions      Session[]

  @@index([email])
  @@index([role])
  @@index([status])
}

model Session {
  id        String   @id @default(cuid())
  userId    String
  token     String   @unique
  expiresAt DateTime
  createdAt DateTime @default(now())

  user User @relation(fields: [userId], references: [id], onDelete: Cascade)

  @@index([userId])
  @@index([token])
}

// ==========================================
// MEMBER PROFILES
// ==========================================

enum Filiere {
  GENIE_INFORMATIQUE
  GENIE_INDUSTRIEL
  GENIE_CIVIL
  GENIE_ELECTRIQUE
  GENIE_MECANIQUE
  AUTRE
}

enum ExperienceType {
  STAGE
  EMPLOI
  BENEVOLAT
  AUTRE
}

model MemberProfile {
  id          String   @id @default(cuid())
  userId      String   @unique
  firstName   String
  lastName    String
  photo       String?  // URL de la photo
  bio         String?  // Max 500 caractères
  phone       String?
  linkedin    String?
  github      String?
  filiere     Filiere
  annee       Int      // 1 à 5
  paysOrigine String
  phonePublic Boolean  @default(false)
  emailPublic Boolean  @default(false)
  isComplete  Boolean  @default(false)
  createdAt   DateTime @default(now())
  updatedAt   DateTime @updatedAt

  user        User            @relation(fields: [userId], references: [id], onDelete: Cascade)
  skills      MemberSkill[]
  experiences Experience[]
  projects    MemberProject[]
  interests   MemberInterest[]

  @@index([userId])
  @@index([filiere])
  @@index([annee])
  @@index([paysOrigine])
  @@index([isComplete])
}

model Skill {
  id       String @id @default(cuid())
  name     String @unique
  category String // ex: "Frontend", "Backend", "Data", "Soft Skills"

  members MemberSkill[]

  @@index([name])
  @@index([category])
}

model MemberSkill {
  id        String @id @default(cuid())
  profileId String
  skillId   String

  profile MemberProfile @relation(fields: [profileId], references: [id], onDelete: Cascade)
  skill   Skill         @relation(fields: [skillId], references: [id], onDelete: Cascade)

  @@unique([profileId, skillId])
  @@index([profileId])
  @@index([skillId])
}

model Experience {
  id          String         @id @default(cuid())
  profileId   String
  type        ExperienceType
  title       String
  company     String?
  description String?        // Max 1000 caractères
  startDate   DateTime
  endDate     DateTime?
  createdAt   DateTime       @default(now())

  profile MemberProfile @relation(fields: [profileId], references: [id], onDelete: Cascade)

  @@index([profileId])
  @@index([type])
}

model MemberProject {
  id          String   @id @default(cuid())
  profileId   String
  title       String
  description String?  // Max 1000 caractères
  techStack   String?  // Technologies utilisées (ex: "React, Node.js, PostgreSQL")
  url         String?  // Lien vers le projet (GitHub, démo)
  date        DateTime
  createdAt   DateTime @default(now())

  profile MemberProfile @relation(fields: [profileId], references: [id], onDelete: Cascade)

  @@index([profileId])
}

model Interest {
  id   String @id @default(cuid())
  name String @unique

  members MemberInterest[]

  @@index([name])
}

model MemberInterest {
  id         String @id @default(cuid())
  profileId  String
  interestId String

  profile  MemberProfile @relation(fields: [profileId], references: [id], onDelete: Cascade)
  interest Interest      @relation(fields: [interestId], references: [id], onDelete: Cascade)

  @@unique([profileId, interestId])
  @@index([profileId])
  @@index([interestId])
}

// ==========================================
// CONTENU DYNAMIQUE → SANITY CMS
// ==========================================
// Les entités suivantes sont gérées dans Sanity Studio
// et consommées côté Next.js via GROQ queries :
//
// - Event (événements du club)
// - Project (réalisations/projets du club)
// - Partner (entreprises partenaires)
// - BureauMember (membres du bureau)
// - ClubContent (textes et images de la vitrine)
// - Challenge (défis/compétitions du club)
//
// Voir section 6.3 pour les schémas Sanity détaillés.
```

### 6.3 Schémas Sanity CMS (Contenu dynamique)

Le contenu dynamique de la vitrine (événements, projets du club, challenges, partenaires, bureau, textes) est géré via Sanity CMS. Le bureau EIS utilise Sanity Studio (interface visuelle, accessible via `/studio`) pour créer et modifier ce contenu sans toucher au code.

**Décision architecturale :** Sanity gère tout le contenu éditorial (vitrine). Prisma/Neon gère les données applicatives (users, profils, compétences, annuaire). Les deux ne se mélangent pas.

**Document type : `event`**

```typescript
// sanity/schemas/event.ts
export default {
  name: 'event',
  title: 'Événement',
  type: 'document',
  fields: [
    { name: 'title', title: 'Titre', type: 'string', validation: (Rule) => Rule.required() },
    { name: 'slug', title: 'Slug', type: 'slug', options: { source: 'title' } },
    { name: 'description', title: 'Description', type: 'blockContent' },
    { name: 'date', title: 'Date', type: 'datetime', validation: (Rule) => Rule.required() },
    { name: 'endDate', title: 'Date de fin', type: 'datetime' },
    { name: 'location', title: 'Lieu', type: 'string' },
    {
      name: 'category',
      title: 'Catégorie',
      type: 'string',
      options: {
        list: [
          { title: 'GITEX', value: 'gitex' },
          { title: 'Alumni Day', value: 'alumni' },
          { title: 'Mercredi Traditionnel', value: 'mercredi_trad' },
          { title: 'Hackathon', value: 'hackathon' },
          { title: 'Culturel', value: 'culturel' },
          { title: 'Sport', value: 'sport' },
          { title: 'Webinaire', value: 'webinaire' },
          { title: 'Sortie', value: 'sortie' },
          { title: 'Autre', value: 'autre' },
        ],
      },
    },
    { name: 'coverImage', title: 'Image de couverture', type: 'image', options: { hotspot: true } },
    { name: 'gallery', title: 'Galerie photos', type: 'array', of: [{ type: 'image', options: { hotspot: true } }] },
    { name: 'isPublished', title: 'Publié', type: 'boolean', initialValue: false },
  ],
}
```

**Document type : `project`**

```typescript
// sanity/schemas/project.ts
export default {
  name: 'project',
  title: 'Projet du Club',
  type: 'document',
  fields: [
    { name: 'title', title: 'Titre', type: 'string', validation: (Rule) => Rule.required() },
    { name: 'slug', title: 'Slug', type: 'slug', options: { source: 'title' } },
    { name: 'description', title: 'Description', type: 'blockContent' },
    { name: 'date', title: 'Date', type: 'datetime' },
    { name: 'coverImage', title: 'Image de couverture', type: 'image', options: { hotspot: true } },
    { name: 'gallery', title: 'Galerie', type: 'array', of: [{ type: 'image', options: { hotspot: true } }] },
    { name: 'impact', title: 'Impact', type: 'text' },
    { name: 'isPublished', title: 'Publié', type: 'boolean', initialValue: false },
  ],
}
```

**Document type : `challenge`**

```typescript
// sanity/schemas/challenge.ts
export default {
  name: 'challenge',
  title: 'Challenge / Compétition',
  type: 'document',
  fields: [
    { name: 'title', title: 'Titre', type: 'string', validation: (Rule) => Rule.required() },
    { name: 'slug', title: 'Slug', type: 'slug', options: { source: 'title' } },
    { name: 'description', title: 'Description', type: 'blockContent' },
    { name: 'startDate', title: 'Date de début', type: 'datetime' },
    { name: 'endDate', title: 'Date de fin', type: 'datetime' },
    { name: 'coverImage', title: 'Image de couverture', type: 'image', options: { hotspot: true } },
    { name: 'rules', title: 'Règles', type: 'blockContent' },
    { name: 'prizes', title: 'Récompenses', type: 'text' },
    { name: 'isPublished', title: 'Publié', type: 'boolean', initialValue: false },
  ],
}
```

**Document type : `partner`**

```typescript
// sanity/schemas/partner.ts
export default {
  name: 'partner',
  title: 'Partenaire',
  type: 'document',
  fields: [
    { name: 'name', title: 'Nom', type: 'string', validation: (Rule) => Rule.required() },
    { name: 'logo', title: 'Logo', type: 'image' },
    { name: 'website', title: 'Site web', type: 'url' },
    { name: 'description', title: 'Description', type: 'text' },
    {
      name: 'level',
      title: 'Niveau',
      type: 'string',
      options: { list: ['platine', 'or', 'argent'] },
      initialValue: 'argent',
    },
    { name: 'isActive', title: 'Actif', type: 'boolean', initialValue: true },
    { name: 'order', title: 'Ordre d\'affichage', type: 'number' },
  ],
}
```

**Document type : `bureauMember`**

```typescript
// sanity/schemas/bureauMember.ts
export default {
  name: 'bureauMember',
  title: 'Membre du Bureau',
  type: 'document',
  fields: [
    { name: 'name', title: 'Nom complet', type: 'string', validation: (Rule) => Rule.required() },
    { name: 'role', title: 'Poste', type: 'string', validation: (Rule) => Rule.required() },
    { name: 'photo', title: 'Photo', type: 'image', options: { hotspot: true } },
    { name: 'linkedin', title: 'LinkedIn', type: 'url' },
    { name: 'order', title: 'Ordre d\'affichage', type: 'number' },
  ],
}
```

**Document type : `clubContent`**

```typescript
// sanity/schemas/clubContent.ts
export default {
  name: 'clubContent',
  title: 'Contenu Vitrine',
  type: 'document',
  fields: [
    {
      name: 'section',
      title: 'Section',
      type: 'string',
      options: { list: ['hero', 'about', 'vision', 'piliers', 'chiffres'] },
    },
    { name: 'title', title: 'Titre', type: 'string' },
    { name: 'description', title: 'Description', type: 'blockContent' },
    { name: 'image', title: 'Image', type: 'image', options: { hotspot: true } },
  ],
}
```

### 6.4 Notes techniques sur l'architecture

- **Prisma (Neon)** gère les données applicatives : users, sessions, profils membres, compétences, expériences, projets personnels, centres d'intérêt, annuaire. Index sur tous les champs de filtrage.
- **Sanity CMS** gère le contenu éditorial : événements, projets du club, challenges, partenaires, bureau, textes vitrine. Le bureau EIS édite via Sanity Studio (`/studio`), interface visuelle avec preview en temps réel.
- **Relation MemberSkill N:N** : permet à un skill d'être partagé entre membres et facilite les filtres "tous les membres qui maîtrisent React"
- **isComplete calculé** : mis à jour via un trigger applicatif chaque fois que le profil est modifié — vérifie que tous les champs obligatoires sont remplis (y compris au moins 1 projet)
- **BureauMember dans Sanity** : le bureau change à chaque mandat, et l'édition se fait visuellement sans intervention dev
- **GROQ queries** : les pages vitrine récupèrent le contenu Sanity via des requêtes GROQ côté serveur (ISR / revalidation on-demand)

---

## 7. ENDPOINTS API

### 7.1 Architecture

L'API utilise les Server Actions de Next.js (App Router) pour les mutations et les Route Handlers pour les lectures publiques. Toutes les actions sont validées via Zod et sécurisées via Next Safe Action avec middleware d'authentification.

### 7.2 Routes Publiques (Vitrine) — via Sanity GROQ

Les pages vitrine récupèrent le contenu directement depuis Sanity via des requêtes GROQ dans les Server Components. Pas de routes API nécessaires — le contenu est fetch côté serveur avec ISR (revalidation on-demand via webhook Sanity).

```typescript
// Exemples de GROQ queries dans les Server Components
const events = await sanityClient.fetch(`*[_type == "event" && isPublished == true] | order(date desc)`)
const projects = await sanityClient.fetch(`*[_type == "project" && isPublished == true] | order(date desc)`)
const challenges = await sanityClient.fetch(`*[_type == "challenge" && isPublished == true] | order(startDate desc)`)
const partners = await sanityClient.fetch(`*[_type == "partner" && isActive == true] | order(order asc)`)
const bureau = await sanityClient.fetch(`*[_type == "bureauMember"] | order(order asc)`)
const heroContent = await sanityClient.fetch(`*[_type == "clubContent" && section == "hero"][0]`)
```

| Route | Description |
|-------|-------------|
| `/api/sanity/revalidate` | Webhook Sanity → revalidation ISR on-demand (déclenché automatiquement à chaque publication dans Sanity Studio) |

### 7.3 Routes Authentifiées — Membre

| Méthode | Route / Action | Description |
|---------|----------------|-------------|
| GET | `/api/profile/me` | Profil du membre connecté |
| Server Action | `updateProfile` | Mettre à jour son profil |
| Server Action | `updateSkills` | Ajouter/retirer des compétences |
| Server Action | `addExperience` | Ajouter une expérience |
| Server Action | `updateExperience` | Modifier une expérience |
| Server Action | `deleteExperience` | Supprimer une expérience |
| Server Action | `addProject` | Ajouter un projet réalisé |
| Server Action | `updateProject` | Modifier un projet réalisé |
| Server Action | `deleteProject` | Supprimer un projet réalisé |
| Server Action | `updateInterests` | Mettre à jour ses centres d'intérêt |
| Server Action | `updateVisibility` | Modifier la visibilité téléphone/email |

### 7.4 Routes Authentifiées — Annuaire

| Méthode | Route | Description | Accès |
|---------|-------|-------------|-------|
| GET | `/api/directory` | Liste des profils complets (paginée, filtrée) | MEMBER, PARTNER, ADMIN |
| GET | `/api/directory/[id]` | Profil détaillé d'un membre | MEMBER, PARTNER, ADMIN |
| GET | `/api/directory/filters` | Options de filtrage disponibles (filières, compétences, années) | MEMBER, PARTNER, ADMIN |

**Paramètres de filtrage `/api/directory` :**

| Paramètre | Type | Description |
|-----------|------|-------------|
| `q` | string | Recherche textuelle (nom, compétence) |
| `filiere` | enum | Filtrer par filière |
| `annee` | number | Filtrer par année |
| `skills` | string[] | Filtrer par compétences |
| `pays` | string | Filtrer par pays d'origine |
| `page` | number | Pagination (défaut: 1) |
| `limit` | number | Items par page (défaut: 12, max: 50) |

### 7.5 Routes Admin

| Méthode | Route / Action | Description |
|---------|----------------|-------------|
| **Membres** | | |
| GET | `/api/admin/members` | Liste de tous les membres (avec statut) |
| Server Action | `validateMember` | Valider un membre en attente |
| Server Action | `suspendMember` | Suspendre un membre |
| Server Action | `deleteMember` | Supprimer un membre |

**Note :** La gestion des événements, projets du club, challenges, partenaires, bureau et contenu vitrine se fait directement dans Sanity Studio (`/studio`). Le bureau EIS y accède pour créer, modifier et publier du contenu via une interface visuelle — aucune route API custom nécessaire pour ces opérations.

### 7.6 Routes Auth (Better Auth)

| Méthode | Route | Description |
|---------|-------|-------------|
| POST | `/api/auth/sign-up` | Inscription |
| POST | `/api/auth/sign-in` | Connexion |
| POST | `/api/auth/sign-out` | Déconnexion |
| POST | `/api/auth/forgot-password` | Mot de passe oublié |
| POST | `/api/auth/reset-password` | Réinitialisation mot de passe |
| GET | `/api/auth/session` | Session courante |

---

## 8. EXIGENCES UI/UX

### 8.1 Direction Artistique

**Positionnement visuel :** Institutionnel & Chaleureux — fond clair, accents bleu profond et or. Excellence académique et esprit communautaire d'ambassadeurs.

**Attributs de marque :** International, Ambassadeur, Solidaire, Ambitieux, Multiculturel

**Principes directeurs :**

| Principe | Description |
|----------|-------------|
| **Excellence** | Un design premium qui inspire confiance et crédibilité institutionnelle |
| **Communauté** | Chaque élément reflète l'entraide, la diversité et l'esprit d'ambassadeur |
| **Action** | Chaque écran guide vers la prochaine étape : s'inscrire, participer, se connecter |
| **Identité** | Célébrer la richesse de chaque nation tout en affirmant l'unité du club |

**Citation de référence :** "Chaque nation a sa voix. Chaque étudiant a sa place. Aucun talent invisible."

### 8.2 Palette de Couleurs

**Primary (Bleu Profond)** — Confiance, navigation, fond principal

| Token | Hex | Usage |
|-------|-----|-------|
| `primary-900` | `#0D1B2A` | Fond sidebar, footer, éléments dominants |
| `primary-800` | `#1B2A4A` | Boutons primaires, headers |
| `primary-600` | `#234B73` | Textes secondaires, liens hover |
| `primary-100` | `#D6E4F0` | Backgrounds légers, tags |

**Accent (Or & Excellence)** — CTAs, accents, prestige

| Token | Hex | Usage |
|-------|-----|-------|
| `gold-600` | `#B8860B` | Bordures accent |
| `gold-500` | `#D4A843` | Boutons CTA, highlights, focus states |
| `gold-400` | `#E8C560` | Hover sur CTAs |
| `gold-100` | `#FBF5E0` | Background badges prestige |

**Surfaces** — Fond & lisibilité

| Token | Hex | Usage |
|-------|-----|-------|
| `white` | `#FFFFFF` | Fond principal |
| `slate-50` | `#F8FAFC` | Fond alterné, sections |
| `slate-100` | `#F1F5F9` | Cards, inputs background |
| `slate-200` | — | Borders, dividers |

**Neutres** — Texte

| Token | Hex | Usage |
|-------|-----|-------|
| `slate-900` | — | Titres, texte principal |
| `slate-700` | — | Texte secondaire |
| `slate-500` | — | Placeholders, captions |
| `slate-300` | — | Borders, boutons secondaires |

**Couleurs Piliers** — Identification instantanée

| Pilier | Hex | Signification |
|--------|-----|---------------|
| Opportunités | `#2563EB` (Bleu vif) | Ambition, tremplin professionnel |
| Communauté | `#059669` (Vert émeraude) | Croissance, lien humain |
| Réseau | `#D97706` (Ambre doré) | Connexions, rayonnement |

**Couleurs Événements** — Badges

| Événement | Hex |
|-----------|-----|
| GITEX | `#7C3AED` |
| Alumni Day | `#D4A843` |
| Mercredi Trad. | `#059669` |
| Hackathon | `#2563EB` |
| Culturel | `#EC4899` |
| Sport | `#EF4444` |
| Webinaire | `#06B6D4` |
| Sortie | `#84CC16` |

### 8.3 Typographie

**Font Family :** Poppins — police moderne, géométrique et conviviale. Alternative : System UI, Inter.

| Style | Taille | Poids | Usage |
|-------|--------|-------|-------|
| Display | 48px | Bold | Titres hero, pages d'ambassadeurs |
| Heading 1 | 36px | Bold | Titres de page |
| Heading 2 | 28px | Semibold | Sections |
| Heading 3 | 22px | Semibold | Sous-sections |
| Body | 16px | Regular | Texte courant |
| Caption | 12px | Medium | Labels, badges |

### 8.4 Iconographie

**Bibliothèque :** Lucide Icons (lucide.dev)
**Style :** Outline, Stroke: 1.5px

| Fonction | Icône | Fonction | Icône |
|----------|-------|----------|-------|
| Dashboard | LayoutDashboard | Communauté | Users |
| Opportunités | Target | Réseau | Globe |
| Événements | Calendar | Mentorat | UserPlus |
| GITEX | Rocket | Alumni | GraduationCap |
| Notifications | Bell | Paramètres | Settings |
| Recherche | Search | Fédération | Network |

### 8.5 Système de Spacing

**Base :** 4px

| Token | Valeur | Usage |
|-------|--------|-------|
| space-1 | 4px | Micro-ajustements |
| space-2 | 8px | Entre éléments compacts |
| space-3 | 12px | Padding boutons, inputs |
| space-4 | 16px | Gaps standards |
| space-6 | 24px | Sections internes |
| space-8 | 32px | Entre sections |
| space-12 | 48px | Séparations majeures |

### 8.6 Layout Plateforme

| Élément | Dimension |
|---------|-----------|
| Header | 64px |
| Sidebar (admin/membre) | 260px |
| Contenu principal | Restant, avec padding 32px |
| Breakpoints | sm: 640px, md: 768px, lg: 1024px, xl: 1280px |

### 8.7 Composants UI

**Boutons :**

| Type | Couleur fond | Usage |
|------|-------------|-------|
| Primary | `#1B2A4A` | Actions principales (S'inscrire, Enregistrer) |
| CTA Gold | `#D4A843` | Call-to-action premium (Rejoindre, Participer) |
| Secondary | Slate 300 | Actions secondaires (Annuler, Retour) |

**Badges Piliers :**
- Opportunités : fond bleu vif `#2563EB`, texte blanc
- Communauté : fond vert émeraude `#059669`, texte blanc
- Réseau : fond ambre doré `#D97706`, texte blanc

**Input :**
- Height: 44px
- Focus: Gold 500 (`#D4A843`)
- Border radius: 8px

### 8.8 Variables CSS

```css
:root {
  /* Fond & Surfaces */
  --color-white: #FFFFFF;
  --color-slate-50: #F8FAFC;
  --color-slate-100: #F1F5F9;

  /* Primary (Deep Blue) */
  --color-primary-900: #0D1B2A;
  --color-primary-800: #1B2A4A;
  --color-primary-600: #234B73;
  --color-primary-100: #D6E4F0;

  /* Accent (Gold) */
  --color-gold-600: #B8860B;
  --color-gold-500: #D4A843;
  --color-gold-400: #E8C560;
  --color-gold-100: #FBF5E0;

  /* Piliers */
  --pilier-opportunites: #2563EB;
  --pilier-communaute: #059669;
  --pilier-reseau: #D97706;

  /* Événements */
  --event-gitex: #7C3AED;
  --event-alumni: #D4A843;
  --event-mercredi: #059669;
  --event-hackathon: #2563EB;
  --event-culturel: #EC4899;
  --event-sport: #EF4444;
  --event-webinaire: #06B6D4;
  --event-sortie: #84CC16;
}
```

---

## 9. AUTHENTIFICATION & AUTORISATIONS

### 9.1 Solution retenue

| Choix | Outil | Raison |
|-------|-------|--------|
| **Retenu** | Better Auth | Open source, données chez nous, email/password + OAuth, extensible |
| Alternative rejetée | Clerk | Payant, données hébergées chez Clerk, vendor lock-in |
| Alternative rejetée | Supabase Auth | Nécessite Supabase comme BDD — on utilise Neon |
| Alternative rejetée | NextAuth | Moins feature-rich, pas de dashboard admin intégré |

### 9.2 Méthodes d'authentification MVP

| Méthode | Disponibilité |
|---------|---------------|
| Email + mot de passe | ✅ MVP |
| Google OAuth | ✅ MVP |

### 9.3 Matrice des Permissions

| Ressource | Visiteur | Membre (ACTIVE) | Partenaire | Admin |
|-----------|----------|-----------------|------------|-------|
| Vitrine publique | ✅ Lire | ✅ Lire | ✅ Lire | ✅ Lire + Éditer |
| Annuaire | ❌ | ✅ Lire | ✅ Lire | ✅ Lire + Gérer |
| Son profil | ❌ | ✅ CRUD | ❌ | ✅ CRUD |
| Profils des autres | ❌ | ✅ Lire | ✅ Lire | ✅ Lire + Supprimer |
| Événements | ✅ Lire | ✅ Lire | ✅ Lire | ✅ CRUD |
| Projets | ✅ Lire | ✅ Lire | ✅ Lire | ✅ CRUD |
| Partenaires | ✅ Lire (logos) | ✅ Lire | ✅ Lire | ✅ CRUD |
| Dashboard admin | ❌ | ❌ | ❌ | ✅ Accès complet |
| Gestion membres | ❌ | ❌ | ❌ | ✅ Valider, suspendre, supprimer |
| Sanity Studio (contenu éditorial) | ❌ | ❌ | ❌ | ✅ Accès complet via Sanity |
| Bureau (vitrine) | ✅ Lire | ✅ Lire | ✅ Lire | ✅ Éditer via Sanity |

### 9.4 Workflow d'inscription

```
Inscription (email + mdp)
       │
       ▼
Statut: PENDING
       │
       ▼
Admin valide le membre
       │
       ▼
Statut: ACTIVE → peut accéder à l'espace membre et l'annuaire
```

Un membre PENDING peut se connecter mais ne voit qu'un écran "En attente de validation par le bureau".

---

## 10. RÈGLES MÉTIER

### 10.1 Profils Membres

| Règle | Détail |
|-------|--------|
| **Profil complet obligatoire** | Un profil doit être 100% complété pour apparaître dans l'annuaire. Tous les champs sont requis : photo, bio, filière, année, pays, au moins 1 compétence, au moins 1 expérience, au moins 1 projet réalisé, au moins 1 centre d'intérêt |
| **Compétences** | Maximum 15 compétences par profil |
| **Expériences** | Maximum 10 expériences (stages + emplois + autres) |
| **Projets réalisés** | Maximum 10 projets par profil. Chaque projet a un titre, une description, une stack technique et un lien optionnel |
| **Bio** | Maximum 500 caractères |
| **Description expérience / projet** | Maximum 1000 caractères par entrée |
| **Visibilité données perso** | Le membre choisit si son téléphone et email sont visibles dans l'annuaire |
| **Calcul isComplete** | Vérifié à chaque mise à jour du profil : photo ≠ null AND bio ≠ null AND filiere ≠ null AND annee ≠ null AND paysOrigine ≠ null AND skills.length ≥ 1 AND experiences.length ≥ 1 AND projects.length ≥ 1 AND interests.length ≥ 1 |

### 10.2 Inscription & Accès

| Règle | Détail |
|-------|--------|
| **Validation admin** | Chaque nouvelle inscription doit être validée par un admin avant que le membre puisse accéder à l'annuaire |
| **Email unique** | Un seul compte par email |
| **Mot de passe** | Min 8 caractères, 1 majuscule, 1 chiffre |
| **Accès partenaire** | Compte créé par un admin, pas d'inscription libre pour les partenaires |

### 10.3 Événements (Sanity)

| Règle | Détail |
|-------|--------|
| **Tri automatique** | Les événements sont triés par date côté GROQ. Le statut "passé" / "à venir" est déduit de la date au moment du render (pas de champ statut en BDD) |
| **Publication** | Un événement n'est visible publiquement que si `isPublished = true` dans Sanity |
| **Images** | Upload via Sanity CDN avec hotspot (recadrage intelligent) |

### 10.4 Challenges (Sanity)

| Règle | Détail |
|-------|--------|
| **Publication** | Un challenge n'est visible publiquement que si `isPublished = true` |
| **Dates** | Chaque challenge a une date de début et de fin |

### 10.5 Partenaires (Sanity)

| Règle | Détail |
|-------|--------|
| **Niveaux** | 3 niveaux : Platine, Or, Argent — purement cosmétique (ordre d'affichage et badge) |
| **Activation** | Un partenaire inactif (`isActive = false`) n'apparaît plus sur la vitrine publique |

### 10.6 Contenu Vitrine (Sanity)

| Règle | Détail |
|-------|--------|
| **Édition via Sanity Studio** | Seuls les utilisateurs avec accès Sanity Studio peuvent modifier le contenu. Le bureau EIS reçoit des identifiants Sanity. |
| **Historique** | Sanity conserve l'historique complet de chaque document (révisions, auteurs, dates) |
| **Revalidation** | Chaque publication dans Sanity déclenche un webhook → revalidation ISR on-demand des pages impactées |

---

## 11. STACK TECHNIQUE

### 11.1 Stack Retenue

| Catégorie | Outil | Version | Raison |
|-----------|-------|---------|--------|
| Package Manager | pnpm | Latest | Standard IA5D — plus rapide que npm/yarn |
| Framework | Next.js (App Router) | Latest stable | Full-stack, Server Components, Server Actions, SEO natif |
| Langage | TypeScript strict | Latest | Zéro `any`, standard industrie |
| UI Framework | React | Latest stable | Plus grand écosystème, IA-friendly |
| Styling | Tailwind CSS | Latest | Utilitaire, IA-friendly, pas de fichiers séparés |
| Composants | Shadcn UI | Latest | Code owned, pas d'abstraction, JavaScript Rising Star |
| Icônes | Lucide React | Latest | Conforme à la charte graphique EIS |
| Animations | Motion.dev | Latest | Transitions douces, scroll animations |
| ORM | Prisma | Latest stable | Type-safe, IA-friendly, index support |
| Base de données | PostgreSQL (Neon) | 17+ | Serverless, branching Git, free tier généreux |
| Auth | Better Auth | Latest | Open source, données chez nous |
| Validation | Zod | Latest | Client + serveur, intégration Prisma |
| Formulaires | React Hook Form | Latest | Performant, recommandé par Shadcn |
| State serveur | TanStack Query | Latest | Fetch, cache, synchronisation |
| State URL | Nuqs | Latest | Filtres annuaire dans l'URL (partageables) |
| Hosting | Vercel Pro | | Serverless, DX excellente, Cron natif |
| CMS | Sanity | Latest | Headless CMS pour le contenu éditorial (événements, projets, partenaires, bureau, vitrine). Studio embarqué, GROQ queries, ISR, free tier généreux |
| Upload images | Sanity CDN + Uploadthing | Latest | Sanity CDN pour le contenu éditorial, Uploadthing pour les photos de profil membres |
| Analytics | PostHog | Latest | 1M events/mois gratuit, session replay |
| Monitoring | Sentry | Latest | Error tracking gratuit |

### 11.2 Alternatives Rejetées

| Outil rejeté | Raison du rejet |
|--------------|-----------------|
| Vue.js / Svelte | Moins maîtrisé par les LLMs, écosystème plus petit |
| MongoDB | Schéma trop flexible pour un annuaire structuré — SQL obligatoire |
| Supabase (BDD) | Neon est plus performant en serverless et offre le branching Git |
| Clerk (auth) | Payant, données externalisées, vendor lock-in |
| Bootstrap | En déclin, pas IA-friendly, pas compatible avec Shadcn |
| CSS Modules | Tailwind est plus rapide à itérer et mieux maîtrisé par l'IA |
| Redux | Zustand existe — plus simple, moins de boilerplate |
| Strapi (CMS) | Self-hosted, plus lourd à maintenir — Sanity est managé et a un meilleur free tier |
| Contentful (CMS) | Moins flexible que Sanity, pricing moins avantageux pour les petits projets |
| Admin CRUD custom | Développement coûteux (~20h) alors que Sanity Studio offre la même chose gratuitement avec une meilleure UX |

### 11.3 Arborescence du Projet

```
.
├── app/
│   ├── (public)/           ← Pages vitrine (accueil, about, events, projects, partners)
│   ├── (auth)/             ← Pages login, register
│   ├── (member)/           ← Pages membre protégées (profil, annuaire)
│   ├── (admin)/            ← Pages admin protégées (dashboard, gestion)
│   └── api/
│       ├── auth/           ← Routes Better Auth
│       ├── directory/      ← API annuaire
│       ├── events/         ← API événements publics
│       ├── projects/       ← API projets publics
│       ├── partners/       ← API partenaires publics
│       ├── content/        ← API contenu vitrine
│       ├── bureau/         ← API bureau
│       └── admin/          ← Routes admin protégées
├── actions/
│   ├── profile.ts          ← Server Actions profil
│   └── members.ts          ← Server Actions gestion membres (admin)
├── components/
│   ├── ui/                 ← Shadcn UI
│   ├── vitrine/            ← Composants vitrine
│   ├── directory/          ← Composants annuaire
│   ├── profile/            ← Composants profil membre
│   └── admin/              ← Composants admin
├── sanity/
│   ├── sanity.config.ts    ← Config Sanity Studio
│   ├── schemas/            ← Schémas Sanity (event, project, challenge, partner, bureau, content)
│   └── lib/
│       ├── client.ts       ← Sanity client
│       └── queries.ts      ← GROQ queries réutilisables
├── lib/
│   ├── db.ts               ← Prisma client singleton
│   ├── auth.ts             ← Better Auth config
│   ├── auth-client.ts      ← Client-side auth
│   ├── safe-action.ts      ← Next Safe Action config
│   └── utils.ts            ← Helpers
├── prisma/
│   └── schema.prisma
├── public/
│   └── images/             ← Assets statiques
└── tailwind.config.ts      ← Config avec variables charte EIS
```

---

## 12. CONTRAINTES TECHNIQUES

### 12.1 Performance

| Contrainte | Cible |
|------------|-------|
| Temps de chargement initial (LCP) | < 2s |
| Temps de réponse API | < 300ms |
| Score Lighthouse (Performance) | > 90 |
| Score Lighthouse (SEO) | > 95 |
| Score Lighthouse (Accessibility) | > 90 |
| Uptime | 99% |

### 12.2 SEO

| Contrainte | Implémentation |
|------------|----------------|
| Métadonnées dynamiques | `generateMetadata()` sur chaque page |
| Open Graph | Images OG dynamiques pour partage social |
| Sitemap | `sitemap.ts` auto-généré |
| Robots.txt | Configuré pour indexation des pages vitrine uniquement |
| Structured data | JSON-LD pour Organization, Event, Person |

### 12.3 Accessibilité

| Contrainte | Implémentation |
|------------|----------------|
| WCAG 2.1 AA | Contraste couleurs, navigation clavier, aria-labels |
| Focus visible | Outline Gold 500 sur focus |
| Alt text | Obligatoire sur toutes les images |
| Responsive | Desktop-first : 1280px → 640px |

### 12.4 Sécurité

| Contrainte | Implémentation |
|------------|----------------|
| HTTPS | Automatique via Vercel |
| Mots de passe | Hashés via bcrypt (Better Auth) |
| CSRF | Protection intégrée Better Auth |
| Rate limiting | Upstash Redis sur les routes sensibles (login, register) |
| Input validation | Zod sur toutes les entrées |
| Upload images | Validation type MIME + taille max (5MB) |

---

## 13. ESTIMATION DES COÛTS

### 13.1 Coûts Infrastructure Mensuels

| Service | Outil | Plan | Coût/mois |
|---------|-------|------|-----------|
| Hosting | Vercel | Hobby (Free) | $0 |
| Base de données | Neon | Free Tier (0.5 GB) | $0 |
| CMS | Sanity | Free Tier (100K API requests/mois, 1 GB assets) | $0 |
| Auth | Better Auth | Open source | $0 |
| Upload images (profils) | Uploadthing | Free Tier (2 GB) | $0 |
| Upload images (contenu) | Sanity CDN | Inclus dans Free Tier Sanity | $0 |
| Analytics | PostHog | Free Tier (1M events) | $0 |
| Monitoring | Sentry | Free Tier (5K events) | $0 |
| Domaine | Porkbun | .ma ou .club | ~$10-20/an |
| **TOTAL** | | | **~$0-2/mois** |

### 13.2 Justification Free Tier

Avec < 200 membres, < 2000 visiteurs/mois et des données majoritairement textuelles, les free tiers de tous les services sont largement suffisants pour le MVP. Le passage au plan payant ne sera nécessaire qu'en cas de croissance significative (> 500 visiteurs/jour ou > 10 GB de stockage images).

### 13.3 Coûts de Développement

Estimés dans la section Phasage ci-dessous.

---

## 14. PHASAGE DE L'IMPLÉMENTATION

### 14.1 Vue d'ensemble

| Sprint | Nom | Durée estimée | Focus |
|--------|-----|---------------|-------|
| Sprint 0 | Setup & Fondations | ~10h | Projet Next.js, Prisma, Better Auth, Sanity, Tailwind config charte EIS |
| Sprint 1 | Vitrine Publique + Sanity | ~18h | Accueil, About, Événements, Projets, Challenges, Partenaires, Bureau (contenu depuis Sanity) |
| Sprint 2 | Auth & Profils | ~18h | Inscription, connexion, création profil, complétion (compétences, expériences, projets perso), jauge |
| Sprint 3 | Annuaire | ~12h | Liste, recherche, filtres, page profil public, accès partenaire |
| Sprint 4 | Admin Dashboard | ~6h | Dashboard stats, gestion membres (validation/suspension), lien Sanity Studio |
| Sprint 5 | Polish & Deploy | ~8h | SEO, performance, tests, deploy Vercel, domaine |

**Total estimé : ~72h de développement**

**Note :** L'utilisation de Sanity CMS économise ~10-15h de développement en remplaçant les CRUDs admin (événements, projets, partenaires, bureau, contenu vitrine) par Sanity Studio, une interface visuelle prête à l'emploi.

### 14.2 Détail Sprint 0 — Setup & Fondations (~10h)

| Tâche | Durée |
|-------|-------|
| Init Next.js + TypeScript strict + pnpm | 0.5h |
| Config Tailwind avec variables charte EIS (couleurs, typographie, spacing) | 1h |
| Install et config Shadcn UI | 0.5h |
| Config Prisma + Neon + schéma complet + seed | 2h |
| Config Better Auth (email/password + Google OAuth) | 2h |
| Config Sanity (projet, schémas, Studio embarqué sur `/studio`, webhook revalidation) | 2h |
| Config Uploadthing (photos profils) | 0.5h |
| Layout de base (header, footer, sidebar) | 1.5h |

### 14.3 Détail Sprint 1 — Vitrine Publique + Sanity (~18h)

| Tâche | Durée |
|-------|-------|
| GROQ queries réutilisables + helpers Sanity | 1h |
| Page Accueil (hero, chiffres, piliers, événements à la une, partenaires, CTA — contenu depuis Sanity) | 4h |
| Page À propos (vision, piliers, bureau — contenu depuis Sanity) | 3h |
| Page Événements (liste avec filtres, page détail avec galerie — contenu depuis Sanity) | 3h |
| Page Projets du Club (liste, page détail — contenu depuis Sanity) | 2h |
| Page Challenges (liste, page détail — contenu depuis Sanity) | 2h |
| Page Partenaires (grille avec niveaux — contenu depuis Sanity) | 1h |
| Header/Navigation responsive | 1.5h |
| Footer | 0.5h |

### 14.4 Détail Sprint 2 — Auth & Profils (~18h)

| Tâche | Durée |
|-------|-------|
| Pages Login / Register | 3h |
| Middleware de protection des routes | 1h |
| Page "En attente de validation" | 1h |
| Formulaire de complétion profil (multi-étapes) | 5h |
| Jauge de complétion + logique isComplete | 2h |
| Gestion compétences (search + tag) | 2h |
| Gestion expériences (CRUD) | 2h |
| Gestion projets personnels réalisés (CRUD + lien + stack technique) | 2h |

### 14.5 Détail Sprint 3 — Annuaire (~12h)

| Tâche | Durée |
|-------|-------|
| Page annuaire (grille de cards) | 3h |
| Barre de recherche + filtres (Nuqs pour URL state) | 3h |
| Page profil public d'un membre | 3h |
| API directory avec pagination et filtres | 2h |
| Compte partenaire (accès annuaire uniquement) | 1h |

### 14.6 Détail Sprint 4 — Admin Dashboard (~6h)

| Tâche | Durée |
|-------|-------|
| Dashboard stats (cards + chiffres clés) | 2h |
| Gestion membres (tableau, validation, suspension, suppression) | 3h |
| Lien d'accès Sanity Studio + page d'explication pour le bureau | 1h |

**Rappel :** La gestion du contenu éditorial (événements, projets, challenges, partenaires, bureau, vitrine) est assurée par Sanity Studio — déjà configuré en Sprint 0.

### 14.7 Détail Sprint 5 — Polish & Deploy (~8h)

| Tâche | Durée |
|-------|-------|
| SEO (métadonnées, OG images, sitemap, robots.txt, JSON-LD) | 2h |
| Optimisation performance (images, lazy loading, ISR) | 2h |
| Tests manuels complets (tous les parcours) | 2h |
| Deploy sur Vercel + config domaine | 1h |
| Seed des données initiales (événements passés, bureau, partenaires) | 1h |

---

## 15. INDICATEURS DE SUCCÈS

### 15.1 KPIs de Lancement (M+1)

| KPI | Cible | Mesure |
|-----|-------|--------|
| Membres inscrits | ≥ 30 | Compteur BDD |
| Profils 100% complétés | ≥ 60% des inscrits | `isComplete = true` / total |
| Partenaires actifs | ≥ 3 | Compteur BDD |
| Visiteurs uniques/mois | ≥ 200 | PostHog |
| Score Lighthouse moyen | ≥ 90 | Lighthouse audit |

### 15.2 KPIs de Croissance (M+6)

| KPI | Cible | Mesure |
|-----|-------|--------|
| Membres inscrits | ≥ 80 | Compteur BDD |
| Profils complets | ≥ 80% | Ratio |
| Connexions partenaires/mois | ≥ 10 | PostHog events |
| Visiteurs uniques/mois | ≥ 500 | PostHog |
| Événements publiés | ≥ 15 | Compteur BDD |

---

## 16. ROADMAP V2+

| Version | Fonctionnalité | Priorité |
|---------|----------------|----------|
| V1.1 | Multi-langue (Français / English) | Haute |
| V1.1 | Notifications email (nouveau événement, profil validé) via Resend | Haute |
| V2 | Système de candidature à des offres de stage/emploi publiées par les partenaires | Haute |
| V2 | Export CV PDF depuis le profil | Haute |
| V2 | Messagerie interne entre membres | Moyenne |
| V2 | Blog / articles du club (via Sanity) | Moyenne |
| V2 | Mode sombre | Moyenne |
| V3 | Application mobile (React Native ou PWA) | Moyenne |
| V3 | Intégration LinkedIn (import de profil) | Moyenne |
| V3 | Forum de discussion par filière | Basse |
| V3 | Réplication pour d'autres clubs ENSA du réseau | Haute |

---

## CHECKLIST PRÉ-IMPLÉMENTATION

| Élément | Statut | Responsable |
|---------|--------|-------------|
| Compte Vercel créé | ⬜ | Dev |
| Projet Neon créé (base PostgreSQL) | ⬜ | Dev |
| Projet Sanity créé (dataset production) | ⬜ | Dev |
| Compte Uploadthing créé | ⬜ | Dev |
| Compte PostHog créé | ⬜ | Dev |
| Compte Sentry créé | ⬜ | Dev |
| Domaine acheté (Porkbun) | ⬜ | Bureau EIS |
| Logo EIS en SVG haute résolution | ⬜ | Bureau EIS |
| Photos des membres du bureau | ⬜ | Bureau EIS |
| Textes validés (vision, piliers, descriptions) | ⬜ | Bureau EIS |
| Liste des événements passés avec descriptions et images | ⬜ | Bureau EIS |
| Liste des partenaires avec logos | ⬜ | Bureau EIS |
| Google OAuth Client ID + Secret | ⬜ | Dev |
| Sanity API Token + Project ID configurés | ⬜ | Dev |
| Accès Sanity Studio pour le bureau EIS | ⬜ | Dev + Bureau |
| Variables d'environnement configurées | ⬜ | Dev |

---

**Plateforme EIS Club — PRD v1.1**

*"Chaque nation a sa voix. Chaque étudiant a sa place. Aucun talent invisible."*

**IA5D Consulting — Mars 2026**
