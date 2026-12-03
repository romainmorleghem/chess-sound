"""s01 · Newton résout instant par instant ; la mécanique quantique veut le trajet entier. Énergies cinétique et
potentielle moyennes T̄, V̄ ; on déforme le vrai trajet (chute libre) : T̄ et V̄ changent avec la même pente."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL,
                UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, card, aligned, plain_axes, curve, F_EQ, F_TXT,
                F_NOTE)
from e01 import TAU, TT, x_cl, eta, averages
from manim import smooth, linear, MoveAlongPath, LaggedStart, DL, DR

EPS = np.linspace(-0.7, 0.7, 141)
TB = np.array([averages(x_cl(TT) + e * eta(TT)) for e in EPS])          # colonnes : T̄(ε), V̄(ε)


class Newton(Narrated):
    def construct(self):
        self.chapter("1.1 · The whole path")
        ax, al = plain_axes((0, 2.15), (-0.45, 1.6), 5.6, 3.6, xl=r"t", yl=r"x", fs=32)
        VGroup(ax, al).move_to([-3.4, 0.2, 0])
        A, B = Dot(ax.c2p(0, 0), color=FG), Dot(ax.c2p(TAU, 0), color=FG)
        AB = VGroup(MathTex("A", font_size=30).next_to(A, DL, buff=0.08), MathTex("B", font_size=30).next_to(B, DR, buff=0.08))
        tau = MathTex(r"\tau", font_size=30, color=MUTED).next_to(ax.c2p(TAU, 0), DOWN, buff=0.3)
        path = curve(ax, TT, x_cl(TT), GOLD, 4)
        self.say("Mechanics has the same flavour. Throw a ball up: it leaves the ground at A, and lands again at B, a "
                 "time tau later. We draw its height against time.", Create(ax), FadeIn(al), FadeIn(A), FadeIn(B),
                 FadeIn(AB), FadeIn(tau))
        ball = Dot(ax.c2p(0, 0), radius=0.1, color=GOLD)
        nw = eq(r"F = m\ddot x", size=F_EQ + 6).move_to([3.6, 2.0, 0])
        self.add(ball)
        self.during("Newton's way is to compute the path one instant at a time: force equals mass times "
                    "acceleration. Step by step, it tells you where the ball is at every moment.",
                    Write(nw), Create(path), MoveAlongPath(ball, path), rate_func=linear)
        self.remove(ball)
        alts = VGroup(*[curve(ax, TT, x_cl(TT) + c1 * eta(TT) + c2 * eta(TT, 2) + c3 * eta(TT, 3), MUTED, 2, 0.6)
                        for c1, c2, c3 in [(0.5, 0.2, 0), (-0.6, 0.1, 0.1), (0.2, -0.35, 0.15), (-0.3, -0.2, -0.2),
                                           (0.7, 0.3, -0.1)]])
        qm = card(r"quantum mechanics: we can check $A$ and $B$,", r"but \emph{in between} there is no definite path",
                  size=30).move_to([3.6, 0.2, 0])
        self.say("But quantum mechanics does not sit well with this. We can measure the particle at A, and again at "
                 "B, but in between it has no definite position. We need a way to talk about a whole path at once, "
                 "and to compare it with other paths.", FadeIn(qm), LaggedStart(*[Create(a) for a in alts], lag_ratio=0.2),
                 run_time=3.0)
        self.clear(nw, qm, alts, hold=0.3)

        # ---------- moyennes
        avg = aligned([(r"\bar T", r"\frac{1}{\tau}\int_0^\tau \tfrac12 m\,\dot x^2\,\dd t"),
                       (r"\bar V", r"\frac{1}{\tau}\int_0^\tau V(x)\,\dd t")], size=40, buff=0.35).move_to([3.5, 1.9, 0])
        avg[0][0].set_color(RED); avg[1][0].set_color(BLUE)
        self.say("Here are two numbers that describe a whole path: the average kinetic energy, T bar, and the average "
                 "potential energy, V bar. For the true path they always add up to the same total energy.", Write(avg),
                 run_time=2.5)
        # ---------- déformation
        E = ValueTracker(0.0)
        bent = always_redraw(lambda: curve(ax, TT, x_cl(TT) + E.get_value() * eta(TT), TEAL, 3.5))
        bx, bl = plain_axes((-0.75, 0.75), (-0.8, 2.3), 5.0, 3.1, xl=r"\varepsilon", fs=32)
        VGroup(bx, bl).move_to([3.5, -1.65, 0])
        cT = curve(bx, EPS, TB[:, 0], RED, 3)
        cV = curve(bx, EPS, TB[:, 1], BLUE, 3)
        tags = VGroup(MathTex(r"\bar T", font_size=32, color=RED).next_to(bx.c2p(0.7, TB[-1, 0]), LEFT, buff=0.1).shift(0.15 * UP),
                      MathTex(r"\bar V", font_size=32, color=BLUE).next_to(bx.c2p(-0.7, TB[0, 1]), RIGHT, buff=0.1).shift(0.25 * DOWN))

        def dots():
            e = E.get_value()
            Tb, Vb = averages(x_cl(TT) + e * eta(TT))
            return VGroup(Dot(bx.c2p(e, Tb), radius=0.07, color=RED), Dot(bx.c2p(e, Vb), radius=0.07, color=BLUE))
        dd = always_redraw(dots)
        epsl = eq(r"x(t) = x_{\text{true}}(t) + \varepsilon\,\eta(t)", size=34).next_to(ax, DOWN, buff=0.35)
        self.add(bent)
        self.say("Now deform the true path, by an amount epsilon, keeping the ends fixed at A and B, and watch both "
                 "averages.", FadeIn(epsl), Create(bx), FadeIn(bl), FadeIn(dd))
        self.during("Push the path up: the ball must move faster, and it spends more time high up, so both averages "
                    "grow. Push it down: both shrink.", Create(cT), Create(cV), FadeIn(tags),
                    E.animate.set_value(0.7), rate_func=smooth)
        self.play(E.animate.set_value(-0.7), run_time=3.0)
        self.play(E.animate.set_value(0.0), run_time=1.5)
        slope = (TB[71, 0] - TB[69, 0]) / (EPS[71] - EPS[69])
        tan = VGroup(*[Line(bx.c2p(-0.45, y0 - 0.45 * slope), bx.c2p(0.45, y0 + 0.45 * slope), color=c, stroke_width=2.5)
                       .set_opacity(0.9) for y0, c in ((TB[70, 0], RED), (TB[70, 1], BLUE))])
        same = label(rf"same slope at $\varepsilon = 0$: ${slope:.3f}$", size=F_TXT, color=GOLD).next_to(bx, UP, buff=0.1)
        self.say("And here is the remarkable thing. Right at the true path, the two curves have exactly the same "
                 "slope. Nudge the path a little, and the kinetic and the potential energy change by the same amount.",
                 Create(tan), FadeOut(avg), FadeIn(same))
        diff = eq(r"\delta\big(\bar T - \bar V\big) = 0", size=F_EQ, color=GOLD).move_to([3.5, 2.6, 0])
        self.say("So their difference does not change at all, to first order. Among all paths, the true one is "
                 "special: it makes T bar minus V bar stationary.", Write(diff))
        self.play(Create(keybox(diff)), run_time=0.6)
        self.clear(hold=0.8)
        self.remove(bent, dd)


