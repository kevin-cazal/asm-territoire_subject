# Partie 2, « Tour sur rail » : le compteur ordinal suit un chemin fixé par des sauts ;
# le programme ne s'exécute pas ligne après ligne.
#
#   capture.py anim anim/rail.py TourSurRail -o img/outil-rail.webp --fps 30
from manim import *
from commun import *

CODE = ["un:", "  ST r0 r1", "  INC r1", "  JMP trois", "deux:", "  ST r0 r1", "  INC r1", "  STP", "trois:", "  ST r0 r1", "  INC r1", "  JMP deux"]
# cases : un 0-6 (ST 0, INC 3, JMP 5) | deux 7-12 (ST 7, INC 10, STP 12) | trois 13-19 (ST 13, INC 16, JMP 18)


class TourSurRail(Scene):
    def construct(self):
        self.next_section("trois morceaux, dans l'ordre du code")
        t = titre("Tour sur rail : le compteur ordinal suit les sauts")
        prog = bloc_code(CODE, 20).move_to(LEFT * 5.0 + UP * 0.6)
        regs = Registres([1, 20, 0, 0]).scale(0.8).move_to(RIGHT * 5.0 + UP * 2.0)
        m = Memoire(rows=4, cote=0.6, centre=RIGHT * 1.2 + DOWN * 1.2)
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(regs), run_time=0.6)
        m.programme(0, CODE)
        self.add(m.point(0))
        cadre = m.cadre(0)
        self.add(cadre)
        p = phrase("Trois morceaux écrits dans l'ordre un, deux, trois. Le compteur ordinal commence en haut.")
        self.play(FadeIn(p))
        self.wait(0.8)

        self.next_section("un, puis JMP trois : le cadre bondit")
        surl = surligne(prog[1])
        self.add(surl)
        p2 = phrase("Morceau un : ST, INC. Puis JMP trois : le compteur ordinal bondit à la case 13, sans passer par deux.")
        self.play(FadeTransform(p, p2), run_time=0.4)
        self.play(m.peindre(20, BLEU), FadeIn(m.op(20, "1")), run_time=0.4)
        cadre.move_to(m.case(3)); self.play(surl.animate.become(surligne(prog[2])), regs.maj(1, 21, ALERTE), run_time=0.4)
        cadre.move_to(m.case(5)); self.play(surl.animate.become(surligne(prog[3])), run_time=0.4)
        cadre.move_to(m.case(13)); self.play(surl.animate.become(surligne(prog[9])), Flash(m.case(13), color=ALERTE), run_time=0.5)
        self.wait(0.5)

        self.next_section("trois, puis JMP deux")
        p3 = phrase("Morceau trois : ST, INC. Puis JMP deux : retour en arrière, à la case 7.")
        self.play(FadeTransform(p2, p3), m.peindre(21, BLEU), FadeIn(m.op(21, "1")), run_time=0.4)
        cadre.move_to(m.case(16)); self.play(surl.animate.become(surligne(prog[10])), regs.maj(1, 22, ALERTE), run_time=0.4)
        cadre.move_to(m.case(18)); self.play(surl.animate.become(surligne(prog[11])), run_time=0.4)
        cadre.move_to(m.case(7)); self.play(surl.animate.become(surligne(prog[5])), Flash(m.case(7), color=ALERTE), run_time=0.5)
        self.wait(0.5)

        self.next_section("deux, puis STP : l'ordre était un, trois, deux")
        p4 = phrase("Morceau deux : ST, INC, STP. L'ordre d'exécution était un, trois, deux : c'est le rail des sauts, pas l'ordre des lignes.")
        self.play(FadeTransform(p3, p4), m.peindre(22, BLEU), FadeIn(m.op(22, "1")), run_time=0.4)
        cadre.move_to(m.case(10)); self.play(surl.animate.become(surligne(prog[6])), regs.maj(1, 23, ALERTE), run_time=0.4)
        cadre.move_to(m.case(12)); self.play(surl.animate.become(surligne(prog[7])), run_time=0.4)
        self.wait(2.0)
