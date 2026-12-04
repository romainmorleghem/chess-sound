"""Épisode 03 — outils de dessin : axe des impulsions à cases, particules empilées, kets."""
from qc import np, VGroup, Line, Dot, MathTex, FG, MUTED, GOLD, TEAL, UP, DOWN, LEFT, RIGHT

SLOT_DY = 0.42


class Slots:
    """Axe horizontal avec M cases d'impulsion p_1 … p_M ; les particules s'empilent au-dessus."""

    def __init__(self, M=5, x0=-4.0, dx=2.0, y=-1.5, labels=True, sub="p"):
        self.M, self.x0, self.dx, self.y = M, x0, dx, y
        self.axis = VGroup(Line([x0 - 1.0, y, 0], [x0 + (M - 1) * dx + 1.0, y, 0], color=MUTED, stroke_width=2.5))
        for i in range(M):
            self.axis.add(Line([self.x(i), y - 0.08, 0], [self.x(i), y + 0.08, 0], color=MUTED, stroke_width=2))
            if labels:
                self.axis.add(MathTex(rf"{sub}_{i + 1}", font_size=30, color=MUTED).next_to([self.x(i), y, 0], DOWN, buff=0.18))

    def x(self, i):
        return self.x0 + i * self.dx

    def spot(self, i, level):
        """Position de la particule numéro `level` (0, 1, …) dans la case i."""
        return np.array([self.x(i), self.y + 0.3 + level * SLOT_DY, 0])

    def dots(self, occ, color=GOLD, r=0.13):
        g = VGroup()
        for i, n in enumerate(occ):
            for l in range(n):
                g.add(Dot(self.spot(i, l), radius=r, color=color))
        return g


def ket_tex(occ):
    return r"|" + "".join(str(n) for n in occ) + r"\rangle"
