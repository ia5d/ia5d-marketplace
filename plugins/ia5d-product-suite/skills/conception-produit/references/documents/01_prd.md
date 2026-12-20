# 01 — PRD, document d'exigences produit

Exemple : `../exemples/fabara/01_PRD.md` (version 1.13, 164 exigences de phase 1, 15 règles métier,
10 exigences de qualité, 13 arbitrages, 16 questions ouvertes).

## Ce qu'il dit, et ce qu'il ne dit pas

Il dit **ce que le produit doit faire et selon quelles règles**, en exigences vérifiables. Il ne choisit
ni technologie (TRD), ni écran (App Flow et UX/UI), ni table (Backend Schema). Il traduit le registre en
exigences ; il ne le remplace pas.

## Entrées

La demande du fondateur, ses précisions, le registre, les notes de brainstorming et de recherche, les
études existantes. Inventorier les fichiers réellement lus : le PRD les cite dans son en-tête.

## Inventaire avant d'écrire

- Acteurs : qui utilise, qui décide, qui paie (souvent trois personnes différentes).
- Espaces ou rôles de l'application.
- Domaines fonctionnels, futurs préfixes `F-XXX`.
- Décisions déjà prises et propositions du corpus, avec leur statut réel.
- Contradictions entre sources : les résoudre par la priorité du registre, ou les poser en question.

## Brainstorming typique

Ce que le fondateur seul peut trancher : le périmètre et la cible de départ ; ce qui est gratuit et
payant ; ce que voit chaque acteur des autres ; les espaces prêts à la première échéance ; le phasage ;
la confirmation des comptes sensibles ; la place de l'IA ; les règles qui protègent la confiance
(visibilité, données agrégées, masquage). Les arbitrages pris pendant la rédaction deviennent `A-nn`
et se valident avec le document.

## Structure (à adapter au produit)

| N° | Section | Contenu |
|---|---|---|
| — | En-tête, fonction, statut des éléments | Tableau des marques (`D`, `A`, `P`, `QO`) |
| 1 | Le problème | Le manque concret, l'histoire qui l'incarne, un tableau « ce qu'il a / ce qui lui manque » par acteur, la réponse du produit en quelques puces |
| 2 | Vision et positionnement | Formule ; positionnement ; **non-objectifs** (ce que le produit ne fait pas) ; **anti-objectifs** (ce qu'il refuse de devenir) |
| 3 | Périmètre et cible | Par acteur : qui entre, qui n'entre pas encore, pourquoi |
| 4 | Acteurs et personas | Utilisateur, décideur, payeur ; personas ; le moment où chacun voit la valeur |
| 5 | Organisation de l'application | Comptes et rôles, espaces, modules, supports (web, mobile) |
| 6 | Parcours de bout en bout | Un parcours par acteur, en prose courte : ce que l'App Flow détaillera |
| 7 | Exigences fonctionnelles | Une sous-section par domaine `F-XXX`, en tableau (ci-dessous) |
| 8 | Règles métier transverses | `RM-nn`, valables partout : écrans, recherches, notifications, fichiers, exports |
| 9 | Droits et accès | Matrice ressource × acteur en résumé |
| 10 | Intelligence artificielle | Usages par phase, chacun avec son garde-fou ; principes |
| 11 | Données de démonstration | Si une démonstration ou un pilote est prévu : comment elles naissent et disparaissent |
| 12 | Exigences de qualité | `Q-nn` : téléphone d'abord, connexion modeste, qualité perçue, accessibilité, sécurité, traçabilité, langue, évolutivité… sans chiffres (le TRD les fixe) |
| 13 | Phases | Ce que chaque phase sert, sans retirer d'ambition ; le scénario de démonstration s'il y a une échéance |
| 14 | Indicateurs de réussite | Par acteur, du premier geste à l'impact ; cibles chiffrées fixées au lancement |
| 15 | Dépendances vers les documents suivants | Ce que le PRD transmet au TRD, à l'App Flow, à l'UX/UI, au schéma, au plan |
| 16 | Arbitrages | `A-nn` pris pendant la rédaction |
| 17 | Questions ouvertes | `QO-nn` : question, bloc concerné, bloque-t-elle la phase 1 ? |
| — | Historique | Versions |

## Forme d'une exigence

```markdown
### 7.1 Comptes et contexte d'action — `F-CPT`

| ID | Exigence | Critère d'acceptation | Ph. | Source |
|---|---|---|---|---|
| F-CPT-01 | Une personne crée un compte avec une adresse e-mail vérifiée | Un compte non vérifié ne peut ni candidater, ni solliciter, ni publier | 1 | P |
```

- **Exigence** : une capacité, du point de vue de l'utilisateur, sans technologie.
- **Critère d'acceptation** : un comportement observable, qui se teste. C'est souvent le cas limite qui
  rend l'exigence utile (« après changement d'espace, les données de l'espace précédent ne sont plus
  accessibles par lien direct »).
- **Ph.** : la phase, pour que le plan d'implémentation sache quoi couvrir.
- **Source** : `D-xxx`, `A-xx` ou `P`. Une exigence `P` ajoute un choix produit : elle est proposée.

Une règle métier transverse (`RM-nn`) se dit en une phrase nette, par opposition quand c'est utile :
« Inconnu n'est ni zéro, ni non, ni refus » ; « Être découvert n'est pas candidater » ;
« Un paiement ne crée pas de droit ; seule une activation explicite le fait ».

## Qualité attendue

- Le problème et la vision se lisent par un non-spécialiste et donnent envie : c'est la page que le
  fondateur montre. Pas de réserves tirées des lacunes de sources dans cette partie (Fabara, PRD 0.2).
- Pas de MVP imposé : la phase 1 peut être large ; les phases ordonnent.
- Chaque domaine a ses cas limites : refus, retrait, silence, doublon, suppression, droit retiré.
- Aucune exigence ne contredit le registre ; aucune donnée chiffrée n'est inventée.

## Vérification

- Identifiants uniques, sans trou injustifié ; chaque exigence a critère, phase et source.
- Chaque `D-xxx` cité existe au registre.
- Le script : `verifier_tracabilite.py` (contrôles PRD et registre).

## Après validation

Décision de validation (« le fondateur valide le PRD version 1.0 et les arbitrages A-02 à A-13 ») ;
prompt de reprise du TRD.
