# Atelier ASM — « Territoire » (nom provisoire)

Plan de l'atelier : titres et points, pas encore de texte d'étape. Décisions du 8 décembre 2026
(page à cocher « ASM Choix de départ »).

## Cadre

- Public : lycéens en camp de découverte, qui n'ont jamais codé. Seuls devant un navigateur, des
  encadrants dans la salle.
- Durée : une journée. Partie 1 le matin, partie 2 (menu) l'après-midi.
- Plateforme : `ctfd-workshop-platform` (codes mot + 4 chiffres, `ws:anim`, porte par code de cohorte).
- Instance : test sur ealab, puis une instance `*.epiboost.fr`.
- Runtime : un **nouveau runtime**, écrit pour l'arène (dépôt `asm-arena_runtime`). miniasm sert de
  référence pour la syntaxe (`r0`, `#5`, `@3`) et les instructions de base, pas de code repris.
- Validation : battre le bot 1, puis le 2, puis le 3. Chaque victoire affiche un code.
- Pas de match par équipes au vidéoprojecteur dans le sujet (activité non scalable). Un tournoi
  reste possible à l'initiative de l'encadrant, hors sujet.
- Libellés : le code garde le nom d'informatique, l'arène affiche ce qui se passe :
  `fork` → clone, `memset` → remplissage, `random` → aléatoire.
- Chaque mécanique gardée est une vraie notion d'informatique.

## L'arène (ce que l'élève voit)

- Une mémoire de 64 cases pour les bases (16 × 4), 128 pour les matchs (16 × 8), 256 en partie 2. Une case contient un mot : un nombre, un opcode ou un opérande ; une instruction occupe une case par mot.
- Deux programmes dans la même mémoire : celui de l'élève (sa couleur) et un bot (l'autre couleur).
- Une case prend la couleur du programme qui y a écrit en dernier. Le score = le nombre de cases
  de sa couleur à la fin du match.
- Les deux programmes avancent à tour de rôle, une instruction par cycle. Le match dure un nombre
  de cycles fixé.
- Un programme qui exécute une case qui n'est pas une instruction plante. Il redémarre à sa
  position de départ après un délai, avec son code d'origine.
- Les adresses se comptent depuis le départ du programme, marqué d'un point sur la grille
  (`@3` = la troisième case après la première instruction). Un saut se compte depuis l'instruction
  en cours, ou vise une étiquette (`boucle:`). La mémoire est circulaire.
- Registres `r0` à `r3`, `pc` (la case en cours) et `sr` (l'état : Z, N). Au départ, `r0` = la couleur, `r1` = la taille du programme, `r2` = l'adresse de départ.

## Intro

- Ce que l'élève va faire : écrire un programme qui peint la mémoire, puis battre trois bots.
- Image : un match fini, la grille aux deux couleurs, le score.
- Les deux parties, comment ça marche (navigateur, sauvegarde, codes de validation, encadrant).

## Partie 1 — Le programme qui peint (linéaire)

### Découvrir l'arène
<!-- étape de modelage -->
- L'écran : la grille, le code, les registres, les boutons Lancer, Pas à pas, Réinitialiser.
- Un programme donné à recopier, exécuté pas à pas : la case en cours, les registres qui changent.
- Quiz : ce que fait une instruction, où est le programme dans la grille.

### Peindre une case
<!-- étape de modelage : SET @N r0 -->
- `SET @4 r0` puis `STP` : le code occupe les cases 0 à 3, la case 4 prend ta couleur.
- Notion : écrire à une adresse. `r0` = ta couleur (numéro de processus).
- Réussi si : une case de ta couleur apparaît à côté de ton code.

### Peindre plusieurs cases
- Plusieurs `SET @N r0` à la suite. Dix cases = dix lignes.
- Réussi si : au moins cinq cases de ta couleur.

### La boucle qui peint
<!-- étape de modelage : INC, JMP, ST avec un registre comme adresse -->
- Un registre `r1` qui contient l'adresse, `ST r0 r1` qui peint à cette adresse, `INC r1`,
  `JMP` à l'étiquette du début.
- Notion : un pointeur avancé par une boucle.
- Réussi si : une ligne de ta couleur avance dans la grille toute seule.

### Le programme qui s'écrase lui-même
- La boucle fait le tour de la mémoire et revient sur ton code : le programme plante, puis redémarre.
- Notion : code et données dans la même mémoire ; plantage et redémarrage.
- Compter les cases (`DEC`, `JNZ`) et s'arrêter (`STP`) avant son propre code.
- Réussi si : la ligne s'arrête juste avant ton code, le programme ne plante pas.

### Premier match : le bot 1
- Le bot 1 peint une case et s'arrête. Lancer un match, lire le score.
- Notion : l'ordonnanceur, une instruction par cycle pour chaque programme.
- Validation : le code de victoire affiché par l'arène.

### Battre le bot 2
- Le bot 2 peint une ligne, lentement. Peindre plus vite ou plus loin que lui.
- Validation : code de victoire.

### Battre le bot 3
- Le bot 3 écrase ton code avant de peindre. Écraser le sien en premier.
- Notion : corruption mémoire ; le bot plante et redémarre, et pendant ce temps il ne peint rien.
- Validation : code de victoire.

### Compter son territoire
- Une boucle qui lit chaque case (`LD`) et compte celles de ta couleur dans `r2`.
- Notion : boucle de comptage sur la mémoire.
- Réussi si : `r2` affiche le même nombre que le score de l'arène.

### Fin de la partie 1
- Note de fin, lien vers la partie 2.

## Partie 2 — Ton programme, à toi (menu libre)

Chaque entrée : outils, objectif, image attendue, code de validation. L'ordre est libre, certaines
entrées demandent d'en avoir fait une autre avant.

### Stratégies
- **Parcours par pas** (`ADD r1 #2`) : peindre une case sur deux, sur trois ; comparer les scores
  contre le même bot.
- **Parcours au hasard** (demande Aléatoire) : un pointeur qui saute n'importe où.
- **Remplissage** (`memset`, affiché « remplissage ») : une instruction qui peint une bande de N
  cases qui se suivent. Notion : `memset`, DMA, la mémoire est une ligne.
- **Tour sur rail** : un programme qui suit un chemin fixé par des sauts. Notion : compteur ordinal.

### Syscalls
- **Aléatoire** (`SYS` + `random`, affiché « aléatoire ») : un syscall coûte des cycles et bloque
  le programme ; le bot continue pendant ce temps.
- **Clone** (`SYS` + `fork`, affiché « clone ») : un coéquipier pour le reste du match, le blocage
  le plus long. Notion : `fork`, condition de course sur une même case.
- **Signaux aux coéquipiers** (demande Clone) : une case convenue où le clone lit un ordre.
  Notion : passage de messages par la mémoire.

### Arènes
- **Murs** : des cases que personne ne peut écrire ; y écrire plante le programme. Notion :
  protection mémoire, segfault.
- **Zone à tenir** : une zone qu'un seul programme écrit à la fois. Notion : verrou, section critique.
- **Plusieurs cartes** : le même programme sur une autre grille (taille, position de départ, murs).
  Notion : cas de test.

### Fin de la partie 2
- Note de fin.

## Le runtime (fonctionnalités)

- Grille 16 × 8, une couleur par programme, point d'origine de chaque programme marqué.
- Éditeur de code avec numéros de ligne et la ligne en cours surlignée. Rien n'apparaît que l'élève
  n'ait tapé.
- Lancer, Pas à pas, Réinitialiser, vitesse. Compteur de cycles, score des deux couleurs.
- Registres et état de chaque programme (en cours, arrêté, planté, redémarre dans N cycles).
- Choix du bot (1, 2, 3) ; plus tard choix de la carte.
- **Rediffusion après un plantage** : les dernières instructions exécutées avant l'arrêt
  (fonctionnalité du runtime, pas une étape).
- Erreurs d'assemblage en français, une ligne, le numéro de ligne.
- Code de victoire : `arene{12 hex}` = HMAC-SHA256(secret, `asm-arena:<bot>`), affiché seulement
  avec le secret de la plateforme (même schéma que voxel-world).
- Sauvegarde du code dans `localStorage` (clés `aa.*`), annoncées à la plateforme.
- Pas d'emoji, un seul chemin pour chaque action.

## Hors de l'atelier

- Nager vite (cache), réservoir d'encre (quota), prolongation (timeout), arme unique (jeton),
  palourdes (tampon), vagues (file), classement (Elo), équipement (configuration), décalage (latence).
- Les syscalls non bloquants.
- Le match par équipes au vidéoprojecteur.

## À faire ensuite

- Nom de l'atelier et du runtime (provisoire : « Territoire », `asm-arena`).
- Les bots 1, 2, 3 réglés pour que 3/4 des élèves battent le 3.
- Les codes de validation (mot + 4 chiffres) et `checkpoint_codes.yaml.gpg`.
- Les animations (manim) : adresse relative, la boucle qui peint, le plantage, l'ordonnanceur.
- Dépôt du sujet, `subject.yaml`, lint, instance ealab.

## Partie 3 — Mode libre (menu libre, brouillon du 15/12)

- Un seul programme, une mémoire de 65 536 cases (4 096 cases de code au plus), un écran texte 40 × 25 (police ASCII intégrée) et un écran de tuiles 32 × 24 en couleurs 8 bits (RRRGGGBB), mappés en fin de mémoire ; le clavier dans deux cases (dernière touche tapée, touches tenues).
- Appels système : getc, getn, putc, putn, vsync (attendre la prochaine image), sprite (des octets, une ligne de tuiles chacun ; Kevin 15/12, d'après CHIP-8, sans XOR ni collision). Directives TXT, NUM et BIN.
- Défis dans n'importe quel ordre : Bonjour, La longueur d'une chaîne, L'écho, Le double, Compte à rebours, Un carré de couleur, Le dégradé, Le sprite, Le curseur, L'oiseau (jeu).
- La machine est à fixer sur la page à cocher « ASM Partie 3 mode libre » ; le runtime n'a encore ni écran ni clavier.
