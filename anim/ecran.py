# Partie 3, « Un carré de couleur » : l'écran est dans la mémoire. Écrire un code dans une case
# de TEXTE affiche une lettre ; écrire une couleur dans une case de TUILES colore une tuile ;
# la ligne suivante est 32 cases plus loin.
#
#   capture.py anim anim/ecran.py LEcranEnMemoire -o img/outil-ecran.webp --fps 30
from manim import *
from commun import *

PALETTE = ["#000000", "#1d2b53", "#7e2553", "#008751", "#ab5236", "#5f574f", "#c2c3c7", "#fff1e8",
           "#ff004d", "#ffa300", "#ffec27", "#00e436", "#29adff", "#83769c", "#ff77a8", "#ffccaa"]


class LEcranEnMemoire(Scene):
    def construct(self):
        self.next_section("l'écran de tuiles : les cases à partir de 1024")
        t = titre("L'écran est dans la mémoire")
        # une bande de mémoire : les cases 1024 à 1039, puis 1056 à 1071 (la ligne suivante)
        m = Memoire(cols=16, rows=2, cote=0.6, centre=LEFT * 2.2 + DOWN * 1.9)
        nums = VGroup(*[texte(str(1024 + i if i < 16 else 1056 + i - 16), 11, DOUX).move_to(m.case(i).get_corner(DR) + UL * 0.12) for i in range(32)])
        et_m = texte("la mémoire : les cases de TUILES", 18, DOUX).next_to(m, UP, buff=0.1, aligned_edge=LEFT)
        pts = texte("…", 22, DOUX).move_to(m.case(15).get_center() + RIGHT * 0.5 + DOWN * 0.3)
        # l'écran de tuiles : 32 × 24 petites tuiles
        cote = 0.14
        tuiles = VGroup(*[Square(side_length=cote, fill_color="#000000", fill_opacity=1, stroke_color="#222", stroke_width=0.6)
                          .move_to(RIGHT * 3.6 + UP * 1.1 + RIGHT * (c - 15.5) * cote + DOWN * (r - 11.5) * cote) for r in range(24) for c in range(32)])
        et_t = texte("l'écran de tuiles : 32 × 24", 18, DOUX).next_to(tuiles, DOWN, buff=0.1, aligned_edge=LEFT)
        self.play(FadeIn(t), FadeIn(m), FadeIn(nums), FadeIn(et_m), FadeIn(pts), FadeIn(tuiles), FadeIn(et_t), run_time=0.8)
        p = phrase("L'écran de tuiles, c'est les cases 1024 à 1791 : une case par tuile, 32 par ligne. Sa valeur est la couleur.")
        self.play(FadeIn(p))
        self.wait(1.2)

        self.next_section("ST r0 r1 : la case 1024 prend 8, la première tuile devient rouge")
        code_l = bloc_code(["SET r0 #8", "SET r1 #TUILES", "ST r0 r1"], 24).move_to(LEFT * 4.6 + UP * 1.8)
        self.play(FadeIn(code_l), run_time=0.5)
        p2 = phrase("ST r0 r1 écrit 8 dans la case 1024. La tuile en haut à gauche devient rouge : 8, c'est rouge.")
        self.play(FadeTransform(p, p2), run_time=0.4)
        surl = surligne(code_l[2]); self.play(Create(surl), run_time=0.3)
        jeton = code("8", 22, BLANC).move_to(code_l[0]).shift(RIGHT * 0.9)
        self.add(jeton)
        self.play(jeton.animate.move_to(m.case(0)), run_time=0.6)
        self.play(FadeOut(jeton), m.peindre(0, BLEU), FadeIn(m.op(0, "8")), run_time=0.3)
        fleche = Arrow(m.case(0).get_top(), tuiles[0].get_left(), color=ALERTE, buff=0.05, stroke_width=3, max_tip_length_to_length_ratio=0.1)
        self.play(Create(fleche), tuiles[0].animate.set_fill(PALETTE[8]), run_time=0.6)
        self.wait(0.8)

        self.next_section("INC r1 : la case 1025, la tuile d'à côté")
        p3 = phrase("INC r1 puis ST r0 r1 : la case 1025, la tuile d'à côté. Une ligne de tuiles est une suite de cases.")
        self.play(FadeTransform(p2, p3), FadeOut(fleche), run_time=0.4)
        for i in range(1, 8):
            self.play(m.peindre(i, BLEU), FadeIn(m.op(i, "8")), tuiles[i].animate.set_fill(PALETTE[8]), run_time=0.18)
        self.wait(0.6)

        self.next_section("32 cases plus loin : la tuile du dessous")
        p4 = phrase("La ligne suivante est 32 cases plus loin : ADD r1 #32 depuis le début de la ligne, la case 1056, la tuile du dessous.")
        self.play(FadeTransform(p3, p4), run_time=0.4)
        fleche2 = Arrow(m.case(0).get_bottom(), m.case(16).get_top(), color=ALERTE, buff=0.05, stroke_width=3)
        self.play(Create(fleche2), run_time=0.4)
        for i in range(8):
            self.play(m.peindre(16 + i, BLEU), FadeIn(m.op(16 + i, "8")), tuiles[32 + i].animate.set_fill(PALETTE[8]), run_time=0.15)
        for r in range(2, 8):
            self.play(*[tuiles[32 * r + i].animate.set_fill(PALETTE[8]) for i in range(8)], run_time=0.2)
        self.wait(0.5)

        self.next_section("l'écran texte : les cases à partir de 0")
        p5 = phrase("L'écran texte marche pareil : les cases 0 à 999, 40 par ligne, et la valeur est le code d'une lettre : 65 écrit A.")
        self.play(FadeTransform(p4, p5), FadeOut(fleche2), run_time=0.5)
        self.wait(1.6)

        self.next_section("un sprite : des cases qui se suivent, une ligne de huit tuiles chacune")
        self.play(FadeOut(code_l), FadeOut(surl), *[t.animate.set_fill("#000000") for t in tuiles], FadeOut(m), FadeOut(nums), FadeOut(et_m), FadeOut(pts), run_time=0.5)
        OISEAU = ["00000000", "00011000", "00111100", "01111110", "11111111", "00111100", "00100100", "01000010"]
        code_s = bloc_code(["SET r0 #10", "SET r1 #oiseau", "SET r2 #8", "SET r3 #TUILES", "ADD r3 #268", "SYS sprite", "STP", "oiseau:"] + [f"  BIN {r}" for r in OISEAU], 18).move_to(LEFT * 4.8 + DOWN * 0.4)
        self.play(FadeIn(code_s), run_time=0.5)
        p6 = phrase("Un sprite : huit cases qui se suivent, une par ligne. BIN 00011000 est le nombre 24 : ses bits à 1 sont des tuiles.")
        self.play(FadeTransform(p5, p6), run_time=0.5)
        surl_s = surligne(code_s[5]); self.play(Create(surl_s), run_time=0.3)
        for r, bits in enumerate(OISEAU):
            self.play(surl_s.animate.become(surligne(code_s[8 + r])), *[tuiles[(8 + r) * 32 + 12 + c].animate.set_fill(PALETTE[10]) for c in range(8) if bits[c] == "1"] or [Wait(0.01)], run_time=0.3)
        p7 = phrase("SYS sprite les peint d'un coup à partir de la case r3, avec la couleur r0 : un bit à 1 peint, un bit à 0 ne touche à rien.")
        self.play(FadeTransform(p6, p7))
        self.wait(2.0)
