# Le système
<!-- ws: {type: chapter, topology: linear} -->

La disquette OS contient le moniteur : un système minuscule qui lit ce que tu tapes, montre la mémoire, y dépose des mots et lance un programme à une adresse. Il est donné : tu t'en sers, et tu écris tes premiers programmes avec lui. Les étapes se font dans l'ordre. Chaque objectif atteint rapporte des crédits (le compteur en haut de la page) : la dernière étape les dépense dans la boutique.

<!-- Les options B et C de la carte « où on apprend l'assembleur » (un chapitre « premiers programmes », apprendre en écrivant le moniteur) peuvent venir en bonus à la fin de cette partie : Kevin, 17/12. -->

## Démarrer sur la disquette OS
<!-- ws: {type: exercise, id: pc-os, points: 50} -->

Insérer la disquette OS, redémarrer : le BIOS la trouve et lance le moniteur.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Amorcer** : le BIOS regarde la disquette ; si c'est un système, il le charge et lui donne la main. « systeme charge. » puis « MONITEUR 1.0 · ? pour l'aide » et l'invite `\`.

> 🧰 **Insérer la disquette** : « Établi », clique la disquette OS (elle entre dans la fente du boîtier), puis le petit bouton gris de la façade, ou « Redémarrer » depuis l'écran. La caméra revient sur l'écran.

> 🧰 **Parler au moniteur** : l'écran en grand a le clavier. Tape une ligne, Entrée. `?` affiche l'aide. `C` efface l'écran.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** le moniteur qui répond à `?`.

**C'est réussi si :** l'écran montre l'invite `\`, et `?` puis Entrée affiche les commandes du moniteur.

## Lire la mémoire
<!-- ws: {type: exercise, id: pc-lire, points: 50} -->
<!-- étape de modelage : les commandes sont données -->

Le moniteur montre n'importe quelle case.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Une case** : `3000` puis Entrée affiche `3000: 0`. **Une plage** : `0.40` affiche les cases 0 à 40 : c'est l'écran texte lui-même, tu y vois les codes des lettres que tu viens de taper.

> 🧰 **Les adresses** sont en décimal, de 0 à 4095 avec la barrette de départ. L'écran texte occupe 0 à 999, le clavier 1792 et 1793 ; à partir de 2048 la mémoire est libre.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** lire une case vide, puis une plage de l'écran texte.

**C'est réussi si :** `3000` répond `3000: 0`, et `0.11` répond des nombres qui sont les codes des lettres de la première ligne de l'écran (84 pour T, 69 pour E…).

## Écrire dans la mémoire
<!-- ws: {type: exercise, id: pc-ecrire, points: 100} -->
<!-- étape de modelage : la première ligne déposée est donnée -->

Déposer des mots à une adresse : des nombres, ou des instructions.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Déposer des nombres** : `3000: 5 7 9` écrit 5, 7 et 9 dans les cases 3000, 3001, 3002. Vérifie avec `3000.3002`.

> 🧰 **Déposer des instructions** : `3000: SET r0 #65 ; SYS putc ; STP` : le moniteur assemble chaque instruction et pose ses mots à la suite (une case par mot). `3000.3006` les montre.

> 🧰 **Écrire sur l'écran par la mémoire** : `0: 72 73` met H et I dans les deux premières cases de l'écran texte : les lettres apparaissent en haut à gauche. L'écran est une partie de la mémoire.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** déposer trois nombres en 3000 et les relire ; écrire ton prénom directement dans les cases de l'écran, avec les codes des lettres.

**C'est réussi si :** `3000.3002` montre tes trois nombres, et ton prénom est lisible sur la première ligne de l'écran, écrit par `0: …`.

## Lancer un programme
<!-- ws: {type: exercise, id: pc-lancer, points: 100} -->

Ce que tu as déposé est un programme : le moniteur peut le lancer.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`3000R`** lance ce qui est en 3000 : le processeur part de cette case et exécute jusqu'à `STP`. Le moniteur reprend la main et écrit « [fini en N cycles] ». Une case qui n'est pas une instruction fait planter : « [planté : …] ».

> 🧰 **Un programme qui écrit** : `SET r0 #65` met le code de A dans `r0`, `SYS putc` l'écrit au curseur, `SET r0 #10` puis `SYS putc` va à la ligne.

> 🧰 **Un programme qui lit** : `SYS getc` attend une touche et met son code dans `r3` ; `SYS getn` attend un nombre. Pendant l'attente, le moniteur n'a plus la main : ce que tu tapes va au programme.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un programme déposé au moniteur qui lit un nombre, affiche son double, et s'arrête.

**C'est réussi si :** après `3000R`, tu tapes 21 puis Entrée, l'écran montre 42, puis « [fini en N cycles] » et l'invite.

## Une boucle au moniteur
<!-- ws: {type: exercise, id: pc-boucle, points: 150} -->

Un saut en arrière, écrit en nombre de cases.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Un saut sans étiquette** : au moniteur il n'y a pas d'étiquettes, le saut se compte en cases depuis l'opcode du saut : `JMP -5` revient cinq cases en arrière. Une instruction occupe une case par mot : `SET r0 #65` en prend trois, `SYS putc` deux, `JMP -5` deux.

> 🧰 **Compter les cases** : dépose, puis lis la plage pour voir où chaque mot est tombé avant de calculer le saut.

> 🧰 **Une boucle qui s'arrête** : `DEC r2` puis `JNZ -N` : tant que `r2` n'est pas 0, on recommence.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** un programme déposé au moniteur qui écrit dix fois la même lettre puis s'arrête.

**C'est réussi si :** `3000R` affiche dix lettres identiques sur une ligne, puis « [fini en N cycles] ».

## Charger une disquette
<!-- ws: {type: exercise, id: pc-charger, points: 100} -->

Un programme qui vient d'une disquette, pas du clavier.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`L 3000`** recopie la disquette insérée dans la mémoire à partir de 3000 : « 57 mots recopiés en 3000 ». `D` dit quelle disquette est dans le lecteur. Éjecte OS d'abord : un seul lecteur, une seule disquette.

> 🧰 **Lire avant de lancer** : `3000.3020` montre les premiers mots du programme chargé : des instructions, puis les lettres de son texte.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** charger la disquette « X · texte » en 3000 et la lancer.

**C'est réussi si :** `3000R` écrit « bonjour le monde, dit la disquette x » et finit.

## Deux programmes et un tuyau
<!-- ws: {type: exercise, id: pc-tuyau, points: 200} -->

X écrit, Y lit : le tuyau porte ce que X écrit jusqu'à Y.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **`P 3000 4000`** lance les deux programmes en même temps, reliés : ce que celui de 3000 écrit avec `putc` n'arrive pas à l'écran mais dans une file ; celui de 4000 le lit avec `getc`. Quand 3000 est arrêté et la file vide, `getc` donne −1 : c'est la fin.

> 🧰 **Y · majuscules** lit jusqu'à −1 et écrit chaque lettre en majuscule. **Y · compte** compte ce qu'il reçoit et écrit le nombre. **X · nombres** écrit 1 à 10.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** X · texte en 3000, Y · majuscules en 4000, le tuyau entre les deux ; puis X · nombres avec Y · compte.

**C'est réussi si :** `P 3000 4000` écrit « BONJOUR LE MONDE, DIT LA DISQUETTE X » ; avec les deux autres disquettes, il écrit « 21 car. » (dix nombres, dix espaces, un saut de ligne).

## La boutique
<!-- ws: {type: exercise, id: pc-boutique, points: 100} -->

Les crédits gagnés achètent de meilleures pièces. Première dépense : un lecteur qui lit des disquettes plus grandes, pour la partie 3.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **L'onglet « La boutique »** (à côté de « La mémoire ») : une ligne par pièce et par palier, avec ses specs, son énergie, sa chaleur, son prix. « Acheter » pose la pièce sur le plateau, machine allumée ou non. Le lecteur 256 mots coûte 200 crédits ; la partie 2 en rapporte 650.

> 🧰 **Monter la pièce achetée** : « Éteindre » (on ne touche pas aux pièces d'une machine allumée), « Retirer le boîtier », puis le même geste qu'en partie 1 : clique la pièce sur le plateau, puis clique l'ancienne pièce (elle est sur le support). L'ancienne pièce retourne au plateau ; « Revendre » dans la boutique en rend la moitié du prix (25 crédits pour une pièce de départ).

> 🧰 **L'énergie et la chaleur** : la ligne « Énergie » de la boutique compare ce que les pièces montées demandent à ce que le bloc fournit. Au-dessus, le BIOS refuse de démarrer. Un processeur plus rapide chauffe plus : au-dessus de 70 degrés il ralentit. Le refroidissement et le bloc s'achètent aussi.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** acheter le lecteur 256 mots et le monter à la place du lecteur de départ.

**C'est réussi si :** la boutique affiche « montée » sur la ligne « Lecteur 256 », et au redémarrage le BIOS affiche « lecteur ...... 256 mots ».

# Fin de la partie 2

Tu as monté la machine, démarré un système, écrit et lancé des programmes, fait parler deux programmes par un tuyau, et amélioré la machine avec tes crédits. La partie 3 (à écrire) te fait écrire ton propre Y : un filtre entre X et l'écran.
