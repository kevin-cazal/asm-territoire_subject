#!/bin/sh
cd "$(dirname "$0")/.."
until grep -q "p3 hd done" /tmp/claude-1000/-home-kc-Work-ASM-workshop/26917792-2356-5f85-b177-52181744a4ea/tasks/bwgcytea6.output; do sleep 10; done
M=~/.claude/.venvs/manim/bin/manim
C=~/.claude/skills/workshop-capture/scripts/capture.py
ql() { ( cd anim && $M render -ql --fps 30 --format webm --disable_caching $1 $2 < /dev/null > /tmp/ql-$2.log 2>&1 && echo "ok ql $2" || { echo "FAIL ql $2"; tail -8 /tmp/ql-$2.log; } ); }
hd() { ~/.claude/.venvs/capture/bin/python $C anim anim/$1 $2 -o img/$3.webp --fps 30 < /dev/null > /tmp/hd-$2.log 2>&1 && echo "ok hd $2" || { echo "FAIL hd $2"; tail -8 /tmp/hd-$2.log; }; }
ql chaine.py LaChaine & ql bouclejeu.py LaBoucleDUnJeu & wait
hd chaine.py LaChaine outil-chaine & hd bouclejeu.py LaBoucleDUnJeu outil-bouclejeu & wait
for n in chaine bouclejeu; do ffmpeg -loglevel error -y -i img/outil-$n.webm -vf "fps=12,scale=960:-2" -loop 0 -c:v libwebp -q:v 50 -compression_level 6 img/outil-$n.webp; done
echo "p3 b done"
