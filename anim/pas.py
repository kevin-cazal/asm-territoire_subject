# Partie 2, « Parcours par pas » : ADD r1 #2 fait avancer le pointeur de deux cases ;
# une case sur deux, puis une sur trois.
#
#   capture.py anim anim/pas.py ParcoursParPas -o img/outil-pas.webp --fps 30
from manim import *
from commun import *

# Le code de l'étape n'est pas montré : seule l'instruction nouvelle, ADD r1 #2, est à l'écran.


class ParcoursParPas(Scene):
    def construct(self):
        self.next_section("ADD r1 #2 : le pointeur avance de deux cases")
        t = titre("Parcours par pas")
        prog = bloc_code(["ADD r1 #2"], 30).move_to(LEFT * 4.8 + UP * 1.9)
        regs = Registres([1, 8, 0, 0]).scale(0.85).move_to(RIGHT * 4.8 + UP * 1.9)
        m = Memoire(rows=4, cote=0.62, centre=DOWN * 1.0)
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(regs), run_time=0.6)
        for i in range(8):
            m.colorer(i, BLEU)
        code_et = texte("ton code", 18, DOUX).next_to(m.case(0), UP, buff=0.08, aligned_edge=LEFT)
        self.add(m.point(0), code_et)
        cadre = m.cadre(8, ALERTE)
        self.add(cadre)
        p = phrase("r1 part de 8, la première case libre. ST r0 r1 peint la case r1, puis ADD r1 #2 : r1 saute une case.")
        self.play(FadeIn(p))
        surl = surligne(prog[0])
        r1 = 8
        for k in range(6):
            self.play(m.peindre(r1, BLEU), FadeIn(m.op(r1, "1")), run_time=0.3)
            r1 += 2
            self.play(FadeIn(surl), regs.maj(1, r1, ALERTE), run_time=0.3)
            cadre.move_to(m.case(r1))
            self.play(FadeOut(surl), run_time=0.15)
        self.wait(0.6)

        self.next_section("une case sur deux")
        p2 = phrase("Une case sur deux : le pointeur couvre deux fois plus de terrain, avec deux fois moins de cases.")
        self.play(FadeTransform(p, p2), run_time=0.4)
        for k in range(10):
            m.colorer(r1, BLEU).op(r1, "1")
            r1 += 2
            self.wait(0.12)
        self.play(regs.maj(1, r1, ALERTE), run_time=0.3)
        self.wait(1.0)

        self.next_section("ADD r1 #3 : une case sur trois")
        prog3 = bloc_code(["ADD r1 #3"], 30).move_to(prog)
        p3 = phrase("ADD r1 #3 : une case sur trois. Compare les deux programmes contre le même bot : qui a le plus de cases ?")
        self.play(FadeTransform(p2, p3), FadeTransform(prog, prog3), run_time=0.5)
        for i in range(8, 64):
            m.colorer(i, CASE); m.retirer(i)
        r1 = 8
        cadre.move_to(m.case(8))
        self.play(regs.maj(1, 8, ALERTE), run_time=0.3)
        for k in range(14):
            m.colorer(r1, BLEU).op(r1, "1")
            r1 += 3
            cadre.move_to(m.case(r1 % 64))
            self.wait(0.14)
        self.play(regs.maj(1, r1, ALERTE), run_time=0.3)
        self.wait(1.6)
