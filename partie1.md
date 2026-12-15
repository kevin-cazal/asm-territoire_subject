# Le programme qui peint

Les étapes se font dans l'ordre : les bases, puis les trois bots.

# Les bases

## Découvrir l'arène
<!-- ws: {type: exercise, id: decouvrir-arene, points: 100} -->
<!-- étape de modelage : le programme est donné -->

- L'écran : la grille de 64 cases (les matchs contre les bots en auront 128), le code, les registres, les boutons Lancer, Pas à pas, Réinitialiser.
- Au départ : `r0` = ta couleur, `r1` = la taille de ton programme en cases (la première case libre), `r2` = ton adresse de départ, `r3` = 0. `pc` = la case en cours, `sr` = l'état du dernier calcul (Z : zéro, N : négatif).
- Un programme occupe au plus un quart de la mémoire : 16 cases sur 64, 32 sur 128, 64 sur 256. L'arène refuse un programme plus long.
- Un programme donné à recopier, exécuté pas à pas : la case en cours, les registres qui changent.
- Quiz : ce que fait une instruction, où est le programme dans la grille.

![La mémoire : 64 cases numérotées de 0 à 63, une seule suite pliée en 4 lignes ; après la case 63 vient la case 0 ; une case contient un nombre ou un mot d'une instruction ; le programme est posé dans les cases 0 à 3.](img/outil-memoire.webp)
<!-- ws:anim {src: img/outil-memoire.webm, chapters: img/outil-memoire.vtt} -->

## Peindre une case
<!-- ws: {type: exercise, id: peindre-une-case, points: 100} -->
<!-- étape de modelage : SET @2 r0 est donné -->

- `SET @4 r0` puis `STP` : une instruction occupe une case par mot, le code occupe les cases 0 à 3, la case 4 prend ta couleur.
- Notion : écrire à une adresse. `r0` = ta couleur (numéro de processus).
- Réussi si : une case de ta couleur apparaît à côté de ton code.

![Écrire à une adresse : le code occupe les cases 0 à 3, une par mot ; @4 se compte depuis le point du départ ; r0 contient 1, ta couleur, et SET le copie dans la case 4 ; @3 serait ton STP, remplacé par 1, et le programme plante.](img/outil-adresse.webp)
<!-- ws:anim {src: img/outil-adresse.webm, chapters: img/outil-adresse.vtt} -->

## Peindre plusieurs cases
<!-- ws: {type: exercise, id: peindre-plusieurs-cases, points: 100} -->

- Plusieurs `SET @N r0` à la suite. Chaque ligne occupe trois cases : les adresses à peindre commencent après le code.
- Réussi si : au moins cinq cases de ta couleur.

## La boucle qui peint
<!-- ws: {type: exercise, id: boucle-qui-peint, points: 150} -->
<!-- étape de modelage : la boucle est donnée -->

- `r1` contient déjà la première case libre (la taille de ton code en cases) : `ST r0 r1` peint à cette adresse, `INC r1`, `JMP` à l'étiquette du début.
- Notion : un pointeur avancé par une boucle.
- Réussi si : une ligne de ta couleur avance dans la grille toute seule.

![La boucle qui peint : r0 contient ta couleur ; r1 vaut la taille de ton programme, la première case libre, c'est l'adresse de la prochaine case ; ST r0 r1 peint la case r1 ; INC r1 fait avancer l'adresse ; JMP boucle recommence ; à chaque tour une case de plus, la ligne avance.](img/outil-boucle.webp)
<!-- ws:anim {src: img/outil-boucle.webm, chapters: img/outil-boucle.vtt} -->

## Le programme qui s'écrase lui-même
<!-- ws: {type: exercise, id: programme-qui-s-ecrase, points: 150} -->

- La boucle fait le tour de la mémoire et revient sur ton code : le programme plante, puis redémarre.
- Notion : code et données dans la même mémoire ; plantage et redémarrage.
- Compter les cases (`DEC`, `JNZ`) et s'arrêter (`STP`) avant son propre code.
- Un programme encore en cours à la fin du match n'a pas atteint son `STP` : il est fautif, ses cases ne comptent pas.
- Réussi si : la ligne s'arrête juste avant ton code, le programme ne plante pas.

![Le tour de la mémoire : la boucle peint jusqu'à la case 63 ; r1 vaut 64, c'est la case 0, ton code ; ST écrit 1 sur le mot ST ; la case 0 contient 1, pas une instruction : planté ; 20 cycles plus tard le code est reposé au départ, r1 vaut 7.](img/outil-plantage.webp)
<!-- ws:anim {src: img/outil-plantage.webm, chapters: img/outil-plantage.vtt} -->

![Compter, puis s'arrêter : r2 compte les tours qui restent ; DEC r2 retire 1 et pose sr ; JNZ encore repart tant que sr n'a pas Z ; quand r2 vaut 0, sr a Z, JNZ ne saute pas ; STP arrête le programme.](img/outil-compter.webp)
<!-- ws:anim {src: img/outil-compter.webm, chapters: img/outil-compter.vtt} -->

# Les bots

## Premier match : le bot 1
<!-- ws: {type: exercise, id: bot-1, points: 100, validation: token, token_id: 1} -->

- Le bot 1 peint une case et s'arrête. Lancer un match, lire le score.
- Notion : l'ordonnanceur, une instruction par cycle pour chaque programme.
- Validation : le code de victoire affiché par l'arène.

![Le match : deux programmes dans la même mémoire, l'un part de la case 0, l'autre de la case 64 ; un cycle, une instruction chacun, à tour de rôle ; 2000 cycles, chacun peint de son côté ; à la fin on compte les cases.](img/outil-match.webp)
<!-- ws:anim {src: img/outil-match.webm, chapters: img/outil-match.vtt} -->

## Battre le bot 2
<!-- ws: {type: exercise, id: bot-2, points: 150, validation: token, token_id: 2} -->

- Le bot 2 peint une ligne, lentement. Peindre plus vite ou plus loin que lui.
- Validation : code de victoire.

## Battre le bot 3
<!-- ws: {type: exercise, id: bot-3, points: 200, validation: token, token_id: 3} -->

- À partir de ce match, les départs sont tirés au hasard : ton programme et le bot ne partent plus des cases 0 et 64, mais de deux cases à au moins un quart de mémoire l'une de l'autre. `r2` contient ton départ.
- Le bot 3 lit la mémoire jusqu'à une case peinte par toi, écrase la fin de ton code et peint 80 cases par-dessus ta ligne : ton programme plante, redémarre, et le bot a pris de l'avance. Le trouver en premier : lire la mémoire avec `LD` jusqu'à une case de sa couleur ; son code est juste avant sa première case peinte (une case de code ne vaut jamais 0 : un opcode se lit par son numéro, SET = −1, INC = −2…).
- Notion : corruption mémoire ; un programme planté redémarre, et pendant ce temps il ne peint rien.
- Validation : code de victoire.

![Écraser le code du bot (dans cet exemple, le bot est parti de la case 64) : le bot peint en boucle depuis sa première case libre ; ton programme écrit 1 sur son ST ; quand le bot revient sur la case 65 il plante ; pendant 20 cycles il ne peint rien et tes cases restent ; il redémarre avec son code.](img/outil-corruption.webp)
<!-- ws:anim {src: img/outil-corruption.webm, chapters: img/outil-corruption.vtt} -->

## Compter son territoire
<!-- ws: {type: exercise, id: compter-territoire, points: 150} -->

- Une boucle qui lit chaque case (`LD`), la compare à ta couleur (`CMP`) et compte celles de ta couleur dans `r3`.
- Notion : boucle de comptage sur la mémoire.
- Réussi si : `r2` affiche le même nombre que le score de l'arène.

![Lire une case : LD r2 r1 lit la case d'adresse r1 dans r2 ; CMP r2 r0 pose sr : Z quand la case est à toi, N quand elle est vide ; une case du bot ne donne ni Z ni N.](img/outil-ld.webp)
<!-- ws:anim {src: img/outil-ld.webm, chapters: img/outil-ld.vtt} -->

# Fin de la partie 1

- Note de fin, lien vers la partie 2.
