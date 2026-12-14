# Partie 1, « Découvrir l'arène » : la mémoire est une suite de 64 cases (les bases),
# numérotées de 0 à 63, pliée en 4 lignes ; après la 63 vient la 0 (les cases forment
# un cercle) ; une case contient un mot : un nombre, un opcode, un opérande. Une
# instruction occupe une case par mot. Le cadre saute de case en case.
#
#   capture.py anim anim/cases.py LaMemoire -o img/outil-memoire.webp --fps 30
from manim import *
from commun import *


class LaMemoire(Scene):
    def construct(self):
        self.next_section("64 cases, numérotées de 0 à 63")
        t = titre("La mémoire : 64 cases")
        m = Memoire(rows=4, cote=0.72, centre=DOWN * 0.4)
        self.play(FadeIn(t), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(c, scale=0.7) for c in m.cases], lag_ratio=0.006, run_time=2.0))
        nums = VGroup(*[m.numero(i) for i in range(64)])
        self.play(FadeIn(nums), run_time=0.6)
        p = phrase("Chaque case a un numéro : son adresse.")
        self.play(FadeIn(p))
        self.wait(1.2)

        self.next_section("une suite de cases, pliée en 4 lignes")
        cadre = m.cadre(13)
        self.add(cadre)
        p2 = phrase("Après la case 15 vient la case 16 : c'est une seule suite, pliée.")
        self.play(FadeTransform(p, p2), run_time=0.5)
        for i in range(14, 19):
            cadre.move_to(m.case(i))        # le cadre saute : il ne glisse pas
            self.wait(0.45)
        self.wait(0.6)

        self.next_section("après la 63, la 0 : les cases forment un cercle")
        p3 = phrase("Après la case 63 vient la case 0 : les cases forment un cercle.")
        self.play(FadeTransform(p2, p3), FadeOut(cadre), FadeOut(nums), run_time=0.5)
        grille = [c.get_center().copy() for c in m.cases]
        cercle = m.positions_cercle(rayon=2.45, centre=DOWN * 0.15)
        petit = 0.23 / m.cote
        self.play(*[m.case(i).animate.scale(petit).move_to(cercle[i]) for i in range(64)], run_time=1.8)
        reperes = VGroup(*[texte(str(i), 22, DOUX).move_to(cercle[i] + (cercle[i] - DOWN * 0.15) * 0.2) for i in (0, 16, 32, 48)])
        self.play(FadeIn(reperes), run_time=0.4)
        cadre = m.cadre(61)
        self.add(cadre)
        for i in (62, 63, 0, 1, 2):
            cadre.move_to(m.case(i))
            self.wait(0.5)
        self.wait(0.4)
        self.play(FadeOut(cadre), FadeOut(reperes), run_time=0.2)
        self.play(*[m.case(i).animate.scale(1 / petit).move_to(grille[i]) for i in range(64)], run_time=1.5)
        self.play(FadeIn(nums), run_time=0.3)
        self.wait(0.4)

        self.next_section("une case contient un mot : un nombre, un opcode, un opérande")
        self.play(FadeOut(nums), run_time=0.3)
        p4 = phrase("Une case contient un mot : un nombre, ou un mot de ton programme.")
        self.play(FadeTransform(p3, p4), run_time=0.5)
        for i, txt in ((40, "7"), (41, "0"), (42, "1")):
            self.play(FadeIn(m.op(i, txt), scale=0.5), run_time=0.35)
        for i, txt, coul in ((0, "SET", BLANC), (1, "@4", DOUX), (2, "r0", DOUX), (3, "STP", BLANC)):
            self.play(m.peindre(i, BLEU), FadeIn(m.op(i, txt, coul), scale=0.5), run_time=0.4)
        self.play(FadeIn(m.point(0)), run_time=0.3)
        self.wait(0.6)
        p5 = phrase("SET @4 r0 occupe trois cases, STP une : ton programme tient dans les cases 0 à 3.")
        self.play(FadeTransform(p4, p5))
        self.wait(1.5)
