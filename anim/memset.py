# Partie 2, « Remplissage » : SYS memset écrit r0 dans r2 cases à partir de r1, deux
# cases par cycle, pendant que le programme est bloqué ; la bande passe la fin d'une
# ligne de la grille : la mémoire est une ligne.
#
#   capture.py anim anim/memset.py UnRemplissage -o img/outil-memset.webp --fps 30
from manim import *
from commun import *

CODE = ["SET r1 #20", "SET r2 #20", "SYS memset", "STP"]      # 3 + 3 + 2 + 1 = 9 cases


class UnRemplissage(Scene):
    def construct(self):
        self.next_section("SET r1 #20, SET r2 #20 : où, et combien")
        t = titre("Remplissage : une bande d'un coup")
        prog = bloc_code(CODE, 26).move_to(LEFT * 5.0 + UP * 1.9)
        regs = Registres([1, 9, 0, 0], libelles=("couleur", "taille", "départ", "")).scale(0.8).move_to(RIGHT * 5.0 + UP * 1.9)
        m = Memoire(rows=4, cote=0.62, centre=DOWN * 1.0)
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(regs), run_time=0.6)
        m.programme(0, CODE, BLEU)
        self.add(m.point(0))
        c1 = m.cadre(0)
        self.add(c1)
        surl = surligne(prog[0])
        self.play(Create(surl), run_time=0.4)
        p = phrase("r1 : l'adresse de départ de la bande, 20. r2 : combien de cases, 20. r0 : ce qui est écrit, ta couleur.")
        self.play(FadeIn(p), regs.maj(1, 20, ALERTE), run_time=0.5)
        self.play(surl.animate.become(surligne(prog[1])), c1.animate.move_to(m.case(3)), regs.maj(2, 20, ALERTE), run_time=0.5)
        cadre_cible = m.cadre(20, ALERTE)
        self.play(Create(cadre_cible), run_time=0.4)
        self.wait(0.6)

        self.next_section("SYS memset : bloqué, deux cases par cycle")
        p2 = phrase("SYS memset : le programme est bloqué 11 cycles. La machine écrit deux cases par cycle.", ALERTE)
        self.play(FadeTransform(p, p2), surl.animate.become(surligne(prog[2])), c1.animate.move_to(m.case(6)).set_color(DOUX), run_time=0.5)
        reste = ValueTracker(11)
        anneau = always_redraw(lambda: Arc(radius=0.2, start_angle=PI / 2, angle=-TAU * reste.get_value() / 11,
                                           color=ALERTE, stroke_width=4).move_arc_center_to(m.case(6).get_center()))
        self.add(anneau)
        self.remove(cadre_cible)
        for k in range(10):
            self.play(m.peindre(20 + 2 * k, BLEU), m.peindre(21 + 2 * k, BLEU), reste.animate.set_value(10 - k), run_time=0.3)
        self.play(reste.animate.set_value(0), run_time=0.3)
        self.remove(anneau)
        self.wait(0.4)

        self.next_section("la bande passe la fin de la ligne : la mémoire est une ligne")
        p3 = phrase("De la case 20 à la case 39 : la bande change de ligne sur la grille. La mémoire est une ligne, même dessinée en grille.")
        fleche = Arrow(m.case(31).get_right() + RIGHT * 0.1, m.case(32).get_left() + LEFT * 0.1, color=ALERTE, buff=0, path_arc=1.5, stroke_width=4)
        self.play(FadeTransform(p2, p3), Create(fleche), run_time=0.7)
        self.wait(1.0)

        self.next_section("STP : 20 cases en 11 cycles")
        p4 = phrase("STP. Vingt cases en onze cycles : une boucle en aurait mis quatre-vingts.")
        self.play(FadeTransform(p3, p4), FadeOut(fleche), surl.animate.become(surligne(prog[3])), c1.animate.move_to(m.case(8)).set_color(BLANC), run_time=0.5)
        self.wait(1.6)
