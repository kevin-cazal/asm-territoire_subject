# Partie 3, « Le curseur » : les touches tenues sont des bits dans la case TOUCHES : 1 haut,
# 2 bas, 4 gauche, 8 droite, 16 espace ; deux touches tenues s'additionnent ; tester du plus
# grand bit au plus petit avec SUB et JLT.
#
#   capture.py anim anim/touches.py LesTouchesTenues -o img/outil-touches.webp --fps 30
from manim import *
from commun import *

BITS = [("espace", 16), ("droite", 8), ("gauche", 4), ("bas", 2), ("haut", 1)]


class LesTouchesTenues(Scene):
    def construct(self):
        self.next_section("cinq touches, cinq bits")
        t = titre("Les touches tenues : des bits dans TOUCHES")
        cases = VGroup()
        for nom, v in BITS:
            c = VGroup(Square(side_length=0.9, fill_color=CASE, fill_opacity=1, stroke_color=DOUX, stroke_width=1.5),
                       code(str(v), 26, BLANC), texte(nom, 16, DOUX))
            c[1].move_to(c[0]); c[2].next_to(c[0], DOWN, buff=0.08)
            cases.add(c)
        cases.arrange(RIGHT, buff=0.3).move_to(UP * 1.2)
        et = code("la case TOUCHES (1793)", 22, DOUX).next_to(cases, UP, buff=0.35)
        total = always_redraw(lambda: code("TOUCHES = " + str(sum(v for (n, v), c in zip(BITS, cases) if c[0].get_fill_color().to_hex().lower() == BLEU.lower())), 30, ALERTE).move_to(DOWN * 0.8))
        self.play(FadeIn(t), FadeIn(cases), FadeIn(et), run_time=0.8)
        self.add(total)
        p = phrase("Chaque touche a un bit : 1 haut, 2 bas, 4 gauche, 8 droite, 16 espace. Rien de tenu : TOUCHES vaut 0.")
        self.play(FadeIn(p))
        self.wait(1.0)

        self.next_section("droite tenue : 8 ; droite et haut : 9")
        p2 = phrase("Flèche droite tenue : le bit 8 s'allume, TOUCHES vaut 8. Haut aussi : 8 + 1 = 9.")
        self.play(FadeTransform(p, p2), cases[1][0].animate.set_fill(BLEU), run_time=0.6)
        self.wait(0.8)
        self.play(cases[4][0].animate.set_fill(BLEU), run_time=0.6)
        self.wait(1.0)
        self.play(cases[1][0].animate.set_fill(CASE), cases[4][0].animate.set_fill(CASE), run_time=0.4)
        self.play(cases[0][0].animate.set_fill(BLEU), cases[2][0].animate.set_fill(BLEU), run_time=0.5)
        p3 = phrase("Espace et gauche : 16 + 4 = 20. Le nombre dit toutes les touches tenues à la fois.")
        self.play(FadeTransform(p2, p3), run_time=0.4)
        self.wait(1.2)

        self.next_section("retrouver un bit : SUB du plus grand au plus petit, JLT")
        self.play(FadeOut(cases), FadeOut(et), FadeOut(total), run_time=0.4)
        prog = bloc_code(["LD r3 r1        ; r3 = 20", "SUB r3 #16", "JLT pas_espace  ; 4 : pas négatif, espace tenue", "SUB r3 #8", "JLT pas_droite  ; -4 : négatif, droite pas tenue", "ADD r3 #8       ; on remet le 8", "SUB r3 #4", "JLT pas_gauche  ; 0 : pas négatif, gauche tenue"], 20).move_to(LEFT * 2.0 + UP * 1.0)
        regs = Registres([1, 1793, 0, 20], libelles=("", "", "", "")).scale(0.8).move_to(RIGHT * 4.6 + UP * 1.2)
        self.play(FadeIn(prog), FadeIn(regs), run_time=0.6)
        p4 = phrase("Pour savoir si une touche est tenue : retirer son bit, du plus grand au plus petit. JLT : négatif, la touche n'y est pas, on remet le bit.")
        self.play(FadeTransform(p3, p4), run_time=0.5)
        surl = surligne(prog[1]); self.play(Create(surl), run_time=0.3)
        self.play(regs.maj(3, 4, ALERTE), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[2])), run_time=0.4); self.wait(0.4)
        self.play(surl.animate.become(surligne(prog[3])), regs.maj(3, -4, ROUGE), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[4])), run_time=0.4); self.wait(0.4)
        self.play(surl.animate.become(surligne(prog[5])), regs.maj(3, 4, ALERTE), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[6])), regs.maj(3, 0, VERT), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[7])), run_time=0.4)
        p5 = phrase("Espace : oui. Droite : non. Gauche : oui, il reste 0. Dans cet ordre, chaque test ne voit que son bit.")
        self.play(FadeTransform(p4, p5))
        self.wait(2.0)
