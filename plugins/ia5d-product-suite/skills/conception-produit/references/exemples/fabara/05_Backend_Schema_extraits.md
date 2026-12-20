> Extraits du schéma du backend de Fabara (version 1.0, 7 095 lignes). Gardés : l'en-tête, les chapitres 1 à 3, le début du chapitre 4 (listes fermées et première fiche de table), les chapitres 5, 7, 12 et 13, l'historique. Omis : les 106 autres fiches, les chapitres 6, 8 à 11 et les annexes A (schéma Prisma) et B (SQL).

# Schéma du backend de Fabara

**Données, états, droits et conservation**

| | |
|---|---|
| Version | 1.0, validée par le fondateur (D-216) |
| Date | 15 novembre 2026 |
| Produit | Fabara, fabara.tech |
| Entrées | [PRD, version 1.10](01_PRD.md), [TRD, version 1.4](02_TRD.md), [App Flow](03_App_Flow/00_INDEX.md) (index et dix parcours), [UX/UI, version 1.26](04_UX_UI_Design.md) et les treize planches web validées, les notes `07_Developpement/01` à `10`, le [registre des décisions](../00_Pilotage/DECISIONS.md) jusqu'à D-216 |
| Document suivant | Plan d'implémentation (D-035) |

Ce document dit **ce que Fabara enregistre, dans quel état, et qui a le droit de le lire ou de l'écrire**. Il compte 107 tables, 80 listes fermées et 925 champs. Chaque table existe parce qu'une exigence du PRD, une étape de l'App Flow ou une décision du registre la demande, et sa fiche le dit. Il ne choisit ni écran ni ordre de réalisation : le premier relève de l'UX/UI, le second du plan d'implémentation. Aucune ligne de l'application n'est écrite (D-029) ; le schéma Prisma et le SQL des annexes sont la référence que le développement reprendra.

Le point de départ est le travail de Codex dans `07_Developpement/` : la séparation de l'identité, du profil et des appartenances (note 05), la démarche commune aux deux voies (note 06), les habilitations par partenariat (notes 07 à 09), le profil source de ses présentations (note 10). Ce document en garde les principes validés au registre (D-030 à D-034, D-126) et arrête ce qu'ils laissaient proposé : les cardinalités, les états et les champs.

### Lire ce document

| Pour savoir | Aller au |
|---|---|
| Ce que le schéma garantit, règle par règle | chapitre 1 |
| Comment les tables sont écrites | chapitre 2 |
| Quels domaines existent et comment ils se tiennent | chapitre 3 |
| Le détail d'une table : champs, types, contraintes, source | chapitre 4 |
| Par quels états passe une organisation, une offre, une démarche, un partenariat | chapitre 5 |
| Comment la recherche trouve sans jamais montrer ce qu'elle ne doit pas | chapitre 6 |
| Qui lit et écrit quoi, et ce que la requête filtre | chapitre 7 |
| Où sont les fichiers, le journal, les tâches de fond | chapitres 8 et 9 |
| Comment les analyses institutionnelles sont calculées et protégées | chapitre 10 |
| Comment le jeu de démonstration entre et sort | chapitre 11 |
| Ce qui se garde, combien de temps, et ce que devient une suppression | chapitre 12 |
| Ce qui a été décidé pour ce schéma, et ce qui revient au fondateur | chapitre 13 |

### Statut des éléments

| Marque | Signification |
|---|---|
| `D-xxx` | Décision inscrite au registre |
| `F-…`, `RM-…`, `Q-…` | Exigence, règle métier ou exigence de qualité du PRD |
| `INS-…`, `PRO-…`, `CAN-…`, `SOL-…`, `DEM-…`, `ORG-…`, `INST-…`, `ADM-…`, `PUB-…`, `DMO-…` | Étape de l'App Flow |
| `M-xx` | Choix de méthode pris à la rédaction, listé au chapitre 13 |
| `E-xx` | Écart relevé dans un document validé, listé au chapitre 13 |

---

## 1. Ce que le schéma garantit

Le PRD et le TRD posent des règles qui commandent la forme des tables. Les voici, avec ce qui les tient. « Filet » désigne ce que la base refuse elle-même, sous l'autorisation du cœur métier (chapitre 7).

| Règle | Ce qui la tient dans le schéma | Filet en base | Chapitre |
|---|---|---|---|
| Un compte porte soit un profil talent, soit des appartenances à des organisations, jamais les deux (D-126, F-CPT-02) | `Compte.nature`, fixée à la création | Trois déclencheurs refusent un profil, une appartenance ou un rôle interne sur un compte de l'autre nature | 4, 5 |
| Un droit se vérifie à chaque accès (RM-09, F-CPT-04) | Aucun droit n'est recopié dans la session ; un rôle, un service ou une appartenance se lit sur ses dates à chaque requête | Une seule ligne en cours par appartenance, par rôle, par service de confirmation | 7 |
| Le talent choisit sa visibilité ; son retrait est immédiat (D-016, F-VIS-04) | `ProfilTalent.visible` est lu dans la requête de recherche elle-même ; aucune suggestion ni aucun score n'est stocké | Un profil visible porte la date de son activation | 6, 7 |
| Ce qui a été transmis est figé (RM-08, F-CV-08, F-OPP-07) | `VersionCv`, `VersionOpportunite` et `PublicationPortfolio` portent leur propre contenu | Trois déclencheurs refusent de réécrire une version figée ou un événement du fil | 5 |
| Être sollicité, candidater, recevoir une proposition et prendre ses fonctions sont quatre faits (RM-06, D-033) | Une table par fait, rattachée à une `Demarche` commune aux deux voies | Une démarche par talent et par opportunité | 4, 5 |
| Aucune organisation ne voit les démarches d'une autre (RM-10) | Toute démarche porte son organisation ; toute requête passe par elle | Un déclencheur refuse une démarche rangée sous une autre organisation que celle de son opportunité | 7 |
| Le silence ne clôt rien ; une démarche ne se clôt jamais seule (RM-07, D-210) | Aucune tâche de fond n'écrit `Demarche.etat` | Une démarche clôturée porte son issue et sa date | 5, 9 |
| Une date prévue ne produit jamais un fait (RM-02) | Dates prévues et dates effectives sont des colonnes distinctes ; aucune colonne ne se calcule de l'autre | Un diplôme daté exige le statut « obtenu » | 4 |
| Inconnu n'est ni zéro, ni non (RM-01) | Toute colonne métier d'un profil est facultative, sans valeur par défaut ; un résultat d'analyse est une valeur, une valeur masquée ou une valeur inconnue | Un résultat masqué ne garde pas son chiffre | 2, 10 |
| Seule une activation crée un droit (RM-12, D-034) | `HabilitationService`, sans aucune colonne de paiement ; brouillon et configuration activée sont deux lignes | Une seule configuration activée par partenariat | 5, 7 |
| Une organisation privée n'accède jamais aux analyses (RM-11, D-020) | Les services d'analyse ne naissent que d'un partenariat | Un déclencheur refuse les analyses et l'assistant à une organisation privée | 7 |
| L'assistant analyse une copie sans noms ; les petits groupes sont masqués (D-062, D-063) | Le schéma `copie_analyse`, à part, sans nom, coordonnée ni texte libre | Un rôle de lecture par partenariat ne voit que les lignes de sa configuration | 10 |
| Le journal des actions sensibles ne se modifie pas (F-ADM-09) | `JournalAudit`, sans clé étrangère | Le rôle de l'application ne peut qu'y ajouter ; un déclencheur refuse le reste | 9 |
| Ce qu'une organisation a reçu s'efface 24 mois après la clôture (D-209) | Chaque contenu personnel d'une démarche est effaçable sans casser la ligne qui se compte | Seul le rôle de maintenance efface un contenu figé | 12 |
| Le jeu de démonstration se supprime d'un geste, avec ses indicateurs (D-048, D-137, RM-13) | Un registre de ce que le script a créé, sans marque sur les tables métier | Aucun | 11 |
| Ajouter un pays, un secteur ou un service se fait sans refonte (Q-09) | Pays, secteurs, domaines, diplômes, établissements et compétences sont des lignes | Aucun | 4 |
| Rien n'est payant pour un talent (D-010, RM-14) | Aucune table d'offre, de quota payant ni de palier pour un talent | Aucun | 4 |

---

## 2. Conventions

### 2.1 Deux niveaux de garantie

Le cœur métier décide : une fonction `autoriser(acteur, action, ressource)` précède toute lecture et toute écriture, et les validations sont celles des contrats partagés (TRD 6.2, TRD 3). La base tient un filet sous lui : 28 contraintes de contrôle, 16 unicités partielles et 13 déclencheurs, qui refusent ce qu'aucun code ne doit jamais écrire. Une règle qui dépend du moment ou du contexte (un champ exigé à la publication et non au brouillon, un rôle qui exige un service actif) reste au cœur ; une règle vraie à tout instant descend en base.

La question QT-05 du TRD se tranche ainsi : le filet des tables métier est fait de contraintes et de déclencheurs, lisibles et éprouvés un par un. La sécurité par ligne de PostgreSQL ne sert qu'à la copie d'analyse (chapitre 10), où un modèle d'IA écrit lui-même ses requêtes. La poser sur les tables métier doublerait la matrice des droits dans un second langage, sans que personne puisse la relire entière (TRD 6.2).

### 2.2 Noms

Les modèles portent des noms français, ceux du domaine (TRD 5.1) : `ProfilTalent`, `Demarche`, `HabilitationService`. Tables et colonnes sont en minuscules séparées par un tiret bas : `profil_talent`, `visible_depuis`. Les cinq tables de l'authentification gardent les noms de champs de Better Auth (`emailVerified`, `userId`), pour suivre ses mises à jour sans friction (D-044, M-01) ; le domaine les appelle `Compte`, `Session`, `IdentifiantConnexion`, `CodeVerification` et `DoubleFacteur`.

### 2.3 Identifiants, temps et codes

| Sujet | Convention | Raison |
|---|---|---|
| Identifiant | UUID version 7, produit à la création de la ligne ; texte pour les cinq tables de Better Auth | Ordonné dans le temps : les index restent compacts et la pagination par curseur (TRD 5.2) suit l'ordre de création |
| Instant | Date et heure avec fuseau, à la milliseconde, toujours un instant unique | Le même entretien se lit à 17 h à Conakry et à 18 h à Settat (M-10) |
| Fuseau | Porté par `Compte` et par `Organisation`, au format IANA | L'heure est rendue dans le fuseau de celui qui lit |
| Date au mois | Une date dont seul le mois compte se range au premier jour du mois ; `precisionDates` dit si seule l'année est connue | Un CV importé donne souvent une année sans mois |
| Pays, langue, devise | Codes ISO (deux lettres pour un pays ou une langue, trois pour une devise), sans table | Listes stables et publiques ; seuls les pays de formation ouverts ont une table (F-INS-05) |
| Montant | Décimal à deux chiffres après la virgule, avec sa devise et sa période | Une rémunération se compare, elle ne s'arrondit pas (ORG-20) |

### 2.4 Vide, liste fermée ou table de référence

Une colonne métier que la personne peut ne pas renseigner est facultative et n'a pas de valeur par défaut : vide veut dire inconnu (RM-01, F-PRO-01). Les seules valeurs par défaut sont celles d'un état de départ (`BROUILLON`, non visible) ou d'un instant de création.

Une liste est fermée, et devient un type de la base, quand elle est une règle du produit : les états, les rôles, les repères d'une démarche. Elle est une table quand l'administration la fait évoluer sans mise en ligne : pays de formation, secteurs, domaines, diplômes, types d'établissement, établissements, compétences (Q-09, D-212).

### 2.5 États, périodes et auteurs

Un état porte la date de son dernier changement et, quand un geste le pose, son auteur. Ce qui a un début et une fin (une appartenance, un rôle, une affectation, un service, une suspension) garde les deux dates ; la ligne « en cours » est celle dont la fin est vide, et une unicité partielle en interdit deux. Une période passée n'est jamais effacée : c'est elle qui permet de dire qui avait quel droit, quand.

Un auteur se note par l'identifiant de son compte, mis à vide si le compte disparaît. Un compte supprimé reste une ligne vidée de son nom (chapitre 12) : les liens d'auteur tiennent donc, sans rien dire de la personne.

### 2.6 Ce qui se supprime avec quoi

| Règle de suppression | Sens | Exemple |
|---|---|---|
| En cascade | La ligne appartient à son parent et part avec lui | Les formations d'un profil, les éléments d'un CV |
| Refusée | La ligne est figée ou comptée : son parent ne part pas tant qu'elle existe | Une version de CV transmise, une démarche et son opportunité |
| Mise à vide | Le lien se défait, la ligne reste | L'auteur d'une note, le profil d'une démarche après la suppression du compte |

### 2.7 JSON

Une colonne JSON ne porte que ce que la base ne filtre ni ne joint jamais : le contenu d'un éditeur (`ElementCv.contenu`), un instantané figé (`VersionCv.instantane`, `PublicationPortfolio.instantane`), des réglages, le détail d'une ligne de journal. Sa forme est fixée par un contrat partagé et validée à l'écriture. Tout ce qui se cherche, se compte ou se filtre est une colonne.

### 2.8 Révisions

Chaque élément du profil qu'un CV peut reprendre (titre et présentation, formation, expérience, compétence, langue, certification) porte un compteur `revision`, que le cœur augmente à chaque modification de son contenu. Un élément de CV note la révision qu'il a vue ; la comparaison des deux dit qu'une source a changé, élément par élément, sans rien modifier d'office (F-CV-07).

### 2.9 Ce que Prisma ne décrit pas

Prisma décrit les tables, les relations et les index simples (annexe A). Le reste est du SQL écrit à la main, en deux temps (annexe B) : les extensions avant les tables, parce que deux tables emploient le type des vecteurs ; puis la recherche, les contraintes de contrôle, les unicités partielles, les déclencheurs, les rôles de base et la copie d'analyse.

---

## 3. Les domaines et leurs relations

### 3.1 Treize domaines

| N° | Domaine | Tables |
|---|---|---|
| 4.1 | Identité et accès | 12 : `Compte`, `Session`, `IdentifiantConnexion`, `CodeVerification`, `DoubleFacteur`, `AppareilConnu`, `ChangementAdresse`, `TexteLegal`, `AcceptationTexteLegal`, `PreferenceEmail`, `AutorisationAssistance`, `MembreAdministration` |
| 4.2 | Référentiels et réglages | 11 : `PaysFormation`, `Secteur`, `DomaineFormation`, `TypeDiplome`, `TypeEtablissement`, `Etablissement`, `Competence`, `LibelleCompetence`, `CompetenceSecteur`, `TermePropose`, `ParametreService` |
| 4.3 | Talent et parcours | 16 : `ProfilTalent`, `Formation`, `DeclarationBourse`, `LienBourseFormation`, `Experience`, `PieceExperience`, `CompetenceProfil`, `IllustrationCompetence`, `LangueProfil`, `Certification`, `IntentionRecherche`, `IntentionSecteur`, `Blocage`, `ImportProfil`, `PropositionImport`, `RappelActualisation` |
| 4.4 | CV et portfolio | 8 : `Cv`, `RubriqueCv`, `ElementCv`, `VersionCv`, `Portfolio`, `ElementPortfolio`, `PublicationPortfolio`, `PiecePublication` |
| 4.5 | Fichiers | 2 : `Fichier`, `PartageDocument` |
| 4.6 | Organisations et membres | 14 : `Organisation`, `Implantation`, `PhotoOrganisation`, `DemandeConfirmation`, `EtapeConfirmation`, `Appartenance`, `RoleAppartenance`, `Invitation`, `DemandeAdhesion`, `SuspensionOrganisation`, `DemandeRemplacementResponsable`, `PieceRemplacement`, `Selection`, `SelectionProfil` |
| 4.7 | Opportunités | 4 : `Opportunite`, `VersionOpportunite`, `CompetenceOpportunite`, `LangueOpportunite` |
| 4.8 | Démarches | 17 : `Demarche`, `AffectationDemarche`, `Sollicitation`, `ReponseSollicitation`, `Candidature`, `PieceCandidature`, `Message`, `NoteInterne`, `ProchaineAction`, `Entretien`, `PresentEntretien`, `Proposition`, `DeclarationResultat`, `PartageCoordonnees`, `EvenementDemarche`, `LectureDemarche`, `Signalement` |
| 4.9 | Partenariats et habilitations | 8 : `DemandePartenariat`, `Partenariat`, `ConfigurationPartenariat`, `ConfigurationPays`, `ConfigurationDomaine`, `ConfigurationSecteur`, `HabilitationService`, `EnsemblePermissions` |
| 4.10 | Analyses institutionnelles | 5 : `DefinitionIndicateur`, `ExecutionCalcul`, `ResultatAgrege`, `QuestionAssistant`, `RequeteAssistant` |
| 4.11 | Recherche | 3 : `IndexProfil`, `IndexOpportunite`, `MotRecherche` |
| 4.12 | Notifications et e-mails | 2 : `Notification`, `EnvoiEmail` |
| 4.13 | Journal, idempotence, IA et démonstration | 5 : `JournalAudit`, `CleIdempotence`, `AppelIa`, `JeuDemonstration`, `ObjetDemonstration` |

Les domaines 1 à 4 sont à la personne. Les domaines 6 et 7 sont à l'organisation. Le domaine 8 est le seul où les deux se rencontrent, et seulement par une démarche. Les domaines 9 et 10 sont à l'administration et aux institutions partenaires. Les domaines 11 à 13 servent tous les autres et ne donnent aucun droit.

### 3.2 La colonne vertébrale

```mermaid
erDiagram
  Compte ||--o| ProfilTalent : "porte, s'il est talent"
  Compte ||--o{ Appartenance : "porte, s'il est représentant"
  Organisation ||--o{ Appartenance : "a pour membres"
  Appartenance ||--o{ RoleAppartenance : "tient"
  ProfilTalent ||--o{ Formation : "déclare"
  ProfilTalent ||--o{ Experience : "déclare"
  ProfilTalent ||--o{ CompetenceProfil : "déclare"
  ProfilTalent ||--o{ IntentionRecherche : "cherche"
  ProfilTalent ||--o{ Cv : "présente"
  Cv ||--o{ VersionCv : "fige"
  ProfilTalent ||--o| Portfolio : "compose"
  Portfolio ||--o{ PublicationPortfolio : "publie"
  Organisation ||--o{ Opportunite : "porte"
  Opportunite ||--|{ VersionOpportunite : "se dit en"
  ProfilTalent |o--o{ Demarche : "vit"
  Opportunite ||--o{ Demarche : "ouvre"
  Organisation ||--o{ Demarche : "tient"
  Demarche ||--o| Sollicitation : "naît de"
  Demarche ||--o{ Candidature : "ou de"
  Demarche ||--o{ Message : "contient"
  Demarche ||--o{ Proposition : "reçoit"
  Organisation ||--o{ HabilitationService : "reçoit"
  Organisation ||--o{ Partenariat : "conclut"
  Partenariat ||--o{ ConfigurationPartenariat : "se règle par"
  ConfigurationPartenariat ||--o{ HabilitationService : "accorde"
  ConfigurationPartenariat ||--o{ ExecutionCalcul : "borne"
  ExecutionCalcul ||--o{ ResultatAgrege : "produit"
```

### 3.3 Cardinalités arrêtées

Les notes 05 et 06 de `07_Developpement/` laissaient ces cardinalités proposées. Elles sont arrêtées ici, chacune sur sa source.

| Relation | Cardinalité | Règle | Source |
|---|---|---|---|
| Compte et profil talent | Un compte de talent a exactement un profil ; un compte de représentant n'en a aucun | Le profil naît avec le compte, à l'inscription | D-126, INS-05 |
| Compte et organisations | Un compte de représentant a zéro, une ou plusieurs appartenances, une seule en cours par organisation | Une personne peut représenter deux organisations sur le même compte | D-030, D-126 |
| Appartenance et rôles | Zéro à trois rôles en cours, cumulables | Le créateur d'une organisation en devient responsable ; l'organisation garde toujours un responsable en cours | D-024, F-ORG-09 |
| Compte et équipe Fabara | Zéro ou une ligne d'équipe, sur un compte de représentant | Quatre rôles internes cumulables | D-064, D-212 |
| Profil et formations | Plusieurs | La plus récente en tête ; aucune n'est « la » formation | F-PRO-03 |
| Profil et bourses | Une déclaration au moins, plusieurs épisodes possibles | La première naît à l'inscription | F-INS-04, F-INS-06 |
| Bourse et formation | Plusieurs à plusieurs, facultatif | Toujours dans le même profil | D-032 |
| Profil et compétences | Plusieurs ; chacune est un terme du référentiel ou un terme proposé, jamais les deux | Une même compétence ne se déclare qu'une fois | F-PRO-04, D-188 |
| Compétence et illustration | Plusieurs à plusieurs, facultatif | La compétence et l'expérience sont du même profil | F-PRO-05 |
| Profil et intentions | Une par type d'opportunité recherché, plusieurs possibles | Chacune porte sa disponibilité et sa confirmation | F-PRO-08, F-PRO-09 |
| Profil et CV | Plusieurs CV ; chaque CV a plusieurs versions figées | Une version survit au CV et au profil | F-CV-01, F-CV-08 |
| Profil et portfolio | Zéro ou un portfolio ; une seule publication en ligne à la fois | Les publications passées restent, remplacées ou retirées | F-PFL-07, F-PFL-04 |
| Organisation et opportunités | Plusieurs ; chaque opportunité a une version au moins | Une opportunité ne change jamais d'organisation | D-025, F-OPP-07 |
| Talent, opportunité et démarche | Une démarche au plus par talent et par opportunité ; deux postes du même employeur font deux démarches | Deux recruteurs qui visent le même talent pour le même poste partagent la démarche | F-DEM-02 |
| Démarche et sollicitation | Zéro ou une | Une démarche née d'une candidature n'en a pas | D-022 |
| Démarche et candidatures | Zéro, une ou plusieurs, numérotées | Une nouvelle après un retrait, jamais après une candidature non retenue | F-DEM-15, D-060 |
| Démarche et membre qui la suit | Zéro ou une affectation en cours, et leur histoire | Sans affectation, la démarche attend d'être confiée | F-DEM-13, D-211 |
| Démarche et propositions | Zéro, une ou plusieurs | Une proposition déclinée n'empêche pas la suivante | D-210 |
| Démarche et prise de fonction | Une déclaration en vigueur par partie, et leurs corrections | L'état se lit des deux déclarations | F-DEM-11 |
| Organisation et partenariats | Zéro, un ou plusieurs dans le temps | Un renouvellement ajoute une version de configuration, pas un partenariat | D-054, F-ADM-05 |
| Partenariat et configurations | Plusieurs versions ; une seule activée, un seul brouillon | L'activation remplace la précédente d'un seul tenant | F-ADM-03 |
| Organisation et services | Un service de recrutement né de la confirmation, sans terme ; les autres par configuration | Un service se lit actif sur ses dates | D-213, RM-12 |
| Configuration et calculs | Un calcul planifié par nuit, plus ceux de l'activation et des coupes demandées | Chaque résultat appartient à un calcul daté | TRD 9.2 |

---

## 4. Les tables

Chaque fiche donne le nom de la table en base, son rôle, sa source, ses règles, puis ses champs. Dans la colonne Contrainte, « référence `X`, suppression en cascade » dit vers quelle table pointe le champ et ce que devient la ligne quand la cible disparaît (2.6). Les contraintes de contrôle et les unicités partielles citées dans les règles sont écrites à l'annexe B ; les index simples et les unicités suivent le tableau de chaque fiche.

### 4.1 Identité et accès

Qui se connecte, avec quoi, et ce que la personne a accepté. Les cinq premières tables sont celles de Better Auth (D-044) : elles gardent ses noms de champs, pour suivre ses mises à jour sans friction.

| Liste fermée | Valeurs |
|---|---|
| `NatureCompte` | TALENT, REPRESENTANT |
| `EtatCompte` | ACTIF, SUPPRIME |
| `EspaceType` | TALENT, ORGANISATION, ADMINISTRATION |
| `MethodeSecondFacteur` | APPLICATION, EMAIL |
| `TypeTexteLegal` | CONDITIONS_UTILISATION, POLITIQUE_CONFIDENTIALITE, CONTRIBUTION_STATISTIQUES, MENTIONS_LEGALES |
| `CategorieEmail` | SOLLICITATIONS_REPONSES, MESSAGES_DEMARCHES, AVANCEE_DEMARCHES, OFFRES_CLOTUREES, ACTUALISATION_PROFIL, CANDIDATURES_REPONSES, MEMBRES_ESPACE, CONFIRMATION_SERVICES, DEMANDES_A_TRAITER |
| `RoleInterne` | GENERALE, CONFIRMATION, PARTENARIATS, MODERATION |

#### Compte

Table `compte`. Une personne qui se connecte. Le compte porte soit un profil talent, soit des appartenances à des organisations, jamais les deux.

Source : D-030, D-126, D-168, F-CPT-01 à F-CPT-06, INS-05, INS-11, INS-15, INS-19.

- Un profil talent n'existe que sur un compte de nature TALENT ; une appartenance, une invitation acceptée ou un rôle interne, que sur un compte de nature REPRESENTANT (contrôle du cœur, déclencheur en filet).
- À la suppression (D-209), la ligne reste, vidée : adresse remplacée par une valeur neutre unique, prénom et nom effacés, état SUPPRIME. Elle garde seulement l'intégrité des liens d'auteur.
- Un compte dont l'adresse n'est pas vérifiée 30 jours après sa création est supprimé pour de bon (D-209).

| Champ | Type | Contrainte | Sens |
|---|---|---|---|
| `id` | texte | clé primaire, obligatoire | Identifiant produit par Better Auth |
| `name` | texte | obligatoire | Nom complet, prénom et nom réunis (champ de Better Auth) |
| `email` | texte | obligatoire, unique | Adresse de connexion |
| `emailVerified` | oui ou non | obligatoire, défaut : false | Adresse vérifiée par code, ou par Google |
| `image` | texte | facultatif | Champ de Better Auth, non employé : un talent n'a de photo que sur un CV ou un portfolio |
| `createdAt` | instant | obligatoire, défaut : l'instant présent | Création du compte |
| `updatedAt` | instant | obligatoire, mis à jour à chaque écriture | Dernière modification technique |
| `twoFactorEnabled` | oui ou non | facultatif, défaut : false | Double vérification en place (module de Better Auth) |
| `prenom` | texte | obligatoire | Prénom |
| `nom` | texte | obligatoire | Nom |
| `nature` | liste `NatureCompte` | obligatoire | Talent ou représentant (D-126) |
| `etat` | liste `EtatCompte` | obligatoire, défaut : ACTIF | Actif ou supprimé |
| `fuseau` | texte | obligatoire, défaut : « Africa/Conakry » | Fuseau horaire du lecteur, au format IANA ; les heures lui sont rendues dans ce fuseau |
| `langueInterface` | texte | obligatoire, défaut : « fr » | Langue de l'interface (Q-08) |
| `secondFacteur` | liste `MethodeSecondFacteur` | facultatif | Second facteur choisi : application ou code par e-mail (D-056) |
| `dernierEspace` | liste `EspaceType` | facultatif | Dernier espace utilisé, rouvert à la connexion (D-056) |
| `dernierEspaceOrganisationId` | uuid | facultatif, référence `Organisation`, suppression mise à vide | Organisation de ce dernier espace |
| `supprimeLe` | instant | facultatif | Date de la suppression du compte |


_[… 106 fiches de tables omises …]_

## 5. Les machines à états

Un état ne change que par les passages listés ici. Chaque passage est une opération du cœur métier : elle vérifie le droit de l'acteur, écrit l'état, sa date et son auteur dans une seule transaction, puis inscrit le fait là où il se relit (fil de la démarche, journal, notification). Un passage absent d'un tableau n'existe pas. « Fabara » désigne une tâche de fond ou l'effet d'une autre opération.

### 5.1 Compte

`Compte.etat` et `Compte.emailVerified`.

| De | Vers | Qui | Geste | Écrit en même temps |
|---|---|---|---|---|
| (création) | `ACTIF`, adresse non vérifiée | Visiteur | Crée son compte (INS-05, INS-11, INS-22) | Nature du compte, acceptation des textes légaux, code de vérification ; pour un talent, son profil et sa première déclaration de bourse |
| adresse non vérifiée | adresse vérifiée | Titulaire | Saisit le code, ou se connecte avec Google (INS-06, INS-12) | Session, appareil connu |
| `ACTIF` | `SUPPRIME` | Titulaire | Supprime son compte (INS-19) | Voir 12.2 et 12.3 |
| `ACTIF`, jamais vérifié depuis 30 jours | (ligne supprimée) | Fabara | Tâche du jour (D-209) | Rien d'autre : le cœur n'ouvre ni candidature, ni organisation, ni invitation à une adresse non vérifiée (F-CPT-01, INS-12) |

Un compte `SUPPRIME` ne redevient jamais `ACTIF` : la personne recrée un compte. Tant qu'une adresse n'est pas vérifiée, le cœur refuse la candidature, la sollicitation et la publication (F-CPT-01).

### 5.2 Visibilité du profil et publication du portfolio

Deux états sans lien entre eux (F-PFL-03).

**Visibilité auprès des recruteurs**, `ProfilTalent.visible`.

| De | Vers | Qui | Geste | Écrit en même temps |
|---|---|---|---|---|
| non visible (départ, F-VIS-01) | visible | Talent | Active sa visibilité après l'aperçu (PRO-34 à PRO-36) | `visibleDepuis`, journal |
| visible | non visible | Talent | Retire sa visibilité (PRO-38), ou supprime son compte | Ses lignes de `SelectionProfil` sont supprimées dans la même transaction, journal |

Le retrait ne touche ni ses candidatures, ni ses démarches, ni son portfolio (D-031, F-VIS-05). Rien d'autre n'est à défaire : la recherche lit `visible` dans sa requête, et aucune suggestion n'est stockée (M-04).

**Publication du portfolio**, `PublicationPortfolio.etat`.

| De | Vers | Qui | Geste | Écrit en même temps |
|---|---|---|---|---|
| (brouillon du portfolio) | `EN_LIGNE` | Talent | Publie (PRO-31) | Instantané du contenu, adresse, pièces servies, journal |
| `EN_LIGNE` | `REMPLACEE` | Talent | Republie après modification (PRO-32) | Une nouvelle ligne `EN_LIGNE` à la même adresse, dans la même transaction |
| `EN_LIGNE` | `RETIREE` | Talent | Dépublie (PRO-33), ou supprime son compte | `retireLe` ; la page et ses fichiers ne répondent plus (F-PFL-05) |

### 5.3 Import d'un CV ou d'un profil LinkedIn

`ImportProfil.etat` et, pour chaque élément lu, `PropositionImport.decision`.

| De | Vers | Qui | Geste |
|---|---|---|---|
| (dépôt ou lien collé) | `EN_COURS` | Talent | Dépose un fichier ou colle le lien de son profil (PRO-01, PRO-02) |
| `EN_COURS` | `A_REVOIR` | Fabara | La lecture aboutit ; les éléments lus sont proposés (PRO-03) |
| `EN_COURS` | `ECHEC` | Fabara | La lecture échoue ; le motif est dit, la saisie reste proposée |
| `A_REVOIR` | `CONFIRME` | Talent | Confirme la revue (PRO-06) : seuls les éléments retenus ou corrigés entrent au profil, avec leur origine |
| `A_REVOIR` | `ABANDONNE` | Talent | Quitte la revue sans rien confirmer : rien n'entre au profil |

Chaque élément part `EN_ATTENTE`. Le talent le passe à `RETENUE`, à `CORRIGEE` (il l'a modifié avant de le retenir), à `ECARTEE` ou à `MISE_DE_COTE`. Un élément incertain reste `EN_ATTENTE` tant qu'il n'est pas corrigé : il n'entre pas au profil (RM-04).

### 5.4 Déclaration de bourse et terme de compétence proposé

`DeclarationBourse.statutVerification` naît `DECLAREE` et y reste en phase 1. `PIECE_FOURNIE` et `VERIFIEE` existent pour la phase 2 (F-INS-08) : aucune opération de la phase 1 ne les écrit, et aucun dépôt d'attestation n'est ouvert (D-212). Les trois états portent sur une déclaration précise, jamais sur le profil entier (RM-03).

`TermePropose.etat` : un terme absent du référentiel naît `EN_ATTENTE` quand un talent le propose (PRO-11). L'administration le passe à `RATTACHE`, comme synonyme d'une compétence existante, ou à `CREE`, comme compétence nouvelle (ADM-15). Dans les deux cas, les compétences déclarées qui pointaient le terme pointent la compétence, le lexique de la recherche est reconstruit et le talent est prévenu. Aucune tâche ne rattache deux termes proches d'elle-même (F-ADM-08).

### 5.5 Organisation et confirmation

`Organisation.etat` suit `DemandeConfirmation.etat` : l'organisation porte l'état qu'on lui lit partout, la demande en garde l'histoire.

| De | Vers | Qui | Geste | Écrit en même temps |
|---|---|---|---|---|
| (création) | `BROUILLON` | Représentant | Crée l'organisation (ORG-02) | Son appartenance et le rôle de responsable |
| `BROUILLON` ou `REFUSEE` | `EN_EXAMEN` | Responsable | Dépose une demande de confirmation (ORG-07, ORG-08) | Une `DemandeConfirmation` `EN_EXAMEN`, son étape de dépôt |
| `EN_EXAMEN` | `COMPLEMENT_DEMANDE` | Administration | Demande un complément précis (ADM-04) | Étape, notification |
| `COMPLEMENT_DEMANDE` | `EN_EXAMEN` | Responsable | Dépose le complément (ORG-10) | Étape, pièce éventuelle |
| `EN_EXAMEN` | `CONFIRMEE` | Administration | Confirme (ADM-04) | `confirmeeLe`, le service de recrutement de l'organisation, sans terme (M-03), journal, e-mail toujours envoyé |
| `EN_EXAMEN` | `REFUSEE` | Administration | Refuse, avec un motif obligatoire (ADM-04) | Motif et ce qui suffirait, journal, e-mail toujours envoyé |
| `CONFIRMEE` | `FERMEE` | Administration | Ferme un doublon, avec l'accord des responsables (D-064) | `fermeeLe`, journal |

Une organisation `BROUILLON`, `EN_EXAMEN`, `COMPLEMENT_DEMANDE` ou `REFUSEE` prépare sa page, ses offres en brouillon et ses invitations ; elle ne publie, ne cherche ni ne sollicite (F-OPP-09). Seule `CONFIRMEE` le peut, et tant qu'aucune suspension n'est en cours. Une institution partenaire dont l'administration crée l'espace (D-052) naît `CONFIRMEE` : l'administration a vérifié elle-même, et ses services viennent de son partenariat (5.9).

**La suspension** n'est pas un état de plus : c'est une ligne de `SuspensionOrganisation` sans date de levée, posée par l'administration avec son motif (ADM-14) et levée par elle (D-212). Tant qu'elle dure, l'organisation garde ses démarches en cours, qu'elle lit, auxquelles elle répond et qu'elle clôt ; elle ne publie, ne cherche ni ne sollicite ; ses offres sortent de la recherche et sa page publique ne répond plus. Rien n'est supprimé (F-ADM-07).

### 5.6 Membres d'une organisation

| Objet | De | Vers | Qui | Geste |
|---|---|---|---|---|
| `Invitation` | (envoi) | `EN_ATTENTE` | Responsable, ou administration pour une institution | Invite une adresse avec des rôles (ORG-12, ADM-08) |
| `Invitation` | `EN_ATTENTE` | `ACCEPTEE` | Représentant invité | Accepte : son appartenance et ses rôles naissent, dans l'enveloppe du moment (F-ORG-06) |
| `Invitation` | `EN_ATTENTE` | `REFUSEE` | Représentant invité | Décline |
| `Invitation` | `EN_ATTENTE` | `EXPIREE` | Fabara | Sept jours sans réponse ; un renvoi repart pour sept jours |
| `Invitation` | `EN_ATTENTE` | `ANNULEE` | Responsable | Annule |
| `DemandeAdhesion` | (demande) | `EN_ATTENTE` | Représentant | Demande à rejoindre une organisation qui existe (ORG-01) |
| `DemandeAdhesion` | `EN_ATTENTE` | `ACCEPTEE` | Responsable | Accepte et attribue les rôles (ORG-14) |
| `DemandeAdhesion` | `EN_ATTENTE` | `REFUSEE` | Responsable | Refuse |
| `DemandeAdhesion` | `EN_ATTENTE` | `RETIREE` | Représentant | Retire sa demande |
| `DemandeRemplacementResponsable` | (enregistrement) | `A_VERIFIER` | Administration | Enregistre une demande reçue hors de l'application (ADM-20) |
| `DemandeRemplacementResponsable` | `A_VERIFIER` | `INVITATION_ENVOYEE` | Administration | Vérifie, puis invite la personne désignée comme responsable |
| `DemandeRemplacementResponsable` | `INVITATION_ENVOYEE` | `ABOUTIE` | Fabara | La personne accepte l'invitation |
| `DemandeRemplacementResponsable` | `A_VERIFIER` | `REFUSEE` | Administration | La vérification n'aboutit pas |

Un compte de talent ne peut accepter aucune invitation (D-126). Une appartenance et un rôle n'ont pas d'état : ils ont un début et une fin. Les clore retire l'accès dès l'action suivante (F-CPT-04) ; l'affectation des démarches du membre se clôt avec son appartenance, et ses démarches attendent d'être confiées (F-DEM-13).

### 5.7 Opportunité et ses versions

`Opportunite.etat` dit l'état du besoin, `Opportunite.publieeLe` sa diffusion (M-02).

| De | Vers | Qui | Geste | Condition vérifiée par le cœur |
|---|---|---|---|---|
| (création) | `BROUILLON` | Recruteur | Crée une offre, un besoin, ou duplique (ORG-18, SOL-09) | Rôle recruteur |
| `BROUILLON` | `OUVERTE`, non publiée | Recruteur | Enregistre un besoin pour solliciter (SOL-09) | Organisation confirmée, service de recrutement actif |
| `BROUILLON` | `OUVERTE`, publiée | Recruteur | Publie (ORG-23) | Les mêmes, et les champs exigés pour publier (F-OPP-02) |
| `OUVERTE`, non publiée | `OUVERTE`, publiée | Recruteur | Publie ensuite un besoin (ORG-26) | Les mêmes |
| `OUVERTE` | `CLOTUREE` | Recruteur, ou Fabara à l'échéance | Clôt (ORG-25, D-061) | Aucune |

Une offre `CLOTUREE` ne se rouvre pas : le recruteur la duplique (M-20). La clôture ne change aucune démarche et ne dit aucun candidat refusé (F-OPP-08). Une offre publiée reste lisible par son adresse, avec la mention « clôturée » (PUB-09).

Le contenu vit dans `VersionOpportunite`. La version d'un brouillon se modifie librement. Elle se fige à la publication ou à la première sollicitation ; modifier ensuite une opportunité ouverte crée la version suivante et laisse la précédente intacte (ORG-24). Chaque sollicitation et chaque candidature pointe la version qu'elle a présentée ou reçue (F-OPP-07).

### 5.8 Démarche

`Demarche.etat`, `Demarche.repere` et `Demarche.issue`. Le repère dit où en est la démarche ; aucune séquence n'est imposée (F-DEM-09).

**Naissance.** Une démarche naît de deux gestes et d'aucun autre (F-DEM-01) : une sollicitation envoyée, au repère `PRISE_DE_CONTACT`, ou une candidature transmise ou déclarée, au repère `CANDIDATURE_TRANSMISE`. Elle naît `OUVERTE`. Consulter un profil, le ranger dans une sélection ou préparer un brouillon n'en crée aucune.

**Repères.**

| De | Vers | Ce qui fait passer | Source |
|---|---|---|---|
| `PRISE_DE_CONTACT` ou `CANDIDATURE_TRANSMISE` | `ECHANGES_EN_COURS` | L'autre partie répond, ou une étape est enregistrée (entretien, document partagé, prochaine action). Un message automatique ne suffit pas | DEM-08 |
| `ECHANGES_EN_COURS`, ou l'un des deux premiers | `PROPOSITION_RECUE` | L'organisation enregistre une proposition | DEM-11 |
| `PROPOSITION_RECUE` | `ECHANGES_EN_COURS` | Le talent décline la proposition : la démarche reste ouverte | D-210 |

Une candidature transmise dans une démarche née d'une sollicitation s'inscrit comme un fait de plus (une ligne de `Candidature`, un événement) ; le repère passe à `ECHANGES_EN_COURS` s'il n'y était pas, puisque le talent a répondu.

**Clôture.** Une démarche passe de `OUVERTE` à `CLOTUREE` par un geste, jamais seule (D-210). L'issue dit qui a clos et pourquoi.

| Issue | Qui clôt | Geste |
|---|---|---|
| `DECLINEE_PAR_LE_TALENT` | Talent | Répond « pas intéressé » à une sollicitation (SOL-18), ou clôt ensuite (DEM-16) |
| `AUTRE_OPPORTUNITE_ACCEPTEE` | Talent | Clôt parce qu'il a accepté ailleurs (DEM-16) |
| `CANDIDATURE_RETIREE` | Talent | Retire sa candidature (DEM-15) |
| `CANDIDATURE_NON_RETENUE` | Organisation | Clôt : il ne pourra plus candidater à cette offre (DEM-14) |
| `AUTRE_CANDIDAT_RETENU` | Organisation | Clôt : le poste est pourvu (DEM-14) |
| `BESOIN_ABANDONNE` | Organisation | Clôt : le poste ne sera pas pourvu (DEM-14) |
| `RECRUTEMENT_ABOUTI` | Organisation | Clôt après la prise de fonction (DEM-14, D-210) |
| `COMPTE_SUPPRIME` | Fabara | Le talent supprime son compte : ses démarches ouvertes sont closes ce jour-là (D-209) |

**Réouverture.** Seule la partie qui a clos rouvre (F-DEM-15) : la démarche redevient `OUVERTE`, son issue se vide, un événement de réouverture garde l'auteur et la date. Une démarche close `COMPTE_SUPPRIME` ne se rouvre pas.

**Ce qui n'est pas un état.** Quand le talent bloque l'organisation, la démarche garde son état ; `echangesTerminesLe` est posé, plus aucun message ne s'écrit, l'historique reste, et chaque partie peut encore clore (D-059). Le blocage n'est jamais notifié.

**Candidature**, `Candidature.etat`.

| De | Vers | Qui | Geste |
|---|---|---|---|
| (transmission ou déclaration) | `TRANSMISE` | Talent | Candidate sur Fabara (CAN-13) ou déclare un dépôt externe (CAN-19, CAN-20) |
| `TRANSMISE` | `RETIREE` | Talent | Retire sa candidature : la démarche est close `CANDIDATURE_RETIREE` |
| `TRANSMISE` | `NON_RETENUE` | Organisation | Clôt la démarche `CANDIDATURE_NON_RETENUE` ou `AUTRE_CANDIDAT_RETENU` (M-15) |

Après `RETIREE`, le talent peut candidater de nouveau tant que l'offre est ouverte : une candidature de rang suivant naît dans la même démarche, qui se rouvre. Après `NON_RETENUE`, le cœur refuse toute nouvelle candidature à cette offre (F-DEM-15). Une clôture `BESOIN_ABANDONNE` laisse la candidature `TRANSMISE` : personne n'a été écarté.

**Entretien**, `Entretien.etat`.

| De | Vers | Qui | Geste |
|---|---|---|---|
| (enregistrement) | `A_CONFIRMER` | Recruteur | Enregistre la date, l'heure, le mode, le lieu ou le lien (DEM-10) |
| `A_CONFIRMER` | `CONFIRME` | Talent | Répond « Je serai là » |
| `A_CONFIRMER` ou `CONFIRME` | `AUTRE_MOMENT_DEMANDE` | Talent | Demande un autre moment, avec un mot |
| `A_CONFIRMER`, `CONFIRME` ou `AUTRE_MOMENT_DEMANDE` | `DEPLACE` | Recruteur | Fixe un autre moment : l'ancien entretien garde sa date et passe `DEPLACE`, un nouvel entretien naît `A_CONFIRMER` (M-16) |
| `A_CONFIRMER`, `CONFIRME` ou `AUTRE_MOMENT_DEMANDE` | `ANNULE` | Recruteur | Annule |
| `CONFIRME` | `TENU` | Fabara | L'heure de l'entretien est passée ; le fil le dit, comme sur l'écran validé du bloc 5 |

Le rappel de la veille part une fois, aux deux parties (D-060) ; `rappelEnvoyeLe` empêche le second.

**Proposition**, `Proposition.reponse`. Elle naît `EN_ATTENTE`. Le talent la passe à `ACCEPTEE` ou à `DECLINEE` ; une question s'écrit dans le fil et ne change rien. `ACCEPTEE` n'est pas une prise de fonction (RM-06). Après `DECLINEE`, l'organisation peut en enregistrer une autre (D-210).

**Prise de fonction**, `Demarche.priseDeFonction`. À la date de démarrage d'une proposition acceptée, chaque partie est invitée à répondre (DEM-13). L'état se lit des deux déclarations en vigueur de `DeclarationResultat`, et le cœur le recalcule à chaque déclaration.

| Déclarations en vigueur | État |
|---|---|
| Aucune, ou seulement « pas encore » | (vide) |
| Un « oui », l'autre partie n'a pas répondu | `DECLAREE` |
| Deux « oui » | `CONFIRMEE` |
| Deux réponses qui se contredisent : « oui » d'un côté, « pas encore » ou « elle n'aura pas lieu » de l'autre | `A_CLARIFIER` |
| Deux « elle n'aura pas lieu » | `SANS_SUITE` |

Chaque partie corrige sa réponse par une nouvelle déclaration ; l'ancienne reste, datée (F-DEM-11). `CONFIRMEE` ne clôt pas la démarche : l'organisation la clôt ensuite `RECRUTEMENT_ABOUTI` (D-210). `A_CLARIFIER` est visible des deux parties et se compte comme tel dans les analyses.

### 5.9 Partenariat, configuration et service

**Partenariat**, `Partenariat.etat`. La fiche naît `EN_PREPARATION` (ADM-06). Elle passe `ACTIF` à la première activation d'une configuration, et `TERMINE` quand l'administration met fin au partenariat, avec son motif (ADM-11). Une référence d'accord ne présume pas sa signature (F-ADM-02).

**Configuration**, `ConfigurationPartenariat.etat`.

| De | Vers | Qui | Geste | Effet sur les droits |
|---|---|---|---|---|
| (création) | `BROUILLON` | Administration | Prépare services, population, catégories de données et période (ADM-07) | Aucun : modifier un brouillon ne change rien (F-ADM-03) |
| `BROUILLON` | `ACTIVEE` | Administration | Active après la relecture des effets (ADM-09, ADM-10) | Ses services prennent effet à leur date ; la configuration précédente passe `REMPLACEE` et ses services se ferment, dans la même transaction, ou rien n'est appliqué |
| `ACTIVEE` | `REMPLACEE` | Fabara | Effet de l'activation de la version suivante | Extension, réduction ou renouvellement (ADM-11) |

**Service.** Un service n'a pas de colonne d'état : son état se lit, à chaque requête, de ses dates, de sa suspension et de sa configuration (M-08).

| État lu | Condition |
|---|---|
| En préparation | Sa date d'effet est à venir ; le partenaire le voit « en préparation », jamais actif (ADM-10, INST-22) |
| Actif | La date du jour est dans sa période, il n'est pas suspendu, et sa configuration, s'il en a une, est `ACTIVEE` |
| Suspendu | `suspendueLe` est posé, avec son motif (suspension ciblée, ADM-11) |
| Expiré | Sa date de fin est passée |

La tâche du jour ne ferme rien : elle constate l'expiration, prévient les responsables, l'inscrit au journal et note `expirationConstateeLe` pour ne pas le refaire. Les analyses expirées ferment leurs vues, résultats calculés compris (INST-23) ; elles ne coupent pas un recrutement encore autorisé (F-ADM-05). Un recrutement expiré laisse à l'organisation ses démarches en cours, sans publier, chercher ni solliciter (D-213).

### 5.10 Signalement

Un signalement arrive sans décision. L'administration le classe `SANS_SUITE`, prononce un `AVERTISSEMENT` à l'organisation, ou décide une `SUSPENSION`, qui crée la ligne de suspension de 5.5 (ADM-13). La décision est datée, motivée et inscrite au journal ; l'auteur du signalement apprend qu'il a été traité, sans détail (D-064).

### 5.11 Tâches et envois

| Objet | États | Passages |
|---|---|---|
| `ExecutionCalcul` | `EN_COURS`, `TERMINE`, `ECHEC` | Un calcul naît `EN_COURS` ; il finit `TERMINE` ou `ECHEC`. Les vues ne lisent qu'un calcul `TERMINE` |
| `QuestionAssistant` | `EN_COURS`, `REPONDUE`, `REFUSEE`, `ECHEC` | Une question naît `EN_COURS` ; l'assistant la rend `REPONDUE`, la dit `REFUSEE` avec son motif (elle vise des personnes ou un groupe trop petit), ou échoue (`ECHEC`) |
| `EnvoiEmail` | `A_ENVOYER`, `ENVOYE`, `ECHEC`, `ANNULE` | Un e-mail naît `A_ENVOYER` ; la tâche d'envoi le passe `ENVOYE`, ou `ECHEC` après ses essais ; il est `ANNULE` si son destinataire a coupé la catégorie avant l'envoi, ou si l'événement n'a plus lieu |
| `JeuDemonstration` | `GENERE`, `REINITIALISE`, `SUPPRIME` | Chapitre 11 |

---

_[… chapitre 6 omis …]_

## 7. Les droits

La matrice des droits (`07_Developpement/08`, PRD 9) dit qui peut quoi. Ce chapitre dit où chaque droit se lit dans les données, et ce que toute requête doit porter pour ne jamais charger ce qu'elle n'a pas le droit de montrer.

### 7.1 Les quatre conditions, lues dans les tables

Une action est permise si les quatre conditions du TRD 6.1 sont vraies au moment de la requête. Aucune n'est mise en cache dans la session (F-CPT-04).

| Condition | Se lit dans | Vraie quand |
|---|---|---|
| 1. Le compte | `Compte`, `Session` | La session est valide ; le compte est `ACTIF` ; son adresse est vérifiée pour candidater, solliciter ou publier (F-CPT-01) ; la double vérification est passée pour un responsable, un analyste ou l'administration (D-044, D-056) |
| 2. L'espace et le rôle | `ProfilTalent`, `Appartenance`, `RoleAppartenance`, `MembreAdministration` | Espace talent : le compte porte ce profil. Espace organisation : une appartenance sans date de fin, et un rôle sans date de fin parmi ceux que l'action exige. Espace administration : une ligne d'équipe non retirée, avec le rôle interne requis |
| 3. Le service et le périmètre | `Organisation`, `SuspensionOrganisation`, `HabilitationService`, `ConfigurationPartenariat` et ses lignes de pays, de domaines et de secteurs | L'organisation est `CONFIRMEE`, sans suspension en cours quand l'action lance quelque chose ; le service est actif (5.9) ; la ressource est dans la population de la configuration |
| 4. La ressource | `ProfilTalent.visible` et `rubriquesVisibles`, `Blocage`, `Demarche.organisationId`, `PartageDocument`, `PartageCoordonnees`, `PublicationPortfolio.etat` | La ressource l'autorise elle-même : visibilité choisie, démarche de cette organisation, document partagé dans cette démarche, pas de blocage |

### 7.2 L'acteur

Chaque requête porte l'espace actif : talent, organisation (et laquelle), ou administration (TRD 5.2). Le cœur résout l'acteur à chaque appel, à partir du compte de la session et des tables de la condition 2 ; il ne se fie à rien que le client affirme. `Compte.dernierEspace` ne sert qu'à rouvrir le bon espace à la connexion (F-CPT-03) : ce n'est pas un droit.

Le rôle de responsable ne donne ni la recherche, ni les démarches, ni les analyses : il gère les membres et répartit les rôles dans l'enveloppe accordée (F-ORG-05). Un responsable recrute ou analyse parce qu'il tient aussi ce rôle.

### 7.3 Ce que chaque requête porte

Les fonctions d'accès aux données exigent un contexte ; elles n'ont pas de variante sans lui (TRD 6.2).

| Famille de données | Filtre obligatoire | Ce qui devient impossible |
|---|---|---|
| Ce qui est à un talent | Le profil de l'acteur | Lire le CV, l'import ou l'intention d'un autre talent |
| Démarches et tout ce qui s'y rattache | L'organisation active, ou le profil de l'acteur | Charger la démarche d'une autre organisation, même en connaissant son identifiant : la page répond « Cette page n'est pas disponible » (RM-10) |
| Profils cherchés par un recruteur | La sous-requête `admis` de 6.4 | Trouver un profil non visible, hors périmètre, ou qui a bloqué l'organisation |
| Résultats d'analyse | La configuration activée de l'institution de l'acteur | Lire un résultat calculé pour un autre partenariat, ou pour une configuration remplacée |
| Fichiers | La nature du fichier, puis le lien qui le rend lisible (chapitre 8) | Ouvrir un fichier par sa seule clé |

### 7.4 Qui lit, qui écrit, table par table

« Recruteur » vaut pour une organisation privée comme publique. « Institution » désigne l'analyste d'une organisation dont le service d'analyse est actif. « Fabara » désigne une tâche de fond. Toute lecture par l'administration d'une donnée d'utilisateur hors de ses files passe par l'accès d'assistance (7.6).

| Tables | Lecture | Écriture | Règle à tenir |
|---|---|---|---|
| `Compte`, `Session`, `IdentifiantConnexion`, `CodeVerification`, `DoubleFacteur`, `AppareilConnu`, `ChangementAdresse`, `PreferenceEmail`, `AcceptationTexteLegal` | Le titulaire | Le titulaire, par les parcours de l'inscription, de la connexion et des paramètres | Un recruteur ne lit d'un compte de talent que le prénom et le nom, et seulement par un profil admis ou une démarche de son organisation. Les secrets ne sortent jamais de la base |
| `AutorisationAssistance` | Le titulaire, l'administration | Le titulaire seul | L'administration ne peut pas se l'accorder |
| `TexteLegal` | Tout le monde | L'administration | Une version acceptée ne se modifie pas : un changement crée une version |
| `MembreAdministration` | L'administration | Le rôle interne général | Sur un compte de représentant seulement |
| `PaysFormation`, `Secteur`, `DomaineFormation`, `TypeDiplome`, `TypeEtablissement`, `Etablissement`, `Competence`, `LibelleCompetence`, `CompetenceSecteur` | Tout le monde, pour les lignes actives | L'administration (ADM-15 à ADM-17) | Aucune fusion automatique |
| `TermePropose` | Le talent qui l'a proposé ; un recruteur, par le profil qui le porte ; l'administration | Le talent (proposition), l'administration (rapprochement) | Montré tel que le talent l'a écrit (D-188) |
| `ParametreService` | Le cœur métier | Le rôle interne général | Aucun réglage ne donne un droit |
| `ProfilTalent`, `Formation`, `DeclarationBourse`, `LienBourseFormation`, `Experience`, `PieceExperience`, `CompetenceProfil`, `IllustrationCompetence`, `LangueProfil`, `Certification`, `IntentionRecherche`, `IntentionSecteur` | Le talent, en entier. Un recruteur, pour un profil admis, et seulement les rubriques de `rubriquesVisibles` | Le talent seul | Les coordonnées (ville, téléphone, lien LinkedIn, nationalité) ne sont dans aucune rubrique visible (F-VIS-03). La bourse n'est pas montrée par défaut. Une institution ne lit jamais ces tables : elle lit des résultats agrégés |
| `Blocage` | Le talent seul | Le talent seul | Jamais lu par l'organisation, jamais notifié ; seulement appliqué (F-VIS-07) |
| `ImportProfil`, `PropositionImport`, `RappelActualisation` | Le talent seul | Le talent ; Fabara pour la lecture d'un import et l'envoi d'un rappel | Le fichier importé reste privé (F-CV-10) |
| `Cv`, `RubriqueCv`, `ElementCv`, `Portfolio`, `ElementPortfolio` | Le talent seul | Le talent seul | Un recruteur ne lit jamais un CV vivant ni un brouillon de portfolio |
| `VersionCv` | Le talent ; un recruteur, pour une version partagée ou transmise dans une démarche de son organisation, tant que son contenu n'est pas effacé | Le talent, par l'export ou la transmission | Jamais modifiée (F-CV-08) |
| `PublicationPortfolio`, `PiecePublication` | Tout le monde, pour une publication `EN_LIGNE` ; le talent pour son histoire | Le talent seul | La page et ses fichiers ne répondent plus dès le retrait (F-PFL-05) |
| `Fichier`, `PartageDocument` | Selon la nature du fichier (chapitre 8) | Le propriétaire | Un partage n'ouvre que ce document, pour cette démarche |
| `Organisation`, `Implantation`, `PhotoOrganisation` | Tout le monde, pour une organisation `CONFIRMEE` sans suspension en cours ; ses membres, dans tous les états ; l'administration | Le responsable ; l'administration pour l'état, la fermeture et la création de l'espace d'une institution | Le nom seul ne confirme rien (F-ORG-01) |
| `DemandeConfirmation`, `EtapeConfirmation` | Les responsables de l'organisation ; l'administration (rôle de confirmation) | Le responsable (dépôt, complément) ; l'administration (décision, note du contrôle) | La lecture du justificatif par l'administration s'écrit au journal |
| `Appartenance`, `RoleAppartenance`, `Invitation`, `DemandeAdhesion` | Les membres de l'organisation ; la personne invitée pour son invitation ; le demandeur pour sa demande | Le responsable ; l'administration pour l'invitation du responsable d'une institution et pour un remplacement | Le rôle d'analyste ne s'attribue que si le service d'analyse est actif ; il reste toujours un responsable (F-ORG-05, F-ORG-09) |
| `SuspensionOrganisation` | L'administration ; les responsables, pour le motif | L'administration (rôle de modération) | Une seule en cours |
| `DemandeRemplacementResponsable`, `PieceRemplacement` | L'administration | L'administration (rôle général) | Aucun compte personnel n'est transmis (F-ORG-09) |
| `Selection`, `SelectionProfil` | Les recruteurs de l'organisation | Les recruteurs de l'organisation | Jamais visible du talent ; un profil qui n'est plus admis n'y est plus montré, et un retrait de visibilité l'en supprime (F-REC-09) |
| `Opportunite`, `VersionOpportunite`, `CompetenceOpportunite`, `LangueOpportunite` | Tout le monde, pour la version en vigueur d'une offre publiée et non brouillon ; un talent, pour la version d'un besoin qu'une démarche lui a présentée ; les recruteurs de l'organisation, en entier | Les recruteurs de l'organisation | Un besoin non publié n'apparaît dans aucune recherche (F-OPP-06). La raison interne d'une clôture ne sort pas de l'organisation |
| `Demarche`, `Sollicitation`, `ReponseSollicitation`, `Candidature`, `PieceCandidature`, `Message`, `ProchaineAction`, `Entretien`, `PresentEntretien`, `Proposition`, `DeclarationResultat`, `EvenementDemarche` | Le talent de la démarche ; tous les recruteurs de son organisation (D-211) | Chaque partie, pour ses propres gestes | Filtre de 7.3. Un événement d'audience interne n'est jamais servi au talent. Du côté du talent, un membre présent à un entretien se lit par sa fonction |
| `AffectationDemarche`, `NoteInterne` | Les recruteurs de l'organisation | Les recruteurs ; le responsable pour confier une démarche (DEM-19) | Aucune lecture du côté du talent ne joint ces tables (F-DEM-08). « Suivie par » n'est pas un droit de lecture (D-211) |
| `PartageCoordonnees` | Le talent ; les recruteurs de l'organisation, pour cette démarche | Le talent seul | Jamais révélées d'office (A-06) |
| `LectureDemarche` | Le lecteur lui-même | Le lecteur lui-même | Un recruteur ne sait pas si le talent a lu |
| `Signalement` | Son auteur, pour l'état de traitement ; l'administration (rôle de modération) | Un talent, un visiteur ; l'administration pour la décision | L'administration ne voit que le contenu signalé, rien d'autre de la démarche (D-064) |
| `DemandePartenariat`, `Partenariat`, `ConfigurationPartenariat`, `ConfigurationPays`, `ConfigurationDomaine`, `ConfigurationSecteur`, `EnsemblePermissions` | L'administration ; les responsables de l'organisation, pour la configuration activée et les services en préparation (INST-22) | L'administration (rôle des partenariats) ; un visiteur ou un responsable pour une demande | Un brouillon n'est jamais montré comme actif |
| `HabilitationService` | Le cœur, à chaque requête ; les responsables, pour la synthèse des droits de leurs membres (F-ORG-07) | L'administration seule ; Fabara pour le constat d'une expiration | Seule l'activation crée le droit (RM-12) ; ni l'organisation ni un paiement ne l'écrivent |
| `DefinitionIndicateur` | L'institution, pour les fiches de définition (INST-11) | L'administration | Changer une formule crée une version |
| `ExecutionCalcul`, `ResultatAgrege` | L'institution, pour la configuration activée de son organisation | Fabara seule | Aucun identifiant de personne (F-INST-08) ; fermés quand le service d'analyse n'est plus actif |
| `QuestionAssistant`, `RequeteAssistant` | L'analyste qui a posé la question ; l'administration, par le journal (ADM-18) | L'analyste (question) ; Fabara (réponse, requêtes) | Un analyste ne lit pas les questions d'un collègue (D-063) |
| `IndexProfil`, `IndexOpportunite`, `MotRecherche` | Le cœur, dans les requêtes de recherche | Fabara seule | Aucun droit ne s'y lit (TRD 8.2) |
| `Notification` | Son destinataire ; pour une notification d'organisation, tant que son appartenance est en cours | Fabara seule ; le destinataire pour la marquer lue | Une notification ne détermine jamais un droit (F-NOT-06) |
| `EnvoiEmail`, `AppelIa`, `CleIdempotence` | Le cœur ; l'administration pour le suivi | Fabara seule | Aucune lecture par un utilisateur |
| `JournalAudit` | L'administration (rôle général) | Tout service du cœur, en ajout seul | Ni modification ni suppression (F-ADM-09) |
| `JeuDemonstration`, `ObjetDemonstration` | L'administration ; le cœur, pour la mention des pages | L'administration (rôle général), par le script | Chapitre 11 |

### 7.5 Ce qu'une organisation sait d'un talent

Trois surfaces, et aucune autre (D-016, D-031, RM-08).

| Surface | Ce que l'organisation voit | Ce qui la ferme |
|---|---|---|
| Le profil admis | Le prénom, le nom et les rubriques que le talent rend visibles, tels qu'ils sont aujourd'hui ; son portfolio s'il est publié | Le retrait de visibilité, un blocage, la fin du service ou du périmètre |
| La démarche | Ce que le talent y a transmis : version de CV figée, pièces, messages, coordonnées s'il les a partagées | L'effacement, 24 mois après la clôture (chapitre 12) |
| Le portfolio publié | La page publique, comme tout visiteur | Le retrait de la publication |

Un talent qui retire sa visibilité pendant une démarche garde sa démarche : l'organisation conserve ce qu'elle a reçu, sans accès au profil actuel (D-031).

### 7.6 L'administration et l'assistance

L'administration lit et écrit ses propres files : confirmations, partenariats, signalements, référentiel, journal. Elle ne lit pas les profils, les CV ni les démarches par ce seul rôle. Pour aider un utilisateur, il faut que celui-ci ouvre lui-même une `AutorisationAssistance` depuis ses paramètres : lecture seule, 24 heures, retirable, et chaque page ouverte s'écrit au journal (D-064, ADM-19). Une contrainte borne la durée à 24 heures en base.

### 7.7 Le filet en base

La base refuse d'elle-même ce que le cœur ne doit jamais écrire, quel que soit l'acteur : un profil ou une appartenance sur un compte de la mauvaise nature ; une démarche rangée sous une autre organisation que celle de son opportunité ; les analyses ou l'assistant pour une organisation privée ; la modification d'une version figée, d'un événement du fil ou d'une ligne du journal. Trois rôles de base portent le reste : le rôle de l'application lit et écrit les tables métier et ne peut qu'ajouter au journal ; le rôle de maintenance sert à l'effacement, à la suppression du jeu de démonstration et à la copie d'analyse ; chaque rôle de lecture de la copie d'analyse ne voit que les lignes de sa configuration (chapitre 10).

La matrice de tests du TRD 6.2 se construit sur le tableau de 7.4 : une ligne par famille de tables, une colonne par acteur, et pour chaque case le cas permis et le cas refusé.

---

_[… chapitres 8 à 11 omis …]_

## 12. La conservation et la suppression

### 12.1 Les durées

Les durées décidées par le fondateur (D-209), et celles que D-209 ne nomme pas, prises au plus près de la règle voisine (M-17).

| Donnée | Durée | Source |
|---|---|---|
| Profil, CV, portfolio et fichiers d'un talent | Tant que le compte existe ; supprimés aussitôt à sa suppression | D-209, INS-19 |
| Ce qu'une organisation a reçu dans une démarche | 24 mois après la clôture de la démarche, puis effacé | D-209 |
| La ligne d'une démarche, sans nom ni contenu | Sans limite : elle se compte | D-209, F-INST-06, F-ORG-08 |
| Journal des actions sensibles, questions à l'assistant | 5 ans | D-209 |
| Notifications | 12 mois | D-209 |
| Compte dont l'adresse n'a jamais été vérifiée | 30 jours | D-209 |
| Ancienne adresse après un changement | 7 jours | D-212 |
| Code de vérification ; lien de récupération | 15 minutes ; une heure | D-120 |
| Invitation sans réponse | 7 jours, renvoyable | D-061 |
| Accès d'assistance | 24 heures | D-064 |
| Calculs et résultats d'analyse | Tant que le service d'analyse est actif | INST-23 |
| E-mails envoyés | 12 mois, comme les notifications dont ils sont le second canal | M-17 |
| Signalements | 5 ans, comme le journal où leur décision est inscrite | M-17 |
| Demande de partenariat restée sans suite | 24 mois après sa réception | M-17 |
| Clés d'idempotence | 30 jours | M-17 |

### 12.2 Suppression du compte d'un talent

Le talent supprime son compte depuis ses paramètres (INS-19). Le cœur fait tout dans une transaction, dans cet ordre, puis efface les objets dans R2.

1. **Ses démarches ouvertes sont closes**, avec l'issue `COMPTE_SUPPRIME` et un événement au fil. Chaque démarche reçoit son nom dans `nomTalentConserve` : l'organisation sait encore à qui elle parlait, le temps de la conservation. Les organisations concernées sont prévenues.
2. **Il disparaît de la découverte** : visibilité retirée, lignes de `SelectionProfil` supprimées, publication du portfolio retirée.
3. **Ses versions de CV jamais transmises sont supprimées**, avec leur PDF. Celles qu'une démarche porte restent, sans lien au profil : elles sont ce que l'organisation a reçu (RM-08).
4. **Son profil est supprimé**, et avec lui, en cascade, tout ce qui lui appartient : formations, bourses, expériences, compétences, langues, certifications, intentions, blocages, imports, rappels, CV, portfolio, index de recherche. Le lien de ses démarches au profil se vide.
5. **Ses fichiers sont supprimés**, sauf ceux qu'une démarche non effacée porte encore (pièces d'une candidature, documents partagés) : ceux-là partent à l'effacement de la démarche.
6. **Son compte est vidé** : adresse remplacée par une valeur neutre et unique, prénom et nom effacés, état `SUPPRIME`, date de suppression. Ses sessions, ses moyens de connexion, sa double vérification, ses appareils, ses préférences, ses notifications et ses e-mails enregistrés sont supprimés.
7. **Le journal le dit**, sans son nom.

La ligne du compte reste, vide, pour que les liens d'auteur tiennent. Rien ne la rattache plus à la personne ; elle ne se réactive pas.

### 12.3 Suppression du compte d'un représentant

Le cœur refuse la suppression au seul responsable en cours d'une organisation : il transmet d'abord ce rôle (F-ORG-09). Ensuite, ses appartenances et ses rôles se closent à la date du jour ; les démarches qu'il suivait attendent d'être confiées (F-DEM-13) ; sa ligne d'équipe, s'il en a une, est retirée ; son compte est vidé comme en 12.2. Ce qu'il a écrit au nom de l'organisation (offres, messages, notes, décisions) reste à l'organisation, sans son nom.

### 12.4 L'effacement, 24 mois après la clôture

Chaque jour, la tâche de conservation prend les démarches closes depuis 24 mois dont le contenu n'est pas encore effacé, et pour chacune, sous le rôle de maintenance :

| Table | Ce qui est effacé | Ce qui reste |
|---|---|---|
| `Demarche` | `nomTalentConserve`, le mot de clôture ; `contenuEffaceLe` est posé | L'organisation, l'opportunité, l'origine, le repère, l'issue, les dates, la prise de fonction |
| `Sollicitation`, `ReponseSollicitation` | La pertinence, le message, le mot du talent | Les dates, la réponse choisie, la raison si elle a été transmise |
| `Candidature` | Le message, la raison du retrait | Le canal, l'état, les dates |
| `PieceCandidature`, `NoteInterne`, `ProchaineAction`, `LectureDemarche` | Les lignes entières | Rien |
| `Message` | Le contenu ; `effaceLe` est posé | Qui a écrit, de quel côté, quand |
| `PartageDocument`, `PartageCoordonnees` | Le droit de servir le document, l'adresse et le téléphone ; `effaceLe` est posé | La date du partage |
| `Entretien`, `PresentEntretien` | Le lieu ou le lien, les mots échangés | La date, le mode, l'état |
| `Proposition`, `DeclarationResultat` | Les conditions, le message, la lettre jointe | L'intitulé, les dates, la réponse, les déclarations |
| `EvenementDemarche`, `AffectationDemarche` | Les précisions de chaque événement | Le type, la partie, la date ; qui a suivi la démarche |
| `VersionCv` transmise, si le talent a supprimé son compte | L'instantané, et le PDF dans R2 | Une ligne vide, pour l'intégrité |
| `Fichier` transmis, s'il n'est plus à personne | L'objet dans R2 ; le nom du fichier | La fiche datée de sa suppression |

Après l'effacement, l'organisation lit une ligne sans nom : une démarche de telle date, sur telle offre, avec telle issue. Elle ne peut plus la rouvrir. Si le talent a toujours son compte, il garde la ligne dans son propre historique, avec l'organisation, l'offre, l'issue et les dates ; les messages sont effacés pour lui aussi. Le lien au profil se vide seulement à la suppression de son compte, ce qui laisse les suites professionnelles comptées par domaine et par secteur dans les analyses, sans nom (M-14).

### 12.5 Le sort de chaque table

| Famille | Tables | Sort |
|---|---|---|
| Compte | `Compte` | Reste, vidé, après la suppression |
| Connexion | `Session`, `IdentifiantConnexion`, `DoubleFacteur`, `AppareilConnu`, `PreferenceEmail`, `AutorisationAssistance`, `ChangementAdresse` | Supprimés avec le compte ; une session à son expiration, l'ancienne adresse après sept jours |
| Codes | `CodeVerification` | Supprimé à son expiration |
| Textes légaux | `TexteLegal`, `AcceptationTexteLegal` | Les versions restent sans limite ; l'acceptation reste, datée, sur le compte vidé |
| Équipe Fabara | `MembreAdministration` | Retirée, gardée : elle dit qui avait quel rôle interne |
| Référentiel et réglages | `PaysFormation`, `Secteur`, `DomaineFormation`, `TypeDiplome`, `TypeEtablissement`, `Etablissement`, `Competence`, `LibelleCompetence`, `CompetenceSecteur`, `ParametreService`, `EnsemblePermissions`, `DefinitionIndicateur` | Données de Fabara, sans limite ; une ligne se désactive, elle ne se supprime pas |
| Termes proposés | `TermePropose` | Reste ; le lien au profil qui l'a proposé se vide |
| Profil | `ProfilTalent`, `Formation`, `DeclarationBourse`, `LienBourseFormation`, `Experience`, `PieceExperience`, `CompetenceProfil`, `IllustrationCompetence`, `LangueProfil`, `Certification`, `IntentionRecherche`, `IntentionSecteur`, `Blocage`, `ImportProfil`, `PropositionImport`, `RappelActualisation` | Tant que le compte existe ; supprimés avec le profil (12.2) |
| CV et portfolio | `Cv`, `RubriqueCv`, `ElementCv`, `Portfolio`, `ElementPortfolio`, `PublicationPortfolio`, `PiecePublication` | Supprimés avec le profil |
| Versions de CV | `VersionCv` | Exportée : supprimée avec le profil. Transmise : reste jusqu'à l'effacement des démarches qui la portent (12.4) |
| Fichiers | `Fichier` | Suit ce qui le porte ; l'objet est effacé dans R2 avant la fiche |
| Recherche | `IndexProfil`, `IndexOpportunite`, `MotRecherche` | Dérivées : supprimées avec le profil ou l'offre, reconstruites à la demande |
| Sélections | `Selection`, `SelectionProfil` | La sélection reste à l'organisation ; un profil en sort au retrait de sa visibilité |
| Organisation | `Organisation`, `Implantation`, `PhotoOrganisation` | Tant que l'organisation existe ; un doublon se ferme, il ne se supprime pas |
| Membres et confirmation | `Appartenance`, `RoleAppartenance`, `Invitation`, `DemandeAdhesion`, `DemandeConfirmation`, `EtapeConfirmation`, `SuspensionOrganisation`, `DemandeRemplacementResponsable`, `PieceRemplacement` | Gardés : ils disent qui avait quel droit, et pourquoi |
| Opportunités | `Opportunite`, `VersionOpportunite`, `CompetenceOpportunite`, `LangueOpportunite` | Gardées, clôturées : une démarche pointe sa version |
| Démarches, ce qui se compte | `Demarche`, `Sollicitation`, `ReponseSollicitation`, `Candidature`, `Entretien`, `PresentEntretien`, `Proposition`, `DeclarationResultat`, `EvenementDemarche`, `AffectationDemarche` | Les lignes restent ; leur contenu personnel s'efface à 24 mois (12.4) |
| Démarches, le contenu | `Message`, `PartageDocument`, `PartageCoordonnees` | Contenu effacé à 24 mois, ligne datée |
| Démarches, ce qui part | `PieceCandidature`, `NoteInterne`, `ProchaineAction`, `LectureDemarche` | Supprimés à 24 mois |
| Signalements | `Signalement` | 5 ans |
| Partenariats | `DemandePartenariat`, `Partenariat`, `ConfigurationPartenariat`, `ConfigurationPays`, `ConfigurationDomaine`, `ConfigurationSecteur`, `HabilitationService` | Gardés : l'histoire des droits accordés ; une demande restée sans suite, 24 mois |
| Analyses | `ExecutionCalcul`, `ResultatAgrege` | Supprimés quand le service d'analyse ferme ou que la configuration est remplacée (10.6) |
| Assistant | `QuestionAssistant`, `RequeteAssistant` | 5 ans |
| Notifications et e-mails | `Notification`, `EnvoiEmail` | 12 mois |
| Journal | `JournalAudit` | 5 ans, puis purge inscrite au journal |
| Technique | `CleIdempotence`, `AppelIa` | 30 jours pour une clé ; un appel à l'IA reste, il ne porte ni texte ni nom |
| Démonstration | `JeuDemonstration`, `ObjetDemonstration` | Le registre se vide à la suppression du jeu ; la ligne du jeu reste, avec son contrôle final |

### 12.6 Ce que le réglementaire pourra changer

Le réglementaire ne bloque pas la conception (D-037). Les durées de ce chapitre sont des réglages de la tâche de conservation, pas des colonnes : une obligation légale qui en modifierait une se règle sans migration. Ce qui est structurel, et ne changera pas, c'est que chaque contenu personnel a une date d'effacement et que la ligne qui se compte lui survit.

---

## 13. Décisions, choix et écarts

### 13.1 Décisions du fondateur prises pour ce schéma

| Décision | Ce qu'elle tranche | Où elle s'applique |
|---|---|---|
| D-209 | Conservation et suppression : 24 mois après la clôture d'une démarche, puis effacement ; journal et questions à l'assistant 5 ans ; notifications 12 mois ; compte jamais vérifié 30 jours. Tranche QO-08 | Chapitre 12 |
| D-210 | Une démarche ne se clôt jamais seule ; une proposition déclinée ramène à « échanges en cours » ; l'organisation clôt « recrutement abouti » | 5.8 |
| D-211 | Tous les recruteurs d'une organisation ouvrent ses démarches ; « Suivie par » dit qui en a la charge, pas qui a le droit de lire | 7.4 |
| D-213 | Un service de recrutement expiré laisse à l'organisation ses démarches en cours, sans publier, chercher ni solliciter. Tranche QO-13 | 5.9, 6.4 |

### 13.2 Choix pris par Claude sur la consigne du fondateur

D-212 les réunit. Chacun change une table ou une liste. Le fondateur les a validés avec le document (D-216).

| Sujet | Choix | Dans le schéma |
|---|---|---|
| Listes de référence du parcours | Domaines, diplômes, types d'établissement et établissements sont des tables que l'administration fait évoluer, semées avec les listes de la planche du bloc 6. Un établissement absent se saisit sur la formation. Une offre porte un domaine, pris dans la même liste | `DomaineFormation`, `TypeDiplome`, `TypeEtablissement`, `Etablissement`, `Formation`, `Opportunite.domaineId` |
| Attestation de bourse | Aucun dépôt en phase 1 ; l'état de vérification existe déjà et reste « déclarée » | `DeclarationBourse.statutVerification`, nature de fichier réservée |
| Reprise d'un compte | Sept jours après un changement d'adresse | `ChangementAdresse` |
| Catégories d'e-mails | Neuf catégories ; la sécurité et ce qui change les droits d'une organisation partent toujours | `PreferenceEmail`, `EnvoiEmail.toujoursEnvoye` |
| Motifs d'un signalement | Demande d'argent, faux ou trompeur, propos injurieux ou discriminatoires, ne représente pas l'organisation, données personnelles, autre | `Signalement.motif` |
| Rôles internes de Fabara | Quatre rôles cumulables ; l'administration générale couvre tout, tenue par le fondateur au lancement. Tranche QO-11 | `MembreAdministration.roles` |
| Levée d'une suspension | Possible, par l'administration, motivée et journalisée | `SuspensionOrganisation` |

### 13.3 Choix de méthode

Pris à la rédaction ; ceux qui touchent le produit (M-14, M-15, M-17, M-19, M-20) sont inscrits au registre (D-215) et validés avec le document (D-216).

| N° | Choix | Raison |
|---|---|---|
| M-01 | Les tables d'authentification gardent la forme de Better Auth ; le domaine parle de « compte » | Une bibliothèque tenue à jour sans friction (D-044) |
| M-02 | État d'une opportunité et diffusion en deux colonnes | Le besoin se distingue de sa publication (F-OPP-06) |
| M-03 | La confirmation d'une organisation ouvre son service de recrutement, sans terme ; les partenariats ajoutent les autres services | Une seule façon de lire qu'un service est actif (TRD 6.1) |
| M-04 | Aucune suggestion ni raison de rapprochement stockée | Rien à purger au retrait d'une visibilité (F-VIS-04) |
| M-05 | Les brouillons de message, de sollicitation et de candidature restent sur l'appareil ; ceux de CV, d'offre, de portfolio et de configuration sont en base | Les premiers n'existent pas avant l'envoi ; les seconds se reprennent d'un appareil à l'autre (Q-02) |
| M-06 | Les propositions de l'IA ne sont pas stockées ; seul l'appel l'est | Rien de l'IA n'entre sans acceptation (RM-05) ; le coût se suit (TRD 7.3) |
| M-07 | Le jeu de démonstration se retrouve par un registre, sans marque sur les tables métier | D-048 a retiré le marquage |
| M-08 | Un droit lié à une période se lit sur ses dates à chaque requête ; la tâche du jour constate, prévient et journalise | RM-09 |
| M-09 | Le niveau d'expérience des analyses se calcule des expériences du profil | Aucun écran ne le demande au talent |
| M-10 | Chaque heure est un instant unique ; le compte et l'organisation portent leur fuseau | Les fils montrent la même heure à Conakry et au Maroc |
| M-11 | Téléphone, ville, lien LinkedIn et nationalité sont des coordonnées privées, hors de toute rubrique visible | F-VIS-03 |
| M-12 | Le journal garde le détail d'une action, dont l'avant et l'après, sans l'afficher | F-ADM-09 ; l'écran ADM-18 ne montre qu'un résumé |
| M-13 | Ce qui est figé n'est effaçable que par un rôle de base à part, celui de la maintenance | Un réglage de session, que toute connexion peut poser, ne protège rien |
| M-14 | À l'effacement d'une démarche, le talent qui a toujours son compte garde la ligne dans son historique ; l'organisation ne lit plus son nom | D-209 parle de ce que l'organisation a reçu ; les suites professionnelles restent comptées par domaine, sans nom |
| M-15 | Clore une démarche « autre candidat retenu » passe la candidature à « non retenue », comme « candidature non retenue » | Dans les deux cas le talent a été écarté (F-DEM-15) ; « besoin abandonné » n'écarte personne |
| M-16 | Un entretien déplacé garde sa ligne et sa date ; le nouveau moment est un nouvel entretien | Le fil ne se réécrit pas |
| M-17 | Durées que D-209 ne nomme pas : e-mails 12 mois, signalements 5 ans, demande de partenariat sans suite 24 mois, clés d'idempotence 30 jours | Chacune suit la règle voisine décidée |
| M-18 | La tolérance aux fautes passe par un lexique tiré du référentiel et par la distance d'édition | Mesure du 15 novembre 2026 : la ressemblance par trigrammes entre « pyhton » et « python » est de 0,27 ; un lexique pris dans les profils révélerait des mots de profils masqués (F-REC-08) |
| M-19 | Une institution dont l'administration crée l'espace naît confirmée, sans service de recrutement d'office | L'administration a vérifié elle-même ; ses services viennent de sa configuration (D-052, ADM-07) |
| M-20 | Une offre clôturée ne se rouvre pas ; elle se duplique | Aucune étape de l'App Flow ne rouvre une offre (ORG-18, ORG-25) ; les démarches gardent la version qu'elles ont reçue |

### 13.4 Questions techniques du TRD tranchées ici

| Question | Réponse |
|---|---|
| QT-05, politiques de base en filet | Contraintes, unicités partielles et déclencheurs sur les tables métier ; sécurité par ligne sur la copie d'analyse seulement (2.1) |
| QT-06, ESCO comme point de départ | Retenu : une compétence porte son origine et, si elle vient d'ESCO, son identifiant. Les termes des talents la complètent après rapprochement |
| Gestion des synonymes (TRD 8.4) | `LibelleCompetence` : un libellé ou un synonyme par langue ; ils entrent dans le texte indexé d'un profil et d'une offre, et dans le lexique (6.2, 6.3) |

### 13.5 Écarts relevés dans les documents validés

Signalés, non corrigés : ils se reportent à la prochaine révision de chaque document, sur l'accord du fondateur (D-216).

| N° | Écart | Où | Ce que suit le schéma |
|---|---|---|---|
| E-01 | Après « Ça m'intéresse », un e-mail laisse la démarche à « prise de contact » | Cahier du bloc 13 | DEM-08 : « échanges en cours » |
| E-02 | Un e-mail d'invitation et deux notes parlent d'un membre qui aurait aussi un profil de talent sur le même compte | Cahiers des blocs 9 et 13 | D-126 : jamais les deux |
| E-03 | La vue « Qualité des données » compte des attestations déposées, sans étape de dépôt en phase 1 | Cahier du bloc 6 | La ligne compte zéro jusqu'à la phase 2 |
| E-04 | L'écran où l'utilisateur autorise l'accès d'assistance n'est pas à l'inventaire des écrans | UX/UI | La table existe ; l'écran se place dans les paramètres (INS-18) |
| E-05 | Aucune étape pour lever une suspension | App Flow, parcours 08 | La levée existe (D-212) |
| E-06 | Le bloc 8 nomme trois modes de candidature ; l'App Flow en nomme deux, plus les précisions d'une opportunité publique | Cahier du bloc 8, ORG-20, ORG-21 | L'App Flow : un mode, et une marque de procédure publique |
| E-07 | Le parcours 03 donne encore pour ouverte la nouvelle candidature après retrait ou refus ; le parcours 06 liste encore la question des secteurs | App Flow | D-060, D-101 |
| E-08 | Le TRD dit « données fictives » en trois endroits | TRD 1, TRD 14 | D-137 : organisations réelles, dites démo |
| E-09 | La tête du cahier du bloc 10 décrit encore la version 1 | Cahier du bloc 10 | La version 2 |
| E-10 | Les écrans montrent un contrat en texte libre et une rémunération sans devise ni période | Cahiers des blocs 8 et 9 | ORG-20 : montant ou fourchette, devise, période |
| E-11 | Le TRD attribue la tolérance aux fautes aux trigrammes seuls | TRD 8.1 | Trigrammes, lexique et distance d'édition (M-18) |

À reporter aussi, selon le registre : D-209 au PRD (QO-08, A-13, F-CPT-05) et à l'App Flow (INS-19) ; D-210 à l'App Flow (DEM-11, DEM-13) ; D-213 au PRD (QO-13) et à l'App Flow (parcours 05, 06 et 08).

### 13.6 Ce qui reste ouvert, sans changer une table

Ces valeurs sont des réglages, dans `ParametreService` ou dans le cœur. Le TRD et l'App Flow les renvoient eux-mêmes aux spécifications de chaque lot.

| Valeur | Référence |
|---|---|
| Limite de sollicitations par organisation et par jour | SOL-13 |
| Délai du rappel d'une sollicitation sans réponse | SOL-20 |
| Fréquence des invitations à actualiser | QO-09 |
| Taille maximale des fichiers et durée des liens temporaires | QT-03 |
| Limite quotidienne de l'aide à la rédaction | RM-14 |
| Modèle de représentation par sens, et sa dimension | QT-01 |
| Connecteur de l'import LinkedIn | QT-07 |

Hors de ce document : les offres commerciales et leurs tarifs, les partenariats à conclure, le réglementaire et l'hébergement des données (D-037). Aucun n'a de table ici, et aucune table ne les présume.

---

_[… annexes A et B omises …]_

## Historique

| Version | Date | Changements |
|---|---|---|
| 0.1 | 15 novembre 2026 | Première rédaction, à partir de l'inventaire des données et des décisions D-209 à D-213 |
| 1.0 | 15 novembre 2026 | Validation du fondateur (D-216), choix de D-212 et de D-215 compris |
