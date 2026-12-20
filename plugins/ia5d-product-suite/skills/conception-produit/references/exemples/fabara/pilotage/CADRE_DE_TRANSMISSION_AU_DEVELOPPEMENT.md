# Cadre de préparation et de transmission au développement

Date : 31 octobre 2026. Statut : exigence de méthode exprimée par le fondateur ; organisation documentaire détaillée proposée par Codex.

## Finalité du travail actuel

Le brainstorming construit le cadre de référence du projet avant son développement. Il doit rendre explicites le problème, les acteurs, les résultats recherchés, les décisions et leur justification. Les agents chargés du développement doivent pouvoir rédiger un cahier des charges exigeant à partir de ce corpus, sans inventer des choix produit pour combler des silences.

Les documents peuvent être multiples, mais doivent rester cohérents, reliés et datés. La cartographie indique leur avancement ; elle ne remplace pas leur contenu. Aucune fonctionnalité de la nouvelle plateforme n'est réputée développée parce que sa conception est validée.

## Chaîne de transmission

1. Prompt fondateur et précisions du fondateur : vision, ambitions et contraintes.
2. Recherches et validation terrain : preuves, limites, contradictions et hypothèses restantes.
3. Décisions et notes de conception : compréhension du problème, acteurs, propositions de valeur, parcours et règles retenues.
4. Cahier des charges consolidé : traduction cohérente du corpus en exigences, avec renvois vers les décisions et questions ouvertes.
5. Architecture et organisation des sprints : dépendances, données, accès, composants et ordre de réalisation.
6. Exécution progressive : implémentation, vérification des critères et correction avant de poursuivre selon les dépendances.

Cette chaîne n'impose pas de terminer tous les détails du produit avant toute réalisation. Avant de commencer un ensemble de travaux, ses décisions nécessaires et ses dépendances doivent être suffisamment explicites. Les incertitudes non bloquantes restent consignées ; celles qui changent le sens du travail doivent être arbitrées avant son implémentation.

## Matière à recueillir pendant le brainstorming

Pour chaque sujet, documenter selon son importance :
- le problème concret et les éléments qui l'étayent ;
- les acteurs, leurs responsabilités et leurs besoins ;
- le résultat attendu et la valeur apportée ;
- le parcours nominal et les principaux cas particuliers ;
- les informations nécessaires, leur origine, leur visibilité et leur actualisation ;
- les règles métier et les limites retenues ;
- les dépendances et les conséquences pour les autres espaces ;
- les critères observables permettant de juger le résultat ;
- le statut : proposition, hypothèse, décision validée ou point ouvert.

Ne pas transformer ces rubriques en questionnaire mécanique. Codex propose, analyse et rédige ; le fondateur arbitre les choix structurants. Les recherches nécessaires sont cadrées pour Claude conformément à la collaboration convenue.

## Définition d'un sprint dans ce projet

Le fondateur emploie « sprint » pour désigner un dossier de travail documentaire et exécutable, réalisé étape par étape. Ce terme ne fixe pas automatiquement une durée calendaire.

Structure proposée, adaptable au volume :
- spécification : objectif, périmètre convenu, règles, données, accès et dépendances ;
- user stories : acteur, besoin, résultat et critères d'acceptation ;
- tâches et sous-tâches : ordre d'exécution et liens aux exigences ;
- vérification : scénarios, résultats attendus, preuves d'exécution et écarts ;
- suivi : avancement, décisions complémentaires et points restant ouverts.

Ces éléments peuvent être des sections d'un même fichier ou plusieurs fichiers reliés. Le format doit servir la lisibilité et la transmission.

## Conditions de passage à l'implémentation

Le bloc concerné doit avoir un objectif clair, des acteurs définis, des parcours compréhensibles, des règles métier explicites, des données et droits d'accès identifiés, des critères vérifiables et un ordre de réalisation. Les décisions structurantes nécessaires doivent être validées et les contradictions résolues.

Une question non tranchée doit rester visible. Un agent ne peut considérer une hypothèse comme validée parce qu'elle est écrite dans une note. En cas de changement de direction, mettre à jour le registre et les documents affectés, en conservant la trace de la correction.

## Références

- `PROMPT_FONDATEUR.md` : vision initiale intacte.
- `00_Pilotage/DECISIONS.md` : décisions et corrections ultérieures.
- `00_Pilotage/COLLABORATION.md` : responsabilités.
- `00_Pilotage/STANDARD_REDACTIONNEL.md` : exigences rédactionnelles.
- `00_Pilotage/cartographie-projet.html` : avancement documentaire et étapes futures.

Les notes produit et les recherches complètent ces références ; elles ne supplantent pas les décisions explicites du fondateur.
