"""Épisode 02 — outils de dessin (ressorts, masses, échelles)."""
from qc import np, VGroup, Line, Dot, VMobject, MathTex, FG, MUTED, GOLD, RED, BLUE, TEAL, UP, DOWN, LEFT, RIGHT
from manim import Square, Circle


def zigzag(p0, p1, n=10, w=0.16, color=MUTED, width=2.5):
    """Ressort en zigzag entre deux points."""
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0
    L = np.linalg.norm(d)
    u = d / L
    nrm = np.array([-u[1], u[0], 0])
    s = np.r_[0, np.linspace(0.12, 0.88, 2 * n + 1), 1]
    off = np.r_[0, [w * (-1) ** i for i in range(2 * n + 1)], 0]
    pts = [p0 + si * d + oi * nrm for si, oi in zip(s, off)]
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_as_corners(pts)
    return m


def hanging(cx, y_ceil, y_mass, color=GOLD, size=0.5, n=12):
    """Masse suspendue à un ressort accroché au plafond."""
    sp = zigzag([cx, y_ceil, 0], [cx, y_mass + size / 2, 0], n=n)
    box = Square(side_length=size, color=color, fill_color=color, fill_opacity=0.85).move_to([cx, y_mass, 0])
    return VGroup(sp, box)


def ceiling(cx, y, half=0.5):
    return VGroup(Line([cx - half, y, 0], [cx + half, y, 0], color=FG, stroke_width=3),
                  *[Line([cx - half + 0.05 + 0.15 * i, y, 0], [cx - half + 0.2 + 0.15 * i, y + 0.15, 0], color=MUTED,
                         stroke_width=1.5) for i in range(int(2 * half / 0.15))])


def ladder(x0, y0, n=6, w=1.6, dy=0.75, color=GOLD, labels=True, fs=30):
    """Barreaux |0⟩ … |n−1⟩ ; renvoie (groupe, fonction y(n))."""
    g = VGroup()
    for k in range(n):
        y = y0 + k * dy
        g.add(Line([x0 - w / 2, y, 0], [x0 + w / 2, y, 0], color=color if k else MUTED, stroke_width=3))
        if labels:
            g.add(MathTex(rf"|{k}\rangle", font_size=fs).next_to([x0 + w / 2, y, 0], RIGHT, buff=0.2))
    return g, (lambda k: y0 + k * dy)
