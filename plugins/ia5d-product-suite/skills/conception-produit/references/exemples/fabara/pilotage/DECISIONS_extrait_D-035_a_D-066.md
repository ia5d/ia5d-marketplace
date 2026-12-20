> Extrait du registre des décisions de Fabara : D-035 (la méthode) à D-066 (l'App Flow complet). Le registre complet dépasse 250 décisions.

## D-035 — Six documents de conception avant toute ligne de code
Date : 8 novembre 2026. Statut : instruction explicite du fondateur, organisation proposée par Claude et validée.

Avant le développement, Claude produit six documents, dans cet ordre : PRD (exigences produit), TRD (exigences techniques : stack web et mobile, base de données, déploiement), App Flow (cartographie des étapes de l'application), UX/UI design, schéma du backend, plan d'implémentation. Chaque document est précédé d'un brainstorming avec le fondateur sur les décisions qu'il ne peut pas inventer. Viendront ensuite les logos et les documents de charte.

Les documents sont rangés dans `12_Conception_produit/`. L'App Flow est un dossier évolutif : un index et un fichier par parcours, chaque étape portant son statut (décidée, proposée, ouverte) et un historique daté. Les décisions prises pendant ces brainstormings s'ajoutent à ce registre, qui reste unique.

Le dossier `11_Dossier_fondateur/` et sa mission restent confiés à Codex ; Claude ne les rédige pas. Les décisions et propositions existantes servent de matière aux six documents sans être réputées validées au-delà de leur statut. D-029 reste applicable : aucun développement avant ces documents.

## D-036 — Stack choisie après analyse
Date : 8 novembre 2026. Statut : précision explicite du fondateur.

Aucune technologie n'est retenue par défaut, ni parce que Fabara CV utilise Next.js, TypeScript et Prisma, ni parce qu'un outil de rédaction recommande une stack habituelle. Le TRD compare les options sur les besoins du projet et justifie chaque choix. Le réemploi de l'existant est un critère parmi d'autres ; s'il conduit à Next.js après analyse, ce choix sera retenu.

## D-037 — Questions réglementaires et hébergement non bloquants
Date : 8 novembre 2026. Statut : précision explicite du fondateur.

La conception ne s'encombre pas des questions réglementaires. Les données peuvent être hébergées sur un serveur à l'international ; le choix d'hébergement se fera plus tard selon les moyens disponibles. Les bonnes pratiques de sécurité et les règles de visibilité et d'accès déjà décidées (D-016, D-020, D-031, D-034) restent des exigences produit.

## D-038 — Version du concours : tous les espaces opérationnels, données de démonstration
Date : 8 novembre 2026. Statut : choix explicite du fondateur.

Pour le concours, tous les espaces sont réellement prêts : une personne peut créer un compte et utiliser le service. La démonstration s'appuie sur des données fictives injectées pour l'occasion. Il ne s'agit donc pas d'une maquette : les parcours fonctionnent de bout en bout. Le PRD doit distinguer les données de démonstration des comptes réels, afin que les uns ne se mélangent pas aux autres ni aux analyses institutionnelles.

## D-039 — Le web d'abord, le mobile préparé sans code
Date : 8 novembre 2026. Statut : choix explicite du fondateur.

La priorité actuelle est la version web, qui sera développée pour le concours. Le mobile n'est pas abandonné : une publication sur l'App Store ou le Play Store reste une possibilité, sans être un objectif d'ici le concours. Pour le mobile, le travail actuel se limite aux décisions de stack dans le TRD et au design des interfaces ; aucun code mobile n'est écrit à ce stade.

Le TRD doit concevoir l'architecture pour les deux supports, notamment la question d'un backend unique servi au web et aux futures applications mobiles. Le fondateur attend une recommandation argumentée de Claude sur ce point avant de décider.

## D-040 — Nom définitif : Fabara
Date : 8 novembre 2026. Statut : choix explicite du fondateur.

Le nom définitif du projet est **Fabara**, avec le domaine **fabara.tech**. Cette décision remplace la mention « nom de travail » et clôt la question du nom. L'identité visuelle et les logos se construisent sur ce nom.

## D-041 — PRD validé et arbitrages associés
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le PRD (`12_Conception_produit/01_PRD.md`, version 1.0) et les arbitrages A-02 à A-13 qui y figurent : quatre espaces opérationnels au concours, phasage, confirmation manuelle des organisations, absence de paiement en ligne en phase 1, messagerie par démarche, notifications dans l'application et par e-mail, champs obligatoires des offres, usages de l'IA en phase 1, contribution agrégée de tous les profils du périmètre aux statistiques avec masquage des petits groupes, isolement des données de démonstration, principe de conservation sans durées fixées. A-01 est remplacé par D-040.

Modification demandée : la traduction d'un CV en anglais par l'IA est retirée. Un talent peut toujours rédiger lui-même un CV en anglais ; l'interface reste en français.

## D-042 — Socle technique : un backend unique pour le web et le mobile
Date : 8 novembre 2026. Statut : recommandation de Claude validée par le fondateur (TRD, bloc 1).

Toutes les règles métier vivent dans un cœur isolé, exposé par une API versionnée dont le web est le premier client et l'application mobile le second. Au lancement, cette API est servie par l'application web, en une seule mise en ligne ; le cœur reste séparé pour pouvoir devenir un service indépendant sans réécriture. Un seul langage, TypeScript, du serveur au mobile. Next.js pour le web, choisi pour le rendu des pages publiques, le partage de React avec le mobile et le réemploi possible de l'éditeur et du moteur de rendu de Fabara CV. Expo (React Native) pour les futures applications mobiles. Le site, pensé pour le téléphone, est installable sur l'écran d'accueil (PWA).

Écartés : la logique enfermée dans l'application web, qui laisserait le mobile sans API ; les applications branchées directement sur la base avec des règles d'accès stockées dans la base, trop difficiles à tester pour ce modèle de droits ; SvelteKit, Nuxt, Django ou Laravel full-stack, Flutter et les applications natives séparées.

## D-043 — Données, recherche, fichiers et démonstration
Date : 8 novembre 2026. Statut : recommandation de Claude validée par le fondateur (TRD, bloc 2).

- Base PostgreSQL, écrite avec Prisma, avec du SQL direct pour la recherche et les statistiques. Écartés : MongoDB, Firestore, MySQL.
- Recherche dans PostgreSQL, sans moteur séparé : mots exacts, tolérance aux fautes et recherche par sens (pgvector), avec les droits appliqués dans la même requête, pour que le retrait de visibilité soit immédiat. Écartés : Meilisearch, Typesense, Elasticsearch, Algolia ; à réévaluer au-delà de plusieurs centaines de milliers de profils.
- Statistiques institutionnelles calculées dans la base et stockées par date de calcul, avec le masquage des petits groupes appliqué au calcul ; pas d'entrepôt de données séparé.
- Fichiers dans un stockage objet compatible S3, Cloudflare R2 de préférence ; tous privés, servis par liens temporaires après vérification des droits.
- Tâches de fond dans une file d'attente durable, de préférence logée dans PostgreSQL (pg-boss) ; outil définitif fixé avec l'hébergement.
- Messages des démarches rafraîchis automatiquement quand la démarche est ouverte ; temps réel permanent reporté.
- Démonstration sur une instance séparée, demo.fabara.tech, avec sa propre base ne contenant que des données fictives ; fabara.tech reste ouvert aux inscriptions réelles. Le PRD passe en version 1.1. *Ce point est remplacé par D-048.*

## D-044 — IA, connexion et e-mails
Date : 8 novembre 2026. Statut : recommandation de Claude validée par le fondateur (TRD, bloc 3), avec une précision sur Anthropic.

- IA par une couche d'accès indépendante des fournisseurs (SDK IA de Vercel). Anthropic est le fournisseur principal, notamment pour utiliser les crédits gratuits dont dispose le fondateur ; ces crédits sont attachés au compte et à la clé d'API Anthropic, et le fournisseur Anthropic du SDK appelle directement l'API officielle. Modèle rapide (Haiku) pour l'essentiel, modèle plus fort (Sonnet) pour les cas difficiles ; Mistral et Gemini en repli.
- Import de CV repris de la chaîne de Fabara CV : lecture sans IA des documents texte, lecture d'image pour les scans seulement, données personnelles masquées avant envoi au modèle.
- Recherche par sens avec un modèle de représentation multilingue par API, choisi après un essai comparatif (Voyage, OpenAI) sur des profils fictifs en français. Anthropic ne fournit pas ce type de modèle : ce coût n'est pas couvert par ses crédits.
- Explications des rapprochements calculées à partir des données, sans génération par l'IA.
- Gratuité protégée par des modèles peu coûteux, le cache et des limites anti-abus identiques pour tous.
- Connexion avec Better Auth : e-mail et mot de passe, code par e-mail, Google ; double vérification pour l'administration et les responsables d'organisation. Les droits restent calculés par le cœur métier. Écartés : Clerk, Auth.js.
- E-mails avec Resend et React Email, depuis fabara.tech authentifié ; WhatsApp par l'API officielle de Meta en phase 2. Écartés pour l'instant : Brevo, Amazon SES.

## D-045 — Hébergement, tâches de fond et suivi
Date : 8 novembre 2026. Statut : recommandation de Claude validée par le fondateur (TRD, bloc 4).

Services gérés, sans serveur à administrer : Vercel (formule Pro pour l'usage commercial) pour le site et l'API ; Neon pour PostgreSQL (la base séparée de démonstration prévue ici est retirée par D-048) ; Cloudflare R2 pour les fichiers ; Inngest pour les tâches de fond, qui remplace pg-boss parce que Vercel n'offre pas de programme permanent ; région Europe de l'Ouest ; Sentry pour les erreurs et PostHog pour l'usage. Écartés : serveur loué administré soi-même, Railway, Render, Fly, Cloudflare Workers. Les montants seront chiffrés dans l'étude financière, reportée par le fondateur.

## D-046 — Une aide à la décision institutionnelle de très haut niveau
Date : 8 novembre 2026. Statut : exigence explicite du fondateur.

L'aide à la décision mise à la disposition de l'administration guinéenne doit être de très haut niveau, avec des technologies à la hauteur, pour que les institutions en tirent pleinement parti ; elles sont des clientes payantes. Le TRD conçoit l'espace institution en conséquence : indicateurs définis et versionnés, tableaux de bord interactifs, projections des disponibilités, assistant IA interrogeant les seules données autorisées, restitutions exportables, sans déroger à la visibilité choisie par les talents ni à la protection des petits groupes (D-034).

## D-047 — TRD validé
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le TRD (`12_Conception_produit/02_TRD.md`, version 1.0), y compris les choix marqués « proposé » : monorepo pnpm et Turborepo, API REST versionnée avec contrat OpenAPI, autorisation unique dans le cœur métier, Upstash Redis pour les limites d'usage, Cloudflare Turnstile, ESCO comme point de départ du référentiel de compétences, cibles de performance de la section 13. Les questions techniques QT-01 à QT-06 restent ouvertes à leur moment.

Question en attente : l'assistant institutionnel en langage naturel et la comparaison besoins–vivier passent-ils de la phase 2 à la version du concours ? Réponse : oui (D-049).

## D-048 — Démonstration sur fabara.tech, sans instance séparée
Date : 8 novembre 2026. Statut : choix explicite du fondateur ; remplace le dernier point de D-043 et la base séparée mentionnée en D-045.

Pas de sous-domaine ni d'instance de démonstration : tout tourne sur fabara.tech, avec un seul compte par service (Vercel, Neon, R2, Inngest et les autres). Les données fictives du concours sont injectées sur fabara.tech et supprimées ensuite. Motif du fondateur : ne pas ouvrir et gérer deux comptes pour chaque service.

Pas de cloisonnement des données fictives dans la base : au moment du concours, aucun acteur réel n'est encore inscrit, le système ne contient que des données fictives. Le cloisonnement proposé par Claude a été rejeté par le fondateur pour ce motif. Après le concours, les données fictives sont supprimées, avec les indicateurs calculés à partir d'elles. PRD 1.2 (section 11) et TRD 1.1.

## D-049 — Comparaison besoins–vivier et assistant institutionnel dès le concours
Date : 8 novembre 2026. Statut : recommandation de Claude validée par le fondateur.

La comparaison entre besoins publiés et vivier (F-INST-11) et l'assistant en langage naturel (F-INST-12) passent de la phase 2 à la phase 1. Motif : sans eux, le jury verrait des graphiques, pas une aide à la décision de haut niveau (D-046).

La comparaison compte, pour les compétences indispensables des offres publiées, les profils du vivier qui les déclarent. La correspondance passe par le référentiel de compétences, pas par l'IA ; la protection des petits groupes s'applique ; le résultat signale une faible couverture sur Fabara, pas une pénurie nationale. L'assistant suit la conception du TRD (section 9.4) : il choisit l'indicateur et les filtres dans le catalogue autorisé de l'analyste, et le chiffre affiché vient du calcul, jamais du texte du modèle. Les exports restent en phase 2. Écarté : tout laisser en phase 2.

## D-050 — Lecture des indicateurs par grands secteurs du pays
Date : 8 novembre 2026. Statut : recommandation de Claude validée par le fondateur.

Chaque compétence du référentiel est rattachée à un ou plusieurs grands secteurs du pays, ou marquée transversale ; chaque offre est rattachée à un secteur. Tous les indicateurs institutionnels se lisent par secteur, pour répondre à des questions de politique nationale, par exemple « combien de talents disponibles l'an prochain pour les infrastructures ». Aucune nouvelle technologie : une correspondance tenue dans le référentiel.

Liste provisoire : mines, énergie, infrastructures, agriculture, santé, numérique. La liste définitive est à fixer avec le fondateur (QO-16). Écarté : brancher un outil d'analyse générique (Metabase, Power BI) sur la base, qui contournerait la protection des petits groupes et donnerait un rendu générique.

## D-051 — Premiers pas par import : CV ou profil LinkedIn
Date : 8 novembre 2026. Statut : choix explicite du fondateur ; méthode d'import LinkedIn à confirmer.

Plutôt que de demander beaucoup d'informations, les premiers pas proposent d'abord d'importer son CV ou son profil LinkedIn : la plupart des étudiants ont déjà l'un ou l'autre. Les informations extraites, confirmées par le talent (RM-04), alimentent le profil, qui sert ensuite aux CV, au portfolio et aux autres usages. La saisie à la main reste possible. L'import LinkedIn, prévu en phase 2 (F-CV-11), passe en phase 1.

Recommandation de Claude, en attente de réponse : importer le PDF que LinkedIn permet de télécharger depuis son profil, ou le texte du profil collé par le talent ; ne pas aller chercher les données à partir du lien du profil, LinkedIn interdisant la collecte automatique de ses pages et son accès officiel ne fournissant que le nom, l'e-mail et la photo. *Méthode tranchée par D-055 : le lien du profil.*

## D-052 — Institutions partenaires : pas d'inscription libre
Date : 8 novembre 2026. Statut : précision explicite du fondateur.

Une institution partenaire ne crée pas elle-même son compte sur Fabara : son espace est créé par l'administration Fabara, dans le cadre du partenariat, et son responsable y est invité. Le parcours d'entrée et de connexion des institutions est décrit dans l'App Flow (parcours 01 pour l'entrée, 08 pour l'administration). Cette précision complète D-024 et D-034.

## D-053 — Une page de profil pour chaque organisation
Date : 8 novembre 2026. Statut : demande explicite du fondateur ; contenu détaillé à fixer.

Chaque organisation présente sur Fabara dispose d'une page de profil : nom, secteur d'activité, description, missions, valeurs, siège et implantations, au minimum. Le contenu complet et la présentation se fixent dans le parcours 06 de l'App Flow, après une étude des pages d'entreprise de services comparables, demandée par le fondateur.

## D-054 — Organisme public employeur : espace libre, analyses par partenariat
Date : 8 novembre 2026. Statut : recommandation de Claude validée par le fondateur.

Un organisme public qui veut seulement recruter ouvre lui-même un espace d'organisation, catégorie publique, comme une entreprise, avec la même confirmation (D-024). Les fonctions institution (analyses, comparaison besoins–vivier, assistant) ne s'activent que par un partenariat avec Fabara ; l'administration reprend alors cet espace au lieu d'en créer un second (D-052).

## D-055 — Import LinkedIn par le lien du profil
Date : 8 novembre 2026. Statut : choix explicite du fondateur ; tranche la méthode laissée ouverte en D-051.

Le talent colle le lien de son profil LinkedIn ; Fabara récupère les informations du profil par un connecteur Apify, puis les présente au talent pour confirmation (RM-04). L'export PDF et le texte collé, recommandés par Claude, ne sont pas retenus. Si la récupération échoue, l'import de CV et la saisie à la main restent proposés. Le connecteur précis est choisi après un essai (TRD, QT-07).

## D-056 — Parcours 01 de l'App Flow validé
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le parcours 01 (inscription et compte) et l'index de l'App Flow, propositions comprises : question de bourse avant toute donnée personnelle ; « Autre pays » traité comme hors périmètre ; vérification de l'e-mail par code dans le parcours ; deux entrées sur l'accueil et « Devenir partenaire » pour les institutions ; double vérification par application pour l'administration, au choix pour les responsables, étendue aux analystes institutionnels ; transmission de la responsabilité avant suppression du compte ; dernier espace rouvert à la connexion. Le plan des écrans de l'index est retenu comme base de travail. La rédaction se poursuit parcours par parcours.

## D-057 — Parcours 02 de l'App Flow validé
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le parcours 02 (profil, CV, portfolio et visibilité), propositions comprises : confirmation « Il s'agit de mon profil » avant la récupération LinkedIn ; revue de l'import avec éléments retenus par défaut, sauf champs incertains, et sans fusion automatique ; premier CV créé d'un geste après l'import ; compétences sans niveau, langues avec quatre niveaux ; duplication d'un CV et bascule édition–aperçu sur téléphone ; adresse du portfolio en prénom-nom, absent des moteurs de recherche sauf choix du talent ; rubriques visibles par défaut sans la déclaration de bourse ; proposition d'activer la visibilité après le premier CV exporté.

## D-058 — Parcours 03 de l'App Flow validé
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le parcours 03 (recherche d'offres et candidature), propositions comprises : filtres par secteur et par catégorie d'employeur ; tri par pertinence ou par date de publication ; affichage « candidature transmise » et création d'un CV d'un geste au moment de candidater ; rappel non bloquant des pièces demandées et message d'accompagnement facultatif, sans lettre de motivation imposée ; adaptation d'un CV sur une copie ; question « Avez-vous déposé votre candidature ? » au retour d'une procédure externe ; avertissement si l'offre change après candidature ; offre clôturée lisible par lien direct sans candidature ; e-mail de confirmation de candidature ; offres d'une organisation bloquée toujours visibles du talent.

## D-059 — Parcours 04 de l'App Flow validé
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le parcours 04 (recherche de talents et sollicitation), propositions comprises : filtre par secteur ; prénom et nom affichés aux recruteurs, jamais les coordonnées ; lien vers le portfolio si le talent l'a inclus ; signalement d'une démarche existante avant une nouvelle sollicitation ; rôle, pertinence et message obligatoires, lieu et calendrier renseignés ou « pas encore connu », pertinence pré-remplie, rappel de la procédure officielle pour un poste public ; aperçu avant envoi ; limite quotidienne de sollicitations et aucune nouvelle sollicitation pour la même opportunité après un refus ; raison d'un refus privée par défaut ; proposition au talent de mettre à jour sa disponibilité ; un seul rappel sans réponse ; fin des échanges en cours lors d'un blocage ; un recruteur absent des recherches de sa propre organisation.

## D-060 — Parcours 05 de l'App Flow validé ; réouverture des démarches
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le parcours 05 (suivi des démarches), propositions comprises : ordre et filtres des listes, vue par repère pour une opportunité ; bouton de partage des coordonnées ; passage à « échanges en cours » sur réponse ou étape enregistrée ; entretien enregistré avec confirmation du talent et rappel la veille ; réponses à une proposition ; question sur la prise de fonction à la date de démarrage ; quatre issues de clôture côté organisation ; candidatures externes déclarées visibles de l'organisation, qui peut en confirmer la réception.

Cette validation tranche QO-12 : la partie qui a clôturé une démarche peut la rouvrir, avec trace ; un talent qui a retiré sa candidature peut candidater à nouveau tant que l'offre est ouverte ; après une candidature non retenue, pas de nouvelle candidature sur la même offre.

## D-061 — Parcours 06 de l'App Flow validé ; confirmation et indicateurs des organisations
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le parcours 06 (espace organisation), propositions comprises : champs facultatifs de la page de profil tirés de l'étude des pages d'entreprise (`02_Recherche/2026-11-08_ETUDE_PAGES_ORGANISATION.md`), sans avis ni salaires d'utilisateurs ni abonnés ; page publique après confirmation, avec la mention « organisation confirmée » et les offres ouvertes ; recherche de l'organisation avant création et demande à rejoindre ; exemples de justificatifs ; complément demandé et nouvelle demande après refus ; invitations avant confirmation, avec expiration ; plusieurs responsables et remplacement par l'administration ; duplication, aperçu, clôture automatique à l'échéance, publication ultérieure d'un besoin.

Deux points précisent des arbitrages antérieurs. A-04 est assoupli : sans adresse e-mail au nom de l'organisation, le justificatif suffit, avec un contrôle renforcé de l'administration. QO-04 est tranchée : l'organisation voit, sur sa seule activité, offres ouvertes, candidatures reçues, sollicitations envoyées et part de réponses, entretiens, propositions et prises de fonction.

## D-062 — Assistant institutionnel : analyse libre, deux limites
Date : 8 novembre 2026. Statut : demande du fondateur, modalités recommandées par Claude et validées. Précise D-046 et D-049 ; remplace la conception par catalogue du TRD 1.0 (section 9.4).

Le fondateur veut un véritable assistant d'aide à la décision, sans contrainte artificielle. L'assistant interroge librement toutes les données du vivier couvert par le partenariat de l'analyste : il croise, compare, projette et explique, sans catalogue fermé. Il écrit lui-même ses requêtes, en lecture seule, sur une copie des données sans noms ni coordonnées ; chaque chiffre vient d'une requête exécutée, consultable par l'analyste.

Deux limites demeurent : aucun nom ni aucune coordonnée pour un analyste, pour respecter la visibilité choisie par les talents (D-016, D-034) ; le masquage des petits groupes s'applique à tout résultat, et chaque question est journalisée. Aucune donnée personnelle n'est envoyée au modèle. Modèle : Claude Sonnet, Opus pour les questions difficiles, par l'API Anthropic, qui n'utilise pas par défaut les données de ses clients commerciaux pour entraîner ses modèles (page de confidentialité du 18 août 2026, vérifiée le 8 novembre) ; Fabara n'envoie aucun retour qui lèverait cette protection. Écarté : l'accès total aux profils nominatifs.

## D-063 — Parcours 07 de l'App Flow validé ; seuil de masquage
Date : 8 novembre 2026. Statut : validation du fondateur (« d'accord », puis validation de D-062).

Le fondateur valide le parcours 07 (espace institution), propositions comprises : liste des filtres ; seuil de masquage de 5 profils avec masquage complémentaire, qui tranche QO-07 ; lien « Voir les profils visibles correspondants » réservé aux membres ayant aussi le rôle recruteur ; historique des questions visible du seul analyste ; vue imprimable conservant périmètre et réserves ; calcul quotidien des indicateurs ; vues utilisables sans l'assistant. L'assistant suit D-062.

## D-064 — Parcours 08 de l'App Flow validé
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le parcours 08 (administration Fabara), propositions comprises : tableau de bord des files en attente ; signalement des organisations au nom proche pendant une confirmation ; activation à date convenue et services « en préparation » visibles du partenaire ; accès de l'administrateur limité au contenu signalé et information du talent sur le traitement de son signalement ; effets d'une suspension (plus de publication, de recherche ni de sollicitation, offres retirées de la recherche, démarches conservées) ; accès d'assistance sur autorisation de l'utilisateur, en lecture seule, pour 24 heures ; un administrateur au lancement et trois rôles prévus ensuite (confirmation, partenariats, modération) ; doublon fermé avec l'accord des responsables ; notifications de l'administration et des responsables.

## D-065 — Parcours 09 de l'App Flow validé
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le parcours 09 (pages publiques), propositions comprises : « comment ça marche » en trois étapes par public ; dernières offres sur l'accueil, masquées s'il n'y en a pas ; aucun compteur tant que les volumes réels ne sont pas significatifs ; filtres publics repris de l'espace talent ; partage d'une offre par WhatsApp ou par lien ; mention « Portfolio créé avec Fabara » ; signalement d'une page d'organisation ou d'un portfolio ; offres et pages d'organisation indexées par les moteurs de recherche, offres avec données structurées ; proposition d'installation sur l'écran d'accueil après l'inscription ; mentions légales.

## D-066 — Parcours 10 validé ; App Flow complet
Date : 8 novembre 2026. Statut : validation explicite du fondateur.

Le fondateur valide le parcours 10 (démonstration du concours), propositions comprises : volumes du jeu fictif (environ 150 profils, une douzaine d'organisations, une vingtaine d'offres, une quarantaine de démarches) ; noms d'organisations vérifiés un par un, initiales à la place des photos ; adresses e-mail des comptes fictifs sous fabara.tech ; script qui garde la liste de ce qu'il crée, réinitialise et supprime, avec contrôle final ; CV fictif pour l'import, import LinkedIn montré seulement avec le profil du fondateur ; questions à l'assistant préparées ; vidéo et partage de connexion en secours ; message aux comptes réels dont une démarche disparaît avec une offre fictive.

Avec cette validation, les dix parcours de l'App Flow sont validés (D-056 à D-066). Le document suivant est l'UX/UI design.

