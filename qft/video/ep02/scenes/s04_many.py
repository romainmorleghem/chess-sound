"""s04 · Une généralisation triviale : N oscillateurs indépendants, chacun sa fréquence, son échelle et ses opérateurs ;
[a_k, a_q†] = δ_kq ; H = Σ ħω_k (a_k†a_k + ½) ; on ajoute des quanta un par un : |n1, n2, n3, n4⟩ ;
représentation en nombres d'occupation. Amplitude affichée ∝ √(n + ½) (énergie ∝ amplitude²)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from d02 import hanging, ceiling, ladder
from manim import linear, LaggedStart, Indicate, CurvedArrow, ReplacementTransform

XS = [-4.8, -1.6, 1.6, 4.8]
OM = [0.8, 1.25, 1.8, 2.5]
COLS = [TEAL, GOLD, PURPLE, RED]
Y_CEIL, Y_REST = 2.95, 1.3
LY0, LDY = -1.75, 0.36


class Many(Narrated):
    def construct(self):
        self.chapter("2.4 · Many oscillators")
        occ = [0, 0, 0, 0]
        T = ValueTracker(0.0)
        T.add_updater(lambda m, dt: m.increment_value(dt))
        self.add(T)
        ceils = VGroup(*[ceiling(x, Y_CEIL, half=0.45) for x in XS])

        def springs():
            t = T.get_value()
            return VGroup(*[hanging(x, Y_CEIL, Y_REST + 0.3 * np.sqrt(n + 0.5) * np.sin(w * t), color=c, size=0.42, n=9)
                            for x, w, n, c in zip(XS, OM, occ, COLS)])
        S = always_redraw(springs)
        oms = VGroup(*[MathTex(rf"\omega_{k + 1}", font_size=32, color=c).move_to([x, 0.55, 0])
                       for k, (x, c) in enumerate(zip(XS, COLS))])
        self.add(S)
        self.say("Now a trivial generalization: many oscillators, completely independent. One on your desk, one in the "
                 "kitchen, one in the park, each with its own frequency. They never talk to each other.",
                 FadeIn(ceils), FadeIn(S), FadeIn(oms), run_time=2.0)
        lads = VGroup(*[ladder(x, LY0, n=5, w=1.2, dy=LDY, color=c, labels=False)[0] for x, c in zip(XS, COLS)])

        def balls():
            return VGroup(*[Dot([x, LY0 + n * LDY + 0.1, 0], radius=0.1, color=c) for x, n, c in zip(XS, occ, COLS)])
        B = always_redraw(balls)
        ops = eq(r"\big[\hat a_k, \hat a_q^\dagger\big] = \delta_{kq}", size=40).move_to([0, -2.85, 0])
        self.say("Each one has its own ladder, and its own pair of operators, eh k and eh k dagger. Operators of "
                 "different oscillators simply ignore each other: their commutator is zero, unless k equals q.",
                 Create(lads), FadeIn(B), Write(ops), run_time=2.5)
        Hs = eq(r"\hat H = \sum_k \hbar\omega_k\Big(\hat a_k^\dagger \hat a_k + \frac12\Big)", size=40, color=GOLD).move_to(ops)
        self.say("The total energy is just the sum of the individual ones.", FadeOut(ops), Write(Hs))
        self.play(FadeOut(Hs), run_time=0.5)

        def ket():
            return MathTex(r"|" + ",\\,".join(str(n) for n in occ) + r"\rangle", font_size=48).move_to([0, -2.85, 0])
        K = always_redraw(ket)
        self.say("The ground state of everything, every oscillator on its lowest rung, is the vacuum.", FadeIn(K))

        def add(k, text=None, rt=0.9):
            occ[k] += 1
            a = MathTex(rf"\hat a_{k + 1}^\dagger", font_size=34, color=COLS[k]).next_to([XS[k], LY0 + (occ[k] + 0.5) * LDY, 0],
                                                                                         LEFT, buff=0.75)
            self.play(FadeIn(a, shift=0.2 * UP), Indicate(lads[k], color=COLS[k], scale_factor=1.05), run_time=rt)
            self.play(FadeOut(a), run_time=0.3)
        d = self.voice("Apply eh two dagger: one quantum appears in oscillator two, and nobody else notices.")
        add(1)
        self.wait(max(0.1, d - 1.2))
        d = self.voice("Two quanta in oscillator four. One in oscillator one. Three in oscillator three.")
        add(3, rt=0.6); add(3, rt=0.6); add(0, rt=0.6)
        add(2, rt=0.5); add(2, rt=0.5); add(2, rt=0.5)
        self.wait(max(0.1, d - 5.2))
        self.say("Notice the oscillators with more quanta swinging harder: their energy has grown.", run_time=0.1)
        occn = eq(r"|n_1, n_2, \dots, n_N\rangle = \prod_k \frac{\big(\hat a_k^\dagger\big)^{n_k}}{\sqrt{n_k!}}\;|0\rangle",
                  size=40, color=GOLD).move_to([0, -2.85, 0])
        self.remove(K)
        K0 = ket()
        self.add(K0)
        self.say("A state is completely described by a list of numbers: how many quanta sit in each oscillator. This "
                 "is the occupation number representation, and every state is built by creation operators acting on "
                 "the vacuum.", ReplacementTransform(K0, occn), run_time=1.5)
        self.play(Create(keybox(occn)), run_time=0.6)
        self.wait(0.8)
        T.clear_updaters()
        self.clear(hold=0.5)
        self.remove(S, B, T)


