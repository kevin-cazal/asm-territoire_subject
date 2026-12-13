# Partie 1, « Battre le bot 3 » : écrire sur le code du bot. La case reçoit 1 à la
# place de son ST ; quand le bot arrive dessus il plante ; pendant 20 cycles il
# ne peint rien, et tes cases restent ; puis il redémarre avec son code.
#
#   capture.py anim anim/corruption.py EcraserLeCodeAdverse -o img/outil-corruption.webp --fps 30
from manim import *
from commun import *


class EcraserLeCodeAdverse(Scene):
    def construct(self):
        self.next_section("le bot peint en boucle depuis la case 64")
        t = titre("Écraser le code du bot")
        m = Memoire()
        self.play(FadeIn(t), FadeIn(m), run_time=0.6)
        for i, txt in enumerate(["SET", "ST", "INC", "JMP"]):
            m.colorer(i, BLEU).op(i, txt)
            m.colorer(64 + i, ROUGE).op(64 + i, txt)
        for i in range(4, 20):
            m.colorer(i, BLEU)
        for i in range(68, 90):
            m.colorer(i, ROUGE)
        self.add(m.point(0), m.point(64))
        c1, c2 = m.cadre(1), m.cadre(65)
        self.add(c1, c2)
        p = phrase("Le bot tourne en boucle : ST, INC, JMP, et peint une case à chaque tour.")
        self.play(FadeIn(p))
        for k in range(2):
            for j, (a, pb) in enumerate(((65, 90 + k), (66, None), (67, None))):
                self.play(c2.animate.move_to(m.case(a)), run_time=0.25)
                if pb is not None:
                    self.play(m.peindre(pb, ROUGE), run_time=0.2)
        self.wait(0.4)

        self.next_section("ton programme écrit 1 sur son ST")
        p2 = phrase("Ton programme écrit ta couleur dans la case 65 : le ST du bot est remplacé par 1.", ALERTE)
        self.play(FadeTransform(p, p2), c1.animate.move_to(m.case(1)), run_time=0.5)
        jeton = code("1", 24, BLEU).move_to(m.case(1))
        self.add(jeton)
        self.play(jeton.animate.move_to(m.case(65)), run_time=1.0)
        self.play(FadeOut(m.ops[65]), FadeOut(jeton), m.peindre(65, BLEU), FadeIn(m.op(65, "1")), Flash(m.case(65), color=ALERTE), run_time=0.6)
        self.wait(0.6)

        self.next_section("le bot arrive sur la case 65 : planté")
        p3 = phrase("Le bot revient à la case 65 : 1 n'est pas une instruction, il plante.", ROUGE)
        self.play(FadeTransform(p2, p3), c2.animate.move_to(m.case(67)), run_time=0.4)
        self.play(c2.animate.move_to(m.case(65)).set_color(ROUGE), run_time=0.5)
        etat = texte("le bot est planté", 24, ROUGE).next_to(m, RIGHT, buff=0.35).shift(UP * 0.5)
        self.play(FadeIn(etat), run_time=0.4)
        self.wait(0.8)

        self.next_section("pendant 20 cycles, il ne peint rien")
        compte = ValueTracker(20)
        delai = always_redraw(lambda: texte(f"redémarre dans {int(compte.get_value())} cycles", 20, DOUX).next_to(etat, DOWN, buff=0.2, aligned_edge=LEFT))
        self.add(delai)
        p4 = phrase("Pendant 20 cycles il ne peint rien. Toi, tu continues : tes cases restent.")
        self.play(FadeTransform(p3, p4), run_time=0.4)
        def peindre_toi(mob):
            v = 20 - compte.get_value()
            for i in range(20, 20 + int(v * 1.2)):
                m.case(i).set_fill(BLEU, 1)
        m.cases.add_updater(peindre_toi)
        self.play(compte.animate.set_value(0), run_time=2.4, rate_func=linear)
        m.cases.remove_updater(peindre_toi)
        self.wait(0.3)

        self.next_section("il redémarre avec son code")
        self.play(FadeOut(delai), FadeOut(etat), run_time=0.3)
        m.retirer(65)
        self.play(m.peindre(65, ROUGE), FadeIn(m.op(65, "ST"), scale=0.5), c2.animate.move_to(m.case(64)).set_color(BLANC), run_time=0.7)
        p5 = phrase("Il redémarre avec son code d'origine. Écrase-le encore, et encore.")
        self.play(FadeTransform(p4, p5))
        self.wait(1.6)
