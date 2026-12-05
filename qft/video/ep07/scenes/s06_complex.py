"""s06 · Champ scalaire complexe : ψ = (φ1 + iφ2)/√2, diagramme d'Argand ; ℒ = ∂ψ†∂ψ − m²ψ†ψ − g(ψ†ψ)² ;
U(1) : ψ → e^{iα}ψ (rotation d'Argand = rotation SO(2)) ; bilan."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, plain_axes, F_EQ, F_TXT, F_NOTE)
from manim import smooth, LaggedStart, Arc, DashedLine, UR, DR


class Complex(Narrated):
    def construct(self):
        self.chapter("7.6 · The complex scalar field")
        ax, al = plain_axes((-1.6, 1.6), (-1.6, 1.6), 4.6, 4.6, xl=r"\mathrm{Re}", yl=r"\mathrm{Im}", fs=30)
        VGroup(ax, al).move_to([-3.6, -0.3, 0])
        d = eq(r"\psi = \frac{1}{\sqrt2}\big(\phi_1 + \ii\phi_2\big),\qquad \psi^\dagger = \frac{1}{\sqrt2}\big(\phi_1 - \ii\phi_2\big)",
               size=36).move_to([2.6, 2.6, 0])
        A = ValueTracker(0.0)
        z0 = 1.0 * np.exp(0.5j)

        def pts():
            z = z0 * np.exp(1j * A.get_value())
            p, q = ax.c2p(z.real, z.imag), ax.c2p(z.real, -z.imag)
            return VGroup(Arrow(ax.c2p(0, 0), p, buff=0, color=GOLD, stroke_width=4),
                          Arrow(ax.c2p(0, 0), q, buff=0, color=PURPLE, stroke_width=4),
                          MathTex(r"\psi", font_size=32, color=GOLD).next_to(p, UR, buff=0.05),
                          MathTex(r"\psi^\dagger", font_size=32, color=PURPLE).next_to(q, DR, buff=0.05),
                          DashedLine(p, ax.c2p(z.real, 0), color=MUTED, stroke_width=1.2),
                          DashedLine(p, ax.c2p(0, z.imag), color=MUTED, stroke_width=1.2))
        P = always_redraw(pts)
        self.say("The two fields can be packed into a single complex field, psi: phi one along the real axis, phi two "
                 "along the imaginary axis. Psi dagger is its mirror image.", Create(ax), FadeIn(al), Write(d), FadeIn(P),
                 run_time=2.5)
        L = eq(r"\mathcal L = \partial^\mu\psi^\dagger\,\partial_\mu\psi - m^2\psi^\dagger\psi - g\,(\psi^\dagger\psi)^2",
               size=40, color=GOLD).move_to([2.6, 1.0, 0])
        self.say("In this language, the same theory reads like this: a complex scalar field. Two degrees of freedom, "
                 "one field.", Write(L))
        u1 = eq(r"\psi \to \ee^{\ii\alpha}\psi,\qquad \psi^\dagger \to \ee^{-\ii\alpha}\psi^\dagger", size=40, color=TEAL).move_to([2.6, -0.5, 0])
        rd = always_redraw(lambda: MathTex(rf"\alpha = {A.get_value():.2f},\quad \psi^\dagger\psi = {abs(z0) ** 2 / 1:.3f}",
                                           font_size=32, color=GREEN).move_to([2.6, -1.5, 0]))
        self.add(rd)
        self.during("The rotation of the dial is now just a change of phase: multiply psi by e to the i alpha, and psi "
                    "dagger by e to the minus i alpha. Every term contains psi dagger times psi, which does not change.",
                    Write(u1), A.animate.set_value(2.2), rate_func=smooth)
        nm = caption(r"phase rotations: the group U(1), the same as SO(2)", size=F_TXT, color=TEAL).move_to([2.6, -2.4, 0])
        self.say("This symmetry under phase changes is called U one. It is the same symmetry as before, in disguise.",
                 FadeIn(nm), A.animate.set_value(0.0), run_time=2.0)
        self.clear(hold=0.5)
        self.remove(P, rd)
        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"$\frac12(\partial\phi)^2$: massless waves, $E = |\boldsymbol p|$, no interaction", TEAL),
            (r"$-\frac12 m^2\phi^2$: Klein--Gordon, a gap $m$ in the dispersion", GOLD),
            (r"$+J\phi$: a source; static range $1/m$, radiates only if $\Omega > m$", RED),
            (r"$-\frac{\lambda}{4!}\phi^4$: nonlinear, waves scatter: interactions", PURPLE),
            (r"two fields or one complex field: a rotation symmetry, SO(2) $=$ U(1)", GREEN)]]).arrange(DOWN, buff=0.42)
        self.say("Let us take stock. A kinetic term alone gives massless, non-interacting waves. A quadratic potential "
                 "gives them a mass. A source term lets the outside world push on the field. A quartic term makes the "
                 "waves interact. And two fields, or one complex field, carry an internal symmetry.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6), run_time=7.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
