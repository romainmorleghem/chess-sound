"""Épisode 00 — outils de dessin et physique partagés par les séquences (tout est exact, cf. prototypes/ep00_validate.py)."""
from qc import (np, VGroup, VMobject, Line, Dot, Arrow, DashedLine, MathTex, Tex, Rectangle, ManimColor,
                FG, MUTED, GRID, BG, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN)
from manim import ImageMobject


# ---------- paquets d'ondes de Klein–Gordon (1D, exacts : somme de modes, ω = √(k² + m²)) ----------
class Packet:
    def __init__(self, x0, k0, s, m=1.0, amp=1.0, nk=161):
        self.k = np.linspace(k0 - 6 / s, k0 + 6 / s, nk)
        self.w = np.sqrt(self.k ** 2 + m * m)
        a = np.exp(-(self.k - k0) ** 2 * s * s / 2) * np.exp(-1j * self.k * x0)
        self.a = amp * a / np.abs(a).sum()          # pic initial = amp
        self.v = (np.abs(a) ** 2 * self.k / self.w).sum() / (np.abs(a) ** 2).sum()

    def __call__(self, x, t):
        return (self.a[None, :] * np.exp(1j * (np.outer(x, self.k) - self.w[None, :] * t))).sum(1).real


class FieldLine:
    """Un champ scalaire 1D dessiné comme une courbe (hauteur = valeur) au-dessus d'une ligne de base pointillée."""

    def __init__(self, y=0.0, x0=-6.5, x1=6.5, L=13.0, h=1.2, n=500):
        self.y, self.x0, self.x1, self.h = y, x0, x1, h
        self.X = np.linspace(-L / 2, L / 2, n)
        self.sx = np.linspace(x0, x1, n)

    def base(self, color=MUTED):
        return DashedLine([self.x0, self.y, 0], [self.x1, self.y, 0], color=color, stroke_width=1.5, dash_length=0.08)

    def curve(self, vals, color=GOLD, width=3.5):
        m = VMobject(stroke_color=color, stroke_width=width)
        m.set_points_as_corners(np.c_[self.sx, self.y + self.h * vals, 0 * self.sx])
        return m

    def beads(self, vals, every=20, color=FG, r=0.035):
        idx = np.arange(0, len(self.sx), every)
        return VGroup(*[Dot([self.sx[i], self.y + self.h * vals[i], 0], radius=r, color=color) for i in idx])


# ---------- carte de couleur (champ scalaire 2D) ----------
def colormap(v):
    """v dans [-1, 1] → RGB uint8 (bleu ← fond → rouge), même carte que qc.diverging."""
    v = np.clip(v, -1, 1)
    bg = np.array([14, 17, 22]) / 255
    r = np.array([0xE4, 0x57, 0x2E]) / 255
    b = np.array([0x3F, 0x7F, 0xC8]) / 255
    t = np.abs(v)[..., None] ** 0.8
    out = np.where(v[..., None] >= 0, bg + (r - bg) * t, bg + (b - bg) * t)
    return (255 * out).astype(np.uint8)


def heat_image(vals, width, height, center=ORIGIN):
    img = ImageMobject(colormap(vals))
    img.stretch_to_fit_width(width).stretch_to_fit_height(height).move_to(center)
    return img


# ---------- diagramme de Minkowski ----------
class Minkowski:
    """Plan (x, t) : 1 unité physique = `u` unités de scène, centré en `c`."""

    def __init__(self, c=ORIGIN, u=1.0, R=3.0):
        self.c, self.u, self.R = np.array(c, dtype=float), u, R

    def p(self, x, t):
        return self.c + self.u * np.array([x, t, 0.0])

    def axes(self):
        R = self.R
        g = VGroup(Arrow(self.p(-R, 0), self.p(R, 0), buff=0, color=MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.03),
                   Arrow(self.p(0, -R), self.p(0, R), buff=0, color=MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.03))
        lab = VGroup(MathTex("x", font_size=34, color=MUTED).next_to(self.p(R, 0), DOWN, buff=0.12),
                     MathTex("t", font_size=34, color=MUTED).next_to(self.p(0, R), LEFT, buff=0.12))
        return VGroup(g, lab)

    def light(self):
        R = self.R * 0.95
        return VGroup(DashedLine(self.p(-R, -R), self.p(R, R), color=GOLD, stroke_width=2.5, dash_length=0.1),
                      DashedLine(self.p(-R, R), self.p(R, -R), color=GOLD, stroke_width=2.5, dash_length=0.1))

    def hyperbola(self, s2, color=GREEN, opacity=0.45, branch=1, n=120):
        """t² − x² = s2 (s2 > 0 : branche temporelle, s2 < 0 : branche spatiale), coupée au carré du diagramme."""
        R = self.R
        eta = np.linspace(-3, 3, n * 4)
        a = np.sqrt(abs(s2))
        if s2 > 0:
            x, t = a * np.sinh(eta), branch * a * np.cosh(eta)
        else:
            x, t = branch * a * np.cosh(eta), a * np.sinh(eta)
        keep = (abs(x) <= R) & (abs(t) <= R)
        m = VMobject(stroke_color=color, stroke_width=2, stroke_opacity=opacity)
        m.set_points_as_corners([self.p(xx, tt) for xx, tt in zip(x[keep], t[keep])])
        return m

    def grid(self, v, color=TEAL, opacity=0.35, n=6, step=0.5):
        """Lignes t̄ = cste et x̄ = cste de l'observateur de vitesse v, coupées au carré du diagramme."""
        G = 1 / np.sqrt(1 - v * v)
        R = self.R
        lines = VGroup()
        s = np.linspace(-4 * R, 4 * R, 400)
        for c in np.arange(-n, n + 1) * step:
            for kind in (0, 1):
                if kind == 0:   # x̄ = c : x = v t + c/γ
                    tt = s; xx = v * tt + c / G
                else:           # t̄ = c : t = v x + c/γ
                    xx = s; tt = v * xx + c / G
                keep = (abs(xx) <= R) & (abs(tt) <= R)
                if keep.sum() < 2:
                    continue
                m = Line(self.p(xx[keep][0], tt[keep][0]), self.p(xx[keep][-1], tt[keep][-1]), color=color,
                         stroke_width=3 if c == 0 else 1.2, stroke_opacity=1.0 if c == 0 else opacity)
                lines.add(m)
        return lines


def boost(v, t, x):
    G = 1 / np.sqrt(1 - v * v)
    return G * (t - v * x), G * (x - v * t)


# ---------- rangée de phaseurs (onde plane complexe) ----------
def phasors(xs, phases, y, r=0.32, color=PURPLE, amp=None):
    amp = np.ones_like(xs) if amp is None else amp
    g = VGroup()
    for x, ph, a in zip(xs, phases, amp):
        c = np.array([x, y, 0.0])
        g.add(Line(c, c + r * a * np.array([np.cos(ph), np.sin(ph), 0]), color=color, stroke_width=3))
        g.add(Dot(c, radius=0.025, color=MUTED))
    return g
