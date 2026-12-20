# Documents de référence : Fabara

Fabara est une plateforme qui relie les boursiers guinéens formés à l'étranger aux employeurs en Guinée,
et donne aux institutions partenaires une aide à la décision sur ce vivier. Ses six documents de
conception ont été produits avec Claude du 8 au 16 novembre 2026, selon la méthode de ce skill, puis
validés un à un par le fondateur.

Ils servent ici de **modèle de niveau** : forme, densité, ton, traçabilité. Leur contenu appartient à
Fabara et ne se recopie dans aucun autre projet.

## Ce qui est là

| Fichier | Rang | Ce qu'il montre |
|---|---|---|
| `01_PRD.md` | 01 | PRD complet, version 1.13 : problème, vision, non-objectifs, exigences en tableaux avec critères, règles métier, phases, arbitrages, questions, historique |
| `02_TRD.md` | 02 | TRD complet, version 1.6 : exigences → réponses techniques, architecture, stack avec options écartées, autorisation, IA, recherche, coûts, risques |
| `03_App_Flow/00_INDEX.md` | 03 | Index de l'App Flow : statuts, espaces, sélecteur, plan des écrans, règles transverses |
| `03_App_Flow/03_CANDIDATURE.md` | 03 | Un parcours complet sur dix : schéma, étapes par section, cas particuliers, notifications, points ouverts |
| `04_UX_UI_Design.md` | 04 | Stratégie des écrans, système de design, supports, blocs, méthode d'un bloc, inventaire de 202 écrans |
| `05_Backend_Schema_extraits.md` | 05 | Extraits du schéma (7 095 lignes au complet) : garanties, conventions, domaines, une fiche de table, machines à états, droits, conservation, décisions |
| `05_INVENTAIRE_extrait.md` | 05 | Forme de l'inventaire des données (un parcours sur dix) |
| `05_Backend_Schema_LISEZMOI.md` | 05 | L'atelier du schéma et sa vérification en machine (Prisma, PostgreSQL en mémoire, 23 contrôles) |
| `06_Implementation_Plan.md` | 06 | Plan complet, version 1.3 : socle, cycle d'un lot, 19 lots avec périmètre, « fait », vérification et preuves |
| `pilotage/2026-11-08_DEMANDE_DOCUMENTS_CONCEPTION.md` | — | La demande dictée du fondateur qui a donné la méthode (D-035) |
| `pilotage/DECISIONS_extrait_D-035_a_D-066.md` | — | Le registre au moment du PRD, du TRD et de l'App Flow : forme des décisions, blocs du TRD, validations de parcours |
| `pilotage/CADRE_DE_TRANSMISSION_AU_DEVELOPPEMENT.md` | — | La chaîne qui va du prompt fondateur à l'exécution, et les conditions de passage à l'implémentation |
| `pilotage/STANDARD_REDACTIONNEL.md` | — | Le standard d'écriture à reprendre dans chaque projet |
| `pilotage/PROMPT_BACKEND_SCHEMA.md`, `PROMPT_PLAN_IMPLEMENTATION.md` | — | Deux prompts de reprise réels, modèles du gabarit |

## Comment s'en servir

Avant d'écrire un document, lire celui de Fabara du même rang (ou ses extraits), puis le guide du skill.
Les chemins cités à l'intérieur (`../00_Pilotage/…`, `07_Developpement/…`) renvoient à l'arborescence de
Fabara et ne sont pas présents ici.
