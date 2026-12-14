#!/bin/sh
# Aperçus (-ql, 30 fps) des 12 scènes retouchées ou nouvelles le 14/12.
cd "$(dirname "$0")"
M=~/.claude/.venvs/manim/bin/manim
render() { $M render -ql --fps 30 --format webm --disable_caching "$1" "$2" < /dev/null > "/tmp/manim-$2.log" 2>&1 && echo "ok $2" || { echo "FAIL $2"; tail -15 "/tmp/manim-$2.log"; }; }
render cases.py LaMemoire & render adresse.py LAdresse & wait
render boucle.py LaBoucleQuiPeint & render plantage.py LeProgrammeQuiSEcrase & wait
render compter.py CompterEtSArreter & render ordonnanceur.py LeMatch & wait
render pas.py ParcoursParPas & render hasard.py ParcoursAuHasard & wait
render murs.py LesMurs & render verrou.py LaZoneATenir & wait
render rail.py TourSurRail & render messages.py LesSignaux & wait
echo previews done
