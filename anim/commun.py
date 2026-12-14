# Ce que les animations de l'atelier ASM partagent : les couleurs du runtime
# (asm-arena_runtime, css/style.css), la mémoire dessinée en grille de cases, un
# panneau de registres, du code écrit comme l'élève le tape, une phrase sous la
# figure, et le compteur à rouleaux pour les boucles (skill workshop-animation).
import math
from manim import *

FOND = "#15171f"
PANNEAU = "#1e2130"
CASE = "#2a2f45"          # une case à personne
BLEU = "#3d8bff"          # toi
ROUGE = "#e14b4b"         # le bot
BLANC = "#f2f2f2"
DOUX = "#9aa5c1"
ALERTE = "#ffcd75"
VERT = "#a7f070"
CIEL = "#73eff7"

config.background_color = FOND


def code(t, taille=30, couleur=BLANC):
    """Une ligne de code, en monospace, telle que l'élève la tape."""
    return Text(t, font="DejaVu Sans Mono", font_size=taille, color=couleur)


def texte(t, taille=24, couleur=BLANC):
    return Text(t, font="DejaVu Sans", font_size=taille, color=couleur)


def bloc_code(lignes, taille=24, couleur=BLANC):
    """Plusieurs lignes de code alignées à gauche, un Text par ligne."""
    largeur = code("x", taille).width
    groupe = VGroup(*[code(l.strip() if l.strip() else "·", taille, couleur) for l in lignes])
    groupe.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    gauche = groupe.get_left()[0]
    for ligne, t in zip(groupe, lignes):
        retrait = len(t) - len(t.lstrip(" "))
        ligne.shift(RIGHT * (gauche + retrait * largeur - ligne.get_left()[0]))
        if not t.strip():
            ligne.set_opacity(0)
    return groupe


def phrase(t, couleur=CIEL, taille=26):
    m = texte(t, taille, couleur)
    if m.width > config.frame_width - 1:
        m.scale_to_fit_width(config.frame_width - 1)
    return m.to_edge(DOWN, buff=0.4)


def titre(t, couleur=ALERTE, taille=28):
    m = texte(t, taille, couleur)
    if m.width > config.frame_width - 1:
        m.scale_to_fit_width(config.frame_width - 1)
    return m.to_edge(UP, buff=0.35)


def surligne(m, couleur=ALERTE, buff=0.08):
    return SurroundingRectangle(m, color=couleur, buff=buff, stroke_width=3)


class Memoire(VGroup):
    """La mémoire de l'arène : `cols` × `rows` cases numérotées de 0. Une case est
    un carré gris ; elle prend la couleur du programme qui y écrit. `op(i, txt)`
    écrit un mot dans la case (une instruction, ou un nombre)."""

    def __init__(self, cols=16, rows=8, cote=0.5, centre=DOWN * 0.9, taille_op=None):
        super().__init__()
        self.cols, self.rows, self.cote = cols, rows, cote
        self.n = cols * rows
        self.taille_op = taille_op or int(cote * 38)
        self.cases = VGroup()
        for i in range(self.n):
            r, c = divmod(i, cols)
            sq = Square(side_length=cote, fill_color=CASE, fill_opacity=1, stroke_color=FOND, stroke_width=2)
            sq.move_to(centre + RIGHT * (c - (cols - 1) / 2) * cote + DOWN * (r - (rows - 1) / 2) * cote)
            self.cases.add(sq)
        self.ops = {}
        self.add(self.cases)

    def case(self, i):
        return self.cases[i % self.n]

    def peindre(self, i, couleur):
        """L'animation : la case i prend la couleur."""
        return self.case(i).animate.set_fill(couleur, 1)

    def colorer(self, i, couleur):
        self.case(i).set_fill(couleur, 1)
        return self

    def op(self, i, txt, couleur=BLANC):
        """Écrit `txt` dans la case i (remplace ce qu'il y avait). Renvoie le Text."""
        self.retirer(i)
        t = code(txt, self.taille_op, couleur).move_to(self.case(i))
        if t.width > self.cote * 0.9:
            t.scale_to_fit_width(self.cote * 0.9)
        self.ops[i] = t
        self.add(t)
        return t

    def retirer(self, i):
        if i in self.ops:
            self.remove(self.ops[i])
            del self.ops[i]

    def point(self, i, couleur=BLANC):
        """Le point du départ d'un programme, en haut à droite de sa première case."""
        return Dot(radius=self.cote * 0.1, color=couleur).move_to(self.case(i).get_corner(UR) + (DL * self.cote * 0.16))

    def cadre(self, i, couleur=BLANC):
        """Le cadre de l'instruction en cours."""
        return SurroundingRectangle(self.case(i), color=couleur, buff=-0.03, stroke_width=3)

    def programme(self, i0, lignes, couleur=BLEU):
        """Pose un programme à partir de la case i0, une case par mot : l'opcode en clair,
        les opérandes plus discrets. `lignes` : des chaînes comme « SET @4 r0 » (une
        étiquette seule n'occupe pas de case). Renvoie la première case libre."""
        # première passe : la case de chaque étiquette, pour écrire les sauts en décalages
        etiquettes, c = {}, 0
        for l in lignes:
            mots = l.replace(",", " ").split()
            if mots and mots[0].endswith(":"):
                etiquettes[mots[0][:-1].lower()] = c
                mots = mots[1:]
            c += len(mots)
        i = i0
        for l in lignes:
            mots = l.replace(",", " ").split()
            if mots and mots[0].endswith(":"):
                mots = mots[1:]
            if not mots:
                continue
            base = i - i0
            for k, mot in enumerate(mots):
                if k > 0 and mots[0].upper().startswith("J") and mot.lower() in etiquettes:
                    d = etiquettes[mot.lower()] - base
                    mot = f"{d:+d}"
                self.colorer(i, couleur).op(i, mot, BLANC if k == 0 else DOUX)
                i += 1
        return i

    def positions_cercle(self, rayon=3.0, centre=DOWN * 0.3):
        """Les centres des cases rangées en cercle : la case 0 en haut, puis dans le sens des aiguilles."""
        return [centre + rayon * np.array([math.sin(TAU * i / self.n), math.cos(TAU * i / self.n), 0]) for i in range(self.n)]

    def numero(self, i, couleur=DOUX):
        return texte(str(i), int(self.cote * 30), couleur).move_to(self.case(i).get_corner(DR) + UL * self.cote * 0.17)


class Registres(VGroup):
    """Un panneau de registres : r0 … r3 et leurs valeurs, dans la couleur du programme."""

    LIBELLES = ("couleur", "taille", "départ", "")

    def __init__(self, valeurs, couleur=BLEU, nom="toi", taille=24, libelles=None):
        super().__init__()
        self.couleur, self.taille = couleur, taille
        self.titre = texte(nom, taille, couleur)
        self.noms = VGroup(*[code(f"r{i}", taille, DOUX) for i in range(len(valeurs))])
        self.vals = VGroup(*[code(str(v), taille, BLANC) for v in valeurs])
        libs = self.LIBELLES if libelles is None else libelles
        self.libs = VGroup(*[texte(l or " ", int(taille * 0.7), DOUX).set_opacity(1 if l else 0) for l in libs[:len(valeurs)]])
        lignes = VGroup(*[VGroup(n, v, l).arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
                          for n, v, l in zip(self.noms, self.vals, self.libs)])
        lignes.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        self.fond = RoundedRectangle(corner_radius=0.12, width=lignes.width + 0.6, height=lignes.height + 0.5,
                                     fill_color=PANNEAU, fill_opacity=1, stroke_color=couleur, stroke_width=2).move_to(lignes)
        self.titre.next_to(self.fond, UP, buff=0.12)
        self.add(self.fond, lignes, self.titre)

    def maj(self, i, v, couleur=BLANC):
        """L'animation qui change la valeur de r{i} ; son libellé de départ s'efface,
        comme dans l'arène : le programme a écrit dans le registre."""
        nouveau = code(str(v), self.taille, couleur).move_to(self.vals[i], aligned_edge=LEFT)
        ancien = self.vals[i]
        self.vals[i] = nouveau
        if i < len(self.libs):
            self.libs[i].set_opacity(0)
        return FadeTransform(ancien, nouveau)


def roule(cran):
    return cran


class Compteur(VGroup):
    """Un compteur à rouleaux, comme un compteur kilométrique (skill workshop-animation)."""

    HAUT = 1.25
    PAS = 0.78

    def __init__(self, nom, valeur, chiffres=1, couleur=ALERTE, legende=()):
        super().__init__()
        self.valeur, self.n = valeur, chiffres
        large = 0.37 + self.PAS * chiffres
        self.fenetre = RoundedRectangle(width=large, height=self.HAUT, corner_radius=0.12, stroke_color=couleur,
                                        stroke_width=3, fill_color=PANNEAU, fill_opacity=1)
        c = self.fenetre.get_center()
        self.rouleaux = VGroup(*[VGroup(*[Text(str(d), font="DejaVu Sans Mono", font_size=56, color=couleur) for d in range(10)])
                                 for _ in range(chiffres)])
        caches = VGroup(*[Rectangle(width=large + 0.4, height=self.HAUT, fill_color=FOND, fill_opacity=1, stroke_width=0)
                          .next_to(self.fenetre, sens, buff=0) for sens in (UP, DOWN)])
        bord = self.fenetre.copy().set_fill(opacity=0)
        traits = VGroup(*[Line(c + RIGHT * x + UP * self.HAUT / 2, c + RIGHT * x + DOWN * self.HAUT / 2, stroke_color=couleur,
                               stroke_width=1.5, stroke_opacity=0.35)
                          for x in [self.PAS * ((chiffres - 1) / 2 - i - 0.5) for i in range(chiffres - 1)]])
        self.nom = code(nom, 30, couleur).next_to(self.fenetre, UP, buff=0.25)
        self.legende = VGroup(*[texte(l, 20, DOUX) for l in legende]).arrange(DOWN, buff=0.1).next_to(self.fenetre, DOWN, buff=0.25)
        self.add(self.fenetre, self.rouleaux, caches, bord, traits, self.nom, self.legende)
        self.rouleaux.add_updater(self.rouler)
        self.rouler(self.rouleaux)

    def rouler(self, m):
        v = max(0.0, self.valeur())
        echelle = self.fenetre.height / self.HAUT
        for i, rouleau in enumerate(m):
            p = 10 ** i
            r = math.floor(v / p) + max(0.0, (v % p) - (p - 1)) if i else v
            place = self.fenetre.get_center() + RIGHT * self.PAS * echelle * ((self.n - 1) / 2 - i)
            vide = i > 0 and v < p
            for d, chiffre in enumerate(rouleau):
                ecart = (d - r + 5) % 10 - 5
                chiffre.move_to(place + DOWN * max(-1, min(1, ecart)) * self.fenetre.height)
                visible = abs(ecart) < 0.999 and not (vide and d == 0)
                chiffre.set_opacity(1 if visible else 0)
