"""Outils de dessin partagés (v2) : tableau (z horizontal ≡ temps, x vertical), plaques percées, trajets, flèches,
figure d'intensité sur l'écran, et amplitudes par trajet calculées exactement (pisim)."""
import numpy as np
from manim import VGroup, Line, Dot, VMobject, Arrow, DashedLine, ORIGIN, RIGHT, UP
from pc import FG, MUTED, GOLD, TEAL, BLUE, RED, GREEN, PURPLE
from pisim import hole_nodes, free_gauss, kfree, walls_amplitude, slits

HB, S0 = 0.1, 0.1


class Board:
    def __init__(self, z1=12.0, xr=4.5, center=ORIGIN, width=8.0, height=4.4):
        self.z1, self.xr, self.c, self.W, self.H = z1, xr, np.asarray(center, float), width, height

    def p(self, z, x):
        return self.c + np.array([(z / self.z1 - 0.5) * self.W, x / (2 * self.xr) * self.H, 0])

    def wall(self, z, holes, color=MUTED, width=7):
        """Segments pleins de la plaque en z (les trous sont des intervalles en x)."""
        edges = [-self.xr] + [v for h in sorted(holes) for v in h] + [self.xr]
        g = VGroup()
        for a, b in zip(edges[::2], edges[1::2]):
            if b > a + 1e-6:
                g.add(Line(self.p(z, a), self.p(z, b), color=color, stroke_width=width))
        return g

    def screen(self, color=FG):
        return Line(self.p(self.z1, -self.xr), self.p(self.z1, self.xr), color=color, stroke_width=3)

    def source(self):
        return Dot(self.p(0, 0), radius=0.09, color=GOLD).set_z_index(5)

    def route(self, zs, xs, color=TEAL, width=2.0, opacity=1.0):
        m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
        m.set_points_as_corners([self.p(z, x) for z, x in zip(zs, xs)])
        return m

    def pattern(self, X, I, scale=1.3, color=GOLD, width=3, upto=None):
        """Intensité dessinée à droite de l'écran (I normalisée à 1 → `scale` unités)."""
        k = len(X) if upto is None else max(2, upto)
        m = VMobject(stroke_color=color, stroke_width=width)
        m.set_points_as_corners([self.p(self.z1, x) + np.array([0.12 + scale * i, 0, 0]) for x, i in zip(X[:k], I[:k])])
        return m


def chain(cs, origin, scale, colors=None, width=4, tip=0.25):
    """Flèches complexes cs mises bout à bout depuis origin. Renvoie (groupe, extrémité)."""
    g = VGroup(); o = np.asarray(origin, float).copy()
    for k, c in enumerate(cs):
        v = scale * np.array([c.real, c.imag, 0])
        col = colors[k % len(colors)] if colors else TEAL
        if np.linalg.norm(v) > 0.02:
            g.add(Arrow(o, o + v, buff=0, color=col, stroke_width=width, max_tip_length_to_length_ratio=tip,
                        max_stroke_width_to_length_ratio=12))
        o = o + v
    return g, o


def node_amplitudes(holes, z_wall, X, z_det):
    """Contributions de chaque point (nœud de quadrature) d'un mur unique, au point X de l'écran."""
    x, w, ids = hole_nodes(holes, dens=40, nmin=10)
    c = w * free_gauss(x, z_wall, HB, S0) * kfree(np.atleast_1d(X), x, z_det - z_wall, HB)[0]
    return x, c, ids


def intensity(walls, zs, X, z_det):
    """|A(X)|² normalisée, pour des plaques aux positions zs."""
    dts = list(np.diff([0] + list(zs) + [z_det]))
    A = walls_amplitude(walls, dts, X, HB, S0)
    I = abs(A) ** 2
    return I / I.max(), A


SEQ_COLORS = [GOLD, TEAL, BLUE, RED, GREEN, PURPLE]


def density_image(dens, color=(63, 200, 180), gamma=0.6, pct=99.5):
    """Image (lignes = x décroissant, colonnes = z) d'une carte de densité dens (nz, nx)."""
    from manim import ImageMobject
    from manim.constants import RESAMPLING_ALGORITHMS
    r = dens.T[::-1]
    a = np.clip(r / np.percentile(r, pct), 0, 1) ** gamma
    bg = np.array([14, 17, 22]); c = np.array(color)
    img = ImageMobject((bg + a[..., None] * (c - bg)).astype(np.uint8))
    img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
    return img


def place(img, p0, p1):
    """Étire l'image sur le rectangle de coins p0 (bas gauche) et p1 (haut droit)."""
    img.stretch_to_fit_width(p1[0] - p0[0]).stretch_to_fit_height(p1[1] - p0[1]).move_to((p0 + p1) / 2)
    return img.set_z_index(-1)


def eye(at, color=GOLD, s=0.22):
    """Petit œil (espion)."""
    from manim import Ellipse, Dot as _D
    return VGroup(Ellipse(width=2.2 * s, height=1.1 * s, color=color, stroke_width=3),
                  _D(radius=0.32 * s, color=color)).move_to(at).set_z_index(8)
