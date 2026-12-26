# Monter la machine
<!-- ws: {type: chapter, topology: linear} -->

Une carte mère vide, un plateau de pièces, un écran éteint. Tu poses chaque pièce à sa place, tu allumes, et la machine te parle. Pas de code dans cette partie : tu apprends ce qu'il y a dans un ordinateur, et pourquoi il ne fait rien tant qu'il n'a pas de programme.

## Le processeur
<!-- ws: {type: exercise, id: pc-cpu, points: 50} -->

Le processeur va dans son support, dans un seul sens.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Prendre une pièce** : clique-la sur le plateau, elle se soulève et brille. **La tourner** : la touche R ou le bouton « Tourner la pièce », un quart de tour à chaque fois, toujours dans le même sens. **La poser** : clique son support sur la carte mère. Passe le pointeur sur une pièce ou un support : une bulle dit ce que c'est.

> 🧰 **Le détrompeur** : le processeur a un point doré dans un coin, le support a un triangle doré dans un coin. La pièce ne rentre que si le point est dans le coin du triangle. Sinon elle cogne et revient.

> 🧰 **Ce que fait le processeur** : il lit une instruction dans la mémoire, l'exécute, passe à la suivante. Une instruction par cycle, et rien d'autre : il ne sait pas ce qu'il fait.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** le processeur posé dans son support, le point doré dans le coin du triangle.

**C'est réussi si :** le processeur est descendu dans son support, le message dit « Le processeur est en place », et la première étape de la liste est barrée.

## La mémoire
<!-- ws: {type: exercise, id: pc-ram, points: 50} -->

La barrette de mémoire va dans sa fente, l'encoche en face de l'ergot.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Le détrompeur** : la barrette a une encoche dorée qui n'est pas au milieu ; la fente a un ergot doré au même endroit. À l'envers, l'encoche tombe à côté : ça ne rentre pas.

> 🧰 **Ce que contient la mémoire** : 8192 cases, numérotées de 0 à 8191, toutes à 0 quand on allume. Tout ce que le processeur exécute, tout ce qu'il lit et écrit, est dans ces cases. L'écran et le clavier aussi : les cases 0 à 999 sont l'écran texte, la case 1792 est le clavier.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** la barrette posée dans sa fente, l'encoche en face de l'ergot.

**C'est réussi si :** la barrette tient debout dans la fente et la deuxième étape de la liste est barrée.

## Le lecteur de disquette
<!-- ws: {type: exercise, id: pc-lecteur, points: 50} -->

Le lecteur se branche par sa nappe, l'ergot de la nappe dans le creux du connecteur.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Le détrompeur** : la prise au bout de la nappe a un ergot doré sur un côté ; le connecteur de la carte mère a un creux doré du même côté. Retournée, la nappe ne se branche pas.

> 🧰 **Une disquette** est une suite de mots, comme une partie de la mémoire mise de côté. Le lecteur sait la lire ; la machine sait la recopier dans la mémoire, à l'adresse qu'on lui dit. Cinq disquettes sont posées devant le clavier : OS, X · texte, X · nombres, Y · majuscules, Y · compte. Cliquer une disquette l'insère ; « Éjecter la disquette » la ressort.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** le lecteur branché, dans la baie à côté de la carte mère.

**C'est réussi si :** le lecteur est dans sa baie, la nappe arrive au connecteur, et la troisième étape de la liste est barrée.

## Brancher l'écran, le clavier et l'alimentation
<!-- ws: {type: exercise, id: pc-brancher, points: 50} -->

Trois prises à brancher sur les ports du fond de la carte mère : l'écran, le clavier, le bloc d'alimentation. Chacune a son détrompeur.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **La prise de l'écran** attend derrière la carte, au bout de son câble : un trapèze bleu. Le port est un trapèze de la même forme : le grand côté vers l'arrière. **La prise du clavier** est ronde, avec une encoche dorée ; son port a un ergot doré. **Le bloc d'alimentation** est sur le plateau : la boîte va dans la baie du fond à droite, et sa prise à clip se pose sur le connecteur à loquet.

> 🧰 **Entrée et sortie** : le clavier est l'entrée de la machine (ce que tu tapes arrive dans la case 1792), l'écran est sa sortie (ce qu'elle écrit dans les cases 0 à 999 s'affiche). Sans eux, la machine tourne mais personne ne le voit.

> 🧰 **Le boîtier** : quand la dernière pièce est posée, le boîtier descend sur la machine. Le bouton rouge et la fente du lecteur passent sur sa façade. « Retirer le boîtier » le soulève pour revoir la carte ; « Remettre le boîtier » le repose.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** les trois prises branchées, chacune sur son port.

**C'est réussi si :** la quatrième étape de la liste est barrée, le message dit « Tout est monté », et le boîtier est descendu sur la machine.

## Allumer
<!-- ws: {type: exercise, id: pc-allumer, points: 50} -->

Le bouton rouge sur la façade, ou le bouton « Allumer » en haut. La caméra se pose sur l'écran : la machine teste ce qu'elle a, puis cherche un système.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Le BIOS** est le petit programme qui tourne au tout début : il vérifie le processeur, compte la mémoire, regarde le lecteur, et cherche un système sur la disquette. Il est dans la machine, pas dans les 8192 cases.

> 🧰 **Sans système**, l'écran dit « pas de systeme : insere la disquette OS puis redemarre ». La machine n'a rien à exécuter : elle attend. C'est l'état normal d'un ordinateur dont la mémoire est vide.

> 🧰 **L'écran en grand** : une fois la caméra posée sur l'écran, il prend tout le volet. Trois boutons en haut à droite : « Voir l'établi » revient sur la table sans éteindre (clique l'écran pour y revenir), « Redémarrer » relance le BIOS, « Éteindre » arrête tout.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** allumer la machine complète et lire ce que dit le BIOS.

**C'est réussi si :** l'écran en grand affiche « TERRITOIRE BIOS 1.0 », « processeur ... ok », « memoire ...... 8192 mots », « disquette .... aucune », et « pas de systeme ».

# Fin de la partie 1

La machine est montée et elle attend un système. La partie 2 lui en donne un : la disquette OS, et le moniteur qui répond à l'écran.
