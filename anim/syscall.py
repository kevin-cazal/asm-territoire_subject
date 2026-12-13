# Partie 2, « Aléatoire » (étape de modelage : SYS random et SET r1 r3 sont donnés) :
# un appel système bloque le programme qui l'appelle ; l'autre continue ; le résultat
# arrive à la fin du blocage, dans r3.
#
#   capture.py anim anim/syscall.py UnAppelSysteme -o img/outil-sys.webp --fps 30
from manim import *
from commun import *

TOI = ["SYS random", "SET r1 r3", "ST r0 r1", "STP"]              # 2 + 3 + 3 + 1 = 9 cases
BOT = ["boucle:", "ST r0 r1", "INC r1", "JMP boucle"]               # 7 cases


class UnAppelSysteme(Scene):
    def construct(self):
        self.next_section("SYS random : ton programme demande un nombre à la machine")
        t = titre("Un appel système bloque le programme")
        prog = bloc_code(TOI, 24).move_to(LEFT * 5.0 + UP * 2.0)
        regs = Registres([1, 9, 0, 0], libelles=("couleur", "taille", "départ", "")).scale(0.8).move_to(RIGHT * 5.0 + UP * 2.0)
        m = Memoire()
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(regs), run_time=0.6)
        m.programme(0, TOI, BLEU)
        m.programme(64, BOT, ROUGE)
        for i in range(71, 80):
            m.colorer(i, ROUGE)
        self.add(m.point(0), m.point(64))
        c1, c2 = m.cadre(0), m.cadre(64)
        self.add(c1, c2)
        surl = surligne(prog[0])
        self.play(Create(surl), run_time=0.4)
        p = phrase("SYS random : ton programme demande un nombre au hasard à la machine.")
        self.play(FadeIn(p))
        self.wait(0.8)

        self.next_section("bloqué 4 cycles : il n'exécute rien, l'autre continue")
        reste = ValueTracker(4)
        anneau = always_redraw(lambda: Arc(radius=0.17, start_angle=PI / 2, angle=-TAU * reste.get_value() / 4,
                                           color=ALERTE, stroke_width=4).move_arc_center_to(m.case(0).get_center()))
        self.add(anneau)
        etat = texte("bloqué : aléatoire", 22, ALERTE).next_to(regs, DOWN, buff=0.3)
        p2 = phrase("Pendant 4 cycles ton programme est bloqué : rien ne s'exécute. Le bot, lui, continue de peindre.", ALERTE)
        self.play(FadeTransform(p, p2), c1.animate.set_color(DOUX), FadeIn(etat), run_time=0.5)
        for k, (a, pb) in enumerate(((64, 80), (67, None), (69, None), (64, 81))):
            self.play(c2.animate.move_to(m.case(a)), reste.animate.set_value(3 - k), run_time=0.45)
            if pb is not None:
                self.play(m.peindre(pb, ROUGE), run_time=0.25)
        self.wait(0.4)

        self.next_section("à la fin du blocage, r3 reçoit le nombre")
        self.play(FadeOut(anneau), FadeOut(etat), c1.animate.set_color(BLANC), run_time=0.3)
        p3 = phrase("Fin du blocage : la machine met le nombre dans r3. Ici, 37.")
        self.play(FadeTransform(p2, p3), regs.maj(3, 37, ALERTE), run_time=0.6)
        self.play(Indicate(regs.vals[3], color=ALERTE, scale_factor=1.5), run_time=0.7)
        self.wait(0.6)

        self.next_section("SET r1 r3, ST r0 r1 : la case tirée au hasard")
        p4 = phrase("SET r1 r3 : l'adresse passe dans r1. ST r0 r1 : la case 37 prend ta couleur.")
        self.play(FadeTransform(p3, p4), surl.animate.become(surligne(prog[1])), c1.animate.move_to(m.case(2)), run_time=0.4)
        self.play(regs.maj(1, 37, BLEU), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[2])), c1.animate.move_to(m.case(5)), run_time=0.4)
        self.play(m.peindre(37, BLEU), FadeIn(m.op(37, "1")), Flash(m.case(37), color=BLEU), run_time=0.6)
        self.play(surl.animate.become(surligne(prog[3])), c1.animate.move_to(m.case(8)), run_time=0.4)
        p5 = phrase("Un appel système coûte du temps : pendant qu'il travaille pour toi, l'autre avance.")
        self.play(FadeTransform(p4, p5))
        self.wait(1.6)
