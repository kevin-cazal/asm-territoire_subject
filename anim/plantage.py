# Partie 1, « Le programme qui s'écrase lui-même » : la boucle fait le tour des
# 64 cases, revient sur la case 0 et écrase son propre code (son ST) ; le programme
# plante, puis redémarre 20 cycles plus tard avec son code d'origine.
#
#   capture.py anim anim/plantage.py LeProgrammeQuiSEcrase -o img/outil-plantage.webp --fps 30
from manim import *
from commun import *

LIGNES = ["boucle:", "  ST r0 r1", "  INC r1", "  JMP boucle"]


class LeProgrammeQuiSEcrase(Scene):
    def construct(self):
        self.next_section("la boucle fait le tour de la mémoire")
        t = titre("Le programme qui s'écrase lui-même")
        prog = bloc_code(LIGNES, 22).move_to(LEFT * 5.2 + UP * 1.9)
        r1 = ValueTracker(7)
        regs = Registres([1, 7, 0, 0]).scale(0.8).move_to(RIGHT * 5.2 + UP * 1.9)
        m = Memoire(rows=4, cote=0.58, centre=LEFT * 0.7 + DOWN * 1.1)
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(regs), run_time=0.6)
        m.programme(0, LIGNES)
        pt = m.point(0)
        self.add(pt)
        cadre = m.cadre(0)
        self.add(cadre)
        p = phrase("La boucle peint une case après l'autre, jusqu'à la case 63.")
        self.play(FadeIn(p))
        def suivre(mob):
            v = int(r1.get_value())
            for i in range(7, min(v, 64)):
                m.case(i).set_fill(BLEU, 1)
        m.cases.add_updater(suivre)
        self.play(r1.animate.set_value(63), run_time=3.5, rate_func=linear)
        m.cases.remove_updater(suivre)
        self.play(regs.maj(1, 63, ALERTE), m.peindre(63, BLEU), run_time=0.4)
        cadre.move_to(m.case(0))
        self.wait(0.6)

        self.next_section("r1 vaut 64 : c'est la case 0, ton code")
        p2 = phrase("INC r1 : r1 vaut 64. Après la 63 vient la 0 : c'est ton code.", ALERTE)
        cadre.move_to(m.case(3))
        self.play(FadeTransform(p, p2), regs.maj(1, 64, ROUGE), run_time=0.7)
        cadre.move_to(m.case(5)); self.wait(0.3)
        cadre.move_to(m.case(0)); self.wait(0.3)
        self.play(FadeOut(m.ops[0]), FadeIn(m.op(0, "1")), Flash(m.case(0), color=ALERTE), run_time=0.6)
        p3 = phrase("ST écrit 1 dans la case 0 : le mot ST lui-même est perdu.", ALERTE)
        self.play(FadeTransform(p2, p3), run_time=0.5)
        cadre.move_to(m.case(3))
        self.play(regs.maj(1, 65, ROUGE), run_time=0.3)
        cadre.move_to(m.case(5)); self.wait(0.4)

        self.next_section("planté : la case 0 contient 1, pas une instruction")
        cadre.move_to(m.case(0))
        self.play(cadre.animate.set_color(ROUGE), run_time=0.5)
        etat = texte("planté", 30, ROUGE).next_to(regs, DOWN, buff=0.4)
        p4 = phrase("JMP boucle revient sur la case 0 : elle contient 1, pas une instruction. Planté.", ROUGE)
        self.play(FadeTransform(p3, p4), FadeIn(etat), run_time=0.6)
        self.wait(1.0)

        self.next_section("redémarrage : le code revient, 20 cycles plus tard")
        compte = ValueTracker(20)
        delai = always_redraw(lambda: texte(f"redémarre dans {int(compte.get_value())} cycles", 22, DOUX).next_to(etat, DOWN, buff=0.2))
        self.add(delai)
        p5 = phrase("Pendant 20 cycles il ne fait rien. Puis son code est reposé au départ, r1 vaut 7 de nouveau.")
        self.play(FadeTransform(p4, p5), run_time=0.4)
        self.play(compte.animate.set_value(0), run_time=2.0, rate_func=linear)
        self.play(FadeOut(delai), FadeOut(etat), run_time=0.3)
        m.retirer(0)
        cadre.move_to(m.case(0))
        self.play(FadeIn(m.op(0, "ST"), scale=0.5), regs.maj(1, 7, ALERTE), cadre.animate.set_color(BLANC), run_time=0.8)
        p6 = phrase("Un programme qui fait le tour de la mémoire écrase son propre code.")
        self.play(FadeTransform(p5, p6))
        self.wait(1.5)
