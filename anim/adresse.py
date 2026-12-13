# Partie 1, « Peindre une case » (étape de modelage : la ligne est donnée).
# SET @2 r0 : @2 est la deuxième case après le départ ; r0 contient ta couleur ;
# la case 2 reçoit 1 et devient bleue. Une mauvaise adresse (@1) écrase ton STP.
#
#   capture.py anim anim/adresse.py LAdresse -o img/outil-adresse.webp --fps 30
from manim import *
from commun import *


class LAdresse(Scene):
    def construct(self):
        self.next_section("ton code occupe les cases 0 et 1")
        t = titre("Écrire à une adresse")
        prog = bloc_code(["SET @2 r0", "STP"], 30).move_to(LEFT * 4.3 + UP * 1.6)
        regs = Registres([1, 2, 0, 0]).scale(0.9).move_to(RIGHT * 4.4 + UP * 1.5)
        m = Memoire(cols=16, rows=1, cote=0.78, centre=DOWN * 0.9)
        self.play(FadeIn(t), FadeIn(m), run_time=0.6)
        nums = VGroup(*[m.numero(i) for i in range(16)])
        self.play(FadeIn(nums), run_time=0.4)
        self.play(Write(prog), run_time=1.0)
        self.play(m.peindre(0, BLEU), m.peindre(1, BLEU), FadeIn(m.op(0, "SET")), FadeIn(m.op(1, "STP")), run_time=0.7)
        pt = m.point(0)
        self.play(FadeIn(pt, scale=2), run_time=0.4)
        p = phrase("Ton code occupe les cases 0 et 1. Le point marque le départ.")
        self.play(FadeIn(p))
        self.wait(1.2)

        self.next_section("@2 : la deuxième case après le départ")
        surl = surligne(prog[0][3:5])
        self.play(Create(surl), run_time=0.4)
        fleche = Arrow(m.case(0).get_top() + UP * 0.05, m.case(2).get_top() + UP * 0.05, color=ALERTE, buff=0,
                       stroke_width=4, max_tip_length_to_length_ratio=0.15, path_arc=-1.2)
        et = code("@2", 26, ALERTE).next_to(m.case(2), UP, buff=0.55)
        p2 = phrase("@2 : on compte deux cases depuis le départ.")
        self.play(FadeTransform(p, p2), Create(fleche), FadeIn(et), run_time=0.8)
        cadre = m.cadre(2, ALERTE)
        self.play(Create(cadre), run_time=0.4)
        self.wait(0.8)

        self.next_section("r0 contient ta couleur")
        self.play(FadeOut(surl), run_time=0.2)
        surl2 = surligne(prog[0][5:7])
        self.play(Create(surl2), Indicate(regs.vals[0], color=BLEU), run_time=0.8)
        self.play(FadeIn(regs), run_time=0.5)
        self.play(Indicate(regs.vals[0], color=BLEU, scale_factor=1.6), run_time=0.8)
        p3 = phrase("r0 contient 1 : ta couleur. SET copie r0 dans la case 2. r1 vaut 2 : la taille de ton code.")
        self.play(FadeTransform(p2, p3))
        jeton = code("1", 30, BLEU).move_to(regs.vals[0])
        self.add(jeton)
        self.play(jeton.animate.move_to(m.case(2)), run_time=1.0)
        self.play(m.peindre(2, BLEU), FadeOut(jeton), FadeIn(m.op(2, "1")), run_time=0.5)
        self.wait(1.0)

        self.next_section("@1 : c'est ton STP, il est écrasé")
        self.play(FadeOut(surl2), FadeOut(cadre), FadeOut(fleche), FadeOut(et), run_time=0.3)
        prog1 = bloc_code(["SET @1 r0", "STP"], 30).move_to(prog)
        self.play(FadeTransform(prog, prog1), run_time=0.5)
        fleche1 = Arrow(m.case(0).get_top() + UP * 0.05, m.case(1).get_top() + UP * 0.05, color=ROUGE, buff=0,
                        stroke_width=4, max_tip_length_to_length_ratio=0.3, path_arc=-1.2)
        p4 = phrase("@1 : la case 1, c'est ton STP. Il est remplacé par 1.", ALERTE)
        self.play(FadeTransform(p3, p4), Create(fleche1), run_time=0.7)
        self.play(FadeOut(m.ops[1]), FadeIn(m.op(1, "1")), run_time=0.5)
        cadre1 = m.cadre(1)
        self.play(Create(cadre1), run_time=0.4)
        plante = texte("planté : 1 n'est pas une instruction", 24, ROUGE).next_to(m, DOWN, buff=0.35)
        self.play(FadeIn(plante), cadre1.animate.set_color(ROUGE), run_time=0.6)
        self.wait(1.2)

        self.next_section("SET @2 r0 : la case 2 reçoit ta couleur")
        self.play(FadeOut(plante), FadeOut(cadre1), FadeOut(fleche1), run_time=0.3)
        self.play(FadeTransform(prog1, prog.copy().move_to(prog1)), FadeIn(m.op(1, "STP")), run_time=0.5)
        p5 = phrase("SET @2 r0 : la case 2 reçoit ta couleur, ton code reste entier.")
        self.play(FadeTransform(p4, p5))
        self.wait(1.5)
