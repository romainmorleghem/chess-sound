"""Épisode 10 — dessin des films de champ (e10)."""
from qc import np, VGroup, VMobject, DashedLine, MUTED, GOLD
from manim import Polygon
from e10 import X

XW, SW = 24.0, 6.4
SEL = np.abs(X) <= XW
XS = X[SEL]


def sx(x):
    return np.asarray(x) / XW * SW


def baseline(y):
    return DashedLine([-SW, y, 0], [SW, y, 0], color=MUTED, stroke_width=1.2, dash_length=0.08)


def plot(v, y, h, color=GOLD, width=3.5):
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_as_corners(np.c_[sx(XS), y + h * v[SEL], 0 * XS])
    return m


def filled(v, y, h, color, opacity=0.7):
    pts = [np.array([sx(x), y + h * a, 0]) for x, a in zip(XS[::3], v[SEL][::3])]
    return Polygon(*pts, np.array([SW, y, 0]), np.array([-SW, y, 0]), stroke_width=0, fill_color=color, fill_opacity=opacity)


def at(frames, s):
    """Film (liste de tuples) lu à l'indice fractionnaire s (le plus proche)."""
    return frames[int(np.clip(round(s), 0, len(frames) - 1))]
