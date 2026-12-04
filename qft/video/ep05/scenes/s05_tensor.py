"""s05 · Tenseur électromagnétique F_μν = ∂_μA_ν − ∂_νA_μ (matrice E/B colorée) ; ℒ = −¼F_μνF^μν = ½(E² − B²) ;
boost le long de x (curseur β) : les six composantes changent, B² − E² et E·B restent constants (validé) ;
ℒ − J^μA_μ → ∂_λF^{λμ} = J^μ ⇔ ∇·E = ρ, ∇×B − ∂E/∂t = J ; continuité ∂_μJ^μ = 0."""
from qc import (Narrated, np, VGroup, Line, Dot, Rectangle, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from e05 import boosted_EB
from manim import smooth, LaggedStart

E0 = np.array([0.3, 0.8, -0.2])
B0 = np.array([0.5, -0.1, 0.9])


class Tensor(Narrated):
    def construct(self):
        self.chapter("5.5 · The field tensor")
        Fd = eq(r"F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu", size=F_EQ + 2, at=2.7)
        self.say("Relativity prefers to package the electric and magnetic fields together. From the four-potential eh "
                 "mu, build the field tensor F mu nu, a four-dimensional version of the curl.", Write(Fd))
        M = MathTex(r"F_{\mu\nu} = \begin{pmatrix} 0 & E^1 & E^2 & E^3\\ -E^1 & 0 & -B^3 & B^2\\ -E^2 & B^3 & 0 & -B^1\\"
                    r" -E^3 & -B^2 & B^1 & 0\end{pmatrix}", font_size=40, substrings_to_isolate=["E^1", "E^2", "E^3", "B^1", "B^2", "B^3"])
        for k in ("E^1", "E^2", "E^3"):
            M.set_color_by_tex(k, RED)
        for k in ("B^1", "B^2", "B^3"):
            M.set_color_by_tex(k, BLUE)
        M.move_to([0, 0.4, 0])
        self.say("Its first row and column hold the electric field; the rest holds the magnetic field. Six numbers, "
                 "one object.", Write(M), run_time=2.0)
        Lg = eq(r"\mathcal L = -\frac14 F_{\mu\nu}F^{\mu\nu} = \frac12\big(\vb E^2 - \vb B^2\big)", size=F_EQ, color=GOLD, at=-2.3)
        self.say("Contract it with itself, and you get a number every observer agrees on. Minus one quarter of it is the "
                 "Lagrangian density of the electromagnetic field: one half of E squared minus B squared.", Write(Lg))
        self.play(Create(keybox(Lg)), run_time=0.6)
        self.clear(hold=0.4)

        # ---------- boost : composantes qui changent, invariants fixes
        Bt = ValueTracker(0.0)
        xs = [-5.0, -3.9, -2.8, -1.2, -0.1, 1.0]
        base = -0.4
        names = [r"E^1", r"E^2", r"E^3", r"B^1", r"B^2", r"B^3"]
        cols = [RED] * 3 + [BLUE] * 3

        def bars():
            E, B = boosted_EB(E0, B0, Bt.get_value())
            vals = np.r_[E, B]
            g = VGroup(Line([-5.6, base, 0], [1.6, base, 0], color=MUTED, stroke_width=1.5))
            for x, v, c in zip(xs, vals, cols):
                h = 1.6 * v
                if abs(h) > 1e-3:
                    g.add(Rectangle(width=0.7, height=abs(h), stroke_width=0, fill_color=c, fill_opacity=0.85)
                          .move_to([x, base + h / 2, 0]))
            return g
        Bb = always_redraw(bars)
        labs = VGroup(*[MathTex(nm, font_size=32, color=c).move_to([x, -3.3, 0]) for x, nm, c in zip(xs, names, cols)])

        def inv():
            E, B = boosted_EB(E0, B0, Bt.get_value())
            return VGroup(MathTex(rf"\beta = {Bt.get_value():+.2f}", font_size=38),
                          MathTex(rf"\vb B^2 - \vb E^2 = {B @ B - E @ E:+.4f}", font_size=36, color=GREEN),
                          MathTex(rf"\vb E\cdot\vb B = {E @ B:+.4f}", font_size=36, color=GREEN)
                          ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([4.6, 0.0, 0])
        Iv = always_redraw(inv)
        tt = label(r"the same field, seen by an observer moving along $x$", size=F_TXT).to_edge(UP, buff=0.85)
        self.add(Bb, Iv)
        self.say("Here are the six components of some electromagnetic field. Now watch it from a moving frame.",
                 FadeIn(labs), FadeIn(tt))
        self.during("Electric becomes partly magnetic, and magnetic partly electric: the components slosh into each "
                    "other. But B squared minus E squared, and E dot B, do not move at all.", Bt.animate.set_value(0.8),
                    rate_func=smooth)
        self.play(Bt.animate.set_value(-0.8), run_time=3.0)
        self.play(Bt.animate.set_value(0.0), run_time=1.5)
        self.clear(hold=0.3)
        self.remove(Bb, Iv)

        # ---------- équations de Maxwell
        Ls = eq(r"\mathcal L = -\frac14 F_{\mu\nu}F^{\mu\nu} - J^\mu A_\mu", size=F_EQ, at=2.6)
        self.say("Couple the field to charges and currents, J mu, and apply the Euler-Lagrange equation.", Write(Ls))
        mx = eq(r"\partial_\lambda F^{\lambda\mu} = J^\mu", size=60, color=GOLD, at=1.1)
        self.say("Out come Maxwell's equations with sources, in one compact line.", Write(mx))
        self.play(Create(keybox(mx)), run_time=0.6)
        two = aligned([(r"\nabla\cdot\vb E", r"\rho"), (r"\nabla\times\vb B - \frac{\partial\vb E}{\partial t}", r"\vb J")],
                      size=38, buff=0.3).move_to([0, -0.8, 0])
        self.say("Gauss's law, and the Ampere-Maxwell law.", FadeIn(two))
        ct = eq(r"\partial_\mu J^\mu = \frac{\partial\rho}{\partial t} + \nabla\cdot\vb J = 0", size=40, color=TEAL, at=-2.6)
        self.say("And a bonus: since F is antisymmetric, the current must obey the continuity equation. Charge is "
                 "conserved locally: it cannot vanish here and reappear over there; it has to flow.", Write(ct))
        self.clear(hold=0.8)
