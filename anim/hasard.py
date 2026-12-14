# Partie 2, « Parcours au hasard » : SYS random donne une adresse dans r3, le pointeur
# saute n'importe où ; le bot ne sait pas où écraser.
#
#   capture.py anim anim/hasard.py ParcoursAuHasard -o img/outil-hasard.webp --fps 30
from manim import *
from commun import *

CODE = ["boucle:", "  SYS random", "  ST r0 r3", "  JMP boucle"]     # 2 + 3 + 2 = 7 cases
TIRAGES = [37, 12, 58, 5, 44, 29, 61, 18]


class ParcoursAuHasard(Scene):
    def construct(self):
        self.next_section("SYS random : une adresse au hasard dans r3")
        t = titre("Parcours au hasard")
        prog = bloc_code(CODE, 26).move_to(LEFT * 4.8 + UP * 1.9)
        regs = Registres([1, 7, 0, 0]).scale(0.85).move_to(RIGHT * 4.8 + UP * 1.9)
        m = Memoire(rows=4, cote=0.62, centre=DOWN * 1.0)
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(regs), run_time=0.6)
        m.programme(0, CODE)
        self.add(m.point(0))
        cadre = m.cadre(0)
        self.add(cadre)
        surl = surligne(prog[1])
        self.add(surl)
        p = phrase("SYS random : quatre cycles de blocage, puis r3 reçoit une adresse au hasard.")
        self.play(FadeIn(p))
        reste = ValueTracker(4)
        anneau = always_redraw(lambda: Arc(radius=0.19, start_angle=PI / 2, angle=-TAU * max(0, reste.get_value()) / 4,
                                           color=ALERTE, stroke_width=4).move_arc_center_to(cadre.get_center()))
        self.add(anneau)
        for k, tirage in enumerate(TIRAGES):
            reste.set_value(4)
            cadre.move_to(m.case(0))
            self.play(surl.animate.become(surligne(prog[1])), reste.animate.set_value(0), run_time=0.8 if k < 2 else 0.4, rate_func=linear)
            self.play(regs.maj(3, tirage, ALERTE), run_time=0.3 if k < 2 else 0.15)
            cadre.move_to(m.case(2))
            self.play(surl.animate.become(surligne(prog[2])), m.peindre(tirage, BLEU), FadeIn(m.op(tirage, "1")), Flash(m.case(tirage), color=BLEU), run_time=0.4 if k < 2 else 0.2)
            cadre.move_to(m.case(5))
            self.play(surl.animate.become(surligne(prog[3])), run_time=0.15)
            if k == 1:
                self.next_section("ST r0 r1 : la case tirée prend ta couleur")
                p2 = phrase("ST r0 r3 : la case tirée prend ta couleur. À chaque tour, une case ailleurs.")
                self.play(FadeTransform(p, p2), run_time=0.4)
                p = p2
        self.remove(anneau)
        self.wait(0.5)

        self.next_section("le bot ne sait pas où écraser")
        p3 = phrase("Tes cases sont dispersées : le bot n'a pas de ligne à écraser. Mais chaque case coûte six cycles au lieu de trois.")
        self.play(FadeTransform(p, p3), run_time=0.5)
        self.wait(2.0)
