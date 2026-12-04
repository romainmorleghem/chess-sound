"""s06 · Densité hamiltonienne : π = ∂ℒ/∂φ̇, ℋ = πφ̇ − ℒ ; corde : ℋ = ½ρφ̇² + ½𝒯φ'² ; impulsion de d'Alembert avec sa
densité d'énergie (cinétique + potentielle, égales) qui voyage, total constant (validé) ; champ EM : ℋ = ½(E² + B²) ;
bilan."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from manim import linear, LaggedStart, Polygon

RHO, TEN = 1.0, 4.0
V = np.sqrt(TEN / RHO)
XS = np.linspace(-6.5, 6.5, 600)


def phi(x, t):
    return np.exp(-(x + 4.5 - V * t) ** 2)


class Density(Narrated):
    def construct(self):
        self.chapter("5.6 · Energy density of a field")
        d = aligned([(r"\pi", r"\frac{\partial\mathcal L}{\partial\dot\phi}"), (r"\mathcal H", r"\pi\,\dot\phi - \mathcal L")],
                    size=F_EQ + 2, buff=0.35).move_to([-3.4, 2.2, 0])
        d[1][0].set_color(GOLD)
        self.say("For a field, everything happens point by point. The momentum conjugate to the field is pi, d curly L "
                 "by d phi dot, and the Hamiltonian density follows the same recipe as before: pi phi dot minus curly "
                 "L.", Write(d), run_time=2.5)
        hs = eq(r"\mathcal H = \tfrac12\rho\,\dot\phi^2 + \tfrac12\mathcal T\,(\nabla\phi)^2", size=40, color=GOLD).move_to([3.4, 2.2, 0])
        self.say("For a vibrating string, it is the kinetic energy density plus the stretching energy density.", Write(hs))
        T = ValueTracker(0.0)
        y0, yE = -0.5, -3.0

        def scene():
            t = T.get_value()
            u = XS + 4.5 - V * t
            f = np.exp(-u * u)
            kin = 0.5 * RHO * (2 * u * V * f) ** 2
            pot = 0.5 * TEN * (2 * u * f) ** 2
            s = VMobject(stroke_color=TEAL, stroke_width=4)
            s.set_points_as_corners(np.c_[XS, y0 + 1.3 * f, 0 * XS])
            k1 = Polygon(*[np.array([x, yE + 0.25 * k, 0]) for x, k in zip(XS, kin)], np.array([XS[-1], yE, 0]),
                         np.array([XS[0], yE, 0]), stroke_width=0, fill_color=RED, fill_opacity=0.7)
            p1 = Polygon(*[np.array([x, yE + 0.25 * (k + p), 0]) for x, k, p in zip(XS, kin, pot)],
                         *[np.array([x, yE + 0.25 * k, 0]) for x, k in zip(XS[::-1], kin[::-1])],
                         stroke_width=0, fill_color=BLUE, fill_opacity=0.7)
            tot = np.trapezoid(kin + pot, XS)
            return VGroup(s, k1, p1, MathTex(rf"H = \int \mathcal H\,\dd x = {tot:.4f}", font_size=34, color=GREEN)
                          .move_to([4.6, -1.7, 0]))
        S = always_redraw(scene)
        lg = VGroup(MathTex(r"\tfrac12\rho\dot\phi^2", font_size=30, color=RED), MathTex(r"\tfrac12\mathcal T\phi'^2", font_size=30, color=BLUE)
                    ).arrange(RIGHT, buff=0.5).move_to([-4.6, -1.7, 0])
        base = Line([-6.5, yE, 0], [6.5, yE, 0], color=MUTED, stroke_width=1.5)
        self.add(S)
        self.during("Send a pulse along the string. Below it, its energy density: the moving part in red, the stretched "
                    "part in blue, exactly equal for a travelling wave. The energy rides along with the pulse, and the "
                    "total never changes.", FadeIn(lg), Create(base), T.animate.set_value(4.5), rate_func=linear)
        self.remove(S)
        self.clear(hold=0.3)
        em = eq(r"\text{electromagnetic field:}\quad \mathcal H = \tfrac12\big(\vb E^2 + \vb B^2\big)", size=F_EQ, color=GOLD, at=1.2)
        self.say("The same recipe applied to electromagnetism gives the energy density of light: one half of E squared "
                 "plus B squared.", Write(em))
        md = eq(r"\phi(x, t) = \sum_k a_k\,\ee^{-\ii(\omega_k t - k x)}", size=F_EQ, at=-0.6)
        mc = caption(r"each mode: an oscillator; quantized, its quanta are particles", size=F_TXT).next_to(md, DOWN, buff=0.35)
        self.say("And any wave of the field is a sum of normal modes, each one a harmonic oscillator. Quantize the "
                 "oscillators, and their quanta are particles. For light, they are photons.", Write(md), FadeIn(mc))
        self.clear(hold=0.5)

        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"$p = \partial L/\partial\dot q$, \ $H = p\dot q - L$: the energy, conserved", GOLD),
            (r"Hamilton: $\dot q = \partial H/\partial p$, $\dot p = -\partial H/\partial q$: a flow in phase space", TEAL),
            (r"Poisson brackets $\{q, p\} = 1$ become commutators $[\hat q, \hat p] = \mathrm{i}\hbar$", PURPLE),
            (r"free relativistic particle: maximal proper time; charge: $\boldsymbol p = \gamma m\boldsymbol v + q\boldsymbol A$", FG),
            (r"$\mathcal L = -\frac14 F_{\mu\nu}F^{\mu\nu}$ gives Maxwell; \ $\mathcal H = \pi\dot\phi - \mathcal L$", RED)]]
                     ).arrange(DOWN, buff=0.4)
        self.say("Let us take stock. The Hamiltonian is the conserved energy, and it turns dynamics into a flow in "
                 "phase space. Poisson brackets become commutators. A free relativistic particle maximizes its proper "
                 "time. One compact Lagrangian contains all of Maxwell's equations. And fields have energy densities, "
                 "built with the same recipe.", LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6),
                 run_time=7.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
