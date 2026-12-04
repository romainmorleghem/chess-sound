"""s03 · Remplacer les étiquettes d'état par des opérateurs : seul le vide |0⟩ est gardé ; a†_{p_m} crée une particule
dans l'état p_m ; |21000⟩ = (a1†)²/√2! · a2† |0⟩ (validé) ; formule générale."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD, RED,
                BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, F_EQ,
                F_TXT, F_NOTE)
from d03 import Slots, ket_tex
from manim import LaggedStart, ReplacementTransform, Indicate, Flash


class Operators(Narrated):
    def construct(self):
        self.chapter("3.3 · Operators instead of labels")
        S = Slots(M=5, x0=-4.0, dx=2.0, y=-1.6)
        vac = eq(r"|0\rangle = |00000\rangle", size=F_EQ + 4).move_to([0, 2.4, 0])
        vl = caption("the vacuum: no particles at all", size=F_TXT).next_to(vac, DOWN, buff=0.2)
        self.say("Now the radical step. Keep only one special state, the vacuum, with no particles at all.",
                 Create(S.axis), Write(vac), FadeIn(vl))
        cre = eq(r"\hat a^\dagger_{p_m}\ \text{creates one particle in the state } p_m", size=36).move_to([0, 0.9, 0])
        self.say("And borrow the creation operators of the oscillators: eh dagger p m adds one particle in the momentum "
                 "state p m.", Write(cre))
        occ = [0, 0, 0, 0, 0]
        cur = eq(r"|0\rangle", size=F_EQ + 4, color=GOLD).move_to([0, -0.3, 0])
        self.play(FadeOut(vl), FadeIn(cur), run_time=0.5)
        dots = VGroup()
        d = self.voice("Apply it to the vacuum: one particle in p one. Again: two particles in p one. Then one in p two.")
        for i in (0, 0, 1):
            dt = Dot(S.spot(i, occ[i]), radius=0.13, color=GOLD)
            occ[i] += 1
            op = MathTex(rf"\hat a^\dagger_{{p_{i + 1}}}", font_size=34, color=GOLD).next_to(dt, UP, buff=0.3)
            new = eq(ket_tex(occ), size=F_EQ + 4, color=GOLD).move_to(cur)
            self.play(FadeIn(op, shift=0.2 * DOWN), FadeIn(dt, scale=0.4), ReplacementTransform(cur, new), run_time=1.0)
            self.play(FadeOut(op), run_time=0.3)
            cur = new
            dots.add(dt)
        if d - 3.9 > 0.05:
            self.wait(d - 3.9)
        ex = eq(r"|21000\rangle = \frac{1}{\sqrt{2!}}\big(\hat a^\dagger_{p_1}\big)^2\;\frac{1}{\sqrt{1!}}\,\hat a^\dagger_{p_2}\;|0\rangle",
                size=40).move_to(cur)
        self.say("With the right normalization factors from the oscillator, the square roots of factorials, the state is "
                 "written entirely with operators acting on the vacuum.", FadeOut(cre), ReplacementTransform(cur, ex),
                 run_time=1.8)
        gen = eq(r"|n_1 n_2 \dots\rangle = \prod_m \frac{1}{\sqrt{n_m!}}\big(\hat a^\dagger_{p_m}\big)^{n_m}\,|0\rangle",
                 size=F_EQ, color=GOLD).move_to([0, 0.9, 0])
        self.say("And in general: every state of any number of identical particles is a product of creation operators "
                 "acting on the vacuum. The wave functions have disappeared; operators do all the work.", Write(gen))
        self.play(Create(keybox(gen)), run_time=0.6)
        self.clear(hold=0.8)
