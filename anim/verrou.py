# Partie 2, « Zone à tenir » : la première case de la zone est le verrou ; celui qui l'écrit
# est seul à écrire dans la zone, les autres écritures sont refusées.
#
#   capture.py anim anim/verrou.py LaZoneATenir -o img/outil-verrou.webp --fps 30
from manim import *
from commun import *

ZONE = list(range(40, 48))


class LaZoneATenir(Scene):
    def construct(self):
        self.next_section("la zone, et son verrou")
        t = titre("La zone à tenir")
        m = Memoire(rows=4, cote=0.62, centre=DOWN * 0.6)
        self.play(FadeIn(t), FadeIn(m), run_time=0.6)
        cadre_zone = SurroundingRectangle(VGroup(*[m.case(i) for i in ZONE]), color=ALERTE, buff=0.02, stroke_width=3)
        cadre_zone = DashedVMobject(cadre_zone, num_dashes=40)
        cadre_verrou = SurroundingRectangle(m.case(40), color=ALERTE, buff=-0.02, stroke_width=3)
        verrou = texte("verrou", 18, ALERTE).next_to(m.case(40), DOWN, buff=0.05)
        self.play(Create(cadre_zone), Create(cadre_verrou), FadeIn(verrou), run_time=0.8)
        toi = m.programme(0, ["SET @40 r0", "SET @41 r0", "SET @42 r0", "STP"], BLEU)
        bot = m.programme(32, ["SET @10 r0", "SET @11 r0", "STP"], ROUGE)
        self.add(m.point(0), m.point(32))
        p = phrase("La carte « la forteresse » a une zone encadrée. Sa première case, la 40, est le verrou.")
        self.play(FadeIn(p))
        self.wait(1.2)

        self.next_section("prendre le verrou : y écrire sa couleur")
        c1, c2 = m.cadre(0), m.cadre(32)
        self.add(c1, c2)
        p2 = phrase("Toi, SET @40 r0 : ta couleur dans le verrou. La zone est à toi tant qu'il n'est pas remis à 0.")
        self.play(FadeTransform(p, p2), run_time=0.4)
        self.play(m.peindre(40, BLEU), FadeIn(m.op(40, "1")), Flash(m.case(40), color=BLEU), run_time=0.6)
        self.wait(0.6)

        self.next_section("le bot écrit dans la zone : refusé")
        p3 = phrase("Le bot, SET @10 r0 : sa case 10, c'est la 42, dans la zone. Le verrou est à toi : l'écriture est refusée, sans planter.", ALERTE)
        c2.move_to(m.case(32))
        self.play(FadeTransform(p2, p3), run_time=0.4)
        refus = texte("refusé", 20, ALERTE).next_to(m.case(42), UP, buff=0.1)
        self.play(Flash(m.case(42), color=ALERTE), FadeIn(refus), run_time=0.6)
        self.wait(0.8)
        self.play(FadeOut(refus), run_time=0.3)
        c1.move_to(m.case(3)); c2.move_to(m.case(35))
        self.play(m.peindre(41, BLEU), FadeIn(m.op(41, "1")), run_time=0.4)
        c1.move_to(m.case(6)); c2.move_to(m.case(38))
        refus2 = texte("refusé", 20, ALERTE).next_to(m.case(43), UP, buff=0.1)
        self.play(m.peindre(42, BLEU), FadeIn(m.op(42, "1")), Flash(m.case(43), color=ALERTE), FadeIn(refus2), run_time=0.5)
        self.play(FadeOut(refus2), run_time=0.3)
        self.wait(0.5)

        self.next_section("lâcher le verrou : y écrire 0")
        p4 = phrase("Tant que le verrou vaut ta couleur, la zone est à toi. Y écrire 0 la rend libre : l'autre peut alors le prendre.")
        self.play(FadeTransform(p3, p4), run_time=0.5)
        self.wait(2.0)
