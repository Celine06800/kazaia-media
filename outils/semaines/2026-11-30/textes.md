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
