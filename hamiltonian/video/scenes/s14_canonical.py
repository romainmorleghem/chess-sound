"""s12 · Canonical transformations, generating functions, the Hamilton–Jacobi equation; the action as a function of the endpoint."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN, LEFT,
                RIGHT, PI, phase_axes, to_scene)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, smooth, Polygon, SurroundingRectangle


class Canonical(Narrated):
    def construct(self):
        self.chapter("14 · Canonical transformations and Hamilton-Jacobi")
        dfn = VGroup(Tex(r"\textbf{Definition.} A \textbf{canonical transformation} is a diffeomorphism $\phi : T^*M\to T^*M$ with $\phi^*\omega = \omega$.", font_size=30),
                     Tex(r"examples: \ $(q,p)\mapsto(\alpha q, p/\alpha)$; \ the oscillator's $(\tilde q,\tilde p)\mapsto(Q,P)$; \ every flow $\varphi_t$", font_size=30, color=TEAL)
                     ).arrange(DOWN, buff=0.3).to_edge(UP, buff=0.9)
        ax, lab = phase_axes(xr=(-0.3, 3.2), yr=(-0.3, 2.4), w=4.6, h=3.2, xl="q", yl="p")
        ax.shift(3.8 * LEFT + 1.6 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        a = ValueTracker(1.0)
        sq = always_redraw(lambda: Polygon(*[ax.c2p(a.get_value() * x, y / a.get_value()) for x, y in ((0.5, 0.5), (1.3, 0.5), (1.3, 1.3), (0.5, 1.3))],
                                           color=GOLD, fill_opacity=0.4, stroke_width=3))
        self.say("Chapter two found coordinates in which the oscillator became trivial. Changes of coordinates that "
                 "preserve omega are called canonical. In them, Hamilton's equations keep their form.", Write(dfn), Create(ax), FadeIn(lab), FadeIn(sq))
        self.play(a.animate.set_value(2.0), run_time=1.5, rate_func=smooth)
        self.play(a.animate.set_value(1.0), run_time=1.0, rate_func=smooth)
        gen = VGroup(MathTex(r"p\,dq - H\,dt = P\,dQ - K\,dt + dF(q, Q, t)", font_size=34),
                     MathTex(r"\Phi(q, P, t) = F + PQ:\quad d\Phi = p\,dq + Q\,dP + (K - H)\,dt", font_size=34),
                     MathTex(r"p = \frac{\partial\Phi}{\partial q},\quad Q = \frac{\partial\Phi}{\partial P},\quad K = H + \frac{\partial\Phi}{\partial t}", font_size=36, color=GOLD),
                     MathTex(r"\Phi = qP \ \Rightarrow\ \text{identity}", font_size=30, color=MUTED)
                     ).arrange(DOWN, buff=0.3).to_edge(RIGHT, buff=0.4).shift(1.2 * DOWN)
        self.say("How do we find them? Go back to the phase-space action of chapter seven, and write it in the old "
                 "variables and in the new ones.", Write(gen[0]))
        self.say("If the two integrands differ by the differential of some function F, then the two actions differ only by "
                 "the values of F at the two ends of the path. Varying the path does not change them, so both actions have "
                 "the same stationary paths: the same motions.")
        self.say("It is more convenient to use the old positions and the new momenta. Trade Q for P with a Legendre "
                 "transform, once again, and everything is encoded in a single function, Phi of q, P and t: the generating "
                 "function.", Write(gen[1]))
        self.say("Its derivatives give the old momenta, the new positions, and the new Hamiltonian. For instance, Phi "
                 "equals q P generates the identity.", Write(gen[2:]))
        self.clear(dfn, ax, lab, sq, gen)
        hj = VGroup(Tex(r"\textbf{The dream:} \ $K = 0$ \ $\Rightarrow$ \ $\dot P = 0,\ \dot Q = 0$: \ everything is constant.", font_size=32),
                    MathTex(r"\frac{\partial S}{\partial t} + H\Big(q, \frac{\partial S}{\partial q}, t\Big) = 0", font_size=50, color=GOLD),
                    Tex(r"the \textbf{Hamilton--Jacobi equation}", font_size=32, color=GOLD),
                    Tex(r"solve with $n$ constants $\alpha_i$ (the new momenta): \ $S(q, \alpha, t)$, \ then \ $\dfrac{\partial S}{\partial\alpha_i} = \beta^i$ \ (constant new positions)", font_size=30)
                    ).arrange(DOWN, buff=0.4).to_edge(UP, buff=1.0)
        self.say("Now the dream: choose the transformation so that the new Hamiltonian is zero. Then the new positions and "
                 "momenta are all constant. The motion has been completely undone.", Write(hj[0]))
        self.say("The condition on the generating function, renamed S, is a single partial differential equation: the "
                 "Hamilton-Jacobi equation.", Write(hj[1:3]))
        self.say("Find a solution depending on n constants, the new momenta. Its derivatives with respect to those "
                 "constants are the new positions, also constant. Solve these equations for q, and you have the motion.",
                 Write(hj[3]))
        act = VGroup(Tex(r"meaning of $S$: \ the action of the true path, as a function of its endpoint $(t_2, q_2)$", font_size=30, color=TEAL),
                     MathTex(r"dS = p\,dq - H\,dt\ \Rightarrow\ \frac{\partial S}{\partial q} = p,\ \ \frac{\partial S}{\partial t} = -H", font_size=34, color=TEAL)
                     ).arrange(DOWN, buff=0.3).next_to(hj, DOWN, buff=0.5)
        self.say("And S has a beautiful meaning: it is the action itself, computed along the true path, viewed as a "
                 "function of where and when the path ends. Its differential is p d q minus H d t, so it solves "
                 "Hamilton-Jacobi.", Write(act))
        self.clear(hj, act)
