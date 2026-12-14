# Partie 2, « Signaux aux coéquipiers » : une case convenue est une boîte aux lettres ;
# le clone la lit en boucle, l'original y écrit 1 quand il a fini.
#
#   capture.py anim anim/messages.py LesSignaux -o img/outil-messages.webp --fps 30
from manim import *
from commun import *

BOITE = 31


class LesSignaux(Scene):
    def construct(self):
        self.next_section("une case convenue : la boîte aux lettres")
        t = titre("Des signaux par la mémoire")
        code_o = bloc_code(["original :", "  ST r0 r1", "  INC r1", "  …", "  SET @31 #1"], 22).move_to(LEFT * 5.0 + UP * 1.8)
        code_c = bloc_code(["clone :", "attente:", "  LD r2 r3", "  CMP r2 #0", "  JZ attente", "  ST r0 r1"], 22).move_to(LEFT * 5.0 + DOWN * 1.4)
        ro = Registres([1, 24, 0, 1], nom="original", libelles=("", "", "", "")).scale(0.8).move_to(RIGHT * 4.2 + UP * 2.2)
        rc = Registres([1, 40, 31, 0], nom="clone", libelles=("", "", "", "")).scale(0.8).move_to(RIGHT * 6.0 + UP * 2.2)
        m = Memoire(rows=4, cote=0.56, centre=RIGHT * 1.6 + DOWN * 1.0)
        self.play(FadeIn(t), FadeIn(m), FadeIn(code_o), FadeIn(code_c), FadeIn(ro), FadeIn(rc), run_time=0.6)
        for i in range(0, 24):
            m.colorer(i, BLEU)
        boite = SurroundingRectangle(m.case(BOITE), color=ALERTE, buff=0.02, stroke_width=3)
        et = texte("boîte", 18, ALERTE).next_to(m.case(BOITE), RIGHT, buff=0.1)
        self.play(Create(boite), FadeIn(et), FadeIn(m.op(BOITE, "0")), run_time=0.6)
        p = phrase("La case 31 est convenue entre l'original et le clone : une boîte aux lettres. Elle vaut 0.")
        self.play(FadeIn(p))
        self.wait(1.0)

        self.next_section("le clone lit la boîte en boucle : 0, 0, 0")
        p2 = phrase("Le clone lit la boîte avec LD, compare à 0 avec CMP, et JZ attente le renvoie lire : 0, 0, 0… Il ne peint pas.")
        self.play(FadeTransform(p, p2), run_time=0.4)
        surl = surligne(code_c[2])
        self.add(surl)
        for k in range(3):
            self.play(surl.animate.become(surligne(code_c[2])), rc.maj(2, 0, DOUX), run_time=0.3)
            self.play(surl.animate.become(surligne(code_c[3])), run_time=0.25)
            self.play(surl.animate.become(surligne(code_c[4])), run_time=0.25)
            # pendant ce temps l'original peint
            m.colorer(24 + k, BLEU).op(24 + k, "1")
        self.wait(0.4)

        self.next_section("l'original a fini : SET @31 #1")
        p3 = phrase("L'original a peint ses cases. SET @31 #1 : il écrit 1 dans la boîte.")
        surl_o = surligne(code_o[4])
        self.play(FadeTransform(p2, p3), Create(surl_o), run_time=0.4)
        self.play(FadeOut(m.ops[BOITE]), FadeIn(m.op(BOITE, "1")), m.peindre(BOITE, BLEU), Flash(m.case(BOITE), color=ALERTE), run_time=0.6)
        self.wait(0.6)

        self.next_section("le clone lit 1 : il peint à son tour")
        p4 = phrase("Le clone lit 1 : CMP ne donne plus Z, JZ ne saute plus. Il peint ses dix cases à son tour.")
        self.play(FadeTransform(p3, p4), surl.animate.become(surligne(code_c[2])), rc.maj(2, 1, ALERTE), run_time=0.4)
        self.play(surl.animate.become(surligne(code_c[3])), run_time=0.3)
        self.play(surl.animate.become(surligne(code_c[4])), run_time=0.3)
        self.play(surl.animate.become(surligne(code_c[5])), run_time=0.3)
        for i in range(40, 50):
            m.colorer(i, BLEU).op(i, "1")
            self.wait(0.12)
        self.wait(1.6)
