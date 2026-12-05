"""s00 · La recette de Schrödinger : E = p²/2m, E → iħ∂_t, p → −iħ∇ ; onde plane « entrante » e^{−i(Et − p·x)} :
p̂φ = pφ, Êφ = Eφ (phaseurs qui tournent dans le sens horaire, crêtes qui avancent)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from manim import linear, LaggedStart, TransformMatchingTex


def phasor_row(xs, phases, y, r=0.3, color=GOLD):
    g = VGroup()
    for x, ph in zip(xs, phases):
        c = np.array([x, y, 0.0])
        g.add(Line(c, c + r * np.array([np.cos(ph), np.sin(ph), 0]), color=color, stroke_width=3), Dot(c, radius=0.025, color=MUTED))
    return g


class Hook(Narrated):
    def construct(self):
        e1 = eq(r"E = \frac{\vb p^2}{2m}", size=F_EQ + 6, at=2.4)
        self.say("Here is how Schrödinger found his equation. Start from the energy of a free particle: p squared over "
                 "two m.", Write(e1))
        sub = eq(r"E \to \ii\hbar\frac{\partial}{\partial t},\qquad \vb p \to -\ii\hbar\nabla", size=F_EQ, color=PURPLE, at=1.0)
        self.say("Then turn energy and momentum into operators, derivatives in time and in space.", Write(sub))
        sch = eq(r"\ii\hbar\frac{\partial\phi}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\phi", size=F_EQ + 6, color=GOLD, at=-0.6)
        self.say("Let them act on a wave function, and you have the Schrödinger equation.", Write(sch))
        self.play(Create(keybox(sch)), run_time=0.6)
        self.clear(hold=0.3)

        pw = eq(r"\phi = N\,\ee^{-\ii(Et - \vb p\cdot\vb x)}", size=F_EQ + 4, at=2.5)
        T = ValueTracker(0.0)
        xs = np.linspace(-6, 6, 31)
        P, E = 1.6, 1.0
        row = always_redraw(lambda: phasor_row(xs, -(E * T.get_value() - P * xs), 0.6))
        ax, _ = plain_axes((-6.2, 6.2), (-1.2, 1.2), 12.4, 1.6)
        ax.move_to([0, -1.5, 0])
        re = always_redraw(lambda: curve(ax, np.linspace(-6, 6, 400), np.cos(-(E * T.get_value() - P * np.linspace(-6, 6, 400))),
                                         GOLD, 3))
        self.add(row, re)
        self.during("Its simplest solutions are plane waves. The phase turns clockwise in time, and the crests march "
                    "forward: a particle with positive energy E and momentum p, coming in.", Write(pw), Create(ax),
                    T.animate.set_value(8.0), rate_func=linear)
        ev = eq(r"\hat{\vb p}\,\phi = \vb p\,\phi,\qquad \hat E\,\phi = E\,\phi", size=40, color=GOLD, at=-3.0)
        self.during("The operators simply read off the momentum and the energy.", Write(ev), T.animate.set_value(12.0),
                    rate_func=linear)
        self.clear(hold=0.3)
        self.remove(row, re)
        self.chapter("6 · The Klein--Gordon equation")
        self.wait(0.5)
