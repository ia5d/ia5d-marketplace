# UX/UI design — Fabara

| | |
|---|---|
| Version | 1.29 — partie 1 validée par le fondateur (D-080) ; le web d’abord, le mobile ensuite (D-082) ; bloc 1 dessiné (D-083, D-084), repris en dossier annoté (D-085), puis en version 3 (D-086, D-087) ; bloc 1 web validé (D-088) ; bloc 2 web dessiné (D-089) et validé (D-090) ; bloc 3 : trois modèles de CV (D-091), bloc 3 web dessiné (D-092) et clos (D-093) ; bloc 4 : l'interface de Fabara CV pour référence (D-094), aperçu lu en grand (D-095), bloc 4 web dessiné (D-096) et validé (D-097) ; bloc 5 : la démarche d'Aminata jusqu'à sa prise de fonction (D-098), bloc 5 web dessiné (D-099) et validé (D-100) ; bloc 6 : l'Agence Fanoré, huit grands secteurs, le vivier fictif (D-101) ; bloc 6 web, version 2 : une page a une hauteur, une question par vue (D-103), planche dessinée (D-104) et validée (D-105) ; bloc 7 : le prototype en scènes sur copies intactes, deux états ajoutés (D-106) ; bloc 7, version 2 : plans de salle, colonne de narration, quatre états du point d'entrée (D-108, proposé) ; bloc 7 web validé (D-109) ; bloc 8 : Tenin Bérété candidate, l'avis de Tandoya Eau porte la procédure publique, l'IA sur une copie (D-110), bloc 8 web dessiné (D-111, proposé) ; bloc 9 : Guicopres BTP, la confirmation, la rédaction aidée (D-114), institutions réelles et réalignement des blocs 1 à 7 (D-115) ; bloc 9 web validé (D-118) ; bloc 10 : qui s’inscrit et quand, sécurité, périmètre et suppression (D-120), bloc 10 web dessiné (D-122, proposé) ; blocs 1 à 7 réalignés sur données réelles (D-118, D-119, lots 1 à 5) ; bloc 10 en version 2, validé (D-126 à D-130) ; blocs 11, 12 et 13 dessinés et validés (D-133 à D-144, D-150), la passe web est close ; le jeu de démonstration (D-137) ; le bleu d'action, un seul système sur les treize planches, les écrans harmonisés (D-145 à D-167) ; la passe mobile, douze planches de téléphone validées, close avec un seul système sur les vingt-cinq planches (D-175 à D-249) |
| Date | 16 novembre 2026 |
| Entrées | [PRD 1.13](01_PRD.md), [TRD 1.6](02_TRD.md), [App Flow](03_App_Flow/00_INDEX.md) (D-056 à D-066, révisé le 15 novembre 2026), charte graphique version 3 (`06_Design/charte/`), [registre](../00_Pilotage/DECISIONS.md) jusqu'à D-249 |

Ce document réunit l'UX/UI de Fabara (D-067). La partie 1 fixe la stratégie des écrans, du système de design au dernier écran ; les fondations de l'interface et le relevé des écrans livrés s'y ajouteront.

---

## Partie 1 — Stratégie des écrans

### 1.1 Ce que montre un écran

Un écran montre une étape de l'App Flow validé et n'invente aucune fonction. Il porte l'identifiant de son étape (`SOL-06`, `PRO-34`…), qui le relie à l'exigence du PRD et à la décision du registre. Les 233 étapes des dix parcours ont leur place dans l'inventaire (1.7) ; celles qui n'ont pas d'écran le disent (1.8).

| Règle | Source |
|---|---|
| Téléphone d'abord : un écran de téléphone se compose et se relit à 390 px, puis à 360 px sans rien couper | Q-01, charte 09 |
| Un seul point or par vue ; le point du logotype signe l'écran, il ne compte pas | D-072, charte 09 |
| Une information (une date, une heure, qui, combien) est en `encre-2` et jamais sous 13 px ; `encre-3` garde ce qui est absent ou inactif ; le 12 px reste aux capitales espacées, aux compteurs et à la note d'une figure ; contrastes calculés : 4,5:1 pour le texte, 3:1 pour le texte de 24 px et plus, les bordures de contrôle et les icônes | Q-04, D-072, D-155 |
| Le vert nuit structure, le bleu agit, l'or signale. Un bouton principal par écran, et lui seul est bleu : `#353EDE` sous un texte blanc sur fond clair, `#728EFE` sous un texte vert nuit sur le vert nuit. Le bleu ne s'écrit pas, n'est ni un état ni une série ; quand plusieurs réponses se valent, aucune n'est bleue ; le focus au clavier est bleu | D-145, D-146 |
| Sur un écran d'ordinateur, 2 % de bleu au plus, lus au dixième de point, et 1 % d'or au plus ; un e-mail n'a qu'un fond bleu | D-146, D-151 |
| Une page a une hauteur, selon sa nature : 900 px pour une liste ou une vue, 800 px pour un état d'un seul message, 1 300 px pour le fil d'une démarche, un formulaire ou un e-mail, 1 350 px pour un état qui ajoute un bandeau, 1 600 px pour la fiche vue par le recruteur, 1 850 px pour le profil du talent et les écrans qui le montrent, 1 950 px pour la revue de l'import ; une page publique a sa borne, déclarée avec son bloc ; ce qui dépasse se range, rien ne s'empile | D-103, D-152, D-157 à D-163 |
| Le titre d'un écran : 40 px sur 46 quand il dit une chose à faire, 28 px quand il nomme un lieu ; bandeaux et actes en 40 px | D-153, D-164 |
| Le fil d'une démarche se lit en deux moitiés, les échanges à gauche, le dossier à droite ; les rubriques d'une ligne partagent une rangée ; un registre prend les douze colonnes, sa note dessous | D-157, D-158, D-160 |
| Dans un e-mail et au centre de notifications, le papier dit ce qui est arrivé, le vert nuit porte le geste : un sceau quand un geste est attendu, rien que le papier sinon ; sur téléphone, l'e-mail se lit à 390 px dans la messagerie de la personne, son gabarit resserré sans changer sa règle | D-143, D-244 |
| Sur téléphone, le vert nuit tient les deux bords : en haut il dit l'objet (la scène d'un objet ; sur un écran principal, la nuit en tête et la prochaine action), en bas il porte le geste (le socle : les réponses en tuiles ou le bouton principal ; sur un écran principal, les onglets) ; le papier monte en feuille entre les deux, la lettre d'une personne reste la seule feuille blanche | D-177, D-182, D-184 |
| Sur téléphone, un seul fond bleu : le bouton principal du socle, `#728EFE` sous un texte vert nuit ; jamais sur des réponses de même poids ni dans un fil ; 6 % de la vue d'arrivée au plus | D-183 |
| Un écran principal du téléphone porte cinq onglets, dont « Plus » : Accueil, Opportunités, Démarches, Profil et Plus pour le talent ; Accueil, Opportunités, Talents, Démarches et Plus pour l'organisation ; « Plus » ouvre une feuille du bas des autres lieux de l'espace ; un écran de tâche n'en porte pas, il prend son retour en tête | D-204 |
| Un écran de téléphone a une hauteur, comptée en vues de 844 px lues à 390 px : une vue pour un état d'un seul message, une question, une confirmation, une feuille du bas, l'écran de réponse ; deux pour une liste, un accueil, la sollicitation reçue, un formulaire court, un e-mail ; trois pour un fil, une fiche, un formulaire long, la revue de l'import, une liste publique ; quatre pour l'offre qui reprend un avis public ; cinq pour l'accueil public ; ce qui dépasse se range | D-178, D-242, D-243, D-246 |
| Clavier ouvert, le socle se réduit à sa ligne d'action et reste au-dessus du clavier ; un état clavier se dessine par bloc | D-179 |
| Une page publique se lit dans le navigateur du téléphone, sans onglets ni socle d'application ; quand elle a un geste, il se tient juste au-dessus de la barre du navigateur ; une figure publiée a son format pour le téléphone, composé des mêmes données (F-PFL-08) | D-190, D-242 |
| L'institution et l'administration n'ont pas de dessin de téléphone : leur rendu sous 1 024 px (`petitEcran`, le tiroir des filtres) se contrôle à 390 et 360 px, sans débordement, sans coupe, sans cible sous 44 px | D-077, D-245 |
| À l'inscription et à la connexion, une question par écran, des repères fixes, les réponses en tuiles avec l'icône du système ; une note n'y reste que si elle aide à faire le geste | D-127, D-129 |
| Un état se dit par une icône et un mot ; la couleur ne fait que le confirmer | D-072 |
| Une donnée absente s'écrit « non renseigné » ou « pas encore connu », jamais un vide, un zéro ou un refus | RM-01 |
| Une suggestion donne ses raisons et ce qui reste à confirmer, jamais un pourcentage | F-REC-04, F-REC-07 |
| Aucune coordonnée d'un talent sur un écran de recruteur ; aucune liste nominative depuis une vue d'analyse | F-VIS-03, F-INST-08 |
| Organisations, postes, avis, écoles et lieux réels, trouvés par une recherche à chaque bloc et sourcés dans son cahier (D-113) ; les blocs 1 à 7 y sont réalignés depuis le 11 novembre 2026 (D-118, D-119), sur la distribution de la section 1.9. Personnes toujours inventées, sans logo ni personne réelle ; le nom d'un recruteur d'une organisation réelle ne sort pas de son espace (côté talent et dans le prototype : « l'équipe de recrutement de … ») ; ce qui ne peut pas être réel (une publication sur Fabara, une démarche, le vivier, un partenariat) se dit composé, et le SNABE ne paraît que comme partenaire de démonstration, avec la mention « Exemple de démonstration : aucun partenariat n'est conclu ». En ligne pendant le concours, le jeu de démonstration prend les mêmes organisations, chaque page sous la mention « Exemple de démonstration » | F-DEMO-04, F-DEMO-05, D-137 |
| Un ornement qui demande une explication se retire | Leçon du 9 novembre |
| Un écart constaté entre l'App Flow et l'écran se vérifie, se corrige à la racine et s'écrit au registre | Règles du fondateur |

### 1.2 Claude Design

Les écrans se dessinent dans Claude Design, qui vit désormais dans Claude et s'ouvre depuis le volet Artifacts de l'application ou claude.ai/code/artifacts. Deux types servent :

- **Design System** : le système de design Fabara (1.3), unique ; chaque planche l'installe et monte ses vrais composants.
- **Design** : une planche par bloc et par passe (1.4, D-082) : la planche web, puis la planche mobile, nommées « Bloc 1 · Recherche de talents et sollicitation · web » et « … · mobile ». Chaque écran y est un plan de travail. Les pages de la planche suivent les sections du parcours (A, B, C…). Le plan d'entrée, `Main.dc.html`, est le sommaire du bloc : écrans, identifiants, états, avancement.

| Support | Plan de travail |
|---|---|
| Téléphone | 390 × 844 px. Un écran qui défile se dessine sur toute sa hauteur ; sa vue d'arrivée, les 844 premiers pixels avec les barres en place, se relit à part, sans repère sur la planche (D-204) |
| Ordinateur | Page fluide, dessinée à 1 280 px de large, sans largeur fixe. Espace connecté : barre latérale de 240 px, contenu sur douze colonnes. Pages publiques : conteneur de 1 200 px |
| Document | A4, 794 × 1 123 px : modèles de CV, vue imprimable des analyses |
| E-mail | 390 px pour la lecture sur téléphone ; gabarit commun de 600 px ; une seule adresse d'envoi, `notifications@fabara.tech` (D-143) |
| Aperçu de partage | 1 200 × 630 px |

**Nommage.** `<ÉTAPE>-<support>[-<état>].dc.html` : `SOL-06-o.dc.html`, `SOL-06-t.dc.html`, `SOL-06-o-demarche-existante.dc.html`. Le titre du plan reprend l'identifiant, le nom de l'écran, le support et l'état. Un écran qui couvre plusieurs étapes prend l'identifiant de la première ; le sommaire nomme les autres.

**Statique et cliquable (D-076).** Les écrans sont statiques, leurs états côte à côte. Un seul prototype cliquable : le déroulé du concours (bloc 7), monté à partir de copies des écrans validés.

### 1.3 Le système de design Fabara

Construit une fois, avant le premier écran, depuis les sources réelles ; aucune valeur n'est approchée.

| Partie | Contenu | Source |
|---|---|---|
| Livre de marque | Ce qui sert aux écrans : marque, usages du logotype, couleur, typographie, données, icônes, voix, interface, avec les jetons que chaque règle nomme | Charte, chapitres 01 à 09 |
| Jetons | Couleurs, dont le bleu d'action et ses états et les filets sur fond sombre ; styles de texte, espacements, rayons, ombres, hauteur de contrôle, focus, mouvement, grilles, teintes des graphiques | `06_Design/jetons/fabara.json`, mis au format du type |
| Polices | Uncut Sans : les sept fichiers de la fonderie et le complément d'espace fine. Jeu ss04 jamais activé ; chiffres tabulaires dans les tableaux, tuiles, montants et dates | `06_Design/polices/`, D-074, D-075 |
| Ressources | Logotype et symbole dans leurs versions, icône d'application, 36 icônes en 24 et 16 px | `06_Design/logo/`, `06_Design/icones/` |
| Composants | Tableau ci-dessous ; chacun avec ses états, son aperçu vivant et ses règles | Charte, chapitres 06, 09 et 10 |

| Famille | Composants | États |
|---|---|---|
| Actions | Bouton primaire, secondaire, tertiaire, destructif ; bouton icône | Repos, survol, pressé, focus, désactivé, chargement |
| Saisie | Champ de texte, zone de texte, liste, mois et année, « pas encore connu » ; case, bouton radio, interrupteur ; résumé d'erreurs ; confirmation sur place | Vide, focus, rempli, avec aide, erreur, désactivé ; choisi |
| Cartes | Offre vue par le talent, profil vu par un recruteur, démarche, sollicitation à traiter | Survol, focus, pressé ; déjà candidat, clôturée, démarche existante |
| Signes | Étiquettes (compétence, filtre appliqué, filtre à choisir) ; avatars de personne et d'organisation en 28, 36 et 56 px ; badges d'état (organisation, offre, visibilité, repère, issue) ; pastille or ; compteur | — |
| Navigation | En-tête avec le nom de l'espace, sélecteur d'espace, barre d'onglets du téléphone (cinq lieux, dont « Plus », D-204), barre latérale, en-tête d'écran secondaire | Onglet actif ; un ou plusieurs espaces |
| Démarche | Frise des repères, prochaine action, message, événement daté | — |
| Retours | Message bref, chargement, bannière (information, attention, erreur, succès), écran vide, page indisponible, feuille du bas, fenêtre de confirmation | — |
| Données | Bandeau de périmètre, tuile de chiffre clé, barres (zéro, non renseigné, masqué, signal), évolution avec projection, carte de chaleur, niveaux ordonnés, écart besoins–vivier, légende, note de lecture, vue en tableau | Masqué, inconnu, zéro ; projection |
| Coquilles | Téléphone (barre d'état, scène ou nuit en tête, feuille, socle ou onglets ; navigateur pour une page publique), ordinateur (barre latérale, contenu ; rendu sous 1 024 px), page publique (en-tête, pied), e-mail (et sa lecture dans une messagerie de téléphone) | — |

Ces familles sont celles de la construction du système. Le système publié fait foi : il est en version 89 de son artefact (1794857841-c1fc), avec 222 composants et 227 aperçus relus sans défaut, installé à l'identique sur les treize planches web et les douze planches mobiles (D-151, D-249). Depuis la version 51, il n'a changé que par ajouts, prouvés au pixel à chaque sprint de la passe mobile ; une seule fonction ancienne a changé, à la clôture, et seul l'e-mail qu'elle visait a bougé (D-248).

Un écran qui demande un composant absent ne le dessine pas à la main : le composant s'ajoute au système, nommé, avec ses états, puis l'écran l'emploie. Une mesure absente des jetons n'entre pas dans un écran (charte 09). Si la validation de la charte change une couleur ou une règle, le changement passe par les jetons, puis par le système, et se reporte dans les planches.

### 1.4 Supports par espace (D-077)

| Espace | Téléphone | Ordinateur |
|---|---|---|
| Talent | Chaque écran | Accueil, opportunités, éditeur de CV avec son aperçu, fil d'une démarche, profil : les autres écrans en suivent les règles |
| Pages publiques | Chaque écran | Chaque écran |
| Inscription et connexion | Chaque écran | Connexion, création du compte |
| Organisation | Accueil, démarches, fil d'une démarche, fiche d'un profil ; l'invitation reçue, l'affectation d'une démarche (D-206) | Chaque écran |
| Institution | Rendu de contrôle à 390 px, sans dessin dédié | Chaque écran |
| Administration | Rendu de contrôle à 390 px, sans dessin dédié | Chaque écran |
| E-mails | Chaque e-mail, à 390 px | Gabarit commun, à 600 px |

**Le web d'abord (D-082).** Les blocs se dessinent en deux passes. La passe web dessine chaque écran sur son grand support : l'ordinateur pour l'application et les pages publiques, y compris les écrans du talent et de l'inscription que la colonne Ordinateur ne prévoit pas ; 600 px pour chaque e-mail ; le format A4 et l'aperçu de partage inchangés. La passe mobile dessine ensuite, sur d'autres planches, les écrans que la colonne Téléphone prévoit. Le tableau reste la règle du téléphone ; il ne limite plus l'ordinateur.

### 1.5 Les blocs et leur ordre

Une planche par bloc et par passe. La passe web va du bloc 1 au bloc 13, puis la passe mobile reprend les blocs 1, 2, 3, 4, puis 7, le prototype du concours, puis 5 et 8 à 13 (D-082, D-175). L'ordre suit le concours du 27 novembre : le système de design, le bloc pilote (D-079), les écrans du déroulé devant le jury dans l'ordre de ses trois temps (DMO-08 à DMO-10), le prototype, puis le reste. Chaque bloc est validé par le fondateur avant le suivant.

| N° | Bloc | Parcours | Supports | Écrans | Plans web | Plans mobiles | Plans mobiles dessinés |
|---|---|---|---|---|---|---|---|
| 0 | Système de design Fabara | — | — | — | — | — | — |
| 1 | Recherche de talents et sollicitation (pilote) | 04, 06, 07 | Ordinateur, téléphone | 16 | 30 | 8 | 12 |
| 2 | Premiers pas, profil et visibilité | 01, 02, 09 | Téléphone, ordinateur | 20 | 38 | 20 | 31 |
| 3 | Modèles de CV et gabarits de portfolio | 02, 09 | A4, téléphone, ordinateur | 8 | 15 | 5 | 6 |
| 4 | CV et portfolio | 02 | Téléphone, ordinateur | 14 | 30 | 14 | 25 |
| 5 | Démarches | 03, 05 | Téléphone, ordinateur | 17 | 32 | 13 | 32 |
| 6 | Espace institution | 07 | Ordinateur | 16 | 23 | 0 | 0 |
| 7 | Prototype du concours | 10 | Téléphone, ordinateur | 1 | 6 | 1 | 35 |
| 8 | Opportunités et candidature | 02, 03 | Téléphone, ordinateur | 12 | 27 | 12 | 27 |
| 9 | Espace organisation | 06, 07 | Ordinateur, téléphone | 23 | 44 | 3 | 6 |
| 10 | Inscription et compte | 01, 08 | Téléphone, ordinateur | 14 | 26 | 13 | 26 |
| 11 | Pages publiques | 01, 09 | Téléphone, ordinateur | 10 | 17 | 10 | 19 |
| 12 | Administration et données de démonstration | 01, 08, 10 | Ordinateur | 23 | 34 | 1 | 1 |
| 13 | Notifications et e-mails | 01 à 09 | Téléphone, 600 px | 28 | 36 | 28 | 36 |
| | **Total** | | | **202** | **358** | **128** | **256** |

Les plans mobiles prévus comptent un plan par écran marqué T (1.7) ; les plans dessinés y ajoutent les états redessinés sur téléphone, et se comptent sur la planche mobile qui les dessine : l'affectation d'une démarche (DEM-19, bloc 5) sur celle du bloc 9 (D-206), la page publiée d'une organisation (ORG-06, bloc 9) sur celle du bloc 11 (D-229, D-242). Le bloc 7 compte vingt-neuf scènes, quatre états du point d'entrée et deux états ajoutés, hors de ses vingt-sept copies ; le bloc 6 n'a pas de planche de téléphone, son rendu sous 1 024 px est contrôlé (D-245).

Après le bloc 13, les maquettes provisoires de la charte (chapitres 08 à 11) ont été remplacées par des découpes des vrais écrans, et la charte recomposée en version 3 (D-170 à D-172). Son chapitre 10 garde sa page de principes et montre, depuis la clôture de la passe mobile, de vrais écrans de téléphone découpés dans les planches validées (D-249).

Le bloc 3 commence par les modèles de CV que le TRD reprend de Fabara CV avec son moteur de rendu (TRD 10 et 16) : on les inventorie en lecture seule, on fixe ceux que Fabara garde et on dessine ce qui manque. Seuls ces modèles sont lus ; la charte de Fabara CV reste hors de portée (D-068). Les gabarits de réalisation du portfolio et la page publiée se dessinent à neuf.

### 1.6 Méthode d'un bloc

1. **Préparer.** Relire le parcours du bloc ; fixer les contenus de chaque écran depuis la distribution (1.9) ; chercher les organisations, postes, avis et lieux réels et les sourcer dans le cahier (D-113) ; inventer et vérifier un par un les noms de personnes nouveaux (DMO-02).
2. **Dessiner.** Créer la planche, installer le système de design, écrire les plans de travail un à un, chacun depuis les composants.
3. **Relire en machine.** Rendre chaque plan à taille réelle et mesurer : débordements, plus petit texte, contrastes, nombre de points or, hauteur de chaque plan contre sa borne, parts de bleu et d'or ; sur téléphone (passe mobile, et rendu de contrôle de l'institution et de l'administration), débordement à 390 puis 360 px et cibles d'au moins 44 px ; contrôler les règles de 1.1 écran par écran. Le fondateur exige cette relecture ; sa faisabilité se prouve sur le pilote. Si elle ne peut pas tourner, on le dit et on cherche comment la faire tourner.
4. **Présenter.** Le lien de la planche, ce qui a été vérifié et ce qui ne l'a pas été, les écarts constatés avec l'App Flow.
5. **Corriger et valider.** Les corrections du fondateur passent dans la planche ; celles qui valent au-delà du bloc vont dans `tasks/lessons.md`. Le suivi se coche (1.10).

### 1.7 Inventaire

La colonne Supports dit où l'écran existe (1.4). Passe web : un plan sur le grand support (O pour un écran marqué T ou O, 600 pour un e-mail, A4, Partage), plus un par état ajouté, dessiné là. Passe mobile : un plan par écran marqué T ; un état ne s'y redessine que si sa disposition change sur téléphone (D-082). Le sort de chaque plan web sur téléphone (redessiné, rangé ou laissé sur l'ordinateur) s'écrit dans le cahier mobile de son bloc, et le sommaire de chaque planche mobile le dit. T : téléphone ; O : ordinateur ; A4 : document ; 600 : gabarit d'e-mail ; Partage : aperçu de partage.

#### Bloc 1 — Recherche de talents et sollicitation (pilote)

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Talents : recherche et résultats | SOL-01, SOL-02, SOL-03, INST-20 | O | chargement ; organisation non confirmée |
| Aucun résultat | SOL-04 | O | — |
| Profils suggérés pour une offre | SOL-05, ORG-27 | O | — |
| Fiche profil | SOL-06, SOL-08 | O, T | démarche déjà en cours |
| Sélections | SOL-07 | O | ajout à une sélection ; sélection vide |
| Opportunité de la sollicitation | SOL-09 | O | nouveau besoin décrit |
| Rédaction | SOL-10 | O | champs à compléter ; organisation publique, rappel de la procédure |
| Aperçu avant envoi | SOL-11 | O | envoi en cours |
| Sollicitation envoyée | SOL-12, SOL-13 | O | limite du jour atteinte ; refus déjà reçu pour cette opportunité |
| Sollicitation reçue | SOL-14, SOL-20 | T | rappel sans réponse |
| Répondre | SOL-15 | T | — |
| Intéressé | SOL-16 | T | — |
| J'ai une question | SOL-17 | T | — |
| Pas intéressé | SOL-18 | T | — |
| Disponible plus tard | SOL-19 | T | mise à jour de la disponibilité proposée |
| Bloquer ou signaler | SOL-21 | T | signalement envoyé |

#### Bloc 2 — Premiers pas, profil et visibilité

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Premier pas : importer | INS-08, PRO-01, PRO-02 | T | lecture du CV en cours ; récupération LinkedIn en cours ; lien LinkedIn invalide |
| Import, échec | PRO-03 | T | — |
| Revue des informations lues | PRO-04 | T | élément incertain à compléter |
| Revue, profil déjà rempli | PRO-05 | T | — |
| Confirmation et suite | PRO-06, PRO-07 | T | — |
| Accueil du talent | INS-09, PRO-16, PRO-17, PUB-17 | T, O | nouveau compte, profil privé ; proposition d'installation |
| Profil | PRO-08 | T, O | profil vide |
| Formation | PRO-09 | T | dates incohérentes ; diplôme obtenu |
| Bourses | PRO-10 | T | passage à « ancien boursier » |
| Compétences | PRO-11 | T | terme proposé en attente ; illustration choisie |
| Expérience ou réalisation | PRO-12 | T | projet collectif, contribution ; hors connexion |
| Langues et certifications | PRO-13 | T | — |
| Situation actuelle | PRO-14 | T | — |
| Préférences et disponibilité | PRO-15 | T | disponibilité confirmée |
| Actualisation | PRO-16 | T | — |
| Visibilité : ce que voit un recruteur | PRO-34 | T | profil visible |
| Rubriques visibles | PRO-35 | T | — |
| Activation | PRO-36 | T | visibilité activée |
| Organisations bloquées | PRO-37 | T | aucune organisation bloquée |
| Retrait de la visibilité | PRO-38 | T | — |

#### Bloc 3 — Modèles de CV et gabarits de portfolio

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Modèle de CV Repère, par défaut | PRO-18, PRO-21 | A4 | en anglais ; deuxième page |
| Modèle de CV Direction | PRO-21 | A4 | en anglais ; deuxième page |
| Modèle de CV Institutionnel | PRO-21 | A4 | en anglais ; deuxième page |
| Portfolio publié | PUB-11, PUB-12, PRO-30 | T, O | sans photo |
| Réalisation : projet technique | PRO-28 | T, O | — |
| Réalisation : étude | PRO-28 | T | — |
| Réalisation : recherche | PRO-28 | T | — |
| Réalisation : terrain | PRO-28 | T | — |

Trois modèles de CV, fixés après l'inventaire de ceux que reprend le TRD (D-091) : Repère, par défaut, Direction et Institutionnel. Un modèle de CV est le document du talent : il prend les données du profil et les règles d'écriture de Fabara, pas son identité. Les quatre gabarits de réalisation sont ceux que nomme PRO-28.

#### Bloc 4 — CV et portfolio

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Mes CV | PRO-18 | T | aucun CV ; nouveau CV ; duplication |
| Éditeur de CV | PRO-19 | T, O | aperçu sur téléphone ; recadrage de la photo ; rubrique personnalisée |
| Aide à la rédaction | PRO-20 | T | proposition en cours ; limite d'usage atteinte |
| Mise en forme | PRO-21 | T | — |
| Report vers le profil | PRO-22 | T | — |
| Mise à jour depuis le profil | PRO-23 | T | version personnalisée à garder |
| Export | PRO-24, PRO-39 | T | export en cours ; proposition d'activer la visibilité |
| Historique des versions | PRO-25 | T | — |
| Portfolio, brouillon | PRO-27, PRO-32 | T | portfolio vide ; modifications non publiées |
| Réalisation du portfolio | PRO-28 | T | choix du gabarit |
| En-tête du portfolio | PRO-29 | T | — |
| Aperçu du portfolio | PRO-30 | T | aperçu ordinateur |
| Publication | PRO-31 | T | portfolio publié |
| Dépublication | PRO-33 | T | — |

#### Bloc 5 — Démarches

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Démarches du talent | DEM-01, CAN-21 | T | aucune démarche ; démarches clôturées |
| Démarches de l'organisation | DEM-02, DEM-20 | O, T | vue par repère pour une opportunité ; candidature externe déclarée ; aucune démarche |
| Fil de la démarche, talent | DEM-03, DEM-04, DEM-08, DEM-09 | T, O | prochaine action à vous ; nouveau message |
| Fil de la démarche, organisation | DEM-03, DEM-07 | O, T | notes internes ; démarche à réattribuer |
| Partage d'un document | DEM-05 | T | — |
| Partager mes coordonnées | DEM-06 | T | coordonnées partagées |
| Prochaine action | DEM-09 | O | — |
| Entretien, enregistrement | DEM-10 | O | — |
| Entretien, côté talent | DEM-10 | T | autre moment demandé ; rappel la veille |
| Proposition, enregistrement | DEM-11 | O | — |
| Proposition reçue | DEM-11, DEM-12 | T | proposition acceptée |
| Prise de fonction | DEM-13 | T, O | issue à clarifier |
| Clôture par l'organisation | DEM-14 | O | — |
| Retrait de candidature | DEM-15 | T | — |
| Clôture par le talent | DEM-16 | T | — |
| Démarche clôturée et réouverture | DEM-17, DEM-18 | T, O | démarche rouverte |
| Affectation | DEM-19 | O, T | — |

#### Bloc 6 — Espace institution

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Vue d'ensemble | INST-01, INST-02, INST-04 | O | chargement ; lecture par secteur |
| Filtres | INST-03, INST-08 | O | — |
| Compétences et parcours | INST-05 | O | — |
| Disponibilités à venir | INST-06 | O | — |
| Besoins publiés et vivier | INST-07 | O | — |
| Qualité des données | INST-09 | O | — |
| Suites professionnelles | INST-10 | O | — |
| Définition d'un indicateur | INST-11 | O | — |
| Masqué, inconnu et zéro | INST-12 | O | — |
| Pas de liste nominative | INST-13 | O | membre aussi recruteur |
| Assistant | INST-14 | O | assistant indisponible |
| Question et réponse | INST-15, INST-16 | O | réponse en cours ; projection ; requête consultable |
| Question qui viserait des personnes | INST-17 | O | — |
| Historique des questions | INST-18 | O | — |
| Vue imprimable | INST-19 | A4 | — |
| Analyses fermées | INST-23 | O | — |

#### Bloc 7 — Prototype du concours

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Déroulé du concours en trois temps | DMO-08, DMO-09, DMO-10, DMO-11 | T, O | proposition d'activer la visibilité après l'export, pour Aminata (PRO-39) ; fil de la démarche côté organisation, le 10 novembre (DEM-07) ; point d'entrée après le temps 1, après le temps 2 et à la fin (version 2) |

Le prototype relie des copies des écrans validés des blocs 1 à 6, non comptées : la talent sur téléphone, l'organisation et l'institution sur ordinateur. Les plans comptés sont ses points d'entrée et ses états ajoutés : sur ordinateur, le point d'entrée en quatre états (avant le temps 1, après le temps 1, après le temps 2, la fin) et les deux états ajoutés ; sur téléphone, le point d'entrée. Avec le web d'abord (D-082), il se monte sur les écrans web ; le talent y passe sur téléphone si ses écrans mobiles sont dessinés avant le 27 novembre.

Le montage (D-106) : chaque étape est une scène qui monte la copie intacte d'un plan validé et pose une zone cliquable sur la cible du geste ; la planche s'ouvre en prototype sur son point d'entrée, qui nomme les trois temps. Les deux états ajoutés comblent les moments du déroulé sans écran validé ; ils se dessinent dans la planche du bloc 7, sans texte nouveau, et ne changent aucune planche validée. Version 2 (D-108, validée en D-109) : chaque scène est un plan de salle fixe, 16:9, que le mode Play réduit pour tenir dans la fenêtre ; l'écran du produit y défile à sa largeur de conception, et une colonne à sa droite dit le temps, la personne, sa ville et le jour, la piste des étapes, « Étape précédente » et « Suivant » ; le point d'entrée prolonge le bandeau dans le temps qui vient et dit le résultat des temps vus. Chemin, plan par plan : `06_Design_atelier/planches/bloc7_web/CHEMIN.md` ; stratégie : `bloc7_web/V2_STRATEGIE.md`.

#### Bloc 8 — Opportunités et candidature

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Opportunités pour vous | CAN-01 | T | aucune suggestion, profil à compléter |
| Recherche et résultats | CAN-02, CAN-04 | T, O | chargement |
| Filtres | CAN-03 | T | — |
| Aucun résultat | CAN-05 | T | — |
| Fiche d'offre | CAN-06, CAN-07, CAN-08, CAN-18, CAN-20, CAN-22, CAN-23 | T, O | procédure publique ; déjà candidat ; procédure externe ; offre modifiée après candidature ; offre clôturée ; e-mail à vérifier |
| Candidature : vérifier l'envoi | CAN-09, CAN-10, CAN-11, CAN-12, CAN-13 | T | aucun CV, création d'un geste ; pièce demandée manquante ; envoi en cours ; échec de l'envoi |
| Choix du CV | CAN-09 | T | — |
| Ajout d'un document | CAN-10 | T | — |
| Candidature transmise | CAN-14 | T | — |
| Adapter mon CV | CAN-15, PRO-26 | T | adaptation en cours |
| Propositions d'adaptation | CAN-16, CAN-17 | T | compétence demandée absente ; limite d'usage atteinte |
| Avez-vous déposé votre candidature ? | CAN-19 | T | — |

#### Bloc 9 — Espace organisation

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Créer ou rejoindre | ORG-01 | O | organisation trouvée, demander à rejoindre ; demande envoyée |
| Informations de départ | ORG-02 | O | — |
| Accueil de l'organisation | ORG-28, ORG-03, ORG-09 | O, T | brouillon ; en examen |
| Indicateurs de son activité | ORG-29 | O | — |
| Page de profil, édition | ORG-04 | O | organisme public, rattachement |
| Aperçu de la page | ORG-05, ORG-06 | O, T | aperçu téléphone ; page publiée |
| Demande de confirmation | ORG-07, ORG-08 | O | code envoyé à l'adresse de l'organisation ; sans adresse au nom de l'organisation |
| Complément demandé | ORG-10 | O | — |
| Décision | ORG-11 | O | refusée, motif |
| Membres | ORG-12, INST-21 | O | inviter un membre ; rôle analyste |
| Invitation reçue | ORG-13 | T, O | invitation expirée |
| Demandes à rejoindre | ORG-14 | O | — |
| Rôles et retrait | ORG-15 | O | — |
| Droits effectifs | ORG-16 | O | — |
| Responsables | ORG-17 | O | — |
| Opportunités de l'organisation | ORG-18, ORG-26 | O | aucune offre ; besoin non publié |
| Aide à la rédaction d'une offre | ORG-19 | O | proposition en cours |
| Contenu de l'offre | ORG-20, ORG-21 | O | opportunité publique |
| Aperçu de l'offre | ORG-22 | O | — |
| Publication | ORG-23 | O | champs manquants ; organisation non confirmée |
| Modification d'une offre ouverte | ORG-24 | O | — |
| Clôture | ORG-25 | O | clôturée à l'échéance |
| Services | ORG-30, INST-22 | O | institution, service en préparation |

#### Bloc 10 — Inscription et compte

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Situation | INS-02 | T | — |
| Pays de formation | INS-03 | T | — |
| Périmètre actuel | INS-04 | T | — |
| Création du compte | INS-05, INS-11 | T, O | représentant d'organisation ; erreur de saisie |
| Vérification de l'e-mail | INS-06, INS-12 | T | code erroné ; code renvoyé |
| Suite du représentant | INS-13 | T | — |
| Invitation d'une institution | INS-22 | T | — |
| Mise en place de la double vérification | INS-23 | T | code par e-mail |
| Acceptation de l'invitation | INS-24 | O | — |
| Connexion | INS-15, INS-25 | T, O | code par e-mail ; identifiants erronés |
| Double vérification à la connexion | INS-16 | T | — |
| Mot de passe oublié | INS-17 | T | e-mail envoyé ; nouveau mot de passe |
| Paramètres du compte | INS-18, ADM-19 | T, O | préférences d'e-mail ; accès d'assistance autorisé |
| Suppression du compte | INS-19 | T | seul responsable d'une organisation |

INS-07 et INS-14 sont retirées : la contribution aux statistiques n'est plus un écran de l'inscription (D-129), et un compte d'organisation n'ajoute pas un profil de talent (D-126). L'utilisateur autorise l'accès d'assistance depuis ses paramètres : c'est l'état « accès d'assistance autorisé » de l'écran « Paramètres du compte » (INS-18, ADM-19) ; le canal par lequel il demande de l'aide n'a pas d'écran (écart E-04 du schéma du backend, reporté selon D-220).

#### Bloc 11 — Pages publiques

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Accueil | PUB-01, PUB-02, PUB-03, PUB-04, INS-01, INS-10, INS-20 | T, O | sans offre ouverte |
| Liste des offres | PUB-05 | T, O | aucun résultat |
| Fiche d'offre publique | PUB-06, PUB-07 | T, O | procédure publique ; candidater sans compte |
| Partager une offre | PUB-08 | T, Partage | — |
| Offre clôturée | PUB-09 | T | — |
| Page d'une organisation | PUB-10 | T, O | — |
| Signaler | PUB-13 | T | signalement envoyé |
| Devenir partenaire | PUB-14 | T, O | demande envoyée |
| Pages légales | PUB-15 | T, O | — |
| Page indisponible | PUB-18 | T, O | — |

#### Bloc 12 — Administration et données de démonstration

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Tableau de bord | ADM-01 | O | aucune file en attente |
| File de confirmation | ADM-02 | O | nom proche signalé |
| Examen d'une demande | ADM-03 | O | — |
| Décision de confirmation | ADM-04 | O | complément demandé ; refus motivé |
| Demandes de partenariat | ADM-05 | O | — |
| Fiche de partenariat | ADM-06, INS-21 | O | reprise d'un espace existant |
| Configuration des services | ADM-07 | O | ensemble préconfiguré ; organisation privée, analyses refusées |
| Invitation du responsable | ADM-08 | O | — |
| Relecture des effets | ADM-09 | O | incohérence signalée |
| Activation | ADM-10 | O | à une date convenue |
| Évolutions du partenariat | ADM-11 | O | — |
| Signalements | ADM-12 | O | — |
| Décision sur un signalement | ADM-13 | O | — |
| Suspension d'une organisation | ADM-14 | O | — |
| Termes proposés | ADM-15 | O | — |
| Secteurs | ADM-16 | O | — |
| Pays de formation | ADM-17 | O | — |
| Journal | ADM-18 | O | — |
| Accès d'assistance | ADM-19 | O | — |
| Remplacement d'un responsable | ADM-20 | O | — |
| Données de démonstration | ADM-21, DMO-04, DMO-05, DMO-13 | O | génération en cours ; suppression et contrôle final |
| Rôles internes | ADM-22 | O | — |
| Démarche retirée avec une offre du jeu de démonstration | DMO-14 | T | — |

#### Bloc 13 — Notifications et e-mails

| Écran | Étapes | Supports | États ajoutés |
|---|---|---|---|
| Centre de notifications | F-NOT-01 à 05 | T, O | aucune notification |
| Gabarit des e-mails | F-NOT-01 | 600, T | — |
| Code de vérification | INS-06, INS-12 | T | — |
| Code de connexion | INS-15 | T | — |
| Nouveau mot de passe | INS-17 | T | — |
| Bienvenue | INS-09 | T | — |
| Alerte de sécurité | INS-18 | T | mot de passe changé ; nouvel appareil |
| Demande de partenariat reçue | INS-20, PUB-14 | T | — |
| Invitation du responsable d'une institution | INS-22, ADM-08 | T | — |
| Invitation à rejoindre une organisation | ORG-12, ORG-13 | T | — |
| Demande à rejoindre | ORG-14 | T | — |
| Invitation à actualiser | PRO-16 | T | — |
| Candidature transmise | CAN-14 | T | — |
| Nouvelle candidature | CAN-14 | T | — |
| Offre clôturée | CAN-23 | T | — |
| Nouvelle sollicitation | SOL-12, SOL-14 | T | — |
| Rappel de sollicitation | SOL-20 | T | — |
| Réponse à une sollicitation | SOL-15 | T | — |
| Nouveaux messages | DEM-04 | T | — |
| Avancée d'une démarche | DEM-08, DEM-11, DEM-14 | T | proposition reçue ; démarche clôturée |
| Candidature retirée ou démarche close par le talent | DEM-15, DEM-16 | T | — |
| Rappel d'entretien | DEM-10 | T | — |
| Prise de fonction | DEM-13 | T | — |
| Résultat de la confirmation | ORG-11, ADM-04 | T | refusée |
| Complément demandé | ORG-10 | T | — |
| Service activé, modifié ou expiré | ORG-30, INST-22, INST-23, ADM-10 | T | expiré |
| Suspension | ADM-14 | T | — |
| Nouvelle demande à traiter | ADM-01 | T | signalement |

### 1.8 Étapes sans écran

| Étape | Pourquoi | Où elle se traite |
|---|---|---|
| PUB-16 | Indexation par les moteurs de recherche | Données structurées des pages d'offre et d'organisation, au développement |
| DMO-01, DMO-02, DMO-03 | Composition, vraisemblance et adresses du jeu de démonstration | Script de démonstration ; ses noms suivent la distribution (1.9) |
| DMO-06 | Comptes prêts à l'emploi | Accès conservés hors des documents |
| DMO-07 | CV d'exemple à importer | Fichier préparé avec le jeu de démonstration |
| DMO-12 | Plan de secours | Vidéo et partage de connexion, préparés pour le concours |

La mention « Exemple de démonstration » des pages publiques pendant le concours n'a pas d'écran au bloc 11 : elle se règle sur l'écran des données de démonstration (ADM-21, D-137).

### 1.9 Distribution, sur données réelles

Les écrans racontent une même histoire, celle du concours, sur des organisations, des écoles, des postes et des avis réels (D-113), les blocs 1 à 7 compris depuis leur réalignement (D-118, D-119 ; lots 1 à 5, D-121, D-123, D-125, D-128 et le lot 5). Le détail, avec ses sources, est dans `06_Design_atelier/planches/REALIGNEMENT/DISTRIBUTION.md` et dans le cahier de chaque bloc ; la version fictive de chaque cahier est gardée dans son dossier `V_FICTIVE/`. Les personnes sont inventées et vérifiées avant le premier bloc qui les emploie (DMO-02) ; organisations et personnes portent des initiales, jamais un logo ; la photo d'un talent ne paraît que sur son CV et son portfolio.

| Rôle | Nom | Dans les écrans |
|---|---|---|
| Talent de la démonstration | Aminata Kaba, boursière, bac sciences expérimentales à Conakry en 2022 ; cinquième année à l'École nationale de commerce et de gestion (ENCG) de Settat, spécialité gestion financière et comptable, diplôme en juin 2027 ; projet d'école « Le crédit aux commerçantes » (120 prêts d'une microfinance de Conakry, non nommée) ; stage en agence bancaire à Settat, juillet et août 2025 ; cherche un premier emploi en Guinée dès juillet 2027 (la décision de fin de parcours, PRD 1.2). Sa démarche avec BSIC Guinée va jusqu'à sa prise de fonction, sans candidature : CV partagé le 13 novembre 2026, entretien le 19, proposition le 6 juillet 2027, acceptée le 8, prise de fonction le lundi 2 août à Conakry | Import, CV, visibilité, sollicitation reçue, démarches (DMO-08, DMO-09 ; blocs 1 à 5, 7) |
| Son ancien CV | Un PDF d'une page ; ses deux corrections à l'import : l'accroche, périmée, et la fin du stage, mal lue ; la scène du bloc 2 se passe le 2 novembre 2026 à Settat | Premiers pas, profil, visibilité (bloc 2) |
| Ancien boursier en poste à l'étranger | Ousmane Sagno, master spécialisé monnaie, finance et banque de la faculté de Rabat-Agdal (2022), analyste risque crédit PME chez Attijariwafa bank à Casablanca ; son étude des retards de remboursement des PME ; prêt à rentrer en janvier 2028 (persona Mamadou) | Recherche (bloc 1) ; CV Direction, réalisation (bloc 3) ; sollicitation restée sans réponse, démarche de Rio Tinto Simfer arrêtée puis reprise (bloc 5) |
| Boursière qui cherche un stage | Djénabou Haba, master comptabilité, contrôle et audit de la faculté de Marrakech, fin en septembre 2027 ; stage de six mois dès février 2027 ; son mémoire sur le mobile money et l'épargne des ménages (persona Aïssatou) | Recherche (bloc 1) ; réalisation (bloc 3) ; stage chez BSIC Guinée à l'issue à clarifier, stage à la mine de Siguiri décliné (bloc 5) |
| Ancienne boursière | Mariama Kourouma, ingénieure en génie civil (École Mohammadia d'ingénieurs, 2019), chez Novec à Rabat ; son CV Institutionnel pour l'avis d'Électricité de Guinée du 14 mai 2026 ; proposition de visibilité le 20 mai 2026 | CV (blocs 3 et 4) ; bloc 8 |
| Banque de la démonstration | BSIC Guinée, Conakry, et son recrutement réel de jeunes diplômés du 26 mars 2026 ; offre composée « Analyste crédit », publiée sur Fabara le 4 novembre 2026, démarrage souhaité en mai 2027 (persona Fatoumata) ; « Responsable conformité et lutte anti-blanchiment », publiée le 21 octobre ; stage en audit et contrôle, non publié. Dans son espace : Kadiatou Lamah, chargée du recrutement ; Fodé Djiré, analyste crédit principal ; Alpha Yansané, chargé des stages, parti le 29 janvier 2027. Côté talent et dans le prototype : « l'équipe de recrutement de BSIC Guinée » | Recherche, sollicitation, démarche (DMO-09), offre mal couverte (DMO-10) ; démarches, entretien, notes internes, réattribution (bloc 5) |
| Autres talents des démarches | Nantou Fofana, ancienne boursière (ENCG d'Agadir, audit), candidature déclarée à l'UAGCP ; Kankou Tounkara, analyste financière à Casablanca (ENCG de Casablanca), candidate le 19 novembre 2026 au soir ; Ibrahima Kaloga, licence d'économie et gestion à Fès, candidate le 5 novembre puis se retire ; Moussa Tolno, ingénieur des mines à la CBG, non retenu le 18 novembre | Démarches (bloc 5) |
| Autres employeurs | Rio Tinto Simfer (« Simfer » dans la barre latérale ; Nènè Guilavogui dans son espace) ; Société AngloGold Ashanti de Guinée, mine de Siguiri (Fanta Touré) ; Coris Bank International Guinée (« Coris Bank Guinée » ; Lansana Onivogui), en attente de confirmation puis confirmée | Démarches, page d'organisation, confirmation (blocs 1, 2, 5) |
| Employeur public | L'UAGCP, unité d'appui à la gestion et à la coordination des programmes du ministère de la Santé, et son avis réel du 9 novembre 2026 (chef du département audit interne, dépôt jusqu'au 25 novembre 2026 à 12 h) ; Kéfing Diakité dans son espace | Procédure publique (blocs 1 et 5) |
| Institution de la démonstration | Le SNABE, Service national des bourses extérieures, partenaire de démonstration (« Exemple de démonstration : aucun partenariat n'est conclu ») ; analyste : Aïcha Delamou ; responsable, aussi analyste et recruteur : Saliou Monémou. Partenariat composé du 2 novembre 2026 au 1er novembre 2027 pour les analyses, jusqu'au 31 décembre 2027 pour le recrutement ; scène du mardi 24 novembre 2026 ; la question du jury : « Combien de talents de la finance seront disponibles l'an prochain ? », 22 profils | Espace institution (bloc 6), temps 3 du prototype (bloc 7) ; blocs 9 et 10 |
| Bloc 8, sur données réelles (D-113) | Guicopres BTP, offre « Ingénieur génie civil, conducteur de travaux » à Conakry ; Sogea-Satom (ingénieur études de prix) et Simfer (routes et ponts, Canga) dans les listes ; avis d'Électricité de Guinée du 14 mai 2026 (centrale thermique de Kankan) comme procédure publique. Les mêmes personnes, d'autres métiers : Tenin Bérété, ingénieure en génie civil chez TGCC à Casablanca (École Hassania des travaux publics) ; Moussa Tolno, ingénieur des mines à la Compagnie des bauxites de Guinée, Sangarédi ; Abdoulaye Soumaoro, diplômé en génie civil de la Faculté des sciences et techniques de Fès ; Mariama Kourouma, scènes de mai 2026. Écarts avec les blocs 1 à 7 listés dans le cahier du bloc 8 | Opportunités et candidature (bloc 8) |
| Bloc 9, espace organisation | Guicopres BTP crée son espace, se fait confirmer et rédige l'offre du bloc 8 : Makalé Sovogui, chargée du recrutement, responsable et recruteuse ; Sidiki Kolié, conducteur de travaux principal ; Facinet Loua, ingénieur des travaux publics ; Djénéba Millimono, assistante de direction, dont l'invitation expire. Moriba Gbamou, chargé du recrutement de l'unité de gestion du PDRI-RHFG phase 2, pour l'organisme public et son avis ; Yaya Mansaré, responsable de production de Twyford International (Guinea) à Kindia, pour l'organisation refusée ; Saliou Monémou et Aïcha Delamou pour le SNABE | Espace organisation (bloc 9) ; blocs 10, 12 et 13 |
| Bloc 10, inscription et compte | Aminata Kaba ouvre son compte ; Aïssata Diakhaby, ancienne boursière, docteure en pharmacie (FMP de Rabat, 2025) ; Mory Sangaré, ancien boursier, docteur en médecine (FMP de Casablanca, 2022) ; Saran Cissé, boursière, en master de biotechnologie médicale (FMP de Rabat) ; Noël Koïvogui, ancien boursier, ingénieur en génie civil (ENSA d'Al Hoceïma, 2021). Côté organisations : Makalé Sovogui, Saliou Monémou, Aïcha Delamou et Moriba Gbamou | Inscription, connexion, paramètres, suppression (bloc 10) |
| Bloc 11, pages publiques | La fiche publique est l'offre de Guicopres BTP (bloc 8) ; la procédure publique, l'avis de l'IST de Mamou pour un statisticien ; l'offre clôturée, l'avis d'août de l'unité de gestion du PDRI-RHFG 2 pour un ingénieur agronome ; la page d'organisation et son signalement, BSIC Guinée ; la demande de partenariat, Mafoudia Kéita, chargée d'études au MESRSI ; dans les listes, l'UAGCP, CRS, BSIC Guinée, Simfer et Sogea-Satom | Pages publiques (bloc 11) |
| Bloc 12, administration | Hawa Soumah, administratrice de Fabara, seule au lancement ; les confirmations de Coris Bank Guinée (Lansana Onivogui), de Guicopres BTP et de Twyford vues de l'autre côté ; Sékouba Maomou (Groupe Guicopres, nom proche) et Odette Zogbélémou (SOGUIPAH, à Diécké) dans la file ; le partenariat composé du SNABE ; le signalement d'Ibrahima Kaloga et la suspension de Sabou Négoce, seule organisation inventée ; Mabinty Daffé, qui remplace Fanta Touré à la Société AngloGold Ashanti de Guinée ; Sona Bangoura, inscrite pendant le concours (DMO-14) | Administration et données de démonstration (bloc 12) |
| Bloc 13, notifications et e-mails | Aucun nom nouveau : le centre de notifications d'Aminata Kaba le mardi 17 novembre 2026 à Settat, et 33 e-mails, chacun à la personne et à l'heure du bloc qui vit l'événement | Notifications et e-mails (bloc 13) |
| Grands secteurs | Huit secteurs : mines, énergie, infrastructures (eau comprise), agriculture, santé, numérique, finance, industrie (QO-16 tranchée, D-101) | Filtres, analyses, offres |
| Vivier composé | 152 profils au 24 novembre 2026, posés en tables dans `06_Design_atelier/planches/bloc6_web/vivier.py`, qui vérifie leur cohérence avec les blocs 1 à 5 et calcule le masquage ; la finance est le secteur le plus disponible en 2027 ; Fabara ouvert aux talents le lundi 4 mai 2026 (D-119) ; les offres des besoins publiés, composées sur des organisations réelles (BSIC Guinée, UbiPharm Guinée, Société des eaux de Guinée, Société AngloGold Ashanti de Guinée, TotalEnergies Marketing Guinée) et deux avis publics réels (PDRI-RHFG 2, IST de Mamou) | Espace institution (bloc 6), données de démonstration |

Si la liste des secteurs change (F-INST-14 la laisse configurable), seules les données des écrans changent.

Sur téléphone, l'heure de la barre d'état est celle de la scène, dans la ville de la personne ; quand le cahier web ne la donne pas, le cahier mobile la compose et le dit (D-189, D-207).

### 1.10 Suivi

Un tableau dans `tasks/todo.md`, une ligne par bloc : écrans, plans web et mobiles prévus, dessinés, relus en machine, validés par le fondateur.

### 1.11 Points retenus à la validation (D-080)

- L'ordre des blocs (1.5) et leur découpage.
- Les modèles de CV repris de Fabara CV, inventoriés au bloc 3, selon le TRD (sections 10 et 16) ; le nombre de modèles fixé après cet inventaire.
- La largeur de dessin de l'ordinateur : 1 280 px.
- La distribution fictive reprise de la charte (1.9), remplacée depuis par la distribution réelle (D-113, D-118).

### 1.12 La passe mobile

Ouverte le 13 novembre 2026 (D-175), close le 16 novembre (D-249). Chaque planche mobile lit les textes du cahier web de son bloc, mot pour mot ; son cahier mobile (`06_Design_atelier/planches/blocN_mobile/TEXTES.md`) n'écrit que ce qui n'existe que sur téléphone : la nature et la borne de chaque écran, l'heure de la barre d'état, une variante courte avec son motif, un texte neuf, ce qui se range. Chaque direction a été choisie par le fondateur sur des esquisses au texte réel, chaque planche validée par lui, souvent en version 2.

| Bloc | Planche mobile | Direction | Décisions |
|---|---|---|---|
| 1 | https://claude.ai/artifact/DwNo9WUJnf8LmWByEyPjGw | Les deux bords ; la lettre lue comme un message, la réponse écrite comme une lettre, le choix fait en une ligne, le fil en conversation | D-177, D-182 |
| 2 | https://claude.ai/artifact/MEuV6APRzx4EB6YmW1okhj | La nuit en tête d'un écran principal ; la date d'abord dans la revue de l'import ; chaque choix en une ligne ; le temps sur une ligne, le document lu tel qu'il est, la preuve sous chaque compétence | D-184, D-186 |
| 3 | https://claude.ai/artifact/BNoozZbvzsDpJdzqzTXLUv | La figure en tête ; une page publique se lit dans le navigateur, sans geste ; les figures des talents composées pour le téléphone | D-190 |
| 4 | https://claude.ai/artifact/4EqRFkogQPqkeLHFXQZri9 | La page sous le pouce : le formulaire prend l'écran, le document en miniature dans « Aperçu » ; le document A4 sur le vert nuit, les outils au socle | D-195 |
| 7 | https://claude.ai/artifact/BostUsH9PSjRsvje4UjWm2 | Le récit autour du téléphone : la personne à gauche, le téléphone au milieu de la salle, la piste et « Suivant » à droite ; au temps 2, l'e-mail arrive sur l'écran verrouillé | D-198, D-214 |
| 5 | https://claude.ai/artifact/LsMfwF12g374fNuryVuVix | Le dossier derrière la scène, la main en tête, le moment posé à cheval ; cinq onglets dont « Plus », chaque démarche en tuile | D-202, D-204 |
| 8 | https://claude.ai/artifact/MpBFS29KCw7pmNgnc1TuUn | La fiche face au profil, posée à cheval ; le dossier tel qu'il part ; chaque offre sa tuile | D-217 |
| 9 | https://claude.ai/artifact/GQtQQryj3V4NCTNVdgvdHU | La main en tête à l'accueil de l'organisation ; le rôle posé à cheval sur l'invitation ; l'affectation en feuille du bas | D-206, D-229 |
| 10 | https://claude.ai/artifact/BfzzSEe5QyfpFRfMyuMRJr | Le panneau en scène ; la piste de l'inscription prend tout le bord du haut, « Me connecter » descend au socle | D-234, D-240 |
| 11 | https://claude.ai/artifact/EEXwdBAhq9euzznVUz8QG7 | La scène pour les pages d'un objet, ce que demande l'offre posé à cheval ; la frontière pour l'accueil ; le geste au-dessus de la barre du navigateur | D-242 |
| 12 | https://claude.ai/artifact/71RcAJ9YnBuH8PymnQ64WG | DMO-14 dans la forme de la liste des démarches ; l'administration et l'institution contrôlées sous 1 024 px | D-245 |
| 13 | https://claude.ai/artifact/3wgJpdiU33AwAnbsVm1mMT | La bande pour le centre de notifications ; l'e-mail au gabarit du sceau, resserré à 390 px, lu dans une messagerie neutre | D-244 |

À la clôture (D-248, D-249), la dernière version du système est installée à l'identique sur les vingt-cinq planches, prouvée au pixel ; les six écarts du schéma du backend qui étaient dans les cahiers y sont reportés (D-220) ; les adresses d'exemple des personnes sont en `gmail.com` (D-130). Non vérifiés : le rendu des planches dans Claude Design, dont le mode Play des deux prototypes ; le toucher, le défilement et le clavier sur un vrai téléphone ; les e-mails dans de vrais logiciels de messagerie.

---

## Historique

| Version | Date | Changements |
|---|---|---|
| 0.1 | 9 novembre 2026 | Partie 1, stratégie des écrans : Claude Design, système de design, supports (D-077), e-mails (D-078), bloc pilote (D-079), blocs et ordre, inventaire des 235 étapes, méthode, distribution fictive. Écrans statiques et prototype du concours (D-076) |
| 1.0 | 9 novembre 2026 | Partie 1 validée par le fondateur, points proposés compris (D-080) |
| 1.1 | 9 novembre 2026 | Le web d'abord, le mobile ensuite sur ses propres planches (D-082) : deux passes, planches nommées par passe, 355 plans web et 128 mobiles, relecture du téléphone dans la passe mobile |
| 1.2 | 9 novembre 2026 | Bloc 1 dessiné : employeur public de la distribution nommé (D-084) ; profondeur des écrans (D-083) ; relecture en machine éprouvée sur le pilote (`06_Design_atelier/planches/verifier_planche.py`) |
| 1.3 | 9 novembre 2026 | Passe d'excellence du bloc 1 : intérieurs en dossier annoté (D-085) ; système de design en version 7 (dix composants ajoutés, dix repris) ; la règle 1.1 « un ornement qui demande une explication se retire » appliquée à l'état vide (motif du vivier retiré des écrans) |
| 1.4 | 9 novembre 2026 | Bloc 1, version 3 (D-086) : distribution pensée (1.9 : Ousmane Sagno et Djénabou Haba ajoutés, Aminata Kaba précisée, Ferkan Mines et sa raffinerie d'alumine) ; textes écrits dans un cahier avant les plans ; frise des disponibilités et bandeau qui raconte son objet ajoutés au système |
| 1.5 | 9 novembre 2026 | Secteur de la démonstration : l'énergie solaire (D-087) ; Sanoya Énergie devient l'entreprise de la démonstration, Ferkan Mines passe aux autres employeurs ; Aminata Kaba en génie électrique ; repères d'une démarche redessinés |
| 1.6 | 9 novembre 2026 | Bloc 1 web validé par le fondateur (D-088) ; sa méthode (distribution et cahier des textes d'abord, système avant les plans, relecture en machine et à l'œil, critique notée) vaut pour les blocs suivants |
| 1.7 | 9 novembre 2026 | Bloc 2 web dessiné (D-089, proposé) : 38 plans, cahier `06_Design_atelier/planches/bloc2_web/TEXTES.md`, six composants ajoutés au système (version 15) ; distribution : l'ancien CV d'Aminata et son école (1.9) ; écarts PUB-17 et PRO-13 relevés au registre |
| 1.8 | 9 novembre 2026 | Bloc 2 web, version 2 (finitions, étapes en nœuds dans tout le système, système en version 17), validé par le fondateur (D-090) |
| 1.9 | 9 novembre 2026 | Bloc 3 : inventaire des douze modèles de Fabara CV, trois retenus (D-091 : Repère par défaut, Direction, Institutionnel) ; inventaire 1.7 nommé |
| 1.10 | 9 novembre 2026 | Bloc 3 web dessiné (D-092), clos par le fondateur, ordre des blocs maintenu (D-093) : 15 plans, cahier `06_Design_atelier/planches/bloc3_web/TEXTES.md`, neuf composants ajoutés au système (version 19) ; distribution 1.9 : Ousmane Sagno chez Solmagh, Mariama Kourouma chez Tamda Ingénierie, les réalisations d'Aminata, d'Ousmane et de Djénabou |
| 1.11 | 10 novembre 2026 | Bloc 4 web dessiné (D-094 à D-096) et validé par le fondateur (D-097) : 30 plans, cahier `06_Design_atelier/planches/bloc4_web/TEXTES.md`, interface de Fabara CV reprise dans l'identité de Fabara, quatorze composants ajoutés au système (version 21) |
| 1.12 | 10 novembre 2026 | Bloc 5 web : la démarche d'Aminata jusqu'à sa prise de fonction, les autres états à ceux qui les vivraient (D-098) ; planche dessinée (D-099) et validée par le fondateur (D-100) : 32 plans, cahier `06_Design_atelier/planches/bloc5_web/TEXTES.md`, dix composants ajoutés au système et trois étendus (version 25) ; distribution 1.9 : Fodé Djiré et Alpha Yansané chez Sanoya Énergie, les candidats du poste de Kankan, Fanta Touré chez Sirani Mines |
| 1.13 | 10 novembre 2026 | Bloc 6 : l'Agence Fanoré, institution partenaire de la démonstration, son analyste et son responsable ; huit grands secteurs, QO-16 tranchée ; le vivier fictif au 24 novembre 2026, son modèle et l'offre mal couverte de DMO-10 (D-101) ; distribution 1.9 complétée |
| 1.14 | 10 novembre 2026 | Bloc 6 web, version 2, après le refus de la version 1 (pages trop longues) : une borne de hauteur par sorte de plan (900 px pour une vue, une réponse ou un panneau, 800 pour un état, une page A4), contrôlée par la relecture ; une question par vue, la lecture face à la figure, la vue d'ensemble en sommaire des vues, les besoins publiés en maître et détail, l'assistant en deux colonnes (D-103) ; planche « Bloc 6 · Espace institution · web », 23 plans, même inventaire (D-104) |
| 1.15 | 10 novembre 2026 | Bloc 6 web validé par le fondateur (D-105), en version 2 ; système de design en version 30 de l'artefact, réinstallé sur les planches des blocs 1 à 5 |
| 1.16 | 10 novembre 2026 | Bloc 7, le prototype du concours (D-106) : scènes sur copies intactes des plans validés, point d'entrée en trois temps ; deux états ajoutés (PRO-39 pour Aminata, DEM-07 le 10 novembre), la passe web passe à 357 plans ; au bloc 1, heures de Rabat pour Aminata et lettre courte titrée « La sollicitation », corrigées à la racine |
| 1.17 | 10 novembre 2026 | Bloc 7, version 2 (D-108, proposé) : scènes en plans de salle fixes avec colonne de narration, point d'entrée en quatre états ; la passe web passe à 360 plans |
| 1.18 | 10 novembre 2026 | Bloc 7 web validé par le fondateur (D-109), en version 2 ; bloc suivant : le bloc 8, opportunités et candidature |
| 1.19 | 11 novembre 2026 | Bloc 8 : distribution, offre publique et IA (D-110) ; bloc 8 web dessiné (D-111, proposé) : 27 plans, bornes de hauteur (900, 1 300 et 800 px), six composants ajoutés au système (version 31) ; distribution 1.9 : Tenin Bérété et Lumitoit, Moussa Tolno chez Ferkan Mines ; l'écran « vérifier l'envoi » prend l'identifiant CAN-12 |
| 1.20 | 11 novembre 2026 | Bloc 8 web validé (D-112) ; données réelles à partir du bloc 8 (D-113) : règle 1.1 et distribution 1.9 complétées, la planche du bloc 8 refaite sur organisations et avis réels ; F-DEMO-04 à arbitrer pour la démonstration en ligne |
| 1.21 | 11 novembre 2026 | Bloc 9 : distribution réelle (Guicopres BTP, unité de gestion du PDRI-RHFG phase 2, Twyford à Kindia, le SNABE pour l'institution, D-114, D-115), bornes de hauteur (900, 1 300 et 800 px) ; deux composants ajoutés au système (`RegistreEspace`, `PageOrganisation`) ; réalignement des blocs 1 à 7 sur données réelles décidé (D-115), mené dans une autre conversation |
| 1.22 | 11 novembre 2026 | Bloc 9 web dessiné (D-116, proposé) : 44 plans, planche « Bloc 9 · Espace organisation · web », système en version 33 de l'artefact |
| 1.23 | 11 novembre 2026 | Bloc 9 web, version 2 (D-117) : un objet, un bandeau ; la demande de confirmation en repères datés ; validé par le fondateur (D-118) |
| 1.24 | 11 novembre 2026 | Bloc 10 : distribution réelle (Aminata Kaba à l’ENCG de Settat, Aïssata Diakhaby, Mory Sangaré, Saran Cissé, Noël Koïvogui ; Makalé Sovogui, Saliou Monémou, Aïcha Delamou, Moriba Gbamou des blocs 6 et 9), vérification et sécurité, périmètre et suppression (D-120) ; bloc 10 web dessiné (D-122, proposé) : 28 plans, bornes de 800 et 900 px, trois composants ajoutés au système (version 34) |
| 1.25 | 11 novembre 2026 | Réalignement des blocs 1 à 7 sur données réelles achevé (lot 5, bloc 7 et trace) : règle 1.1 et distribution 1.9 réécrites (BSIC Guinée, l'ENCG de Settat, l'UAGCP, le SNABE avec la mention de démonstration ; la finance porte la démonstration, D-118) ; au prototype, la colonne qui raconte parle de BSIC Guinée et de son équipe de recrutement, jamais de la recruteuse (décision du fondateur) |
| 1.26 | 13 novembre 2026 | Décisions de la passe web et de l'harmonisation reportées. Règles 1.1 : le petit texte (D-155), les trois rôles de la couleur et le bouton principal bleu (D-145, D-146), ses plafonds (D-151), une page a une hauteur et ses bornes par nature (D-152, D-157 à D-163), le titre en 40 ou 28 px (D-153, D-164), les compositions (D-157, D-158, D-160), les e-mails sous le sceau et leur adresse d'envoi (D-143), l'entrée (D-127, D-129), le jeu de démonstration en ligne (D-137). Inventaire : INS-07 et INS-14 retirées (D-129, D-126), 233 étapes, 202 écrans, 358 plans web et 126 plans mobiles. Distribution 1.9 : les blocs 9 à 13. Système publié en version 51 |
| 1.27 | 15 novembre 2026 | Écart E-04 du schéma du backend reporté (D-220) : l'autorisation de l'accès d'assistance se place dans les paramètres du compte (inventaire, bloc 10) |
| 1.28 | 15 novembre 2026 | La talent de la démonstration s'appelle Aminata Kaba, son adresse d'exemple aminata.kaba@gmail.com ; le chargé du recrutement de Coris Bank Guinée, Lansana Onivogui (D-235) |
| 1.29 | 16 novembre 2026 | Clôture de la passe mobile (D-248, D-249) : les règles du téléphone en 1.1 (les deux bords, le bleu, les cinq onglets, les hauteurs en vues, le clavier, les pages publiques, l'e-mail, le rendu sous 1 024 px ; D-177 à D-245) ; le repère de 844 px retiré (1.2) ; la navigation, les coquilles et le système en version 89, installé sur les vingt-cinq planches (1.3) ; l'ordre de la passe mobile et les plans dessinés, 256 pour 128 prévus (1.5) ; DEM-19 et ORG-06 sur téléphone (1.7, D-206, D-242) ; l'heure du téléphone (1.9) ; la passe mobile, ses planches et ses directions (1.12) |
