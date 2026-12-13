# Ton programme, à toi
<!-- ws: {type: chapter, topology: free} -->

Chaque entrée : outils, objectif, image attendue, code de validation. L'ordre est libre, certaines entrées demandent d'en avoir fait une autre avant.

## Stratégies

### Parcours par pas
<!-- ws: {type: exercise, id: parcours-par-pas, points: 150} -->

- `ADD r1 #2` : peindre une case sur deux, sur trois ; comparer les scores contre le même bot.

### Parcours au hasard
<!-- ws: {type: exercise, id: parcours-au-hasard, points: 150, requires: [aleatoire]} -->

- Demande Aléatoire : un pointeur qui saute n'importe où.

### Remplissage
<!-- ws: {type: exercise, id: remplissage, points: 150} -->

- `memset`, affiché « remplissage » : une instruction qui peint une bande de N cases qui se suivent.
- Notion : `memset`, DMA, la mémoire est une ligne.

### Tour sur rail
<!-- ws: {type: exercise, id: tour-sur-rail, points: 150} -->

- Un programme qui suit un chemin fixé par des sauts.
- Notion : compteur ordinal.

## Syscalls

### Aléatoire
<!-- ws: {type: exercise, id: aleatoire, points: 150} -->

- `SYS` + `random`, affiché « aléatoire » : un syscall coûte des cycles et bloque le programme ; le bot continue pendant ce temps.

### Clone
<!-- ws: {type: exercise, id: clone, points: 200} -->

- `SYS` + `fork`, affiché « clone » : un coéquipier pour le reste du match, le blocage le plus long.
- Notion : `fork`, condition de course sur une même case.

### Signaux aux coéquipiers
<!-- ws: {type: exercise, id: signaux, points: 200, requires: [clone]} -->

- Demande Clone : une case convenue où le clone lit un ordre.
- Notion : passage de messages par la mémoire.

## Arènes

### Murs
<!-- ws: {type: exercise, id: murs, points: 150} -->

- Des cases que personne ne peut écrire ; y écrire plante le programme.
- Notion : protection mémoire, segfault.

### Zone à tenir
<!-- ws: {type: exercise, id: zone-a-tenir, points: 200} -->

- Une zone qu'un seul programme écrit à la fois.
- Notion : verrou, section critique.

### Plusieurs cartes
<!-- ws: {type: exercise, id: plusieurs-cartes, points: 150} -->

- Le même programme sur une autre grille (taille, position de départ, murs).
- Notion : cas de test.

# Fin de la partie 2

- Note de fin.
