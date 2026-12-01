# Kazaia · semaine du 30 novembre 2026

Préparé par les tâches du lundi (une par contenu). Brouillons Metricool marque 7477853, à valider par Céline.

## Mercredi 02/12 · 12:00 · Fais le test · reel 19,5 s · musique de Noël (jingle bells jazz)
- Préparé le 30/11/2026 par la tâche « mercredi ». Pas de decisions.md cette semaine ; sujet repris du plan de décembre (doc « Réseaux de décembre 2026 » : « Fais le test : la charge mentale des fêtes »).
- Fichier : `media/2026-11-30-sapin.mp4` (source `mercredi-sapin.html`).
- Musique : décembre = sons/noel (décision du 26/11). Les extraits de Noël font 14 s : fondu enchaîné de 2 extraits du même morceau pour couvrir 19,5 s.
  `ffmpeg -i outils/sons/noel/noel-sigmamusicart-jingle-bells-jazz-christmas-background-music-2.mp3 -i outils/sons/noel/noel-sigmamusicart-jingle-bells-jazz-christmas-background-music-3.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" sapin-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-11-30/mercredi-sapin.html 19.5 media/2026-11-30-sapin.mp4 --musique noel --son sapin-son.mp3 --accents 1.4,11.8,15.4`
- Mise en scène nouvelle pour ce pilier (après 3 questions, jauge, bingo, swipe) : un sapin tracé au fil d'or sous la neige ; chaque chose à gérer pendant les fêtes = une boule numérotée qui tombe et s'accroche ; on compte dans sa tête ; l'étoile s'allume et devient l'appel au test. Pas de scénette de nuit, pas de « Enregistre » (bilan du 20/11).
- Déroulé :
  - 0 s : « Le test du sapin » · « Combien de boules sont à toi ? » + sapin visible dès l'image 1 ; 0,7 s : « Une boule par chose que tu gères. Compte. »
  - 1,4 à 11,8 s : 8 boules (1,3 s chacune), compteur « Boule n / 8 » : qui reçoit le 24, qui reçoit le 25 · les tailles de pyjama de tout le monde · le cadeau de la maîtresse, et la cagnotte · les billets de train réservés à temps · qui ne mange pas quoi au réveillon · les tickets de caisse pour les échanges · les cartes de vœux de la belle-famille · le budget cadeaux, tenu de tête.
  - 11,8 s : « Fin de la déco · Ton sapin en porte combien ? » les boules brillent · « Chacune, c'est une chose que ta tête porte. » · « Et les fêtes ne font que commencer. » ; l'étoile s'allume.
  - 15,4 s : grande étoile d'or · « Ton vrai score sur 100 ? Fais le test. » · « Ta charge mentale, et la formule qui allège. » · Lien en bio · kazaia.fr/verifier + logo.
- Kazaia (dépôt kazaia, main, lecture seule) : quiz `/verifier` (src/app/verifier/page.tsx ; src/lib/quiz.ts : score de charge mentale + forfait recommandé). Aucun prix, essai, nombre de questions ni règle administrative cité : pas de source réglementaire.
- Texte publié :

> Combien de boules sont à toi ? 🎄
>
> Qui reçoit le 24, les tailles de pyjama, le cadeau de la maîtresse, les billets de train, les tickets de caisse pour les échanges… Pendant les fêtes, chaque détail finit accroché quelque part : dans ta tête.
>
> Compte tes boules, puis découvre ton vrai score de charge mentale sur 100. Fais le test, lien en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #noel #testchargementale #organisationfamiliale #viedefamille #parentsdebordes #kazaia

## Vendredi 04/12 · 18:00 · Le papier qui coûte cher · reel 19,5 s · musique de Noël (piano)
- Préparé le 30/11/2026 par la tâche « vendredi ». Pas de decisions.md cette semaine ; sujet repris du plan de décembre (doc « Réseaux de décembre 2026 » : « Garde la facture du cadeau (1) », vendredi 4/12).
- Fichier : `media/2026-11-30-ticket-cadeau.mp4` (source `vendredi-ticket.html`).
- Sujets évités (déjà faits) : contrôle technique (02/11, 27/11), garantie du lave-linge qui expire (09/11), reconduction, papiers d'identité, box, salle de sport, avoir expiré (26/11). Angle nouveau : la garantie est encore valable, mais le justificatif d'achat est parti avec le papier cadeau.
- Musique : décembre = sons/noel (décision du 26/11) ; piano alexaa221 « Christmas day », 2 extraits fondus (le style « nuit » demandé par la tâche est remplacé par Noël, comme pour le mercredi).
  `ffmpeg -i outils/sons/noel/noel-alexaa221-christmas-day-christmas-piano-1.mp3 -i outils/sons/noel/noel-alexaa221-christmas-day-christmas-piano-2.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" ticket-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-11-30/vendredi-ticket.html 19.5 media/2026-11-30-ticket-cadeau.mp4 --musique noel --son ticket-son.mp3 --accents 4.2,8.4,13.0,16.4`
- Mise en scène nouvelle pour ce pilier (après fiche amende, règle en lignes, scooter au fil d'or) : un ticket de caisse en papier thermique sort d'un cadeau tracé au fil d'or, puis s'envole froissé sous la neige ; conversation au magasin en bulles ; « 2 ans » en or en feuille ; flash photo sur le ticket. Témoignage fictif à la 1re personne (décision du 20/11), pas de scénette de nuit, pas de « Enregistre ».
- Déroulé :
  - 0 s : « Témoignage · situation fictive » · « « Le ticket ? Parti avec le papier cadeau. » » ; ticket (12/12/2026, casque audio 89,00) au-dessus du cadeau ; 1,6 s : « Claire (prénom fictif) · un casque offert à Noël » ; 2,5 s : le ticket s'envole.
  - 4,2 s : « Février · au magasin » · « « Le casque n'a plus de son. » » ; bulle du vendeur « Vous avez un justificatif d'achat ? », réponse de Claire « … » ; « Le ticket a fini à la poubelle, le 25 décembre. »
  - 8,4 s : « La règle, en général » · « 2 ans » · « de garantie légale pour un produit neuf, à partir de sa livraison. » · « Pour la faire jouer, un justificatif : » Ticket de caisse · Facture · Bon de livraison · « Source : service-public.fr · situation fictive ».
  - 13 s : « Avec Kazaia » · « Une photo du ticket. C'est rangé. » ; flash sur le ticket ; rappel « Fin de garantie · Casque audio · Ticket de caisse joint. » J-30 · J-7 · « Un e-mail avant la fin de la garantie. »
  - 16,4 s : nœud doré · « 30 jours d'essai sans carte bancaire. » · Lien en bio · kazaia.fr + logo.
- Source : service-public.fr, « Achat d'un produit : garantie légale de conformité » (F11094, https://www.service-public.gouv.fr/particuliers/vosdroits/F11094), page « Vérifié le 17 août 2026 », consultée le 30/11/2026 : « Vous avez 2 ans à partir du jour de la délivrance du bien pour utiliser la garantie » ; le courrier « doit être accompagné de justificatif d'achat : bon de livraison, facture, ticket de caisse » ; réparation ou remplacement gratuits dans les 30 jours. La page ne traite pas le cas du cadeau : d'où un récit où c'est Claire, l'acheteuse, qui retourne au magasin. Claire, dates, prix : fictifs.
- Kazaia (dépôt kazaia, main, lecture seule) : événement `warranty_end` « Fin de garantie — {titre} » (src/lib/events.ts, garantie 24 mois par défaut) ; lecture du ticket par photo (src/app/api/purchases/ocr/route.ts) et pièces jointes d'un achat (src/app/api/purchases/[id]/documents) ; e-mails J-30 et J-7 (src/app/api/cron/reminders/route.ts, REMINDER_DELTAS = [30, 7]) ; essai 30 jours sans carte (src/app/api/trial/start/route.ts, TRIAL_DAYS = 30). Module « Achats, Garanties & Avoirs » dès la formule Essentiel (src/lib/plans.ts) ; aucun prix cité.
- Texte publié :

> « Le ticket ? Parti avec le papier cadeau. » 🎁
>
> Claire offre un casque à Noël. En février, plus de son. Au magasin, on lui demande un justificatif d'achat… qu'elle a jeté avec l'emballage. Situation fictive, règles réelles (service-public.fr).
>
> En règle générale, un produit neuf a 2 ans de garantie légale à partir de sa livraison. Pour la faire jouer, garde un justificatif : ticket de caisse, facture ou bon de livraison.
>
> Avec Kazaia, tu prends le ticket en photo et on te prévient avant la fin de la garantie. 30 jours d'essai sans carte bancaire, lien en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #garantie #ticketdecaisse #cadeaudenoel #noel #papiersadministratifs #chargementale #kazaia

## Dimanche 06/12 · 10:00 · À garder · carrousel 8 diapositives (Instagram + Facebook) + story bulle « À garder » (10:05)
- Préparé le 30/11/2026 par la tâche « dimanche ». Pas de decisions.md cette semaine : sujet repris du plan de décembre (doc « Réseaux de décembre 2026 », dim. 6/12 : « Carrousel Les garanties des cadeaux + story À garder »).
- Sujet : « Les garanties des cadeaux, en 6 règles » (nouveau : ne recoupe ni « 5 signes », ni « papiers gardés pour rien », ni « 6 papiers en 2 minutes », ni « 4 dates avant le 1er janvier », ni « papiers des enfants avant Noël »). Le reel du vendredi 04/12 (ticket du casque, 2 ans) traite un seul cas en récit ; ici, la fiche complète à enregistrer (magasin, en ligne, panne, présomption, garantie de la marque, avoir).
- Décor de Noël (décembre) : boules suspendues or / nuit / neige, flocons dorés, neige et lumières floues sur les diapositives sombres ; couverture = cadeau bleu nuit au ruban d'or d'où sort le ticket « à garder ». Mise en page nouvelle : chaque règle sur une étiquette cadeau numérotée + encadré « À garder ».
- Décisions du bilan du 20/11 appliquées (prioritaires sur la consigne de la tâche) : pas de « Enregistre ce post » ; dernière diapositive = question ouverte en commentaire + test en bio (kazaia.fr/verifier).
- Fichiers : `media/2026-11-30-garanties-cadeaux-1.png` à `-8.png` (source `dimanche-garanties-cadeaux.html`) ; story `media/2026-11-30-story-a-garder-1.png` (source `story-a-garder.html`).
- Rendu : `node outils/render-slides.mjs outils/semaines/2026-11-30/dimanche-garanties-cadeaux.html media 2026-11-30-garanties-cadeaux` · `node outils/render-stories.mjs outils/semaines/2026-11-30/story-a-garder.html media 2026-11-30-story-a-garder story`
- Diapositives :
  1. (sombre) « À garder · après Noël » · « Le papier cadeau part à la poubelle. Pas le ticket. » · « Les garanties des cadeaux en 6 règles, et le papier à garder pour chacune. »
  2. 1/6 Acheté en magasin · « Échanger un cadeau n'est pas un droit. » Pas d'obligation d'échanger ni de rembourser, soldé ou non ; si le magasin accepte, geste commercial. À garder : le ticket cadeau.
  3. 2/6 Acheté en ligne · « 14 jours pour changer d'avis. » À partir du lendemain de la réception ; frais de retour en général pour l'acheteur sauf prise en charge ; remboursement au plus tard 14 jours après la demande (peut attendre le colis). À garder : confirmation de commande et e-mail de livraison.
  4. 3/6 Il tombe en panne · « 2 ans de garantie légale. » À partir de la livraison, neuf ou d'occasion chez un professionnel ; réparation ou remplacement gratuits sous 30 jours ; réparé sous garantie = 12 mois en plus. À garder : ticket, facture ou bon de livraison.
  5. 4/6 La bonne nouvelle · « Pas à toi de prouver le défaut. » 24 mois (neuf), 12 mois (occasion) ; démarche gratuite. À garder : le justificatif d'achat.
  6. 5/6 Garantie de la marque · « Un bonus. Jamais un remplaçant. » Pas obligatoire ; s'ajoute à la garantie légale, peut l'étendre, ne la remplace pas. À garder : le bon de garantie.
  7. 6/6 On te fait un avoir · « Un avoir, ça expire. » Pas obligatoire ; en principe valable 1 an. À garder : l'avoir lui-même.
  8. (sombre) « Une photo du ticket. Et Kazaia te prévient. » écran Achats & garanties (exemple fictif : fin de garantie console 24 mois, avoir magasin de jouets 35 €, J-30 · J-7) · « Le ticket que tu as cherché le plus longtemps ? » · commentaire + kazaia.fr/verifier, lien en bio.
- Sources (service-public.fr, consultées le 30/11/2026) :
  - « Soldes : règles à respecter » (F24037), vérifié le 21/01/2026 : le professionnel n'a pas l'obligation d'accepter l'échange ou le remboursement d'un achat en magasin ; il peut l'accorder à titre commercial.
  - « Achat à distance : droit de rétractation du consommateur » (F10485), vérifié le 01/01/2026 : « délai minimum de 14 jours calendaires », « à partir du lendemain de la réception du bien », remboursement « au plus tard dans les 14 jours », coûts directs de renvoi pour le consommateur sauf prise en charge.
  - « Achat d'un produit : garantie légale de conformité » (F11094), vérifié le 17/08/2026 : 2 ans à partir de la délivrance (neuf et occasion), présomption 24 mois (neuf) / 1 an (occasion), réparation ou remplacement sous 30 jours, extension de 12 mois après réparation, procédure gratuite, justificatifs bon de livraison / facture / ticket de caisse.
  - « Achat d'un produit : garantie commerciale ou contractuelle » (F11093), vérifié le 02/09/2025 : « n'est pas obligatoire », « s'y ajoute … et peut les étendre », « ne les remplace pas ».
  - « Acompte, avance, arrhes et avoir : quelles différences ? » (F31187), vérifié le 05/08/2025 : avoir non obligatoire, durée de validité « en principe d'1 an ».
- Kazaia (dépôt kazaia, main, lecture seule) : événements `warranty_end` « Fin de garantie — … » (24 mois par défaut + extension) et `credit_expiry` « Avoir bientôt expiré — … » (src/lib/events.ts) ; e-mails J-30 et J-7 (src/app/api/cron/reminders/route.ts) ; module « Achats, Garanties & Avoirs » (src/lib/plans.ts). Aucun prix ni essai cité.
- Texte publié :

> Le papier cadeau part à la poubelle. Pas le ticket. 🎁
>
> Échange en magasin, retour en ligne, panne, garantie de la marque, avoir : 6 règles à connaître avant de faire le grand ménage du 25, et pour chacune, le papier à garder. Règles vérifiées sur service-public.fr.
>
> Et toi, le ticket que tu as cherché le plus longtemps, c'était pour quoi ? Dis-le en commentaire. Ton score de charge mentale sur 100 : le test est en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #garantie #cadeauxdenoel #ticketdecaisse #papiersadministratifs #organisationfamiliale #chargementale #kazaia
- Story (Instagram, 10:05, sans texte) : kicker « À garder » · « Les garanties des cadeaux. » · aperçu de la diapositive 1 · « 6 règles avant de jeter le papier cadeau. Chaque dimanche sur le compte. » · logo ; boules et neige de Noël.

## Tips du matin · mardi 01/12 → lundi 07/12 · 7:30 (déjà en place, aucun nouveau tip)
- Vérifié le 30/11/2026 par la tâche « tips + finition » : les 7 reels de tips existent déjà dans Metricool (créés le 26/11, programmés par Céline), chacun avec sa story à 7:30 (programmée). Aucun tip ni story créé cette semaine.
- Médias : `media/tip-2026-12-0X-<thème>.mp4` (gabarit enneigé `outils/semaines/2026-12-tips/`, musique de Noël intégrée). Textes : `outils/semaines/2026-12-tips/posts.json`.

| Jour | Thème | Tip | Son Instagram | Bulle Instagram |
| --- | --- | --- | --- | --- |
| Mar. 01/12 | Budget | Une somme par personne pour les cadeaux, sur une liste, cochée au fur et à mesure | Yummylicious (Instrumental) | TEST |
| Mer. 02/12 | Enfants et école | Chaque date de l'école va dans l'agenda familial, le papier peut partir | Cafe E Cafune | RAPPELS |
| Jeu. 03/12 | Santé | Photographier les pages vaccins du carnet de santé | Too Bad (Instrumental) | A GARDER |
| Ven. 04/12 | Maison et contrats | Relever les compteurs avant de partir et les prendre en photo (preuve) | Vibe Check | A GARDER |
| Sam. 05/12 | Organisation | Une note partagée « Cadeaux » : qui, quoi, acheté ou pas | Stories | TEST |
| Dim. 06/12 | Charge mentale | Confier une mission entière (repas, cadeaux des cousins, déco) | Set Me Free | TEST |
| Lun. 07/12 | Papiers | Un dossier « Achats importants » : facture, garantie, notice | Shattered Glasses | A GARDER |

- Finition du 30/11 : appel « Abonne-toi… » ajouté au reel du concours (mar. 01/12 18:00, programmé, rien d'autre changé ; pas de TikTok ajouté : post programmé + mécanique du concours propre à Instagram et Facebook). Mercredi, vendredi et carrousel : déjà conformes.
- Manque : le reel du lundi 30/11 18:00 (« La charge invisible ») n'est ni dans Metricool ni dans ce fichier.

## En plus · jeudi 03/12 · 18:00 · « Ça m'apporte quoi au quotidien ? » · reel 20 s · musique de Noël (feu de cheminée)
- Demandé par Céline le 01/12 (question fréquente de son entourage). Fichier : `media/2026-12-01-quotidien.mp4` (source `extra-quotidien.html`).
- Musique : `ffmpeg -i outils/sons/noel/noel-alex-morgan-christmas-fireplace-music-1.mp3 -i outils/sons/noel/noel-alex-morgan-christmas-fireplace-music-2.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" quotidien-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-11-30/extra-quotidien.html 20 media/2026-12-01-quotidien.mp4 --musique noel --son quotidien-son.mp3 --accents 3.2,7.0,10.8,14.6,17.2`
- Déroulé : question « Kazaia, ça m'apporte quoi, au quotidien ? » · 1 Au guichet (attestation d'assurance retrouvée sur le téléphone) · 2 Avant les vacances (carte d'identité de Léa, rappel J-30 / J-7) · 3 Un mardi soir (aspirateur en panne, encore sous garantie, facture jointe) · « Tu arrêtes de tout garder en tête » · fin quiz kazaia.fr/verifier + logo. Léa et l'aspirateur : fictifs.
- Kazaia (dépôt kazaia, main, lecture seule) : événements `id_expiry` « … expire / À renouveler avant la date d'expiration » et `warranty_end` (src/lib/events.ts) ; e-mails J-30 et J-7 (src/app/api/cron/reminders/route.ts, REMINDER_DELTAS = [30, 7]). Aucun prix ni règle administrative cités.
- Texte publié :

> « Kazaia, ça m'apporte quoi, au quotidien ? » 🤍
>
> L'attestation qu'on te réclame au guichet, retrouvée en quelques secondes. La carte d'identité qui expire avant les vacances, signalée à J-30. L'aspirateur en panne : tu sais tout de suite s'il est encore sous garantie.
>
> Une photo, Kazaia range et te prévient au bon moment. Tu arrêtes de tout garder en tête.
>
> Et ta tête, elle porte combien ? Fais le test, lien en bio.
>
> #chargementale #organisationfamiliale #papiersadministratifs #viedefamille #astucemaison #kazaia
