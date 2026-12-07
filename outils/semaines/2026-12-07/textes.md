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
