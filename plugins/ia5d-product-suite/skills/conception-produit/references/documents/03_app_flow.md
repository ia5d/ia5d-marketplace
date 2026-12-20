# 03 — App Flow, la cartographie des étapes

Exemples : `../exemples/fabara/03_App_Flow/00_INDEX.md` et `03_CANDIDATURE.md` (un parcours sur dix ;
233 étapes au total, 235 renvois entre étapes vérifiés).

## Ce qu'il dit

Il dit **par quelles étapes passe chaque acteur**, écran par écran : ce que fait la personne, ce que fait
le produit, quelles exigences l'étape sert, et son statut. Un écran nommé ici dit **ce qu'il permet**,
pas à quoi il ressemble : l'apparence relève de l'UX/UI.

## Un dossier évolutif, pas un fichier

L'App Flow est un dossier : un index et un fichier par parcours. Il s'écrit et se valide **un parcours à
la fois** (Fabara : D-056 à D-066, un parcours par décision). Chaque nouvelle décision, même prise plus
tard (au schéma, au plan), s'y reporte avec sa date. C'est le document qui vit le plus longtemps.

## Entrées

PRD et TRD validés, registre. Les parcours de bout en bout du PRD (section 6) donnent la liste de départ.

## L'index (`00_INDEX.md`)

1. En-tête : entrées (avec versions), documents suivants, phrase de fonction.
2. **Lire ce dossier** : tableau des statuts d'étape (Décidée, Proposée, Ouverte) ; contenu d'un parcours ;
   règle des identifiants (jamais réutilisés ; une étape retirée reste dans l'historique).
3. **Parcours** : tableau fichier, parcours, espaces, état (« Validé (D-xxx) »).
4. **Organisation de l'application** : les espaces (qui y entre, statut) ; le sélecteur d'espace ou de
   rôle et ses règles ; le **plan des écrans** par espace (écran, contenu principal, rôle requis,
   parcours) ; les **règles transverses** (droit vérifié à chaque écran et lien direct, page
   indisponible qui ne confirme pas l'existence d'une ressource, brouillons sauvegardés, téléphone
   d'abord, règles des e-mails).
5. Historique daté.

## Un parcours (`NN_NOM.md`)

| Partie | Contenu |
|---|---|
| En-tête | État (« Validé par le fondateur le … (D-xxx) »), acteurs, exigences servies (plages `F-…`, `RM-…`, `D-…`) |
| Objectif | Ce que l'acteur obtient, et la règle qui protège le parcours, en trois phrases |
| Schéma | Diagramme Mermaid `flowchart TD` des écrans et des bifurcations |
| Sections A, B, C… | Un tableau d'étapes par moment du parcours |
| Cas particuliers | Cas, comportement, statut |
| Notifications | Événement, destinataire, canal, statut |
| Points ouverts | Renvois aux `QO-xx`, et ce qui est renvoyé à la SPEC d'un lot |
| Historique | Date, changement |

Forme d'une étape :

```markdown
| ID | Écran | Le talent | Fabara | Exigences | Statut |
|---|---|---|---|---|---|
| CAN-13 | Envoi | Confirme | Un double appui ne crée qu'une candidature ; un échec n'affiche jamais « transmise » ; la démarche naît au repère « candidature transmise » | F-DEM-01, F-DEM-09, TRD 5.2 | Décidé |
```

- Les colonnes « Le <acteur> » et « <Produit> » séparent le geste de la réponse du système.
- La colonne Fabara/produit porte les règles qui comptent : idempotence, échec, état créé, ce qui est
  figé, ce qui n'est jamais montré.
- Statut détaillé quand il le faut : « Contenu décidé ; tri décidé (D-058) », « Proposé ».
- Un renvoi à une étape d'un autre parcours se fait par son identifiant (« parcours 05, DEM-17 »).

## Brainstorming

Pour chaque parcours, avant de le rédiger : les manques que le PRD laisse (que se passe-t-il au retour,
au refus, au silence, au double clic, à la suppression, au changement de rôle) et les propositions de
Claude. Après rédaction, le fondateur valide le parcours « propositions comprises » ou les corrige ;
la décision de validation énumère les propositions retenues.

## Qualité attendue

- Chaque exigence de phase 1 du PRD qui a un geste apparaît dans au moins une étape.
- Chaque étape a au moins une exigence ou une décision, sinon elle est proposée.
- Les cas limites sont des étapes ou des cas particuliers, pas des oublis : aucun résultat, accès refusé,
  lien direct vers une ressource fermée, compte non vérifié, rôle retiré en cours de route.
- Les notifications sont listées par parcours, avec leur canal.

## Vérification

`verifier_tracabilite.py` : identifiants d'étapes uniques dans tout le dossier ; exigences citées
existantes au PRD ; exigences de phase 1 couvertes par au moins une étape ; renvois vers des étapes qui
existent ; décisions citées présentes au registre.

## Après validation de chaque parcours, puis de l'ensemble

Une décision par parcours validé ; l'index à jour ; après le dernier : prompt de reprise de l'UX/UI.
