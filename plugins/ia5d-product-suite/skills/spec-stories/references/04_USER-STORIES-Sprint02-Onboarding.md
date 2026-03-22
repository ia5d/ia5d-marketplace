# USER STORIES — Sprint 02 : Onboarding & Deep Research

**AI B2B Prospector**
**Mars 2026**

---

## PRÉAMBULE — YOUSSEF CONFIGURE SON RADAR

Youssef vient de créer son compte sur AI B2B Prospector. Il arrive sur l'onboarding. Il ne sait pas encore ce que l'outil va faire exactement, mais la promesse est claire : un agent IA qui va surveiller le web marocain à sa place.

Youssef est fondateur de Miratti Bags — maroquinerie de luxe contemporaine, ateliers à Casablanca et Fès, distribution internationale. Son marché B2B : les boutiques de luxe, les hôtels 5 étoiles, les distributeurs internationaux, les salons du cuir, et les entreprises qui cherchent du corporate gifting premium.

Il n'a pas envie de remplir 15 champs. Il veut que ça aille vite. Il veut que l'IA fasse le boulot.

Ce document raconte comment Youssef configure son radar — en 3 minutes, sans friction.

---

## EPIC 1 — MON ENTREPRISE EN 30 SECONDES

L'IA doit comprendre qui je suis et ce que je fais. Mais je n'ai pas envie de rédiger ma fiche entreprise. Je donne le minimum, et l'IA se débrouille.

---

### US-O01 : Renseigner le nom de mon entreprise et mon site web

**En tant que** Youssef, venant de terminer son inscription

**Je veux** renseigner uniquement le nom de mon entreprise et mon site web

**Afin de** passer à la suite le plus vite possible — l'IA s'occupe du reste.

**Scénario :**

Youssef arrive sur `/onboarding?step=1`. Il voit un écran épuré avec une icône Building2 violette, le titre "Parlons de votre entreprise" et un sous-titre expliquant que l'agent IA va explorer le web pour lui. Deux champs seulement : "Nom de votre entreprise" et "Site internet" (optionnel). Il tape "Miratti Bags", puis "https://miratti.ma". Il voit l'encart Deep Research IA en bas qui explique ce qui va se passer. Il clique "Suivant". Un toast discret apparaît : "Deep Research lancé..." avec une icône Sparkles animée. Il passe immédiatement à l'étape 2 — pas d'attente.

**Critères d'acceptation :**

- Écran épuré : seulement 2 champs + encart informatif
- Nom entreprise obligatoire (min 2 caractères)
- Site web optionnel — helper text "Optionnel — aide l'IA à mieux comprendre votre activité"
- Encart Deep Research IA affiché avec bordure gradient violet→cyan
- Clic "Suivant" → sauvegarde en BDD → Deep Research déclenché en arrière-plan
- Toast "Deep Research lancé..." (2 secondes, auto-dismiss)
- Transition immédiate vers étape 2 (pas d'attente)
- `onboarding_step = 2` mis à jour en BDD

---

### US-O02 : Laisser l'IA enrichir mon profil sans effort

**En tant que** Youssef

**Je veux** que l'agent IA explore le web pour construire automatiquement mon profil business complet

**Afin de** ne jamais avoir à rédiger moi-même ma description, mes produits, mes clients types, mes mots-clés ou mes concurrents.

**Scénario :**

Youssef a cliqué "Suivant" à l'étape 1. Pendant qu'il remplit les étapes 2 et 3, l'agent OpenClaw "deep-research" travaille en arrière-plan. Il explore miratti.ma (accueil, à propos, collections, contact), cherche "Miratti Bags Maroc" sur le web, consulte des articles de presse (Médias24, TelQuel, L'Économiste), et synthétise les résultats. 5 minutes plus tard, Youssef reçoit une notification in-app : "Votre profil a été enrichi par l'IA". S'il va dans Paramètres, il trouve 3 blocs pré-remplis :

**Bloc "Votre entreprise" :** secteur "Cadeaux d'entreprise / Maroquinerie de luxe", spécialisation "Sacs en cuir haut de gamme, savoir-faire artisanal marocain", description percutante de Miratti en 2-3 phrases, taille "PME", ville "Casablanca", année de création 2019.

**Bloc "Votre cible idéale" :** secteurs cibles (Hôtellerie/Tourisme, Retail, Distribution), tailles cibles (PME, ETI, GE), localisations (Casablanca, Marrakech, National), décideurs visés (DG/CEO, Directeur Achats, Directeur Marketing).

**Bloc "Contexte business" :** produits/services (sacs en cuir, accessoires luxe, corporate gifting), problèmes résolus ("Marques de luxe cherchant du made in Morocco premium", "Hôtels 5 étoiles voulant des cadeaux clients sur-mesure"), clients idéaux ("Boutiques de luxe, hôtels premium, groupes de distribution international"), mots-clés (maroquinerie, cuir, luxe, artisanat, corporate gifting, Made in Morocco), périodes fortes (Q4, Fin d'année, Ramadan), concurrents (AMDIE artisans, autres marques maroquinerie marocaine).

Tout est modifiable. Youssef ajuste 2 mots-clés et c'est parfait.

**Critères d'acceptation :**

- Le Deep Research s'exécute en arrière-plan sans bloquer l'onboarding
- Le profil est enrichi en 3 blocs : company (secteur, spécialisation, description, taille, ville, année création), icp (secteurs cibles, tailles, localisations, décideurs), business_context (produits/services, problèmes résolus, clients idéaux, mots-clés, saisonnalité, concurrents)
- Notification in-app "Profil enrichi par l'IA" quand le DR est terminé
- Résultats consultables et modifiables dans Paramètres (3 sections distinctes)
- Si le DR échoue → pas de blocage, profil vide modifiable manuellement
- `deep_research_status` = COMPLETED (ou FAILED si erreur)
- Résultat brut stocké dans DeepResearchResult pour audit

---

## EPIC 2 — MES CIBLES EN 2 MINUTES

Je sais quelles entreprises m'intéressent. Je veux les ajouter vite, une par une, et passer à la suite.

---

### US-O03 : Ajouter mes entreprises cibles rapidement

**En tant que** Youssef

**Je veux** ajouter les entreprises que je veux surveiller en tapant leur nom et optionnellement leur site

**Afin de** que l'agent IA sache exactement qui surveiller pour moi.

**Scénario :**

Youssef arrive à l'étape 2. Titre : "Quelles entreprises surveiller ?". Il voit un formulaire en ligne avec deux champs et un bouton "Ajouter". Il tape "Royal Mansour Marrakech" + "https://royalmansour.com" et clique Ajouter. La row apparaît instantanément avec un avatar "R", le nom en bold, et le site en dessous. Il enchaîne : "Inwi" (sans site) → "OCP Group" + "https://ocp.com" → "Four Seasons Casablanca" → "BMCE Bank". 5 entreprises en 45 secondes. Chaque ajout a une animation slide-in satisfaisante. Il voit le compteur "5 entreprises ajoutées ✓" en bas. Il clique "Suivant".

**Critères d'acceptation :**

- Formulaire inline : nom (obligatoire) + site (optionnel) + bouton Ajouter
- Ajout par clic bouton OU touche Entrée
- Champs vidés automatiquement après ajout, focus retour sur le champ nom
- Chaque entreprise affichée avec : avatar (première lettre), nom bold, site (ou "Pas de site web" italic)
- Animation entrée : slide-in depuis la droite
- Pas de limite sur le nombre d'entreprises
- Compteur "{N} entreprise(s) ajoutée(s)" visible

---

### US-O04 : Supprimer une entreprise ajoutée par erreur

**En tant que** Youssef

**Je veux** pouvoir supprimer une entreprise de ma liste

**Afin de** corriger une erreur sans recommencer.

**Scénario :**

Youssef a ajouté "Bank Al-Maghrib" par erreur — c'est une institution publique, pas un prospect pour Miratti. Il clique sur l'icône poubelle à droite de la row. L'entreprise disparaît avec une animation fade-out vers la gauche. Le compteur passe de 6 à 5.

**Critères d'acceptation :**

- Icône Trash2 à droite de chaque row, grisée par défaut, rouge au hover
- Clic → suppression immédiate (pas de confirmation popup)
- Animation suppression : fade-out + slide-out gauche
- Compteur mis à jour instantanément

---

### US-O05 : Ne pas pouvoir passer sans au moins une cible

**En tant que** Youssef

**Je veux** être averti si j'essaie de passer à l'étape 3 sans avoir ajouté d'entreprise

**Afin de** comprendre que la veille a besoin d'au moins une cible.

**Scénario :**

Youssef, pressé, clique "Suivant" sans rien ajouter. Le formulaire d'ajout tremble (shake animation), un message rouge apparaît : "Ajoutez au moins une entreprise cible". Il comprend, ajoute "Royal Mansour", et peut passer.

**Critères d'acceptation :**

- Min 1 entreprise requise pour passer à l'étape 3
- Si 0 : message erreur rouge inline + shake animation sur le formulaire
- Le bouton "Suivant" ne bloque pas le clic — il affiche l'erreur

---

## EPIC 3 — MES SIGNAUX D'INTÉRÊT

Je dis à l'agent IA quels types d'événements business m'intéressent. Et si mon métier a des signaux spécifiques, je peux les décrire en texte libre.

---

### US-O07 : Sélectionner les signaux business qui m'intéressent

**En tant que** Youssef

**Je veux** voir une grille visuelle de signaux business et activer ceux qui me concernent

**Afin de** que l'agent IA ne me remonte que les événements pertinents.

**Scénario :**

Youssef arrive à l'étape 3. Titre : "Signaux d'intérêt". Il voit une grille de 9 cards avec des toggles. Chaque card a un titre et une description claire. Il active "Ouvertures" (Nouvelles filiales, bureaux ou points de vente) — la card s'illumine avec une bordure orange à gauche. Puis "Événements" (Participation à des salons ou conférences) — bordure rose. Puis "Nominations" (Nouveaux décideurs clés) — bordure bleue. Il en a 3, c'est assez pour commencer.

**Critères d'acceptation :**

- Grille 9 cards avec toggle ON/OFF chacune
- Titres et descriptions exactes (voir SPEC §5.4)
- Toggle ON : bordure gauche couleur du signal + icône colorée
- Toggle OFF : bordure standard + icône grisée
- Card entière cliquable (pas seulement le toggle)
- Raccourci "Tout sélectionner" / "Tout désélectionner" disponible

---

### US-O08 : Décrire des signaux personnalisés en texte libre

**En tant que** Youssef, dont le métier a des signaux spécifiques

**Je veux** pouvoir décrire en texte libre les événements business qui m'intéressent en dehors de la liste prédéfinie

**Afin de** que l'agent IA détecte aussi des opportunités spécifiques à la maroquinerie de luxe.

**Scénario :**

Youssef a activé 3 signaux. En dessous de la grille, il voit la section "Autres signaux à surveiller" avec un textarea. Il tape : "Ouverture de boutiques de luxe ou concept stores au Maroc, salons internationaux du cuir et de la maroquinerie (Lineapelle Milan, APLF Dubai), hôtels 5 étoiles qui lancent des boutiques retail ou des programmes de cadeaux pour leurs clients VIP." Le compteur affiche "214/500". La note en bas confirme : "Notre agent IA prendra en compte vos signaux personnalisés lors de chaque session de veille."

**Critères d'acceptation :**

- Zone texte libre sous la grille des 9 signaux
- Titre : "Autres signaux à surveiller"
- Placeholder avec exemples concrets
- Max 500 caractères avec compteur visible
- Compteur warning orange > 450, erreur rouge = 500
- Note Sparkles confirmant la prise en compte

---

### US-O09 : Valider avec soit des signaux, soit du texte libre, soit les deux

**En tant que** Youssef

**Je veux** pouvoir valider l'étape 3 avec des signaux prédéfinis, du texte libre, ou les deux

**Afin de** ne pas être bloqué si aucun signal prédéfini ne correspond à mon métier.

**Scénario A — Signaux uniquement :** Youssef active 3 signaux, ne touche pas au textarea. Clic "Terminer" → ça passe.

**Scénario B — Texte libre uniquement :** Youssef n'active aucun signal mais décrit ses signaux personnalisés dans le textarea. Clic "Terminer" → ça passe.

**Scénario C — Les deux :** Youssef active 3 signaux ET écrit du texte libre. Clic "Terminer" → ça passe.

**Scénario D — Rien :** Youssef n'active rien et ne tape rien. Clic "Terminer" → message erreur + shake.

**Critères d'acceptation :**

- Validation : min 1 toggle activé OU texte libre non vide
- Les deux ensemble → accepté
- Aucun des deux → message erreur "Sélectionnez au moins 1 signal ou décrivez vos signaux personnalisés"
- Shake animation sur la grille + la zone texte si erreur

---

## EPIC 4 — LE RADAR S'ACTIVE

L'onboarding est terminé. Je veux sentir que quelque chose d'important vient de se lancer — comme si j'avais activé un système de surveillance intelligent.

---

### US-O10 : Voir un écran de célébration à la fin de l'onboarding

**En tant que** Youssef, venant de terminer la configuration

**Je veux** voir un écran qui célèbre l'activation de mon radar et me montre un récapitulatif

**Afin de** me sentir confiant que le système est en marche et savoir quoi faire ensuite.

**Scénario :**

Youssef clique "Terminer la configuration". Transition vers un écran plein fond sombre. Une animation séquentielle se déroule : un cercle gradient bleu-violet apparaît avec un check blanc (scale-in), puis le titre "Votre radar est activé." en grand, puis le sous-titre "Notre agent IA commence sa première veille maintenant." Puis 3 stats apparaissent : "5 entreprises surveillées" (icône Target cyan), "3 signaux activés" (icône Flame rose), "En cours — Deep Research" (icône Sparkles violet). Enfin, un bouton "Accéder au dashboard" avec une note : "Les premières opportunités apparaîtront d'ici quelques heures." Des cercles concentriques très subtils pulsent en arrière-plan — effet radar.

Youssef sourit. Son radar est en marche.

**Critères d'acceptation :**

- Animation séquentielle staggered (icône → titre → sous-titre → stats → bouton)
- Stats dynamiques : nombre réel d'entreprises cibles + nombre réel de signaux activés
- Deep Research : toujours "En cours" (il tourne en arrière-plan)
- Bouton "Accéder au dashboard" redirige vers `/dashboard`
- Effet radar subtil en arrière-plan (cercles concentriques, opacité 3-5%)
- `onboarding_completed = true` en BDD
- Note "Les premières opportunités apparaîtront d'ici quelques heures"

---

### US-O11 : Voir la progression de mon onboarding à chaque étape

**En tant que** Youssef

**Je veux** voir un stepper clair qui montre où j'en suis et combien d'étapes restent

**Afin de** savoir que c'est rapide et que j'avance.

**Scénario :**

À l'étape 1, Youssef voit `[ 1● ]——[ 2 ]——[ 3 ]` — le cercle 1 pulse doucement en bleu, les cercles 2 et 3 sont grisés. Il passe à l'étape 2 : le cercle 1 devient bleu plein avec un check, la ligne entre 1 et 2 se remplit, le cercle 2 pulse. Il se dit : "Encore une étape." À l'étape 3, même logique. C'est rapide, c'est clair.

**Critères d'acceptation :**

- Stepper 3 étapes visible en haut de chaque écran
- État completed : cercle bg `#1E40AF` + check blanc + ligne pleine
- État active : cercle border `#3B82F6` + pulse + ligne gradient
- État pending : cercle border `#3F3F46` + numéro grisé
- Labels : "Votre entreprise", "Vos cibles", "Vos signaux"
- Transition animée de la ligne connector quand une étape est complétée

---

### US-O12 : Reprendre mon onboarding si je suis interrompu

**En tant que** Youssef, ayant été interrompu au milieu de l'onboarding

**Je veux** reprendre exactement là où je m'étais arrêté quand je reviens

**Afin de** ne pas perdre mes données ni refaire des étapes déjà complétées.

**Scénario :**

Youssef a complété l'étape 1 (Miratti Bags + site web) et ajouté 3 entreprises cibles à l'étape 2, puis son téléphone sonne. Il ferme le navigateur. Le lendemain, il se reconnecte. Le middleware le redirige vers `/onboarding`. Il arrive directement à l'étape 2 avec ses 3 entreprises déjà dans la liste. Il en ajoute 2 de plus et continue vers l'étape 3.

**Critères d'acceptation :**

- Chaque étape sauvegarde en BDD au clic "Suivant"
- `User.onboarding_step` reflète la dernière étape complétée
- Refresh ou reconnexion → reprise à la bonne étape
- Données des étapes précédentes rechargées depuis la BDD (pas perdues)
- Le stepper reflète correctement l'état (étapes précédentes = completed)