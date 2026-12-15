# Mode libre
<!-- ws: {type: chapter, topology: free} -->

Un seul programme, une grande mémoire, un écran. Ton programme ne se bat plus : il écrit sur l'écran, lit le clavier, colore des tuiles. Les défis se font dans n'importe quel ordre. Chaque défi donne ses outils, un objectif, et ce que tu dois voir à l'écran ; il se valide par un code que donne l'encadrant.

## La machine du mode libre

Dans l'arène, le mode libre remplace le match : pas de bot, pas de cycles comptés, le programme tourne jusqu'à `STP` ou jusqu'à Pause.

- La mémoire a 8192 cases, 128 par ligne. La grille les montre en couleurs ; zoome (molette ou bouton +) pour lire les mots.
- Le début de la mémoire est l'écran et le clavier. Ton code est posé en case 2048 (`PROG`). Les adresses se comptent depuis la case 0 : `@5` est la case 5. `r1` contient la première case libre après ton code, `r2` vaut 0.
- L'écran texte : 40 colonnes × 25 lignes à partir de la case 0 (`TEXTE`). Une case contient le code d'un caractère : 65 = A, 97 = a, 48 = 0, 32 = espace, 0 = rien. La machine tient un curseur : chaque caractère écrit avance le curseur, 10 va à la ligne, 8 efface le caractère d'avant ; en bas de l'écran, tout remonte d'une ligne.
- L'écran de tuiles : 32 colonnes × 24 lignes à partir de la case 1024 (`TUILES`). Une case contient la couleur de sa tuile, de 0 à 15 : 0 noir, 1 bleu nuit, 2 prune, 3 vert foncé, 4 brun, 5 gris foncé, 6 gris clair, 7 blanc, 8 rouge, 9 orange, 10 jaune, 11 vert, 12 bleu, 13 lavande, 14 rose, 15 pêche.
- Le clavier : clique sur l'écran, un cadre bleu apparaît, les touches vont au programme. La case 1792 (`CLAVIER`) contient le code de la dernière touche tapée, 0 quand rien. La case 1793 (`TOUCHES`) contient les touches tenues en ce moment, un bit chacune : 1 haut, 2 bas, 4 gauche, 8 droite, 16 espace.
- Les noms `TEXTE`, `TUILES`, `CLAVIER`, `TOUCHES` et `PROG` s'écrivent à la place du nombre : `SET r1 #TUILES`.
- Cinq appels système : `SYS putc` écrit `r0` comme caractère au curseur ; `SYS putn` écrit `r0` en décimal ; `SYS getc` attend une touche et met son code dans `r3` ; `SYS getn` attend un nombre tapé puis Entrée et le met dans `r3` ; `SYS vsync` attend la prochaine image de l'écran, il y en a 30 par seconde.
- Trois directives posent des nombres dans la mémoire, après ton code : `TXT "Bonjour"` pose le code de chaque lettre puis un 0 ; `NUM 3 1 4` pose 3, 1 et 4 ; `BIN 00011000` pose une ligne de huit bits, le nombre 24. Une étiquette devant donne leur adresse : `message: TXT "Bonjour"` puis `SET r1 #message`. Les directives vont après le `STP` : le programme ne doit pas les exécuter.
- Un sprite : des cases qui se suivent, une par ligne, les huit bits de chaque case sont huit tuiles. `SYS sprite` le dessine : `r1` = l'adresse du sprite, `r2` = son nombre de lignes, `r3` = la case de la tuile du coin haut gauche (`TUILES` + 32 × y + x), `r0` = la couleur. Un bit à 1 peint la tuile, un bit à 0 ne touche à rien ; la couleur 0 efface.

## Texte

### Bonjour
<!-- ws: {type: exercise, id: libre-bonjour, points: 100} -->
<!-- étape de modelage : le programme est donné, il introduit TXT, LD jusqu'au 0 et SYS putc -->

Afficher un texte sur l'écran.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une chaîne** est une suite de cases qui finit par un 0. `TXT "Bonjour"` la pose après ton code ; `SET r1 #message` met son adresse dans `r1`.

> 🧰 **Afficher une chaîne** : lire la case `r1` avec `LD`, l'écrire avec `SYS putc`, passer à la suivante, jusqu'au 0. Le programme à recopier :
>
> ```
> SET r1 #message
> boucle:
>   LD r0 r1
>   CMP r0 #0
>   JZ fin
>   SYS putc
>   INC r1
>   JMP boucle
> fin:
>   STP
> message:
>   TXT "Bonjour"
> ```

> 🧰 `SET r0 #10` puis `SYS putc` va à la ligne.
>
> ![Une chaîne : TXT pose le code de chaque lettre dans une case puis un 0 ; r1 contient l'adresse de la case, LD r0 r1 lit son code, SYS putc écrit la lettre à l'écran, INC r1 passe à la suivante ; la case qui vaut 0 donne Z à CMP, JZ fin saute à STP.](img/outil-chaine.webp)
> <!-- ws:anim {src: img/outil-chaine.webm, chapters: img/outil-chaine.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** recopier le programme, le lancer, puis changer le texte et ajouter une deuxième ligne.

**C'est réussi si :** l'écran texte montre ton texte sur deux lignes et le programme affiche « arrêté (STP) ».

### La longueur d'une chaîne
<!-- ws: {type: exercise, id: libre-longueur, points: 150} -->

Compter les lettres d'une chaîne, sans les afficher.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Compter** : un registre part de 0 et prend 1 de plus (`INC`) à chaque case lue qui n'est pas 0.

> 🧰 **`SYS putn`** écrit le nombre qui est dans `r0`, en décimal : 12 s'affiche « 12 ».
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un programme qui parcourt une chaîne posée par `TXT`, compte ses lettres et affiche le nombre.

**C'est réussi si :** l'écran montre le nombre de lettres de ta chaîne ; tu changes la chaîne, tu relances, le nombre change avec elle.

### L'écho
<!-- ws: {type: exercise, id: libre-echo, points: 150} -->

Afficher ce que tu tapes.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`SYS getc`** bloque le programme jusqu'à une touche tapée, puis met son code dans `r3`. L'arène affiche « bloqué : lecture d'une touche » pendant l'attente. Clique sur l'écran avant de taper.

> 🧰 **Entrée** a le code 10 : `CMP r3 #10` puis `JZ` sort de la boucle.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** une boucle qui lit une touche et l'écrit, jusqu'à Entrée, puis s'arrête.

**C'est réussi si :** chaque lettre que tu tapes apparaît sur l'écran texte, et Entrée affiche « arrêté (STP) ».

## Nombres

### Le double
<!-- ws: {type: exercise, id: libre-double, points: 100} -->

Lire un nombre, répondre.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`SYS getn`** bloque le programme jusqu'à un nombre tapé puis Entrée ; les chiffres s'affichent au curseur pendant la frappe, le nombre arrive dans `r3`.

> 🧰 **Doubler** : `ADD r0 r0` ajoute `r0` à lui-même.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un programme qui lit un nombre et affiche son double sur la ligne suivante.

**C'est réussi si :** tu tapes 21 puis Entrée, l'écran montre 42 en dessous, et le programme affiche « arrêté (STP) ».

### Compte à rebours
<!-- ws: {type: exercise, id: libre-rebours, points: 150} -->

Afficher 10, 9, 8 … 0, un nombre par seconde.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`SYS vsync`** bloque le programme jusqu'à la prochaine image de l'écran. Il y a 30 images par seconde : trente `SYS vsync` font une seconde. Une boucle qui appelle `SYS vsync` trente fois, c'est une attente d'une seconde.

> 🧰 **Un nombre par ligne** : `SYS putn`, puis 10 dans `r0` et `SYS putc`.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un programme qui affiche 10, puis 9, puis … 0, une ligne par nombre et une seconde entre deux nombres, puis s'arrête.

**C'est réussi si :** les nombres descendent de 10 à 0 au rythme d'un par seconde, puis le programme affiche « arrêté (STP) ».

## Tuiles

### Un carré de couleur
<!-- ws: {type: exercise, id: libre-carre, points: 100} -->

Colorer des tuiles.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une tuile** est une case à partir de `TUILES` (1024) : la tuile de la colonne x et de la ligne y est la case 1024 + 32 × y + x. Écrire 8 dedans la rend rouge.

> 🧰 **Une ligne de tuiles** : `ST r0 r1` puis `INC r1`, en boucle. **La ligne suivante** est 32 cases plus loin : `ADD r1 #32` depuis le début de la ligne.
>
> ![L'écran est dans la mémoire : les cases 1024 à 1791 sont les tuiles, une case par tuile, 32 par ligne ; ST r0 r1 écrit 8 dans la case 1024 et la tuile en haut à gauche devient rouge ; INC r1 : la tuile d'à côté ; 32 cases plus loin : la tuile du dessous ; l'écran texte marche pareil avec les codes des lettres.](img/outil-ecran.webp)
> <!-- ws:anim {src: img/outil-ecran.webm, chapters: img/outil-ecran.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un carré rouge de 8 tuiles de côté dont le coin est en haut à gauche de l'écran de tuiles.

**C'est réussi si :** l'écran de tuiles montre un carré rouge de 8 × 8 en haut à gauche, rien d'autre.

### Le dégradé
<!-- ws: {type: exercise, id: libre-degrade, points: 150} -->

Toutes les couleurs sur une ligne.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Les 16 couleurs** sont les nombres de 0 à 15. Une boucle qui écrit un registre dans une tuile puis l'incrémente pose une couleur par tuile.

> 🧰 **Au-delà de 15**, une couleur recommence : 16 est noir comme 0, 17 est bleu nuit comme 1.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** la première ligne de l'écran de tuiles montre les 16 couleurs dans l'ordre, deux tuiles par couleur.

**C'est réussi si :** la ligne du haut va du noir à la pêche en 16 bandes de deux tuiles, dans l'ordre des nombres.

### Le sprite
<!-- ws: {type: exercise, id: libre-sprite, points: 150} -->

Un dessin de huit lignes, posé sur l'écran d'un seul appel.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Un sprite** s'écrit avec `BIN`, une ligne par ligne du dessin, après le `STP` : `oiseau:` puis huit `BIN 00011000`-style lignes. Chaque 1 est une tuile peinte, chaque 0 une tuile laissée telle quelle.

> 🧰 **`SYS sprite`** dessine le sprite dont l'adresse est dans `r1`, sur `r2` lignes, à partir de la case `r3` (une tuile : `TUILES` + 32 × y + x), avec la couleur `r0`. Il coûte un cycle par ligne. Dessiner le même sprite avec la couleur 0 l'efface.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un sprite de ton choix, en huit lignes, dessiné au milieu de l'écran, effacé, puis redessiné dans un coin.

**C'est réussi si :** le sprite apparaît au milieu, disparaît, réapparaît dans un coin, et le programme affiche « arrêté (STP) ».

### Le curseur
<!-- ws: {type: exercise, id: libre-curseur, points: 200, requires: [libre-sprite]} -->

Demande d'avoir fait Le sprite. Un sprite que les flèches déplacent.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Les touches tenues** sont dans la case `TOUCHES` (1793) : 1 haut, 2 bas, 4 gauche, 8 droite, 16 espace. Plusieurs touches tenues s'additionnent : haut et droite font 9.
>
> ![Les touches tenues : un bit par touche dans la case TOUCHES, 1 haut, 2 bas, 4 gauche, 8 droite, 16 espace ; droite tenue : 8 ; espace et gauche : 20 ; pour retrouver un bit, SUB du plus grand au plus petit et JLT : négatif, la touche n'y est pas, on remet le bit.](img/outil-touches.webp)
> <!-- ws:anim {src: img/outil-touches.webm, chapters: img/outil-touches.vtt} -->

> 🧰 **Lire un bit** : `LD r2 r1` avec `TOUCHES` dans `r1`, puis `SUB r2 #8` ; `JLT` saute si le résultat est négatif, donc si la touche droite n'est pas tenue… à condition d'avoir retiré les bits plus grands avant. Le plus simple : tester les touches de la plus grande à la plus petite, en retirant le bit à chaque fois qu'il est présent.

> 🧰 **La boucle d'un jeu** : effacer le sprite (`SYS sprite` avec la couleur 0), lire `TOUCHES`, changer la position, dessiner le sprite (`SYS sprite` avec sa couleur), `SYS vsync`, recommencer.
>
> ![La boucle d'un jeu : effacer la tuile, lire TOUCHES, calculer la position, dessiner la tuile, SYS vsync, recommencer ; un tour de boucle est une image, 30 par seconde ; sans l'étape effacer, l'ancienne tuile reste et fait une traînée.](img/outil-bouclejeu.webp)
> <!-- ws:anim {src: img/outil-bouclejeu.webm, chapters: img/outil-bouclejeu.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un sprite blanc, une flèche de huit lignes, qui se déplace d'une tuile par image dans la direction des flèches tenues.

**C'est réussi si :** le sprite suit les flèches sans laisser de trace derrière lui, et le programme tourne tant que tu ne cliques pas sur Pause.

## Jeu

### L'oiseau
<!-- ws: {type: exercise, id: libre-oiseau, points: 400, requires: [libre-curseur]} -->

Demande d'avoir fait Le curseur. Un oiseau qui tombe, un mur qui avance, la barre espace pour sauter.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **L'état du jeu** tient dans des cases : la ligne de l'oiseau, la colonne du mur, la ligne du trou, le score. `NUM 12 31 10 0` les pose après le code, une étiquette devant donne leur adresse ; `LD` les lit, `ST` les change.

> 🧰 **L'oiseau est un sprite** de huit lignes, jaune, dessiné et effacé avec `SYS sprite` ; sa case de coin est `TUILES` + 32 × ligne + 4.

> 🧰 **La gravité** : toutes les quatre images, la ligne de l'oiseau augmente de 1. **Le saut** : quand le bit 16 de `TOUCHES` est présent, la ligne diminue de 3.

> 🧰 **Le mur** : une colonne de tuiles vertes, sauf trois tuiles de trou. À chaque image, effacer la colonne, retirer 1 à la colonne du mur, redessiner ; quand la colonne passe 0, le mur repart de 31 et le score prend 1.

> 🧰 **Toucher le mur** : quand la colonne du mur est entre la colonne 4 et la colonne 11 (les huit tuiles de l'oiseau) et que la ligne de l'oiseau n'est pas dans le trou, le jeu s'arrête : `STP`. Le programme compare les positions : l'arène ne le fait pas pour lui.

> 🧰 **Le score** s'écrit sur l'écran texte : `SYS putn`, après avoir remis le curseur au début avec un saut de ligne ou en écrivant directement dans les cases de `TEXTE`.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** l'oiseau (un sprite jaune de huit lignes, colonne 4) tombe d'une ligne toutes les quatre images, espace le fait monter de trois lignes, un mur vert avec un trou de dix tuiles avance d'une colonne par image depuis la droite ; toucher le mur arrête le jeu ; le nombre de murs passés s'affiche.

**C'est réussi si :** l'oiseau tombe et saute à la barre espace, un mur passe, le score monte d'un, et toucher un mur affiche « arrêté (STP) ».

# Fin de la partie 3

Tu as écrit des programmes qui parlent, qui écoutent et qui dessinent, dans la même mémoire qu'en partie 1. Montre ton jeu à l'encadrant.
