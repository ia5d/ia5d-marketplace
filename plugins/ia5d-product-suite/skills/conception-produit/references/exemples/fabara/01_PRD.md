# PRD — Fabara

**Document d'exigences produit**

| | |
|---|---|
| Version | 1.13 — validée par le fondateur (D-041) ; révisions D-048 à D-063, D-101, D-126, D-129, D-137, D-190, D-209, D-212, D-213, D-218 |
| Date | 16 novembre 2026 |
| Nom du produit | Fabara — fabara.tech (D-040) |
| Rédaction | Claude, à partir du corpus du projet et des brainstormings du 8 novembre |
| Arbitre | Le fondateur |
| Documents suivants | TRD, App Flow, UX/UI design, schéma du backend, plan d'implémentation (D-035) |

Ce document dit **ce que le produit doit faire et selon quelles règles**. Il ne choisit ni technologie, ni schéma de base de données, ni apparence : ces choix ont chacun leur document (D-035, D-036). Il ne remplace pas le [registre des décisions](../00_Pilotage/DECISIONS.md), qui reste la référence ; il le traduit en exigences vérifiables.

### Statut des éléments

| Marque | Signification |
|---|---|
| `D-0xx` | Décision validée par le fondateur, inscrite au registre |
| `A-xx` | Arbitrage pris pendant la rédaction du PRD, validé avec lui (D-041, section 16) |
| `P` | Proposition reprise du corpus (notes `05_Produit/`, `07_Developpement/`), retenue dans ce PRD validé |
| `QO-xx` | Question ouverte (section 17) |

Une exigence change par une nouvelle version de ce document, consignée à l'historique. Une exigence qui contredirait une décision `D` est une erreur du document.

---

## 1. Le problème

### 1.1 Un investissement national qui ne trouve pas son chemin

La Guinée forme à l'étranger une partie de ses meilleurs étudiants, par son dispositif de bourses et ses accords de coopération : ingénieurs, médecins, économistes, juristes, spécialistes des données, de l'énergie, des mines ou de l'agriculture. C'est un investissement considérable, au moment où le pays engage Simandou 2040 et fait du capital humain une priorité.

À la fin de leurs études, ces talents voient clairement les opportunités de leur pays d'accueil et très peu celles de la Guinée. Les entreprises et les organismes publics guinéens, eux, cherchent des cadres et des spécialistes sans savoir où ils se trouvent, ce qu'ils savent faire, ni quand ils seront disponibles. Les deux se cherchent et ne se trouvent pas. Il manque le pont.

### 1.2 Une décision que chaque boursier finit par prendre

Le fondateur fait partie de ce public. Élève ingénieur guinéen au Maroc, spécialisé en Big Data et en intelligence artificielle, il a acquis une vraie expérience professionnelle pendant ses études. À l'approche de son diplôme, il peut construire sa carrière au Maroc ou ailleurs. Il veut contribuer au développement de son pays, mais il ne voit ni les postes, ni les employeurs, ni les conditions qui l'y attendent.

Ce n'est pas un manque d'attachement. C'est un manque de visibilité. C'est la décision que prennent, chaque année, les boursiers qui arrivent en fin de parcours, et c'est elle que Fabara veut changer.

### 1.3 Trois acteurs, un même manque

| Acteur | Ce qu'il a | Ce qui lui manque |
|---|---|---|
| Talent | Des compétences, des réalisations, l'envie de contribuer | Une vitrine professionnelle tournée vers la Guinée et un accès direct aux employeurs qui recrutent |
| Employeur privé ou public | Des besoins de cadres et de spécialistes : contenu local, grands projets d'infrastructure, santé, transformation numérique | Un vivier qualifié, à jour, où chercher par compétence et par disponibilité |
| État | La volonté de mobiliser les compétences qu'il a contribué à former | Une connaissance actualisée de ces compétences et de leur disponibilité, pour orienter la formation, les bourses et ses propres recrutements |

### 1.4 La réponse de Fabara

Fabara fait du **profil professionnel du boursier** le point de rencontre de ces trois acteurs. Ce profil est construit et tenu à jour par le talent lui-même. Il est plus riche qu'un CV, plus vivant qu'un fichier, et il reste à lui.

- **Une valeur immédiate et gratuite pour le talent.** CV soignés, portfolio, import de l'ancien CV, aide à la rédaction par l'IA : Fabara est utile dès le premier jour, avant même la première offre.
- **La découverte dans les deux sens.** Le talent trouve et candidate ; l'employeur cherche, trouve et sollicite, avec un contexte précis. Aucun talent compétent ne reste invisible parce qu'il n'a pas vu passer l'annonce.
- **Un recrutement suivi jusqu'au bout.** Chaque démarche réunit l'offre, les échanges, les documents transmis et la prochaine étape, de la prise de contact à la prise de fonction.
- **Une connaissance du vivier pour l'État**, alimentée en continu par les talents eux-mêmes : compétences, spécialités, disponibilités à venir, résultats des recrutements.
- **La confiance par conception.** Le talent choisit ce qu'il montre et à qui. Les employeurs sont confirmés avant de pouvoir le contacter.

---

## 2. Vision et positionnement

### 2.1 Formule

> **Fabara aide les boursiers et anciens boursiers guinéens formés à l'étranger à rendre leurs compétences visibles et à accéder aux opportunités professionnelles en Guinée, en donnant aux employeurs privés et publics les outils pour les découvrir et les recruter, et aux institutions partenaires une connaissance actualisée du vivier.**

### 2.2 Positionnement

- **Une ambition nationale** : devenir la référence de la mobilisation des compétences guinéennes formées à l'étranger, en commençant par le Maroc, puis en étendant le service aux autres pays de formation (D-015).
- **Une startup autonome**, utile aux talents et aux employeurs dès son lancement, construite pour une coopération institutionnelle forte (D-012).
- **Un produit professionnel** : profil, portfolio, CV, opportunités, recrutement privé et public, connaissance des compétences par l'État (D-008).
- **Gratuit pour les talents**, IA comprise ; financé par les entreprises et les institutions, pour qui Fabara devient un outil de recrutement et d'aide à la décision (D-010).

### 2.3 Non-objectifs

Fabara ne fait pas :

| Hors périmètre | Raison |
|---|---|
| Gestion académique, résultats, suivi de scolarité | D-008 |
| Paiement ou retards de bourse | D-013 |
| Orientation étudiante, demandes administratives | D-008 |
| Diagnostic des besoins des entreprises ou conseil en organisation | D-004 |
| Recrutement ou nomination au nom de l'État | D-005 |
| Recensement national exhaustif des compétences | Le vivier Fabara n'est pas la population nationale (D-034) |
| Service pour les non-boursiers dans cette version | D-015 |

### 2.4 Anti-objectifs

Ce qui ferait échouer le produit même s'il fonctionne techniquement :

- un profil rendu visible ou public sans que le talent l'ait choisi ;
- une suggestion présentée comme une certitude, une donnée manquante présentée comme un défaut ;
- une statistique institutionnelle qui laisse croire à une couverture nationale ou permet de reconnaître une personne ;
- un employeur qui voit l'historique d'un talent avec d'autres employeurs ;
- des données de démonstration mélangées aux comptes réels ;
- un outil étudiant qui devient payant, directement ou par limitation déguisée.

---

## 3. Périmètre et cible

### 3.1 Talents

| Critère | Règle | Source |
|---|---|---|
| Dispositif | Bourse du dispositif de l'État guinéen et de ses accords de coopération ; une bourse hors de ce dispositif ne suffit pas | D-018 |
| Situation | Boursier actuel ou ancien boursier ; le diplôme et la fin de la bourse ne ferment pas l'accès | D-017 |
| Pays de formation | Maroc au lancement, puis autres pays | D-015 |
| Entrée | Déclarative et non bloquante ; vérification distincte et ultérieure | D-019 |
| Non-boursiers | Explication du périmètre, correction possible du choix, pas de liste d'attente | D-019 |
| Opportunités | Orientées vers la Guinée | D-015 |

Le pays de formation, la résidence actuelle et la mobilité souhaitée sont trois informations distinctes (D-017).

### 3.2 Organisations

- **Employeurs privés** implantés en Guinée : publication, recherche de talents, contact, suivi. Aucune statistique institutionnelle du vivier (D-020).
- **Employeurs publics** (organismes, projets publics) : mêmes outils de recrutement, avec les précisions de procédure propres au public (D-005, D-025).
- **Institutions partenaires** (ministères, agences, organismes) : analyses du vivier et mobilisation, selon le partenariat conclu (D-020, D-034). Un organisme public peut être à la fois employeur et institution partenaire, avec des rôles distincts pour ses membres.

Les cabinets de recrutement agissant pour plusieurs clients ne sont pas traités dans cette version (QO-05).

### 3.3 Opérateur

**L'administration Fabara** confirme les organisations, configure et active les partenariats, traite les signalements et gère les données de démonstration (A-02). Elle n'a pas d'accès universel au contenu des talents ; ses accès d'assistance sont tracés (P, `07_Developpement/08`).

---

## 4. Acteurs et personas

### 4.1 Utilisateur, décideur, payeur

| Acteur | Utilise | Décide de l'usage | Paie |
|---|---|---|---|
| Talent | Espace talent | Lui-même | Jamais (D-010) |
| Recruteur privé | Espace organisation | Sa direction ou ses RH | L'entreprise, selon une offre à définir (QO-01) |
| Recruteur public | Espace organisation | Son organisme, selon ses procédures | L'organisme, selon le partenariat |
| Analyste institutionnel | Espace institution | Son organisme | L'organisme, selon le partenariat |
| Responsable d'organisation | Gestion de l'espace et des membres | Son organisation | — |
| Administrateur Fabara | Administration | Fabara | — |

Utilisateur, décideur et acheteur d'une institution ne sont pas présumés être la même personne (P, `09_Partenariats/01`).

### 4.2 Personas

Les personnes ci-dessous sont **fictives**. Elles servent à juger les parcours.

**Aïssatou, 23 ans, élève ingénieure en génie des procédés à Rabat, boursière actuelle.** Elle finit en juin, cherche un stage de fin d'études à partir de février et aimerait un premier poste en Guinée, sans savoir qui recrute. Elle a un CV Word ancien et deux projets d'école dont elle est fière. Elle utilise surtout son téléphone. Ce qu'elle attend : un CV propre rapidement, des offres réelles, être trouvée sans tout publier sur Internet.

**Mamadou, 29 ans, ancien boursier, ingénieur génie civil à Casablanca depuis quatre ans.** Il a un emploi et ne cherche pas activement, mais il examinerait une proposition sérieuse en Guinée sur un grand projet d'infrastructure. Ce qu'il attend : être contacté pour des postes précis, par des interlocuteurs identifiés, sans être sollicité à tort et à travers ; pouvoir dire « pas maintenant, peut-être dans un an ».

**Fatoumata, responsable RH d'un opérateur minier à Conakry.** Elle doit montrer qu'elle recherche des nationaux avant de recruter un expatrié et manque de profils de cadres techniques. Ce qu'elle attend : chercher par compétence et disponibilité, comprendre vite un profil, contacter, suivre les échanges avec son équipe.

**Ibrahima, chargé du recrutement dans une unité de projet public.** Il recrute selon les règles du bailleur et doit publier une procédure officielle. Ce qu'il attend : diffuser l'avis avec sa référence et son canal de dépôt, identifier des profils pertinents, sans que la plateforme se substitue à la procédure.

**Kadiatou, analyste dans un organisme public partenaire.** Elle prépare une note sur les compétences disponibles pour les projets de l'année suivante. Ce qu'elle attend : des chiffres dont elle connaît la couverture et la date, par spécialité et par période de disponibilité, sans liste nominative.

**L'administrateur Fabara (au lancement, le fondateur).** Il doit confirmer une entreprise qui vient de s'inscrire, activer le partenariat d'un organisme et préparer la démonstration du concours.

### 4.3 Le moment où chacun voit la valeur

| Acteur | Moment |
|---|---|
| Talent | Il importe son ancien CV ou son profil LinkedIn, corrige ce qui a été extrait et télécharge un CV propre ; puis il reçoit une sollicitation précise d'un employeur guinéen |
| Recruteur | Sa recherche par compétence renvoie des profils pertinents avec la raison du rapprochement, et un talent répond à son premier contact |
| Analyste | Il obtient en quelques filtres la répartition des spécialités et des disponibilités à venir, avec la couverture et la date affichées |

---

## 5. Organisation de l'application

### 5.1 Un compte par rôle

Une personne agit avec **un compte par rôle**. Un compte de talent porte son profil ; un compte de représentant porte ses appartenances à une ou plusieurs organisations, sans profil talent (D-126, qui précise D-030). Un membre d'une organisation qui est aussi boursier ou ancien boursier ouvre un second compte, avec une autre adresse, par l'inscription d'un talent. Le représentant de plusieurs organisations choisit explicitement l'espace dans lequel il agit ; ses droits ne se cumulent pas d'un espace à l'autre. Un talent qui ne veut pas être découvert par son employeur le bloque dans ses réglages de visibilité (F-VIS-07).

### 5.2 Quatre espaces

| Espace | Pour qui | Fonctions principales |
|---|---|---|
| Talent | Boursiers et anciens boursiers | Profil, CV, portfolio, visibilité, offres, candidatures, sollicitations, démarches |
| Organisation | Employeurs privés et publics | Présentation, membres, offres et besoins, recherche de talents, sollicitations, candidatures reçues, démarches |
| Institution | Organismes partenaires | Analyses du vivier autorisé par secteur, disponibilités à venir, comparaison avec les besoins publiés, assistant en langage naturel, qualité des données, mobilisation via le rôle recruteur |
| Administration | Équipe Fabara | Confirmation des organisations, partenariats et habilitations, signalements, données de démonstration, référentiels |

L'espace institution est un ensemble de fonctions d'une organisation partenaire, activées par habilitation ; ce n'est pas une organisation à part.

S'y ajoutent des **pages publiques** : accueil et présentation du service, offres publiées consultables, portfolios publiés par les talents qui l'ont choisi, pages légales.

### 5.3 Modules fonctionnels

Le produit est une plateforme commune organisée en modules métier (P, `07_Developpement/01`) : identité et accès ; talents et parcours ; éligibilité et vérification ; CV et portfolio ; organisations et habilitations ; opportunités ; démarches ; recherche et suggestions ; analyse institutionnelle ; exploitation ; services commerciaux. Notifications, fichiers, historique des actions et assistance IA sont transverses. Ce découpage est fonctionnel ; le découpage technique relève du TRD.

### 5.4 Supports

La version web est la priorité et doit être pensée d'abord pour le téléphone (D-039). Des applications mobiles sont envisagées : le TRD en prépare la stack et l'architecture, le design en dessine les interfaces, sans code mobile à ce stade.

---

## 6. Parcours de bout en bout

Les parcours sont résumés ici ; l'App Flow en détaille chaque étape, ses cas particuliers et son statut.

### 6.1 Talent

1. **Découverte.** Le talent arrive par un relais (association, réseau d'anciens, événement) ou par une offre publiée. La page d'accueil promet des outils gratuits et le choix d'être visible, sans promettre d'emploi.
2. **Inscription.** Il déclare sa situation vis-à-vis du dispositif : boursier actuel, ancien boursier ou non-boursier (D-019). Les deux premiers choix mènent à la création du compte ; le troisième à une explication et une possibilité de corriger.
3. **Premier profil utile.** Il importe d'abord son CV ou son profil LinkedIn, plutôt que de tout saisir (D-051) ; il peut aussi saisir quelques éléments : domaine, formation, une expérience ou un projet, quelques compétences. Les informations extraites d'un import sont présentées pour correction avant d'entrer dans le profil.
4. **Premier CV.** Il choisit un modèle, ajuste la sélection et les formulations avec l'aide de l'IA s'il le souhaite, prévisualise et télécharge un PDF.
5. **Préférences et visibilité.** Il indique ce qu'il recherche (stage, emploi, mission), à partir de quand et où. Il active, s'il le souhaite, sa visibilité auprès des recruteurs autorisés, après avoir vu ce qu'ils verront.
6. **Portfolio, facultatif.** Il sélectionne des réalisations, prévisualise et publie un portfolio à une adresse publique, s'il le veut.
7. **Opportunités.** Il cherche des offres, comprend les conditions, choisit le CV et les documents à transmettre, et candidate sur Fabara ou suit le lien vers la procédure externe.
8. **Sollicitation.** S'il est visible, il peut recevoir une sollicitation contextualisée ; il répond : intéressé, question, pas intéressé, disponible plus tard.
9. **Suivi.** Chaque démarche regroupe l'opportunité, les échanges, les documents transmis et la prochaine action connue.
10. **Dans la durée.** Après le diplôme, il met à jour sa formation et sa disponibilité. Son profil continue de lui servir.

### 6.2 Organisation (employeur)

1. **Création de l'espace.** Un représentant crée l'organisation (catégorie privée ou publique), la présente, prépare des offres en brouillon.
2. **Confirmation.** Il vérifie son adresse professionnelle et transmet un justificatif. L'administration Fabara confirme l'organisation et son habilitation (D-024, A-04). Avant confirmation, il ne peut ni publier, ni consulter les profils réservés aux recruteurs, ni solliciter.
3. **Équipe.** Le responsable invite ses collègues et répartit les rôles dans l'enveloppe accordée.
4. **Publier ou rechercher.** Deux entrées : publier une opportunité, ou rechercher des talents par compétence, domaine, disponibilité (D-009).
5. **Examiner.** Il ouvre un profil visible : présentation, compétences et leurs illustrations, parcours, disponibilité, avec les raisons du rapprochement et les points à confirmer.
6. **Contacter.** Il envoie une sollicitation liée à une offre ou à un besoin décrit directement (D-022).
7. **Recevoir et suivre.** Il reçoit des candidatures, échange dans la démarche, enregistre entretiens, propositions et issue, avec des notes internes séparées.

### 6.3 Institution partenaire

1. Une institution partenaire ne s'inscrit pas elle-même (D-052). L'administration Fabara crée son espace ou reprend l'organisation existante, prépare la fiche de partenariat, configure les services et le périmètre, invite et confirme le responsable, puis active (P, `07_Developpement/09`).
2. Le responsable, entré par cette invitation, invite ses analystes et recruteurs.
3. L'analyste consulte les vues autorisées, lisibles par grand secteur du pays : vue d'ensemble, compétences et parcours, disponibilités à venir, comparaison entre besoins publiés et vivier, qualité des données, suites professionnelles connues. Il peut aussi poser sa question en français à l'assistant.
4. Pour mobiliser, un membre ayant aussi le rôle recruteur utilise les outils de recherche et de contact de l'organisation.

### 6.4 Administration Fabara

File de confirmation des organisations ; gestion des partenariats et habilitations ; traitement des signalements ; gestion du référentiel de compétences ; gestion des données de démonstration ; journal des actions sensibles.

---

## 7. Exigences fonctionnelles

Colonnes : identifiant, exigence, critère d'acceptation, phase (section 13), source. Les critères décrivent un comportement observable ; les scénarios de test détaillés seront écrits dans les spécifications de chaque lot.

### 7.1 Comptes et contexte d'action — `F-CPT`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-CPT-01 | Une personne crée un compte avec une adresse e-mail vérifiée | Un compte non vérifié ne peut ni candidater, ni solliciter, ni publier | 1 | P |
| F-CPT-02 | Un compte porte soit un profil talent, soit des appartenances à une ou plusieurs organisations, jamais les deux | Un compte de représentant ne propose pas de créer un profil talent ; un compte de talent ne propose pas de créer une organisation | 1 | D-030, D-126 |
| F-CPT-03 | L'utilisateur choisit explicitement son espace actif ; l'interface l'affiche en permanence | Après changement d'espace, les données de l'espace précédent ne sont plus affichées ni accessibles par lien direct | 1 | D-030 |
| F-CPT-04 | Les droits sont calculés à chaque action à partir du compte, de l'espace actif, de l'appartenance valide, du service accordé et de la ressource | Un membre retiré perd l'accès à l'action suivante, même avec un écran resté ouvert | 1 | P |
| F-CPT-05 | Gestion du compte : modifier son e-mail et son mot de passe, se déconnecter de toutes les sessions, supprimer son compte | La suppression applique les règles de conservation (D-209) et informe le talent de ce qui subsiste | 1 | P |
| F-CPT-06 | Connexion sécurisée et récupération du compte | Le mode d'authentification est choisi dans le TRD | 1 | D-036 |

### 7.2 Inscription et éligibilité — `F-INS`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-INS-01 | À l'inscription talent, trois choix : boursier actuel, ancien boursier, non-boursier, en référence au dispositif de l'État guinéen et de ses accords de coopération | Le libellé du troisième choix évite qu'un ancien boursier se classe à tort comme non-boursier | 1 | D-019 |
| F-INS-02 | Boursier actuel et ancien boursier continuent sans justificatif | Aucune étape ne demande de pièce avant l'accès aux outils, à la visibilité ou à la candidature | 1 | D-019 |
| F-INS-03 | Le choix non-boursier affiche le périmètre actuel et permet de revenir corriger | Aucune donnée n'est conservée pour une liste d'attente | 1 | D-019 |
| F-INS-04 | La déclaration est enregistrée comme déclaration, jamais comme vérification | Aucun badge « certifié » ou « vérifié » n'apparaît du seul fait de la déclaration | 1 | D-019 |
| F-INS-05 | Le pays de formation est demandé ; au lancement, le Maroc est le seul pays proposé | L'extension à d'autres pays se fait par configuration, sans refonte | 1 | D-015 |
| F-INS-06 | Le talent peut déclarer plusieurs épisodes de bourse et les relier facultativement à une formation | Aucune formation n'est exigée pour enregistrer une déclaration | 1 | D-032 |
| F-INS-07 | Le talent apprend comment ses données contribuent aux statistiques agrégées par les conditions d'utilisation et la politique de confidentialité, qu'il accepte à la création du compte | Le texte complet est une page légale publique, courte et compréhensible (F-PUB-04) ; l'inscription n'y consacre pas d'écran | 1 | A-11, D-129 |
| F-INS-08 | Vérification du rattachement au dispositif (attestation, rapprochement avec des listes publiques) | Non bloquante ; portée de la vérification affichée précisément | 2 | D-019, QO-06 |

### 7.3 Profil professionnel — `F-PRO`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-PRO-01 | Le profil comprend : présentation professionnelle, formations, compétences et réalisations, expériences, langues et certifications, situation actuelle, préférences et disponibilité | Chaque rubrique est facultative pour utiliser les outils ; un profil peut démarrer avec une seule rubrique | 1 | D-016 |
| F-PRO-02 | Une formation distingue diplôme préparé et diplôme obtenu, dates prévues et dates effectives | Le passage d'une date prévue ne transforme jamais un diplôme préparé en diplôme obtenu | 1 | D-032 |
| F-PRO-03 | Plusieurs formations par profil, conservées après en avoir commencé une autre | Une ancienne formation reste dans le parcours | 1 | D-032 |
| F-PRO-04 | Les compétences s'appuient sur un référentiel commun avec synonymes ; le talent peut proposer un terme absent | Un terme proposé reste en attente de rapprochement, sans créer de doublon silencieux | 1 | D-032 |
| F-PRO-05 | Une compétence peut être illustrée par une expérience ou une réalisation, sans obligation | Une compétence sans illustration s'enregistre ; une illustration appartenant à un autre talent est refusée | 1 | D-032 |
| F-PRO-06 | Expériences et réalisations précisent le contexte, le rôle personnel, les dates, les livrables partageables | Un projet collectif impose de préciser la contribution individuelle | 1 | P |
| F-PRO-07 | La situation actuelle accepte plusieurs états simultanés : en formation, en emploi, en recherche | Aucune liste à choix unique n'oblige à choisir entre étudiant, salarié et en recherche | 1 | D-032 |
| F-PRO-08 | Les préférences décrivent une ou plusieurs intentions : type d'opportunité, métiers, lieux ou modalités, date ou période de disponibilité | Un talent peut chercher un stage maintenant et un emploi plus tard | 1 | D-032 |
| F-PRO-09 | Chaque disponibilité porte sa date de dernière confirmation par le talent | Une connexion ou une modification d'une autre rubrique ne met pas cette date à jour | 1 | D-032 |
| F-PRO-10 | Fin d'études, disponibilité et retour en Guinée sont trois informations distinctes | Aucune ne se déduit automatiquement d'une autre | 1 | D-021 |
| F-PRO-11 | Invitation à actualiser sa disponibilité et son diplôme à l'approche d'une date prévue | Rappel sobre ; fréquence fixée dans les spécifications (QO-09) | 1 | D-032 |
| F-PRO-12 | Indicateur de complétude orientant vers les rubriques utiles, sans bloquer | Il n'empêche aucune action et ne constitue pas une note de qualité | 1 | P |

### 7.4 CV — `F-CV`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-CV-01 | Le talent crée plusieurs CV à partir de son profil, chacun avec un objectif, une langue, une sélection de rubriques et un modèle | Deux CV peuvent sélectionner des expériences et des formulations différentes du même profil | 1 | P, `07_Dev/10` |
| F-CV-02 | Éditeur : rubriques réorganisables, texte enrichi, rubrique personnalisée, photo facultative avec recadrage, aperçu fidèle en temps réel | L'aperçu correspond au PDF exporté | 1 | P |
| F-CV-03 | Plusieurs modèles professionnels et lisibles, personnalisables en couleur et mise en page | Nombre et dessin fixés dans l'UX/UI design | 1 | P |
| F-CV-04 | Export PDF daté, au texte sélectionnable, sans contenu coupé ou superposé | Vérifié sur chaque modèle, en français et en anglais | 1 | P |
| F-CV-05 | Le talent peut rédiger un CV en français ou en anglais | L'interface reste en français ; aucune traduction automatique n'est proposée | 1 | A-10, D-041 |
| F-CV-06 | Modifier une phrase dans un CV ne modifie ni le profil ni un autre CV ; le talent peut choisir de reporter la modification dans son profil | Le report est une action explicite | 1 | P |
| F-CV-07 | Modifier le profil signale les CV en brouillon concernés, sans les réécrire | Le talent accepte ou refuse la mise à jour dans chaque CV | 1 | P |
| F-CV-08 | Une version exportée ou transmise est figée et identifiable dans l'historique | Modifier le CV ensuite crée une nouvelle version ; la version transmise reste intacte | 1 | D-033 |
| F-CV-09 | Import d'un CV existant (PDF, Word, image) : extraction, présentation des informations proposées, correction, confirmation | Une information non confirmée n'apparaît pas comme déclaration du talent ; un échec d'extraction laisse la saisie manuelle | 1 | P |
| F-CV-10 | Le fichier importé reste privé | Il n'est jamais visible d'un recruteur sans partage explicite | 1 | P |
| F-CV-11 | Import d'un profil LinkedIn à partir du lien collé par le talent, proposé dès les premiers pas avec l'import de CV | Mêmes règles que F-CV-09 : rien n'entre dans le profil sans confirmation ; si la récupération échoue, l'import de CV et la saisie restent proposés | 1 | D-051, D-055 |

### 7.5 Portfolio — `F-PFL`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-PFL-01 | Le talent sélectionne des réalisations, les met en forme (contexte, rôle, compétences, livrables, résultats qu'il peut étayer) dans un brouillon | Les réalisations académiques, personnelles et professionnelles sont acceptées et identifiées comme telles | 1 | P |
| F-PFL-02 | Prévisualisation, puis publication explicite à une adresse publique | Rien n'est publié sans action de publication | 1 | D-016 |
| F-PFL-03 | La publication est indépendante de la visibilité recruteur | Masquer le profil ne retire pas le portfolio ; retirer le portfolio ne masque pas le profil | 1 | D-016, D-031 |
| F-PFL-04 | Modifier une réalisation dans le profil ne modifie pas la publication ; la republication est explicite | La page publique reste stable tant que le talent ne republie pas | 1 | P |
| F-PFL-05 | Dépublier rend la page et ses fichiers inaccessibles depuis l'adresse publique | Un lien direct vers un fichier du portfolio dépublié ne répond plus | 1 | P |
| F-PFL-06 | Le portfolio s'adapte aux métiers non numériques : étude, terrain, recherche, ingénierie | Plusieurs gabarits de réalisation, fixés dans l'UX/UI | 1 | P |
| F-PFL-07 | Un portfolio par talent dans cette version | Plusieurs portfolios : QO-10 | 1 | A |
| F-PFL-08 | Une figure publiée dans le portfolio a un format pour le téléphone, composé des mêmes données que celui de l'ordinateur | Sur un téléphone, la page publique se lit dans le navigateur ; chaque figure y tient la largeur de l'écran, ses libellés lisibles sans agrandir, et ne dit rien que la figure de l'ordinateur ne dise | 1 | D-190 |

### 7.6 Visibilité — `F-VIS`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-VIS-01 | Le profil est privé par défaut | Un compte neuf n'apparaît dans aucune recherche | 1 | D-016 |
| F-VIS-02 | Le talent active sa visibilité auprès des recruteurs d'organisations confirmées | Avant activation, il voit l'aperçu exact de ce que verra un recruteur | 1 | D-016 |
| F-VIS-03 | Le talent choisit les rubriques visibles des recruteurs ; les coordonnées personnelles ne sont jamais visibles | Les contacts passent par la messagerie de la démarche (A-06) | 1 | A-06 |
| F-VIS-04 | Retirer sa visibilité ferme la découverte et l'accès au profil actuel, sans retirer les candidatures ni les échanges engagés | Le retrait est effectif immédiatement, y compris dans les résultats et suggestions déjà calculés | 1 | D-031 |
| F-VIS-05 | Le retrait d'une candidature est une action distincte | Retirer une candidature ne change pas la visibilité | 1 | D-031 |
| F-VIS-06 | Les attestations de bourse et pièces de vérification ne sont jamais visibles des recruteurs | Aucun écran ni export recruteur ne les contient | 1 | D-031 |
| F-VIS-07 | Le talent peut bloquer une organisation ; elle ne le trouve plus et ne peut plus le solliciter | Le blocage n'est pas notifié à l'organisation | 1 | A |

### 7.7 Opportunités — `F-OPP`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-OPP-01 | Une opportunité présente : organisation et rôle, missions, compétences indispensables et souhaitées distinctes, formation, expérience et langues pertinentes, conditions pratiques, conditions financières, modalités de candidature | Indispensable et souhaité sont deux listes séparées | 1 | D-025 |
| F-OPP-02 | Champs obligatoires à la publication : organisation, intitulé, type (stage, emploi, mission), missions, au moins une compétence indispensable, lieu ou modalité, façon de candidater | La publication est refusée tant qu'un de ces champs manque | 1 | A-08 |
| F-OPP-03 | La rémunération est facultative ; si elle manque, l'offre affiche « rémunération non précisée » | Jamais d'affichage laissant supposer une absence de rémunération | 1 | A-08 |
| F-OPP-04 | Une opportunité publique précise l'organisme responsable, la référence de la procédure, la source officielle et le canal de dépôt | La plateforme restitue la procédure sans en inventer les règles | 1 | D-025 |
| F-OPP-05 | Candidature sur Fabara ou procédure externe : l'offre dit laquelle | Un clic vers un site externe n'est pas compté comme candidature | 1 | D-023 |
| F-OPP-06 | États : brouillon, ouverte, clôturée ; un besoin peut être décrit sans être publié, pour une sollicitation directe | Un besoin non publié n'apparaît dans aucune recherche talent | 1 | D-022, D-033 |
| F-OPP-07 | Une modification d'offre crée une version ; les démarches gardent la version présentée ou à laquelle le talent a candidaté | Le talent voit les conditions auxquelles il a répondu | 1 | D-033 |
| F-OPP-08 | Clôturer une offre ne clôture pas les démarches en cours | Les candidats ne sont pas présentés comme refusés | 1 | P |
| F-OPP-09 | Publier, solliciter et consulter les profils réservés exigent une organisation confirmée ; les brouillons sont possibles avant | Une organisation non confirmée ne peut pas passer une offre en état « ouverte » | 1 | D-024 |
| F-OPP-10 | Aide à la rédaction d'une offre par l'IA, à partir du besoin exprimé par le recruteur | L'IA reformule et structure ; elle n'invente ni mission, ni condition, ni rémunération | 1 | A-09, D-004 |
| F-OPP-11 | Page publique d'une offre publiée, consultable sans compte ; candidater demande un compte | Les besoins non publiés n'ont pas de page publique | 1 | P |
| F-OPP-12 | Une opportunité est rattachée à un grand secteur du pays, proposé d'après celui de l'organisation et modifiable par le recruteur | Champ facultatif à la publication ; une offre sans secteur apparaît comme « secteur non renseigné » dans les indicateurs (RM-01) | 1 | D-050 |

### 7.8 Recherche et suggestions — `F-REC`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-REC-01 | Le talent recherche des offres par texte libre et filtres : domaine, type, compétences, lieu, modalité, date de démarrage | Il peut consulter et candidater sans passer par une suggestion | 1 | D-026 |
| F-REC-02 | Le recruteur recherche des profils visibles par texte libre et filtres : compétences, domaine, expériences, formation (obtenue ou préparée), langues, disponibilité, mobilité | Seuls apparaissent les profils visibles, dans le périmètre de l'organisation, dont le talent n'a pas bloqué cette organisation | 1 | D-026 |
| F-REC-03 | La recherche comprend les formulations proches (synonymes, termes voisins), pas seulement les mots exacts | Une recherche « analyse de données » trouve un profil déclarant « data analysis » | 1 | A-09 |
| F-REC-04 | Chaque rapprochement suggéré affiche ses raisons et les points à confirmer | Ex. « compétence illustrée par un projet », « langue demandée non renseignée », « démarrage en décembre, disponibilité déclarée en janvier » | 1 | D-026 |
| F-REC-05 | Une information manquante est signalée comme inconnue, jamais comme motif d'exclusion silencieux | Un filtre explicite peut exclure ; une suggestion ne transforme pas un souhait en condition éliminatoire | 1 | D-026 |
| F-REC-06 | Aucune suggestion ne déclenche de candidature ni de sollicitation | Toute démarche naît d'une action humaine | 1 | D-026 |
| F-REC-07 | Aucun score de compatibilité en pourcentage dans cette version | — | 1 | D-026 (non décidé) |
| F-REC-08 | Sans résultat : message clair, proposition d'élargir un filtre, sans révéler de profil masqué | L'élargissement est un choix de l'utilisateur | 1 | P |
| F-REC-09 | Le recruteur peut constituer des sélections de profils (viviers) internes à son organisation | Ajouter un profil à une sélection ne crée pas de démarche et n'est pas visible du talent ; un profil devenu invisible sort des sélections | 1 | P |
| F-REC-10 | Suggestions d'offres pour le talent et de profils pour une offre | Mêmes règles d'explication et de visibilité | 1 | D-026 |
| F-REC-11 | Recherches enregistrées et alertes | — | 2 | P |

### 7.9 Démarches : candidature, sollicitation, échanges, suivi — `F-DEM`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-DEM-01 | Une démarche relie un talent, une opportunité (publiée ou non) et l'organisation responsable ; elle naît d'une sollicitation envoyée ou d'une candidature transmise | Consulter un profil, l'ajouter à une sélection ou préparer un brouillon ne crée pas de démarche | 1 | D-033 |
| F-DEM-02 | Une démarche par couple talent–opportunité ; deux postes du même employeur font deux démarches | — | 1 | D-033 |
| F-DEM-03 | Candidater : le talent choisit la version de CV et les documents à transmettre, voit ce qui sera envoyé, confirme | Un double envoi technique ne crée pas deux candidatures ; un échec d'envoi n'affiche pas « transmise » | 1 | D-033 |
| F-DEM-04 | Le talent peut déclarer une candidature déposée sur une procédure externe | Elle est marquée comme déclarée, distincte d'une candidature transmise par Fabara | 1 | D-023 |
| F-DEM-05 | Sollicitation : organisation et interlocuteur, rôle ou contribution, pertinence du profil, lieu et calendrier connus, message ; une information inconnue est indiquée comme telle | Une sollicitation sans opportunité ou besoin associé est impossible | 1 | D-022 |
| F-DEM-06 | Réponses du talent : intéressé, demande de précision, pas intéressé, disponible plus tard (avec date facultative) | Être intéressé ne crée pas de candidature ; seule une action explicite en crée une | 1 | D-022 |
| F-DEM-07 | Messagerie intégrée à chaque démarche, avec partage explicite de documents | Les coordonnées personnelles ne sont pas révélées automatiquement ; le talent peut choisir de les partager | 1 | A-06 |
| F-DEM-08 | Notes internes de l'organisation séparées du fil partagé | Une note interne n'est jamais visible du talent | 1 | D-033 |
| F-DEM-09 | Repères de suivi sans séquence obligatoire : prise de contact, candidature transmise, échanges en cours, proposition reçue, démarche clôturée avec issue | Une sollicitation peut mener à un entretien sans candidature ; une candidature directe commence au deuxième repère | 1 | D-023 |
| F-DEM-10 | Prochaine action connue : qui doit agir, pour quoi, échéance si elle a été fixée | Aucune échéance n'est inventée ; le silence ne clôt rien | 1 | D-023 |
| F-DEM-11 | Résultats qualifiés : proposition acceptée et prise de fonction sont deux faits distincts, avec déclarant, date et niveau de confirmation | Des déclarations contradictoires affichent une issue à clarifier | 1 | D-023 |
| F-DEM-12 | Le talent voit toutes ses démarches ; chaque organisation ne voit que les siennes | Aucun employeur ne voit l'historique du talent avec un autre | 1 | D-023 |
| F-DEM-13 | Les démarches restent attachées à l'organisation au départ d'un membre et peuvent être réattribuées à un membre habilité | — | 1 | D-024 |
| F-DEM-14 | Le talent peut signaler une sollicitation abusive ; le signalement arrive à l'administration | Le talent peut aussi bloquer l'organisation (F-VIS-07) | 1 | A |
| F-DEM-15 | La partie qui a clôturé une démarche peut la rouvrir ; un talent qui a retiré sa candidature peut candidater à nouveau tant que l'offre est ouverte ; après une candidature non retenue, aucune nouvelle candidature sur la même offre | Chaque réouverture porte son auteur et sa date | 1 | D-060 |

### 7.10 Organisations et membres — `F-ORG`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-ORG-01 | Création d'une organisation : nom, catégorie (privée, publique), secteur d'activité, description, missions, valeurs, siège et implantations ; contenu complet fixé dans l'App Flow après étude de pages comparables | Le nom seul ne confirme rien | 1 | D-024, D-053 |
| F-ORG-02 | Demande de confirmation : adresse e-mail au nom de l'organisation vérifiée, ou à défaut contrôle renforcé par l'administration, et justificatif ; état visible (brouillon, en examen, complément demandé, confirmée, refusée) | Le motif d'un refus est communiqué ; une nouvelle demande reste possible | 1 | A-04, D-061 |
| F-ORG-03 | Chaque organisation dispose d'une page de profil, visible des talents qu'elle sollicite et depuis ses offres publiées | — | 1 | P, D-053 |
| F-ORG-04 | Membres à comptes individuels ; responsabilités cumulables : responsable, recruteur, analyste institutionnel | Un compte partagé n'est pas nécessaire au travail d'équipe | 1 | D-024 |
| F-ORG-05 | Le responsable invite, retire et répartit les rôles dans l'enveloppe accordée | Il ne peut pas s'attribuer un service ou un périmètre non accordé | 1 | D-034 |
| F-ORG-06 | Une invitation n'accorde rien avant son acceptation et ne donne pas plus que l'enveloppe au moment de l'acceptation | — | 1 | P |
| F-ORG-07 | Synthèse des droits effectifs de chaque membre : service, rôle, périmètre, période | — | 1 | P |
| F-ORG-08 | Tableau de bord de l'organisation sur sa propre activité : offres ouvertes, candidatures reçues, sollicitations envoyées et part de réponses, entretiens, propositions, prises de fonction | Calculé sur ses seules démarches ; aucune statistique du vivier pour une organisation privée | 1 | D-020, D-061 |
| F-ORG-09 | Remplacement du responsable sans partage d'identifiants | — | 1 | P |

### 7.11 Analyses institutionnelles — `F-INST`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-INST-01 | Les analyses ne sont accessibles qu'aux membres ayant le rôle analyste dans une organisation dont le service est activé | Une organisation privée ne peut pas recevoir ce service | 1 | D-020 |
| F-INST-02 | Vue d'ensemble : population couverte, date d'observation, profils distincts, part de données manquantes ou anciennes | Chaque chiffre affiche son dénominateur et sa date | 1 | D-034 |
| F-INST-03 | Compétences et parcours : répartition par domaine, spécialité, compétence, établissement, diplôme, niveau d'expérience | Une personne à plusieurs formations compte pour un profil ; la définition dit quand les sommes dépassent le total | 1 | P |
| F-INST-04 | Disponibilités à venir : fins de formation prévues et disponibilités déclarées par période et type d'opportunité, avec l'ancienneté des confirmations | Une fin prévue n'est présentée ni comme diplôme, ni comme disponibilité | 1 | D-020 |
| F-INST-05 | Qualité du renseignement : part de profils ayant renseigné chaque champ, distribution des dates de confirmation, déclarations de bourse distinctes des confirmations | Pas de score unique de fiabilité | 1 | P |
| F-INST-06 | Suites professionnelles connues : démarches, propositions acceptées, prises de fonction déclarées ou confirmées, comptées séparément | Aucune attribution causale automatique à Fabara | 1 | P |
| F-INST-07 | Protection des petits groupes : masquage ou regroupement, y compris contre la déduction par différence entre filtres | Une valeur masquée, inconnue et zéro sont trois affichages distincts ; seuil : 5 profils | 1 | P, D-063 |
| F-INST-08 | Un graphique agrégé ne mène jamais à une liste nominative pour un utilisateur sans rôle recruteur | — | 1 | D-034 |
| F-INST-09 | Le périmètre de données accordé limite toutes les vues ; un filtre restreint, n'étend jamais | — | 1 | D-034 |
| F-INST-10 | Chaque vue rappelle qu'elle décrit le vivier Fabara, pas une population nationale | — | 1 | D-034 |
| F-INST-11 | Comparaison entre les besoins publiés et le vivier : pour les compétences indispensables des offres publiées, nombre de profils du périmètre qui les déclarent, par compétence, offre et secteur | Correspondance par le référentiel de compétences, pas par l'IA ; seules les offres publiées comptent ; masquage des petits groupes ; présentée comme signal de faible couverture sur la plateforme, pas comme pénurie nationale | 1 | D-020, D-049 |
| F-INST-12 | Question en langage naturel sur toutes les données du vivier couvert par le partenariat : l'assistant analyse librement (croisements, comparaisons, projections, explications) en écrivant ses propres requêtes sur une copie des données sans noms ni coordonnées | Le chiffre vient d'une requête exécutée, consultable par l'analyste ; aucun nom ni coordonnée ; masquage des petits groupes sur tout résultat ; chaque question journalisée ; aucune donnée personnelle envoyée au modèle ; une projection n'est jamais présentée comme une observation ; des questions suggérées sont proposées | 1 | A-03, D-046, D-049, D-062 |
| F-INST-13 | Exports, avec périmètre, réserves et restrictions conservés | Droit distinct de la consultation | 2 | A-03 |
| F-INST-14 | Lecture par grands secteurs du pays : chaque indicateur se filtre et se répartit par secteur ; une compétence du référentiel est rattachée à un ou plusieurs secteurs ou marquée transversale ; une offre est rattachée à un secteur (F-OPP-12) | Un profil compte dans un secteur s'il déclare au moins une compétence de ce secteur, et peut compter dans plusieurs ; la définition l'affiche ; liste des secteurs configurable ; huit secteurs au lancement : mines, énergie, infrastructures (eau comprise), agriculture, santé, numérique, finance, industrie | 1 | D-050, D-101 |

### 7.12 Administration Fabara — `F-ADM`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-ADM-01 | File de confirmation des organisations : justificatifs, vérifications effectuées, décision motivée | Chaque décision porte son auteur et sa date | 1 | A-04 |
| F-ADM-02 | Fiche de partenariat : organisme, objet, usages, référence de l'accord, période, interlocuteurs, état | Une référence d'accord ne présume pas sa signature | 1 | P, `07_Dev/09` |
| F-ADM-03 | Configuration des services, populations, catégories de données et actions, préparée en brouillon puis activée explicitement | Modifier un brouillon ne change pas les droits actifs ; l'activation montre les ajouts et retraits | 1 | D-034 |
| F-ADM-04 | Ensembles de permissions préconfigurés, décomposables et relisibles | Pas de « tout accorder » opaque ; un nouveau module n'est pas ajouté d'office aux anciens partenariats | 1 | P |
| F-ADM-05 | Réduction, renouvellement, suspension ciblée, expiration, avec motif et auteur | L'expiration de l'analyse ne coupe pas un recrutement encore autorisé | 1 | P |
| F-ADM-06 | L'activation des services est indépendante de tout paiement | Aucun paiement en ligne dans cette version | 1 | A-05 |
| F-ADM-07 | Traitement des signalements : consultation, décision, suspension éventuelle d'une organisation | Une suspension ne supprime pas l'historique | 1 | A |
| F-ADM-08 | Gestion du référentiel de compétences : rapprocher les termes proposés, gérer les synonymes, rattacher les compétences aux grands secteurs (F-INST-14) | Pas de fusion automatique de termes proches | 1 | D-032, D-050 |
| F-ADM-09 | Journal des actions sensibles (confirmations, habilitations, accès d'assistance, suspensions) | Consultable, non modifiable | 1 | P |
| F-ADM-10 | Gestion des données de démonstration (section 11) | — | 1 | D-038 |
| F-ADM-11 | Rôles internes à Fabara (qui confirme, qui active un partenariat) | Au lancement, un seul administrateur suffit ; la séparation des rôles est prévue | 1 | QO-11, D-212 |
| F-ADM-12 | L'administration crée l'espace d'une institution partenaire, ou reprend l'organisation existante, et invite son responsable | Aucune institution ne s'inscrit elle-même ; l'invitation n'accorde que l'enveloppe active au moment de l'acceptation (F-ORG-06) | 1 | D-052 |

### 7.13 Notifications — `F-NOT`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-NOT-01 | Notifications dans l'application et par e-mail | WhatsApp et SMS en phase 2 | 1 | A-07 |
| F-NOT-02 | Talent : nouvelle sollicitation, réponse ou message, changement de repère, proposition, offre clôturée, invitation à actualiser | — | 1 | A-07 |
| F-NOT-03 | Organisation : nouvelle candidature, réponse à une sollicitation, message, résultat de la confirmation, invitation de membre | — | 1 | A-07 |
| F-NOT-04 | Institution : activation, modification ou expiration d'un service | — | 1 | P |
| F-NOT-05 | L'utilisateur règle ses préférences d'e-mail par catégorie | Les messages de sécurité du compte ne sont pas désactivables | 1 | P |
| F-NOT-06 | Une notification confirme une opération ; elle ne détermine jamais un droit | — | 1 | P |
| F-NOT-07 | Notifications WhatsApp ou SMS | — | 2 | A-07 |

### 7.14 Pages publiques — `F-PUB`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-PUB-01 | Page d'accueil présentant le service aux talents, aux employeurs et aux institutions | Le message porte sur la valeur réelle : outils gratuits, visibilité choisie, accès aux employeurs ; Fabara se présente sous son propre nom, sans promettre d'emploi | 1 | P |
| F-PUB-02 | Liste et pages des offres publiées | — | 1 | F-OPP-11 |
| F-PUB-03 | Pages de portfolio publiées | — | 1 | F-PFL-02 |
| F-PUB-04 | Pages légales : conditions d'utilisation, confidentialité, contribution aux statistiques | Rédaction simple, sans blocage de la conception (D-037) | 1 | P |

---

## 8. Règles métier transverses

Ces règles valent partout : écrans, recherches, suggestions, notifications, fichiers et exports.

| ID | Règle | Source |
|---|---|---|
| RM-01 | Inconnu n'est ni zéro, ni non, ni refus. Une information non renseignée s'affiche comme non renseignée | D-026, D-032 |
| RM-02 | Une date prévue ne produit jamais un fait : ni diplôme obtenu, ni fin de bourse, ni disponibilité | D-032 |
| RM-03 | Déclaré, pièce fournie et vérifié sont trois états distincts ; une vérification porte sur une information précise, pas sur le profil entier | D-019, D-032 |
| RM-04 | Une suggestion de l'IA ou un import n'entre dans le profil qu'après confirmation du talent | P |
| RM-05 | L'IA n'invente ni diplôme, ni compétence, ni employeur, ni résultat chiffré, ni disponibilité, ni condition d'offre | P |
| RM-06 | Être découvert n'est pas candidater ; accepter de discuter n'est pas candidater ; une proposition acceptée n'est pas une prise de fonction ; un clic externe n'est pas un dépôt | D-021 à D-023 |
| RM-07 | Le silence ne vaut ni refus ni clôture | D-023 |
| RM-08 | Ce qui a été transmis est figé ; le profil vivant, la version transmise et le portfolio publié sont trois objets distincts | D-031, D-033 |
| RM-09 | Un droit se vérifie à chaque accès, y compris lien direct, fichier, suggestion, compteur et export ; un écran resté ouvert ne conserve pas un droit retiré | P |
| RM-10 | Aucune organisation ne voit les démarches d'une autre ; aucun membre n'hérite d'une démarche par simple connaissance d'un identifiant | D-023 |
| RM-11 | Une organisation privée n'accède jamais aux statistiques institutionnelles | D-020 |
| RM-12 | Un paiement ne crée pas de droit ; une confirmation d'identité ne crée pas de droit analytique ; seule une activation explicite le fait | D-034 |
| RM-13 | Les données de démonstration ne servent jamais aux analyses réelles et sont supprimées après le concours (section 11) | D-038, D-048 |
| RM-14 | Aucune fonctionnalité étudiante n'est payante ni bridée pour pousser à payer ; des limites d'usage anti-abus restent possibles, identiques pour tous et sans offre payante | D-010 |
| RM-15 | Une personne n'est jamais fusionnée avec une autre sur la ressemblance du nom | P |

---

## 9. Droits et accès

La matrice détaillée est dans [`07_Developpement/08_MATRICE_DES_DROITS_V0.md`](../07_Developpement/08_MATRICE_DES_DROITS_V0.md). En résumé :

| Ressource | Talent | Recruteur (privé ou public) | Analyste institutionnel | Responsable d'organisation | Administration Fabara |
|---|---|---|---|---|---|
| Son profil, ses CV, son portfolio | Gère | Selon visibilité et partage | Non, par ce seul rôle | Non, par ce seul rôle | Assistance tracée |
| Recherche de profils | — | Profils visibles, dans le périmètre | Avec rôle recruteur en plus | Avec rôle recruteur en plus | Non |
| Démarches | Les siennes | Celles de son organisation, selon affectation | Non | Selon rôle supplémentaire | Assistance tracée |
| Statistiques du vivier | Non | Non | Selon habilitation | Avec rôle analyste en plus | Configure |
| Attestations de bourse | Dépose | Non | Non | Non | Vérification (phase 2) |
| Services de l'organisation | — | — | — | Répartit dans l'enveloppe | Accorde et active |

Les partenaires institutionnels ont vocation à recevoir un accès très étendu aux informations utiles à leurs missions ; la configuration le permet, dans le respect de la visibilité choisie par les talents et de la séparation des démarches (D-034).

---

## 10. Intelligence artificielle

### 10.1 Usages en phase 1

| Usage | Pour | Garde-fou |
|---|---|---|
| Extraction d'un CV ou d'un profil LinkedIn importé | Talent | Tout est proposé, rien n'est intégré sans confirmation ; champs incertains signalés |
| Aide à la rédaction (présentation, expériences, projets, compétences) | Talent | Propositions modifiables ; aucune invention |
| Adaptation d'un CV à une offre (sélection, ordre, formulations) | Talent | Ne crée aucune expérience ni compétence |
| Recherche par sens (synonymes, termes voisins) | Talent, recruteur | N'élargit jamais le périmètre d'accès |
| Explication des rapprochements | Talent, recruteur | Raisons et points à confirmer visibles |
| Aide à la rédaction d'une offre | Recruteur | Part du besoin exprimé ; pas de diagnostic des besoins (D-004) |
| Assistant institutionnel : analyse libre des données du partenariat, à partir d'une question posée en français | Analyste | Copie des données sans noms ; le chiffre vient d'une requête exécutée ; masquage appliqué (F-INST-12, D-062) |

### 10.2 Phase 2

L'assistant institutionnel, d'abord prévu ici, passe en phase 1 (D-049). Aucun autre usage de l'IA n'est réservé à la phase 2.

### 10.3 Principes

- L'IA assiste, elle ne décide pas : aucune candidature, aucun contact, aucune exclusion, aucune décision de recrutement ne repose sur elle seule.
- Elle n'est jamais la source d'un diplôme, d'une compétence ou d'une disponibilité.
- Son coût doit rester compatible avec la gratuité étudiante (D-010) ; le TRD dimensionne les modèles et les limites anti-abus.

---

## 11. Données de démonstration

Le concours se déroule sur le service réel, **fabara.tech**, alimenté pour l'occasion par un jeu de démonstration (D-038) : les organisations réelles des écrans, avec leurs avis publics à leurs dates, et des personnes inventées (D-137). Il n'y a ni instance séparée ni cloisonnement : au moment du concours, aucun acteur réel n'est encore inscrit. Le jeu est supprimé le dimanche 29 novembre 2026 (D-048).

| ID | Exigence |
|---|---|
| F-DEMO-01 | Le jeu de démonstration couvre les quatre espaces : comptes, profils, CV, organisations, offres, démarches, partenariats |
| F-DEMO-02 | Après le concours, le jeu de démonstration est supprimé, ainsi que les indicateurs calculés à partir de lui ; rien n'en sert aux analyses réelles |
| F-DEMO-03 | L'espace institution est démontré sur des indicateurs calculés à partir du jeu de démonstration |
| F-DEMO-04 | Les organisations du jeu sont réelles, celles des écrans et du prototype ; leur présence sur Fabara est composée et se dit : chaque page porte la mention « Exemple de démonstration » pendant le concours, les offres du jeu ne sont pas indexées par les moteurs de recherche, aucun logo n'est repris et aucune organisation n'est présentée comme partenaire (D-137) |
| F-DEMO-05 | Les personnes de démonstration sont inventées ; aucune ne reprend l'identité d'une personne réelle |
| F-DEMO-06 | Le jeu se génère, se réinitialise et se supprime d'un seul geste, par le script qui l'injecte |
| F-DEMO-07 | Des comptes prêts à l'emploi permettent d'entrer dans chaque espace pendant le pitch sans saisir de vraies données |

---

## 12. Exigences de qualité

Les valeurs chiffrées (temps de réponse, volumes, disponibilité) seront fixées dans le TRD.

| ID | Exigence |
|---|---|
| Q-01 | **Téléphone d'abord.** Chaque écran est conçu et relu d'abord à 390 px de large, avec la même exigence de composition que sur ordinateur |
| Q-02 | **Connexion modeste.** Les parcours principaux restent utilisables avec une connexion lente ; un brouillon en cours n'est pas perdu en cas de coupure |
| Q-03 | **Qualité perçue.** Interface moderne et soignée, à la hauteur d'un service premium ; direction fixée dans l'UX/UI design |
| Q-04 | **Accessibilité.** Contrastes suffisants, navigation au clavier, libellés explicites, textes lisibles sur téléphone |
| Q-05 | **Sécurité.** Bonnes pratiques de sécurité sur l'authentification, les fichiers et les accès ; tout droit vérifié côté serveur (RM-09) |
| Q-06 | **Traçabilité.** Les actions importantes portent un auteur, un contexte d'action et une date |
| Q-07 | **Fiabilité des documents.** Les PDF sont fidèles à l'aperçu sur chaque modèle |
| Q-08 | **Langue.** Interface en français, prête à accueillir d'autres langues sans refonte |
| Q-09 | **Évolutivité.** Ajouter un pays de formation, un type d'organisation ou un service institutionnel se fait par configuration ou par ajout, sans refonte |
| Q-10 | **Deux supports.** Les fonctions sont conçues pour être servies plus tard à des applications mobiles (D-039) |

---

## 13. Phases

Le projet ne se réduit pas à un MVP. Les phases ordonnent la réalisation ; elles ne retirent rien à l'ambition.

### Phase 1 — Version du concours (27 et 28 novembre 2026)

Les quatre espaces fonctionnent réellement de bout en bout, sur le web, pour les boursiers et anciens boursiers formés au Maroc : toutes les exigences marquées « 1 » ci-dessus. Le plan d'implémentation ordonne leur réalisation par dépendances. Il sert d'abord le chemin de la démonstration, les trois temps ci-dessous, puis le reste des quatre espaces ; ce qui n'est pas prouvé en machine le mardi 24 novembre 2026 au soir ne se montre pas en direct, et les quatre espaces complets restent la cible de l'ouverture aux vrais comptes (D-218).

**Démonstration prévue en trois temps**, sur le jeu de démonstration :
1. Une talent importe son CV, corrige les informations extraites, produit un CV soigné, active sa visibilité.
2. Une organisation recherche par compétence, comprend pourquoi le profil ressort, envoie une sollicitation contextualisée ; la talent répond depuis son téléphone ; la démarche apparaît des deux côtés.
3. Une analyste institutionnelle voit les compétences et les disponibilités à venir du vivier par secteur, avec couverture et date, sans accès nominatif ; elle repère un besoin publié que le vivier couvre mal, puis pose sa question en français à l'assistant.

### Phase 2 — Approfondissement

Applications mobiles ; vérification du rattachement au dispositif ; exports pour les institutions ; recherches enregistrées et alertes ; notifications WhatsApp et SMS ; paiement en ligne des offres organisations, si le modèle commercial le retient.

### Phase 3 — Extension

Autres pays de formation ; éventuelle ouverture à d'autres publics, sur décision du fondateur (D-015).

---

## 14. Indicateurs de réussite

Fabara réussit quand un boursier trouve sa place dans une organisation guinéenne grâce à son profil, et quand une institution s'appuie sur le vivier pour décider. Les mesures ci-dessous suivent ce chemin ; leurs cibles chiffrées seront fixées au lancement.

| Acteur | Ce qu'on mesure |
|---|---|
| Talent | Profil enrichi au-delà de l'inscription ; CV exporté ; visibilité activée ; candidature ou réponse à une sollicitation ; disponibilité confirmée dans la durée |
| Organisation | Organisation confirmée ; offre publiée ; profils examinés ; taux de réponse aux sollicitations ; entretiens et propositions enregistrés |
| Institution | Vue consultée pour une question précise ; restitution utilisée dans une décision identifiable |
| Produit | Part de profils à disponibilité récente ; part d'imports confirmés sans ressaisie lourde ; signalements traités |
| Impact | Prises de fonction de boursiers en Guinée issues d'une démarche Fabara |

Chaque étape se mesure pour elle-même : un compte, un entretien et une embauche sont trois résultats distincts, et c'est le dernier qui compte.

---

## 15. Dépendances vers les documents suivants

| Document | Ce que ce PRD lui transmet |
|---|---|
| TRD | Exigences de qualité Q-01 à Q-10, sécurité des droits (RM-09), usages IA (section 10), support mobile futur (D-039), séparation des données de démonstration |
| App Flow | Parcours de la section 6, à détailler écran par écran avec statuts et historique |
| UX/UI design | Quatre espaces, pages publiques, modèles de CV et gabarits de portfolio, téléphone d'abord, qualité premium |
| Schéma du backend | Objets et règles des sections 7 et 8, en s'appuyant sur les notes V0 de `07_Developpement/` |
| Plan d'implémentation | Exigences de phase 1, à ordonner par dépendances et à vérifier d'un bloc |

---

## 16. Arbitrages du 8 novembre

Pris pendant la rédaction du PRD et validés avec lui par le fondateur (D-041).

| ID | Arbitrage |
|---|---|
| A-01 | Remplacé par D-040 : le nom définitif est Fabara, domaine fabara.tech |
| A-02 | Quatre espaces prêts au concours : talent, organisation, institution, administration Fabara |
| A-03 | Phase 1 : cœur complet des quatre espaces ; phase 2 : mobile, vérification, langage naturel, exports, paiement ; phase 3 : autres pays. Le langage naturel et la comparaison besoins–vivier passent en phase 1 (D-049) |
| A-04 | Confirmation des organisations par revue manuelle dans l'administration, sur adresse professionnelle vérifiée et justificatif ; sans adresse au nom de l'organisation, le justificatif suffit avec un contrôle renforcé (D-061) |
| A-05 | Aucun paiement en ligne en phase 1 ; accord conclu hors plateforme puis activation par l'administrateur |
| A-06 | Messagerie rattachée à chaque démarche ; coordonnées personnelles jamais révélées automatiquement |
| A-07 | Notifications dans l'application et par e-mail en phase 1 ; WhatsApp ensuite |
| A-08 | Champs obligatoires d'une offre listés en F-OPP-02 ; rémunération facultative, « non précisée » si absente |
| A-09 | IA en phase 1 : import, aide à la rédaction, recherche par sens avec explications, aide à la rédaction d'offre à partir du besoin exprimé |
| A-10 | Interface en français ; CV rédigé en français ou en anglais par le talent, sans traduction automatique (D-041) |
| A-11 | Tous les profils du périmètre contribuent aux statistiques agrégées, jamais nominativement, avec masquage des petits groupes ; l'explication est une page légale (D-129) |
| A-12 | Données de démonstration marquées, isolées et supprimables d'un geste ; marquage et isolement retirés par D-048, suppression d'un geste maintenue |
| A-13 | Durées de conservation : principe posé, valeurs fixées par D-209 (schéma du backend, chapitre 12) |

Les exigences marquées `A` sans numéro (blocage d'une organisation, signalement, un portfolio par talent, suspension) sont rattachées à ces arbitrages et validées avec eux.

---

## 17. Questions ouvertes

| ID | Question | Bloc concerné | Bloque la phase 1 ? |
|---|---|---|---|
| QO-01 | Offres commerciales pour les entreprises et les institutions : contenu, prix, modalités | Services commerciaux | Non (A-05) |
| QO-02 | Tranchée : Fabara, fabara.tech (D-040) | Identité | — |
| QO-03 | Méthode précise de confirmation : justificatifs acceptés, délais, contestation | Organisations | Non, la revue manuelle suffit au lancement |
| QO-04 | Tranchée : indicateurs de l'organisation sur sa propre activité (D-061, F-ORG-08) | Organisations | — |
| QO-05 | Cabinets de recrutement agissant pour plusieurs clients | Organisations | Non |
| QO-06 | Vérification du rattachement au dispositif : sources, sens du sigle « CNAB » entendu oralement | Éligibilité | Non (phase 2) |
| QO-07 | Tranchée : seuil de masquage de 5 profils (D-063, F-INST-07) | Analyses | — |
| QO-08 | Tranchée : ce qu'une organisation a reçu dans une démarche s'efface 24 mois après sa clôture ; journal et questions à l'assistant, 5 ans ; notifications, 12 mois ; compte jamais vérifié, 30 jours (D-209 ; schéma du backend, chapitre 12) | Transverse | — |
| QO-09 | Fréquence des invitations à actualiser | Profil | Non |
| QO-10 | Plusieurs portfolios par talent | Portfolio | Non |
| QO-11 | Tranchée : quatre rôles internes cumulables, administration générale, confirmation, partenariats et modération ; au lancement, le fondateur tient l'administration générale (D-212) | Administration | — |
| QO-12 | Tranchée : réouverture et nouvelle candidature (D-060, F-DEM-15) | Démarches | — |
| QO-13 | Tranchée : l'organisation garde ses démarches en cours, qu'elle lit, auxquelles elle répond et qu'elle clôt ; elle ne publie, ne cherche ni ne sollicite plus (D-213) | Démarches | — |
| QO-14 | Suivi nominatif institutionnel au-delà du recrutement | Analyses | Non |
| QO-15 | Missions non rémunérées : admises ou non | Opportunités | Non |
| QO-16 | Tranchée : huit grands secteurs, mines, énergie, infrastructures (eau comprise), agriculture, santé, numérique, finance, industrie (D-101) ; le rattachement des compétences se fait dans le référentiel (F-ADM-08) | Analyses | — |

---

## Historique

| Version | Date | Changements |
|---|---|---|
| 0.1 | 8 novembre 2026 | Première rédaction à partir du corpus (D-001 à D-039) et des arbitrages A-01 à A-13 |
| 0.2 | 8 novembre 2026 | À la demande du fondateur : problème, vision et apport réécrits autour de Fabara ; retrait des autres dispositifs et des réserves tirées des lacunes de sources ; indicateurs reformulés autour de l'impact |
| 1.0 | 8 novembre 2026 | Validation du fondateur (D-041) ; nom définitif Fabara, fabara.tech (D-040) ; traduction automatique des CV retirée |
| 1.1 | 8 novembre 2026 | Démonstration sur une instance séparée demo.fabara.tech (D-043) ; F-DEMO-01, 02, 06 et 07 reformulées |
| 1.2 | 8 novembre 2026 | Plus d'instance séparée : démonstration sur fabara.tech, données fictives supprimées après le concours (D-048) ; section 11 réécrite. Un cloisonnement dans la base, proposé par Claude, a été rejeté par le fondateur avant validation |
| 1.3 | 8 novembre 2026 | Comparaison besoins–vivier et assistant institutionnel en phase 1 (D-049) ; lecture des indicateurs par grands secteurs, F-INST-14 et F-OPP-12 ajoutées, F-ADM-08 étendue, QO-16 ouverte (D-050) |
| 1.4 | 8 novembre 2026 | Import du CV ou du profil LinkedIn dès les premiers pas, F-CV-11 en phase 1 (D-051) ; institutions créées par l'administration, F-ADM-12 ajoutée (D-052) ; page de profil des organisations, F-ORG-01 et 03 précisées (D-053) |
| 1.5 | 8 novembre 2026 | Import LinkedIn par le lien du profil, F-CV-11 précisée (D-055) ; organisme public employeur précisé dans l'App Flow (D-054) |
| 1.6 | 8 novembre 2026 | Réouverture et nouvelle candidature, F-DEM-15 ajoutée, QO-12 tranchée (D-060) |
| 1.7 | 8 novembre 2026 | Confirmation des organisations sans adresse à leur nom, F-ORG-02 et A-04 précisés ; indicateurs de l'organisation, F-ORG-08 précisée, QO-04 tranchée (D-061) |
| 1.8 | 8 novembre 2026 | Assistant institutionnel d'analyse libre sur une copie sans noms, F-INST-12 et section 10.1 réécrites (D-062) ; seuil de masquage de 5 profils, F-INST-07 précisée, QO-07 tranchée (D-063) |
| 1.9 | 10 novembre 2026 | Huit grands secteurs, la finance et l'industrie ajoutées à la liste provisoire ; F-INST-14 précisée, QO-16 tranchée (D-101) |
| 1.10 | 13 novembre 2026 | Un compte par rôle, section 5.1 et F-CPT-02 (D-126) ; la contribution aux statistiques hors de l'inscription, F-INS-07 et A-11 (D-129) ; jeu de démonstration sur les organisations réelles des écrans, dites démo, section 11 et F-DEMO-04 (D-137) |
| 1.11 | 15 novembre 2026 | Décisions du schéma du backend et du plan d'implémentation reportées (D-220) : conservation et suppression, F-CPT-05, A-13 et QO-08 (D-209) ; service de recrutement expiré, QO-13 (D-213) ; le chemin de la démonstration d'abord et le gel du 24 novembre, section 13 (D-218) |
| 1.12 | 15 novembre 2026 | Rôles internes de l'administration, QO-11 tranchée et F-ADM-11 (D-212), reportés sur l'accord du fondateur (D-225) |
| 1.13 | 16 novembre 2026 | Une figure publiée a son format pour le téléphone, F-PFL-08 (D-190), reportée à la clôture de la passe mobile (D-248) |
