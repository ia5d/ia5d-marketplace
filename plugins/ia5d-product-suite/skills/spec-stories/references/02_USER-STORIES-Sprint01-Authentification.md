# USER STORIES — Sprint 01 : Authentification

**AI B2B Prospector**
**Mars 2026**

---

## PRÉAMBULE — L'HISTOIRE DE YOUSSEF

Youssef Ghalem est le fondateur de Miratti Bags, une marque de maroquinerie de luxe contemporaine basée à Casablanca, avec des ateliers artisanaux à Casablanca et Fès. Miratti conçoit et fabrique des sacs en cuir haut de gamme alliant savoir-faire artisanal marocain et design moderne, distribués au Maroc et à l'international (Europe, Asie, Moyen-Orient).

Son marché B2B est clair : les boutiques de luxe qui ouvrent, les hôtels 5 étoiles qui se lancent dans le retail, les groupes de distribution qui cherchent des marques marocaines premium, les salons internationaux du cuir et de la mode. Il cible aussi les entreprises qui veulent offrir du corporate gifting haut de gamme — des sacs Miratti comme cadeaux d'entreprise pour leurs clients VIP.

Mais Youssef perd un temps fou à scroller LinkedIn, lire Médias24, surveiller les sites de ses concurrents et des distributeurs. Il découvre les opportunités trop tard — un hôtel a déjà choisi un autre fournisseur, un salon est complet, un distributeur a signé avec une autre marque.

Youssef entend parler d'AI B2B Prospector. Un agent IA autonome qui va surveiller le web marocain pour lui, 24h/24. Il décide de s'inscrire.

Ce document raconte ce qui se passe du point de vue de Youssef — depuis le premier clic sur "Créer un compte" jusqu'au moment où il se déconnecte le soir, confiant que l'agent veille pour lui.

---

## EPIC 1 — L'ARRIVÉE

Youssef arrive sur AI B2B Prospector pour la première fois. Il doit pouvoir créer son compte rapidement — soit avec Google pour aller plus vite, soit avec son email professionnel. Pas de friction. Pas de formulaire interminable. Il veut être opérationnel en moins de 2 minutes.

---

### US-A01 : S'inscrire avec Google OAuth en un clic

**En tant que** Youssef, pressé et pragmatique

**Je veux** m'inscrire avec mon compte Google en un seul clic

**Afin de** gagner du temps et ne pas avoir à retenir un nouveau mot de passe.

**Scénario :**

Youssef arrive sur `/register`. Il voit le bouton "S'inscrire avec Google" en haut de la page — large, visible, le premier élément du formulaire. Il clique. La popup Google s'ouvre. Il sélectionne son compte `youssef@miratti.ma`. Retour automatique sur l'app. Son nom et son email sont déjà récupérés. `email_verified = true` automatiquement (Google a déjà vérifié). Redirect immédiat vers `/onboarding`.

Temps total : 8 secondes.

**Critères d'acceptation :**

- Le bouton Google OAuth est le premier élément visible du formulaire
- Un clic ouvre la popup de sélection de compte Google
- Le nom et l'email sont récupérés automatiquement depuis le compte Google
- `email_verified` est `true` immédiatement (pas de banderole de vérification)
- Un compte User est créé en BDD
- L'utilisateur est auto-connecté (session créée)
- Redirect vers `/onboarding`
- Si le compte Google est déjà lié à un utilisateur existant → login classique, pas de doublon

---

### US-A02 : S'inscrire avec email et mot de passe

**En tant que** Youssef, préférant garder le contrôle sur ses identifiants

**Je veux** m'inscrire avec mon email professionnel et un mot de passe de mon choix

**Afin de** créer un compte dédié séparé de mon Google.

**Scénario :**

Youssef arrive sur `/register`. Sous le bouton Google et le divider "ou", il voit le formulaire email. Il tape "Youssef Ghalem" dans le champ nom — check vert instantané. Il tape "youssef@miratti.ma" — check vert. Il commence à taper son mot de passe : "Mira" — la barre de force montre 1 segment rouge. Il ajoute "a2026" → "Miratti2026" — la barre passe à 4 segments verts, tous les critères sont cochés. Il clique "Créer mon compte". Le bouton affiche un spinner "Création en cours...". 2 secondes plus tard, redirect vers `/onboarding`. En parallèle, un email de vérification arrive dans sa boîte.

**Critères d'acceptation :**

- Le formulaire affiche 3 champs : Nom complet, Email, Mot de passe
- Validation en temps réel au blur : check vert quand valide, message rouge quand invalide
- Indicateur de force du mot de passe : 4 segments (rouge → orange → jaune → vert)
- Texte sous l'indicateur : "Min. 8 caractères, 1 majuscule, 1 chiffre"
- Toggle eye pour montrer/cacher le mot de passe
- Bouton "Créer mon compte" → loading state (spinner + disabled + "Création en cours...")
- Compte créé en BDD (User + session)
- Email de vérification envoyé automatiquement via Resend
- `email_verified = false` (sera `true` quand il clique le lien)
- Auto-login + redirect `/onboarding`

---

### US-A03 : Être informé si mon email est déjà utilisé

**En tant que** Youssef, essayant de s'inscrire avec un email déjà existant

**Je veux** voir un message clair m'indiquant que le compte existe déjà

**Afin de** comprendre que je dois me connecter plutôt que recréer un compte.

**Scénario :**

Youssef tape son email `youssef@miratti.ma` — il avait déjà créé un compte le mois dernier et l'a oublié. Il remplit le formulaire et clique "Créer mon compte". Le message d'erreur apparaît sous le champ email : "Cet email est déjà utilisé." avec un lien "Se connecter ?". Il clique sur "Se connecter ?" et arrive sur `/login` avec son email pré-rempli.

**Critères d'acceptation :**

- Message d'erreur inline sous le champ email (pas un toast)
- Texte : "Cet email est déjà utilisé." + lien "Se connecter ?" pointant vers `/login`
- Le lien "Se connecter ?" pré-remplit l'email sur la page login (via query param)
- Le formulaire ne se vide pas (le nom reste rempli)

---

## EPIC 2 — LE RETOUR

Youssef a déjà un compte. Il revient chaque matin pour consulter les nouvelles opportunités détectées par l'agent IA. La connexion doit être instantanée.

---

### US-A04 : Se connecter avec email et mot de passe

**En tant que** Youssef, ayant déjà un compte et un onboarding complété

**Je veux** me connecter rapidement avec mes identifiants

**Afin de** accéder directement à mon dashboard d'opportunités.

**Scénario :**

Youssef ouvre `/login` le mardi matin à 8h30, café en main. Il tape son email et son mot de passe. Clic "Se connecter". Le bouton affiche "Connexion en cours..." avec un spinner. 1 seconde plus tard, il est sur son dashboard avec 14 nouvelles opportunités détectées pendant la nuit.

**Critères d'acceptation :**

- Formulaire : 2 champs (email, mot de passe)
- Identifiants corrects + onboarding complété → redirect `/dashboard`
- Loading state : bouton disabled + spinner + "Connexion en cours..."
- Session créée (cookie httpOnly, secure, sameSite=lax)

---

### US-A05 : Se connecter (ou s'inscrire) avec Google OAuth depuis le login

**En tant que** Youssef, voulant utiliser Google pour aller vite

**Je veux** que Google me connecte directement — et me crée un compte si je n'en ai pas encore

**Afin de** ne jamais être bloqué ou redirigé vers un formulaire d'inscription.

**Scénario 1 — Compte existant :**

Youssef a déjà un compte. Il arrive sur `/login`, clique "Continuer avec Google". Popup Google → sélection de `youssef@miratti.ma` → retour immédiat sur le dashboard. Temps : 5 secondes.

**Scénario 2 — Aucun compte existant :**

Youssef n'a jamais utilisé AI B2B Prospector. Il arrive sur `/login`, clique "Continuer avec Google". Popup Google → sélection de `youssef@miratti.ma`. L'app détecte qu'aucun compte n'existe avec cet email. Au lieu de le renvoyer vers `/register`, elle crée automatiquement le compte (nom + email récupérés de Google, `email_verified = true`), l'auto-connecte et le redirige vers `/onboarding`. Youssef ne voit aucune friction — c'est transparent.

**Critères d'acceptation :**

- Bouton "Continuer avec Google" disponible sur la page login
- Si compte Google déjà lié → login direct + redirect selon état onboarding
- Si compte Google pas encore lié mais email existe en BDD → lier le compte Google automatiquement + login
- Si aucun compte n'existe → **créer le compte automatiquement** (nom + email depuis Google, `email_verified = true`) → auto-login → redirect `/onboarding`
- L'utilisateur n'est JAMAIS redirigé vers `/register` depuis le bouton Google du login — le compte est toujours créé à la volée si nécessaire
- Le comportement est identique que l'utilisateur clique Google depuis `/login` ou `/register`

---

### US-A06 : Être redirigé vers l'onboarding si pas encore complété

**En tant que** Youssef, s'étant inscrit mais n'ayant pas terminé l'onboarding

**Je veux** être redirigé automatiquement vers l'onboarding quand je me connecte

**Afin de** compléter ma configuration avant d'utiliser le dashboard.

**Scénario :**

Youssef s'est inscrit hier mais a été interrompu à l'étape 2 de l'onboarding. Il se reconnecte aujourd'hui. Au lieu du dashboard, il arrive sur `/onboarding` et reprend là où il s'était arrêté.

**Critères d'acceptation :**

- Login réussi + `onboarding_completed = false` → redirect `/onboarding`
- L'étape de l'onboarding reprend au bon endroit (`onboarding_step` en BDD)
- Si l'utilisateur tape manuellement `/dashboard` dans l'URL → redirect `/onboarding`

---

### US-A07 : Ne pas voir les pages auth quand je suis déjà connecté

**En tant que** Youssef, déjà connecté

**Je veux** être redirigé vers le dashboard si j'accède à `/login` ou `/register`

**Afin de** ne pas être confus par un formulaire de connexion inutile.

**Scénario :**

Youssef est connecté. Il clique sur un vieux bookmark `/login`. Au lieu du formulaire, il arrive directement sur `/dashboard`. Logique.

**Critères d'acceptation :**

- Utilisateur connecté + onboarding fait → `/login` redirige vers `/dashboard`
- Utilisateur connecté + onboarding fait → `/register` redirige vers `/dashboard`
- Utilisateur connecté + onboarding PAS fait → `/login` et `/register` redirigent vers `/onboarding`

---

### US-A08 : Être redirigé vers login si j'accède à une page protégée

**En tant que** visiteur non connecté

**Je veux** être redirigé vers la page de connexion avec mémorisation de ma destination

**Afin de** revenir automatiquement à la bonne page après connexion.

**Scénario :**

Youssef reçoit un lien Slack d'un collègue : `app.aib2bprospector.ma/opportunities/clxyz123`. Il clique. Comme il n'est pas connecté, il arrive sur `/login?callbackUrl=/opportunities/clxyz123`. Il se connecte. Redirect automatique vers la fiche opportunité. Pas vers le dashboard.

**Critères d'acceptation :**

- Toute route protégée sans session → redirect `/login?callbackUrl={url_demandée}`
- Après login réussi : redirect vers `callbackUrl` si présent
- Si pas de `callbackUrl` : logique standard (dashboard ou onboarding)
- Le `callbackUrl` est validé (même domaine uniquement — pas de redirect externe)

---

## EPIC 3 — LA SÉCURITÉ

Youssef a oublié son mot de passe. Ou il veut se déconnecter depuis un ordinateur partagé. Ou il veut vérifier son email. Ces actions doivent être sûres, claires, et sans surprise.

---

### US-A09 : Demander la réinitialisation de mon mot de passe

**En tant que** Youssef, ayant oublié son mot de passe

**Je veux** recevoir un email avec un lien pour réinitialiser mon mot de passe

**Afin de** récupérer l'accès à mon compte.

**Scénario :**

Youssef est sur `/login`, il ne se souvient plus de son mot de passe. Il clique "Mot de passe oublié ?". Il arrive sur une page épurée avec une card centrée, une icône clé violet, et un seul champ email. Il tape son email, clique "Envoyer le lien". L'écran change : icône check verte, "Email envoyé !", message "Vérifiez votre boîte de réception à youssef@miratti.ma. Le lien expire dans 1 heure." Il voit un bouton "Renvoyer l'email" grisé avec un countdown "Renvoyer dans 58s".

**Critères d'acceptation :**

- Card centrée avec icône KeyRound violet
- Un seul champ : email
- Soumission → état succès (icône MailCheck verte + message confirmation)
- Bouton "Renvoyer l'email" disabled pendant 60 secondes (countdown visible)
- Lien "Retour à la connexion" → `/login`
- Si email n'existe pas → MÊME message de succès (sécurité)
- Si email existe → email envoyé via Resend avec token (expire 1h)

---

### US-A10 : Réinitialiser mon mot de passe avec le lien reçu

**En tant que** Youssef, ayant reçu l'email de réinitialisation

**Je veux** choisir un nouveau mot de passe sécurisé

**Afin de** retrouver l'accès à mon compte.

**Scénario :**

Youssef ouvre l'email "Réinitialiser votre mot de passe — AI B2B Prospector". Il clique le bouton "Réinitialiser mon mot de passe". Il arrive sur `/reset-password?token=abc123`. La page affiche une card avec icône bouclier cyan, un champ "Nouveau mot de passe" avec indicateur de force, et un champ "Confirmer". Il tape "Miratti2026!" — force maximum. Il confirme. Clic "Réinitialiser". Icône check verte : "Mot de passe modifié !". Le bouton "Se connecter" apparaît. Redirect auto vers `/login` après 3 secondes.

**Critères d'acceptation :**

- Token extrait automatiquement de l'URL
- Token valide → formulaire affiché (nouveau mdp + confirmation)
- Indicateur de force identique à l'inscription
- Confirmation doit matcher en temps réel (check vert si identique, message rouge sinon)
- Soumission → mot de passe mis à jour → état succès (icône CheckCircle verte)
- Bouton "Se connecter" + redirect `/login` après 3 secondes
- Token usage unique : après utilisation, le même lien ne fonctionne plus

---

### US-A11 : Voir un message clair si le lien de réinitialisation a expiré

**En tant que** Youssef, ayant cliqué sur un lien de réinitialisation expiré

**Je veux** comprendre pourquoi ça ne marche pas et savoir quoi faire

**Afin de** ne pas être bloqué.

**Scénario :**

Youssef retrouve le mail de réinitialisation 3 heures plus tard. Il clique le lien. La page affiche une icône triangle warning rouge, titre "Lien expiré", texte "Ce lien de réinitialisation a expiré ou est invalide.", et un bouton "Demander un nouveau lien" qui le ramène vers `/forgot-password`.

**Critères d'acceptation :**

- Token invalide ou expiré → page d'erreur claire (pas une page blanche ou une 500)
- Icône AlertTriangle `#EF4444`
- Titre "Lien expiré"
- Bouton "Demander un nouveau lien" → `/forgot-password`
- Pas de formulaire de mot de passe affiché

---

### US-A12 : Me déconnecter en toute sécurité

**En tant que** Youssef, utilisant un ordinateur partagé

**Je veux** me déconnecter proprement

**Afin de** protéger mes données et mon compte.

**Scénario :**

Youssef est dans un coworking. Il a fini sa session. Dans la sidebar, en bas, à côté de son avatar et son nom, il voit l'icône LogOut. Il clique. Session supprimée. Redirect immédiat vers `/login`. S'il essaie de revenir en arrière dans le navigateur, il est redirigé vers `/login`.

**Critères d'acceptation :**

- Icône LogOut visible dans la sidebar (à côté du profil utilisateur en bas)
- Un clic → suppression session → redirect `/login`
- Après déconnexion, aucune route protégée n'est accessible (redirect `/login`)
- Le bouton précédent du navigateur ne permet pas de revenir à une page protégée

---

### US-A13 : Vérifier mon email sans être bloqué

**En tant que** Youssef, inscrit par email (pas Google)

**Je veux** voir une banderole me rappelant de vérifier mon email sans être bloqué dans mon usage

**Afin de** sécuriser mon compte à mon rythme.

**Scénario :**

Youssef s'est inscrit, a fait son onboarding, et arrive sur le dashboard. En haut, une banderole ambre discrète : "Vérifiez votre adresse email pour sécuriser votre compte." avec un bouton "Renvoyer l'email" et un X pour fermer. Il peut utiliser toute l'app normalement. Le lendemain, il ouvre l'email de vérification, clique le lien. La banderole disparaît définitivement.

**Critères d'acceptation :**

- Banderole visible si `email_verified = false` (fond `#F59E0B` 10% opacité)
- L'utilisateur peut utiliser TOUTE l'app sans vérifier (non bloquant)
- Bouton "Renvoyer l'email" → envoie un nouveau lien (rate limited : 1/60s)
- Bouton X ferme la banderole temporairement (réapparaît au prochain refresh)
- Clic lien vérification dans l'email → `email_verified = true` → banderole disparaît
- Google OAuth → pas de banderole (`email_verified = true` automatiquement)

---

### US-A14 : Ne pas subir de brute force sur mon compte

**En tant que** Youssef

**Je veux** que mon compte soit protégé contre les tentatives de connexion abusives

**Afin de** que personne ne puisse deviner mon mot de passe.

**Scénario :**

Un bot tente de se connecter au compte de Youssef en testant des milliers de mots de passe. Après 5 tentatives en moins d'une minute, le message s'affiche : "Trop de tentatives. Réessayez dans quelques minutes." Les requêtes suivantes sont bloquées pendant 5 minutes.

**Critères d'acceptation :**

- Rate limiting : 5 tentatives/minute par IP sur les endpoints auth
- Après dépassement : HTTP 429 + message "Trop de tentatives. Réessayez dans quelques minutes."
- Le rate limiting s'applique à : `/api/auth/sign-in`, `/api/auth/sign-up`, `/api/auth/forgot-password`
- Implémenté via Upstash Redis ratelimit (sliding window)
- Pas de CAPTCHA en V1 (rate limiting suffit)
