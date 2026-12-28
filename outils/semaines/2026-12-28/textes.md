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
