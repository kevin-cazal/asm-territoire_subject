# Partie 2, « Murs » : une case mur refuse l'écriture et fait planter le programme ;
# le pointeur doit sauter par-dessus.
#
#   capture.py anim anim/murs.py LesMurs -o img/outil-murs.webp --fps 30
from manim import *
from commun import *

CODE = ["boucle:", "  ST r0 r1", "  INC r1", "  JMP boucle"]
MURS = list(range(18, 24))


class LesMurs(Scene):
    def construct(self):
        self.next_section("des cases où personne n'écrit")
        t = titre("Les murs")
        prog = bloc_code(CODE, 26).move_to(LEFT * 4.8 + UP * 1.9)
        regs = Registres([1, 7, 0, 0]).scale(0.85).move_to(RIGHT * 4.8 + UP * 1.9)
        m = Memoire(rows=4, cote=0.62, centre=DOWN * 1.0)
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(regs), run_time=0.6)
        hachures = VGroup()
        for i in MURS:
            m.case(i).set_fill("#0b0c12", 1)
            for d in (-0.2, 0.0, 0.2):
                hachures.add(Line(m.case(i).get_corner(DL) + RIGHT * (0.3 + d), m.case(i).get_corner(UR) + LEFT * (0.3 - d), stroke_width=1.5, stroke_color=DOUX, stroke_opacity=0.5))
        self.play(FadeIn(hachures), run_time=0.6)
        p = phrase("La carte « les couloirs » a des murs, hachurés : des cases où personne ne peut écrire.")
        self.play(FadeIn(p))
        m.programme(0, CODE)
        self.add(m.point(0))
        cadre = m.cadre(0)
        self.add(cadre)
        self.wait(1.0)

        self.next_section("écrire dans un mur : planté")
        p2 = phrase("La boucle peint 7, 8, … 17. Puis ST r0 r1 veut écrire dans la case 18 : un mur.")
        self.play(FadeTransform(p, p2), run_time=0.4)
        for i in range(7, 18):
            m.colorer(i, BLEU).op(i, "1")
            self.wait(0.1)
        cadre.move_to(m.case(0))
        self.play(regs.maj(1, 18, ALERTE), run_time=0.4)
        self.wait(0.6)
        self.play(Flash(m.case(18), color=ROUGE), cadre.animate.set_color(ROUGE), run_time=0.6)
        plante = texte("planté : la case 18 est un mur", 24, ROUGE).next_to(m, DOWN, buff=0.25)
        self.play(FadeIn(plante), run_time=0.4)
        self.wait(1.2)

        self.next_section("sauter par-dessus : ADD r1 #7 quand r1 vaut 18")
        p3 = phrase("Pour passer : quand r1 arrive à 18, ADD r1 #7 l'amène à 25, de l'autre côté du mur.")
        self.play(FadeTransform(p2, p3), FadeOut(plante), cadre.animate.set_color(BLANC), run_time=0.5)
        fleche = Arrow(m.case(17).get_top() + UP * 0.05, m.case(25).get_top() + UP * 0.05, color=ALERTE, buff=0, path_arc=-1.2, stroke_width=4)
        self.play(Create(fleche), regs.maj(1, 25, ALERTE), run_time=0.8)
        for i in range(25, 40):
            m.colorer(i, BLEU).op(i, "1")
            self.wait(0.1)
        self.play(regs.maj(1, 40, ALERTE), run_time=0.3)
        self.wait(0.4)
        p4 = phrase("La ligne s'interrompt au mur et reprend après : zéro plantage. Lis la grille avant de lancer : les murs ne bougent pas.")
        self.play(FadeTransform(p3, p4), FadeOut(fleche))
        self.wait(1.8)
