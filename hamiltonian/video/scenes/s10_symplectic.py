"""s10 · The symplectic form: closed, non-degenerate (meaning), Darboux; values on the basis; J turns covectors into vectors;
picture: dH as a stack of level lines, J(dH) runs along them."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene, level_curves, flow, sample)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, always_redraw, Indicate


class Symplectic(Narrated):
    def construct(self):
        self.chapter("10 · The symplectic form")
        top = MathTex(r"\omega = d\lambda = dp_1\wedge dq^1 + \dots + dp_n\wedge dq^n", font_size=42, color=GOLD).to_edge(UP, buff=0.9)
        self.say("Here is omega again, now with n degrees of freedom: a sum of area forms, one for each pair, position and "
                 "its own momentum. It measures the areas of the shadows of a parallelogram on each q i p i plane.", Write(top))
        props = VGroup(Tex(r"\textbf{closed}: \ $d\omega = 0$", font_size=34),
                       Tex(r"\textbf{non-degenerate}: \ if $\omega(X, Y) = 0$ for all $Y$, then $X = 0$", font_size=34),
                       Tex(r"$(P, \omega)$ with both properties: a \textbf{symplectic manifold}", font_size=34, color=GOLD),
                       Tex(r"\textbf{Darboux:} near any point, coordinates exist in which $\omega = \sum dp_i\wedge dq^i$", font_size=30, color=MUTED)
                       ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(top, DOWN, buff=0.6)
        self.say("Omega has two properties. It is closed: d omega is zero, as we just saw.", Write(props[0]))
        self.say("And it is non-degenerate. That means no direction is invisible to omega: every non-zero vector has a "
                 "partner with which it spans a non-zero area. In the plane this is obvious. In higher dimensions it is a "
                 "real condition, and it forces the dimension to be even.", Write(props[1]))
        self.say("A space with such a form is called a symplectic manifold. Phase space is the first example; there are "
                 "many others.", Write(props[2]))
        self.say("And Darboux's theorem says that near any point, every symplectic form looks exactly like this one. There "
                 "is no local curvature, nothing to measure locally. All the interesting information is global.", Write(props[3]))
        self.clear(props)
        tab = MathTex(r"\omega\Big(\frac{\partial}{\partial p}, \frac{\partial}{\partial q}\Big) = 1,\qquad \omega\Big(\frac{\partial}{\partial q}, \frac{\partial}{\partial p}\Big) = -1,\qquad \omega(v, v) = 0", font_size=34).next_to(top, DOWN, buff=0.5)
        self.say("On the basis vectors: omega of d by d p and d by d q is one; in the reverse order, minus one; and any vector "
                 "with itself gives zero, a flat parallelogram.", Write(tab))
        J = VGroup(Tex(r"non-degenerate $\Rightarrow$ for each 1-form $\alpha$, a unique vector field $J(\alpha)$ with", font_size=32),
                   MathTex(r"\omega\big(X, J(\alpha)\big) = \alpha(X)\quad\text{for all } X", font_size=42, color=GOLD)
                   ).arrange(DOWN, buff=0.3).next_to(tab, DOWN, buff=0.5)
        self.say("Non-degeneracy has a crucial consequence: omega turns covectors into vectors.", Write(J[0]))
        self.say("Given a one-form alpha, there is exactly one vector J of alpha such that, for every X, omega of X and J of "
                 "alpha equals alpha of X. It is linear algebra: omega gives an invertible matrix.", Write(J[1]))
        cmp = VGroup(MathTex(r"J(dp) = a\,\frac{\partial}{\partial q} + b\,\frac{\partial}{\partial p}:\qquad X = \frac{\partial}{\partial p}:\ 1 = a,\qquad X = \frac{\partial}{\partial q}:\ 0 = -b", font_size=30),
                     MathTex(r"J(dp) = \frac{\partial}{\partial q},\qquad J(dq) = -\frac{\partial}{\partial p}", font_size=40, color=TEAL)
                     ).arrange(DOWN, buff=0.35).next_to(J, DOWN, buff=0.45)
        self.say("Let's compute it. Write J of d p as a d by d q plus b d by d p, and test the defining rule on the two basis "
                 "vectors. With X equal to d by d p we get a equals one; with d by d q, b equals zero.", Write(cmp[0]))
        self.say("So J of d p is d by d q, and in the same way, J of d q is minus d by d p. A momentum direction becomes a "
                 "position direction, and back with a minus sign: a quarter turn.", Write(cmp[1]))
        self.clear(top, tab, J, cmp)
        # image : dH et J(dH)
        ax, lab = phase_axes(w=7.0, h=4.6)
        ax.shift(2.6 * LEFT + 0.4 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        lev = level_curves(ax, [-0.9, -0.75, -0.6, -0.4, -0.2, 0.0, 0.25, 0.5, 0.75, 1.0, 1.3, 1.6, 2.0], opacity=0.55, color=RED)
        t, TH, P = flow(1.5, 0.0, 400, n=16000)
        s = self.clock(0.8)
        def xh():
            th, p = sample(t, TH, s.get_value())[0], sample(t, P, s.get_value())[0]
            o = to_scene(ax, th, p)[0]; v = np.array([p, -np.sin(th)])
            return VGroup(Arrow(o, to_scene(ax, th + 0.6 * v[0], p + 0.6 * v[1])[0], buff=0, color=GREEN, stroke_width=6, max_tip_length_to_length_ratio=0.25),
                          Dot(o, color=GOLD, radius=0.09))
        arr = always_redraw(xh)
        side = VGroup(Tex(r"$dH$: the stack of level lines of $H$", font_size=30, color=RED),
                      Tex(r"$X_H = J(dH)$: runs \emph{along} them", font_size=30, color=GREEN),
                      MathTex(r"dH(X_H) = \omega(X_H, X_H) = 0", font_size=34, color=GOLD)
                      ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).to_edge(RIGHT, buff=0.4).shift(0.3 * UP)
        self.say("Now apply this to the differential of the energy. Its stack of lines is the family of level curves of H, "
                 "in red.", Create(ax), FadeIn(lab), Create(lev), Write(side[0]))
        self.say("Turn it with J, and you get a vector field, in green, that runs along the level curves, never across them: "
                 "the quarter turn of chapter one, now with a precise meaning on any phase space.", FadeIn(arr), Write(side[1]))
        self.say("And why does it never cross them? Because d H of J d H is omega of a vector with itself, which is zero. "
                 "Conservation of energy is just the antisymmetry of omega.", Write(side[2]))
        self.wait(2.0)
        self.clear(ax, lab, lev, arr, side)
