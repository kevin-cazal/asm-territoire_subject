# Partie 1, « Le programme qui s'écrase lui-même », outil « compter et s'arrêter » :
# DEC r2 retire 1 et pose sr ; JNZ encore repart tant que sr n'a pas Z ; STP arrête.
# L'exemple compte 3 tours sans peindre : la boucle qui peint reste à écrire.
#
#   capture.py anim anim/compter.py CompterEtSArreter -o img/outil-compter.webp --fps 30
from manim import *
from commun import *

LIGNES = ["SET r2 #3", "encore:", "DEC r2", "JNZ encore", "STP"]


class CompterEtSArreter(Scene):
    def construct(self):
        self.next_section("r2 compte les tours qui restent")
        t = titre("Compter, puis s'arrêter")
        prog = bloc_code(LIGNES, 30).move_to(LEFT * 3.8 + UP * 0.6)
        r2 = ValueTracker(3)
        cpt = Compteur("r2", r2.get_value, chiffres=1, legende=("tours", "restants")).scale(1.2).move_to(RIGHT * 2.2 + UP * 0.9)
        sr_val = ["–"]
        def sr_text():
            v = sr_val[0]
            return VGroup(code("sr", 30, DOUX), code(v, 44, VERT if v == "Z" else BLANC)).arrange(DOWN, buff=0.15)
        sr = always_redraw(lambda: sr_text().move_to(RIGHT * 5.2 + UP * 0.9))
        sr_leg = texte("l'état du dernier calcul", 20, DOUX).move_to(RIGHT * 5.2 + DOWN * 0.3)
        self.play(FadeIn(t), Write(prog), run_time=1.0)
        self.add(cpt, sr, sr_leg)
        surl = surligne(prog[0])
        self.play(Create(surl), run_time=0.4)
        p = phrase("SET r2 #3 : trois tours à faire.")
        self.play(FadeIn(p))
        self.wait(0.8)

        self.next_section("DEC r2 : un tour de moins, sr est posé")
        p2 = phrase("DEC r2 : r2 passe de 3 à 2. Le résultat n'est pas 0 : sr n'a pas Z.")
        self.play(FadeTransform(p, p2), surl.animate.become(surligne(prog[2])), run_time=0.4)
        self.play(r2.animate.set_value(2), run_time=0.6)
        sr_val[0] = "–"
        self.wait(0.5)

        self.next_section("JNZ encore : sr n'a pas Z, on repart")
        p3 = phrase("JNZ encore : « saute si pas zéro ». sr n'a pas Z : le programme repart à encore.")
        self.play(FadeTransform(p2, p3), surl.animate.become(surligne(prog[3])), run_time=0.4)
        self.wait(0.5)
        self.play(surl.animate.become(surligne(prog[1])), run_time=0.4)
        self.play(surl.animate.become(surligne(prog[2])), r2.animate.set_value(1), run_time=0.5)
        self.play(surl.animate.become(surligne(prog[3])), run_time=0.3)
        self.play(surl.animate.become(surligne(prog[1])), run_time=0.3)
        self.wait(0.3)

        self.next_section("r2 vaut 0 : sr a Z")
        p4 = phrase("DEC r2 : r2 passe de 1 à 0. Le résultat est 0 : sr a Z.", ALERTE)
        self.play(FadeTransform(p3, p4), surl.animate.become(surligne(prog[2])), r2.animate.set_value(0), run_time=0.6)
        sr_val[0] = "Z"
        self.play(Indicate(sr, color=VERT, scale_factor=1.3), run_time=0.8)
        self.wait(0.5)

        self.next_section("JNZ encore ne saute pas : STP")
        p5 = phrase("JNZ encore : sr a Z, pas de saut. L'instruction suivante est STP : le programme s'arrête après trois tours.")
        self.play(FadeTransform(p4, p5), surl.animate.become(surligne(prog[3])), run_time=0.4)
        self.wait(0.5)
        self.play(surl.animate.become(surligne(prog[4])), run_time=0.5)
        self.wait(1.6)
