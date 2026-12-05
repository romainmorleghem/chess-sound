"""s04 · Briser une symétrie : masse dépendant de la position (colline m²(x) = 1 + 3e^{−x²/2}) : E reste constante, P change
de signe (le paquet rebondit) ; masse qui pulse dans le temps (m² = 1 + 0.4 sin 2t) : P reste constant, E grandit."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw,
                FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption,
                F_EQ, F_TXT, F_NOTE)
from e10 import X, Lattice, run, mover, bump_mass, pulsing_mass
from d10 import plot, filled, baseline, at, sx, XS, SEL
from manim import linear

FX = run(Lattice(*mover(-12, 1.2, 1.0, +0.7), m2=bump_mass), 30.0, 10)
FT = run(Lattice(*mover(-5, 1.2, 1.0, +0.7), m2=pulsing_mass), 12.0, 10)


class Breaking(Narrated):
    def construct(self):
        self.chapter("10.4 · Breaking a symmetry")
        y = 0.0
        hill = filled(bump_mass(X, 0) - 1.0, -1.6, 0.35, RED, 0.5)
        hl = caption(r"mass larger here: $m^2(x) = 1 + 3\mathrm{e}^{-x^2/2}$", size=F_TXT, color=RED).move_to([0, -2.3, 0])
        S = ValueTracker(0)

        def draw(F, S_):
            t, f, H, E, P, _ = at(F, S_.get_value())
            return VGroup(plot(f, y, 1.2, TEAL),
                          MathTex(rf"E = {E:.3f}", font_size=36, color=GREEN).move_to([-3.0, 2.6, 0]),
                          MathTex(rf"P = {P:+.3f}", font_size=36, color=BLUE).move_to([3.0, 2.6, 0]))
        D = always_redraw(lambda: draw(FX, S))
        self.add(baseline(y), D)
        self.say("Now break a symmetry on purpose. Make the mass of the field depend on position: a hill in the middle. "
                 "Space is no longer the same everywhere.", FadeIn(hill), FadeIn(hl))
        self.during("The lump runs into the hill and is thrown back. Its momentum changes, and even reverses. But the "
                    "hill does not change with time, so the energy is still exactly conserved.",
                    S.animate.set_value(len(FX) - 1), rate_func=linear)
        self.clear(hill, hl, hold=0.3)
        self.remove(D)
        S2 = ValueTracker(0)
        D2 = always_redraw(lambda: draw(FT, S2))
        pl = always_redraw(lambda: MathTex(rf"m^2(t) = 1 + 0.4\sin 2t = {1 + 0.4 * np.sin(2 * at(FT, S2.get_value())[0]):.2f}",
                                           font_size=32, color=RED).move_to([0, -2.2, 0]))
        self.add(D2, pl)
        self.during("Now keep space uniform, but let the mass pulse in time. Momentum stays perfectly fixed. But energy "
                    "is no longer conserved: the pulsing pumps energy into the field.", S2.animate.set_value(len(FT) - 1),
                    rate_func=linear)
        msg = label(r"no symmetry, no conservation law", size=36, color=GOLD).move_to([0, -3.0, 0])
        self.say("No symmetry, no conservation law. Noether's theorem works in both directions.", FadeIn(msg))
        self.clear(hold=0.6)
        self.remove(D2, pl)
