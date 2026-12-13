# Partie 1, « Découvrir l'arène » : la mémoire est une suite de 128 cases,
# numérotées de 0 à 127, pliée en 8 lignes ; après la 127 vient la 0 ; une case
# contient un nombre ou une instruction.
#
#   capture.py anim anim/cases.py LaMemoire -o img/outil-memoire.webp --fps 30
from manim import *
from commun import *


class LaMemoire(Scene):
    def construct(self):
        self.next_section("128 cases, numérotées de 0 à 127")
        t = titre("La mémoire : 128 cases")
        m = Memoire(cote=0.6, centre=DOWN * 0.4)
        self.play(FadeIn(t), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in m.cases], lag_ratio=0.004, run_time=2.2))
        nums = VGroup(*[m.numero(i) for i in (0, 1, 2, 15, 16, 31, 32, 127)])
        self.play(FadeIn(nums), run_time=0.6)
        p = phrase("Chaque case a un numéro : son adresse.")
        self.play(FadeIn(p))
        self.wait(1.2)

        self.next_section("une suite de cases, pliée en 8 lignes")
        cadre = m.cadre(13)
        self.add(cadre)
        p2 = phrase("Après la case 15 vient la case 16 : c'est une seule suite, pliée.")
        self.play(FadeTransform(p, p2), run_time=0.5)
        for i in range(14, 19):
            self.play(cadre.animate.move_to(m.case(i)), run_time=0.45)
        self.wait(0.8)

        self.next_section("après la 127, la 0 : la mémoire est circulaire")
        p3 = phrase("Après la case 127 vient la case 0 : la mémoire est circulaire.")
        self.play(FadeTransform(p2, p3), cadre.animate.move_to(m.case(125)), run_time=0.6)
        for i in (126, 127, 0, 1):
            self.play(cadre.animate.move_to(m.case(i)), run_time=0.5)
        self.wait(0.8)

        self.next_section("une case contient un nombre ou une instruction")
        self.play(FadeOut(cadre), FadeOut(nums), run_time=0.3)
        p4 = phrase("Une case contient un nombre, ou une instruction de ton programme.")
        self.play(FadeTransform(p3, p4), run_time=0.5)
        for i, txt in ((40, "7"), (41, "0"), (42, "1")):
            self.play(FadeIn(m.op(i, txt), scale=0.5), run_time=0.35)
        for i, txt in ((0, "SET"), (1, "STP")):
            self.play(m.peindre(i, BLEU), FadeIn(m.op(i, txt), scale=0.5), run_time=0.45)
        self.play(FadeIn(m.point(0)), run_time=0.3)
        self.wait(0.6)
        p5 = phrase("Ton programme est posé dans les cases 0 et 1, dans ta couleur.")
        self.play(FadeTransform(p4, p5))
        self.wait(1.5)
