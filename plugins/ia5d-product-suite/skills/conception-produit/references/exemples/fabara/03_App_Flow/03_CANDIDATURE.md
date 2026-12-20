# Parcours 03 — Recherche d'offres et candidature

| | |
|---|---|
| État | Validé par le fondateur le 8 novembre 2026 (D-058) |
| Acteurs | Talent ; l'organisation reçoit la candidature |
| Exigences | F-REC-01 à 10, F-OPP-01 à 08, F-OPP-11, F-OPP-12, F-DEM-01 à 04, F-DEM-09, F-CV-08 ; RM-05, RM-06 ; D-021, D-023, D-025, D-026, D-031, D-033, D-058 |

## Objectif

Le talent trouve des offres réelles en Guinée, comprend pourquoi elles lui correspondent et ce qui reste à confirmer, puis candidate en quelques gestes, sur Fabara ou par la procédure externe de l'employeur. Une candidature n'est jamais créée sans son action explicite, et ce qu'il a transmis reste figé.

## Schéma

```mermaid
flowchart TD
  A[Accueil talent : offres suggérées] --> C[Fiche d'offre]
  B[Recherche et filtres] --> C
  P[Page publique d'une offre] -->|Compte requis| I[Parcours 01] --> C
  C -->|Candidature sur Fabara| D[Choix du CV]
  D -->|Adapter à l'offre| E[Copie adaptée, propositions à valider]
  E --> F[Documents et message facultatifs]
  D --> F
  F --> G[Récapitulatif de l'envoi]
  G --> H[Envoi : démarche créée]
  C -->|Procédure externe| X[Site de la procédure, nouvel onglet]
  X --> Y{Candidature déposée ?}
  Y -->|Oui| Z[Démarche avec candidature déclarée]
  Y -->|Pas encore| C
  H --> S[Parcours 05 : suivi]
  Z --> S
```

## A. Découvrir les offres

| ID | Écran | Le talent | Fabara | Exigences | Statut |
|---|---|---|---|---|---|
| CAN-01 | Accueil, Opportunités « Pour vous » | Voit des offres suggérées | Suggestions tirées de ses compétences, préférences et disponibilité ; chacune affiche ses raisons et ses points à confirmer, calculés à partir des données ; aucun pourcentage | F-REC-10, F-REC-04, F-REC-07, TRD 8.3 | Décidé |
| CAN-02 | Opportunités, recherche | Tape une recherche libre : métier, compétence, organisation | Trouve les mots exacts, les fautes de frappe et les formulations proches (« analyse de données » trouve « data analysis ») | F-REC-01, F-REC-03, TRD 8.1 | Décidé |
| CAN-03 | Filtres | Filtre par domaine, type (stage, emploi, mission), compétences, lieu, modalité (sur place, à distance), date de démarrage ; aussi par secteur et par catégorie d'employeur (privé, public) | Un filtre restreint explicitement ; les critères appliqués restent affichés et se retirent d'un geste | F-REC-01, F-REC-05, F-OPP-12, D-050 | Filtres du PRD décidés ; secteur et catégorie d'employeur décidés (D-058) |
| CAN-04 | Résultats | Parcourt la liste | Seules les offres ouvertes ; chaque carte montre organisation, intitulé, type, lieu, date de démarrage, rémunération ou « rémunération non précisée », et le mode de candidature. Tri par pertinence quand une recherche est saisie, sinon par date de publication | F-OPP-03, F-OPP-05, F-OPP-06 | Contenu décidé ; tri décidé (D-058) |
| CAN-05 | Aucun résultat | — | « Aucune offre ne correspond à ces critères » ; propose d'élargir un filtre, au choix du talent | F-REC-08 | Décidé |
| CAN-06 | Fiche d'offre | Lit l'offre | Organisation (lien vers sa page de profil), rôle, missions, compétences indispensables et souhaitées séparées, formation, expérience et langues, conditions pratiques et financières, modalités et échéance de candidature, pièces demandées ; pour lui : raisons du rapprochement et points à confirmer | F-OPP-01, F-OPP-03, F-REC-04, D-053 | Décidé |
| CAN-07 | Fiche d'une offre publique | Lit les précisions de procédure | Organisme responsable, référence de la procédure, source officielle, canal de dépôt ; Fabara restitue la procédure sans en inventer les règles | F-OPP-04 | Décidé |

## B. Candidater sur Fabara

| ID | Écran | Le talent | Fabara | Exigences | Statut |
|---|---|---|---|---|---|
| CAN-08 | Fiche d'offre | Appuie sur « Candidater » | Sans compte : inscription, puis retour à l'offre ; e-mail non vérifié : vérification d'abord ; déjà candidat : le bouton devient « Candidature transmise le … » et mène à la démarche | F-OPP-11, F-CPT-01, F-DEM-02 | Décidé ; affichage « déjà candidat » décidé (D-058) |
| CAN-09 | Choix du CV | Choisit un de ses CV, en adapte un à l'offre (CAN-15) ou, s'il n'en a pas, en crée un à partir de son profil d'un geste | La version transmise sera figée au moment de l'envoi | F-DEM-03, F-CV-08 | Décidé ; création d'un geste décidée (D-058) |
| CAN-10 | Documents | Ajoute, s'il le souhaite, d'autres documents parmi ses fichiers ou en déposant un fichier | Rappelle les pièces demandées par l'offre et signale celles qui manquent, sans bloquer l'envoi ; les pièces de vérification de bourse ne sont jamais proposées | F-DEM-03, F-VIS-06, `05_Produit/09` | Choix des documents décidé ; rappel non bloquant décidé (D-058) |
| CAN-11 | Message | Écrit, s'il le souhaite, un court message d'accompagnement | Facultatif ; Fabara n'impose jamais de lettre de motivation | `05_Produit/09` | Décidé (D-058) |
| CAN-12 | Récapitulatif | Voit exactement ce que l'organisation recevra : version de CV, documents, message | Une candidature transmet ces éléments ; elle ne donne pas accès au profil vivant si le talent n'est pas visible | F-DEM-03, D-031 | Décidé |
| CAN-13 | Envoi | Confirme | Un double appui ne crée qu'une candidature ; un échec n'affiche jamais « transmise » ; la démarche naît au repère « candidature transmise » | F-DEM-01, F-DEM-03, F-DEM-09, TRD 5.2 | Décidé |
| CAN-14 | Confirmation | Voit la confirmation et le lien vers la démarche | L'organisation est prévenue ; la suite se déroule dans la démarche (parcours 05) | F-NOT-03 | Décidé |

## C. Adapter un CV à une offre

| ID | Écran | Le talent | Fabara | Exigences | Statut |
|---|---|---|---|---|---|
| CAN-15 | Adapter mon CV | Depuis l'offre, choisit un CV de départ et demande l'adaptation | Crée une copie nommée d'après l'offre ; le CV de départ ne change pas | PRD 10.1 | Adaptation décidée ; copie décidée (D-058) |
| CAN-16 | Propositions | Voit les propositions : éléments à mettre en avant, ordre, formulations, compétences demandées déjà présentes dans son profil | L'IA ne crée ni expérience ni compétence ; une compétence demandée absente du profil est signalée comme absente, jamais ajoutée | PRD 10.1, RM-05 | Décidé |
| CAN-17 | Validation | Accepte ou refuse chaque proposition, puis candidate avec ce CV | Le profil ne change pas, sauf report explicite (PRO-22) | F-CV-06 | Décidé |

## D. Procédure externe

| ID | Écran | Le talent | Fabara | Exigences | Statut |
|---|---|---|---|---|---|
| CAN-18 | Fiche d'offre | Appuie sur « Aller à la procédure » | Ouvre le site de la procédure dans un nouvel onglet ; ce clic n'est pas une candidature | F-OPP-05, RM-06 | Décidé |
| CAN-19 | Retour sur Fabara | Se voit demander : « Avez-vous déposé votre candidature ? » | « Oui » crée une démarche avec une candidature déclarée, distincte d'une candidature transmise ; « Pas encore » n'enregistre rien | F-DEM-04 | Déclaration décidée ; question au retour décidée (D-058) |
| CAN-20 | Fiche d'offre | Déclare son dépôt plus tard | Même effet que « Oui » | F-DEM-04 | Décidé |

## E. Après la candidature

| ID | Écran | Le talent | Fabara | Exigences | Statut |
|---|---|---|---|---|---|
| CAN-21 | Démarches | Retrouve sa candidature | Suivi, échanges et retrait de candidature au parcours 05 | F-DEM-12, F-VIS-05 | Décidé |
| CAN-22 | Offre modifiée après sa candidature | — | Il garde la version à laquelle il a candidaté et il est prévenu du changement | F-OPP-07 | Version conservée décidée ; avertissement décidé (D-058) |
| CAN-23 | Offre clôturée | — | Plus de nouvelle candidature ; les démarches en cours continuent ; aucun candidat n'est présenté comme refusé | F-OPP-08, F-NOT-02 | Décidé |

## Cas particuliers

| Cas | Comportement | Statut |
|---|---|---|
| Offre clôturée ouverte par un lien direct | La fiche s'affiche avec la mention « clôturée », sans bouton de candidature | Décidé (D-058) |
| Besoin non publié d'une organisation | N'apparaît jamais dans la recherche ni dans les suggestions | Décidé (F-OPP-06) |
| Compétence indispensable absente du profil | La candidature reste possible ; l'écart figure parmi les points à confirmer | Décidé (D-026, F-REC-05) |
| Talent en formation qui vise un emploi futur | Candidature possible ; diplôme préparé et diplôme obtenu restent distingués | Décidé (F-PRO-02) |
| Organisation que le talent a bloquée | Ses offres restent visibles du talent, qui peut toujours y candidater | Décidé (D-058) |
| Nouvelle candidature après retrait ou refus | Après un retrait, le talent peut candidater à nouveau tant que l'offre est ouverte ; après une candidature non retenue, plus de candidature sur la même offre (DEM-17) | Décidé (D-060) |
| Coupure pendant la candidature | Le brouillon est conservé sur l'appareil | Décidé (Q-02) |
| Limite d'usage de l'IA atteinte pendant l'adaptation | Candidater avec un CV existant reste possible | Décidé (RM-14) |

## Notifications

| Événement | Destinataire | Canal | Statut |
|---|---|---|---|
| Candidature transmise | Talent | Application et e-mail de confirmation | Décidé (D-058) |
| Nouvelle candidature | Organisation | Application et e-mail | Décidé (F-NOT-03) |
| Offre modifiée après candidature | Talent | Application | Décidé (D-058) |
| Offre clôturée | Talent ayant une démarche | Application et e-mail | Décidé (F-NOT-02) |

## Points ouverts

- Conditions d'une nouvelle candidature, clôture et réouverture d'une démarche (QO-12) : tranchées par DEM-17 (D-060).
- Missions non rémunérées : admises ou non (QO-15).
- Règles fines de classement, à préciser dans les spécifications du lot recherche.
- Recherches enregistrées et alertes, en phase 2 (F-REC-11).

## Historique

| Date | Changement |
|---|---|
| 8 novembre 2026 | Première rédaction : découverte des offres, candidature sur Fabara, adaptation du CV, procédure externe, suites |
| 8 novembre 2026 | Validation du fondateur (D-058) : les étapes proposées deviennent décidées |
| 15 novembre 2026 | Nouvelle candidature après retrait ou refus : le cas particulier et le point ouvert disent la décision déjà prise (D-060, DEM-17), report selon D-220 |
