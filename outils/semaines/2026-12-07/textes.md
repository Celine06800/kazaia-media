# Kazaia · semaine du 7 décembre 2026

Préparé par les tâches du lundi (une par contenu). Brouillons Metricool marque 7477853, à valider par Céline.

## Mercredi 09/12 · 12:00 · Fais le test (+ parrainage) · reel 19,5 s · musique de Noël (szaudio « Happy Christmas time »)
- Préparé le 07/12/2026 par la tâche « mercredi ». Pas de decisions.md cette semaine. Le plan de décembre (doc « Réseaux de décembre 2026 ») prévoit ce mercredi « Parrainage : Offre un mois à ta famille » ; la tâche prévoit le pilier « Fais le test ». Les deux sont réunis : test interactif sur un proche → « Fais le test, et envoie-le-lui » → ligne parrainage pour les personnes déjà sur Kazaia.
- Fichier : `media/2026-12-07-boule-a-neige.mp4` (source `mercredi-boule-a-neige.html`).
- Musique : décembre = sons/noel (décision du 26/11). Morceau pas encore utilisé dans un reel de la semaine précédente ; 2 extraits fondus.
  `ffmpeg -i outils/sons/noel/noel-szaudio-happy-christmas-time-1.mp3 -i outils/sons/noel/noel-szaudio-happy-christmas-time-2.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" boule-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-12-07/mercredi-boule-a-neige.html 19.5 media/2026-12-07-boule-a-neige.mp4 --musique noel --son boule-son.mp3 --accents 1.4,10.6,13.8`
- Mise en scène nouvelle pour ce pilier (après 3 questions, jauge, bingo, swipe, sapin) : une boule à neige au fil d'or (maison et sapin à l'intérieur) ; à chaque signe, la boule est secouée et la tempête de neige grossit ; au résultat, la neige retombe ; fin sur une petite boule à neige avec un nœud doré. Pas de scénette de nuit, pas de « Enregistre » (bilan du 20/11).
- Déroulé :
  - 0 s : « Le test de la boule à neige » · « Chez toi, qui porte tous les papiers ? » + boule visible dès l'image 1 ; 0,6 s : « Pense à quelqu'un (ou à toi). Compte ses signes. »
  - 1,4 à 10,4 s : 6 signes (1,5 s chacun), compteur « Signe n / 6 » : connaît par cœur la date du contrôle technique · sait où est le carnet de santé de chaque enfant · pense aux cartes d'identité avant les vacances · garde les tickets des cadeaux de toute la famille · remplit la cantine, le sport, la mutuelle · dit « je m'en occupe ». Et s'en occupe.
  - 10,6 s : « Résultat » · « Un prénom t'est venu ? » ; la neige retombe · « 3 signes ou plus : sa tête, c'est cette tempête. » · « Cette année, offre-lui un peu de calme. »
  - 13,8 s : boule à neige au nœud doré · « Ton vrai score sur 100 ? » · « Fais le test. » · « Et envoie-le à la personne à qui tu as pensé. » · Lien en bio · kazaia.fr/verifier · « Déjà sur Kazaia ? Avec ton lien de parrainage, elle ou il reçoit 1 mois de Premium offert. » · logo.
- Kazaia (dépôt kazaia, main, lecture seule) : quiz `/verifier` (score de charge mentale sur 100 + formule conseillée). Parrainage : le filleul inscrit avec le code reçoit 1 mois de Premium (`REFERRED_FREE_MONTHS = 1`, src/lib/founder.ts, appliqué dans src/app/api/onboarding/route.ts ; message de la page src/app/app/parrainage/parrainage-client.tsx). Le mois du parrain n'est PAS cité : les pages tarifs et CGV promettent « 1 mois offert chacun », mais le code (src/app/api/cron/qualify-referrals/route.ts) n'ajoute le mois au parrain que s'il est famille fondatrice → signalé à Céline. Aucun prix, essai, nombre de questions ni règle administrative cité : pas de source réglementaire.
- Couverture : 12,9 s (« Un prénom t'est venu ? », boule apaisée).
- Texte publié :

> Chez toi, qui porte tous les papiers ? ❄️
>
> La date du contrôle technique, le carnet de santé de chaque enfant, les cartes d'identité avant les vacances, les tickets des cadeaux… Si un prénom t'est venu en 3 secondes, sa tête ressemble à une boule à neige qu'on secoue tous les jours.
>
> Fais le test pour connaître ton vrai score de charge mentale sur 100, puis envoie-le à la personne à qui tu as pensé. Lien en bio.
> Déjà sur Kazaia ? Avec ton lien de parrainage (rubrique Parrainage de l'appli), elle ou il reçoit 1 mois de Premium offert.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #testchargementale #noel #organisationfamiliale #viedefamille #papiersadministratifs #kazaia

## Vendredi 11/12 · 18:00 · Le papier qui coûte cher · reel 20 s · musique de Noël (tunetank « Christmas »)
- Préparé le 07/12/2026 par la tâche « vendredi ». Pas de decisions.md cette semaine ; plan de décembre (doc « Réseaux de décembre 2026 ») : « Garde la facture du cadeau (2) ».
- Fichier : `media/2026-12-07-extension-garantie.mp4` (source `vendredi-extension.html`).
- Sujets évités (déjà faits) : contrôle technique (02/11, 27/11), garantie du lave-linge finie (09/11), reconduction, papiers d'identité, box, salle de sport, avoir expiré (26/11), ticket du cadeau jeté (04/12), carrousel des garanties des cadeaux (06/12). Angle nouveau : l'extension de garantie payée à l'achat du cadeau, oubliée au fond du carton ; la panne tombait encore dedans.
- Musique : décembre = sons/noel (décision du 26/11 ; remplace le style « nuit » de la tâche, comme le 04/12). Morceau pas encore utilisé :
  `ffmpeg -i outils/sons/noel/noel-tunetank-christmas-1.mp3 -i outils/sons/noel/noel-tunetank-christmas-2.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" extension-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-12-07/vendredi-extension.html 20 media/2026-12-07-extension-garantie.mp4 --musique noel --son extension-son.mp3 --accents 3.6,7.2,11.2,14.4,17.2`
- Mise en scène nouvelle pour ce pilier (après fiche amende, règle en lignes, scooter au fil d'or, ticket qui s'envole) : une télé tracée au fil d'or sous une guirlande, dont l'écran s'éteint comme un vieux tube ; facture du réparateur tamponnée « PAYÉ » ; un contrat qui sort d'un carton ; une frise Noël 2023 → + 2 ans légale → + 1 an d'extension (or) où tombe le repère « Panne ». Témoignage fictif (décision du 20/11), pas de scénette de nuit, pas de « Enregistre ».
- Déroulé :
  - 0 s : « Témoignage · situation fictive » · « « La garantie ? Finie depuis un an. » » + télé dessinée (visible à l'image 1), l'écran grésille puis s'éteint ; 1,5 s : « Marc (prénom fictif) · la télé offerte à toute la famille, Noël 2023 ».
  - 3,6 s : « Décembre 2026 · le réparateur » · « Il paie. Sans discuter. » ; facture Atelier Télé & Son du 05/12/2026 (diagnostic 49,00 · carte d'alimentation 140,00 · total 189,00 €), tampon « PAYÉ » ; « « Deux ans de garantie, c'est passé depuis longtemps. » »
  - 7,2 s : « Le 10/12 · au fond du carton » · « Il était encore couvert. » ; contrat « Extension de garantie · Téléviseur · Durée totale : 3 ans · Jusqu'au 22/12/2026 » ; frise ; « 189 € pour rien. »
  - 11,2 s : « La règle, en général » · « + » · « Une extension de garantie s'ajoute aux 2 ans de garantie légale. » · Gratuite ou payante · Sa durée est écrite au contrat · Elle ne remplace pas la légale · « Source : service-public.fr · situation fictive ».
  - 14,4 s : « Avec Kazaia » · « L'extension compte dans la date. » ; rappel « Fin de garantie · Téléviseur · 36 mois (dont 12 d'extension) · le 22/12 » J-30 · J-7 · « Un e-mail avant la fin de la garantie. »
  - 17,2 s : étoile dorée · « 30 jours d'essai sans carte bancaire. » · Lien en bio · kazaia.fr + logo.
- Sources (service-public.fr) :
  - « Achat d'un produit : garantie commerciale ou contractuelle » (F11093, https://www.service-public.gouv.fr/particuliers/vosdroits/F11093), page « Vérifié le 02 septembre 2025 », consultée le 07/12/2026 : « La garantie commerciale n'est pas obligatoire » ; elle « s'ajoute » aux garanties légales et « peut les étendre », « Mais elle ne les remplace pas » ; « Elle peut être gratuite ou payante » (payante = « extension de garantie ») ; « La durée de la garantie commerciale doit être mentionnée dans le contrat ».
  - « Achat d'un produit : garantie légale de conformité » (F11094), « Vérifié le 17 août 2026 », consultée le 07/12/2026 : « 2 ans à partir du jour de la délivrance du bien ».
  - Non cité (règle en transition) : la prolongation de la garantie légale après réparation (6 mois aujourd'hui, 1 an après transposition de la directive selon l'actualité A19033 du 10/08/2026, alors que F11094 annonce déjà 12 mois).
  - Marc, la télé, les dates et les montants : fictifs. Ce que couvre une extension dépend de son contrat : le texte dit seulement qu'elle courait encore.
- Kazaia (dépôt kazaia, main, lecture seule) : achat avec `warrantyMonths` + `warrantyExtendedMonths` / `warrantyExtendedProvider` (src/lib/db/schema.ts ; champs « Extension commerciale (mois) » et « Fournisseur de l'extension » dans src/app/app/purchases/) ; événement `warranty_end` « Fin de garantie — {titre} », description « {n} mois (dont {x} d'extension) » (src/lib/events.ts) ; e-mails J-30 et J-7 (src/app/api/cron/reminders/route.ts, REMINDER_DELTAS = [30, 7]) ; essai 30 jours (src/app/api/trial/start/route.ts, TRIAL_DAYS = 30). Aucun prix cité.
- Couverture : 10,8 s (contrat « Jusqu'au 22/12/2026 » + frise + « 189 € pour rien. »).
- Texte publié :

> « La garantie ? Finie depuis un an. » 📺
>
> Marc offre une télé à toute la famille à Noël 2023. En décembre 2026, écran noir : il paie 189 € de réparation, persuadé que tout est fini. Une semaine plus tard, au fond du carton, il retrouve l'extension de garantie… valable jusqu'au 22/12. Situation fictive, règles réelles (service-public.fr).
>
> En règle générale, une extension de garantie s'ajoute aux 2 ans de garantie légale, sans la remplacer, et sa durée est écrite dans le contrat. Si on t'en propose une en achetant un cadeau, garde le contrat avec le ticket.
>
> Avec Kazaia, l'extension est comptée dans la date de fin de garantie, et on te prévient avant. 30 jours d'essai sans carte bancaire, lien en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #garantie #extensiondegarantie #cadeaudenoel #noel #papiersadministratifs #chargementale #kazaia
