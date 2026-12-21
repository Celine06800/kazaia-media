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
> Les cartes d'identité encore valides, les ordonnances, le chat, la réservation du gîte, le courrier, l'autorisation de sortie du territoire si ton ado part à l'étranger sans ses parents, le doudou (le vrai). Compte ceux qui t'ont attendu toi.
>
> Ton vrai score de charge mentale sur 100 : fais le test, lien en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #testchargementale #vacancesdenoel #noel #organisationfamiliale #viedeparent #kazaia

## Vendredi 25/12 · 18:00 · Le papier qui coûte cher · reel 20 s · musique de Noël (nastelbom « We wish you a merry Christmas »)
- Préparé le 21/12/2026 par la tâche « vendredi ». Pas de decisions.md cette semaine ; le plan de décembre (doc « Réseaux de décembre 2026 ») indique « Joyeux Noël + story parrainage » pour le 25/12 : le « Joyeux Noël » est déjà le tip de 7:30 (programmé) ; ce créneau de 18:00 garde le pilier, avec un sujet de Noël.
- Fichier : `media/2026-12-21-passeport-cadeau.mp4` (source `vendredi-passeport.html`).
- Sujets évités (déjà faits) : contrôle technique (02/11, 27/11), garantie du lave-linge (09/11), reconduction / box (20/11), papiers d'identité expirés (17/11, sans règle de durée), salle de sport (21/11), avoir (26/11, 18/12), ticket du cadeau (04/12), extension de garantie (11/12). Angle nouveau : le voyage offert à Noël et le passeport d'un enfant, valable 5 ans (et non 10 comme celui d'un adulte).
- Musique : décembre = sons/noel (décision du 26/11 ; remplace le style « nuit » de la tâche, comme les vendredis précédents). Morceau jamais utilisé dans un reel jusqu'ici ; 2 extraits fondus :
  `ffmpeg -i outils/sons/noel/noel-nastelbom-we-wish-you-a-merry-christmas-1.mp3 -i outils/sons/noel/noel-nastelbom-we-wish-you-a-merry-christmas-2.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" passeport-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-12-21/vendredi-passeport.html 20 media/2026-12-21-passeport-cadeau.mp4 --musique noel --son passeport-son.mp3 --accents 3.4,7.6,10.8,14.4,17.2` (même note technique que le mercredi : Playwright lié au Playwright pré-installé).
- Mise en scène nouvelle pour ce pilier (après fiche amende, règle en lignes, scooter au fil d'or, ticket qui s'envole, télé + frise, bon d'avoir + calendrier) : une enveloppe bleu nuit au sceau d'or qui saute, d'où sort un billet crème Paris → Londres ; quatre passeports bordeaux qui s'ouvrent en éventail ; celui de Léo s'ouvre comme une page (rotation 3D), la date d'expiration passe au rouge ; le billet se déchire en deux (bord en dents de scie) ; deux barres Adulte 10 ans / Enfant 5 ans (or). Neige et lumières dorées floues. Témoignage fictif (décision du 20/11), pas de scénette de nuit, pas de « Enregistre ».
- Déroulé :
  - 0 s : « Témoignage · situation fictive » · « « Mon cadeau de Noël ? Londres, à quatre. » » + enveloppe (visible à l'image 1) ; 0,5 s : le sceau saute, le billet sort (Paris → Londres · 4 voyageurs · départ 02 janv. 2027 · 436,00 €) ; 1,4 s : « Camille (prénom fictif) · l'enveloppe ouverte sous le sapin ».
  - 3,4 s : « 25 décembre · le tiroir » · « Les quatre passeports. » (Camille, Hugo, Jade, Léo, 11 ans) ; 5,3 s : la page de Léo, délivré le 18/12/2021, expiration 18/12/2026 en rouge ; « Expiré depuis 7 jours. »
  - 7,6 s : « Le soir de Noël » · « « Je croyais que c'était 10 ans. » » ; le billet se déchire ; « 436 € de billets. » · « Départ dans 8 jours. Premier rendez-vous en mairie : fin janvier. »
  - 10,8 s : « La règle » · « 5 ans » · « Le passeport d'un mineur est valable 5 ans. » · barres Adulte 10 ans / Enfant 5 ans · « Les délais de fabrication dépendent du lieu et de la période. » · « Source : service-public.fr · situation fictive ».
  - 14,4 s : « Avec Kazaia » · « Chaque passeport a sa date. Et son rappel. » ; rappel « Passeport de Léo expire · À renouveler avant la date d'expiration » J-30 · J-7 · « Un e-mail avant l'expiration. Pas une semaine après. »
  - 17,2 s : étoile dorée · « Kazaia · ne rien oublier » · « 30 jours d'essai sans carte bancaire. » · Lien en bio · kazaia.fr + logo.
- Sources (service-public.fr), consultées le 21/12/2026 :
  - « Renouvellement du passeport d'un mineur » (F21092, https://www.service-public.gouv.fr/particuliers/vosdroits/F21092), « Vérifié le 22 mai 2026 » : « Le passeport d'un mineur est valable pendant 5 ans. » ; « Les délais de fabrication dépendent du lieu et de la période de la demande. » ; « De nombreuses mairies exigent que le dépôt du dossier se fasse uniquement sur rendez-vous. »
  - « Renouvellement du passeport d'un majeur » (F21091), « Vérifié le 17 novembre 2026 » : « Le passeport est valide 10 ans ».
  - Camille, Léo, les dates, le montant et le délai de rendez-vous : fictifs. Rien n'est dit sur les documents exigés pour entrer au Royaume-Uni.
- Kazaia (dépôt kazaia, main, lecture seule, relu le 21/12) : événement `id_expiry` « Passeport de {prénom} expire », « À renouveler avant la date d'expiration », visible dans l'agenda jusqu'à 220 jours avant (src/lib/events.ts) ; e-mails J-30 et J-7 (src/app/api/cron/reminders/route.ts, REMINDER_DELTAS = [30, 7]) ; essai 30 jours (src/app/api/trial/start/route.ts, TRIAL_DAYS = 30). Aucun prix cité.
- Couverture : 6,9 s (page du passeport de Léo, date d'expiration en rouge, « Expiré depuis 7 jours. »).
- Texte publié :

> « Je croyais qu'un passeport, c'était 10 ans. » 🎄
>
> Sous le sapin : quatre billets pour Londres. Le 25 au soir, Camille ouvre le tiroir des papiers. Le passeport de Léo a expiré la semaine dernière. Celui d'un enfant, en règle générale, ne dure que 5 ans.
>
> Situation fictive, règles réelles (service-public.fr).
>
> Et chez toi, le prochain papier qui expire, c'est lequel ? 👇
>
> 30 jours d'essai sans carte bancaire, lien en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #passeport #vacancesdenoel #papiersadministratifs #organisationfamiliale #noel #kazaia
