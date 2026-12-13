#!/bin/sh
# Aperçus basse qualité (-ql, 30 fps) de chaque scène, pour la page à cocher.
# Deux rendus à la fois : la machine a 2 CPU.
cd "$(dirname "$0")"
M=~/.claude/.venvs/manim/bin/manim
render() { $M render -ql --fps 30 --format webm --disable_caching "$1" "$2" < /dev/null > "/tmp/manim-$2.log" 2>&1 && echo "ok $2" || { echo "FAIL $2"; tail -15 "/tmp/manim-$2.log"; }; }
render cases.py LaMemoire & render adresse.py LAdresse & wait
render boucle.py LaBoucleQuiPeint & render plantage.py LeProgrammeQuiSEcrase & wait
render compter.py CompterEtSArreter & render ordonnanceur.py LeMatch & wait
render corruption.py EcraserLeCodeAdverse & render lire.py LireUneCase & wait
ls -la media/videos/*/480p30/*.webm
