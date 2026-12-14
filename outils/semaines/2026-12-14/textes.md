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
