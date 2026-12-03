"""s04 · Laisser l'ordinateur abaisser l'action (perles = trajet discrétisé, flot de gradient exact) → parabole ;
puis dérivation d'Euler–Lagrange (variation, intégration par parties, extrémités fixes) et retour de Newton."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL,
                UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e01 import TAU, TT, x_cl, ActionFlow
from manim import smooth, linear, Indicate, TransformMatchingTex, ReplacementTransform


class EulerLagrange(Narrated):
    def construct(self):
        self.chapter("1.4 · Euler--Lagrange")
        # ---------- l'ordinateur abaisse l'action
        F = ActionFlow(n=14, seed=3)
        ax, al = plain_axes((0, 2.15), (-0.6, 1.9), 6.2, 4.0, xl="t", yl="x", fs=32)
        VGroup(ax, al).move_to([-2.6, -0.3, 0])
        s = ValueTracker(0.0)

        def chain():
            x = F.at(s.get_value())
            pts = [ax.c2p(t, y) for t, y in zip(F.t, x)]
            g = VGroup(*[Line(pts[i], pts[i + 1], color=TEAL, stroke_width=3) for i in range(len(pts) - 1)])
            g.add(*[Dot(p, radius=0.07, color=FG if i in (0, len(pts) - 1) else TEAL) for i, p in enumerate(pts)])
            return g
        ch = always_redraw(chain)
        Sv = DecimalNumber(F.S(F.at(0)), num_decimal_places=3, include_sign=True, font_size=40, color=GOLD)
        Sv.add_updater(lambda m: m.set_value(F.S(F.at(s.get_value()))))
        rd = VGroup(MathTex("S =", font_size=40, color=GOLD), Sv).arrange(RIGHT, buff=0.15).move_to([4.3, 1.8, 0])
        Sv.add_updater(lambda m: m.next_to(rd[0], RIGHT, buff=0.15))
        self.say("Before doing any algebra, let us ask a computer. Chop time into small steps, and let the path be a "
                 "chain of beads. Its ends are pinned. The action is now an ordinary function of the bead heights.",
                 Create(ax), FadeIn(al), FadeIn(ch), FadeIn(rd))
        self.during("Let every bead slide downhill in the action, a little at a time.",
                    s.animate.set_value(0.25), rate_func=linear)
        exact = curve(ax, TT, x_cl(TT), GOLD, 3)
        self.during("The jagged chain smooths out, and settles onto the parabola of the thrown ball, exactly. "
                    "Making the action stationary really does reproduce Newton.", s.animate.set_value(30.0),
                    Create(exact), rate_func=smooth)
        self.clear(ax, al, ch, rd, exact, hold=0.3)
        self.remove(ch)

        # ---------- dérivation
        e1 = eq(r"\delta S = \int_0^\tau \Big(\frac{\partial L}{\partial x}\,\delta x"
                r" + \frac{\partial L}{\partial \dot x}\,\delta \dot x\Big)\,\dd t", size=F_EQ, at=2.3)
        self.say("Now the general case. The Lagrangian depends on position and velocity. Change the path by a small "
                 "amount delta x. The action changes through both.", Write(e1), run_time=2.5)
        e2 = eq(r"\int_0^\tau \frac{\partial L}{\partial \dot x}\,\frac{\dd}{\dd t}\delta x\,\dd t"
                r" = \Big[\frac{\partial L}{\partial \dot x}\,\delta x\Big]_0^\tau"
                r" - \int_0^\tau \frac{\dd}{\dd t}\frac{\partial L}{\partial \dot x}\,\delta x\,\dd t", size=38, at=0.7)
        self.say("The change in velocity is the time derivative of the change in position. Integrate that term by "
                 "parts.", Write(e2), run_time=2.5)
        zero = caption(r"$= 0$: the ends are fixed, $\delta x(0) = \delta x(\tau) = 0$", size=F_TXT, color=GOLD)
        zero.next_to(e2, DOWN, buff=0.35)
        self.say("The boundary term vanishes, because the ends of the path are pinned.", FadeIn(zero))
        e3 = eq(r"\delta S = \int_0^\tau \Big(\frac{\partial L}{\partial x}"
                r" - \frac{\dd}{\dd t}\frac{\partial L}{\partial \dot x}\Big)\,\delta x\,\dd t", size=F_EQ, at=-1.3)
        self.say("What is left is an integral of something times delta x.", Write(e3))
        self.say("For the action to be stationary, this must vanish for every possible nudge delta x. The only way is "
                 "for the bracket itself to be zero, at every instant.")
        self.clear(e1, e2, zero, e3, hold=0.2)
        el = eq(r"\frac{\partial L}{\partial x} - \frac{\dd}{\dd t}\frac{\partial L}{\partial \dot x} = 0", size=60, color=GOLD,
                at=1.2)
        elb = keybox(el)
        self.say("This is the Euler-Lagrange equation. Give it any Lagrangian, and it hands you the equation of motion.",
                 Write(el), Create(elb))
        ex = aligned([(r"L", r"\tfrac12 m\dot x^2 - V(x)"), (r"\frac{\partial L}{\partial x}", r"-V'(x)"),
                      (r"\frac{\partial L}{\partial \dot x}", r"m\dot x")], size=40, buff=0.25).move_to([-3.2, -1.7, 0])
        res = eq(r"\Longrightarrow\quad m\ddot x = -V'(x)", size=F_EQ + 4).move_to([3.4, -1.7, 0])
        self.say("Try it on the ball. Kinetic minus potential energy. Differentiate with respect to position, then "
                 "with respect to velocity.", FadeIn(ex))
        self.say("Out comes force equals mass times acceleration. Newton's law, from the principle of stationary "
                 "action.", Write(res))
        self.play(Indicate(res, color=GOLD), run_time=1.0)
        self.clear(hold=0.8)
