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

## Dimanche 13/12 · 10:00 · À garder · carrousel 8 diapositives (Instagram + Facebook) + story bulle « À garder » (10:05)
- Préparé le 07/12/2026 par la tâche « dimanche ». Pas de decisions.md cette semaine ; le plan de décembre (doc « Réseaux de décembre 2026 ») prévoit pour le 13/12 « Carrousel À garder + story » sans sujet. Sujet choisi : départs en voiture pour les fêtes.
- Sujet : « Contrôle sur la route des fêtes : les papiers qu'on peut te demander » (nouveau : ne recoupe ni « 5 signes », ni « papiers gardés pour rien », ni « 6 papiers en 2 minutes », ni « 4 dates avant le 1er janvier », ni « papiers des enfants avant Noël », ni « garanties des cadeaux » ; le 27/12 est réservé aux contrats du 1er janvier).
- Décor de Noël (décembre) : boules or / nuit / neige, flocons, neige et lumières floues. Mise en page nouvelle : couverture = permis, carte grise et attestation d'assurance en éventail (la dernière marquée d'un « ? ») + plaque fictive « NO-251-EL » ; diapositives claires = une plaque d'immatriculation bleu nuit à bande or (1/6 à 6/6), un verdict en pastille, un encadré « Le réflexe », une route en pointillés dorés.
- Décisions du bilan du 20/11 appliquées (prioritaires sur la consigne de la tâche) : pas de « Enregistre ce post » ; dernière diapositive = question ouverte en commentaire + test en bio (kazaia.fr/verifier).
- Fichiers : `media/2026-12-07-route-des-fetes-1.png` à `-8.png` (source `dimanche-route-des-fetes.html`) ; story `media/2026-12-07-story-a-garder-1.png` (source `story-a-garder.html`).
- Rendu : `node outils/render-slides.mjs outils/semaines/2026-12-07/dimanche-route-des-fetes.html media 2026-12-07-route-des-fetes` · `node outils/render-stories.mjs outils/semaines/2026-12-07/story-a-garder.html media 2026-12-07-story-a-garder story`
- Diapositives :
  1. (sombre) « À garder · route des fêtes » · « Contrôle sur la route des fêtes. Un de ces 3 papiers ne sert plus. » · « Ce qu'on peut te demander, ce qu'on ne te demande plus, et la règle de l'hiver. »
  2. 1/6 Permis · « Sur toi. Et pas périmé. » · Obligatoire · en cours de validité ; papier ou numérique (France Identité). Réflexe : regarde sa date de fin. Source F2794.
  3. 2/6 Carte grise · « Même si la voiture n'est pas à toi. » · Obligatoire · copie acceptée seulement pour une location de courte durée. Réflexe : la voiture des parents. Source F2794.
  4. 3/6 Assurance · « La carte verte peut rester au tiroir. » · Plus exigée depuis 2024 · depuis le 1er avril 2024, ni délivrée ni exigée ; vérification au fichier des véhicules assurés (FVA). Sources F1362, F2794.
  5. 4/6 Oubli · « Restés à la maison ? Tu as 5 jours. » · amende jusqu'à 38 € sur le moment ; 5 jours pour présenter ; ensuite jusqu'à 750 €. Source F2794.
  6. 5/6 Contrôle technique · « La date est sur la carte grise. » · valable 2 ans (voiture) ; tampon = date limite ; sans CT valide : en général 135 €, immobilisation possible. Source F2878.
  7. 6/6 Montagne · « Direction le ski ? Pense au coffre. » · jusqu'au 31 mars 2027, communes listées par les préfets de 34 départements ; 4 pneus hiver 3PMSF, ou chaînes / chaussettes à neige dans le coffre. Source A14389.
  8. (sombre) « Tu notes la date une fois. Kazaia te prévient. » · échéances fictives : Contrôle technique · Clio (mars 2027) et Permis de conduire · Léa (juin 2027), pastilles J-30 / J-7 · « Le papier que tu as déjà cherché au fond de la boîte à gants ? » · commentaire + kazaia.fr/verifier, lien en bio.
- Sources (service-public.fr), consultées le 07/12/2026 :
  - « Quels documents du véhicule sont obligatoires lors d'un contrôle routier ? » (F2794, https://www.service-public.gouv.fr/particuliers/vosdroits/F2794), « Vérifié le 02 février 2026 ».
  - « Comment prouver qu'un véhicule terrestre à moteur est assuré ? » (F1362, https://www.service-public.gouv.fr/particuliers/vosdroits/F1362), « Vérifié le 10 avril 2026 ».
  - « Contrôle technique d'une voiture (catégorie M1) » (F2878, https://www.service-public.gouv.fr/particuliers/vosdroits/F2878), « Vérifié le 01 janvier 2026 ».
  - « Pneus hiver, chaînes : quelles sont vos obligations jusqu'au 31 mars 2027 ? » (A14389, https://www.service-public.gouv.fr/particuliers/actualites/A14389), « Publié le 20 octobre 2026 ».
- Kazaia (dépôt kazaia, main, lecture seule) : événement `vehicle_ct` « Contrôle technique — {véhicule} » depuis `ctNextDate` et pièce d'identité « Permis de conduire » avec date d'expiration (src/lib/events.ts) ; e-mails J-30 / J-7 (plans.ts « Emails de rappel J-30 / J-7 »). Aucun prix, essai, formule ni nombre de questions cité.
- Texte publié :

> Contrôle sur la route des fêtes : un de ces 3 papiers ne sert plus 🚗
>
> Permis, carte grise, attestation d'assurance… Avant de charger les cadeaux dans le coffre, voici ce qu'on peut vraiment te demander au bord de la route, ce qu'on ne te demande plus depuis 2024, ce que tu risques si tout est resté à la maison, et la règle de l'hiver si tu montes au ski. Règles vérifiées sur service-public.fr.
>
> Et toi, le papier que tu as déjà cherché au fond de la boîte à gants ? Raconte-nous en commentaire. Ton score de charge mentale sur 100 : lien en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #papiersadministratifs #controleroutier #vacancesdenoel #organisationfamiliale #astucemaison #kazaia

- Story « À garder » (10:05, Instagram, sans texte) : kicker « À garder » · « La route des fêtes. » (« des fêtes. » en italique doré) · aperçu de la diapositive 1 · « Un des trois papiers ne sert plus. Chaque dimanche sur le compte. » · logo.

## Tips du matin · mardi 08/12 → lundi 14/12 · 7:30 (contrôle du 07/12/2026)
- Aucun tip créé cette semaine : les 7 reels de tip (préparés le 26/11, `media/tip-2026-12-08-budget.mp4` à `tip-2026-12-14-papiers.mp4`, musique de Noël intégrée, piste audio vérifiée au ffprobe) et leurs 7 stories de 7:30 existent déjà dans Metricool, tous programmés par Céline (draft false). Aucune story ajoutée (pas de doublon).
- Bulles Instagram (règle du 25/11 ; le guide de décembre range tous les tips dans la bulle unique « Tips ») :

| Jour | Thème | Tip | Son Instagram | Bulle |
|---|---|---|---|---|
| Mar 08/12 | Budget | Noter chaque soir les petites dépenses de la journée | 1988 · LAVLO | RAPPELS |
| Mer 09/12 | Enfants et école | Demander la liste de fournitures de janvier avant les vacances | Night Running · Mike Block | A GARDER |
| Jeu 10/12 | Santé | Vérifier la date des ordonnances en cours avant les fêtes | In A Neon Mood · Paul Goldo | RAPPELS |
| Ven 11/12 | Maison et contrats | Tester chaque détecteur de fumée | Yummylicious (Instrumental) · PiNKSHGRFNGR | RAPPELS |
| Sam 12/12 | Organisation | Faire la liste des courses du réveillon maintenant | Cafe E Cafune · Company Money | RAPPELS |
| Dim 13/12 | Charge mentale | Choisir deux soirées, un non poli pour les autres | Too Bad (Instrumental) · Company Money | TEST |
| Lun 14/12 | Papiers | Télécharger ses avis d'impôt et les ranger par année | Vibe Check · Jayme Stone | A GARDER |

- Finition : mercredi 09/12, vendredi 11/12 (reels, tiktok déjà dans le post, musique de Noël intégrée) et dimanche 13/12 (carrousel) ont déjà l'appel « Abonne-toi… » : aucune modification.
- Manque : reel du lundi 07/12 18:00 (La charge invisible) absent de Metricool et du dépôt.
