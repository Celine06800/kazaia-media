# Kazaia · semaine du 14 décembre 2026

Préparé par les tâches du lundi (une par contenu). Brouillons Metricool marque 7477853, à valider par Céline.

## Mercredi 16/12 · 12:00 · Fais le test (+ parrainage) · reel 19,5 s · musique de Noël (sonican « Ready for Christmas »)
- Préparé le 14/12/2026 par la tâche « mercredi ». Pas de decisions.md cette semaine. Le plan de décembre (doc « Réseaux de décembre 2026 ») prévoit ce mercredi « Parrainage » ; la tâche prévoit le pilier « Fais le test ». Les deux sont réunis : test interactif → « Fais le test » → ligne « Offre un mois à ta famille » (parrainage).
- Fichier : `media/2026-12-14-etiquettes.mp4` (source `mercredi-etiquettes.html`).
- Musique : décembre = sons/noel (décision du 26/11, remplace le style « elan » de la tâche comme les mercredis précédents). Morceau jamais utilisé dans un reel jusqu'ici ; 2 extraits fondus :
  `ffmpeg -i outils/sons/noel/noel-sonican-ready-for-christmas-santa-workshop-happiness-1.mp3 -i outils/sons/noel/noel-sonican-ready-for-christmas-santa-workshop-happiness-2.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" etiquettes-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-12-14/mercredi-etiquettes.html 19.5 media/2026-12-14-etiquettes.mp4 --musique noel --son etiquettes-son.mp3 --accents 1.4,10.6,13.8`
- Mise en scène nouvelle pour ce pilier (après 3 questions, jauge, bingo, swipe, sapin, boule à neige) : une grande étiquette de cadeau crème au liseré d'or, avec houx, « Pour : ? » qui pulse ; à chaque tâche, l'étiquette se retourne ; une fois lue, une petite étiquette numérotée tombe sur une guirlande dorée ; au résultat, les lumières de la guirlande s'allument ; fin sur un paquet bleu nuit au ruban d'or, étiquette « toi ». Pas de scénette de nuit, pas de « Enregistre » (bilan du 20/11).
- Déroulé :
  - 0 s : « Le test des étiquettes » · « Combien d'étiquettes sont à ton nom ? » + étiquette « Pour : ? · Toi ? Ou quelqu'un d'autre ? Réponds dans ta tête. » (visible à l'image 1) ; 0,5 s : « 1 étiquette = 1 chose à gérer. Compte les tiennes. »
  - 1,4 à 10,5 s : 7 étiquettes (1,3 s chacune), compteur « Étiquette n / 7 » + « À ton nom ? Compte 1. » : réserver les billets du 24 (et ceux du retour) · inscrire les enfants au centre de loisirs des vacances · les étrennes du gardien, du facteur, des pompiers · le rendez-vous chez le pédiatre, avant la fermeture · la liste au Père Noël, recopiée pour chaque mamie · le dossier de la cantine pour janvier · se souvenir de qui a offert quoi l'an dernier.
  - 10,6 s : « Résultat » · « Ton prénom, combien de fois ? » ; la guirlande s'allume · « 4 ou plus : c'est toi, le Père Noël des papiers. » · « Et pas seulement en décembre. »
  - 13,8 s : paquet « toi » · « Ton vrai score sur 100 ? » · « Fais le test. » · Lien en bio · kazaia.fr/verifier · « Offre un mois à ta famille. Déjà sur Kazaia ? Avec ton lien de parrainage, ton proche reçoit 1 mois de Premium offert. » · logo.
- Kazaia (dépôt kazaia, main, lecture seule, relu le 14/12) : quiz `/verifier` (score de charge mentale sur 100 + formule conseillée). Parrainage : le filleul reçoit 1 mois de Premium (`REFERRED_FREE_MONTHS = 1`, src/lib/founder.ts ; page src/app/app/parrainage/parrainage-client.tsx « Vos filleuls reçoivent 1 mois de Premium offert »). Le mois du parrain n'est toujours PAS cité : src/app/api/cron/qualify-referrals/route.ts ne l'ajoute que si le parrain est famille fondatrice (écart avec « 1 mois offert chacun » déjà signalé le 07/12). Aucun prix, essai, nombre de questions ni règle administrative cité : pas de source réglementaire.
- Couverture : 12,6 s (guirlande allumée, « Ton prénom, combien de fois ? »).
- Texte publié :

> Combien d'étiquettes sont à ton nom ? 🎁
>
> Les billets du 24, le centre de loisirs, les étrennes, le pédiatre avant la fermeture, la liste au Père Noël recopiée pour chaque mamie… Pendant les fêtes, beaucoup de « Pour : » portent le même prénom. Compte les tiennes.
>
> Ton vrai score de charge mentale sur 100 : fais le test, lien en bio.
> Déjà sur Kazaia ? Offre un mois à ta famille : avec ton lien de parrainage (rubrique Parrainage de l'appli), ton proche reçoit 1 mois de Premium offert.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #testchargementale #noel #organisationfamiliale #viedeparent #papiersadministratifs #kazaia

## Vendredi 18/12 · 18:00 · Le papier qui coûte cher · reel 20 s · musique de Noël (atlasaudio « Happy Christmas »)
- Préparé le 14/12/2026 par la tâche « vendredi ». Pas de decisions.md cette semaine ; plan de décembre (doc « Réseaux de décembre 2026 ») : « Garde la facture du cadeau (3) » (garanties, tickets, avoirs).
- Fichier : `media/2026-12-14-avoir-cadeau.mp4` (source `vendredi-avoir.html`).
- Sujets évités (déjà faits) : contrôle technique (02/11, 27/11), garantie du lave-linge (09/11), reconduction, papiers d'identité (17/11), box, salle de sport, avoir de 80 € expiré (26/11, sans règle ni contexte), ticket du cadeau jeté (04/12), extension de garantie (11/12). Angle nouveau : l'avoir donné quand on échange un cadeau après Noël, et la règle (en principe 1 an, pas obligatoire, remboursement si l'article est défectueux).
- Musique : décembre = sons/noel (décision du 26/11 ; remplace le style « nuit » de la tâche, comme les vendredis précédents). Morceau jamais utilisé dans un reel jusqu'ici ; 2 extraits fondus :
  `ffmpeg -i outils/sons/noel/noel-atlasaudio-happy-christmas-1.mp3 -i outils/sons/noel/noel-atlasaudio-happy-christmas-2.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" avoir-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-12-14/vendredi-avoir.html 20 media/2026-12-14-avoir-cadeau.mp4 --musique noel --son avoir-son.mp3 --accents 3.6,7.4,11.0,14.6,17.4`
- Mise en scène nouvelle pour ce pilier (après fiche amende, règle en lignes, scooter au fil d'or, ticket qui s'envole, télé au fil d'or + frise) : un bon d'avoir crème à talon perforé et nœud doré, qui glisse « dans le portefeuille » ; un calendrier de 12 mois (2025) qui s'allument un à un sous la neige, décembre passe au rouge « 27 · FIN » ; le bon remonte en caisse, tampon « EXPIRÉ » ; « 1 an » en or en feuille. Témoignage fictif (décision du 20/11), pas de scénette de nuit, pas de « Enregistre ».
- Déroulé :
  - 0 s : « Témoignage · situation fictive » · « « Mon cadeau de Noël ? Un avoir de 59 €. » » + bon d'avoir (Boutique Lumière · 59,00 € · émis le 27/12/2024 · valable 1 an), visible à l'image 1 ; 1,3 s : « Inès (prénom fictif) · un pull trop petit, échangé juste après Noël » ; 2,5 s : le bon glisse et disparaît.
  - 3,6 s : « Puis l'année passe » · « Rangé. Oublié. » ; les 12 mois de 2025 s'allument, décembre « 27 · FIN » en rouge ; « Le 27/12/2025, sa validité s'arrête. Personne ne le voit passer. »
  - 7,4 s : « Décembre 2026 · en caisse » · « « Il est périmé, madame. » » ; tampon « EXPIRÉ » (8,8 s) ; « 59 € envolés. » · « Il dormait dans son portefeuille. »
  - 11 s : « La règle, en général » · « 1 an » · « Un avoir est en principe valable 1 an. » · Pas obligatoire pour le magasin · Il sert pour un prochain achat · Défectueux ? Remboursement. · « Source : service-public.fr · situation fictive ».
  - 14,6 s : « Avec Kazaia » · « L'avoir a sa date. Et son rappel. » ; rappel « Avoir bientôt expiré · Boutique Lumière · 59,00 € · pense à l'utiliser » J-30 · J-7 · « Un e-mail avant la date limite. »
  - 17,4 s : nœud doré · « Kazaia · ne rien oublier » · « 30 jours d'essai sans carte bancaire. » · Lien en bio · kazaia.fr + logo.
- Source : service-public.fr, « Acompte, avance, arrhes et avoir : quelles différences ? » (F31187, https://www.service-public.gouv.fr/particuliers/vosdroits/F31187), page « Vérifié le 05 août 2025 », consultée le 14/12/2026 : l'avoir « correspond à la valeur d'une marchandise que vous rendez au vendeur » ; le commerçant le propose par geste commercial « car il n'y est pas obligé par la loi » ; « sa durée de validité est en principe d'1 an » ; si le vendeur est fautif (article défectueux, livraison hors délai), on n'est pas obligé d'accepter un avoir : « Le vendeur doit vous rembourser le prix. » Inès, la boutique, les dates et le montant : fictifs.
- Non retenu : la carte cadeau (aucune fiche service-public.fr trouvée sur sa durée de validité).
- Kazaia (dépôt kazaia, main, lecture seule, relu le 14/12) : table `credit_notes` avec `expiryDate` « date de péremption (bon d'achat, carte cadeau…) » et pièce jointe (src/lib/db/schema.ts) ; événement `credit_expiry` « Avoir bientôt expiré — {libellé} », « {montant} € · pense à l'utiliser », ignoré une fois l'avoir utilisé (src/lib/events.ts) ; e-mails J-30 et J-7 (src/app/api/cron/reminders/route.ts, REMINDER_DELTAS = [30, 7]) ; essai 30 jours (src/app/api/trial/start/route.ts, TRIAL_DAYS = 30) ; module « Achats, Garanties & Avoirs » (src/lib/plans.ts). Aucun prix cité.
- Couverture : 9,8 s (bon tamponné « EXPIRÉ » + « 59 € envolés. »).
- Texte publié :

> « Mon cadeau de Noël ? Un avoir de 59 €. » 🎁
>
> Inès échange un pull trop petit juste après Noël 2024. Le magasin lui donne un avoir, qu'elle range dans son portefeuille… et oublie. Décembre 2026, en caisse : périmé depuis un an. Situation fictive, règles réelles (service-public.fr).
>
> En règle générale, un avoir est valable 1 an, et le magasin n'est pas obligé d'en proposer. Si tu en reçois un en échangeant un cadeau, note sa date tout de suite.
>
> Avec Kazaia, l'avoir est rangé avec sa date et on te prévient par e-mail 30 jours puis 7 jours avant. 30 jours d'essai sans carte bancaire, lien en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #avoir #cadeaudenoel #noel #budgetfamilial #papiersadministratifs #chargementale #kazaia

## Dimanche 20/12 · 10:00 · À garder · carrousel 8 diapositives (Instagram + Facebook) + story bulle « À garder » (10:05)
- Préparé le 14/12/2026 par la tâche « dimanche ». Pas de decisions.md cette semaine ; le plan de décembre (doc « Réseaux de décembre 2026 ») prévoit le 20/12 « Carrousel À garder, fin du concours » sans sujet. La fin du concours n'est PAS mentionnée (la tâche interdit toute promo ou concours dans ce contenu) : à poster à part si Céline le souhaite.
- Sujet : « L'enveloppe de Noël : cadeau ou donation ? » (nouveau : ne recoupe ni « 5 signes », ni « papiers gardés pour rien », ni « 6 papiers en 2 minutes », ni « 4 dates avant le 1er janvier », ni « papiers des enfants avant Noël », ni « garanties des cadeaux », ni « route des fêtes » ; le 27/12 reste réservé aux contrats du 1er janvier).
- Décor de Noël : neige, lumières floues, boules or / nuit / neige ; mise en page nouvelle : couverture = enveloppe crème au ruban d'or et sceau de cire « K », carte « Pour toi » avec un « ? » ; diapositives claires = ruban doré en diagonale avec nœud dans le coin, numéro dans un cachet de cire doré, pastille verdict bleu nuit, encadré à filet d'or.
- Décisions du bilan du 20/11 appliquées (prioritaires sur la consigne de la tâche) : pas de « Enregistre ce post » ; dernière diapositive = question ouverte en commentaire + test en bio (kazaia.fr/verifier).
- Fichiers : `media/2026-12-14-enveloppe-noel-1.png` à `-8.png` (source `dimanche-enveloppe.html`) ; story `media/2026-12-14-story-a-garder-1.png` (source `story-a-garder.html`).
- Rendu : `node outils/render-slides.mjs outils/semaines/2026-12-14/dimanche-enveloppe.html media 2026-12-14-enveloppe-noel` · `node outils/render-stories.mjs outils/semaines/2026-12-14/story-a-garder.html media 2026-12-14-story-a-garder story`
- Diapositives :
  1. (sombre) « À garder · l'enveloppe de Noël » · « L'enveloppe de mamie sous le sapin. Cadeau… ou donation ? » · « Ce qui ne se déclare pas, ce qui se déclare, et la date qu'on oublie toujours. »
  2. 1/6 Le présent d'usage · « Un cadeau de Noël n'est pas un don. » · Rien à déclarer · occasion particulière (Noël, anniversaire, mariage, naissance, examen réussi) + valeur raisonnable. Source F1265.
  3. 2/6 « Raisonnable » · « Combien ? Aucun barème. » · Au cas par cas · patrimoine et revenus de celui qui offre, occasion, personne qui reçoit. Réflexe : un doute → service des impôts ou notaire. Sources F1265, impots.gouv.fr.
  4. 3/6 Le don manuel · « Une grosse somme ? C'est un don. » · À déclarer · de la main à la main, irrévocable ; don d'argent déclaré en ligne (espace Finances publiques) ; c'est celui qui reçoit qui déclare. Sources F1265, F36656.
  5. 4/6 Le délai · « Un mois. Même sans rien à payer. » · déclaration dans le mois qui suit le don, même exonéré ; droits éventuels payés en ligne en même temps. Source F36656.
  6. 5/6 Les abattements · « 31 865 € tous les 15 ans. » · grand-parent → petit-enfant 31 865 € sur 15 ans ; moins de 80 ans + petit-enfant majeur : jusqu'à 63 730 € en tout ; parent → enfant 100 000 €. « Exonéré ne veut pas dire rien à déclarer. » Sources F14203, F36656.
  7. 6/6 Le coup de pouce logement · « Il s'arrête le 31 décembre. » · don d'argent pour logement neuf ou rénovation énergétique de la résidence principale : jusqu'à 100 000 € exonérés par donateur, versements jusqu'au 31/12/2026, somme utilisée dans les 6 mois, résidence principale 5 ans. Source F36656.
  8. (sombre) « Le don a une date. Kazaia s'en souvient. » · agenda fictif : « Déclarer le don de Mamie Jo » (25 janv., J-7) et « Travaux de la maison » (juin 2027, J-30 J-7) · « Chez toi, l'enveloppe de Noël, c'est une tradition ? » · commentaire + kazaia.fr/verifier, lien en bio · « Règles générales, pas un conseil fiscal. Prénoms et dates fictifs. »
- Sources, consultées le 14/12/2026 :
  - service-public.fr, « Quelles sont les démarches fiscales pour un don manuel ? » (F1265, https://www.service-public.gouv.fr/particuliers/vosdroits/F1265), « Vérifié le 01 janvier 2026 » : présent d'usage = occasion particulière (dont Noël) + valeur raisonnable, « aucun barème de référence », « vous n'avez rien à déclarer » ; don manuel = transmission de la main à la main, irrévocable ; déclaration en ligne obligatoire pour les sommes d'argent.
  - impots.gouv.fr, « J'ai fait un cadeau à l'occasion d'un événement particulier doit-il être déclaré ? » (https://www.impots.gouv.fr/particulier/questions/jai-fait-un-cadeau-loccasion-dun-evenement-particulier-doit-il-etre-declare), modifié le 07/07/2026 : valeur raisonnable selon la personne, l'occasion, le patrimoine et les revenus.
  - service-public.fr, « Droits de donation - Don d'une somme d'argent » (F36656, https://www.service-public.gouv.fr/particuliers/vosdroits/F36656), « Vérifié le 01 janvier 2026 » : don familial 31 865 € (donateur < 80 ans, bénéficiaire majeur), cumul jusqu'à 63 730 € d'un grand-parent ; déclaration par le bénéficiaire dans le mois, même exonéré ; exonération logement neuf / rénovation énergétique jusqu'à 100 000 € par donateur pour les sommes versées jusqu'au 31/12/2026, utilisées dans les 6 mois, résidence principale 5 ans.
  - service-public.fr, « Quels sont les droits à payer sur une donation selon le lien avec le donateur ? » (F14203, https://www.service-public.gouv.fr/particuliers/vosdroits/F14203), « Vérifié le 13 mai 2026 » : abattements 100 000 € (enfant), 31 865 € (petit-enfant), sur 15 ans.
- Kazaia (dépôt kazaia, main, lecture seule, relu le 14/12) : événements perso (`custom_event`, src/lib/events.ts) dans l'agenda ; e-mails de rappel J-30 et J-7 sur les événements de l'agenda (src/app/api/cron/reminders/route.ts, REMINDER_DELTAS = [30, 7]) ; « Emails de rappel J-30 / J-7 » dès Essentiel (src/lib/plans.ts). Aucun prix, essai, formule ni nombre de questions cité.
- Texte publié :

> L'enveloppe de mamie sous le sapin : cadeau… ou donation ? 🎁
>
> Un cadeau de Noël d'une valeur raisonnable ne se déclare pas. Une grosse somme, si : c'est un don, et celui qui le reçoit a un mois pour le déclarer, même quand il n'y a rien à payer. Abattements entre grands-parents et petits-enfants, coup de pouce logement qui s'arrête le 31 décembre : 6 règles vérifiées sur service-public.fr et impots.gouv.fr. Règles générales : pour ton cas précis, un notaire ou ton service des impôts.
>
> Et chez toi, l'enveloppe de Noël, c'est une tradition ? Dis-le en commentaire. Ton score de charge mentale sur 100 : le test est en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #noel #donation #papiersadministratifs #organisationfamiliale #grandsparents #kazaia

- Story « À garder » (10:05, Instagram, sans texte) : kicker « À garder » · « L'enveloppe de Noël. » (« de Noël. » en italique doré) · aperçu de la diapositive 1 · « Cadeau ou donation ? 6 règles. Chaque dimanche sur le compte. » · logo ; boules et neige de Noël.

## Tips du matin · mardi 15/12 → lundi 21/12 · 7:30 (contrôle du 14/12/2026)
- Aucun tip créé cette semaine : les 7 reels de tip (préparés le 26/11, `media/tip-2026-12-15-budget.mp4` à `tip-2026-12-21-papiers.mp4`, gabarit enneigé `outils/semaines/2026-12-tips/`, musique de Noël intégrée, piste audio AAC vérifiée au ffprobe, 10 s) et leurs 7 stories de 7:30 existent déjà dans Metricool, tous programmés par Céline (draft false). Aucune story ajoutée (pas de doublon).
- Bulles Instagram (règle du 25/11) :

| Jour | Thème | Tip | Son Instagram | Bulle |
|---|---|---|---|---|
| Mar 15/12 | Budget | Cadeau payé en plusieurs fois : noter chaque échéance dans l'agenda dès l'achat | Stories · Chela Rivas | RAPPELS |
| Mer 16/12 | Enfants et école | Scanner chaque bulletin dès réception, un dossier par enfant et par année | Set Me Free · Chela Rivas | A GARDER |
| Jeu 17/12 | Santé | Une trousse des vacances prête, avec les traitements en cours et leur ordonnance | Shattered Glasses · Zeefellaz | A GARDER |
| Ven 18/12 | Maison et contrats | Colis abîmé : photos du carton tout de suite, signaler au vendeur | 1988 · LAVLO | A GARDER |
| Sam 19/12 | Organisation | Une liste de valise enregistrée dans le téléphone, reprise à chaque départ | Night Running · Mike Block | A GARDER |
| Dim 20/12 | Charge mentale | Rayer une chose de sa liste : Noël serein plutôt que parfait | In A Neon Mood · Paul Goldo | TEST |
| Lun 21/12 | Papiers | Photographier chaque carte cadeau avec sa date limite | Yummylicious (Instrumental) · PiNKSHGRFNGR | RAPPELS |

- Finition : mercredi 16/12 (reel, programmé par Céline), vendredi 18/12 (reel, brouillon) et dimanche 20/12 (carrousel, brouillon) ont déjà l'appel « Abonne-toi… » ; les deux reels ont déjà TikTok dans le post et la musique de Noël intégrée (piste audio vérifiée) : aucune modification.
- Manque : reel du lundi 14/12 18:00 (La charge invisible) absent de Metricool et du dépôt.
