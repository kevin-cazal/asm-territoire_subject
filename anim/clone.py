# Partie 2, « Clone » : SYS fork crée un deuxième programme qui exécute le même code à
# partir de l'instruction suivante ; r3 vaut 1 dans l'original et 0 dans le clone, et
# c'est ce qui sépare leurs chemins.
#
#   capture.py anim anim/clone.py UnClone -o img/outil-clone.webp --fps 30
from manim import *
from commun import *

CODE = ["SYS fork", "CMP r3 #0", "JZ clone", "ST r0 r1", "STP", "clone:", "SET r1 #40", "ST r0 r1", "STP"]
# cases : SYS fork 0-1 | CMP r3 #0 2-4 | JZ clone 5-6 | ST r0 r1 7-9 | STP 10 | SET r1 #40 11-13 | ST r0 r1 14-16 | STP 17


class UnClone(Scene):
    def construct(self):
        self.next_section("SYS fork : la machine fabrique un clone")
        t = titre("Un clone : deux programmes, un seul code")
        prog = bloc_code(CODE, 22).move_to(LEFT * 5.2 + UP * 1.4)
        ro = Registres([1, 18, 0, 0], nom="original", couleur=BLEU, libelles=("", "", "", "")).scale(0.75).move_to(RIGHT * 4.0 + UP * 2.3)
        rc = Registres([1, 18, 0, 0], nom="clone", couleur=BLEU, libelles=("", "", "", "")).scale(0.75).move_to(RIGHT * 6.0 + UP * 2.3).set_opacity(0)
        m = Memoire(cote=0.46, centre=DOWN * 1.2)
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(ro), run_time=0.6)
        m.programme(0, CODE, BLEU)
        self.add(m.point(0), rc)
        c1 = m.cadre(0)
        self.add(c1)
        surl = surligne(prog[0])
        self.play(Create(surl), run_time=0.4)
        p = phrase("SYS fork : ton programme demande un clone. Blocage : 20 cycles, le plus long des appels.")
        self.play(FadeIn(p))
        reste = ValueTracker(20)
        anneau = always_redraw(lambda: Arc(radius=0.16, start_angle=PI / 2, angle=-TAU * reste.get_value() / 20,
                                           color=ALERTE, stroke_width=4).move_arc_center_to(m.case(0).get_center()))
        self.add(anneau)
        self.play(reste.animate.set_value(0), run_time=2.0, rate_func=linear)
        self.remove(anneau)
        self.wait(0.3)

        self.next_section("le clone apparaît sur l'instruction qui suit")
        c2 = m.cadre(2).set_stroke(opacity=1)
        c2.set_style(stroke_width=3)
        c2_dash = DashedVMobject(c2, num_dashes=12)
        p2 = phrase("Un deuxième programme de ta couleur, le même code, à partir de l'instruction qui suit SYS fork.")
        self.play(FadeTransform(p, p2), c1.animate.move_to(m.case(2)), FadeIn(c2_dash, scale=2), rc.animate.set_opacity(1), Flash(m.case(2), color=BLEU), run_time=0.8)
        self.wait(0.6)

        self.next_section("r3 vaut 1 dans l'original, 0 dans le clone")
        p3 = phrase("r3 vaut 1 dans l'original et 0 dans le clone : c'est ce que fork rend à chacun.")
        self.play(FadeTransform(p2, p3), ro.maj(3, 1, ALERTE), rc.maj(3, 0, ALERTE), run_time=0.6)
        self.play(Indicate(ro.vals[3], color=ALERTE), Indicate(rc.vals[3], color=ALERTE), run_time=0.8)
        self.wait(0.6)

        self.next_section("CMP r3 #0, JZ clone : deux chemins")
        p4 = phrase("CMP r3 #0 puis JZ clone : l'original continue, le clone saute à l'étiquette clone.")
        self.play(FadeTransform(p3, p4), surl.animate.become(surligne(prog[1])), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[2])), c1.animate.move_to(m.case(5)), c2_dash.animate.move_to(m.case(5)), run_time=0.5)
        self.play(c1.animate.move_to(m.case(7)), c2_dash.animate.move_to(m.case(11)), run_time=0.6)
        self.wait(0.4)

        self.next_section("chacun peint de son côté, chacun s'arrête")
        p5 = phrase("L'original peint la case 18, le clone la case 40. Chacun atteint STP : sinon toute ta couleur est fautive.")
        self.play(FadeTransform(p4, p5), run_time=0.4)
        self.play(m.peindre(18, BLEU), FadeIn(m.op(18, "1")), rc.maj(1, 40, BLEU), run_time=0.5)
        self.play(c2_dash.animate.move_to(m.case(14)), run_time=0.4)
        self.play(m.peindre(40, BLEU), FadeIn(m.op(40, "1")), c1.animate.move_to(m.case(10)), run_time=0.5)
        self.play(c2_dash.animate.move_to(m.case(17)), run_time=0.4)
        fin = VGroup(texte("original : arrêté (STP)", 20, DOUX), texte("clone : arrêté (STP)", 20, DOUX)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(ro, DOWN, buff=0.4).align_to(ro, LEFT)
        self.play(FadeIn(fin), run_time=0.5)
        self.wait(1.6)
