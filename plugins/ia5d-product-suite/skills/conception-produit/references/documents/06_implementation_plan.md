# 06 — Implementation Plan, le plan d'implémentation

Exemple : `../exemples/fabara/06_Implementation_Plan.md` (version 1.3 : 19 lots couvrant 164 exigences
de phase 1, 233 étapes, 107 tables et 202 écrans ; vérifié par script).

## Ce qu'il dit

Il dit **dans quel ordre le produit se construit, et comment chaque partie se prouve**. Il ne décide rien
du produit : ce qu'aucun document ne tranche est une question. Il ne contient **aucune estimation en
heures** : un lot se décide sur son contenu, ses dépendances et la taille de ce qui se vérifie d'un bloc.

## Entrées

Les cinq documents validés, l'atelier du schéma (inventaire des données), le registre. Plus l'inventaire
de ce qui se reprend d'un projet existant, s'il y en a un, fait **en lecture seule** et vérifié.

## Avant d'écrire

1. **Inventaire du réemploi** : chaque brique reprise, ce qu'elle demande pour être adaptée, et la
   condition qu'elle repasse ses tests d'origine.
2. **Carte des dépendances** (dans `06_Implementation_Plan/`) : entre les domaines du schéma, entre les
   parcours, entre les écrans et les services. Elle se recalcule à partir de ce que chaque étape lit et
   écrit dans l'inventaire des données.
3. **Questions au fondateur**, une à une : ce qui doit tourner à la première échéance et dans quel ordre ;
   le compte et le nom du dépôt ; le report des écarts relevés par le schéma ; le partage des modèles entre
   cadrage et implémentation s'il le souhaite.

## Structure

| N° | Chapitre | Contenu |
|---|---|---|
| — | Lire ce document | Tableau « pour savoir… aller au chapitre » |
| 1 | Ce que le plan tient | Règle → ce qui la tient dans le plan → source |
| 2 | Le socle | Le dépôt (organisation du TRD, où vivent SPEC, plans, preuves, suivi) ; les environnements ; **ce que le fondateur fait lui-même** (comptes à ouvrir, clés à poser, par lot) ; l'intégration continue |
| 3 | Le cycle d'un lot | Ses temps ; ce que « fait » veut dire pour tout lot ; le bloc de vérification ; les écrans et leurs planches ; rien en ligne sans preuve |
| 4 | La carte des lots | Tableau et diagramme : lots, dépendances, ce que chacun rend montrable |
| 5 | Les lots | Une fiche par lot (ci-dessous) |
| 6 | L'ordre et le parallèle | Les suites dont dépend l'échéance ; les voies parallèles ; règles du travail en parallèle |
| 7 | Ce qui est servi à l'échéance, et ce qui suit | Jalon, gel, jour J, après |
| 8 | Où se prouve ce que le schéma n'a pas prouvé | Chaque point ouvert de la vérification du schéma, et le lot qui le prouve |
| 9 | Risques et parades | |
| 10 | Ce qui revient au fondateur, et ce qui se règle à la SPEC d'un lot | |
| 11 | Décisions, choix de méthode et écarts | Et ce que la vérification du plan prouve, et ne prouve pas |
| — | Historique | |

## Le cycle d'un lot (celui de Fabara)

| Temps | Ce qui se fait | Où cela s'écrit |
|---|---|---|
| 1. SPEC et user stories | Le couple, avec le skill `spec-stories`, depuis le périmètre du lot | `docs/specs/lot-NN/` |
| 2. Plan | Le plan d'implémentation du lot (skill `superpowers:writing-plans` s'il est installé) | `docs/plans/` |
| 3. To-do | Cases cochées au fil de l'eau ; prompt d'implémentation donné en entier | `tasks/todo.md` |
| 4. Implémentation | Tout le lot | Le dépôt |
| 5. Vérification | D'un seul bloc, une fois la dernière tâche écrite | `docs/preuves/lot-NN/` |
| 6. Preuves et leçons | Sorties rangées, leçons, prompt du lot suivant | `tasks/` |

Les trois premiers temps (cadrage) et les trois derniers (implémentation) peuvent se mener dans deux
conversations distinctes, avec un modèle adapté à chacune ; la conversation d'implémentation ne connaît
que ce que le cadrage a écrit. Un écart qui touche un document validé, un droit ou le schéma arrête
l'implémentation et revient au cadrage.

## « Fait » pour tout lot

1. Chaque étape du lot se joue de bout en bout, sur téléphone et sur ordinateur, là où l'UX/UI prévoit
   l'écran.
2. Chaque exigence du lot a un test qui porte son identifiant et vérifie son critère d'acceptation.
3. Chaque table du lot a ses lignes de la matrice des droits : pour chaque acteur, le cas permis et le
   cas refusé.
4. Chaque passage d'état ouvert par le lot est joué ; un passage absent du schéma est refusé.
5. Chaque tâche de fond est rejouée sans effet double.
6. Chaque écran est comparé à sa planche validée ; chaque écart a sa cause écrite.
7. Le to-do est coché, les preuves rangées, les leçons écrites, ce qui n'est pas couvert est dit.

## Fiche d'un lot

```markdown
### Lot 1. Comptes, espaces et droits

<Ce que le lot livre, en un paragraphe, du point de vue de ce qui devient possible.>

**Dépend de** : lot 0 (Socle).

| Périmètre | |
|---|---|
| Exigences du PRD | F-CPT-01 à F-CPT-06, F-INS-01 à F-INS-05, RM-09 |
| Étapes de l'App Flow | INS-02 à INS-06, INS-11 |
| Tables du schéma | `Compte`, `Session`, … |
| Tâches de fond | E-mails |
| Écrans | Bloc 10 : … |
| Reprise de l'existant | … |

**« Fait » veut dire, en plus des critères communs**
- <critères observables propres au lot>

**Vérification propre au lot**
- <lignes de la matrice des droits, refus de la base, parcours de bout en bout>

**Preuves attendues**
- <sorties, captures, e-mails rendus>
```

Les plages `X-01 à X-06` sont permises : le script les développe.

## Vérification

`verifier_tracabilite.py` prouve que chaque exigence de phase 1, chaque étape de l'App Flow et chaque
table du schéma appartient à un lot ; qu'aucun lot ne dépend d'un lot placé après lui ; que le document ne
contient aucune durée chiffrée en heures ou en jours. Montrer la sortie ; dire ce qui n'est pas vérifié.

## Après validation

Décision de validation ; création du dépôt et des comptes (par le fondateur, pour les secrets) ; prompt de
reprise du lot 0, en entier. Ensuite, chaque lot dans une conversation neuve.
