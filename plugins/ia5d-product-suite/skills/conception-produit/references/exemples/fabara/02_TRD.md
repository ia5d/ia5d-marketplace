# TRD — Fabara

**Document d'exigences techniques**

| | |
|---|---|
| Version | 1.6 — validée par le fondateur (D-047), choix marqués « proposé » compris ; révisions D-048 à D-063, D-137, D-215, D-216, D-220 |
| Date | 15 novembre 2026 |
| Produit | Fabara — fabara.tech |
| Entrées | [PRD v1.1](01_PRD.md) ; décisions D-036 à D-046 du [registre](../00_Pilotage/DECISIONS.md) |
| Documents suivants | App Flow, UX/UI design, schéma du backend, plan d'implémentation |

Ce document dit **avec quoi et comment** Fabara est construit. Chaque choix porte son option écartée et sa raison. Les choix validés par le fondateur renvoient à leur décision ; ceux qui précisent un bloc validé sans avoir été discutés un par un sont marqués **(proposé)** et se confirment à la relecture. Le détail des tables relève du schéma du backend ; les montants relèvent de l'étude financière.

---

## 1. Ce que la technique doit garantir

Le PRD fixe des exigences qui commandent l'architecture. Les voici, avec la réponse technique qui les tient.

| Exigence du PRD | Réponse technique | Section |
|---|---|---|
| Tous les espaces opérationnels au concours (D-038) | Services gérés, une seule application déployée, réemploi de Fabara CV | 2, 4, 16 |
| Web d'abord, mobile ensuite sur le même backend (D-039) | Cœur métier isolé et API versionnée ; contrats partagés avec le futur client Expo | 2, 5, 15 |
| Droits vérifiés à chaque accès, même par lien direct (RM-09) | Couche d'autorisation unique côté serveur ; requêtes toujours restreintes par contexte ; fichiers servis par liens temporaires | 6, 11 |
| Retrait de visibilité immédiat dans les recherches (F-VIS-04) | Recherche dans la base, droits dans la même requête | 8 |
| Recherche par sens avec rapprochements expliqués (F-REC-03, F-REC-04) | Recherche hybride ; explications calculées à partir des données | 8 |
| Aide à la décision de très haut niveau (D-046) | Couche d'indicateurs versionnés lisibles par grand secteur, calculs planifiés, comparaison besoins–vivier et assistant IA d'analyse libre sur une copie des données sans noms, dès le concours (D-049, D-050, D-062) | 9 |
| PDF fidèle à l'aperçu (F-CV-04) | Même moteur de mise en page pour l'aperçu et le PDF, repris de Fabara CV | 10 |
| IA gratuite pour les talents, coût maîtrisé (D-010) | Modèles choisis par tâche, cache, limites anti-abus identiques pour tous | 7 |
| Téléphone d'abord, connexion modeste (Q-01, Q-02) | Pages publiques rendues côté serveur, budget de poids par page, brouillons sauvegardés localement | 13 |
| Démonstration sur le service réel (D-048) | Jeu de démonstration injecté par un script avant le concours, sur les organisations réelles des écrans, dites démo, et des personnes inventées, supprimé ensuite (D-137) | 12, 14 |

---

## 2. Architecture d'ensemble

```
                    ┌───────────────────────────────────────────────┐
  Navigateur        │  Application web Next.js (Vercel, Europe)     │
  (téléphone        │                                               │
   d'abord, PWA) ──►│  Pages et écrans ──► API /api/v1 ──┐          │
                    │                                    ▼          │
  App Expo          │                         Cœur métier           │
  (plus tard) ─────►│  ───────────────►  règles · droits · contrats │
                    └──────────────┬──────────────┬───────┬─────────┘
                                   │              │       │
                       ┌───────────▼───┐  ┌───────▼──┐  ┌─▼────────────────┐
                       │ PostgreSQL     │  │ Cloudflare│  │ Inngest          │
                       │ (Neon)         │  │ R2        │  │ tâches de fond   │
                       │ données,       │  │ fichiers  │  │ import, sens,    │
                       │ recherche,     │  │ privés    │  │ e-mails, calculs │
                       │ indicateurs    │  └───────────┘  └──┬───────────────┘
                       └────────────────┘                    │
                                                   ┌─────────▼─────────────┐
                                                   │ Anthropic (Claude)    │
                                                   │ Modèle de sens (API)  │
                                                   │ Resend (e-mails)      │
                                                   └───────────────────────┘
   Suivi : Sentry (erreurs) · PostHog (usage)
   Une seule instance : fabara.tech (D-048)
```

**Principe (D-042).** Toutes les règles vivent dans le cœur métier. Les écrans du site et l'API n'en contiennent aucune : ils appellent le cœur. Le site est le premier client de l'API, l'application mobile le second. Au lancement, l'API est servie par l'application Next.js, en une seule mise en ligne ; le cœur étant un paquet séparé, l'API pourra devenir un service autonome sans réécriture.

---

## 3. Organisation du code

Un dépôt unique (monorepo), géré avec pnpm et Turborepo **(proposé)**.

```
fabara/
├── apps/
│   ├── web/            Next.js : pages publiques, quatre espaces, API /api/v1
│   └── mobile/         Expo — dossier créé plus tard, aucun code en phase 1 (D-039)
├── packages/
│   ├── core/           Cœur métier : services, règles, autorisation. Aucun import de Next.js
│   ├── contracts/      Schémas de données et de validation partagés (Zod), contrat OpenAPI généré
│   ├── db/             Schéma Prisma, migrations, accès aux données, requêtes SQL de recherche et d'indicateurs
│   ├── client/         Client typé de l'API, utilisé par le web et plus tard par Expo
│   ├── rendu-cv/       Moteur de mise en page et de PDF des CV, repris de Fabara CV
│   ├── ia/             Accès aux modèles, prompts versionnés, limites d'usage
│   ├── emails/         Gabarits React Email
│   ├── ui/             Jetons de design (couleurs, typographie, espacements) partagés web et mobile
│   └── config/         TypeScript, ESLint, réglages communs
└── tasks/              Suivi et leçons
```

| Choix | Écarté | Raison |
|---|---|---|
| Monorepo pnpm + Turborepo | Dépôts séparés par application | Les contrats et le cœur sont partagés ; un seul changement met tout à jour en même temps |
| `core` sans dépendance au framework web | Logique dans les composants Next.js | Condition pour servir le mobile sans réécriture (D-042) |

---

## 4. Stack retenue

| Couche | Choix | Écarté | Raison | Décision |
|---|---|---|---|---|
| Langage | TypeScript strict, partout | Python pour le serveur | Contrats et validations partagés du serveur au mobile ; l'IA passe par des API | D-042 |
| Web | Next.js (App Router), React | SvelteKit, Nuxt, Django, Laravel | Pages publiques rendues côté serveur ; React partagé avec le mobile ; réemploi de Fabara CV | D-042 |
| Mobile (plus tard) | Expo (React Native) | Flutter, natif iOS et Android | Même langage, même client, même validation | D-042 |
| Installable | PWA | — | Icône sur l'écran d'accueil sans passer par les stores | D-042 |
| Interface | Composants accessibles sans style imposé (Base UI, déjà dans Fabara CV) et Tailwind CSS | Bibliothèque de composants au style figé | La direction visuelle premium se dessine dans l'UX/UI, pas dans une bibliothèque | (proposé) |
| Formulaires | React Hook Form + Zod | Validation écrite à la main | Les mêmes schémas valident côté client, côté serveur et plus tard sur mobile | (proposé) |
| Base | PostgreSQL | MongoDB, Firestore, MySQL | Relations fortes, transactions, recherche et sens dans la même base | D-043 |
| Accès aux données | Prisma, SQL direct pour la recherche et les indicateurs | Drizzle | Déjà maîtrisé dans Fabara CV, compatible Better Auth, migrations éprouvées | D-043 |
| Recherche | PostgreSQL : texte intégral, tolérance aux fautes, pgvector | Meilisearch, Typesense, Elasticsearch, Algolia | Droits et visibilité appliqués dans la même requête | D-043 |
| Fichiers | Cloudflare R2 (S3) | AWS S3, stockage Supabase | Pas de frais de bande passante ; protocole déjà utilisé par Fabara CV | D-043 |
| Tâches de fond | Inngest | pg-boss, BullMQ | Exécution sur Vercel, reprise sur échec, étapes, planification | D-045 |
| Connexion | Better Auth | Clerk, Auth.js | Comptes dans notre base, gestion d'Expo, déjà en place dans Fabara CV | D-044 |
| IA | SDK IA de Vercel, Anthropic principal | Liaison directe à un seul fournisseur | Changer de fournisseur par configuration ; crédits Anthropic utilisables | D-044 |
| Import LinkedIn | Connecteur Apify qui lit le profil à partir de son lien, choisi après essai (QT-07) | API officielle LinkedIn, qui ne fournit que le nom, l'e-mail et la photo ; export PDF et texte collé, non retenus par le fondateur | Seule voie qui part du lien collé par le talent | D-055 |
| E-mails | Resend + React Email | Brevo, Amazon SES | Simplicité, gabarits en React, déjà dans Fabara CV | D-044 |
| Hébergement | Vercel Pro, région Europe de l'Ouest | Serveur loué, Railway, Render, Fly, Cloudflare Workers | Aucun serveur à administrer ; hébergeur naturel de Next.js | D-045 |
| Base gérée | Neon | Supabase, base sur serveur loué | pgvector, intégration Vercel, copie instantanée d'une base | D-045 |
| Limites d'usage | Upstash Redis | Compteurs dans PostgreSQL | Limites anti-abus et quotas d'IA rapides, sans charger la base ; déjà dans Fabara CV | (proposé) |
| Protection des formulaires | Cloudflare Turnstile à l'inscription et à la connexion | Captcha à images | Invisible pour l'utilisateur, gratuit | (proposé) |
| Erreurs | Sentry | — | Déjà dans Fabara CV | D-045 |
| Usage | PostHog | Google Analytics | Mesure des parcours et des indicateurs du PRD, données exportables | D-045 |
| Graphiques institutionnels | Choisis avec l'UX/UI | — | Le rendu des tableaux de bord dépend de la direction visuelle | — |

Les versions exactes sont arrêtées à la création du dépôt, sur les dernières versions stables ; Fabara CV utilise aujourd'hui Next.js 16.4, React 19.3, Prisma 7.10 et Better Auth 1.7.

---

## 5. API

### 5.1 Forme

- API HTTP **REST versionnée** sous `/api/v1`, décrite par un contrat **OpenAPI généré** à partir des schémas Zod de `packages/contracts` **(proposé)**. Le client typé `packages/client` en est tiré ; le web et Expo l'utilisent tel quel.
- Ressources nommées en français, comme le domaine : `/profils`, `/cv`, `/opportunites`, `/demarches`, `/organisations`, `/indicateurs`.
- Le web peut appeler le cœur directement côté serveur pour le rendu des pages ; toute action passe par les mêmes services que l'API, donc par les mêmes règles.

| Choix | Écarté | Raison |
|---|---|---|
| REST + OpenAPI | tRPC seul | Le mobile et d'éventuels partenaires institutionnels ont besoin d'un contrat lisible hors TypeScript |
| REST + OpenAPI | GraphQL | Le contrôle des droits champ par champ deviendrait plus difficile à garantir |

### 5.2 Règles communes

| Règle | Application |
|---|---|
| Contexte d'action | Chaque requête porte l'espace actif (talent ou organisation) ; le serveur vérifie l'appartenance valide à chaque appel (F-CPT-03, F-CPT-04) |
| Idempotence | Les créations sensibles (candidature, sollicitation, activation de partenariat) acceptent une clé d'idempotence : un double envoi ne crée rien de plus (F-DEM-03) |
| Versions | Les objets figés (version de CV, version d'offre) ne sont jamais modifiés ; une modification crée une version |
| Erreurs | Format unique : code, message lisible en français, champ concerné ; jamais de détail interne ni de donnée d'un autre utilisateur |
| Pagination | Par curseur sur toutes les listes |
| Traçabilité | Les actions importantes écrivent un événement : auteur, contexte d'action, date (Q-06) |
| Limites | Limites de débit par compte et par adresse sur les actions coûteuses ou sensibles |

---

## 6. Autorisation

C'est la pièce la plus importante de Fabara. Une seule couche, dans `packages/core`, décide de tout accès.

### 6.1 Les quatre conditions

Une action est permise si et seulement si :
1. le **compte** est actif et authentifié ;
2. l'**espace actif** correspond à une appartenance encore valide, avec le **rôle** requis (responsable, recruteur, analyste) ;
3. l'**organisation** dispose du **service** activé et du **périmètre** qui couvre la ressource (D-034) ;
4. la **ressource** l'autorise : visibilité choisie par le talent, démarche de cette organisation, partage explicite d'un document, blocage éventuel (F-VIS-07).

### 6.2 Mise en œuvre

- Une fonction unique `autoriser(acteur, action, ressource)` dans le cœur, appelée par chaque service avant toute lecture ou écriture **(proposé)**.
- Les fonctions d'accès aux données exigent un contexte : il est impossible d'écrire une requête sur les démarches sans passer l'organisation active. Une démarche d'une autre organisation n'est donc jamais chargée, même par erreur (RM-10).- Les recherches, suggestions et compteurs incluent les conditions de visibilité dans la requête SQL elle-même (section 8).
- Les droits sont relus à chaque requête : un membre retiré perd l'accès à l'action suivante, même avec un écran resté ouvert (F-CPT-04).
- Une **matrice de tests** couvre chaque rôle, chaque espace et chaque ressource : elle reprend la matrice des droits (`07_Developpement/08`) et les scénarios des notes V0. Elle est un critère de recette bloquant.

| Choix | Écarté | Raison |
|---|---|---|
| Autorisation dans le cœur, en TypeScript, testée | Règles d'accès écrites dans la base (Row Level Security) seules | Modèle trop riche pour être lisible et testable en politiques SQL ; on garde la possibilité d'ajouter des politiques de base en filet de sécurité **(proposé)** |
| Une fonction unique | Contrôles dispersés dans les écrans | Un contrôle oublié dans un écran suffirait à exposer un profil |

---

## 7. Intelligence artificielle

### 7.1 Couche d'accès

`packages/ia` passe par le SDK IA de Vercel. Anthropic est le fournisseur principal (D-044) : le fournisseur Anthropic du SDK appelle l'API officielle avec la clé du compte Fabara, ce qui consomme les crédits gratuits du compte. Les fonctions propres à Anthropic utiles à Fabara (cache des requêtes, lecture directe de PDF et d'images) sont accessibles par ce fournisseur.

### 7.2 Modèle par tâche

| Tâche | Modèle | Sortie | Garde-fou |
|---|---|---|---|
| Extraction d'un CV importé | Claude Haiku ; Sonnet si le document est difficile | Données structurées validées par un schéma Zod | Tout reste à confirmer par le talent (RM-04) |
| Lecture d'un CV scanné | Lecture optique sur le serveur (Tesseract), reprise de Fabara CV ; l'image n'est pas envoyée au modèle | Texte puis extraction | Masquage des données personnelles avant envoi, repris de Fabara CV |
| Correspondance d'un profil LinkedIn récupéré | Sans IA pour les champs déjà structurés ; Claude Haiku pour rapprocher intitulés et compétences du référentiel | Propositions d'ajout au profil | Masquage des données personnelles avant envoi ; tout reste à confirmer par le talent (RM-04) |
| Aide à la rédaction (profil, expériences, projets) | Claude Haiku | Propositions | Interdiction d'inventer (RM-05) inscrite dans les prompts et vérifiée sur un jeu d'essai |
| Adaptation d'un CV à une offre | Claude Haiku | Sélection et formulations proposées | Aucune expérience ni compétence créée |
| Aide à la rédaction d'une offre | Claude Haiku | Offre structurée à partir du besoin exprimé | Aucune condition ni rémunération inventée |
| Représentation par sens (recherche) | Modèle multilingue par API, Voyage ou OpenAI après essai | Vecteur par profil, par offre, par recherche | Recalculée à chaque modification |
| Assistant institutionnel (section 9.4, dès le concours) | Claude Sonnet ; Opus pour les questions difficiles | Requêtes d'analyse en lecture seule, puis réponse rédigée à partir de leurs résultats | Copie des données sans noms ni coordonnées ; masquage appliqué aux résultats ; aucune donnée personnelle envoyée au modèle |

### 7.3 Maîtrise du coût (D-010)

- Un PDF texte ou un fichier Word se lit sans IA.
- Cache des parties fixes des prompts (fonction Anthropic) et des réponses identiques.
- Limites anti-abus par compte et par jour, identiques pour tous, sans offre payante (RM-14), tenues dans Upstash Redis.
- Chaque appel enregistre son modèle, sa taille et son coût estimé : on suit la dépense réelle par fonctionnalité.

### 7.4 Qualité

- Prompts versionnés dans le code, jamais modifiés en production sans essai.
- Jeux d'essai fictifs (CV variés, offres variées) passés à chaque changement de prompt ou de modèle.
- Anthropic n'utilise pas par défaut les données envoyées par son API pour entraîner ses modèles (page de confidentialité du 18 août 2026, vérifiée le 8 novembre 2026) ; Fabara n'envoie aucun retour (pouces, signalements) qui lèverait cette protection. Conservation standard de 30 jours, conservation zéro possible sur accord. À reconfirmer pour les autres fournisseurs à l'ouverture des comptes.

---

## 8. Recherche

### 8.1 Trois signaux combinés

| Signal | Outil PostgreSQL | Ce qu'il trouve |
|---|---|---|
| Mots | Texte intégral en français, sans accents (`unaccent`) | « génie civil » trouve « Génie Civil » |
| Fautes de frappe | Lexique tiré du référentiel : les trigrammes (`pg_trgm`) proposent des candidats, la distance d'édition tranche (D-215) | « pyhton » trouve « Python » |
| Sens | Vecteurs (`pgvector`) | « analyse de données » trouve « data analysis » |

Les trois listes sont fusionnées par une méthode de classement simple et robuste (fusion des rangs) **(proposé)**. Les filtres explicites (type, lieu, disponibilité, formation obtenue ou préparée) s'appliquent avant le classement.

### 8.2 Droits dans la requête

La requête de recherche de profils contient elle-même les conditions : profil visible, organisation confirmée, périmètre accordé, pas de blocage. Le retrait de visibilité est donc effectif à la seconde (F-VIS-04). Les vecteurs sont des données dérivées : ils se recalculent, ils ne donnent aucun droit.

### 8.3 Explications

Les raisons d'un rapprochement sont **calculées à partir des données**, pas rédigées par l'IA (D-044) : compétence commune et son illustration, formation obtenue ou préparée, disponibilité comparée à la date de démarrage, langue demandée non renseignée. Elles sont donc toujours vraies et gratuites.

### 8.4 Référentiel de compétences

Point de départ proposé : **ESCO**, la classification européenne des compétences et métiers, disponible gratuitement en français et en anglais, complétée par les termes proposés par les talents et rapprochés par l'administration (F-PRO-04, F-ADM-08) **(proposé)**. Le schéma du backend précisera la gestion des synonymes.

Chaque compétence est rattachée à un ou plusieurs grands secteurs du pays, ou marquée transversale. Cette correspondance, tenue par l'administration, alimente la lecture par secteur des indicateurs et la comparaison besoins–vivier (D-050).

### 8.5 Montée en charge

Ce dispositif convient jusqu'à plusieurs centaines de milliers de profils. Au-delà, ou si les délais de réponse se dégradent, on réévaluera un moteur dédié, en conservant la règle des droits appliqués à la source (D-043).

---

## 9. Aide à la décision institutionnelle

L'espace institution est une offre payante et doit être de très haut niveau (D-046). Il repose sur quatre couches.

### 9.1 Une couche d'indicateurs définis

Chaque indicateur est un objet versionné : nom, définition, formule, population, unité, exclusions, règle de masquage. Les tableaux de bord et les exports lisent cette couche ; l'assistant s'en sert comme vocabulaire commun et peut aller au-delà, sur la copie d'analyse (9.4). Un même nom ne peut pas cacher deux formules différentes.

Premiers indicateurs (PRD F-INST-02 à F-INST-06 et F-INST-11) : profils du périmètre, compétences représentées, fins de formation prévues, disponibilités déclarées par type et période, qualité du renseignement, suites professionnelles connues, couverture des besoins publiés par le vivier. Le grand secteur du pays est une dimension de tous les indicateurs (D-050).

### 9.2 Des calculs planifiés et protégés

- Les indicateurs sont calculés par des tâches Inngest planifiées, et à la demande lors d'une configuration de partenariat. Chaque calcul est daté et conservé ; une vue affiche toujours sa date d'observation.
- Le **masquage des petits groupes** est appliqué pendant le calcul, avec un masquage complémentaire qui empêche de retrouver une valeur masquée par soustraction entre deux filtres (F-INST-07). Seuil : 5 profils (D-063).
- Ce qui sort du calcul ne contient aucun identifiant individuel. Un analyste ne peut donc pas obtenir une liste nominative par un détour (F-INST-08).

### 9.3 Des restitutions de qualité

- Tableaux de bord interactifs : filtres croisés, comparaisons, évolution dans le temps, cohortes de disponibilité par trimestre, répartition par pays de formation et par établissement.
- Projections des disponibilités à venir à partir des dates déclarées, présentées comme des projections, jamais comme des faits (RM-02).
- Fiches de synthèse prêtes à intégrer dans une note, puis exports conservant périmètre et réserves (F-INST-13, phase 2).

### 9.4 Un assistant d'analyse libre (dès le concours, D-049, D-062)

L'analyste pose n'importe quelle question en français sur le vivier couvert par son partenariat (« combien d'ingénieurs en génie civil seront disponibles au second semestre, et dans quels établissements ont-ils été formés ? »). L'assistant n'est pas limité à un catalogue : il croise, compare, projette et explique.

- **Copie d'analyse.** Une copie des données, tenue à jour, sans noms, sans coordonnées et sans texte libre qui pourrait identifier quelqu'un, restreinte au périmètre du partenariat de l'analyste.
- **Requêtes en lecture seule.** Claude écrit des requêtes SQL sur cette copie, exécutées par un compte de base qui n'a accès à rien d'autre, avec un délai et un volume limités.
- **Masquage en sortie.** Tout groupe de moins de 5 profils est masqué ; une requête qui isolerait un trop petit groupe est refusée.
- **Réponse vérifiable.** Le chiffre vient de la requête exécutée ; la réponse affiche les critères, la date des données et les limites, et la requête reste consultable. Une projection est présentée comme telle.
- **Rien de personnel vers le modèle.** Claude ne reçoit que la structure de la copie, les définitions des indicateurs et les résultats agrégés.
- **Journal.** Chaque question, requête et réponse est enregistrée.
- Des questions suggérées sont affichées à l'ouverture.

| Choix | Écarté | Raison |
|---|---|---|
| Analyse libre sur une copie sans noms | Catalogue fermé d'indicateurs (version 1.0 de ce document) | Jugé trop limité par le fondateur pour une aide à la décision de haut niveau (D-062) |
| Analyse libre sur une copie sans noms | Accès aux profils nominatifs | Contournerait la visibilité choisie par les talents (D-016, D-034) |

### 9.5 Montée en charge analytique

PostgreSQL suffit aux volumes de lancement. Si les analyses s'alourdissent, on ajoutera une copie en lecture dédiée aux calculs, puis, si nécessaire, un moteur analytique en colonnes (DuckDB ou ClickHouse), alimenté depuis PostgreSQL, sans changer la couche d'indicateurs.

---

## 10. CV et PDF

- **Réemploi du moteur de Fabara CV.** Il calcule une seule mise en page, utilisée à la fois par l'aperçu et par le PDF : c'est ce qui garantit la fidélité (F-CV-04, Q-07). Le PDF est produit dans le navigateur, dans un processus séparé : aucun serveur de rendu à payer ni à maintenir.
- Texte sélectionnable, polices intégrées, liens actifs, comme dans Fabara CV.
- Les modèles de CV sont des données (fichiers de description), pas du code : en ajouter un ne demande pas de refonte.
- Une version transmise est enregistrée en PDF figé dans R2, référencée par la démarche (F-CV-08).
- L'éditeur (rubriques, texte enrichi Tiptap, réorganisation, photo et recadrage) est repris et adapté au modèle de Fabara, où le **profil** est la source et le CV une présentation (section 16).

---

## 11. Fichiers

| Règle | Application |
|---|---|
| Tout est privé | Aucun fichier n'a d'adresse publique permanente |
| Accès par lien temporaire | Lien de courte durée délivré après `autoriser()` ; un lien expiré ne sert plus |
| Portfolio publié | Les médias sont servis par une route qui vérifie l'état de publication ; une dépublication les rend inaccessibles (F-PFL-05) |
| Types acceptés | PDF, Word, PNG, JPEG, WebP ; taille maximale fixée dans les spécifications |
| Images | Redimensionnées et compressées à l'envoi (sharp) pour les téléphones |
| Pièces de vérification | Rangées à part, jamais accessibles aux recruteurs (F-VIS-06) |

---

## 12. Tâches de fond, notifications et messages

### 12.1 Tâches Inngest

| Tâche | Déclencheur | Particularité |
|---|---|---|
| Import de CV | Dépôt d'un fichier | Étapes reprises après échec ; résultat proposé au talent |
| Import LinkedIn | Lien collé par le talent | Appel du connecteur Apify, en mode détails du profil sans recherche d'e-mail, puis correspondance ; en cas d'échec, l'import de CV et la saisie sont proposés |
| Calcul du sens | Création ou modification d'un profil, d'une offre | Regroupé par lots pour réduire le coût |
| E-mails | Événements (sollicitation, message, candidature…) | Regroupement pour éviter les rafales |
| Indicateurs institutionnels | Planification et activation de partenariat | Masquage appliqué au calcul |
| Invitations à actualiser | Planification, à l'approche d'une date prévue | Fréquence fixée dans les spécifications (QO-09) |
| Effets d'une expiration ou d'un retrait | Date d'effet | Fermeture des accès et des résultats calculés |
| Données de démonstration | Commande d'administration | Injection avant le concours, réinitialisation, suppression ensuite avec les indicateurs calculés (D-048) |

Chaque tâche est **idempotente** : rejouée, elle ne produit pas deux e-mails ni deux calculs.

### 12.2 Notifications et messages

- Notifications dans l'application, stockées dans la base, et par e-mail avec Resend (F-NOT-01).
- Préférences d'e-mail par catégorie ; messages de sécurité toujours envoyés (F-NOT-05).
- Les messages d'une démarche ouverte se rafraîchissent automatiquement toutes les quelques secondes ; le temps réel permanent est reporté (D-043).
- Domaine d'envoi `fabara.tech` authentifié (SPF, DKIM, DMARC).

---

## 13. Qualité de service

### 13.1 Cibles

Valeurs **(proposées)**, à confirmer à la relecture.

| Mesure | Cible |
|---|---|
| Affichage du contenu principal d'une page publique, téléphone moyen en 4G | Moins de 2,5 s |
| Réponse à une interaction | Moins de 200 ms |
| Lecture courante par l'API (95 % des requêtes) | Moins de 500 ms |
| Recherche de profils ou d'offres | Moins de 1 s |
| Génération d'un PDF de CV | Moins de 3 s |
| Import d'un CV, extraction comprise | Moins de 30 s, avec progression visible |
| Disponibilité mensuelle | 99,5 % |

### 13.2 Téléphone et connexion modeste

- Pages publiques rendues côté serveur, JavaScript chargé à la demande, images adaptées à l'écran.
- Brouillons (profil, CV, message, offre) sauvegardés localement pendant la saisie : une coupure ne fait rien perdre (Q-02). Fabara CV le fait déjà pour ses documents.
- Recette de chaque écran à 390 px de large (Q-01).

### 13.3 Accessibilité

Composants accessibles (Base UI), contrastes conformes au niveau AA des règles d'accessibilité du web (WCAG), navigation au clavier, libellés explicites.

---

## 14. Environnements et domaines

| Environnement | Adresse | Base | Usage |
|---|---|---|---|
| Local | localhost | Copie Neon de développement | Développement |
| Prévisualisation | Adresse Vercel par branche | Copie Neon par branche | Relecture d'une modification |
| Production | fabara.tech, www.fabara.tech | Base de production | Jeu de démonstration pour le concours, comptes réels ensuite (D-048, D-137) |

- Pas d'instance de démonstration ni de second compte chez les fournisseurs (D-048). Au moment du concours, aucun acteur réel n'est inscrit : le jeu de démonstration (organisations réelles des écrans, dites démo, et personnes inventées, D-137) est injecté dans la base de production, puis supprimé après le concours avec les indicateurs calculés à partir de lui (section 12.1).
- L'API est servie sous le même domaine (`fabara.tech/api/v1`), ce qui simplifie la connexion par cookies sur le web.
- Les secrets sont gérés dans Vercel, jamais dans le code.

---

## 15. Mobile, préparé sans code

Aucun code mobile en phase 1 (D-039). Le TRD fixe ce qui le rendra simple :

- Expo et Expo Router ; le client `packages/client`, les contrats et les jetons de design `packages/ui` sont réutilisés tels quels.
- Connexion par Better Auth, qui gère Expo (jetons stockés de façon sécurisée sur le téléphone).
- Notifications push par le service d'Expo ; brouillons hors ligne.
- Espaces prioritaires sur mobile : talent d'abord, puis recruteur. L'espace institution reste sur le web.
- Publication par les services de compilation d'Expo ; comptes développeur Apple et Google à ouvrir le moment venu.
- Les interfaces mobiles sont dessinées dans l'UX/UI design.

---

## 16. Réemploi de Fabara CV

Le dépôt `cv fr` reste en lecture seule ; les éléments retenus sont **copiés** dans le nouveau dépôt, puis adaptés.

| Élément | Réemploi | Adaptation nécessaire |
|---|---|---|
| Moteur de mise en page et PDF, modèles | Oui | Brancher sur les données du profil Fabara |
| Éditeur de CV (rubriques, texte enrichi, réorganisation, photo) | Oui | Le profil devient la source ; le CV sélectionne et reformule (PRD F-CV-01, F-CV-06, F-CV-07) |
| Import (lecture des documents, scans, masquage, structuration) | Oui | Les résultats alimentent le profil après confirmation |
| Aide à la rédaction et accès IA | Oui | Passage dans `packages/ia`, limites d'usage |
| Configuration Better Auth, Resend, Sentry, PostHog, S3 | Oui | Organisations et contexte d'action ajoutés |
| Schéma de données | Non, en l'état | Fabara CV est centré sur le document ; Fabara est centré sur le profil (`05_Produit/03`) |

Le plan d'implémentation commence par un **inventaire vérifié** : chaque élément repris est relancé avec ses tests avant d'être considéré comme acquis.

---

## 17. Sécurité

- Mots de passe et sessions gérés par Better Auth ; cookies sécurisés et non lisibles par les scripts.
- Double vérification pour l'administration Fabara, les responsables d'organisation (D-044) et les analystes institutionnels (D-056).
- En-têtes de sécurité, politique de contenu stricte, protection contre la falsification de requêtes.
- Toutes les entrées validées par les schémas Zod côté serveur.
- Chiffrement des données au repos et en transit par les fournisseurs ; sauvegardes et retour dans le temps de Neon.
- Journal des actions sensibles non modifiable (F-ADM-09).
- Accès d'assistance de l'administration tracés et limités (PRD section 3.3).
- Dépendances mises à jour et surveillées.

---

## 18. Qualité logicielle

| Pratique | Outil |
|---|---|
| Types stricts | TypeScript, vérification à chaque modification |
| Style et erreurs courantes | ESLint |
| Tests du cœur métier et de la matrice des droits | Vitest |
| Parcours de bout en bout, à 390 px et sur ordinateur | Playwright |
| Intégration continue | GitHub Actions : types, linter, tests à chaque poussée |
| Vérification | Conformément au cycle du fondateur : tout le lot écrit, puis vérification d'un seul bloc ; pas de compilation de production sans sa demande |

---

## 19. Coûts

L'étude financière, reportée par le fondateur, chiffrera chaque poste. Ordre d'idée au lancement :

| Poste | Au lancement |
|---|---|
| Domaine fabara.tech | Environ 9 $ la première année, environ 30 $ au renouvellement (selon le fondateur) |
| Vercel | Formule Pro, nécessaire pour un usage commercial |
| Neon, R2, Inngest, Resend, Sentry, PostHog, Upstash | Formules gratuites suffisantes au lancement |
| IA de rédaction et d'extraction | Couverte d'abord par les crédits Anthropic |
| Import LinkedIn | Facturé au profil par le connecteur Apify : de l'ordre de 0,004 à 0,005 $ au tarif affiché le 8 novembre 2026 |
| Modèle de sens | Très faible : calculé une fois par profil et par offre, puis à chaque modification |
| Mobile, plus tard | Comptes développeur Apple et Google |

---

## 20. Risques techniques

| Risque | Effet | Parade |
|---|---|---|
| Fuite de droits (un recruteur voit un profil masqué) | Perte de confiance | Autorisation unique, requêtes restreintes par contexte, matrice de tests bloquante |
| Réemploi de Fabara CV plus long que prévu | Retard | Inventaire vérifié en premier ; ce qui ne passe pas ses tests est réécrit |
| Coût de l'IA au-delà des crédits | Pression sur la gratuité | Modèles par tâche, cache, limites anti-abus, suivi du coût par fonctionnalité |
| Qualité de la recherche par sens en français | Rapprochements faibles | Essai comparatif des modèles sur des profils fictifs avant de choisir |
| Échéance du concours | Fonctions incomplètes | Plan d'implémentation par dépendances, chemin de démonstration servi en premier |
| Dépendance à un fournisseur | Hausse de prix | Couches d'accès séparées (IA, fichiers S3, PostgreSQL standard) |
| Récupération LinkedIn bloquée ou modifiée par LinkedIn | Import LinkedIn indisponible | Repli sur l'import de CV et la saisie ; connecteur remplaçable par un autre de même usage |
| Question à l'assistant qui cherche à retrouver une personne par recoupements | Atteinte à la confiance des talents | Copie sans noms, masquage de chaque résultat, refus des groupes trop petits, journal des questions |

---

## 21. Questions techniques ouvertes

| ID | Question | Moment |
|---|---|---|
| QT-01 | Modèle de représentation par sens : Voyage ou OpenAI | Essai comparatif, début de l'implémentation |
| QT-02 | Tranchée : seuil de masquage de 5 profils (D-063) | — |
| QT-03 | Taille maximale des fichiers et durée de validité des liens temporaires | Spécifications du lot fichiers |
| QT-04 | Bibliothèque de graphiques des tableaux de bord | UX/UI design |
| QT-05 | Tranchée : contraintes, unicités partielles et déclencheurs sur les tables métier ; sécurité par ligne sur la copie d'analyse seulement (schéma du backend, 2.1 et 13.4 ; D-216) | — |
| QT-06 | Tranchée : ESCO retenu ; une compétence porte son origine et, si elle vient d'ESCO, son identifiant (schéma du backend, 13.4 ; D-216) | — |
| QT-07 | Connecteur Apify pour LinkedIn : `harvestapi/linkedin-profile-scraper` ou `apimaestro/linkedin-profile-detail`, deux connecteurs sans connexion à un compte | Essai sur le profil du fondateur, début de l'implémentation |

---

## Historique

| Version | Date | Changements |
|---|---|---|
| 0.1 | 8 novembre 2026 | Première rédaction à partir des blocs validés D-042 à D-046 |
| 1.0 | 8 novembre 2026 | Validation du fondateur (D-047), y compris les choix marqués « proposé » |
| 1.1 | 8 novembre 2026 | Démonstration sur fabara.tech sans instance séparée ni cloisonnement (D-048) : sections 1, 2, 12.1 et 14 |
| 1.2 | 8 novembre 2026 | Comparaison besoins–vivier et assistant institutionnel dès le concours (D-049) ; grands secteurs du pays dans le référentiel et les indicateurs (D-050) : sections 1, 7.2, 8.4, 9.1 et 9.4 |
| 1.3 | 8 novembre 2026 | Import LinkedIn par le lien, avec un connecteur Apify (D-055) : sections 4, 7.2, 12.1, 19, 20 et 21 ; double vérification étendue aux analystes institutionnels (D-056) : section 17 |
| 1.4 | 8 novembre 2026 | Assistant institutionnel d'analyse libre sur une copie sans noms (D-062) : sections 1, 7.2, 7.4, 9.1, 9.4 et 20 ; seuil de masquage de 5 profils (D-063) : section 9.2 et QT-02 |
| 1.5 | 15 novembre 2026 | Écarts relevés par le schéma du backend et par l'inventaire de Fabara CV reportés (D-220) : le jeu de démonstration sur les organisations réelles, dites démo (D-137) : sections 1 et 14 ; la tolérance aux fautes par le lexique et la distance d'édition (D-215) : section 8.1 ; la lecture d'un scan par la lecture optique reprise de Fabara CV : section 7.2 |
| 1.6 | 15 novembre 2026 | QT-05 et QT-06 tranchées par le schéma du backend (13.4, D-216), reportées sur l'accord du fondateur (D-225) |
