# App Flow — Fabara

Cartographie des étapes de l'application (D-035). Dossier évolutif : un fichier par parcours, rédigé puis validé par le fondateur un par un (choix du 8 novembre 2026). Chaque nouvelle décision s'y reporte, avec sa date.

| | |
|---|---|
| Entrées | [PRD 1.10](../01_PRD.md), [TRD 1.4](../02_TRD.md), [registre](../../00_Pilotage/DECISIONS.md) jusqu'à D-225 |
| Documents suivants | UX/UI design, schéma du backend, plan d'implémentation |

Un écran nommé ici dit **ce qu'il permet**, pas à quoi il ressemble : l'apparence relève de l'UX/UI design.

---

## Lire ce dossier

### Statut d'une étape

| Statut | Sens |
|---|---|
| **Décidée** | Découle d'une décision du registre ou d'une exigence du PRD validé, citée à côté |
| **Proposée** | Ajoutée par Claude pour combler un manque ; vaut hypothèse de travail jusqu'à validation du fondateur |
| **Ouverte** | Question sans réponse, renvoyée à une question du PRD (`QO-xx`) ou posée dans le parcours |

Une étape peut être décidée dans son principe et proposée dans son détail ; la colonne le dit.

### Contenu d'un parcours

Objectif et acteurs ; schéma ; tableau des étapes (identifiant, écran, ce que fait la personne, ce que fait Fabara, exigences, statut) ; cas particuliers ; notifications ; points ouverts ; historique daté.

Les identifiants d'étape (`INS-01`, `PRO-01`…) ne sont jamais réutilisés. Une étape retirée reste mentionnée dans l'historique.

---

## Parcours

| Fichier | Parcours | Espaces | État |
|---|---|---|---|
| [`01_INSCRIPTION_ET_COMPTE.md`](01_INSCRIPTION_ET_COMPTE.md) | Inscription, connexion, gestion du compte | Public, talent, organisation | Validé (D-056) |
| [`02_PROFIL_CV_PORTFOLIO.md`](02_PROFIL_CV_PORTFOLIO.md) | Profil, import, CV, portfolio, visibilité | Talent | Validé (D-057) |
| [`03_CANDIDATURE.md`](03_CANDIDATURE.md) | Recherche d'offres et candidature | Talent | Validé (D-058) |
| [`04_SOLLICITATION.md`](04_SOLLICITATION.md) | Recherche de talents et sollicitation | Organisation, talent | Validé (D-059) |
| [`05_SUIVI_DES_DEMARCHES.md`](05_SUIVI_DES_DEMARCHES.md) | Échanges, repères, résultats | Talent, organisation | Validé (D-060) |
| [`06_ESPACE_ORGANISATION.md`](06_ESPACE_ORGANISATION.md) | Création, confirmation, page de profil, membres, offres | Organisation | Validé (D-061) |
| [`07_ESPACE_INSTITUTION.md`](07_ESPACE_INSTITUTION.md) | Analyses, comparaison besoins–vivier, assistant d'analyse libre | Organisation (fonctions institution) | Validé (D-063) |
| [`08_ADMINISTRATION.md`](08_ADMINISTRATION.md) | Confirmations, partenariats, signalements, référentiel | Administration | Validé (D-064) |
| [`09_PAGES_PUBLIQUES.md`](09_PAGES_PUBLIQUES.md) | Accueil, offres, organisations, portfolios, pages légales | Public | Validé (D-065) |
| [`10_DEMONSTRATION.md`](10_DEMONSTRATION.md) | Jeu de démonstration et déroulé du concours | Tous | Validé (D-066) |

---

## Organisation de l'application

### Espaces

Une personne a un seul compte et agit dans un espace choisi explicitement (D-030). Les espaces sont ceux du PRD (section 5.2) :

| Espace | Qui y entre | Statut |
|---|---|---|
| Pages publiques | Tout visiteur, sans compte | Décidée (F-PUB-01 à 04) |
| Talent | Titulaire d'un profil talent | Décidée (D-016, D-030) |
| Organisation | Membre actif d'une organisation ; les fonctions institution y apparaissent pour les membres analystes d'un partenaire dont le service est activé | Décidée (PRD 5.2, D-020, D-024) |
| Administration | Équipe Fabara | Décidée (A-02) |

### Sélecteur d'espace

| Règle | Statut |
|---|---|
| L'espace actif est affiché en permanence : « Mon profil » ou le nom de l'organisation | Décidée (F-CPT-03) |
| Le sélecteur liste chaque organisation où l'appartenance est active, et l'administration si la personne en fait partie ; un compte de talent n'a qu'un espace, son profil | Décidée (D-030, D-126) |
| Changer d'espace recharge le contexte ; les données de l'espace précédent ne sont plus affichées ni accessibles par lien direct | Décidée (F-CPT-03) |
| Le sélecteur n'apparaît qu'à partir de deux espaces ; avec un seul, seul le nom de l'espace est affiché | Décidée (D-056) |
| À la connexion, Fabara rouvre le dernier espace utilisé | Décidée (D-056) |
| Le sélecteur propose aussi de créer une organisation | Décidée (D-056, D-126) |

### Plan des écrans

Statut de cette section : **base de travail validée (D-056)**. Les fonctions viennent du PRD ; chaque parcours précise et complète ce regroupement.

**Pages publiques** — accueil ; liste et fiche des offres publiées ; page de profil des organisations ; portfolio publié ; connexion ; inscription ; « Devenir partenaire » pour les institutions, sans inscription (D-052) ; conditions d'utilisation, confidentialité, contribution aux statistiques.

**Talent**

| Écran | Contenu principal | Parcours |
|---|---|---|
| Accueil | Prochaines actions, sollicitations reçues, rappel de disponibilité, progression du profil | 02, 04, 05 |
| Profil | Présentation, formations, bourses déclarées, compétences, expériences et réalisations, langues, situation, préférences et disponibilité | 02 |
| Visibilité | Aperçu de ce que voit un recruteur, activation, rubriques visibles, organisations bloquées | 02 |
| CV | Liste des CV, import, éditeur avec aperçu, versions exportées et transmises | 02 |
| Portfolio | Brouillon, aperçu, publication | 02 |
| Opportunités | Recherche, filtres, suggestions expliquées, fiche d'offre, candidature | 03 |
| Démarches | Liste des démarches, fil d'une démarche | 04, 05 |
| Notifications, paramètres | Centre de notifications ; compte, sécurité, préférences d'e-mail | 01 |

**Organisation**

| Écran | Contenu principal | Rôle requis | Parcours |
|---|---|---|---|
| Accueil | Activité de l'organisation, état de la confirmation | Tout membre | 06 |
| Page de profil | Nom, secteur d'activité, description, missions, valeurs, siège et implantations, au minimum ; contenu complet après étude de pages comparables (D-053) | Responsable | 06 |
| Opportunités | Offres et besoins : brouillon, ouverte, clôturée ; éditeur avec aide à la rédaction | Recruteur | 06 |
| Talents | Recherche, fiche profil, sélections | Recruteur | 04 |
| Démarches | Candidatures reçues, sollicitations envoyées, fil, notes internes | Recruteur | 04, 05 |
| Analyses | Vue d'ensemble, compétences et parcours, disponibilités à venir, comparaison besoins–vivier, qualité des données, suites professionnelles, assistant ; lecture par secteur partout | Analyste, service activé | 07 |
| Membres et droits | Membres, invitations, rôles, synthèse des droits effectifs | Responsable | 06 |
| Confirmation et services | État de la confirmation, justificatif, services actifs | Responsable | 06 |

**Administration** — tableau de bord des files en attente ; confirmation des organisations ; partenariats et habilitations ; signalements ; référentiel de compétences et secteurs ; journal des actions sensibles ; données de démonstration (parcours 08 et 10).

### Règles transverses

| Règle | Statut |
|---|---|
| Un droit se vérifie à chaque écran et à chaque action, y compris par lien direct | Décidée (RM-09) |
| Une page inaccessible affiche « Cette page n'est pas disponible », sans confirmer qu'une ressource existe : un profil masqué ne se devine pas par son adresse | Décidée (D-056) |
| Les brouillons en cours de saisie sont sauvegardés sur l'appareil ; une coupure ne fait rien perdre | Décidée (Q-02) |
| Chaque écran se conçoit et se relit d'abord à 390 px de large | Décidée (Q-01) |
| Notifications dans l'application et par e-mail ; chaque parcours liste les siennes | Décidée (F-NOT-01) |
| Un e-mail part d'une seule adresse, `notifications@fabara.tech` ; son objet dit qui écrit et pourquoi ; un geste attendu s'ouvre dans Fabara ; son pied dit pourquoi la personne le reçoit, sa catégorie et où la régler | Décidée (D-143) |

---

## Historique

| Date | Changement |
|---|---|
| 8 novembre 2026 | Création du dossier : index, organisation de l'application, plan des écrans proposé, parcours 01 |
| 8 novembre 2026 | Page de profil des organisations (D-053) et entrée « Devenir partenaire » des institutions (D-052) ajoutées au plan des écrans |
| 8 novembre 2026 | Index et parcours 01 validés (D-056) ; parcours 02 rédigé |
| 8 novembre 2026 | Parcours 02 validé (D-057) ; parcours 03 rédigé |
| 8 novembre 2026 | Parcours 03 validé (D-058) ; parcours 04 rédigé |
| 8 novembre 2026 | Parcours 04 validé (D-059) ; parcours 05 rédigé |
| 8 novembre 2026 | Parcours 05 validé (D-060) ; étude des pages d'entreprise ; parcours 06 rédigé |
| 8 novembre 2026 | Parcours 06 validé (D-061) ; parcours 07 rédigé |
| 8 novembre 2026 | Assistant d'analyse libre (D-062) ; parcours 07 validé (D-063) ; parcours 08 rédigé |
| 8 novembre 2026 | Parcours 08 validé (D-064) ; parcours 09 rédigé |
| 8 novembre 2026 | Parcours 09 validé (D-065) ; parcours 10 rédigé : les dix parcours existent ; 235 renvois entre étapes vérifiés |
| 8 novembre 2026 | Parcours 10 validé (D-066) : première version complète de l'App Flow |
| 13 novembre 2026 | Décisions de la passe web reportées : un compte par rôle, le sélecteur ne liste plus le profil talent et ne propose plus de le créer (D-126, parcours 01, 04 et 06) ; la contribution aux statistiques hors de l'inscription (D-129, parcours 01 et 09) ; le jeu de démonstration sur organisations réelles, dites démo (D-137, parcours 07 à 10) ; la règle des e-mails (D-143) ; entrées mises à jour |
| 15 novembre 2026 | Décisions du schéma du backend reportées (D-220) : conservation et suppression (D-209, parcours 01 et 05) ; une démarche ne se clôt jamais seule (D-210, parcours 05) ; service de recrutement expiré (D-213, parcours 05, 06 et 08) ; levée d'une suspension (D-212, parcours 08) ; nouvelle candidature et liste des secteurs, déjà tranchées (D-060, D-101, parcours 03 et 06) |
| 15 novembre 2026 | Points ouverts des parcours 04 et 08 mis à jour : nouvelle sollicitation (D-059, D-060), rôles internes (D-212), sur l'accord du fondateur (D-225) |
