# Kazaia · semaine du 28 décembre 2026

Préparé par les tâches du lundi (une par contenu). Brouillons Metricool marque 7477853, à valider par Céline.

## Mercredi 30/12 · 12:00 · Fais le test · reel 20 s · musique de Noël (hitslab « We wish you a merry Christmas »)
- Préparé le 28/12/2026 par la tâche « mercredi ». Pas de decisions.md cette semaine. Dernier contenu de 2026 : décor de Noël maintenu (décembre), angle « fin d'année ».
- Fichier : `media/2026-12-28-compte-a-rebours.mp4` (source `mercredi-compte-a-rebours.html`).
- Mise en scène nouvelle pour ce pilier (après 3 questions, jauge, bingo, swipe, sapin, boule à neige, étiquettes, tableau des départs) : une horloge de compte à rebours du Nouvel An, cadran bleu nuit aux graduations d'or et houx ; un grand chiffre en or en feuille décompte de 6 à 1 (un par question), l'anneau doré se vide ; six points se remplissent (« Oui ? Compte 1 ») ; à 0, flash et feux d'artifice dorés ; résultat en trois paliers, le dernier surligné d'or ; fin sur « 2027 » en or. Neige et lumières floues. Pas de scénette de nuit, pas de « Enregistre » (bilan du 20/11).
- Musique : décembre = sons/noel (décision du 26/11, remplace le style « elan » de la tâche). Morceau jamais utilisé dans un reel ; 2 extraits fondus :
  `ffmpeg -i outils/sons/noel/noel-hitslab-we-wish-you-a-merry-christmas-1.mp3 -i outils/sons/noel/noel-hitslab-we-wish-you-a-merry-christmas-2.mp3 -filter_complex "[0][1]acrossfade=d=2.5:c1=tri:c2=tri" rebours-son.mp3`
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-12-28/mercredi-compte-a-rebours.html 20 media/2026-12-28-compte-a-rebours.mp4 --musique noel --son rebours-son.mp3 --accents 0.9,10.8,14.95` (Playwright du dépôt lié au Playwright pré-installé, sans « playwright install »).
- Déroulé :
  - 0 s : « Le test du compte à rebours » · « 2026 se termine. Combien de « oui » ? » · « Un oui = 1 point. Réponds dans ta tête. » + horloge « 6 · avant 2027 » (visible à l'image 1).
  - 0,9 à 10,8 s : 6 questions (1,65 s chacune), « En 2026… » : tu as cherché un papier plus de 10 minutes · tu as payé un abonnement que plus personne n'utilise · tu as découvert une date limite… le jour même · tu as rappelé un rendez-vous qui n'était pas le tien · une garantie a expiré avant que tu retrouves la facture · tu as dit « je m'en occupe » plus souvent que les autres.
  - 10,8 s : « 0 », flash, feux d'artifice.
  - 11,35 s : « Minuit · Résultat » · « Combien de « oui » ? » · 0 à 1 : Tu as su déléguer. Respect. · 2 à 3 : Tu as porté beaucoup. · 4 ou + : La mémoire de la maison, c'était toi. · « Tout le monde a fêté 2026. Ta tête, elle, a tout retenu. »
  - 14,95 s : « 2027 » · « Ta première résolution » · « Ton vrai score sur 100 ? » · « Fais le test · lien en bio » · « kazaia.fr/verifier · le score de ta charge mentale, et la formule qui te va. » · logo.
- Source réglementaire : aucune (aucune règle ni chiffre administratif cité).
- Kazaia (dépôt kazaia, main, lecture seule, relu le 28/12) : `src/app/verifier/` (score sur 100, « formule la plus adaptée »). Aucun prix, essai, nombre de questions ni fonctionnalité cité.
- Couverture : 6,5 s (horloge « 3 », question du rendez-vous).
- Texte publié :

> 2026 se termine. Combien de « oui » pour toi ? 🎆
>
> Un papier cherché plus de 10 minutes, un abonnement payé pour rien, une date limite découverte le jour même, une garantie expirée avant de retrouver la facture… Compte tes « oui » dans ta tête, sans tricher.
>
> Ta première résolution 2027 : connaître ton vrai score de charge mentale sur 100. Fais le test, lien en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #testchargementale #bilan2026 #nouvelan #organisationfamiliale #papiersadministratifs #kazaia

## Vendredi 01/01/2027 · 18:00 · Le papier qui coûte cher · reel 20 s · musique « nuit » (Pixabay melodigne « Matin givré », extrait 2)
- Préparé le 28/12/2026 par la tâche « vendredi ». Pas de decisions.md cette semaine.
- Fichier : `media/2026-12-28-declaration-retard.mp4` (source `vendredi-declaration.html`).
- Publication datée du 1er janvier 2027 : AUCUN décor de Noël (retour à la charte normale), musique hors dossier noel (render-reel.mjs choisit noel pour tout fichier daté de décembre, d'où `--son` imposé).
- Sujets évités (déjà faits) : contrôle technique (02/11, 27/11), garantie du lave-linge (09/11), reconduction / box (20/11), papiers d'identité (17/11), salle de sport (21/11), avoir (26/11, 18/12), ticket du cadeau (04/12), extension de garantie (11/12), passeport d'enfant (25/12). Angle nouveau : l'échéance fiscale, la déclaration de revenus envoyée 3 jours après la date limite (+10 %). Bonne résolution du 1er janvier.
- Kazaia (dépôt kazaia, main, lecture seule, relu le 28/12) : `src/lib/events.ts` type `tax_declaration` (« Déclaration <année> à transmettre » · « Date limite de déclaration sur impots.gouv.fr »), rappels e-mail J-30 / J-7 (`src/app/api/cron/reminders/route.ts`) ; module « Budget & Impôts » = formule Premium (`src/lib/plans.ts`), mentionné à l'écran et dans le texte ; essai 30 jours sans carte bancaire.
- Mise en scène nouvelle pour ce pilier (après fiche amende, règle en lignes, scooter, ticket, télé + frise, bon d'avoir + calendrier, enveloppe + passeports) : un éphéméride crème à anneaux d'or « DATE LIMITE · J » ; une boîte de réception (1 284 non lus, mails fictifs) qui défile puis ralentit sur le mail des impôts qui s'éclaire d'or ; les feuilles s'arrachent J → J+1 (« Demain, sans faute. ») → J+2 (« Ce soir, promis. ») → J+3, tampon rouge « MAJORATION » ; « +10 % » en or et compteur 0 → 180 € ; notification Kazaia J-30 ; fin « 2027 » en or. Poussière dorée, pas de neige. Témoignage fictif (bilan du 20/11), pas de scénette de nuit, pas de « Enregistre ».
- Rendu : `node outils/render-reel.mjs outils/semaines/2026-12-28/vendredi-declaration.html 20 media/2026-12-28-declaration-retard.mp4 --son outils/sons/lumineux/lumineux-melodigne-matin-givre-2.mp3 --musique nuit --accents 3.4,7.4,10.8,14.6,17.4` (Playwright du dépôt lié au Playwright pré-installé).
- Déroulé :
  - 0 s : « Témoignage · situation fictive » · « « 3 jours de retard. 180 € de plus. » » + éphéméride « DATE LIMITE · J · Déclaration de revenus » (visible à l'image 1) ; 1,3 s : « Julie (prénom fictif) · sa déclaration de revenus, l'an dernier ».
  - 3,4 s : « La date ? Elle l'avait reçue. » · « Noyée dans 1 284 non lus. » ; la boîte défile, le mail « Impôts · déclaration en ligne » s'éclaire à 6 s.
  - 7,4 s : « Les jours passent » · « « Je l'ai envoyée trois jours après. » » ; feuilles J, J+1, J+2 arrachées ; J+3 + tampon « MAJORATION » à 10 s.
  - 10,8 s : « La règle » · « +10 % » · « En règle générale, une déclaration en retard, c'est 10 % de plus sur l'impôt dû. » · Impôt dû (exemple) 1 800 € · Majoration de 10 % + 180 € · Intérêts de retard 0,20 % / mois · « Calculée sur l'impôt dû, même si tu as déjà payé à la source. » · « Source : service-public.fr · situation fictive ».
  - 14,6 s : « Avec Kazaia » · « Tu notes la date. Kazaia s'en souvient. » · notification « KAZAIA · RAPPEL · J-30 · Déclaration 2026 à transmettre » · J-30 · J-7 · « Un e-mail 30 jours avant. Pas 3 jours après. » · « Module Budget & Impôts · formule Premium ».
  - 17,4 s : « 2027 » · « Ne rien oublier » · « 30 jours d'essai sans carte bancaire. » · « Lien en bio · kazaia.fr » · logo.
- Source : service-public.fr, « Impôt sur le revenu - Quelles sanctions en cas de déclaration en retard ? » (https://www.service-public.gouv.fr/particuliers/vosdroits/F34175), page « Vérifié le 05 juin 2026 », consultée le 28/12/2026 : majoration de 10 % de l'impôt dû, calculée sans déduire le prélèvement à la source ; intérêts de retard 0,20 % par mois. Recoupé avec l'article 1728 du CGI (Légifrance, version en vigueur, données du 18/12/2026). Seul le cas simple (10 %, sans mise en demeure) est cité : service-public.fr mentionne encore un taux de 20 % après mise en demeure que l'article 1728 en vigueur ne contient plus.
- Couverture : 2 s (accroche + éphéméride).
- Texte publié :

> 3 jours de retard. 180 € de plus.
>
> Julie avait reçu le mail avec la date limite. Il a coulé sous 1 284 non lus, et sa déclaration de revenus est partie trois jours trop tard. En règle générale, c'est une majoration de 10 % de l'impôt dû, plus des intérêts de retard.
> Situation fictive, règles réelles (service-public.fr).
>
> Avec Kazaia, tu notes la date une fois et tu reçois un e-mail 30 jours avant, puis 7 jours avant (module Budget & Impôts, formule Premium). 30 jours d'essai sans carte bancaire, lien en bio ✨
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #impots #declarationderevenus #papiersadministratifs #organisationfamiliale #resolution2027 #kazaia

## Dimanche 03/01 · 10:00 · À garder · carrousel 8 diapositives (Instagram + Facebook) + story bulle « À garder » (10:05)
- Préparé le 28/12/2026 par la tâche « dimanche ». Pas de decisions.md cette semaine. Sujet choisi selon les temps forts : contrats renouvelés au 1er janvier (piste du mois), juste avant la campagne « grand tri » de janvier déjà programmée (04/01 → 11/01).
- Sujet : « Reconduit le 1er janvier ? Tu n'es pas coincé·e » : les règles de sortie, contrat par contrat (nouveau : le 22/11 « 4 dates avant le 1er janvier » ne traitait que l'information avant reconduction et renvoyait « assurances, mutuelles, téléphone, internet : règles à part » ; c'est ici l'objet du carrousel).
- Retour à la charte normale (publication datée de 2027) : aucun décor de Noël. Mise en page nouvelle : couverture = courrier fictif tamponné « RECONDUIT 01·01·2027 » ; diapositives claires = onglet de classeur bleu nuit avec icône, compteur 1/5 à 5/5, frise de délais à trois points, encadré « Le réflexe ».
- Décisions du bilan du 20/11 appliquées (prioritaires sur la consigne de la tâche) : pas de « Enregistre ce post » ; dernière diapositive = question ouverte en commentaire + test en bio.
- Fichiers : `media/2026-12-28-reconduit-1.png` à `-8.png` (source `dimanche-reconduit.html`) ; story `media/2026-12-28-story-a-garder-1.png` (source `story-a-garder.html`).
- Rendu : `node outils/render-slides.mjs outils/semaines/2026-12-28/dimanche-reconduit.html media 2026-12-28-reconduit` · `node outils/render-stories.mjs outils/semaines/2026-12-28/story-a-garder.html media 2026-12-28-story-a-garder story`
- Diapositives :
  1. (sombre) « À garder · contrats » · « Reconduit le 1er janvier ? Tu n'es pas coincé·e. » · « Assurance, mutuelle, box, salle de sport : ce que dit la règle, contrat par contrat. » · courrier fictif tamponné.
  2. 1/5 Auto · habitation · « Après un an, tu pars quand tu veux. » Frise : 1re année → quand tu veux, sans pénalité → effet 1 mois après réception. Auto, ou habitation pour un locataire : le nouvel assureur envoie la demande ; propriétaire : tu l'envoies ; part de prime remboursée. Réflexe : comparer d'abord. Sources F19083, F2659.
  3. 2/5 Mutuelle santé · « Un an d'engagement. Ensuite, tu es libre. » Contrat individuel (pas celui de l'employeur) ; l'assureur rappelle la date limite avec l'avis d'échéance. Réflexe : noter la date anniversaire. Source F20314.
  4. 3/5 Box · mobile · « Résilié en 10 jours. Au plus tard. » Résiliation en ligne sans conseiller ni courrier ; engagement 24 mois : mensualités jusqu'au 12e mois puis 25 % du reste. Réflexe : vérifier la fin d'engagement. Source F22486.
  5. 4/5 Sport · alarme · entretien · « Pas prévenu·e ? Tu peux partir tout de suite. » Courrier entre 3 mois et 1 mois avant la date limite ; sinon résiliation immédiate et gratuite par LRAR, remboursement sous 30 jours. Réflexe : garder le courrier ou noter son absence. Source F33991.
  6. 5/5 Le bouton · « Pas besoin de lettre. Trois clics suffisent. » Box, téléphone, énergie, salle de sport, assurances et mutuelles souscriptibles en ligne ; chercher le bouton dans l'espace client. Réflexe : capturer la confirmation. Source F33991.
  7. Kazaia · « Note l'échéance une fois. Kazaia te prévient. » Liste fictive (assurance habitation, salle de sport en reconduction tacite, box, mutuelle) avec pastilles J-30 / J-7. « Un e-mail 30 jours puis 7 jours avant chaque échéance, dès la formule Essentiel. Exemple fictif. »
  8. (sombre) « Quel contrat tu gardes juste parce que résilier te fatigue ? » · « Dis-le-nous en commentaire. Et ta charge mentale, elle est à combien sur 100 ? » · bouton « Fais le test · kazaia.fr/verifier » · « Lien en bio. Règles générales, pas un conseil juridique. »
- Story bulle « À garder » : « À garder » · « Reconduit ? Pas coincé·e. » · aperçu de la 1re diapositive · « Tes contrats, règle par règle. Chaque dimanche sur le compte. » · logo.
- Sources, consultées le 28/12/2026 :
  - service-public.fr, « Assurance habitation : résiliation du contrat » (F19083, https://www.service-public.gouv.fr/particuliers/vosdroits/F19083), « Vérifié le 01 juillet 2023 » : après la 1re année, à tout moment sans pénalité ; locataire : demande envoyée par le nouvel assureur ; effet 1 mois après réception ; remboursement de la période restante.
  - service-public.fr, « Assurance auto (véhicule à moteur) : résiliation du contrat » (F2659, https://www.service-public.gouv.fr/particuliers/vosdroits/F2659), « Vérifié le 01 juillet 2023 » : à tout moment après la 1re année ; demande envoyée par le nouvel assureur ; effet 1 mois après réception.
  - service-public.fr, « Couverture maladie complémentaire (mutuelle) » (F20314, https://www.service-public.gouv.fr/particuliers/vosdroits/F20314), « Vérifié le 01 octobre 2026 » : contrat individuel résiliable à tout moment après un an ; date limite rappelée avec l'avis d'échéance.
  - service-public.fr, « Téléphone, internet ou télévision : résiliation du contrat » (F22486, https://www.service-public.gouv.fr/particuliers/vosdroits/F22486), « Vérifié le 08 juin 2026 » : effet dans un délai maximal de 10 jours ; résiliation en ligne sans conseiller ni courrier ; engagement 24 mois : mensualités jusqu'au 12e mois puis 25 % du reste (hors motif légitime).
  - service-public.fr, « Peut-on résilier un contrat de prestation de services à tacite reconduction ? » (F33991, https://www.service-public.gouv.fr/particuliers/vosdroits/F33991), « Vérifié le 20 mars 2026 » : information au plus tôt 3 mois et au plus tard 1 mois avant la date limite ; à défaut, résiliation immédiate et gratuite par LRAR, remboursement sous 30 jours ; résiliation en 3 clics (opérateurs, énergie, salles de sport, sites de rencontres, assurances et mutuelles pouvant être conclues en ligne).
- Kazaia (dépôt kazaia, main, lecture seule, relu le 28/12) : événement `tacit_renewal` « Reconduction tacite — … (préavis N j) » et fin de contrat (src/lib/events.ts) ; « Emails de rappel J-30 / J-7 » dès Essentiel (src/lib/plans.ts). Aucun prix cité.
- Texte publié :

> Ton contrat a repris pour un an le 1er janvier ? Tu n'es pas coincé·e. 🔑
>
> Assurance auto ou habitation, mutuelle, box, salle de sport : chaque contrat a sa porte de sortie. Après un an, tu peux quitter ton assureur quand tu veux. Ta box se résilie en 10 jours au plus. Et si personne ne t'a prévenu·e de la reconduction, tu peux partir tout de suite. Règles vérifiées sur service-public.fr.
>
> Quel contrat tu gardes juste parce que résilier te fatigue ? Dis-le en commentaire 👇 Ton score de charge mentale sur 100 : le test est en bio.
>
> Abonne-toi pour un conseil chaque matin. Ici, on soulage ta charge mentale.
>
> #chargementale #resiliation #contrats #papiersadministratifs #organisationfamiliale #budgetfamille #kazaia

## Tips du matin · mardi 29/12 → lundi 04/01 · 7:30 (préparé le 28/12/2026)
- 29, 30 et 31/12 : reels de tip (préparés le 26/11, gabarit enneigé `outils/semaines/2026-12-tips/`) et stories de 7:30 déjà en place, programmés par Céline (draft false), TikTok dans le post, appel « Abonne-toi… » présent : rien créé.
- 01 → 04/01/2027 : 4 nouveaux tips, charte normale (aucun décor de Noël en 2027). Gabarit `tip-gabarit.html` (copie de 2026-11-16), générateur `tips-generateur.py` (lancé depuis outils/). Rendu : `node outils/render-reel.mjs outils/semaines/2026-12-28/tip-<date>-<thème>.html 10 media/tip-<date>-<thème>.mp4 --musique <style> --graine <n> --accents 3.6,7.2`. Piste audio AAC vérifiée (ffprobe), planche 2,5 / 5,5 / 9,2 s contrôlée.
- Stories : le 01, 02, 03 et 04/01 à 7:30, une story existe déjà dans Metricool (créée par le compte de Mehdi, programmée) : aucune story de tip créée ces jours-là (règle « jamais de doublon »), à arbitrer par Céline.

| Jour | Thème | Tip | Musique intégrée | Son Instagram | Bulle |
|---|---|---|---|---|---|
| Mar 29/12 | Budget | (existant) Lister les prélèvements connus de janvier | Noël | Night Running · Mike Block | RAPPELS |
| Mer 30/12 | Enfants et école | (existant) Vérifier cartable et cahier de liaison dès aujourd'hui | Noël | In A Neon Mood · Paul Goldo | RAPPELS |
| Jeu 31/12 | Santé | (existant) Prendre aujourd'hui le rendez-vous repoussé depuis des mois | Noël | Yummylicious (Instrumental) · PiNKSHGRFNGR | RAPPELS |
| Ven 01/01 | Maison et contrats | Attestation d'assurance habitation 2027 : la télécharger et la ranger avec le bail | lumineux-atlasaudio-morning-2 | Cafe E Cafune · Company Money (777800535229032) | A GARDER |
| Sam 02/01 | Organisation | Noter d'un coup dans l'agenda les dates qui reviennent chaque année | elan-kulakovka-uplifting-positive-2 | Too Bad (Instrumental) · Company Money (1343702306838512) | RAPPELS |
| Dim 03/01 | Charge mentale | Bloquer une heure par semaine à son nom dans l'agenda | lumineux-melodigne-tour-de-manege-2 | Vibe Check · Jayme Stone (3541783072700683) | TEST |
| Lun 04/01 | Papiers | Le grand tri : une boîte, 15 minutes, trois piles (garder, traiter, jeter) | elan-starostin-positive-positive-music-2 | Stories · Chela Rivas (693181922910715) | A GARDER |

- Source (01/01) : service-public.fr F1349 « Obligation du locataire : assurance habitation couvrant les risques locatifs » (vérifié le 16/04/2025, consulté le 28/12/2026) : attestation à fournir « une fois par an, à la demande du propriétaire (ou de l'agence immobilière) ».
- Fichiers : `media/tip-2027-01-01-maison.mp4`, `media/tip-2027-01-02-organisation.mp4`, `media/tip-2027-01-03-charge-mentale.mp4`, `media/tip-2027-01-04-papiers.mp4`.
- Textes publiés :
  - 01/01 : « Ton attestation d'assurance habitation 2027, rangée ? 🏠 / Le tip du matin : dès qu'elle est prête, télécharge-la depuis ton espace assuré et range-la avec ton bail. Locataire ? Ton propriétaire peut te la demander une fois par an. »
  - 02/01 : « Les dates de 2027, dans ta tête ? 📅 / Le tip du matin : ouvre ton agenda et note d'un coup tout ce qui revient chaque année : anniversaires, échéances, révisions. »
  - 03/01 : « Et ton temps à toi, il est où ? 🌿 / Le tip du matin : bloque une heure par semaine à ton nom, dans l'agenda. Ce créneau, tu ne l'annules pas. »
  - 04/01 : « Le grand tri, par où commencer ? 📦 / Le tip du matin : une seule boîte, un minuteur de 15 minutes, trois piles : garder, traiter, jeter. Dans le doute, tu gardes. »
- Finition du soir : mercredi 30/12 (reel), vendredi 01/01 (reel) et dimanche 03/01 (carrousel) ont déjà l'appel « Abonne-toi… » ; les reels ont TikTok dans le post et une musique Pixabay intégrée : aucune modification.
- Manque : reel du lundi 28/12 18:00 (La charge invisible) absent de Metricool et du dépôt.
