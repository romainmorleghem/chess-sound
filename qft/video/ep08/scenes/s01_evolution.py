"""s01 · L'opérateur d'évolution U(t2, t1) : axe du temps avec flèches ; U(t,t) = 1 ; composition U(t3,t2)U(t2,t1) = U(t3,t1) ;
inverse = remonter le temps ; i dU/dt = HU ⇒ U = e^{−iH(t2−t1)} ; unitarité : état = composantes d'énergie (phaseurs qui
tournent chacun à sa vitesse E_n, longueurs fixes : norme conservée exactement)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from manim import linear, LaggedStart, CurvedArrow, Circle

XS = {"t1": -4.0, "t2": 0.0, "t3": 3.5}
Y = 0.2


class Evolution(Narrated):
    def construct(self):
        self.chapter("8.1 · The time-evolution operator")
        d = eq(r"\psi(t_2) = \hat U(t_2, t_1)\,\psi(t_1)", size=F_EQ + 4, color=GOLD, at=2.6)
        self.say("In Schrödinger's picture, the state at a later time is obtained from the state at an earlier time by "
                 "an operator, U of t two, t one: the time-evolution operator. It has two slots, a start and a stop.",
                 Write(d))
        ax = Arrow([-6.0, Y, 0], [6.2, Y, 0], buff=0, color=MUTED, stroke_width=2.5, max_tip_length_to_length_ratio=0.02)
        tk = VGroup(*[VGroup(Line([x, Y - 0.1, 0], [x, Y + 0.1, 0], color=FG), MathTex(rf"t_{i + 1}", font_size=32).next_to([x, Y, 0], DOWN, buff=0.2))
                      for i, x in enumerate(XS.values())])
        tl = MathTex(r"\text{time}", font_size=28, color=MUTED).next_to(ax, RIGHT, buff=0.1).shift(0.3 * UP)
        self.play(Create(ax), FadeIn(tk), FadeIn(tl), run_time=1.0)
        a12 = CurvedArrow([XS["t1"], Y + 0.25, 0], [XS["t2"], Y + 0.25, 0], angle=-1.0, color=TEAL, stroke_width=3)
        a23 = CurvedArrow([XS["t2"], Y + 0.25, 0], [XS["t3"], Y + 0.25, 0], angle=-1.0, color=TEAL, stroke_width=3)
        a13 = CurvedArrow([XS["t1"], Y - 0.6, 0], [XS["t3"], Y - 0.6, 0], angle=0.7, color=GOLD, stroke_width=3)
        l = VGroup(MathTex(r"\hat U(t_2, t_1)", font_size=30, color=TEAL).next_to(a12, UP, buff=0.05),
                   MathTex(r"\hat U(t_3, t_2)", font_size=30, color=TEAL).next_to(a23, UP, buff=0.05),
                   MathTex(r"\hat U(t_3, t_1)", font_size=30, color=GOLD).next_to(a13, DOWN, buff=0.05))
        self.say("Evolving in two steps is the same as evolving in one: U of t three, t two, times U of t two, t one, is U "
                 "of t three, t one.", Create(a12), Create(a23), FadeIn(l[:2]), Create(a13), FadeIn(l[2]), run_time=2.5)
        back = CurvedArrow([XS["t2"], Y + 0.25, 0], [XS["t1"], Y + 0.25, 0], angle=1.0, color=RED, stroke_width=3)
        bl = MathTex(r"\hat U(t_1, t_2) = \hat U(t_2, t_1)^{-1}", font_size=30, color=RED).move_to([-2.0, -2.2, 0])
        one = MathTex(r"\hat U(t, t) = 1", font_size=30).move_to([3.4, -2.2, 0])
        self.say("Evolving from a time to itself does nothing. And running from t two back to t one undoes the evolution: "
                 "the inverse operator turns time back.", Create(back), FadeIn(bl), FadeIn(one))
        self.clear(hold=0.3)
        sd = eq(r"\ii\frac{\dd}{\dd t_2}\hat U(t_2, t_1) = \hat H\,\hat U(t_2, t_1)", size=F_EQ, at=2.6)
        ex = eq(r"\hat U(t_2, t_1) = \ee^{-\ii\hat H(t_2 - t_1)}", size=56, color=GOLD, at=1.2)
        self.say("Since every state obeys the Schrödinger equation, so does U itself. Integrate it, and U is an "
                 "exponential of the Hamiltonian.", Write(sd), Write(ex), run_time=2.5)
        self.play(Create(keybox(ex)), run_time=0.6)
        # unitarité : composantes d'énergie
        T = ValueTracker(0.0)
        En = [0.5, 1.5, 2.5, 3.5]
        amp = [0.8, 0.55, 0.4, 0.25]
        xs = [-4.5, -1.5, 1.5, 4.5]
        y0 = -1.8

        def clocks():
            g = VGroup()
            for x, E, a, c in zip(xs, En, amp, (TEAL, GOLD, PURPLE, RED)):
                ctr = np.array([x, y0, 0])
                ph = -E * T.get_value() + 0.4
                g.add(Circle(radius=0.85, color=MUTED, stroke_width=1.2).move_to(ctr),
                      Arrow(ctr, ctr + 0.85 * a / 0.8 * np.array([np.cos(ph), np.sin(ph), 0]), buff=0, color=c, stroke_width=4,
                            max_tip_length_to_length_ratio=0.2),
                      MathTex(rf"E_{len(g) // 3}", font_size=28, color=c).next_to(ctr, DOWN, buff=1.0))
            return g
        C = always_redraw(clocks)
        nm = MathTex(r"\hat U^\dagger\hat U = 1:\ \ \sum_n |c_n|^2 = \text{constant}", font_size=36, color=GREEN).move_to([0, -0.1, 0])
        self.add(C)
        self.during("Write the state as a sum of energy states. U simply turns each component, like a clock hand, at a "
                    "rate given by its energy. The hands spin, but their lengths never change: U is unitary, and total "
                    "probability is conserved.", FadeIn(nm), T.animate.set_value(8.0), rate_func=linear)
        self.clear(hold=0.6)
        self.remove(C)
