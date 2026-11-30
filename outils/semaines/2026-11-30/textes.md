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
