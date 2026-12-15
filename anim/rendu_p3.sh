#!/bin/sh
cd "$(dirname "$0")"
M=~/.claude/.venvs/manim/bin/manim
render() { $M render -ql --fps 30 --format webm --disable_caching "$1" "$2" < /dev/null > "/tmp/manim-$2.log" 2>&1 && echo "ok $2" || { echo "FAIL $2"; tail -15 "/tmp/manim-$2.log"; }; }
render chaine.py LaChaine & render ecran.py LEcranEnMemoire & wait
render bouclejeu.py LaBoucleDUnJeu & render touches.py LesTouchesTenues & wait
echo "p3 previews done"
