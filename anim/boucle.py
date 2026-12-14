# Partie 1, « La boucle qui peint » (étape de modelage : la boucle est donnée).
# r0 contient la couleur ; r1 contient au départ la taille du programme en cases (7 : une
# case par mot), donc la première case libre : c'est le pointeur de la boucle.
# ST r0 r1 peint la case r1 ; INC r1 ; JMP boucle recommence.
#
#   capture.py anim anim/boucle.py LaBoucleQuiPeint -o img/outil-boucle.webp --fps 30
from manim import *
from commun import *

LIGNES = ["boucle:", "  ST r0 r1", "  INC r1", "  JMP boucle"]


class LaBoucleQuiPeint(Scene):
    def construct(self):
        self.next_section("r0 : ta couleur ; r1 : la taille de ton programme, la première case libre")
        t = titre("La boucle qui peint")
        prog = bloc_code(LIGNES, 28).move_to(LEFT * 4.6 + UP * 1.4)
        regs = Registres([1, 7, 0, 0]).scale(0.95).move_to(RIGHT * 4.4 + UP * 1.4)
        m = Memoire(cols=16, rows=1, cote=0.78, centre=DOWN * 1.1)
        self.play(FadeIn(t), FadeIn(m), FadeIn(VGroup(*[m.numero(i) for i in range(16)])), run_time=0.6)
        m.programme(0, LIGNES)
        self.add(m.point(0))
        self.play(Write(prog), FadeIn(regs), run_time=1.0)
        self.play(Indicate(regs.vals[0], color=BLEU), run_time=0.6)
        p = phrase("r0 contient ta couleur, 1. r1 contient 7 : la taille de ton programme en cases, donc la première case libre.")
        self.play(FadeIn(p), Indicate(regs.vals[1], color=ALERTE), run_time=0.8)
        cadre = m.cadre(7, ALERTE)
        self.add(cadre)
        self.wait(1.0)

        self.next_section("ST r0 r1 : peint la case r1")
        surl = surligne(prog[1])
        p2 = phrase("ST r0 r1 : ta couleur est écrite à l'adresse r1, la case 7.")
        self.play(FadeTransform(p, p2), Create(surl), run_time=0.5)
        self.play(m.peindre(7, BLEU), FadeIn(m.op(7, "1")), run_time=0.5)
        self.wait(0.6)

        self.next_section("INC r1 : l'adresse avance de 1")
        p3 = phrase("INC r1 : r1 passe à 8, la prochaine case.")
        self.play(FadeTransform(p2, p3), surl.animate.become(surligne(prog[2])), run_time=0.4)
        self.play(regs.maj(1, 8, ALERTE), run_time=0.5)
        cadre.move_to(m.case(8))
        self.wait(0.5)

        self.next_section("JMP boucle : on recommence")
        p4 = phrase("JMP boucle : le programme repart à l'étiquette boucle.")
        self.play(FadeTransform(p3, p4), surl.animate.become(surligne(prog[3])), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[0])), run_time=0.5)
        self.wait(0.4)

        self.next_section("une ligne qui avance toute seule")
        p5 = phrase("À chaque tour, une case de plus : la ligne avance.")
        self.play(FadeTransform(p4, p5), run_time=0.4)
        for i in range(8, 15):
            self.play(surl.animate.become(surligne(prog[1])), m.peindre(i, BLEU), FadeIn(m.op(i, "1")), run_time=0.25)
            self.play(surl.animate.become(surligne(prog[2])), regs.maj(1, i + 1, ALERTE), run_time=0.25)
            cadre.move_to(m.case(i + 1))
            self.play(surl.animate.become(surligne(prog[3])), run_time=0.12)
            self.play(surl.animate.become(surligne(prog[0])), run_time=0.12)
        self.wait(1.5)
