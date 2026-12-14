# Partie 1, « Peindre une case » (étape de modelage : la ligne est donnée).
# SET @4 r0 : une instruction occupe une case par mot, le code tient dans les cases 0 à 3 ;
# @4 est la quatrième case après le départ ; r0 contient ta couleur ; la case 4 reçoit 1 et
# devient bleue. Une mauvaise adresse (@3) écrase ton STP.
#
#   capture.py anim anim/adresse.py LAdresse -o img/outil-adresse.webp --fps 30
from manim import *
from commun import *


class LAdresse(Scene):
    def construct(self):
        self.next_section("ton code occupe les cases 0 à 3 : une case par mot")
        t = titre("Écrire à une adresse")
        prog = bloc_code(["SET @4 r0", "STP"], 30).move_to(LEFT * 4.3 + UP * 1.6)
        regs = Registres([1, 4, 0, 0]).scale(0.9).move_to(RIGHT * 4.4 + UP * 1.5)
        m = Memoire(cols=16, rows=1, cote=0.78, centre=DOWN * 0.9)
        self.play(FadeIn(t), FadeIn(m), run_time=0.6)
        nums = VGroup(*[m.numero(i) for i in range(16)])
        self.play(FadeIn(nums), run_time=0.4)
        self.play(Write(prog), run_time=1.0)
        self.play(*[m.peindre(i, BLEU) for i in range(4)], FadeIn(m.op(0, "SET")), FadeIn(m.op(1, "@4", DOUX)), FadeIn(m.op(2, "r0", DOUX)), FadeIn(m.op(3, "STP")), run_time=0.7)
        pt = m.point(0)
        self.play(FadeIn(pt, scale=2), run_time=0.4)
        p = phrase("Une case par mot : SET @4 r0 occupe trois cases, STP une. Le point marque le départ.")
        self.play(FadeIn(p))
        self.wait(1.2)

        self.next_section("@4 : la quatrième case après le départ")
        surl = surligne(prog[0][3:5])
        self.play(Create(surl), run_time=0.4)
        fleche = Arrow(m.case(0).get_top() + UP * 0.05, m.case(4).get_top() + UP * 0.05, color=ALERTE, buff=0,
                       stroke_width=4, max_tip_length_to_length_ratio=0.12, path_arc=-1.0)
        et = code("@4", 26, ALERTE).next_to(m.case(4), UP, buff=0.75)
        p2 = phrase("@4 : on compte quatre cases depuis le départ, juste après le code.")
        self.play(FadeTransform(p, p2), Create(fleche), FadeIn(et), run_time=0.8)
        cadre = m.cadre(4, ALERTE)
        self.add(cadre)
        self.wait(0.8)

        self.next_section("r0 contient ta couleur")
        self.play(FadeOut(surl), run_time=0.2)
        surl2 = surligne(prog[0][5:7])
        self.play(Create(surl2), FadeIn(regs), run_time=0.6)
        self.play(Indicate(regs.vals[0], color=BLEU, scale_factor=1.6), run_time=0.8)
        p3 = phrase("r0 contient 1 : ta couleur. SET copie r0 dans la case 4. r1 vaut 4 : la taille de ton code.")
        self.play(FadeTransform(p2, p3))
        jeton = code("1", 30, BLEU).move_to(regs.vals[0])
        self.add(jeton)
        self.play(jeton.animate.move_to(m.case(4)), run_time=1.0)
        self.play(m.peindre(4, BLEU), FadeOut(jeton), FadeIn(m.op(4, "1")), run_time=0.5)
        self.wait(1.0)

        self.next_section("@3 : c'est ton STP, il est écrasé")
        self.play(FadeOut(surl2), FadeOut(cadre), FadeOut(fleche), FadeOut(et), run_time=0.3)
        prog1 = bloc_code(["SET @3 r0", "STP"], 30).move_to(prog)
        self.play(FadeTransform(prog, prog1), FadeOut(m.ops[1]), FadeIn(m.op(1, "@3", DOUX)), FadeOut(m.ops[4]), m.peindre(4, CASE), run_time=0.5)
        pc = m.cadre(0)
        self.add(pc)
        p4 = phrase("Le compteur ordinal lit la case 0 : SET, avec ses deux opérandes. @3 : la case 3, c'est ton STP.", ALERTE)
        self.play(FadeTransform(p3, p4), run_time=0.6)
        self.wait(0.8)
        self.play(FadeOut(m.ops[3]), FadeIn(m.op(3, "1")), Flash(m.case(3), color=ALERTE), run_time=0.6)
        self.wait(0.4)

        self.next_section("le compteur ordinal lit la case 3 : 1, pas STP : planté")
        p4b = phrase("L'instruction suivante est en case 3. Le compteur ordinal y lit 1 : ce n'est pas STP, ni aucune instruction.", ALERTE)
        self.play(FadeTransform(p4, p4b), run_time=0.4)
        pc.move_to(m.case(3))             # le cadre saute
        self.wait(0.8)
        plante = texte("planté : 1 n'est pas une instruction", 24, ROUGE).next_to(m, DOWN, buff=0.35)
        self.play(FadeIn(plante), pc.animate.set_color(ROUGE), run_time=0.6)
        self.wait(1.2)
        cadre1 = pc

        self.next_section("SET @4 r0 : la case 4 reçoit ta couleur")
        self.play(FadeOut(plante), FadeOut(cadre1), run_time=0.3)
        m.retirer(3)
        self.play(FadeTransform(prog1, prog.copy().move_to(prog1)), FadeIn(m.op(3, "STP")), FadeOut(m.ops[1]), FadeIn(m.op(1, "@4", DOUX)), m.peindre(4, BLEU), FadeIn(m.op(4, "1")), run_time=0.5)
        p5 = phrase("SET @4 r0 : la case 4 reçoit ta couleur, le compteur ordinal trouve STP en case 3.")
        self.play(FadeTransform(p4b, p5))
        self.wait(1.5)
