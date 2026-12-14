#!/bin/sh
# Attend la fin des aperçus, refait l'aperçu de LaMemoire, puis rend les 12 scènes en 1080p 30 i/s.
cd "$(dirname "$0")/.."
until grep -q "previews c done" /tmp/claude-1000/-home-kc-Work-ASM-workshop/26917792-2356-5f85-b177-52181744a4ea/tasks/bd365peqw.output; do sleep 5; done
M=~/.claude/.venvs/manim/bin/manim
( cd anim && $M render -ql --fps 30 --format webm --disable_caching cases.py LaMemoire < /dev/null > /tmp/manim-LaMemoire.log 2>&1 && echo "ok ql LaMemoire" || echo "FAIL ql LaMemoire" )
C=~/.claude/skills/workshop-capture/scripts/capture.py
r() { ~/.claude/.venvs/capture/bin/python $C anim anim/$1 $2 -o img/$3.webp --fps 30 < /dev/null > /tmp/final-$2.log 2>&1 && echo "ok hd $2" || { echo "FAIL hd $2"; tail -8 /tmp/final-$2.log; }; }
r cases.py LaMemoire outil-memoire & r adresse.py LAdresse outil-adresse & wait
r boucle.py LaBoucleQuiPeint outil-boucle & r plantage.py LeProgrammeQuiSEcrase outil-plantage & wait
r compter.py CompterEtSArreter outil-compter & r ordonnanceur.py LeMatch outil-match & wait
r pas.py ParcoursParPas outil-pas & r hasard.py ParcoursAuHasard outil-hasard & wait
r murs.py LesMurs outil-murs & r verrou.py LaZoneATenir outil-verrou & wait
r rail.py TourSurRail outil-rail & r messages.py LesSignaux outil-messages & wait
echo "hd done"
