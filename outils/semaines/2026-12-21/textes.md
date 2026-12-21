# Kazaia · semaine du 21 décembre 2026

Préparé par les tâches du lundi (une par contenu). Brouillons Metricool marque 7477853, à valider par Céline.

## Mercredi 23/12 · 12:00 · Fais le test · reel 20 s · musique de Noël (gr0za « Christmas »)
- Préparé le 21/12/2026 par la tâche « mercredi ». Pas de decisions.md cette semaine ; plan de décembre (doc « Réseaux de décembre 2026 ») : « Fais le test avant les vacances ».
- Fichier : `media/2026-12-21-test-des-departs.mp4` (source `mercredi-departs.html`).
- Musique : décembre = sons/noel (décision du 26/11, remplace le style « elan » de la tâche comme les mercredis précédents). Morceau jamais utilisé dans un reel jusqu'ici ; 2 extraits fondus :
  `ffmpeg -i outils/sons/noel/noel-gr0za-christmas-christmas-music-1.mp3 -i outils/sons/noel/noel-gr0za-christmas-christmas-music-2.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" departs-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-12-21/mercredi-departs.html 20 media/2026-12-21-test-des-departs.mp4 --musique noel --son departs-son.mp3 --accents 0.8,11.2,14.6`
- Note technique : le `npm install` du dépôt installe un Playwright plus récent que le Chromium présent dans l'environnement ; rendu fait en liant `node_modules/playwright` et `playwright-core` au Playwright pré-installé (/opt/npm-tools), sans « playwright install ».
- Mise en scène nouvelle pour ce pilier (après 3 questions, jauge, bingo, swipe, sapin, boule à neige, étiquettes) : un tableau des départs de gare, bleu nuit au cadre d'or et houx, « Départs · Noël · 23·12 ». Chaque ligne arrive en palettes qui défilent (effet split-flap), puis la colonne « Qui ? » tourne et se fige sur « TOI ? » en or ; au résultat, une grande palette compte puis s'arrête sur « ? » ; fin sur un billet crème au liseré d'or « Destination : ton vrai score sur 100 ». Neige et lumières dorées floues. Pas de scénette de nuit, pas de « Enregistre » (bilan du 20/11).
- Déroulé :
  - 0 s : « Le test des départs » · « Avant les vacances, qui pense à tout ? » · « C'est toi ? Compte 1. Réponds dans ta tête. » + tableau (visible à l'image 1).
  - 0,8 à 11,2 s : 7 départs (1,4 s chacun), compteur « Départ n / 7 · C'est toi ? Compte 1. » et une phrase sous le tableau : cartes d'identité de tout le monde, encore valides ? · la trousse : ordonnances en cours et cartes Vitale · qui garde le chat, et où est son carnet ? · la confirmation du gîte, retrouvée dans quelle boîte mail ? · le courrier pendant deux semaines, qui le relève ? · l'ado part à l'étranger sans ses parents ? l'autorisation de sortie · le doudou, le vrai, pas celui de secours.
  - 11,2 s : « Résultat » · « Combien de « toi » ? » · palette qui compte puis « ? » · « 5 ou plus : le chef de gare de la famille, c'est toi. » · « Tout le monde part en vacances. Ta tête, elle, reste au guichet. »
  - 14,6 s : billet « Billet · aller simple · Destination : Ton vrai score sur 100 · Départ : maintenant · Quai : lien en bio » · « Fais le test. » · Lien en bio · kazaia.fr/verifier · « Le score de ta charge mentale, et la formule qui te va. » · logo.
- Source : service-public.fr, « Autorisation de sortie du territoire (AST) » (F1359, https://www.service-public.gouv.fr/particuliers/vosdroits/F1359), page « Vérifié le 30 octobre 2026 », consultée le 21/12/2026 : l'AST « est obligatoire dès qu'un enfant mineur sort de France sans être accompagné » (d'un titulaire de l'autorité parentale) ; formulaire en ligne + copie de la pièce d'identité du parent signataire ; « Aucun déplacement n'est requis. »
- Kazaia (dépôt kazaia, main, lecture seule, relu le 21/12) : quiz `/verifier` (score de charge mentale sur 100 + formule conseillée). Aucun prix, essai, nombre de questions ni fonctionnalité cité à l'écran.
- Couverture : 10,5 s (tableau complet, 7 lignes « TOI ? »).
- Texte publié :

> Avant les vacances, qui pense à tout ? 🎄
>
> Les cartes d'identité encore valides, les ordonnances, le chat, la réservation du gîte, le courrier, l'autorisation de sortie du territoire si ton ado part à l'étranger sans vous, le doudou (le vrai). Compte ceux qui t'ont attendu toi.
>
> Ton vrai score de charge mentale sur 100 : fais le test, lien en bio.
>
> Et toi, c'est quoi la chose que tu vérifies trois fois avant de partir ? Dis-le en commentaire.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #testchargementale #vacancesdenoel #noel #organisationfamiliale #viedeparent #kazaia
