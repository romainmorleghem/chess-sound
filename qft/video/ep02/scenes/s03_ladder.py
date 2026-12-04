"""s03 · L'échelle : opérateur nombre n̂ = a†a, n ≥ 0, a† monte (facteur √(n+1)), a descend (√n), a|0⟩ = 0,
|n⟩ = (a†)ⁿ/√n! |0⟩ ; création et annihilation : les quanta deviennent des particules."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, DashedLine, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from d02 import ladder
from manim import linear, smooth, LaggedStart, CurvedArrow, Flash, Indicate, ReplacementTransform

X0, Y0, DY = -4.3, -2.8, 0.85
RX = 2.9


class Ladder(Narrated):
    def construct(self):
        self.chapter("2.3 · The ladder")
        lad, yk = ladder(X0, Y0, n=6, w=1.8, dy=DY)
        dots = MathTex(r"\vdots", font_size=36, color=MUTED).move_to([X0, yk(5) + 0.6, 0])
        e1 = VGroup(eq(r"\hat n = \hat a^\dagger \hat a", size=F_EQ + 4),
                    eq(r"\hat H = \hbar\omega\Big(\hat n + \frac12\Big)", size=F_EQ),
                    eq(r"\hat n\,|n\rangle = n\,|n\rangle", size=F_EQ, color=GOLD)).arrange(DOWN, buff=0.4).move_to([RX, 1.0, 0])
        self.say("The combination eh dagger eh is so important that it gets its own name: the number operator, n hat. "
                 "The energy is h-bar omega times n hat plus one half.", Write(e1[0]), Write(e1[1]), run_time=2.5)
        self.say("Its eigenstates are written with a ket, the state n, and n will count the quanta on the ladder.",
                 Write(e1[2]), Create(lad), FadeIn(dots), run_time=2.0)
        pos = eq(r"n = \langle n|\hat a^\dagger\hat a|n\rangle = \big\|\hat a\,|n\rangle\big\|^2 \ge 0", size=40).move_to([RX, -2.2, 0])
        self.say("First, n can never be negative: it is the squared length of the state eh acting on n.", Write(pos))
        self.clear(e1, pos, hold=0.3)

        # ---------- monter et descendre
        up = eq(r"\hat n\,\big(\hat a^\dagger|n\rangle\big) = (n+1)\,\big(\hat a^\dagger|n\rangle\big)", size=38).move_to([RX, 2.0, 0])
        dn = eq(r"\hat n\,\big(\hat a\,|n\rangle\big) = (n-1)\,\big(\hat a\,|n\rangle\big)", size=38).next_to(up, DOWN, buff=0.35)
        up[0].set_color(GOLD); dn[0].set_color(BLUE)
        self.say("Next, using the commutator, one line of algebra shows that eh dagger acting on the state n gives a "
                 "state with one more quantum. And eh gives a state with one quantum less.", Write(up), Write(dn),
                 run_time=3.0)
        fac = aligned([(r"\hat a^\dagger|n\rangle", r"\sqrt{n+1}\;|n+1\rangle"), (r"\hat a\,|n\rangle", r"\sqrt{n}\;|n-1\rangle")],
                      size=F_EQ, buff=0.35).move_to([RX, -0.6, 0])
        fac[0][0].set_color(GOLD); fac[1][0].set_color(BLUE)
        self.say("With normalized states, the exact rule includes a square-root factor: root n plus one going up, root "
                 "n going down.", Write(fac))
        self.play(Create(keybox(fac)), run_time=0.6)

        # bille sur l'échelle
        ball = Dot([X0, yk(0) + 0.14, 0], radius=0.14, color=GOLD).set_z_index(5)
        self.play(FadeIn(ball, scale=0.5), run_time=0.5)

        def hop(k1, k2, txt):
            side = -1 if k2 > k1 else 1
            a = CurvedArrow([X0 + side * 1.1, yk(k1), 0], [X0 + side * 1.1, yk(k2), 0], color=GOLD if k2 > k1 else BLUE,
                            angle=-side * 1.2 if k2 > k1 else side * 1.2, stroke_width=3)
            t = MathTex(txt, font_size=28, color=GOLD if k2 > k1 else BLUE).next_to(a, LEFT if side < 0 else RIGHT, buff=0.1)
            self.play(Create(a), FadeIn(t), ball.animate.move_to([X0, yk(k2) + 0.14, 0]), run_time=0.9)
            self.play(FadeOut(a), FadeOut(t), run_time=0.3)
        d = self.voice("Watch it act. Eh dagger: up one rung. Again. And again.")
        self.wait(0.3)
        for k, f in ((0, r"\hat a^\dagger:\ \sqrt1"), (1, r"\hat a^\dagger:\ \sqrt2"), (2, r"\hat a^\dagger:\ \sqrt3")):
            hop(k, k + 1, f)
        if d - 3 * 1.2 - 0.3 > 0.05:
            self.wait(d - 3 * 1.2 - 0.3)
        d = self.voice("Eh: down one rung. Down again. And down to the bottom.")
        for k, f in ((3, r"\hat a:\ \sqrt3"), (2, r"\hat a:\ \sqrt2"), (1, r"\hat a:\ \sqrt1")):
            hop(k, k - 1, f)
        if d - 3 * 1.2 > 0.05:
            self.wait(d - 3 * 1.2)
        z = eq(r"\hat a\,|0\rangle = 0", size=F_EQ, color=RED).next_to(fac, DOWN, buff=0.6)
        self.say("Apply eh once more, on the lowest rung, and you get nothing at all: zero. There is no rung below. The "
                 "ladder has a floor.", Flash(ball, color=RED, flash_radius=0.4), FadeOut(ball, shift=0.8 * DOWN),
                 Write(z), run_time=1.6)
        self.clear(up, dn, fac, z, *[m for m in self.mobjects if m.__class__.__name__ == "SurroundingRectangle"], hold=0.3)

        # ---------- toute l'échelle à partir du vide
        build = eq(r"|n\rangle = \frac{\big(\hat a^\dagger\big)^n}{\sqrt{n!}}\;|0\rangle", size=56, color=GOLD).move_to([RX, 1.3, 0])
        self.say("Start from the floor, the state zero, and apply eh dagger n times. Every state on the ladder is built "
                 "this way. We never needed the Hermite polynomials.", Write(build))
        self.play(Create(keybox(build)), run_time=0.6)
        names = VGroup(VGroup(MathTex(r"\hat a^\dagger", font_size=40, color=GOLD), Tex("creation operator", font_size=F_TXT)).arrange(RIGHT, buff=0.3),
                       VGroup(MathTex(r"\hat a", font_size=40, color=BLUE), Tex("annihilation operator", font_size=F_TXT)).arrange(RIGHT, buff=0.3)
                       ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([RX, -1.0, 0])
        quanta = VGroup(*[Dot([X0 - 0.45 + 0.3 * i, yk(3) + 0.14, 0], radius=0.11, color=GOLD) for i in range(3)])
        self.say("Now think of each quantum h-bar omega as a particle. Then eh dagger creates a particle, and eh "
                 "annihilates one. They are called creation and annihilation operators. Here, three quanta: three "
                 "particles.", FadeIn(names), LaggedStart(*[FadeIn(q, scale=0.5) for q in quanta], lag_ratio=0.3),
                 run_time=2.5)
        punch = label(r"a wave problem has produced particles", size=36, color=GOLD).to_edge(DOWN, buff=0.45).shift(2.9 * RIGHT)
        self.say("A wave problem has spontaneously produced particles.", Write(punch))
        self.clear(hold=0.8)
