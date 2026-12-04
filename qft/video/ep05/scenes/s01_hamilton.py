"""s01 · Du lagrangien au hamiltonien : impulsion canonique p = ∂L/∂q̇, H = pq̇ − L conservé (dérivation), H = énergie ;
équations de Hamilton ; portrait de phase du pendule H = p²/2 − cos q : lignes de niveau exactes, flèches du flot, trois
mouvements (oscillation, presque la séparatrice, révolution) intégrés par RK4 (H conservé à 1e−11)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e05 import rk4_path, pend_H
from d05 import contour_lines, flow_arrows
from manim import linear, LaggedStart, TransformMatchingTex


class Hamilton(Narrated):
    def construct(self):
        self.chapter("5.1 · The Hamiltonian")
        e1 = eq(r"\frac{\dd L}{\dd t} = \frac{\partial L}{\partial q}\dot q + \frac{\partial L}{\partial\dot q}\ddot q"
                r" = \frac{\dd}{\dd t}\Big(\frac{\partial L}{\partial\dot q}\Big)\dot q + \frac{\partial L}{\partial\dot q}\ddot q"
                r" = \frac{\dd}{\dd t}\Big(\frac{\partial L}{\partial\dot q}\,\dot q\Big)", size=36, at=2.5)
        self.say("Start from a Lagrangian that depends on a coordinate q and its velocity. Ask how it changes in time, "
                 "and use the Euler-Lagrange equation to replace the first term. Everything becomes a single time "
                 "derivative.", Write(e1), run_time=3.0)
        p = eq(r"p = \frac{\partial L}{\partial\dot q}", size=F_EQ + 2, color=TEAL).move_to([-3.4, 0.9, 0])
        c = eq(r"\frac{\dd}{\dd t}\big(p\,\dot q - L\big) = 0", size=F_EQ + 2).move_to([3.0, 0.9, 0])
        self.say("Call the quantity d L by d q dot the canonical momentum, p. Then p q dot minus L never changes: it is "
                 "conserved.", Write(p), Write(c))
        H = eq(r"H = p\,\dot q - L", size=60, color=GOLD, at=-0.7)
        self.say("That conserved quantity is the Hamiltonian. For a particle in a potential, it is simply the kinetic "
                 "plus the potential energy: the total energy.", Write(H))
        en = eq(r"L = \tfrac12 m\dot q^2 - V \;\Rightarrow\; H = \frac{p^2}{2m} + V", size=38).move_to([0, -2.1, 0])
        self.play(FadeIn(en), Create(keybox(H)), run_time=1.0)
        self.wait(1.0)
        self.clear(hold=0.3)

        heq = eq(r"\dot q = \frac{\partial H}{\partial p},\qquad \dot p = -\frac{\partial H}{\partial q}", size=F_EQ + 4,
                 color=GOLD).move_to([0, 2.8, 0])
        self.say("Written in terms of q and p, the motion obeys Hamilton's equations: two first-order equations, "
                 "perfectly symmetric up to a sign.", Write(heq))
        ax, al = plain_axes((-np.pi, np.pi), (-2.6, 2.6), 9.0, 4.6, xl="q", yl="p", fs=32)
        VGroup(ax, al).move_to([0, -0.9, 0])
        cl = contour_lines(ax, [-0.8, -0.4, 0.0, 0.5, 0.999, 1.6, 2.4])
        fa = flow_arrows(ax)
        pe = caption(r"pendulum: $H = \tfrac12 p^2 - \cos q$", size=F_TXT).next_to(heq, DOWN, buff=0.2)
        self.say("Take a pendulum. At every point of phase space, Hamilton's equations give a little arrow: where the "
                 "state goes next. Follow the arrows, and you stay on a curve of constant energy.", Create(ax), FadeIn(al),
                 FadeIn(pe), Create(cl), LaggedStart(*[FadeIn(a) for a in fa], lag_ratio=0.005), run_time=3.0)
        paths = [rk4_path(1.2, 0.0, 30.0, 3000), rk4_path(0.0, 1.98, 30.0, 3000), rk4_path(-np.pi, 2.2, 30.0, 3000)]
        cols = [GOLD, PURPLE, RED]
        T = ValueTracker(0.0)

        def wrap(P):
            q = (P[:, 0] + np.pi) % (2 * np.pi) - np.pi
            return q, P[:, 1]

        def dots():
            k = int(T.get_value() / 30.0 * 3000)
            g = VGroup()
            for P, c_ in zip(paths, cols):
                q, pp = wrap(P)
                g.add(Dot(ax.c2p(q[k], pp[k]), radius=0.1, color=c_))
            return g
        D = always_redraw(dots)
        self.add(D)
        self.during("Three pendulums: one swinging gently, one almost reaching the top, and one going right over and "
                    "around. Each state flows along its own energy curve, forever.", T.animate.set_value(22.0),
                    rate_func=linear)
        self.clear(hold=0.6)
        self.remove(D)
