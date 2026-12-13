# Partie 1, « Compter son territoire », outil « lire une case » : LD r2 r1 lit la case
# d'adresse r1 dans r2 ; CMP r2 r0 pose sr : Z quand la case est de ta couleur.
# L'exemple lit trois cases ; la boucle de comptage reste à écrire.
#
#   capture.py anim anim/lire.py LireUneCase -o img/outil-ld.webp --fps 30
from manim import *
from commun import *


class LireUneCase(Scene):
    def construct(self):
        self.next_section("LD r2 r1 : la case r1 est lue dans r2")
        t = titre("Lire une case")
        prog = bloc_code(["LD r2 r1", "CMP r2 r0"], 30).move_to(LEFT * 4.6 + UP * 1.6)
        regs = Registres([1, 20, 0, 0], libelles=("couleur", "", "", "")).scale(0.9).move_to(RIGHT * 3.2 + UP * 1.4)
        sr_val = ["–"]
        sr = always_redraw(lambda: VGroup(code("sr", 26, DOUX), code(sr_val[0], 40, VERT if sr_val[0] == "Z" else ALERTE if sr_val[0] == "N" else BLANC)).arrange(DOWN, buff=0.12).move_to(RIGHT * 5.6 + UP * 1.4))
        m = Memoire(cols=16, rows=1, cote=0.78, centre=DOWN * 1.0)
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(regs), run_time=0.6)
        self.add(sr)
        nums = VGroup(*[texte(str(16 + i), 22, DOUX).move_to(m.case(i).get_corner(DR) + UL * 0.14) for i in range(16)])
        self.add(nums)
        for i, (coul, txt) in enumerate([(BLEU, "1")] * 5 + [(ROUGE, "2")] * 3 + [(CASE, "0")] * 2 + [(BLEU, "1")] * 6):
            m.colorer(i, coul).op(i, txt)
        surl = surligne(prog[0])
        self.play(Create(surl), run_time=0.4)
        cadre = m.cadre(4, ALERTE)
        p = phrase("r1 vaut 20 : LD lit la case 20. Elle contient 1 : r2 reçoit 1.")
        self.play(FadeIn(p), Create(cadre), run_time=0.5)
        jeton = code("1", 26, BLEU).move_to(m.case(4))
        self.add(jeton)
        self.play(jeton.animate.move_to(regs.vals[2]), run_time=0.9)
        self.play(regs.maj(2, 1, BLEU), FadeOut(jeton), run_time=0.3)
        self.wait(0.8)

        self.next_section("CMP r2 r0 : 1 − 1 = 0, sr a Z : c'est ta couleur")
        p2 = phrase("CMP r2 r0 : 1 − 1 = 0. sr a Z : cette case est à toi.")
        self.play(FadeTransform(p, p2), surl.animate.become(surligne(prog[1])), run_time=0.4)
        sr_val[0] = "Z"
        self.play(Indicate(sr, color=VERT, scale_factor=1.3), run_time=0.8)
        self.wait(0.9)

        self.next_section("une case du bot : 2 − 1 = 1, pas Z")
        p3 = phrase("r1 vaut 21 : la case 21 contient 2. r2 reçoit 2, puis 2 − 1 = 1 : sr n'a pas Z, pas à toi.")
        sr_val[0] = "–"
        self.play(FadeTransform(p2, p3), surl.animate.become(surligne(prog[0])), regs.maj(1, 21), cadre.animate.move_to(m.case(5)), run_time=0.5)
        jeton = code("2", 26, ROUGE).move_to(m.case(5))
        self.add(jeton)
        self.play(jeton.animate.move_to(regs.vals[2]), run_time=0.9)
        self.play(regs.maj(2, 2, ROUGE), FadeOut(jeton), run_time=0.3)
        self.play(surl.animate.become(surligne(prog[1])), run_time=0.3)
        self.play(Indicate(sr, color=ALERTE, scale_factor=1.2), run_time=0.6)
        self.wait(0.9)

        self.next_section("une case vide : 0 − 1 = −1, sr a N")
        p4 = phrase("r1 vaut 24 : la case 24 contient 0. 0 − 1 = −1 : sr a N, pas à toi non plus.")
        self.play(FadeTransform(p3, p4), surl.animate.become(surligne(prog[0])), regs.maj(1, 24), cadre.animate.move_to(m.case(8)), run_time=0.5)
        self.play(regs.maj(2, 0, DOUX), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[1])), run_time=0.3)
        sr_val[0] = "N"
        self.play(Indicate(sr, color=ALERTE, scale_factor=1.2), run_time=0.6)
        self.wait(0.6)
        p5 = phrase("Seules tes cases donnent Z : c'est ce que ta boucle peut compter, avec JNZ.")
        self.play(FadeTransform(p4, p5))
        self.wait(1.6)
