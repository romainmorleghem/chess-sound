"""Épisode 07 — dessin des champs simulés (e07) : courbes, flèches (φ1, φ2), lecture de films précalculés."""
from qc import np, VGroup, Line, Dot, DashedLine, VMobject, MathTex, FG, MUTED, GOLD, TEAL, PURPLE
from e07 import X

XW = 16.0                      # fenêtre physique affichée : |x| ≤ XW
SW = 6.2                       # demi-largeur à l'écran
SEL = np.abs(X) <= XW
XS = X[SEL]


def sx(x):
    return x / XW * SW


def baseline(y, color=MUTED):
    return DashedLine([-SW, y, 0], [SW, y, 0], color=color, stroke_width=1.2, dash_length=0.08)


def plot(phi, y, h=1.0, color=GOLD, width=3.5, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    m.set_points_as_corners(np.c_[sx(XS), y + h * phi[SEL], 0 * XS])
    return m


def frame_at(frames, s):
    """Film précalculé, lu à la position fractionnaire s (interpolation linéaire)."""
    s = float(np.clip(s, 0, len(frames) - 1))
    i = int(np.floor(s)); j = min(i + 1, len(frames) - 1); w = s - i
    return (1 - w) * frames[i] + w * frames[j]


def arrows(phi2, y, every=12, r=0.95, color=TEAL, ghost=False):
    """Champ à deux composantes : à chaque site, une flèche (φ1, φ2) partant de la ligne de base."""
    g = VGroup()
    idx = np.flatnonzero(SEL)[::every]
    for i in idx:
        c = np.array([sx(X[i]), y, 0])
        v = r * np.array([phi2[i, 0], phi2[i, 1], 0])
        if ghost:
            g.add(Line(c, c + v, color=color, stroke_width=7, stroke_opacity=0.35))
        else:
            g.add(Line(c, c + v, color=color, stroke_width=3.5), Dot(c + v, radius=0.045, color=color))
    return g
