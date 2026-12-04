"""s01 · L'oscillateur quantique : équation de Schrödinger, puits parabolique, niveaux E_n = (n + ½)ħω avec les fonctions
d'onde exactes, espacement ħω, énergie de point zéro ; superposition (ψ0 + ψ1)/√2 qui ballotte (<x> = cos ωt/√2)."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e02 import psi
from manim import linear, smooth, LaggedStart, Brace, DoubleArrow

NL = 6
AMP = 0.55                                 # hauteur d'affichage des fonctions d'onde (en unités d'énergie)


class QuantumOscillator(Narrated):
    def construct(self):
        self.chapter("2.1 · The quantum oscillator")
        sch = eq(r"\Big(-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2} + \frac12 K x^2\Big)\,\psi = E\,\psi", size=40,
                 at=2.9)
        self.say("Put the mass on a spring into quantum mechanics. The kinetic energy becomes a second derivative, the "
                 "spring adds its potential, one half K x squared, and we look for wave functions of definite energy.",
                 Write(sch), run_time=2.5)
        ax, al = plain_axes((-4.6, 4.6), (0, 6.4), 7.4, 5.2, xl="x", yl="E", fs=32)
        VGroup(ax, al).move_to([-2.4, -0.75, 0])
        X = np.linspace(-4.6, 4.6, 600)
        well = curve(ax, X[np.abs(X) <= np.sqrt(2 * 6.3)], 0.5 * X[np.abs(X) <= np.sqrt(2 * 6.3)] ** 2, MUTED, 3)
        self.say("The potential is a parabola.", Create(ax), FadeIn(al), Create(well))
        levels, waves = VGroup(), VGroup()
        for n in range(NL):
            E = n + 0.5
            xt = np.sqrt(2 * E)
            levels.add(Line(ax.c2p(-xt, E), ax.c2p(xt, E), color=GOLD, stroke_width=2.5))
            w = VMobject(stroke_color=TEAL, stroke_width=3)
            w.set_points_as_corners([ax.c2p(x, E + AMP * psi(n, x)) for x in X])
            waves.add(w)
        nlab = VGroup(*[MathTex(rf"n = {n}", font_size=28, color=MUTED).next_to(ax.c2p(4.6, n + 0.5), RIGHT, buff=0.1)
                        for n in range(NL)])
        self.say("The solutions only exist for special energies, a ladder of levels. Each comes with its own wave "
                 "function, drawn here on its level: no node for the lowest, one node for the next, then two, and so "
                 "on.", LaggedStart(*[LaggedStart(Create(l), Create(w), lag_ratio=0.3) for l, w in zip(levels, waves)],
                                    lag_ratio=0.25), FadeIn(nlab), run_time=4.0)
        En = eq(r"E_n = \Big(n + \frac12\Big)\hbar\omega", size=F_EQ + 4, color=GOLD).move_to([4.4, 1.3, 0])
        om = eq(r"\omega = \sqrt{K/m}", size=36).next_to(En, DOWN, buff=0.35)
        self.say("And the energies are strikingly simple: n plus one half, times h-bar omega, where omega is the "
                 "classical frequency of the spring.", FadeOut(sch), Write(En), FadeIn(om))
        br = DoubleArrow(ax.c2p(-3.4, 2.5), ax.c2p(-3.4, 3.5), buff=0, color=FG, stroke_width=2.5,
                         max_tip_length_to_length_ratio=0.15)
        brl = MathTex(r"\hbar\omega", font_size=32).next_to(br, LEFT, buff=0.1)
        self.say("The rungs are evenly spaced, by exactly h-bar omega.", Create(br), FadeIn(brl))
        zp = DoubleArrow(ax.c2p(2.6, 0), ax.c2p(2.6, 0.5), buff=0, color=RED, stroke_width=2.5,
                         max_tip_length_to_length_ratio=0.3)
        zpl = MathTex(r"\tfrac12\hbar\omega", font_size=30, color=RED).next_to(zp, RIGHT, buff=0.1)
        zt = label(r"zero-point energy", size=F_TXT, color=RED).next_to(om, DOWN, buff=0.5)
        self.say("And the lowest one is not at the bottom of the well. Even in its ground state, the oscillator keeps "
                 "half a quantum of energy: the zero-point energy. A quantum spring can never be perfectly still.",
                 Create(zp), FadeIn(zpl), FadeIn(zt))
        self.clear(*waves[2:], *levels[2:], *nlab[2:], br, brl, zp, zpl, zt, hold=0.4)

        # ---------- superposition qui ballotte
        T = ValueTracker(0.0)

        def dens():
            t = T.get_value()
            ph = (psi(0, X) * np.exp(-0.5j * t) + psi(1, X) * np.exp(-1.5j * t)) / np.sqrt(2)
            m = VMobject(stroke_color=PURPLE, stroke_width=3.5, fill_color=PURPLE, fill_opacity=0.3)
            pts = [ax.c2p(x, 3.2 + 2.0 * p) for x, p in zip(X, np.abs(ph) ** 2)]
            m.set_points_as_corners(pts + [ax.c2p(X[-1], 3.2), ax.c2p(X[0], 3.2)])
            xm = np.cos(t) / np.sqrt(2)
            return VGroup(m, Line(ax.c2p(xm, 3.2), ax.c2p(xm, 4.6), color=FG, stroke_width=2.5))
        D = always_redraw(dens)
        sup = eq(r"\psi = \tfrac{1}{\sqrt2}\big(\psi_0 + \psi_1\big)", size=38, color=PURPLE).next_to(om, DOWN, buff=0.5)
        xm = eq(r"\langle x\rangle = \tfrac{1}{\sqrt2}\cos\omega t", size=36).next_to(sup, DOWN, buff=0.3)
        self.add(D)
        self.during("Mix the two lowest levels, half and half. The probability cloud now sloshes back and forth, and "
                    "its centre swings exactly like the classical mass, at frequency omega.", FadeIn(sup), FadeIn(xm),
                    T.animate.set_value(4 * np.pi), rate_func=linear)
        lump = VGroup(label(r"each step up the ladder:", size=F_TXT, color=GOLD),
                      label(r"one more lump $\hbar\omega$", size=F_TXT, color=GOLD)).arrange(DOWN, buff=0.15)
        lump.next_to(xm, DOWN, buff=0.6)
        self.during("Evenly spaced levels mean that adding energy is like adding identical lumps, each worth h-bar "
                    "omega. It is as if we were adding particles. Can we make that feeling precise? Yes, and without "
                    "solving a single differential equation.", FadeIn(lump), T.animate.set_value(8 * np.pi),
                    rate_func=linear)
        self.clear(hold=0.6)
        self.remove(D)
