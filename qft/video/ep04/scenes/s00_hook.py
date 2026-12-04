"""s00 · a†_p crée une particule d'impulsion définie, étalée dans toute la boîte ; pour créer une particule en un point,
on superpose les états d'impulsion avec la phase e^{−ipx} : la somme se resserre en un pic (noyau de Dirichlet exact)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e04 import kernel
from manim import linear, smooth

X0 = 0.25


class Hook(Narrated):
    def construct(self):
        ax, al = plain_axes((-0.5, 0.5), (-8, 32), 11.0, 4.2, xl="y", fs=32)
        VGroup(ax, al).move_to([0, -0.9, 0])
        Y = np.linspace(-0.5, 0.5, 1500)
        flat = curve(ax, Y, np.ones_like(Y), TEAL, 4)
        t1 = eq(r"\hat a^\dagger_{p}|0\rangle", size=F_EQ, color=TEAL).move_to([0, 2.6, 0])
        c1 = caption(r"one particle of momentum $p$: spread evenly over the whole box", size=F_TXT).next_to(t1, DOWN, buff=0.2)
        self.say("Eh dagger p creates a particle with a definite momentum. But a particle of definite momentum is a "
                 "plane wave: it is equally likely to be anywhere in the box.", Create(ax), FadeIn(al), Write(t1),
                 FadeIn(c1), Create(flat))
        M = ValueTracker(0)
        sp = always_redraw(lambda: curve(ax, Y, kernel(Y - X0, int(M.get_value())), GOLD, 3.5))
        mark = VGroup(Line(ax.c2p(X0, -8), ax.c2p(X0, -6.5), color=RED, stroke_width=3),
                      MathTex("x", font_size=32, color=RED).next_to(ax.c2p(X0, -8), DOWN, buff=0.1))
        t2 = eq(r"\sum_p \ee^{-\ii p x}\,\hat a^\dagger_p|0\rangle", size=F_EQ, color=GOLD).move_to(t1)
        c2 = caption(r"add many momenta, each with the phase $\mathrm{e}^{-\mathrm{i}px}$", size=F_TXT).next_to(t2, DOWN, buff=0.2)
        rd = always_redraw(lambda: MathTex(rf"{2 * int(M.get_value()) + 1}\ \text{{momenta}}", font_size=34, color=GOLD)
                           .move_to([4.6, 1.1, 0]))
        self.say("How do we create a particle at one particular point x? The same way we built a bump in the overture: "
                 "add up many momentum states, each with the right phase.", FadeOut(flat), FadeIn(mark),
                 FadeOut(t1), FadeOut(c1), Write(t2), FadeIn(c2))
        self.add(sp, rd)
        self.during("With one momentum, nothing is localized. Add more, and they reinforce each other at x, and cancel "
                    "everywhere else. The particle is being squeezed onto a single point.",
                    M.animate.set_value(15), rate_func=linear)
        self.clear(hold=0.4)
        self.remove(sp, rd)
        self.chapter("4 · Field operators")
        self.wait(0.5)
