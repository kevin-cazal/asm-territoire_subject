# Partie 3, « Bonjour » (étape de modelage : le programme est donné) : une chaîne est une suite
# de cases qui finit par 0 ; LD lit une case, SYS putc écrit la lettre à l'écran ; le 0 arrête.
#
#   capture.py anim anim/chaine.py LaChaine -o img/outil-chaine.webp --fps 30
from manim import *
from commun import *

CODE = ["SET r1 #message", "boucle:", "  LD r0 r1", "  CMP r0 #0", "  JZ fin", "  SYS putc", "  INC r1", "  JMP boucle", "fin:", "  STP", "message:", '  TXT "Bonjour"']
LETTRES = [("B", 66), ("o", 111), ("n", 110), ("j", 106), ("o", 111), ("u", 117), ("r", 114)]


class LaChaine(Scene):
    def construct(self):
        self.next_section("TXT pose les codes des lettres, puis un 0")
        t = titre("Une chaîne : des codes, puis un 0")
        prog = bloc_code(CODE, 20).move_to(LEFT * 5.0 + UP * 0.3)
        regs = Registres([1, 2048 + 20, 0, 0], libelles=("", "", "", "")).scale(0.75).move_to(RIGHT * 5.0 + UP * 2.3)
        m = Memoire(cols=16, rows=1, cote=0.6, centre=RIGHT * 1.2 + DOWN * 1.6)
        self.play(FadeIn(t), FadeIn(m), FadeIn(prog), FadeIn(regs), run_time=0.6)
        nums = VGroup(*[texte(str(2068 + i), 11, DOUX).move_to(m.case(i).get_corner(DR) + UL * 0.12) for i in range(16)])
        self.add(nums)
        # l'écran texte : une bande au-dessus de la mémoire
        ecran = RoundedRectangle(corner_radius=0.08, width=5.2, height=0.9, fill_color="#0b0c12", fill_opacity=1, stroke_color=DOUX, stroke_width=1.5).move_to(RIGHT * 1.2 + UP * 0.2)
        et_ecran = texte("l'écran texte", 16, DOUX).next_to(ecran, UP, buff=0.08, aligned_edge=LEFT)
        self.play(FadeIn(ecran), FadeIn(et_ecran), run_time=0.4)
        p = phrase("TXT \"Bonjour\" pose le code de chaque lettre dans une case, puis un 0 : la case 2068 et les suivantes.")
        self.play(FadeIn(p))
        surl = surligne(prog[11])
        self.play(Create(surl), run_time=0.4)
        for i, (l, c) in enumerate(LETTRES):
            self.play(m.peindre(i, BLEU), FadeIn(m.op(i, str(c))), run_time=0.22)
        self.play(m.peindre(7, BLEU), FadeIn(m.op(7, "0", ALERTE)), run_time=0.4)
        self.wait(1.0)

        self.next_section("LD lit la case, SYS putc écrit la lettre")
        p2 = phrase("r1 contient l'adresse de la case. LD r0 r1 lit son code ; SYS putc écrit la lettre au curseur.")
        self.play(FadeTransform(p, p2), surl.animate.become(surligne(prog[0])), run_time=0.5)
        self.play(regs.maj(1, 2068, ALERTE), run_time=0.4)
        cadre = m.cadre(0, ALERTE); self.add(cadre)
        lettres_ecran = VGroup()
        for i, (l, c) in enumerate(LETTRES):
            self.play(surl.animate.become(surligne(prog[2])), regs.maj(0, c, BLEU), run_time=0.25)
            self.play(surl.animate.become(surligne(prog[3])), run_time=0.12)
            self.play(surl.animate.become(surligne(prog[4])), run_time=0.12)
            self.play(surl.animate.become(surligne(prog[5])), run_time=0.12)
            glyphe = code(l, 30, BLANC).move_to(ecran.get_left() + RIGHT * (0.45 + 0.4 * i))
            jeton = code(str(c), 18, BLEU).move_to(regs.vals[0])
            self.add(jeton)
            self.play(jeton.animate.move_to(glyphe), run_time=0.3)
            self.remove(jeton); lettres_ecran.add(glyphe); self.add(glyphe)
            self.play(surl.animate.become(surligne(prog[6])), regs.maj(1, 2069 + i, ALERTE), run_time=0.2)
            cadre.move_to(m.case(i + 1))
            self.play(surl.animate.become(surligne(prog[7])), run_time=0.1)
            self.play(surl.animate.become(surligne(prog[1])), run_time=0.1)
            if i == 0:
                p3 = phrase("INC r1 : la case suivante. JMP boucle : on recommence, une lettre par tour.")
                self.play(FadeTransform(p2, p3), run_time=0.4); p2 = p3
        self.wait(0.3)

        self.next_section("la case qui vaut 0 : la fin de la chaîne")
        p4 = phrase("La case 2075 vaut 0 : CMP r0 #0 donne Z, JZ fin saute à STP. Le 0 est la fin de la chaîne.", ALERTE)
        self.play(FadeTransform(p2, p4), surl.animate.become(surligne(prog[2])), regs.maj(0, 0, ALERTE), run_time=0.5)
        self.play(surl.animate.become(surligne(prog[3])), Flash(m.case(7), color=ALERTE), run_time=0.5)
        self.play(surl.animate.become(surligne(prog[4])), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[9])), run_time=0.5)
        self.wait(1.8)
