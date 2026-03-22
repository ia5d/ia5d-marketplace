# USER STORIES — Sprint Transversal : États de l'Application

**AI B2B Prospector**
**Mars 2026**

---

## PRÉAMBULE — LES MOMENTS ENTRE LES ÉCRANS

Youssef ne pense jamais aux écrans de chargement ou aux pages d'erreur. Personne n'y pense — jusqu'au moment où ils sont mal faits. Un écran blanc pendant 3 secondes, et il se demande si l'app a planté. Une page 404 générique, et il perd confiance dans le produit.

Ces écrans "entre les écrans" sont le tissu conjonctif de l'expérience. Ils doivent être invisibles quand tout va bien, rassurants quand ça charge, et utiles quand quelque chose ne va pas.

Ce document couvre les 5 états visuels que Youssef rencontrera dans AI B2B Prospector.

---

## EPIC 1 — LA PREMIÈRE IMPRESSION

Avant même de voir le login, Youssef voit le splash screen. C'est la poignée de main de l'application. Si elle est bâclée, la confiance part mal.

---

### US-S01 : Voir un splash screen premium au lancement

**En tant que** Youssef, ouvrant AI B2B Prospector pour la première fois

**Je veux** voir un écran de chargement élégant avec le nom de l'app

**Afin de** savoir que l'application charge et sentir que c'est un produit premium.

**Scénario :**

Youssef tape l'URL d'AI B2B Prospector dans son navigateur. Le fond sombre `#0A0A0B` apparaît immédiatement — pas de flash blanc. Au centre, le texte "AI B2B Prospector" apparaît en blanc bold avec un fade-in subtil. Un halo cyan diffus éclaire subtilement le texte. En dessous, une fine barre de progression (3px) avec un gradient violet→cyan glisse de gauche à droite en boucle. En bas de l'écran, une barre décorative gradient violet→cyan. Après environ 1 seconde, l'écran fait un fade-out et le login apparaît.

Youssef pense : "C'est propre."

**Critères d'acceptation :**

- Fond `#0A0A0B` immédiat (pas de flash blanc)
- Logo wordmark "AI B2B Prospector" centré, fade-in (600ms)
- Halo cyan subtil autour du texte
- Barre de progression animée sous le logo (gradient violet→cyan, glissement boucle 1.5s)
- Barre décorative gradient en bas de page
- Durée minimum 800ms
- Fade-out doux (300ms) quand le contenu est prêt
- Pas de scroll, plein écran
- Identique sur tous les breakpoints

---

## EPIC 2 — L'ATTENTE ACTIVE

Youssef attend que ses données chargent. Les opportunités sont déjà en BDD (l'agent a scanné à 6h du matin), c'est juste le temps de les récupérer. L'attente doit être courte, honnête, et visuellement cohérente.

---

### US-S02 : Voir des skeleton cards pendant le chargement du dashboard

**En tant que** Youssef, arrivant sur son dashboard le matin

**Je veux** voir des skeleton cards à la place des opportunités pendant le chargement

**Afin de** comprendre que le contenu arrive sans voir un écran vide.

**Scénario :**

Youssef se connecte le mardi matin à 8h30. Le dashboard se charge. La sidebar est déjà là avec son vrai contenu (navigation, son avatar "YG", le badge "5" sur les notifications). La zone de contenu principal affiche brièvement des skeleton cards avec un effet shimmer — 4 stat cards fantômes en haut, puis 3 opportunity cards fantômes en dessous, de plus en plus transparentes. Moins d'une seconde plus tard, les vraies données remplacent les skeletons. Les 14 opportunités détectées pendant la nuit apparaissent. Youssef commence sa journée.

Pas de faux radar, pas de fausse animation de scan — les données étaient déjà prêtes, c'est juste le temps de les afficher.

**Critères d'acceptation :**

- Sidebar et header affichés avec le vrai contenu (pas en skeleton)
- 4 stat cards skeleton en haut (shimmer) remplacées par les vraies stats
- 3 opportunity row skeletons en dessous (shimmer, opacité décroissante 0.6, 0.4, 0.2)
- Shimmer fluide (1.5s infinite)
- Transition rapide vers le vrai contenu (< 1s dans 90% des cas)
- Pas d'animation de radar ou de scan — le chargement est honnête

---

### US-S03 : Voir des skeletons cohérents sur toute page protégée

**En tant que** Youssef, naviguant vers les paramètres ou les notifications

**Je veux** voir un skeleton loading cohérent pendant le chargement

**Afin de** avoir un feedback visuel immédiat et ne pas croire que l'app a planté.

**Scénario :**

Youssef clique sur "Paramètres" dans la sidebar. Pendant une demi-seconde, il voit le skeleton générique : une sidebar en barres grises (simulant les items de navigation), un header en skeleton, et une zone de contenu avec des cards et des rows fantômes — tout animé avec le même effet shimmer violet. Puis les vrais paramètres apparaissent. Il ne l'a presque pas remarqué, mais il n'a jamais vu un écran blanc.

**Critères d'acceptation :**

- Skeleton générique affiché pour toute page du layout `(app)/`
- Sidebar entièrement en skeleton (barres grises de longueurs variées)
- Header en skeleton (barre titre + cercles)
- Zone contenu en skeleton (cards + rows avec shimmer)
- Animation shimmer cohérente avec le dashboard skeleton
- Convention Next.js : `loading.tsx` dans `(app)/`
- Transition naturelle vers le vrai contenu

---

## EPIC 3 — L'IMPASSE

Youssef s'est trompé d'URL, ou a cliqué un lien cassé. Au lieu de l'abandon, on le ramène sur la bonne route.

---

### US-S04 : Voir une page 404 utile quand je me trompe d'URL

**En tant que** Youssef, ayant tapé une mauvaise URL ou suivi un lien cassé

**Je veux** voir une page 404 claire, jolie, et avec un moyen de revenir au dashboard

**Afin de** comprendre l'erreur et reprendre mon travail sans frustration.

**Scénario :**

Youssef a un vieux bookmark vers `/opportunities/abc123` — une opportunité qui n'existe plus. La page affiche un fond sombre avec un grand "404" en filigrane (gradient violet→cyan, très transparent). Au centre, une icône boussole qui tourne lentement — comme si elle cherchait. Le titre "Page introuvable". Le texte "La page que vous cherchez n'existe pas ou a été déplacée." Deux boutons : "Retour au dashboard" (primary) et "Page d'accueil" (secondary). En bas, la barre gradient signature.

Youssef clique "Retour au dashboard" et retrouve ses opportunités.

**Critères d'acceptation :**

- "404" en grand (120px desktop) avec gradient violet→cyan à 15% opacité
- Icône Compass qui tourne lentement (8 secondes par tour)
- Titre "Page introuvable"
- Description claire
- Bouton "Retour au dashboard" → `/dashboard`
- Bouton "Page d'accueil" → `/`
- Barre gradient décorative en bas
- Logo wordmark en haut
- Accessible sans authentification
- Animations d'entrée (fade-in + translateY)

---

### US-S05 : Pouvoir accéder à la 404 même sans être connecté

**En tant que** visiteur non connecté, ayant tapé une URL incorrecte

**Je veux** voir la page 404 sans être redirigé vers le login

**Afin de** comprendre que la page n'existe pas — pas que je dois me connecter.

**Scénario :**

Un visiteur partage un lien `app.aib2bprospector.ma/xyz` sur un forum. Quelqu'un clique dessus sans avoir de compte. Au lieu de voir le formulaire de login (confusion), il voit la page 404 avec le bouton "Page d'accueil" qui le ramène vers la landing. Il comprend que le lien est cassé, pas qu'il doit s'inscrire.

**Critères d'acceptation :**

- La page 404 est publique (pas de middleware de redirection)
- Le bouton "Page d'accueil" redirige vers `/` (pas `/dashboard`)
- Pas de mention de login ou d'inscription sur la 404
- Le middleware ne capture pas les routes inexistantes

---

**Note :** L'écran de célébration post-onboarding (Welcome Celebration) est documenté dans le Sprint 02 Onboarding (`USER-STORIES-Sprint02-Onboarding.md` US-O10 et `SPEC-Sprint02-Onboarding.md` §5.5). Il n'est pas dupliqué ici pour éviter la redondance.