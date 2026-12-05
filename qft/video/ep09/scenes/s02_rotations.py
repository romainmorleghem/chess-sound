"""s02 · Rotations : U(θ) = e^{−iĴ·θ}, Ĵ^z = −i ∂/∂θ ; U†p̂U = R(θ)p̂. Champs : un champ scalaire tourné = on déplace
seulement ses valeurs ; un champ de vecteurs : déplacer les positions ne suffit pas, il faut aussi tourner chaque flèche."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, Circle, Rectangle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from e09 import vec_field
from manim import smooth, LaggedStart

D0 = np.array([1.5, 0.3])
W0 = np.array([1.0, 0.25])
TH = 1.1
G = np.arange(-2.25, 2.3, 0.5)


def Rm(t):
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])


def panel(c, th, rotate_arrows, title, col):
    """Champ V'(x) = D·V(R⁻¹x) (D = R si rotate_arrows, sinon 1), sur une grille."""
    g = VGroup(Rectangle(width=4.0, height=4.0, color=MUTED, stroke_width=1.2).move_to(c),
               Tex(title, font_size=F_NOTE + 4, color=col).next_to(c + 2.0 * UP, UP, buff=0.12))
    Ri = Rm(-th)
    for x in G:
        for y in G:
            p = Ri @ np.array([x, y])
            amp = np.exp(-((p[0] - D0[0]) ** 2 + (p[1] - D0[1]) ** 2) / 0.9)
            if amp < 0.06:
                continue
            v = amp * (Rm(th) @ W0 if rotate_arrows else W0) * 0.8
            s = c + 0.85 * np.array([x, y, 0])
            g.add(Arrow(s, s + np.array([v[0], v[1], 0]), buff=0, color=col, stroke_width=3.5, max_tip_length_to_length_ratio=0.35,
                        max_stroke_width_to_length_ratio=12))
    g.add(Dot(c, radius=0.05, color=FG))
    return g


class Rotations(Narrated):
    def construct(self):
        self.chapter("9.2 · Rotations")
        R = aligned([(r"\hat U(\boldsymbol\theta)", r"\ee^{-\ii\hat{\vb J}\cdot\boldsymbol\theta}"),
                     (r"\hat J^z", r"-\ii\,\frac{\partial}{\partial\theta^z}"),
                     (r"\hat U^\dagger\,\hat{\vb p}\,\hat U", r"\mathbf R(\boldsymbol\theta)\,\hat{\vb p}")], size=F_EQ, buff=0.35)
        R.move_to([0, 0.8, 0])
        self.say("Rotations work the same way. Angular momentum generates rotations, so a rotation by an angle theta is "
                 "e to the minus i J dot theta. And the momentum operator, seen through a rotation, turns exactly like an "
                 "ordinary vector.", Write(R), run_time=3.0)
        self.clear(hold=0.3)
        c0, c1, c2 = np.array([-4.6, -0.6, 0]), np.array([0.0, -0.6, 0]), np.array([4.6, -0.6, 0])
        p0 = panel(c0, 0.0, True, "a vector field", FG)
        self.say("Now rotate a field. Here is a field of arrows, like a little gust of wind, centred to the right of the "
                 "origin.", FadeIn(p0))
        p1 = panel(c1, TH, False, "positions moved only", RED)
        self.say("Rotate it by moving every arrow to its new place. The gust is now in the right place, but it still "
                 "blows in the old direction. That is wrong.", FadeIn(p1))
        p2 = panel(c2, TH, True, "positions and arrows", GOLD)
        self.say("For a vector field, each arrow must also turn. Only then is the whole picture rotated.", FadeIn(p2))
        rule = eq(r"\hat U^\dagger(\theta)\,\hat{\vb V}(x)\,\hat U(\theta) = \mathbf R(\theta)\,\hat{\vb V}\big(\mathbf R^{-1}(\theta)x\big)",
                  size=38, color=GOLD, at=2.7)
        self.say("For a scalar field, moving the values is enough. For a vector field, a rotation matrix acts on the "
                 "components too. How a field transforms depends on what kind of object it is.", Write(rule))
        self.clear(hold=0.8)
