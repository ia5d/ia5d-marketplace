> Extrait de l'inventaire des données de Fabara : en-tête, légende et parcours 01. Les parcours 02 à 10 et les exigences du PRD suivent la même forme.

# Inventaire des données

Dossier de travail du schéma du backend (`../05_Backend_Schema.md`). Date : 15 novembre 2026. Statut : inventaire de travail, relu en machine par `verifier.py`.

Pour chaque étape de l'App Flow (233 en vigueur) et chaque exigence du PRD 1.10 (167), ce document dit ce qui est lu, ce qui est écrit et qui en a le droit. Les noms sont ceux des tables du schéma. Il ne décide rien : une étape ou une exigence que les documents validés ne suffisent pas à traduire en données renvoie à une question de `QUESTIONS.md`.

## Lire ce document

| Colonne | Sens |
|---|---|
| Lit | Tables lues pour servir l'étape. « rien » : l'étape ne lit aucune donnée en base |
| Écrit | Tables écrites. « rien » : l'étape n'écrit rien en base ; la raison est dite en note |
| Qui | Qui a le droit de faire le geste |
| Note | Règle à tenir, ou raison d'un « rien » |

Qui : V, visiteur sans compte ; T, talent sur son propre profil ; REP, représentant sans rôle particulier ; RESP, responsable d'organisation ; REC, recruteur d'une organisation confirmée ; ANA, analyste d'une institution dont le service est actif ; ADM, administration Fabara ; SYS, Fabara elle-même (tâche de fond ou effet d'une action).

Tables transverses, écrites partout où la note le dit : `JournalAudit` (actions importantes, Q-06, F-ADM-09), `Notification` et `EnvoiEmail` (F-NOT-01), `CleIdempotence` (TRD 5.2), `AppelIa` (TRD 7.3), `IndexProfil`, `IndexOpportunite` et `MotRecherche` (données dérivées de la recherche, TRD 8). `CopieAnalyse` désigne le schéma `copie_analyse`, la copie sans noms que lit l'assistant (TRD 9.4).

---

## Parcours 01 : inscription et compte

| Étape | Lit | Écrit | Qui | Note |
|---|---|---|---|---|
| INS-01 | rien | rien | V | Page publique, entrée vers l'inscription |
| INS-02 | rien | rien | V | La réponse reste sur l'appareil jusqu'à INS-05 ; aucune donnée personnelle avant le compte (D-056) |
| INS-03 | PaysFormation | rien | V | Seuls les pays ouverts sont proposés (F-INS-05) |
| INS-04 | rien | rien | V | Aucune donnée conservée, pas de liste d'attente (F-INS-03) |
| INS-05 | TexteLegal | Compte, IdentifiantConnexion, ProfilTalent, DeclarationBourse, AcceptationTexteLegal, CodeVerification, JournalAudit | V | Situation et pays de formation enregistrés comme déclaration (F-INS-04) ; un compte de talent ne porte aucune appartenance (D-126) |
| INS-06 | CodeVerification | Compte, Session, AppareilConnu, EnvoiEmail | T | Adresse vérifiée ; un compte Google passe l'étape ; e-mail de bienvenue |
| INS-08 | ProfilTalent | ProfilTalent | T | Le choix « plus tard » se retient pour ne pas reproposer l'écran ; l'import lui-même est PRO-01 et PRO-02 |
| INS-09 | ProfilTalent, Formation, CompetenceProfil, Experience, IntentionRecherche, Cv | rien | T | Prochaines étapes calculées, rien n'est stocké (F-PRO-12) |
| INS-10 | rien | rien | V | Page publique |
| INS-11 | TexteLegal | Compte, IdentifiantConnexion, AcceptationTexteLegal, CodeVerification, JournalAudit | V | Compte de représentant, sans profil talent (D-126) |
| INS-12 | CodeVerification | Compte, Session, AppareilConnu | REP | Comme INS-06 |
| INS-13 | Invitation, Organisation | rien | REP | Aiguillage vers ORG-01 ou ORG-13 |
| INS-15 | Compte, IdentifiantConnexion, CodeVerification, AppareilConnu, Appartenance, MembreAdministration | Session, CodeVerification, AppareilConnu, Compte, EnvoiEmail, JournalAudit | T, REP, ADM | Dernier espace rouvert ; alerte si nouvel appareil (F-NOT-05) |
| INS-16 | DoubleFacteur, RoleAppartenance, MembreAdministration | DoubleFacteur, CodeVerification, Session | RESP, ANA, ADM | Second facteur exigé par le rôle (D-044, D-056) |
| INS-17 | Compte | CodeVerification, IdentifiantConnexion, Session, EnvoiEmail, JournalAudit | T, REP, ADM | Même réponse que l'adresse existe ou non ; autres sessions fermées |
| INS-18 | Compte, PreferenceEmail, DoubleFacteur, Session, AutorisationAssistance, ChangementAdresse | Compte, CodeVerification, IdentifiantConnexion, Session, PreferenceEmail, DoubleFacteur, AutorisationAssistance, EnvoiEmail, JournalAudit, ChangementAdresse | T, REP, ADM | Messages de sécurité non désactivables (F-NOT-05) ; l'accès d'assistance s'autorise ici (ADM-19) |
| INS-19 | Compte, ProfilTalent, Demarche, PartageDocument, Appartenance, RoleAppartenance | Compte, ProfilTalent, PublicationPortfolio, Session, IndexProfil, SelectionProfil, Fichier, JournalAudit | T, REP | Visibilité et portfolio retirés aussitôt ; seul responsable : transmission d'abord (F-ORG-09) ; ce qui subsiste suit la conservation (QO-08) |
| INS-20 | rien | DemandePartenariat, Notification, EnvoiEmail | V | Prise de contact, aucune inscription (D-052) |
| INS-21 | DemandePartenariat, Organisation | Organisation, Partenariat, ConfigurationPartenariat, Invitation, EnvoiEmail, JournalAudit | ADM | Détail au parcours 08 (ADM-06 à ADM-08) |
| INS-22 | Invitation | Compte, IdentifiantConnexion, AcceptationTexteLegal, CodeVerification | V | L'invitation reste rattachée à l'institution ; elle n'accorde rien avant INS-24 |
| INS-23 | DoubleFacteur | DoubleFacteur | RESP | Obligatoire pour un responsable |
| INS-24 | Invitation, HabilitationService, ConfigurationPartenariat | Appartenance, RoleAppartenance, Invitation, JournalAudit | RESP | Rien de plus que l'enveloppe active au moment de l'acceptation (F-ORG-06) |
| INS-25 | Compte, IdentifiantConnexion, DoubleFacteur, RoleAppartenance | Session, CodeVerification, AppareilConnu | RESP, ANA | Double vérification aussi pour les analystes (D-056) |

Cas particuliers qui touchent une donnée : la connexion Google se rattache au compte existant de même adresse vérifiée (`IdentifiantConnexion`, un compte, plusieurs moyens) ; code expiré ou trop d'essais (`CodeVerification`, compteur d'essais) ; un membre retiré garde son compte (`Appartenance` close, `Compte` intact).

