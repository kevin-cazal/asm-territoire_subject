#!/bin/sh
cd "$(dirname "$0")"
M=~/.claude/.venvs/manim/bin/manim
render() { $M render -ql --fps 30 --format webm --disable_caching "$1" "$2" < /dev/null > "/tmp/manim-$2.log" 2>&1 && echo "ok $2" || { echo "FAIL $2"; tail -15 "/tmp/manim-$2.log"; }; }
render cases.py LaMemoire & render plantage.py LeProgrammeQuiSEcrase & wait
render pas.py ParcoursParPas & render hasard.py ParcoursAuHasard & wait
echo previews b done
