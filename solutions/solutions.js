// Les solutions de référence : { id, titre, modelage?, variantes: [{ nom, source }] }.
// Les règles du sujet : une case par mot, un quart de la mémoire au plus (16 cases en 64,
// 32 en 128, 64 en 256, 2 048 en mode libre), les adresses depuis le départ.
const L = (...l) => l.join("\n");

export const SOLUTIONS = [
  // ─── Partie 1 : les bases (64 cases, 16 cases de code au plus, départ fixe en 0) ───
  { id: "decouvrir-arene", titre: "Découvrir l'arène", modelage: true, variantes: [
    { nom: "le programme donné", source: L("SET @4 r0", "STP") },
  ] },
  { id: "peindre-une-case", titre: "Peindre une case", modelage: true, variantes: [
    { nom: "donné : SET @4 r0", source: L("SET @4 r0", "STP") },
    { nom: "ST r0 r1 : r1 est déjà la première case libre", source: L("ST r0 r1", "STP") },
    { nom: "l'adresse dans un registre", source: L("SET r2 #7", "ST r0 r2", "STP") },
  ] },
  { id: "peindre-plusieurs-cases", titre: "Peindre plusieurs cases", variantes: [
    { nom: "naïf : cinq SET à la suite", source: L("SET @16 r0", "SET @17 r0", "SET @18 r0", "SET @19 r0", "SET @20 r0", "STP") },
    { nom: "une boucle qui compte", source: L("SET r2 #5", "b:", "ST r0 r1", "INC r1", "DEC r2", "JNZ b", "STP") },
  ] },
  { id: "boucle-qui-peint", titre: "La boucle qui peint", modelage: true, variantes: [
    { nom: "donné : ST, INC, JMP", source: L("boucle:", "ST r0 r1", "INC r1", "JMP boucle") },
    { nom: "ADD à la place de INC", source: L("boucle:", "ST r0 r1", "ADD r1 #1", "JMP boucle") },
  ] },
  { id: "programme-qui-s-ecrase", titre: "Le programme qui s'écrase lui-même", variantes: [
    { nom: "naïf : compter les cases qui restent (51 après 13 cases de code)", source: L("SET r2 #51", "b:", "ST r0 r1", "INC r1", "DEC r2", "JNZ b", "STP") },
    { nom: "s'arrêter quand l'adresse atteint 64", source: L("b:", "ST r0 r1", "INC r1", "CMP r1 #64", "JNZ b", "STP") },
    { nom: "JLT : tant que l'adresse est plus petite que 64", source: L("b:", "ST r0 r1", "INC r1", "CMP r1 #64", "JLT b", "STP") },
  ] },
  // ─── Partie 1 : les bots (128 cases, 32 cases de code) ───
  { id: "bot-1", titre: "Premier match : le bot 1", variantes: [
    { nom: "naïf : deux cases", source: L("SET @7 r0", "SET @8 r0", "STP") },
    { nom: "une ligne de 30", source: L("SET r2 #30", "b:", "ST r0 r1", "INC r1", "DEC r2", "JNZ b", "STP") },
  ] },
  { id: "bot-2", titre: "Battre le bot 2", variantes: [
    { nom: "naïf : une ligne plus longue que la sienne (60)", source: L("SET r2 #60", "b:", "ST r0 r1", "INC r1", "DEC r2", "JNZ b", "STP") },
    { nom: "une ligne jusqu'à son code (il plante)", source: L("b:", "ST r0 r1", "INC r1", "CMP r1 #70", "JNZ b", "STP") },
    { nom: "deux cases par tour", source: L("SET r2 #30", "b:", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "DEC r2", "JNZ b", "STP") },
  ] },
  { id: "bot-3", titre: "Battre le bot 3", departs: "hasard", variantes: [
    { nom: "naïf : une longue ligne (80), sans chercher le bot", source: L("SET r2 #80", "b:", "ST r0 r1", "INC r1", "DEC r2", "JNZ b", "STP") },
    { nom: "trouver le bot (LD jusqu'à une case non nulle), puis peindre 70 cases par-dessus son code et sa ligne", source: L(
      "cherche:", "LD r2 r1", "CMP r2 #0", "JNZ trouve", "INC r1", "JMP cherche",
      "trouve:", "SET r2 #70", "peint:", "ST r0 r1", "INC r1", "DEC r2", "JNZ peint", "STP") },
    { nom: "peindre en reculant depuis la case avant son code", source: L("SET r1 #-1", "SET r2 #70", "b:", "ST r0 r1", "DEC r1", "DEC r2", "JNZ b", "STP") },
  ] },
  { id: "compter-territoire", titre: "Compter son territoire", variantes: [
    { nom: "naïf : parcourir les 256 cases, JNZ saute l'incrément", source: L(
      "SET r2 #20", "p:", "ST r0 r1", "INC r1", "DEC r2", "JNZ p",
      "SET r1 #0", "SET r3 #0", "c:", "LD r2 r1", "CMP r2 r0", "JNZ suite", "INC r3", "suite:", "INC r1", "CMP r1 #256", "JNZ c", "STP") },
    { nom: "JZ vers l'incrément", source: L(
      "SET r2 #20", "p:", "ST r0 r1", "INC r1", "DEC r2", "JNZ p",
      "SET r1 #0", "SET r3 #0", "c:", "LD r2 r1", "CMP r2 r0", "JZ plus", "JMP suite", "plus:", "INC r3", "suite:", "INC r1", "CMP r1 #256", "JNZ c", "STP") },
    { nom: "compter seulement sa propre ligne, depuis son départ", source: L(
      "SET r2 #20", "p:", "ST r0 r1", "INC r1", "DEC r2", "JNZ p",
      "SET r1 #ligne", "SET r3 #0", "c:", "LD r2 r1", "CMP r2 r0", "JNZ fin", "INC r3", "INC r1", "JMP c", "fin:", "STP", "ligne:") },
  ] },
  // ─── Partie 2 (128 cases, départs au hasard, bot 2) ───
  { id: "parcours-par-pas", titre: "Parcours par pas", variantes: [
    { nom: "naïf : ADD r1 #2 avec un compteur", source: L("SET r2 #40", "b:", "ST r0 r1", "ADD r1 #2", "DEC r2", "JNZ b", "STP") },
    { nom: "deux INC", source: L("SET r2 #40", "b:", "ST r0 r1", "INC r1", "INC r1", "DEC r2", "JNZ b", "STP") },
    { nom: "une case sur trois", source: L("SET r2 #30", "b:", "ST r0 r1", "ADD r1 #3", "DEC r2", "JNZ b", "STP"), pas: 3 },
  ] },
  { id: "parcours-au-hasard", titre: "Parcours au hasard", variantes: [
    { nom: "naïf : ST r0 r3 directement", source: L("SET r2 #40", "b:", "SYS random", "ST r0 r3", "DEC r2", "JNZ b", "STP") },
    { nom: "l'adresse recopiée dans r1", source: L("SET r2 #40", "b:", "SYS random", "SET r1 r3", "ST r0 r1", "DEC r2", "JNZ b", "STP") },
  ] },
  { id: "remplissage", titre: "Remplissage", variantes: [
    { nom: "naïf : trois bandes de 20 à la suite", source: L("SET r2 #20", "SYS memset", "ADD r1 #20", "SYS memset", "ADD r1 #20", "SYS memset", "STP") },
    { nom: "trois bandes de 32", source: L("SET r2 #32", "SYS memset", "ADD r1 #32", "SYS memset", "ADD r1 #32", "SYS memset", "STP") },
    { nom: "une boucle de trois appels", source: L("SET r2 #24", "SET r3 #3", "b:", "SYS memset", "ADD r1 #24", "DEC r3", "JNZ b", "STP") },
  ] },
  { id: "tour-sur-rail", titre: "Tour sur rail", variantes: [
    { nom: "naïf : JMP d'un morceau à l'autre", source: L(
      "un:", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "JMP trois",
      "deux:", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "STP",
      "trois:", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "JMP deux") },
    { nom: "SET pc : l'adresse du morceau dans pc", source: L(
      "un:", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "SET pc #trois",
      "deux:", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "STP",
      "trois:", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "SET pc #deux") },
  ] },
  { id: "aleatoire", titre: "Aléatoire", modelage: true, variantes: [
    { nom: "donné : SYS random puis ST r0 r3", source: L("SYS random", "ST r0 r3", "STP") },
  ] },
  { id: "clone", titre: "Clone", variantes: [
    { nom: "naïf : deux boucles, une par programme", source: L(
      "SYS fork", "CMP r3 #0", "JZ clone",
      "SET r2 #30", "o:", "ST r0 r1", "INC r1", "DEC r2", "JNZ o", "STP",
      "clone:", "SET r1 #40", "SET r2 #30", "c:", "ST r0 r1", "INC r1", "DEC r2", "JNZ c", "STP") },
    { nom: "une seule boucle, le clone change juste r1", source: L(
      "SET r2 #30", "SYS fork", "CMP r3 #0", "JNZ b", "SET r1 #40", "b:", "ST r0 r1", "INC r1", "DEC r2", "JNZ b", "STP") },
  ] },
  { id: "signaux", titre: "Signaux aux coéquipiers", variantes: [
    { nom: "naïf : la boîte en case 100, le clone attend avec JZ", source: L(
      "SYS fork", "CMP r3 #0", "JZ clone",
      "SET r2 #10", "o:", "ST r0 r1", "INC r1", "DEC r2", "JNZ o", "SET @100 #1", "STP",
      "clone:", "SET r3 #100", "attente:", "LD r2 r3", "CMP r2 #0", "JZ attente",
      "SET r1 #60", "SET r2 #10", "c:", "ST r0 r1", "INC r1", "DEC r2", "JNZ c", "STP") },
    { nom: "le clone attend avec JNZ vers la suite", source: L(
      "SYS fork", "CMP r3 #0", "JZ clone",
      "SET r2 #10", "o:", "ST r0 r1", "INC r1", "DEC r2", "JNZ o", "SET @100 #1", "STP",
      "clone:", "SET r3 #100", "attente:", "LD r2 r3", "CMP r2 #1", "JNZ attente",
      "SET r1 #60", "SET r2 #10", "c:", "ST r0 r1", "INC r1", "DEC r2", "JNZ c", "STP") },
  ] },
  { id: "murs", titre: "Murs", carte: "couloirs", departs: "fixe", variantes: [
    { nom: "naïf : trois boucles, une par couloir (murs 66-71 et 200-205 en 256 cases)", source: L(
      "b1:", "ST r0 r1", "INC r1", "CMP r1 #66", "JNZ b1", "SET r1 #72",
      "b2:", "ST r0 r1", "INC r1", "CMP r1 #200", "JNZ b2", "SET r1 #206",
      "b3:", "ST r0 r1", "INC r1", "CMP r1 #256", "JNZ b3", "STP") },
    { nom: "une boucle qui saute les murs avec CMP et ADD", source: L(
      "b:", "ST r0 r1", "INC r1", "CMP r1 #66", "JNZ m2", "ADD r1 #6", "m2:", "CMP r1 #200", "JNZ fin", "ADD r1 #6", "fin:", "CMP r1 #256", "JNZ b", "STP") },
  ] },
  { id: "zone-a-tenir", titre: "Zone à tenir", carte: "forteresse", departs: "fixe", variantes: [
    { nom: "naïf : le verrou avec SET @104, puis la zone case par case (zone 104-119 en 256 cases)", source: L(
      "SET @104 r0", "SET r1 #105", "SET r2 #15", "z:", "ST r0 r1", "INC r1", "DEC r2", "JNZ z", "STP") },
    { nom: "une seule boucle depuis le verrou", source: L("SET r1 #104", "SET r2 #16", "z:", "ST r0 r1", "INC r1", "DEC r2", "JNZ z", "STP") },
    { nom: "memset sur la zone après le verrou", source: L("SET @104 r0", "SET r1 #105", "SET r2 #15", "SYS memset", "STP") },
  ] },
  { id: "plusieurs-cartes", titre: "Plusieurs cartes", variantes: [
    // une simple ligne perd : elle écrase le code du bot pendant qu'il tourne, il redémarre et repeint ses 40 cases par-dessus
    { nom: "naïf : attendre que le bot ait fini (une boucle qui compte à vide), puis une ligne de 80", source: L("SET r3 #90", "w:", "DEC r3", "JNZ w", "SET r2 #80", "b:", "ST r0 r1", "INC r1", "DEC r2", "JNZ b", "STP") },
    { nom: "peindre 25 cases, attendre, puis 60 de plus", source: L("SET r2 #25", "b:", "ST r0 r1", "INC r1", "DEC r2", "JNZ b", "SET r3 #60", "w:", "DEC r3", "JNZ w", "SET r2 #60", "c:", "ST r0 r1", "INC r1", "DEC r2", "JNZ c", "STP") },
  ] },
  // ─── Partie 3 : le mode libre ───
  { id: "libre-bonjour", titre: "Bonjour", modelage: true, libre: true, variantes: [
    { nom: "donné, avec un deuxième texte", source: L(
      "SET r1 #message", "boucle:", "LD r0 r1", "CMP r0 #0", "JZ fin", "SYS putc", "INC r1", "JMP boucle", "fin:",
      "SET r0 #10", "SYS putc", "SET r1 #suite", "b2:", "LD r0 r1", "CMP r0 #0", "JZ fin2", "SYS putc", "INC r1", "JMP b2", "fin2:", "STP",
      "message:", 'TXT "Salut tout le monde"', "suite:", 'TXT "Deuxieme ligne"') },
    { nom: "les codes tapés à la main avec NUM, le saut de ligne (10) dedans", source: L(
      "SET r1 #message", "boucle:", "LD r0 r1", "CMP r0 #0", "JZ fin", "SYS putc", "INC r1", "JMP boucle", "fin:", "STP",
      "message:", "NUM 83 97 108 117 116 10 76 105 103 110 101 32 50 0") },
  ] },
  { id: "libre-longueur", titre: "La longueur d'une chaîne", libre: true, chaine: "Territoire", variantes: [
    { nom: "naïf : compter dans r2 pendant le parcours", source: L(
      "SET r1 #message", "SET r2 #0", "b:", "LD r0 r1", "CMP r0 #0", "JZ fin", "INC r2", "INC r1", "JMP b", "fin:", "SET r0 r2", "SYS putn", "STP", "message:", 'TXT "Territoire"') },
    { nom: "l'adresse de fin moins l'adresse de début", source: L(
      "SET r1 #message", "b:", "LD r0 r1", "CMP r0 #0", "JZ fin", "INC r1", "JMP b", "fin:", "SUB r1 #message", "SET r0 r1", "SYS putn", "STP", "message:", 'TXT "Territoire"') },
  ] },
  { id: "libre-echo", titre: "L'écho", libre: true, touches: "hey\n", variantes: [
    { nom: "naïf : lire, comparer à Entrée, écrire", source: L("b:", "SYS getc", "CMP r3 #10", "JZ fin", "SET r0 r3", "SYS putc", "JMP b", "fin:", "STP") },
    { nom: "écrire d'abord, sortir après", source: L("b:", "SYS getc", "SET r0 r3", "SYS putc", "CMP r3 #10", "JNZ b", "STP") },
  ] },
  { id: "libre-double", titre: "Le double", libre: true, touches: "21\n", variantes: [
    { nom: "naïf : ADD r0 r0", source: L("SYS getn", "SET r0 r3", "ADD r0 r0", "SYS putn", "STP") },
    { nom: "doubler dans r3", source: L("SYS getn", "ADD r3 r3", "SET r0 r3", "SYS putn", "STP") },
  ] },
  { id: "libre-rebours", titre: "Compte à rebours", libre: true, variantes: [
    { nom: "naïf : une boucle de trente SYS vsync entre deux nombres", source: L(
      "SET r2 #10", "n:", "SET r0 r2", "SYS putn", "SET r0 #10", "SYS putc", "SET r3 #30", "a:", "SYS vsync", "DEC r3", "JNZ a", "DEC r2", "JGE n", "STP") },
    { nom: "la seconde comptée avec CMP", source: L(
      "SET r2 #10", "n:", "SET r0 r2", "SYS putn", "SET r0 #10", "SYS putc", "SET r3 #0", "a:", "SYS vsync", "INC r3", "CMP r3 #30", "JNZ a", "CMP r2 #0", "JZ fin", "DEC r2", "JMP n", "fin:", "STP") },
  ] },
  { id: "libre-carre", titre: "Un carré de couleur", libre: true, variantes: [
    { nom: "naïf : huit memset, un par ligne", source: L(
      "SET r0 #8", "SET r1 #TUILES", "SET r2 #8",
      "SYS memset", "ADD r1 #32", "SYS memset", "ADD r1 #32", "SYS memset", "ADD r1 #32", "SYS memset", "ADD r1 #32",
      "SYS memset", "ADD r1 #32", "SYS memset", "ADD r1 #32", "SYS memset", "ADD r1 #32", "SYS memset", "STP") },
    { nom: "deux boucles : huit cases, puis la ligne suivante", source: L(
      "SET r0 #8", "SET r1 #TUILES", "SET r3 #8", "l:", "SET r2 #8", "c:", "ST r0 r1", "INC r1", "DEC r2", "JNZ c", "ADD r1 #24", "DEC r3", "JNZ l", "STP") },
  ] },
  { id: "libre-degrade", titre: "Le dégradé", libre: true, variantes: [
    { nom: "naïf : la couleur écrite deux fois", source: L("SET r1 #TUILES", "SET r0 #0", "b:", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "INC r0", "CMP r0 #16", "JNZ b", "STP") },
    { nom: "une boucle sur 32 tuiles, la couleur avance une fois sur deux", source: L(
      "SET r1 #TUILES", "SET r0 #0", "SET r2 #16", "b:", "ST r0 r1", "INC r1", "ST r0 r1", "INC r1", "INC r0", "DEC r2", "JNZ b", "STP") },
  ] },
  { id: "libre-sprite", titre: "Le sprite", libre: true, variantes: [
    { nom: "naïf : trois SYS sprite à la suite (dessiner, effacer avec 0, redessiner)", source: L(
      "SET r0 #10", "SET r1 #dessin", "SET r2 #8", "SET r3 #TUILES", "ADD r3 #268",
      "SYS sprite", "SET r0 #0", "SYS sprite", "SET r0 #10", "SET r3 #TUILES", "SYS sprite", "STP",
      "dessin:", "BIN 00011000", "BIN 00111100", "BIN 01111110", "BIN 11111111", "BIN 00011000", "BIN 00011000", "BIN 00011000", "BIN 00011000") },
    { nom: "l'adresse du coin calculée (32 × y + x) et une pause d'une seconde entre les deux", source: L(
      "SET r0 #12", "SET r1 #dessin", "SET r2 #8", "SET r3 #TUILES", "ADD r3 #268", "SYS sprite",
      "SET r2 #30", "a:", "SYS vsync", "DEC r2", "JNZ a",
      "SET r0 #0", "SET r2 #8", "SYS sprite", "SET r3 #TUILES", "ADD r3 #536", "SET r0 #12", "SYS sprite", "STP",
      "dessin:", "BIN 10000001", "BIN 01000010", "BIN 00100100", "BIN 00011000", "BIN 00011000", "BIN 00100100", "BIN 01000010", "BIN 10000001") },
  ] },
  { id: "libre-curseur", titre: "Le curseur", libre: true, variantes: [
    { nom: "naïf : une touche à la fois (CMP avec 1, 2, 4, 8), r3 est la case du coin", source: L(
      "SET r3 #TUILES", "ADD r3 #268",
      "jeu:", "SET r0 #0", "SET r1 #fleche", "SET r2 #8", "SYS sprite", "SET r1 #TOUCHES", "LD r2 r1",
      "CMP r2 #8", "JNZ pasd", "INC r3", "pasd:", "CMP r2 #4", "JNZ pasg", "DEC r3", "pasg:",
      "CMP r2 #2", "JNZ pasb", "ADD r3 #32", "pasb:", "CMP r2 #1", "JNZ pash", "SUB r3 #32", "pash:",
      "SET r0 #7", "SET r1 #fleche", "SET r2 #8", "SYS sprite", "SYS vsync", "JMP jeu",
      "fleche:", "BIN 00011000", "BIN 00111100", "BIN 01111110", "BIN 11111111", "BIN 00011000", "BIN 00011000", "BIN 00011000", "BIN 00011000") },
    { nom: "les bits testés du plus grand au plus petit (plusieurs touches)", source: L(
      "SET r3 #TUILES", "ADD r3 #268",
      "jeu:", "SET r0 #0", "SET r1 #fleche", "SET r2 #8", "SYS sprite", "SET r1 #TOUCHES", "LD r2 r1",
      "SUB r2 #16", "JLT pase", "JMP d", "pase:", "ADD r2 #16",
      "d:", "SUB r2 #8", "JLT pasd", "INC r3", "JMP g", "pasd:", "ADD r2 #8",
      "g:", "SUB r2 #4", "JLT pasg", "DEC r3", "JMP b", "pasg:", "ADD r2 #4",
      "b:", "SUB r2 #2", "JLT pasb", "ADD r3 #32", "JMP h", "pasb:", "ADD r2 #2",
      "h:", "SUB r2 #1", "JLT pash", "SUB r3 #32", "pash:",
      "SET r0 #7", "SET r1 #fleche", "SET r2 #8", "SYS sprite", "SYS vsync", "JMP jeu",
      "fleche:", "BIN 00011000", "BIN 00111100", "BIN 01111110", "BIN 11111111", "BIN 00011000", "BIN 00011000", "BIN 00011000", "BIN 00011000") },
  ] },
  { id: "libre-oiseau", titre: "L'oiseau", libre: true, variantes: [
    { nom: "l'état en mémoire (NUM) : case de l'oiseau, mur, trou, score, compte d'images ; l'oiseau est un sprite", source: L(
      // l'oiseau en colonne 4 ; etat: ligne de l'oiseau, colonne du mur, ligne du trou, score, images depuis la chute
      "jeu:",
      // effacer l'oiseau (un sprite) et le mur
      "SET r1 #oiseau", "LD r3 r1", "SET r0 #0", "SET r1 #img", "SET r2 #8", "SYS sprite",
      "SET r1 #mur", "LD r3 r1", "SET r0 #0", "SET r2 #24", "e:", "ST r0 r3", "ADD r3 #32", "DEC r2", "JNZ e",
      // le mur avance ; passé 0 : repart de 31, score + 1
      "SET r1 #mur", "LD r3 r1", "SUB r3 #1", "CMP r3 #TUILES", "JGE murok",
      "SET r3 #TUILES", "ADD r3 #31", "SET r1 #score", "LD r2 r1", "INC r2", "ST r2 r1",
      "murok:", "SET r1 #mur", "ST r3 r1",
      // la gravité : toutes les quatre images, une ligne de plus
      "SET r1 #compte", "LD r2 r1", "INC r2", "ST r2 r1", "CMP r2 #4", "JNZ saut",
      "SET r2 #0", "ST r2 r1", "SET r1 #oiseau", "LD r2 r1", "ADD r2 #32", "CMP r2 #TUILES", "JLT saut", "SUB r2 #TUILES", "CMP r2 #512", "JGE saut", "ADD r2 #TUILES", "ST r2 r1",
      // le saut : espace tenu, trois lignes plus haut
      "saut:", "SET r1 #TOUCHES", "LD r3 r1", "SUB r3 #16", "JLT dessin", "SET r1 #oiseau", "LD r2 r1", "SUB r2 #96", "CMP r2 #TUILES", "JLT dessin", "ST r2 r1",
      // dessiner le mur (vert, 11) sauf le trou (trois tuiles depuis la ligne du trou), puis l'oiseau (jaune, 10)
      "dessin:", "SET r1 #mur", "LD r3 r1", "SET r0 #11", "SET r2 #24", "m:", "ST r0 r3", "ADD r3 #32", "DEC r2", "JNZ m",
      "SET r1 #mur", "LD r3 r1", "SET r1 #trou", "LD r2 r1", "t:", "CMP r2 #0", "JZ trouok", "ADD r3 #32", "DEC r2", "JMP t", "trouok:",
      "SET r2 #10", "tr:", "SET r0 #0", "ST r0 r3", "ADD r3 #32", "DEC r2", "JNZ tr",
      "SET r1 #oiseau", "LD r3 r1", "SET r0 #10", "SET r1 #img", "SET r2 #8", "SYS sprite",
      // le score sur l'écran texte, puis l'image suivante
      "SET r0 #10", "SYS putc", "SET r1 #score", "LD r0 r1", "SYS putn",
      "SYS vsync",
      // la collision : la colonne du mur est entre 4 et 11 (les huit tuiles de l'oiseau) et l'oiseau déborde du trou → STP
      "SET r1 #mur", "LD r3 r1", "SUB r3 #TUILES", "CMP r3 #4", "JLT jeu", "CMP r3 #12", "JGE jeu",
      "SET r1 #oiseau", "LD r2 r1", "SUB r2 #TUILES", "SUB r2 #4",      // r2 = 32 × ligne de l'oiseau
      "SET r1 #trou", "LD r3 r1", "SET r1 #0", "mult:", "CMP r3 #0", "JZ multok", "ADD r1 #32", "DEC r3", "JMP mult", "multok:",
      "SUB r2 r1", "JLT fin", "CMP r2 #64", "JGE fin", "JMP jeu",       // l'oiseau (8 lignes) doit tenir dans le trou (10 lignes)
      "fin:", "STP",
      "oiseau:", "NUM 1412", "mur:", "NUM 1055", "trou:", "NUM 8", "score:", "NUM 0", "compte:", "NUM 0",
      "img:", "BIN 00000000", "BIN 00011000", "BIN 00111100", "BIN 01111110", "BIN 11111111", "BIN 00111100", "BIN 00100100", "BIN 01000010") },
  ] },
];
