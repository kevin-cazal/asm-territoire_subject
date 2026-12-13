# Partie 1, « Battre le bot 3 » : écrire sur le code du bot. La case de son ST reçoit 1
# à la place de l'opcode ; quand le bot arrive dessus il plante ; pendant 20 cycles il ne
# peint rien, et tes cases restent ; puis il redémarre avec son code.
#
#   capture.py anim anim/corruption.py EcraserLeCodeAdverse -o img/outil-corruption.webp --fps 30
from manim import *
from commun import *

BOUCLE = ["boucle:", "ST r0 r1", "INC r1", "JMP boucle"]     # 7 cases : ST r0 r1 | INC r1 | JMP -5


class EcraserLeCodeAdverse(Scene):
    def construct(self):
        self.next_section("le bot peint en boucle depuis la case 64")
        t = titre("Écraser le code du bot")
        m = Memoire()
        self.play(FadeIn(t), FadeIn(m), run_time=0.6)
        m.programme(0, BOUCLE, BLEU)
        m.programme(64, BOUCLE, ROUGE)
        for i in range(7, 22):
            m.colorer(i, BLEU)
        for i in range(71, 92):
            m.colorer(i, ROUGE)
        self.add(m.point(0), m.point(64))
        c1, c2 = m.cadre(0), m.cadre(64)
        self.add(c1, c2)
        p = phrase("Le bot tourne en boucle : ST, INC, JMP, et peint une case à chaque tour.")
        self.play(FadeIn(p))
        for k in range(2):
            for a, pb in ((64, 92 + k), (67, None), (69, None)):
                self.play(c2.animate.move_to(m.case(a)), run_time=0.25)
                if pb is not None:
                    self.play(m.peindre(pb, ROUGE), run_time=0.2)
        self.wait(0.4)

        self.next_section("ton programme écrit 1 sur son ST")
        p2 = phrase("Ton programme écrit ta couleur dans la case 64 : le mot ST du bot est remplacé par 1.", ALERTE)
        self.play(FadeTransform(p, p2), c1.animate.move_to(m.case(0)), run_time=0.5)
        jeton = code("1", 24, BLEU).move_to(m.case(0))
        self.add(jeton)
        self.play(jeton.animate.move_to(m.case(64)), run_time=1.0)
        self.play(FadeOut(m.ops[64]), FadeOut(jeton), m.peindre(64, BLEU), FadeIn(m.op(64, "1")), Flash(m.case(64), color=ALERTE), run_time=0.6)
        self.wait(0.6)

        self.next_section("le bot revient sur la case 64 : planté")
        p3 = phrase("JMP boucle ramène le bot sur la case 64 : 1 n'est pas une instruction, il plante.", ROUGE)
        self.play(FadeTransform(p2, p3), c2.animate.move_to(m.case(69)), run_time=0.4)
        self.play(c2.animate.move_to(m.case(64)).set_color(ROUGE), run_time=0.5)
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
            for i in range(22, 22 + int(v * 1.2)):
                m.case(i).set_fill(BLEU, 1)
        m.cases.add_updater(peindre_toi)
        self.play(compte.animate.set_value(0), run_time=2.4, rate_func=linear)
        m.cases.remove_updater(peindre_toi)
        self.wait(0.3)

        self.next_section("il redémarre avec son code")
        self.play(FadeOut(delai), FadeOut(etat), run_time=0.3)
        m.retirer(64)
        self.play(m.peindre(64, ROUGE), FadeIn(m.op(64, "ST"), scale=0.5), c2.animate.move_to(m.case(64)).set_color(BLANC), run_time=0.7)
        p5 = phrase("Il redémarre avec son code d'origine. Écrase-le encore, et encore.")
        self.play(FadeTransform(p4, p5))
        self.wait(1.6)
