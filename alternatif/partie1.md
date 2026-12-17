# Monter la machine
<!-- ws: {type: chapter, topology: linear} -->

Une carte mère vide, un plateau de pièces, un écran éteint. Tu poses chaque pièce à sa place, tu allumes, et la machine te parle. Pas de code dans cette partie : tu apprends ce qu'il y a dans un ordinateur, et pourquoi il ne fait rien tant qu'il n'a pas de programme.

## Le processeur
<!-- ws: {type: exercise, id: pc-cpu, points: 50} -->

Le processeur va dans son support, dans un seul sens.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Prendre une pièce** : clique-la sur le plateau, elle se soulève. **La tourner** : la touche R ou le bouton « Tourner la pièce », un quart de tour à chaque fois. **La poser** : clique son support sur la carte mère.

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

> 🧰 **Une disquette** est une suite de mots, comme une partie de la mémoire mise de côté. Le lecteur sait la lire ; la machine sait la recopier dans la mémoire, à l'adresse qu'on lui dit. Le plateau en porte quatre : OS, X · texte, X · nombres, Y · majuscules, Y · compte. Cliquer une disquette l'insère ; « Éjecter la disquette » la ressort.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** le lecteur branché, dans la baie à côté de la carte mère.

**C'est réussi si :** le lecteur est dans sa baie, la nappe arrive au connecteur, et la troisième étape de la liste est barrée.

## Allumer
<!-- ws: {type: exercise, id: pc-allumer, points: 50} -->

Le bouton rouge, ou « Allumer ». La machine teste ce qu'elle a, puis cherche un système.

<!-- ws:toolbox -->
#### Boîte à outils

> 🧰 **Le BIOS** est le petit programme qui tourne au tout début : il vérifie le processeur, compte la mémoire, regarde le lecteur, et cherche un système sur la disquette. Il est dans la machine, pas dans les 8192 cases.

> 🧰 **Sans système**, l'écran dit « pas de systeme : insere la disquette OS puis rallume ». La machine n'a rien à exécuter : elle attend. C'est l'état normal d'un ordinateur dont la mémoire est vide.
<!-- /ws:toolbox -->

#### Mise en application
<!-- ws:doit -->

**Ton objectif :** allumer la machine complète et lire ce que dit le BIOS.

**C'est réussi si :** l'écran affiche « TERRITOIRE BIOS 1.0 », « processeur ... ok », « memoire ...... 8192 mots », « disquette .... aucune », et « pas de systeme ».

# Fin de la partie 1

La machine est montée et elle attend un système. La partie 2 lui en donne un : la disquette OS, et le moniteur qui répond à l'écran.
