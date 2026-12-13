# Partie 1, « Premier match : le bot 1 » : deux programmes dans la même mémoire,
# un cycle = une instruction pour chacun, à tour de rôle ; à la fin du match on
# compte les cases de chaque couleur. Une instruction occupe une case par mot.
#
#   capture.py anim anim/ordonnanceur.py LeMatch -o img/outil-match.webp --fps 30
from manim import *
from commun import *

TOI = ["boucle:", "ST r0 r1", "INC r1", "JMP boucle"]                                    # 7 cases
BOT = ["SET r2 #40", "boucle:", "ST r0 r1", "INC r1", "DEC r2", "JNZ boucle", "STP"]     # 13 cases


class LeMatch(Scene):
    def construct(self):
        self.next_section("deux programmes dans la même mémoire")
        t = titre("Le match : un cycle, une instruction chacun")
        m = Memoire()
        self.play(FadeIn(t), FadeIn(m), run_time=0.6)
        m.programme(0, TOI, BLEU)
        m.programme(64, BOT, ROUGE)
        self.add(m.point(0), m.point(64))
        lt = texte("toi", 24, BLEU).next_to(m.case(0), UP, buff=0.12).shift(LEFT * 0.1)
        lb = texte("le bot", 24, ROUGE).next_to(m.case(64), LEFT, buff=0.2)
        self.play(FadeIn(lt), FadeIn(lb), run_time=0.5)
        p = phrase("Ton programme part de la case 0, le bot de la case 64. Chaque mot occupe une case.")
        self.play(FadeIn(p))
        self.wait(1.0)

        self.next_section("cycle 1 : toi, puis le bot")
        cycle = ValueTracker(0)
        cpt = Compteur("cycle", cycle.get_value, chiffres=4, couleur=DOUX).scale(0.75).to_corner(UR, buff=0.5).shift(DOWN * 0.3)
        self.add(cpt)
        c1, c2 = m.cadre(0, BLANC), m.cadre(64, BLANC)
        self.add(c1, c2)
        p2 = phrase("Un cycle : ton programme exécute une instruction, puis le bot une. Le cadre saute d'un opcode à l'autre.")
        self.play(FadeTransform(p, p2), run_time=0.4)
        # (case de l'opcode, case peinte ou None) à chaque cycle
        plan_toi = [(0, 7), (3, None), (5, None), (0, 8), (3, None), (5, None), (0, 9), (3, None)]
        plan_bot = [(64, None), (67, 77), (70, None), (72, None), (74, None), (67, 78), (70, None), (72, None)]
        for k in range(8):
            a, pa = plan_toi[k]
            b, pb = plan_bot[k]
            self.play(c1.animate.move_to(m.case(a)), run_time=0.3)
            if pa is not None:
                self.play(m.peindre(pa, BLEU), run_time=0.25)
            self.play(c2.animate.move_to(m.case(b)), cycle.animate.set_value(k + 1), run_time=0.3)
            if pb is not None:
                self.play(m.peindre(pb, ROUGE), run_time=0.25)
            if k == 1:
                p3 = phrase("Cycle 2 : ST chacun, une case de chaque couleur.")
                self.play(FadeTransform(p2, p3), run_time=0.4)
                p2 = p3
        self.wait(0.6)

        self.next_section("2000 cycles : chacun peint de son côté")
        p4 = phrase("Le match dure 2000 cycles. Chacun peint à son rythme.")
        self.play(FadeTransform(p2, p4), FadeOut(c1), FadeOut(c2), run_time=0.4)
        def avancer(mob):
            c = cycle.get_value()
            for i in range(10, min(10 + int(c / 3), 60)):
                m.case(i).set_fill(BLEU, 1)
            for i in range(79, min(79 + int(c / 4), 117)):
                m.case(i).set_fill(ROUGE, 1)
        m.cases.add_updater(avancer)
        self.play(cycle.animate.set_value(2000), run_time=4.0, rate_func=linear)
        m.cases.remove_updater(avancer)
        self.wait(0.4)

        self.next_section("à la fin, on compte les cases")
        s1 = sum(1 for i in range(128) if m.case(i).get_fill_color().to_hex().lower() == BLEU.lower())
        s2 = sum(1 for i in range(128) if m.case(i).get_fill_color().to_hex().lower() == ROUGE.lower())
        score = VGroup(texte(f"toi : {s1} cases", 22, BLEU), texte(f"le bot : {s2} cases", 22, ROUGE)).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        score.next_to(m, RIGHT, buff=0.25)
        p5 = phrase("Fin du match : la couleur qui a le plus de cases gagne.")
        self.play(FadeTransform(p4, p5), FadeIn(score), run_time=0.6)
        self.wait(1.8)
