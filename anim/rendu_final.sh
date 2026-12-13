#!/bin/sh
# Rendu 1080p 30 i/s de chaque scène (webm + vtt + webp) dans img/, deux à la fois.
cd "$(dirname "$0")/.."
C=~/.claude/skills/workshop-capture/scripts/capture.py
r() { ~/.claude/.venvs/capture/bin/python $C anim anim/$1 $2 -o img/$3.webp --fps 30 < /dev/null > /tmp/final-$2.log 2>&1 && echo "ok $2" || { echo "FAIL $2"; tail -8 /tmp/final-$2.log; }; }
r cases.py LaMemoire outil-memoire & r adresse.py LAdresse outil-adresse & wait
r boucle.py LaBoucleQuiPeint outil-boucle & r plantage.py LeProgrammeQuiSEcrase outil-plantage & wait
r compter.py CompterEtSArreter outil-isz & r ordonnanceur.py LeMatch outil-match & wait
r corruption.py EcraserLeCodeAdverse outil-corruption & r lire.py LireUneCase outil-ld & wait
ls -la img/
