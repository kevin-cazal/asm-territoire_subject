# Atelier ASM alternatif — « Monter le PC » (brouillon du 17/12)

Une piste parallèle à « Territoire » ; Kevin choisira plus tard laquelle il anime. Même machine
que Territoire (mémoire de mots, mêmes instructions, mêmes appels système : rien à réécrire),
un autre fil : on construit l'ordinateur, on lui écrit un système, on fait tourner des programmes.

## Cadre
- Public : lycéens, une journée, en autonomie dans le navigateur, Mantas dans la salle.
- Runtime : une scène 3D simple (three.js) : la carte mère, les composants à poser, l'écran du mode
  libre (texte 40 × 25) affiché sur le moniteur 3D ; l'éditeur et la mémoire du runtime Territoire
  à côté (dockview). Prototype : ~/Work/pc-builder_proto (quatre étapes, une capture sur la page).
- Validation : codes de l'encadrant ; en partie 1, l'arène peut donner un code quand la machine
  démarre (comme un bot battu).

## Partie 1 — Monter la machine (linéaire, sans code, 30 à 45 min)
### Le processeur
- Poser le processeur dans son support. Notion : il exécute une instruction par cycle, il ne
  « sait » rien d'autre.
### La mémoire
- Insérer les barrettes. Notion : 8192 cases, vides à l'allumage ; tout ce qui s'exécute doit y être.
### Le lecteur de disquette
- Brancher le lecteur. Notion : une disquette est une suite de mots ; la machine sait la recopier
  en mémoire à une adresse.
### Allumer
- Le BIOS teste le matériel et attend : « Pas de système ». Notion : sans programme en mémoire,
  l'ordinateur ne fait rien. Le code de validation s'affiche à l'écran.

## Partie 2 — Un système (linéaire, le cœur de la journée)
Le système est un moniteur façon Wozmon : il lit une ligne au clavier, examine la mémoire,
dépose des mots, lance une adresse. L'élève l'écrit morceau par morceau ; chaque morceau marche
seul et s'essaie à l'écran.
### Les bases (à reprendre de Territoire)
- Écrire à une adresse, les registres, une boucle, compter et s'arrêter : les premières étapes de
  Territoire, avec l'écran texte à la place des cases peintes (afficher un caractère, une ligne).
### Lire une ligne
- `SYS getc` jusqu'à Entrée, les caractères rangés dans un tampon ; l'écho à l'écran.
### Lire un nombre écrit en hexadécimal
- Des chiffres et des lettres vers un nombre : multiplier par 16, ajouter.
### Examiner
- `200` affiche la case 200 ; `200.20F` affiche une plage. `LD`, `putn` en hexadécimal.
### Déposer
- `200: 1 2 3` écrit dans la mémoire. `ST`.
### Lancer
- `200R` saute à l'adresse : `SET pc`. Le premier programme lancé depuis le moniteur.
### Le système sur disquette
- Le moniteur est sauvé sur la disquette « OS » ; au démarrage, le BIOS la charge en mémoire et
  saute dedans. Notion : amorçage.

## Partie 3 — Des programmes et un tuyau (menu libre)
Scénario : on démarre sur la disquette OS, on la retire, on insère la disquette X, on la copie en
mémoire, puis la disquette Y ; X produit des données, Y les consomme, un tuyau en mémoire relie
les deux.
### Charger une disquette
- La commande `L` du moniteur : la disquette est mappée en mémoire (DISQUE + état du lecteur),
  copie mot à mot vers l'adresse donnée. Notion : un chargeur.
### Le programme X
- Fourni sur disquette : il écrit des nombres (ou un texte) dans un tampon à une adresse convenue.
### Le programme Y
- Fourni : il lit le tampon et affiche (ou transforme) ce qu'il lit.
### Le tuyau
- L'élève écrit le tuyau : une file en mémoire (tête, queue, taille), X écrit, Y lit, chacun
  attend si la file est pleine ou vide. Notion : producteur, consommateur, mémoire partagée (les
  clones de Territoire pour les faire tourner en même temps).
### Défis libres
- Un filtre entre X et Y (majuscules, compter les mots), un troisième programme, un tuyau plus grand.

## Ce qui manque à cette piste, à décider
- Où on apprend l'assembleur : la partie 1 n'a pas de code ; les bases de Territoire doivent entrer
  au début de la partie 2.
- Le « wow » : la 3D et le moniteur qui parle sont le spectacle ; pas de match, pas de tournoi.
- Le moniteur à écrire est long pour une après-midi : décider ce qui est donné et ce qui est écrit.
