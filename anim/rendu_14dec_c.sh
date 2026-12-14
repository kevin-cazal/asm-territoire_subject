#!/bin/sh
cd "$(dirname "$0")"
until grep -q "previews b done" /tmp/claude-1000/-home-kc-Work-ASM-workshop/26917792-2356-5f85-b177-52181744a4ea/tasks/b09a20fwi.output; do sleep 5; done
M=~/.claude/.venvs/manim/bin/manim
render() { $M render -ql --fps 30 --format webm --disable_caching "$1" "$2" < /dev/null > "/tmp/manim-$2.log" 2>&1 && echo "ok $2" || { echo "FAIL $2"; tail -15 "/tmp/manim-$2.log"; }; }
render murs.py LesMurs & render verrou.py LaZoneATenir & wait
render messages.py LesSignaux
echo previews c done
