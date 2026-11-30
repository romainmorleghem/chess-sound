"""s07 · Stationary action in phase space: S(σ) = ∫ p dq − H dt, variation with q fixed at the ends ⇒ Hamilton's equations."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN,
                LEFT, RIGHT, PI, phase_axes, to_scene)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, smooth, SurroundingRectangle, DashedLine


class Action(Narrated):
    def construct(self):
        self.chapter("7 · Stationary action in phase space")
        ax, lab = phase_axes(xr=(-0.3, 3.3), yr=(-2.2, 2.2), w=4.4, h=3.8, xl="q", yl="p")
        ax.shift(4.5 * LEFT + 0.9 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        q1, q2 = 0.3, 2.9
        l1 = DashedLine(ax.c2p(q1, -2.1), ax.c2p(q1, 2.1), color=MUTED); l2 = DashedLine(ax.c2p(q2, -2.1), ax.c2p(q2, 2.1), color=MUTED)
        ll = VGroup(MathTex("q_1", font_size=28).next_to(l1, DOWN, buff=0.08), MathTex("q_2", font_size=28).next_to(l2, DOWN, buff=0.08))
        e = ValueTracker(0)
        s_ = np.linspace(0, 1, 120)
        def path():
            k = e.get_value()
            q = q1 + (q2 - q1) * s_ + 0.25 * k * np.sin(PI * s_)
            p = 1.4 * np.cos(PI * s_) * 0.8 + 0.6 + k * (0.7 * np.sin(2.3 * s_ + 1) - 0.2)
            m = VMobject(stroke_color=GOLD if abs(k) < 1e-3 else TEAL, stroke_width=4)
            m.set_points_smoothly(to_scene(ax, q, p))
            return m
        pa = always_redraw(path)
        dfn = VGroup(MathTex(r"\sigma(t) = \big(q(t), p(t)\big),\quad q(t_1) = q_1,\ q(t_2) = q_2", font_size=34),
                     MathTex(r"S(\sigma) = \int_{t_1}^{t_2}\big(p\,\dot q - H(q,p,t)\big)\,dt = \int_\sigma", r"p\,dq", r"- H\,dt", font_size=36, color=GOLD)
                     ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_corner(UR, buff=0.5).shift(0.4 * DOWN)
        self.say("Part one rested on the principle of stationary action. It has a phase-space version. Now a path is a "
                 "curve sigma in phase space, where q and p are independent functions of time.", Create(ax), FadeIn(lab), Create(pa), Write(dfn[0]), run_time=3)
        self.add(l1, l2, ll)
        self.say("Its action: the integral of p q dot minus H. Only the positions are fixed at the two ends; the momenta "
                 "are free.", Write(dfn[1]), FadeIn(VGroup(l1, l2, ll)))
        self.play(e.animate.set_value(1), run_time=1.2, rate_func=smooth)
        self.play(e.animate.set_value(-0.8), run_time=1.2, rate_func=smooth)
        self.play(e.animate.set_value(0), run_time=1.0, rate_func=smooth)
        pr = VGroup(MathTex(r"\delta S = \int_{t_1}^{t_2}\Big(\delta p\,\dot q + p\,\delta\dot q - \frac{\partial H}{\partial p}\delta p - \frac{\partial H}{\partial q}\delta q\Big)dt", font_size=30),
                    MathTex(r"= \int_{t_1}^{t_2}\Big[\delta p\,\Big(\dot q - \frac{\partial H}{\partial p}\Big) + \delta q\,\Big(-\dot p - \frac{\partial H}{\partial q}\Big)\Big]dt + \Big[p\,\delta q\Big]_{t_1}^{t_2}", font_size=30),
                    MathTex(r"\delta S = 0\ \ \forall\,\delta q,\delta p \quad\Longleftrightarrow\quad \dot q = \frac{\partial H}{\partial p},\quad \dot p = -\frac{\partial H}{\partial q}", font_size=36, color=GOLD)
                    ).arrange(DOWN, buff=0.4).next_to(dfn, DOWN, buff=0.5).to_edge(RIGHT, buff=0.4)
        self.say("Vary the path by delta q and delta p. To first order, the action changes by this integral.", Write(pr[0]))
        self.say("Integrate the p delta q dot term by parts. The boundary term vanishes, because delta q is zero at both "
                 "ends. Notice that nothing was needed on delta p.", Write(pr[1]), run_time=3)
        self.say("Since delta p and delta q are arbitrary, the action is stationary exactly when both brackets vanish: "
                 "Hamilton's equations, again. Phase space has its own variational principle.", Write(pr[2]))
        box = SurroundingRectangle(dfn[1][1], color=RED, buff=0.08)
        self.say("And look at the integrand: p d q. This one-form will turn out to be the seed of all the geometry. "
                 "To understand it, we need to know what kind of object p really is.", Create(box))
        self.play(FadeOut(VGroup(ax, lab, pa, l1, l2, ll, dfn, pr, box)), run_time=0.6)
