"""s02 · Opérateurs d'échelle : factoriser H, [x, p] = iħ, définitions de a et a†, [a, a†] = 1, H = ħω(a†a + ½).
Puis, avec ħ = m = ω = 1 : a† = (x − d/dx)/√2 appliqué pour de vrai : a†ψ0 = ψ1, a†ψ1 = √2 ψ2, et aψ0 = 0
(les deux morceaux x ψ0 et dψ0/dx s'annulent exactement)."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e02 import psi, deriv
from manim import linear, smooth, LaggedStart, Transform, ReplacementTransform, TransformMatchingTex, Indicate, \
    DashedVMobject, UR

X = np.linspace(-4.2, 4.2, 800)


class Operators(Narrated):
    def construct(self):
        self.chapter("2.2 · Raising and lowering")
        H = eq(r"\hat H = \frac{\hat p^2}{2m} + \frac12 m\omega^2 \hat x^2", size=F_EQ + 4, at=2.4)
        self.say("Write the energy with operators: x hat for position, p hat for momentum, and the spring constant "
                 "written as m omega squared.", Write(H))
        fac = eq(r"\frac12 m\omega^2\Big(\hat x - \frac{\ii}{m\omega}\hat p\Big)\Big(\hat x + \frac{\ii}{m\omega}\hat p\Big)",
                 size=F_EQ, at=0.9)
        self.say("A sum of two squares. With ordinary numbers, it would factorize, like x squared plus y squared "
                 "equals x minus i y, times x plus i y.", Write(fac))
        cm = eq(r"\hat x\hat p - \hat p\hat x = \ii\hbar", size=F_EQ, color=RED, at=-0.4)
        res = eq(r"= \hat H - \tfrac12\hbar\omega", size=F_EQ, at=-1.6)
        self.say("But in quantum mechanics, x and p do not commute: x p minus p x is i h-bar. Multiply out, and the "
                 "factorization almost works. It misses by exactly half a quantum.", FadeIn(cm), Write(res))
        self.clear(H, fac, cm, res, hold=0.3)

        defs = aligned([(r"\hat a", r"\sqrt{\frac{m\omega}{2\hbar}}\Big(\hat x + \frac{\ii}{m\omega}\hat p\Big)"),
                        (r"\hat a^\dagger", r"\sqrt{\frac{m\omega}{2\hbar}}\Big(\hat x - \frac{\ii}{m\omega}\hat p\Big)")],
                       size=F_EQ, buff=0.4).move_to([0, 1.8, 0])
        defs[0][0].set_color(BLUE); defs[1][0].set_color(GOLD)
        self.say("So the two factors are worth naming. With a convenient normalization, call them eh, and eh dagger. "
                 "They are each other's adjoint.", Write(defs), run_time=2.5)
        c1 = eq(r"\big[\hat a, \hat a^\dagger\big] = \hat a\hat a^\dagger - \hat a^\dagger\hat a = 1", size=F_EQ, at=-0.1)
        self.say("Their commutator, computed from x p minus p x equals i h-bar, is simply one.", Write(c1))
        Hf = eq(r"\hat H = \hbar\omega\Big(\hat a^\dagger\hat a + \frac12\Big)", size=60, color=GOLD, at=-1.9)
        self.say("And the energy takes a beautifully compact form: h-bar omega, times eh dagger eh, plus one half.",
                 Write(Hf))
        self.play(Create(keybox(Hf)), run_time=0.6)
        self.clear(hold=0.5)

        # ---------- a† agit vraiment sur les fonctions d'onde
        ax, al = plain_axes((-4.2, 4.2), (-1.25, 1.25), 8.4, 3.8, xl="x", fs=32)
        VGroup(ax, al).move_to([0, -0.9, 0])
        op = eq(r"\hat a^\dagger = \frac{1}{\sqrt2}\Big(x - \frac{\dd}{\dd x}\Big)", size=40, color=GOLD).move_to([-3.6, 2.6, 0])
        un = caption(r"($\hbar = m = \omega = 1$)", size=F_NOTE + 2).next_to(op, DOWN, buff=0.15)
        self.say("To see what eh dagger does, set h-bar, m and omega to one. Then eh dagger is just x, minus the "
                 "derivative, over root two. Let it act on the ground-state wave function.", Write(op), FadeIn(un),
                 Create(ax), FadeIn(al))
        p0 = curve(ax, X, psi(0, X), TEAL, 4)
        l0 = MathTex(r"\psi_0", font_size=36, color=TEAL).next_to(ax.c2p(0.4, psi(0, 0.4)), UR, buff=0.05)
        self.play(Create(p0), FadeIn(l0), run_time=1.2)
        xp = curve(ax, X, X * psi(0, X) / np.sqrt(2), RED, 2.5)
        dp = curve(ax, X, -deriv(psi(0, X), X) / np.sqrt(2), BLUE, 2.5)
        pl = VGroup(MathTex(r"\tfrac{1}{\sqrt2}\,x\,\psi_0", font_size=32, color=RED),
                    MathTex(r"-\tfrac{1}{\sqrt2}\,\psi_0'", font_size=32, color=BLUE)).arrange(DOWN, buff=0.15).move_to([4.6, 2.4, 0])
        self.say("Multiply by x: one piece. Take minus the slope: another piece. Here they happen to be equal.",
                 Create(xp), Create(dp), FadeIn(pl))
        r1 = curve(ax, X, (X * psi(0, X) - deriv(psi(0, X), X)) / np.sqrt(2), GOLD, 4)
        e1 = DashedVMobject(curve(ax, X, psi(1, X), FG, 2.5), num_dashes=70)      # ψ1 exact, en tirets
        st1 = eq(r"\hat a^\dagger\psi_0 = \psi_1", size=F_EQ, color=GOLD).move_to([0, 1.6, 0])
        self.say("Add them up, and out comes the next wave function, psi one, with exactly one node. The match with "
                 "the true psi one, dashed, is perfect.", ReplacementTransform(VGroup(p0.copy(), xp, dp), r1),
                 FadeOut(pl), FadeIn(e1), Write(st1), run_time=2.5)
        self.wait(0.5)
        self.play(FadeOut(p0), FadeOut(l0), FadeOut(e1), run_time=0.6)
        r2 = curve(ax, X, (X * psi(1, X) - deriv(psi(1, X), X)) / np.sqrt(2), GOLD, 4)
        st2 = eq(r"\hat a^\dagger\psi_1 = \sqrt2\,\psi_2", size=F_EQ, color=GOLD).move_to(st1)
        self.say("Act again: psi one becomes psi two, with two nodes, and a factor root two in front.",
                 Transform(r1, r2), ReplacementTransform(st1, st2), run_time=2.0)
        self.wait(0.6)
        self.play(FadeOut(r1), FadeOut(st2), run_time=0.6)

        # ---------- a ψ0 = 0
        op2 = eq(r"\hat a = \frac{1}{\sqrt2}\Big(x + \frac{\dd}{\dd x}\Big)", size=40, color=BLUE).move_to(op)
        p0 = curve(ax, X, psi(0, X), TEAL, 4)
        xp = curve(ax, X, X * psi(0, X) / np.sqrt(2), RED, 2.5)
        dp = curve(ax, X, deriv(psi(0, X), X) / np.sqrt(2), BLUE, 2.5)
        self.say("Now the other operator, eh, with a plus sign. On the ground state, the two pieces are exact mirror "
                 "images.", ReplacementTransform(op, op2), FadeIn(p0), Create(xp), Create(dp))
        zero = Line(ax.c2p(-4.2, 0), ax.c2p(4.2, 0), color=GOLD, stroke_width=5)
        st3 = eq(r"\hat a\,\psi_0 = 0", size=F_EQ + 4, color=GOLD).move_to([0, 1.6, 0])
        self.say("They cancel everywhere. Eh acting on the ground state gives zero: there is no rung below the lowest "
                 "one.", ReplacementTransform(VGroup(xp, dp), zero), Write(st3))
        self.play(Create(keybox(st3)), run_time=0.6)
        self.clear(hold=0.8)
