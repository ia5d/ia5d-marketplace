# Le prompt de reprise

Chaque document se termine par le prompt qui ouvre le suivant, dans une conversation neuve. C'est la
seule mémoire qui passe d'une conversation à l'autre : il doit se suffire. Deux exemples complets sont
dans `../exemples/fabara/pilotage/` (`PROMPT_BACKEND_SCHEMA.md`, `PROMPT_PLAN_IMPLEMENTATION.md`).

Il s'écrit dans `tasks/PROMPT_<DOCUMENT>.md` et se donne **en entier** dans un bloc de code, à la
première personne du fondateur (c'est lui qui le colle).

## Gabarit

```text
Tu reprends avec moi le projet <Nom>, dans <chemin du projet>. Je suis le fondateur. <Le produit en
deux phrases : pour qui, quoi, où.> <Échéance qui pèse, s'il y en a une.>

L'objet de cette conversation : le <rang> document de conception, <nom> (<chemin du fichier>), prévu
par <D-xxx>. <Ce qui se passe en parallèle ailleurs, et ce que cela ne change pas.> La conversation finit
quand j'ai validé le document et que tu m'as donné le prompt de reprise du document suivant, <nom>,
en entier dans un bloc de code.

<Le point de départ : travail existant à reprendre plutôt qu'à refaire, s'il y en a.>

Ce que j'attends : <le niveau d'exigence, dans les mots du fondateur. Rien n'est inventé : ce qu'aucun
document ne tranche devient une question pour moi, pas un choix implicite.>

État à la reprise :

* Validés : <chaque document avec sa version et sa décision ; les chiffres qui comptent>.
* Proposé et non validé : <ce qui existe sans valoir décision>.
* Ce qui pèse directement sur ce document, déjà décidé : <les décisions clés, avec leurs numéros>.
* <Contraintes de l'environnement : pas de dépôt git, autre conversation qui écrit au registre, fins de
  ligne, etc.>

Ce qui se fait, dans l'ordre :

1. Lire (liste plus bas), en entier, avant de proposer quoi que ce soit.
2. <L'inventaire propre à ce document, et où le ranger.>
3. Relever les questions ouvertes et me les poser une à une, chacune avec ta recommandation et sa raison
   en quelques phrases ; je prends tes recommandations sur la méthode, je tranche le produit. Chaque
   réponse va au registre.
4. Rédiger le document : <les parties attendues>.
5. Vérifier d'un seul bloc, en machine : <ce que le script doit prouver>. Montrer la sortie, et dire ce
   qui n'est pas vérifié.
6. Après ma validation : le registre (lire le dernier numéro avant d'écrire), le README du dossier de
   conception, la section du document dans tasks/todo.md, le CLAUDE.md du projet (« État de la
   conception »), les leçons s'il y en a ; puis le prompt de reprise du document suivant, écrit dans
   tasks/ et donné en entier.

À lire d'abord, dans cet ordre : CLAUDE.md ; <prompt fondateur> ; 00_Pilotage/STANDARD_REDACTIONNEL.md ;
tasks/lessons.md ; 00_Pilotage/DECISIONS.md (<plages de décisions à lire en entier, puis celles qui
parlent de …>) ; <documents validés, avec les sections à lire de près>.

Comment on travaille : <les règles du fondateur : langue, messages courts, une question à la fois,
sous-agents seulement pour une lecture large, pas de build, suivi coché au fil de l'eau, preuve avant
d'annoncer>.

Hors périmètre, à ne pas toucher sans mon accord : <documents validés (un écart trouvé s'écrit et me
revient, il ne se corrige pas en silence), planches, charte, dossiers tenus par d'autres>.

Ce qui vient après : <le document suivant, puis la suite>.
```

## Règles

- Citer les versions exactes et les décisions de validation : la conversation suivante ne sait rien.
- Nommer les décisions qui pèsent sur le document, pas tout le registre.
- Donner une liste de lecture ordonnée, avec les sections à lire de près.
- Dire ce qui n'a pas été prouvé par le document précédent, pour que le suivant le reprenne.
- Pour le premier lot de développement, le prompt suit le cycle du lot fixé par le plan (SPEC et user
  stories, plan, to-do, implémentation, vérification, preuves).
