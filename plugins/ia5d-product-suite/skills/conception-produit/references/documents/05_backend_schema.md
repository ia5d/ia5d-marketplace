# 05 — Backend Schema, le schéma du backend

Exemples : `../exemples/fabara/05_Backend_Schema_extraits.md` (chapitres choisis du document de 7 000
lignes : 107 tables, 80 listes fermées, 925 champs) et `05_INVENTAIRE_extrait.md`.

## Ce qu'il dit

Il dit **ce que le produit enregistre, dans quel état, et qui a le droit de le lire ou de l'écrire**.
Chaque table, champ, relation, état et index existe parce qu'une exigence du PRD, une étape de l'App Flow
ou une décision du registre le demande, et sa fiche le dit. Il ne choisit ni écran (UX/UI) ni ordre de
réalisation (plan). Aucune ligne de l'application : le schéma Prisma et le SQL sont des annexes de
référence que le développement reprendra.

## Le niveau attendu

Celui d'une vraie startup qui met son produit en ligne : fiable de bout en bout. Tout manque qui touche
les données se comble avant la validation, parce que le développement ne peut pas partir sur un trou.
Ce qui ne touche pas les données (tarifs, réglementaire, partenariats à conclure) reste hors du document.

## Un atelier à côté du document

`05_Backend_Schema/` garde ce qui a servi à l'écrire : `LISEZMOI.md` (où est quoi, comment vérifier),
`INVENTAIRE_DES_DONNEES.md`, `QUESTIONS.md` (questions, réponses, choix de méthode, écarts relevés dans
les documents validés), le relevé des données de chaque planche, les sources du schéma par domaine, le
SQL, les outils de vérification. Le document se lit seul ; l'atelier sert à le prouver et à le modifier.

## 1. L'inventaire des données, d'abord

Pour chaque étape de l'App Flow et chaque exigence du PRD : ce qui est lu, ce qui est écrit, qui en a le
droit, et la règle à tenir.

```markdown
| Étape | Lit | Écrit | Qui | Note |
|---|---|---|---|---|
| INS-05 | TexteLegal | Compte, ProfilTalent, AcceptationTexteLegal, JournalAudit | V | Situation enregistrée comme déclaration (F-INS-04) |
```

Une légende des acteurs (V visiteur, T talent, REC recruteur, ADM administration, SYS le système…) et des
tables transverses (journal, notifications, idempotence) précède les tableaux. Une étape qui ne lit ni
n'écrit rien le dit (« rien ») avec sa raison. Ce que les documents validés ne suffisent pas à traduire
devient une question.

## 2. Les questions, une à une

Cardinalités, états et passages, durées de conservation, suppression et anonymisation, ce que voit
chaque rôle, versions et historiques, données de démonstration. Chacune avec la recommandation de Claude
et sa raison ; le fondateur tranche le produit, Claude tranche la méthode. Les écarts entre une planche et
un document se tranchent en senior (le document prime sur un libellé d'écran) et s'écrivent.

## 3. Structure du document

| N° | Chapitre | Contenu |
|---|---|---|
| 1 | Ce que le schéma garantit | Tableau : règle du PRD ou du registre → ce qui la tient dans le schéma → **filet en base** (contrainte, unicité partielle, déclencheur) → chapitre |
| 2 | Conventions | Deux niveaux de garantie (le cœur décide, la base tient un filet) ; noms ; identifiants (UUID v7), instants avec fuseau, codes ISO, montants ; vide = inconnu ; liste fermée ou table de référence ; états, périodes et auteurs ; règles de suppression ; usage du JSON ; révisions |
| 3 | Les domaines et leurs relations | Tableau des domaines et de leurs tables ; diagramme Mermaid `erDiagram` de la colonne vertébrale ; **cardinalités arrêtées**, chacune avec sa règle et sa source |
| 4 | Les tables | Par domaine : listes fermées, puis une fiche par table (ci-dessous) |
| 5 | Les machines à états | Une par objet qui change d'état : états, passages permis, qui les déclenche, ce qui est refusé |
| 6 | Les index et la recherche | Index par table ; ce que la recherche lit ; signaux (texte, fautes, sens) ; droits dans la requête ; montée en charge |
| 7 | Les droits | Les conditions d'un droit lues dans les tables ; ce que chaque requête porte ; **qui lit, qui écrit, table par table** ; le filet en base |
| 8 | Les fichiers | Fiche en base et objet à part ; liens temporaires ; qui lit quoi |
| 9 | Journal, idempotence, tâches de fond | Ce qui se trace, pour qui ; ne rien faire deux fois ; tâches rejouables ; notifications |
| 10+ | Chapitres propres au produit | Fabara : analyses institutionnelles, masquage, copie sans noms |
| — | Données de démonstration | Comment elles naissent, se repèrent et se suppriment d'un geste |
| — | Conservation et suppression | Durées ; suppression d'un compte ; effacement ; sort de chaque table |
| — | Décisions, choix et écarts | Décisions prises pour le schéma, choix de méthode `M-nn`, écarts relevés dans les documents validés (à reporter après accord), ce que la vérification prouve et ne prouve pas |
| A | Annexe : schéma Prisma de référence | Complet, valide |
| B | Annexe : SQL complémentaire | Ce que Prisma ne décrit pas : extensions, contraintes de contrôle, unicités partielles, déclencheurs, rôles, recherche |
| — | Historique | Versions |

## Fiche d'une table

```markdown
#### Compte

Table `compte`. Une personne qui se connecte. Le compte porte soit un profil talent, soit des
appartenances à des organisations, jamais les deux.

Source : D-030, D-126, F-CPT-01 à F-CPT-06, INS-05, INS-11.

- <Règle à tenir, et qui la tient : le cœur, et le filet en base.>
- <Ce que devient la ligne à la suppression.>

| Champ | Type | Contrainte | Sens |
|---|---|---|---|
| `nature` | liste `NatureCompte` | obligatoire | Talent ou représentant (D-126) |

Index : (userId).
```

## Principes qui ont tenu sur Fabara

- Le cœur métier décide ; la base refuse elle-même ce qu'aucun code ne doit jamais écrire (version figée
  réécrite, démarche rangée sous une autre organisation, compte de la mauvaise nature).
- Vide veut dire inconnu : pas de valeur par défaut sur une colonne métier facultative.
- Ce qui a été transmis est figé dans sa propre ligne (version, instantané).
- Une période passée n'est jamais effacée : c'est elle qui dit qui avait quel droit, quand.
- Aucun droit recopié dans la session ; un rôle se lit sur ses dates à chaque requête.
- Une liste devient un type quand elle est une règle du produit, une table quand l'administration la fait
  évoluer sans mise en ligne.
- Tout ce qui se cherche, se compte ou se filtre est une colonne, pas du JSON.

## Vérification

- `verifier_tracabilite.py` : chaque étape et chaque exigence a sa ligne à l'inventaire ; chaque table
  porte une source ; les tables citées à l'inventaire existent dans le document.
- `prisma validate` sur l'annexe A, dans un dossier jetable (sans projet ni base).
- Mieux : exécuter le schéma et son SQL sur un PostgreSQL jetable (PGlite, conteneur) et éprouver chaque
  règle du filet par une écriture interdite qui doit échouer pour la bonne raison.
- Dire ce qui n'est pas prouvé : comportement sur la base gérée réelle et ses migrations, performances à
  volume réel, algorithmes décrits et non codés.

## Après validation

Décision de validation ; les écarts relevés dans les documents validés sont reportés, sur accord du
fondateur, par une nouvelle version de chacun ; prompt de reprise du plan d'implémentation.
