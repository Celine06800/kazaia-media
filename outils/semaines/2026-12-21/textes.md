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

## Dimanche 27/12 · 10:00 · À garder · carrousel 8 diapositives (Instagram + Facebook) + story bulle « À garder » (10:05)
- Préparé le 21/12/2026 par la tâche « dimanche ». Pas de decisions.md cette semaine ; le plan de décembre ne fixe pas de sujet pour le 27/12. Sujet choisi : l'avance de 60 % des réductions et crédits d'impôt versée mi-janvier, et les papiers qui la justifient (piste « grand tri / calendrier » de fin d'année).
- Sujet : « Le virement de janvier : d'où il vient, le trop-perçu de septembre, et 3 papiers à garder » (nouveau : ne recoupe ni « 5 signes », ni « papiers gardés pour rien », ni « 6 papiers en 2 minutes », ni « 4 dates avant le 1er janvier » (qui citait dons et emploi à domicile sous l'angle « dépenses avant le 31/12 », pas l'avance), ni « papiers des enfants avant Noël », ni « garanties des cadeaux », ni « route des fêtes », ni « enveloppe de Noël »).
- Décor de Noël (décembre) : guirlande lumineuse d'ampoules dorées en haut de chaque diapositive (nouvelle), neige, lumières floues, boules. Mise en page nouvelle : couverture = notification bancaire fictive « + 1 200,00 € » en verre dépoli et pièces d'or ; diapositives claires = une ligne de relevé de compte en tête (date · libellé · montant), puis une pièce d'or numérotée 1/5 à 5/5, encadré « réflexe » bleu nuit.
- Décisions du bilan du 20/11 appliquées (prioritaires sur la consigne de la tâche) : pas de « Enregistre ce post » ; dernière diapositive = question ouverte en commentaire + test en bio (kazaia.fr/verifier).
- Fichiers : `media/2026-12-21-virement-janvier-1.png` à `-8.png` (source `dimanche-virement-janvier.html`) ; story `media/2026-12-21-story-a-garder-1.png` (source `story-a-garder.html`).
- Rendu : `node outils/render-slides.mjs outils/semaines/2026-12-21/dimanche-virement-janvier.html media 2026-12-21-virement-janvier` · `node outils/render-stories.mjs outils/semaines/2026-12-21/story-a-garder.html media 2026-12-21-story-a-garder story`
- Diapositives :
  1. (sombre) « À garder · le virement de janvier » · « Mi-janvier, un virement des impôts. Cadeau ? Pas tout à fait. » · « D'où il vient, quand il se rembourse, et les 3 papiers à garder dès maintenant. » · notification « Finances publiques · Avance réductions et crédits d'impôt · + 1 200,00 € · Exemple fictif ».
  2. 1/5 L'avance · « 60 % en janvier. Le reste à l'été. » Emploi à domicile, garde d'un jeune enfant, dons, cotisations syndicales… ; 60 % par virement en janvier d'après la dernière déclaration ; solde à l'été sur les dépenses réelles. Exemple officiel : 2 000 € → 1 200 € mi-janvier 2027. Sources F35936, impots.gouv.fr.
  3. 2/5 Le trop-perçu · « Trop perçu ? À rendre en septembre. » Avance calculée sur l'an dernier ; beaucoup moins donné ou emploi à domicile arrêté → trop-perçu remboursé en septembre. Réflexe : l'avance se modifie ou s'annule en fin d'année dans l'espace en ligne. Source F35936.
  4. 3/5 Emploi à domicile · « L'attestation Urssaf. Ou la facture. » Attestations Urssaf (emploi direct) ou factures (association, entreprise) ; rien à joindre, à fournir sur demande ; facture payée en espèces refusée. Source F12.
  5. 4/5 Garde hors du domicile · « L'attestation fiscale Pajemploi. » Enfant de moins de 6 ans au 1er janvier de l'année d'imposition ; frais retenus jusqu'à 3 500 € par enfant (1 750 € en garde alternée) ; à fournir sur demande. Source F8.
  6. 5/5 Les dons · « Le reçu fiscal. Même déclaré en ligne. » Pas à joindre en ligne, à conserver et présenter sur demande ; 66 % (75 % pour certains organismes, jusqu'à un plafond). Jusqu'à quand : 31 décembre de la 2e année après la mise en recouvrement. Sources BOFiP BOI-IR-RICI-250-40, F426, F19134.
  7. (sombre) Kazaia · « Trois papiers. Un seul endroit. » Écran fictif « Impôts · année 2026 », onglet Documents (attestation Urssaf, attestation Pajemploi de Jade, reçu fiscal) + « Déclaration 2026 à transmettre » J-30 / J-7. « Formule Premium : tes années fiscales, leurs justificatifs, et la date limite rappelée. »
  8. (sombre) « Ce virement de janvier, tu savais d'où il venait ? » · « Dis-le-nous en commentaire. » · « Et ta charge mentale, elle est à combien sur 100 ? » · bouton « Fais le test · kazaia.fr/verifier » · « Lien en bio. Règles générales, pas un conseil fiscal. »
- Story bulle « À garder » : « À garder » · « Le virement de janvier. » · aperçu de la 1re diapositive · « D'où il vient, et 3 papiers à garder. Chaque dimanche sur le compte. » · logo.
- Sources, consultées le 21/12/2026 :
  - service-public.fr, « Comment les réductions et crédits d'impôt sont-ils versés ? » (F35936, https://www.service-public.gouv.fr/particuliers/vosdroits/F35936), « Vérifié le 01 janvier 2026 » : acompte de 60 % versé en janvier selon l'avantage de l'année précédente ; solde à l'été selon les dépenses déclarées ; « vous devrez rembourser le trop-perçu en septembre » ; avance modifiable ou annulable dans l'espace en ligne (pour janvier 2027 : au dernier trimestre 2026).
  - impots.gouv.fr, « J'ai obtenu des réductions et crédits d'impôt, suis-je concerné par le versement de l'avance de 60 % en janvier ? » (https://www.impots.gouv.fr/particulier/questions/jai-obtenu-des-reductions-et-credits-dimpot-suis-je-concerne-par-le-versement), modifié le 22/07/2026 : « un acompte de 1 200 euros (2 000 * 60 %) est versé mi-janvier 2027 », base = revenus 2025 déclarés en 2026, solde à l'été 2027.
  - service-public.fr, F12 (emploi à domicile), « Vérifié le 15 avril 2026 » : attestations Urssaf / factures ; « vous devez pouvoir les fournir à l'administration fiscale, à sa demande » ; « Une facture payée en espèces ne sera pas acceptée comme justificatif. »
  - service-public.fr, F8 (frais de garde hors du domicile), « Vérifié le 15 avril 2026 » : moins de 6 ans au 1er janvier de l'année d'imposition ; 3 500 € par enfant (1 750 € en garde alternée) ; attestation fiscale Pajemploi ; justificatifs à fournir sur demande.
  - impots.gouv.fr, BOFiP BOI-IR-RICI-250-40 (12/09/2012), §160, §240, §250 : reçus non joints à une déclaration électronique, à conserver et à présenter à la demande. service-public.fr F426, « Vérifié le 15 avril 2026 » : 66 % ; 75 % jusqu'à 2 000 € pour certains organismes (dons depuis le 14/10/2025).
  - service-public.fr, « Durée de conservation des papiers » (F19134), « Vérifié le 18 novembre 2026 » : impôt sur le revenu, « Jusqu'au 31 décembre de la 2e année qui suit celle de la mise en recouvrement ».
- Kazaia (dépôt kazaia, main, lecture seule, relu le 21/12) : module Impôts (`src/app/app/taxes`, onglet « Documents », table `tax_documents`) réservé à la formule Premium (`src/lib/plan-check.ts`, `taxes: "premium"`) ; événement « Déclaration {année} à transmettre » (src/lib/events.ts) ; e-mails J-30 et J-7 (cron reminders, REMINDER_DELTAS = [30, 7]). Aucun prix cité.
- Texte publié :

> Mi-janvier, un virement des impôts. Cadeau ? Pas tout à fait. 🎄
>
> Emploi à domicile, garde d'un jeune enfant, dons… Si tu as eu un crédit ou une réduction d'impôt l'an dernier, 60 % te sont avancés en janvier, le reste à l'été. Et si tu as moins dépensé cette année, le trop-perçu se rembourse en septembre.
>
> Dans le carrousel : le calendrier, et les 3 papiers à garder dès maintenant. Règles vérifiées sur service-public.fr et impots.gouv.fr.
>
> Ce virement, tu savais d'où il venait ? Dis-le en commentaire 👇 Ton score de charge mentale sur 100 : le test est en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #impots #creditdimpot #papiersadministratifs #organisationfamiliale #noel #kazaia

## Tips du matin · mardi 22/12 → lundi 28/12 · 7:30 (contrôle du 21/12/2026)
- Aucun tip créé cette semaine : les 7 reels de tip (préparés le 26/11, `media/tip-2026-12-22-budget.mp4` à `tip-2026-12-28-papiers.mp4`, gabarit enneigé `outils/semaines/2026-12-tips/`, musique de Noël intégrée, piste audio AAC vérifiée au ffprobe, 10 s) et leurs 7 stories de 7:30 existent déjà dans Metricool, tous programmés par Céline (draft false), avec TikTok dans le post et l'appel « Abonne-toi… ». Aucune story ajoutée (pas de doublon).
- Bulles Instagram (règle du 25/11) :

| Jour | Thème | Tip | Son Instagram | Bulle |
|---|---|---|---|---|
| Mar 22/12 | Budget | Cadeau en double : garder le ticket cadeau avec le paquet, échanger avant la date limite | Cafe E Cafune · Company Money | A GARDER |
| Mer 23/12 | Enfants et école | Devoirs de vacances : deux créneaux courts notés dans l'agenda familial | Too Bad (Instrumental) · Company Money | RAPPELS |
| Jeu 24/12 | Santé | Le 15 sur le frigo et la pharmacie de garde repérée avant le réveillon | Vibe Check · Jayme Stone | A GARDER |
| Ven 25/12 | Joyeux Noël | « Aujourd'hui, ta tête est en congé » | Stories · Chela Rivas | TEST |
| Sam 26/12 | Organisation | Avant de jeter les boîtes : garder notice et preuve d'achat de chaque appareil offert | Set Me Free · Chela Rivas | A GARDER |
| Dim 27/12 | Charge mentale | Écrire trois choses réussies cette année | Shattered Glasses · Zeefellaz | TEST |
| Lun 28/12 | Papiers | Télécharger les relevés de compte de l'année, un dossier par année | 1988 · LAVLO | A GARDER |

- Finition : mercredi 23/12 (reel, brouillon), vendredi 25/12 (reel, brouillon) et dimanche 27/12 (carrousel, brouillon) ont déjà l'appel « Abonne-toi… » ; les deux reels ont déjà TikTok dans le post et la musique de Noël Pixabay intégrée (piste audio vérifiée) : aucune modification.
- Manque : reel du lundi 21/12 18:00 (La charge invisible) absent de Metricool et du dépôt.
