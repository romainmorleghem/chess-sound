"""s09 · The symplectic form ω = dλ = dp ∧ dq: oriented area, closed, non-degenerate; values on the basis; J : 1-forms → vectors."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene)
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, smooth, Polygon, DecimalNumber,
                   SurroundingRectangle)


class Symplectic(Narrated):
    def construct(self):
        self.chapter("9 · The symplectic form")
        top = VGroup(MathTex(r"\omega = d\lambda = dp_1\wedge dq^1 + \dots + dp_n\wedge dq^n", font_size=42, color=GOLD),
                     MathTex(r"(dp\wedge dq)(u, v) = dp(u)\,dq(v) - dq(u)\,dp(v)", font_size=34)).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.9)
        self.say("Differentiate the tautological form, and you get the most important object of the episode: omega, "
                 "the canonical symplectic form, d p wedge d q.", Write(top[0]))
        self.say("It is a two-form: it eats two tangent vectors and returns a number, linearly in each, and it changes "
                 "sign when you swap them.", Write(top[1]))
        ax, lab = phase_axes(xr=(-0.5, 3), yr=(-0.5, 2.6), w=4.4, h=3.6, xl="q", yl="p")
        ax.shift(4.3 * LEFT + 1.3 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        k = ValueTracker(0)
        def vecs():
            a = k.get_value()
            u = np.array([2.0, 0.4 + 0.6 * np.sin(a)]); v = np.array([0.6 + 0.8 * np.cos(a), 1.6])
            o = ax.c2p(0, 0); U = ax.c2p(*u); V = ax.c2p(*v); W = ax.c2p(*(u + v))
            return VGroup(Polygon(o, U, W, V, stroke_width=0, fill_color=PURPLE, fill_opacity=0.35),
                          Arrow(o, U, buff=0, color=BLUE, stroke_width=5), Arrow(o, V, buff=0, color=RED, stroke_width=5),
                          MathTex("u", font_size=30, color=BLUE).next_to(U, RIGHT, buff=0.08), MathTex("v", font_size=30, color=RED).next_to(V, UP, buff=0.08))
        vv = always_redraw(vecs)
        val = DecimalNumber(0, num_decimal_places=2, font_size=34, color=PURPLE)
        def upd(m):
            a = k.get_value(); u = np.array([2.0, 0.4 + 0.6 * np.sin(a)]); v = np.array([0.6 + 0.8 * np.cos(a), 1.6])
            m.set_value(u[1] * v[0] - u[0] * v[1])
        upd(val)
        vl = VGroup(MathTex(r"\omega(u, v) =", font_size=34, color=PURPLE), val).arrange(RIGHT, buff=0.15).next_to(ax, DOWN, buff=0.25)
        self.say("Its meaning: omega of u and v is the signed area of the parallelogram they span in the q p plane; with "
                 "n degrees of freedom, the sum of the areas projected on each q p plane.", Create(ax), FadeIn(lab), FadeIn(vv), FadeIn(vl), run_time=2)
        val.add_updater(upd)
        self.play(k.animate.set_value(2 * PI), run_time=4, rate_func=smooth)
        props = VGroup(Tex(r"\textbf{closed}: \ $d\omega = d\,d\lambda = 0$", font_size=28),
                       Tex(r"\textbf{non-degenerate}: \ $\omega(X, Y) = 0\ \forall Y \Rightarrow X = 0$", font_size=28),
                       Tex(r"a manifold with such an $\omega$: a \textbf{symplectic manifold}", font_size=28, color=GOLD),
                       Tex(r"Darboux: locally, every one looks like $\textstyle\sum dp_i\wedge dq^i$", font_size=28, color=MUTED)
                       ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(RIGHT, buff=0.3).shift(0.9 * DOWN)
        self.say("Two properties matter. Omega is closed: its exterior derivative vanishes, since d of d is zero. And it "
                 "is non-degenerate: the only vector paired to zero with everything is zero.", Write(props[:2]), run_time=3)
        self.say("A manifold with such a form is called symplectic, and by Darboux's theorem, locally they all look like "
                 "this one.", Write(props[2:]), run_time=3)
        self.play(FadeOut(VGroup(ax, lab, vv, vl, props)), run_time=0.6)
        tab = VGroup(MathTex(r"\omega\Big(\frac{\partial}{\partial p}, \frac{\partial}{\partial q}\Big) = 1,\quad \omega\Big(\frac{\partial}{\partial q}, \frac{\partial}{\partial p}\Big) = -1,\quad \omega\Big(\frac{\partial}{\partial q}, \frac{\partial}{\partial q}\Big) = \omega\Big(\frac{\partial}{\partial p}, \frac{\partial}{\partial p}\Big) = 0", font_size=30)
                     ).next_to(top, DOWN, buff=0.5)
        self.say("On the coordinate basis: omega of d by d p and d by d q is one, the reverse order gives minus one, and "
                 "a vector with itself gives zero.", Write(tab))
        J = VGroup(Tex(r"non-degenerate $\Rightarrow$ an isomorphism \ $J : \{\text{1-forms}\}\to\{\text{vector fields}\}$ on $T^*M$:", font_size=30),
                   MathTex(r"\omega\big(X, J(\alpha)\big) = \alpha(X)\quad\text{for all } X", font_size=40, color=GOLD)
                   ).arrange(DOWN, buff=0.3).next_to(tab, DOWN, buff=0.5)
        self.say("Being non-degenerate, omega turns one-forms into vectors: J of alpha is the unique vector with omega of X "
                 "and J alpha equal to alpha of X.", Write(J), run_time=3)
        cmp = VGroup(MathTex(r"J(dp) = a\,\frac{\partial}{\partial q} + b\,\frac{\partial}{\partial p}:\quad X = \frac{\partial}{\partial p} \Rightarrow 1 = a,\quad X = \frac{\partial}{\partial q} \Rightarrow 0 = -b", font_size=30),
                     MathTex(r"J(dp) = \frac{\partial}{\partial q},\qquad J(dq) = -\frac{\partial}{\partial p}", font_size=40, color=TEAL)
                     ).arrange(DOWN, buff=0.35).next_to(J, DOWN, buff=0.45)
        self.say("Test against the two basis vectors: J of d p is d by d q, and J of d q is minus d by d p.", Write(cmp), run_time=3)
        self.say("A momentum direction is turned into a position direction, and back with a minus sign: a quarter turn. "
                 "Remember chapter one?", cmp[1].animate.scale(1.1))
        self.play(FadeOut(VGroup(top, tab, J, cmp)), run_time=0.6)

