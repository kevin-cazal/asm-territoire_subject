# Ton programme, à toi
<!-- ws: {type: chapter, topology: free} -->

Ton programme bat les trois bots. Dans cette partie, tu choisis ce que tu ajoutes, dans l'ordre que tu veux. Chaque entrée donne ses outils, un objectif, et ce que tu dois voir dans l'arène. Elle se valide par un code que donne l'encadrant. Certaines entrées demandent d'en avoir fait une autre avant : c'est écrit au début.

## Stratégies

### Parcours par pas
<!-- ws: {type: exercise, id: parcours-par-pas, points: 150} -->

Peindre une case sur deux, ou une sur trois, au lieu d'une ligne continue.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`ADD r x`** ajoute `x` à `r`. `x` est un registre ou une valeur : `ADD r1 #2` fait avancer `r1` de deux cases.
>
> ![Parcours par pas : r1 part de la première case libre ; ST r0 r1 peint la case r1, puis ADD r1 #2 fait sauter r1 d'une case ; une case sur deux ; avec ADD r1 #3, une case sur trois.](img/outil-pas.webp)
> <!-- ws:anim {src: img/outil-pas.webm, chapters: img/outil-pas.vtt} -->

> 🧰 **`SUB r x`** retire `x` à `r`, de la même façon.

> 🧰 **Comparer deux programmes** : lance chacun contre le même bot et note les deux scores à la fin du match.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un programme qui peint une case sur deux, un autre qui peint une case sur trois, chacun lancé contre le bot 2.

**C'est réussi si :** la grille montre des cases de ta couleur espacées d'une case (puis de deux), et tu as noté le score de chaque programme à la fin du match.

### Parcours au hasard
<!-- ws: {type: exercise, id: parcours-au-hasard, points: 150, requires: [aleatoire]} -->

Demande d'avoir fait Aléatoire. Un pointeur qui saute n'importe où dans la mémoire.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`SYS random`** met dans `r3` un nombre entre 0 et la taille de la mémoire moins 1. Le programme est bloqué pendant 4 cycles.

> 🧰 **`ST r0 r3`** peint la case dont l'adresse est dans `r3`, quelle que soit cette adresse.
>
> ![Parcours au hasard : SYS random bloque le programme quatre cycles puis met une adresse au hasard dans r3 ; ST r0 r3 peint cette case ; les cases de ta couleur sont dispersées ; chaque case coûte six cycles au lieu de trois.](img/outil-hasard.webp)
> <!-- ws:anim {src: img/outil-hasard.webm, chapters: img/outil-hasard.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un programme qui peint 40 cases tirées au hasard, puis s'arrête.

**C'est réussi si :** les cases de ta couleur sont dispersées dans toute la grille, et le programme affiche « arrêté (STP) » avant la fin du match.

### Remplissage
<!-- ws: {type: exercise, id: remplissage, points: 150} -->

Une instruction qui peint une bande de cases d'un coup.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`SYS memset`** écrit `r0` dans `r2` cases à partir de l'adresse `r1`, deux cases par cycle. L'arène affiche « remplissage ». 32 cases au plus par appel.
>
> ![Remplissage : r1 donne l'adresse de départ de la bande, r2 le nombre de cases ; SYS memset bloque le programme onze cycles pendant que la machine écrit deux cases par cycle ; la bande passe la fin de la ligne de la grille : la mémoire est une ligne ; vingt cases en onze cycles.](img/outil-memset.webp)
> <!-- ws:anim {src: img/outil-memset.webm, chapters: img/outil-memset.vtt} -->

> 🧰 **Pendant l'appel**, le programme est bloqué : il n'exécute rien. Les cases s'écrivent quand même : c'est la machine qui copie, pas ton programme.

> 🧰 **Une bande qui change de ligne** : 20 cases depuis la case 20 vont de la case 20 à la case 39 ; sur la grille elle passe à la ligne suivante, parce que la mémoire est une ligne même dessinée en grille.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** peindre au moins 60 cases avec trois appels à `memset`, puis t'arrêter.

**C'est réussi si :** trois bandes de ta couleur apparaissent par morceaux de deux cases pendant que ton programme affiche « bloqué : remplissage », et le score est d'au moins 60 à la fin.

### Tour sur rail
<!-- ws: {type: exercise, id: tour-sur-rail, points: 150} -->

Un programme qui suit un chemin fixé par des sauts, au lieu de dérouler ses lignes l'une après l'autre.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`pc`** est le compteur ordinal : la case de l'instruction en cours, comptée depuis ton départ. `SET r3 pc` la lit. `SET pc r3` y saute.

> 🧰 **`JMP etiquette`** saute à l'étiquette. Le cadre blanc de la grille montre où est le programme : un saut le fait bondir.
>
> ![Tour sur rail : trois morceaux écrits dans l'ordre un, deux, trois ; JMP trois fait bondir le compteur ordinal à la case 13 sans passer par deux ; JMP deux le ramène à la case 7 ; l'ordre d'exécution est un, trois, deux.](img/outil-rail.webp)
> <!-- ws:anim {src: img/outil-rail.webm, chapters: img/outil-rail.vtt} -->

> 🧰 Une étiquette ne prend pas de case. Chaque mot d'une instruction en prend une : `JMP suite` en prend deux.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un programme en trois morceaux séparés dans ton code, exécutés dans l'ordre 1, 3, 2 grâce à des sauts, chaque morceau peignant trois cases.

**C'est réussi si :** en pas à pas, le cadre blanc saute du morceau 1 au morceau 3 puis revient au morceau 2, et neuf cases prennent ta couleur.

## Syscalls

### Aléatoire
<!-- ws: {type: exercise, id: aleatoire, points: 150} -->
<!-- étape de modelage : les deux lignes de l'appel sont données, c'est le premier SYS -->

Un appel système : ton programme demande quelque chose à la machine, et reste bloqué jusqu'à la réponse.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`SYS nom`** appelle la machine. Elle fait le travail, ton programme est bloqué pendant ce temps : il n'exécute rien et ne peint rien. L'autre programme continue. Le cadre blanc porte un anneau qui se vide : le temps qui reste.

> 🧰 **`SYS random`** met un nombre au hasard dans `r3`, entre 0 et la taille de la mémoire moins 1. Blocage : 4 cycles. L'arène affiche « aléatoire ».
>
> ```
> SYS random
> SET r1 r3
> ```
>
> Après ces deux lignes, `r1` contient une adresse au hasard.
>
> ![Un appel système bloque le programme : SYS random demande un nombre à la machine ; pendant quatre cycles le programme n'exécute rien et le bot continue de peindre ; à la fin du blocage r3 reçoit le nombre ; SET r1 r3 puis ST r0 r1 peignent la case tirée au hasard.](img/outil-sys.webp)
> <!-- ws:anim {src: img/outil-sys.webm, chapters: img/outil-sys.vtt} -->
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un programme qui tire une adresse au hasard, peint cette case, et s'arrête.

**C'est réussi si :** en pas à pas, ton programme affiche « bloqué : aléatoire, 4 cycles » puis `r3` prend une valeur, et une case de ta couleur apparaît quelque part dans la grille. Lance plusieurs fois : la case change.

### Clone
<!-- ws: {type: exercise, id: clone, points: 200} -->

Un deuxième programme qui exécute ton code en même temps que toi.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`SYS fork`** crée un clone : un programme de ta couleur qui exécute le même code, à partir de l'instruction qui suit. Blocage : 20 cycles, le plus long des appels. L'arène affiche « clone » et un cadre pointillé pour le clone.

> 🧰 Après l'appel, `r3` vaut 1 dans l'original et 0 dans le clone. C'est le seul moyen de savoir lequel des deux tu es : `CMP r3 #0` puis `JZ etiquette`.
>
> ![Un clone : SYS fork bloque vingt cycles, puis un deuxième cadre apparaît sur l'instruction qui suit ; r3 vaut 1 dans l'original et 0 dans le clone ; CMP r3 #0 puis JZ clone séparent les deux chemins ; chacun peint de son côté et chacun atteint STP.](img/outil-clone.webp)
> <!-- ws:anim {src: img/outil-clone.webm, chapters: img/outil-clone.vtt} -->

> 🧰 Quatre programmes au plus par couleur. Un clone qui plante ne redémarre pas. Un clone encore en cours à la fin du match rend toute ta couleur fautive : chacun doit atteindre `STP`.

> 🧰 **Deux programmes, une même case** : le dernier à écrire gagne la case. Donne à chacun sa zone.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un clone qui peint à partir de la case 40 pendant que l'original peint à partir de la première case libre, et les deux s'arrêtent.

**C'est réussi si :** deux cadres de ta couleur avancent en même temps dans la grille, deux cartes « toi » et « toi (clone) » affichent « arrêté (STP) », et ton score dépasse celui du bot 2.

### Signaux aux coéquipiers
<!-- ws: {type: exercise, id: signaux, points: 200, requires: [clone]} -->

Demande d'avoir fait Clone. Deux programmes qui se parlent par une case de la mémoire.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 Une case convenue entre l'original et le clone est une boîte aux lettres : l'un écrit un nombre dedans avec `SET @N r…`, l'autre la lit avec `LD r… r…` et compare avec `CMP`.

> 🧰 **Recevoir un message** : lire la case en boucle avec `LD`, `CMP`, et `JZ` vers la lecture tant que la case vaut 0.
>
> ![Des signaux par la mémoire : la case 30 est la boîte aux lettres ; le clone la lit en boucle avec LD, CMP, JZ et lit 0 ; l'original écrit 1 dedans avec SET @30 #1 ; le clone lit 1, JZ ne saute plus, il peint à son tour.](img/outil-messages.webp)
> <!-- ws:anim {src: img/outil-messages.webm, chapters: img/outil-messages.vtt} -->

> 🧰 **La case convenue** peut être écrasée par le bot. Choisis-la loin de sa zone.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** le clone lit la case convenue en boucle sans peindre ; l'original peint dix cases puis écrit 1 dans la case convenue ; le clone lit le 1 et peint alors dix cases à son tour.

**C'est réussi si :** en pas à pas, le clone tourne sans peindre jusqu'à ce que la case convenue passe à 1, puis ses dix cases apparaissent, et les deux programmes affichent « arrêté (STP) ».

## Arènes

### Murs
<!-- ws: {type: exercise, id: murs, points: 150} -->

Des cases où personne ne peut écrire. Y écrire plante le programme.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 La carte **les couloirs** a deux murs de six cases en travers de la mémoire, dessinés hachurés. Un programme qui écrit dans un mur plante : l'arène affiche « la case N est un mur ».

> 🧰 Pour passer un mur sans planter, ton pointeur doit sauter par-dessus : `ADD r1 #7` avance de sept cases. Pour savoir où sont les murs, lis la grille avant de lancer.
>
> ![Les murs : la boucle peint les cases 7 à 17, puis ST r0 r1 écrit dans la case 18, un mur : planté ; quand r1 arrive à 18, ADD r1 #7 l'amène à 25, de l'autre côté du mur ; la ligne s'interrompt au mur et reprend après.](img/outil-murs.webp)
> <!-- ws:anim {src: img/outil-murs.webm, chapters: img/outil-murs.vtt} -->

> 🧰 `CMP r1 #N` puis `JZ` : quand le pointeur arrive à la case d'un mur, on saute à l'instruction qui l'enjambe.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** sur la carte les couloirs, une ligne de ta couleur qui traverse toute la mémoire sans planter.

**C'est réussi si :** ta ligne s'interrompt aux murs et reprend juste après, « plantages » reste à 0 sur ta carte, et ton programme affiche « arrêté (STP) ».

### Zone à tenir
<!-- ws: {type: exercise, id: zone-a-tenir, points: 200} -->

Une zone qu'un seul programme écrit à la fois.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 La carte **la forteresse** a une zone encadrée en pointillés. Sa première case est le **verrou**. Tant qu'une couleur a écrit un nombre non nul dans le verrou, elle seule écrit dans la zone : les écritures des autres sont refusées, sans planter.

> 🧰 Prendre le verrou : écrire ta couleur dans sa case, avec `SET @N r0` si tu connais son adresse depuis ton départ, ou `ST r0 r1` avec l'adresse dans `r1`.

> 🧰 **Lâcher le verrou** : y écrire 0. L'autre peut alors le prendre.
>
> ![La zone à tenir : la case 40, première case de la zone encadrée, est le verrou ; SET @40 r0 y écrit ta couleur ; le bot écrit dans la case 42 : refusé, sans planter ; tant que le verrou vaut ta couleur, la zone est à toi ; y écrire 0 la rend libre.](img/outil-verrou.webp)
> <!-- ws:anim {src: img/outil-verrou.webm, chapters: img/outil-verrou.vtt} -->

> 🧰 Lire le verrou avant d'écrire : `LD r2 r1` puis `CMP r2 #0` ; `JNZ` tant qu'il n'est pas libre.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** sur la carte la forteresse, prendre le verrou avant le bot 2, remplir la zone de ta couleur, puis t'arrêter.

**C'est réussi si :** la case du verrou et toute la zone encadrée sont de ta couleur à la fin du match, et le bot n'y a rien écrit.

### Plusieurs cartes
<!-- ws: {type: exercise, id: plusieurs-cartes, points: 150} -->

Le même programme sur une autre grille.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 Trois cartes : **la plaine** (sans mur), **les couloirs** (deux murs), **la forteresse** (une zone à tenir). Trois tailles : 64, 128 ou 256 cases. Les menus **Mémoire** et **Carte** de l'arène les changent ; le tournoi les fixe ; les deux départs sont tirés au hasard, à au moins un quart de mémoire l'un de l'autre. Un programme occupe au plus un quart de la mémoire : 16, 32 ou 64 cases.

> 🧰 Un programme qui ne compte sur aucune adresse fixe marche sur toutes les tailles : `r1` (la taille de ton code), `r2` (ton départ) et `LD` suffisent pour s'orienter.

> 🧰 **Trouver le bot** : lis la mémoire avec `LD` depuis ta première case libre jusqu'à une case de sa couleur ; son code est juste avant sa première case peinte. Pour trouver la taille de la mémoire : elle n'est dans aucun registre ; compte les cases de la grille, ou teste avec `CMP`.

> 🧰 **Écraser le code d'un programme en cours** le fait planter puis redémarrer : il repeint ses cases par-dessus les tiennes. Un programme arrêté (STP) ne redémarre pas. Une boucle qui compte à vide (`DEC`, `JNZ`) fait attendre : cent tours, c'est deux cents cycles.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un seul programme, sans le changer, qui gagne contre le bot 2 sur la plaine en 128 cases et en 256 cases.

**C'est réussi si :** les deux matchs affichent « a gagné » pour toi, avec le même programme, en changeant seulement le menu Mémoire.

# Fin de la partie 2

Ton programme est prêt pour le tournoi : colle-le dans la page du tournoi avec le code que donne l'encadrant.
