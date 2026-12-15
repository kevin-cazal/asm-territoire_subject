# Mode libre
<!-- ws: {type: chapter, topology: free} -->

Un seul programme, une grande mémoire, un écran. Ton programme ne se bat plus : il affiche, il lit le clavier, il dessine. Les défis se font dans n'importe quel ordre. Chaque défi donne ses outils, un objectif, et ce que tu dois voir à l'écran ; il se valide par un code que donne l'encadrant.

<!-- Brouillon du 15/12 (puces) : la machine du mode libre est à fixer sur la page à cocher « ASM Partie 3 mode libre ». Adresses, noms et appels système ci-dessous = la recommandation de cette page. -->

## La machine du mode libre

- Une mémoire de 65 536 cases, ton programme en case 0 ; 4 096 cases de code au plus.
- L'écran texte : 40 colonnes × 25 lignes à partir de la case `TEXTE` (61440). Une case contient le code d'un caractère : 65 = A, 32 = espace, 0 = rien.
- L'écran de tuiles : 32 × 24 tuiles à partir de la case `TUILES` (62464). Une case contient la couleur de la tuile, sur 8 bits : RRRGGGBB, 224 = rouge, 28 = vert, 3 = bleu, 255 = blanc, 0 = noir.
- Le clavier : la case `CLAVIER` (65520) contient le code de la dernière touche tapée, 0 quand rien ; la case `TOUCHES` (65521) contient les touches tenues, un bit chacune : 1 haut, 2 bas, 4 gauche, 8 droite, 16 espace.
- Quatre appels système : `SYS lisc` (attend une touche, son code dans `r3`), `SYS lisn` (attend un nombre puis Entrée, dans `r3`), `SYS ecrisc` (écrit `r0` comme caractère au curseur), `SYS ecrisn` (écrit `r0` en décimal). `SYS image` attend la prochaine image de l'écran (30 par seconde).
- Deux directives : `message: TXT "Bonjour"` pose les codes des lettres puis un 0 ; `NUM 3 1 4` pose des nombres. L'étiquette donne l'adresse : `SET r1 #message`.
- Pas de match : le programme tourne jusqu'à `STP` ou jusqu'à Arrêter. Pas de bot, pas de « fautif ».

## Texte

### Bonjour
<!-- ws: {type: exercise, id: libre-bonjour, points: 100} -->

- `TXT` pose la chaîne, une boucle lit chaque case avec `LD` et l'écrit avec `SYS ecrisc`, jusqu'au 0.
- Notion : une chaîne est une suite de nombres qui finit par 0.
- Réussi si : « Bonjour » est écrit sur l'écran texte, puis le programme affiche « arrêté (STP) ».

### La longueur d'une chaîne
<!-- ws: {type: exercise, id: libre-longueur, points: 150} -->

- La même boucle, qui compte au lieu d'écrire, puis `SYS ecrisn` affiche le compte.
- Notion : parcourir une suite jusqu'à son 0 final.
- Réussi si : le nombre affiché est la longueur de la chaîne posée par `TXT`, pour deux chaînes différentes.

### L'écho
<!-- ws: {type: exercise, id: libre-echo, points: 150} -->

- `SYS lisc` attend une touche, `SYS ecrisc` l'écrit : ce que tu tapes apparaît, jusqu'à Entrée.
- Notion : une lecture bloque le programme jusqu'à une touche.
- Réussi si : chaque lettre tapée s'affiche, et Entrée arrête le programme.

## Nombres

### Le double
<!-- ws: {type: exercise, id: libre-double, points: 100} -->

- `SYS lisn` lit un nombre tapé, `ADD` le double, `SYS ecrisn` l'écrit.
- Réussi si : tu tapes 21 puis Entrée, l'écran montre 42.

### Compte à rebours
<!-- ws: {type: exercise, id: libre-rebours, points: 150} -->

- Écrire 10, 9, … 0 à la ligne, un nombre par seconde : `SYS ecrisn`, 10 dans `r0` puis `SYS ecrisc` pour la ligne, et trente `SYS image` entre deux nombres.
- Notion : le temps se compte en images.
- Réussi si : les nombres descendent de 10 à 0, à peu près un par seconde, puis « arrêté (STP) ».

## Tuiles

### Un carré de couleur
<!-- ws: {type: exercise, id: libre-carre, points: 100} -->

- `ST` écrit une couleur dans les cases de `TUILES` : une ligne de 32 cases, un carré de 8 × 8 est huit lignes de 8 cases.
- Notion : l'écran est une mémoire, une ligne d'écran est une suite de cases.
- Réussi si : un carré rouge de 8 tuiles de côté apparaît, avec un coin en haut à gauche.

### Le dégradé
<!-- ws: {type: exercise, id: libre-degrade, points: 150} -->

- Une boucle écrit 0, 1, 2 … 255 dans les 256 premières cases de `TUILES` : huit lignes de 32 tuiles.
- Notion : la couleur est un nombre, RRRGGGBB.
- Réussi si : les huit premières lignes montrent toutes les couleurs, du noir au blanc.

### Le curseur
<!-- ws: {type: exercise, id: libre-curseur, points: 200} -->

- Une tuile blanche ; à chaque image, lire `TOUCHES`, effacer la tuile, changer sa position selon les bits, la redessiner.
- Notion : une boucle de jeu : lire, calculer, dessiner, attendre l'image.
- Réussi si : la tuile suit les flèches sans laisser de trace, et ne sort pas de l'écran.

## Jeu

### L'oiseau
<!-- ws: {type: exercise, id: libre-oiseau, points: 400, requires: [libre-curseur]} -->

- Demande d'avoir fait Le curseur. Une tuile jaune qui tombe d'une ligne toutes les quatre images ; espace la fait monter de trois lignes ; un mur de tuiles vertes avec un trou avance d'une colonne par image depuis la droite ; toucher le mur arrête le jeu ; le nombre de murs passés s'écrit sur l'écran texte.
- Notion : un état (position, vitesse, score) tenu dans des cases de la mémoire, mis à jour à chaque image.
- Réussi si : l'oiseau tombe et saute à la barre espace, un mur passe, le score monte, et toucher un mur affiche « arrêté (STP) ».

# Fin de la partie 3

Tu as écrit des programmes qui parlent, qui écoutent et qui dessinent, dans la même mémoire qu'en partie 1. Montre ton jeu à l'encadrant.
