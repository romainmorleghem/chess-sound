"""s03 · Représentations : D(θ) = e^{−iJθ} ; trois objets tournés de θ = 0 → 4π : scalaire (D = 1), vecteur (revient à 2π),
spin ½ (D = diag(e^{−iθ/2}, e^{iθ/2}) : vaut −1 à 2π, +1 à 4π) ; même algèbre de Lie [J^i, J^j] = iε^{ijk}J^k (validé)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from manim import linear, smooth, Arc

XS = [-4.4, 0.0, 4.4]
Y = -0.4


class Representations(Narrated):
    def construct(self):
        self.chapter("9.3 · Representations")
        d = eq(r"D(\boldsymbol\theta) = \ee^{-\ii\,\vb J\cdot\boldsymbol\theta}", size=F_EQ + 4, color=GOLD, at=2.7)
        self.say("The same rotation can act on very different objects. For each, it is represented by a different matrix "
                 "D, and the generators J are matrices of different sizes.", Write(d))
        T = ValueTracker(0.0)
        heads = VGroup(*[VGroup(Tex(n, font_size=F_TXT + 2, color=c), MathTex(m, font_size=30, color=MUTED)).arrange(DOWN, buff=0.12)
                         .move_to([x, 1.5, 0]) for x, n, m, c in zip(XS, ("scalar", "vector", r"spin $\frac12$"),
                                                                       (r"D = 1", r"D = \mathbf R(\theta)", r"D = \ee^{-\ii\theta\sigma^z/2}"),
                                                                       (TEAL, GOLD, PURPLE))])

        def objs():
            t = T.get_value()
            g = VGroup()
            for x, c in zip(XS, (TEAL, GOLD, PURPLE)):
                g.add(Circle(radius=1.1, color=MUTED, stroke_width=1.5).move_to([x, Y, 0]))
            g.add(Dot([XS[0], Y, 0], radius=0.22, color=TEAL), MathTex("1", font_size=34, color=TEAL).move_to([XS[0], Y - 1.5, 0]))
            g.add(Arrow([XS[1], Y, 0], [XS[1] + 1.05 * np.cos(t), Y + 1.05 * np.sin(t), 0], buff=0, color=GOLD, stroke_width=5,
                        max_tip_length_to_length_ratio=0.15))
            ph = -t / 2
            g.add(Arrow([XS[2], Y, 0], [XS[2] + 1.05 * np.cos(ph), Y + 1.05 * np.sin(ph), 0], buff=0, color=PURPLE, stroke_width=5,
                        max_tip_length_to_length_ratio=0.15))
            g.add(MathTex(rf"\ee^{{-\ii\theta/2}} = {np.cos(ph):+.2f}{np.sin(ph):+.2f}\,\ii", font_size=30, color=PURPLE).move_to([XS[2], Y - 1.5, 0]))
            g.add(MathTex(rf"\theta = {t / np.pi:.2f}\,\pi", font_size=40).move_to([0, -2.8, 0]))
            return g
        O = always_redraw(objs)
        self.add(O)
        self.say("A scalar does not change at all: its matrix is just the number one. A vector turns with the rotation. "
                 "A spin one half object, like an electron, turns with half the angle.", FadeIn(heads))
        self.during("Rotate everything by one full turn. The vector is back where it started. But the spin one half "
                    "object has come back with a minus sign.", T.animate.set_value(2 * np.pi), rate_func=linear)
        self.during("It takes two full turns to bring it back to itself. A strange fact, and a true one.",
                    T.animate.set_value(4 * np.pi), rate_func=linear)
        self.clear(hold=0.3)
        self.remove(O)
        alg = eq(r"\big[J^i, J^j\big] = \ii\,\varepsilon^{ijk}J^k", size=60, color=GOLD, at=1.2)
        self.say("What all these representations share is the algebra of their generators: the commutator of two "
                 "generators is the third one. This is the Lie algebra of rotations. Whether J acts on wave functions, "
                 "on vectors, or on spinors, it obeys this same rule.", Write(alg),
                 speech="What all these representations share is the algebra of their generators: the commutator of two "
                        "generators is the third one. This is the Lee algebra of rotations. Whether J acts on wave "
                        "functions, on vectors, or on spinors, it obeys this same rule.")
        self.play(Create(keybox(alg)), run_time=0.6)
        self.clear(hold=0.8)
