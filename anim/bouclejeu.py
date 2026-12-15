# Partie 3, « Le curseur » : la boucle d'un jeu : effacer, lire les touches, calculer, dessiner,
# SYS vsync, recommencer ; 30 images par seconde.
#
#   capture.py anim anim/bouclejeu.py LaBoucleDUnJeu -o img/outil-bouclejeu.webp --fps 30
from manim import *
from commun import *

ETAPES = [("effacer le sprite", "SYS sprite, couleur 0"), ("lire TOUCHES", "LD r3 r1"), ("calculer la position", "INC r3, ADD r3 #32…"),
          ("dessiner le sprite", "SYS sprite, couleur 7"), ("SYS vsync", "attendre l'image suivante")]
FLECHE = [0x18, 0x3c, 0x7e, 0xff, 0x18, 0x18, 0x18, 0x18]


class LaBoucleDUnJeu(Scene):
    def construct(self):
        self.next_section("cinq étapes qui tournent en rond")
        t = titre("La boucle d'un jeu")
        boites = VGroup()
        for k, (nom, detail) in enumerate(ETAPES):
            b = VGroup(RoundedRectangle(corner_radius=0.1, width=3.4, height=0.78, fill_color=PANNEAU, fill_opacity=1, stroke_color=DOUX, stroke_width=1.5),
                       VGroup(texte(nom, 20, BLANC), code(detail, 15, DOUX)).arrange(DOWN, buff=0.06))
            b[1].move_to(b[0])
            boites.add(b)
        boites.arrange(DOWN, buff=0.22).move_to(LEFT * 4.2 + DOWN * 0.2)
        # le retour : une flèche qui passe à droite des boîtes
        bas, haut = boites[4][0].get_right() + RIGHT * 0.1, boites[0][0].get_right() + RIGHT * 0.1
        retour = VGroup(Line(bas, bas + RIGHT * 0.45, color=ALERTE, stroke_width=3), Line(bas + RIGHT * 0.45, haut + RIGHT * 0.45, color=ALERTE, stroke_width=3),
                        Arrow(haut + RIGHT * 0.45, haut, color=ALERTE, buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.5))
        # l'écran de tuiles, en petit
        cote = 0.17
        tuiles = VGroup(*[Square(side_length=cote, fill_color="#000000", fill_opacity=1, stroke_color="#222", stroke_width=0.6)
                          .move_to(RIGHT * 2.9 + UP * 0.1 + RIGHT * (c - 15.5) * cote + DOWN * (r - 11.5) * cote) for r in range(24) for c in range(32)])
        self.play(FadeIn(t), LaggedStart(*[FadeIn(b, shift=RIGHT * 0.3) for b in boites], lag_ratio=0.15), FadeIn(tuiles), run_time=1.2)
        self.play(Create(retour), run_time=0.6)
        p = phrase("Un jeu refait toujours les mêmes cinq étapes, puis recommence : c'est une boucle.")
        self.play(FadeIn(p))
        self.wait(1.0)

        self.next_section("une image : la tuile bouge d'une case")
        p2 = phrase("Un tour de boucle = une image. Flèche droite tenue : à chaque image, le sprite avance d'une tuile.")
        self.play(FadeTransform(p, p2), run_time=0.4)
        touches = VGroup(code("TOUCHES = 8", 20, ALERTE), texte("(droite tenue)", 16, DOUX)).arrange(RIGHT, buff=0.2).next_to(tuiles, UP, buff=0.25)
        self.play(FadeIn(touches), run_time=0.4)
        compteur = ValueTracker(0)
        cpt = always_redraw(lambda: code(f"image {int(compteur.get_value())}", 22, DOUX).next_to(tuiles, DOWN, buff=0.2))
        self.add(cpt)
        # le sprite : les tuiles de la flèche, posées au coin (x, y)
        def cases_sprite(x, y):
            return [tuiles[(y + r) * 32 + x + c] for r in range(8) for c in range(8) if FLECHE[r] & (0x80 >> c)]
        x, y = 4, 8
        for c in cases_sprite(x, y): c.set_fill("#fff1e8")
        surl = surligne(boites[0][0], buff=0.02)
        self.add(surl)
        for tour in range(6):
            lent = tour < 2
            self.play(surl.animate.become(surligne(boites[0][0], buff=0.02)), *[c.animate.set_fill("#000000") for c in cases_sprite(x, y)], run_time=0.35 if lent else 0.12)
            self.play(surl.animate.become(surligne(boites[1][0], buff=0.02)), Indicate(touches[0], color=ALERTE, scale_factor=1.1), run_time=0.35 if lent else 0.12)
            self.play(surl.animate.become(surligne(boites[2][0], buff=0.02)), run_time=0.3 if lent else 0.1)
            x += 1
            self.play(surl.animate.become(surligne(boites[3][0], buff=0.02)), *[c.animate.set_fill("#fff1e8") for c in cases_sprite(x, y)], run_time=0.35 if lent else 0.12)
            self.play(surl.animate.become(surligne(boites[4][0], buff=0.02)), compteur.animate.set_value(tour + 1), run_time=0.35 if lent else 0.12)
            if tour == 1:
                p3 = phrase("SYS vsync : le programme attend l'image suivante. 30 images par seconde : le sprite avance de 30 tuiles par seconde.")
                self.play(FadeTransform(p2, p3), run_time=0.4); p2 = p3
        self.wait(0.5)

        self.next_section("sans effacer : une traînée")
        p4 = phrase("Sans l'étape « effacer », l'ancien sprite reste : une traînée. Effacer avant de dessiner, à chaque image.")
        self.play(FadeTransform(p2, p4), run_time=0.4)
        for tour in range(6):
            x += 1
            self.play(surl.animate.become(surligne(boites[3][0], buff=0.02)), *[c.animate.set_fill("#fff1e8") for c in cases_sprite(x, y)], run_time=0.15)
            self.play(surl.animate.become(surligne(boites[4][0], buff=0.02)), compteur.animate.set_value(7 + tour), run_time=0.12)
        self.wait(1.8)
