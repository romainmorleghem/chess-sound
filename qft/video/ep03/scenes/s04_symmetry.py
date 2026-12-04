"""s04 · Indiscernabilité : l'ordre de création compte-t-il ? a†_{p1}a†_{p2}|0⟩ = λ a†_{p2}a†_{p1}|0⟩, λ = ±1.
Bosons : commutateurs ; fermions : anticommutateurs, (c†)² = 0 → exclusion de Pauli (on empile : 3 bosons, 1 seul
fermion). Échange : |110⟩ → |101⟩ → |011⟩ → |110⟩ par 6 opérateurs ; amplitude suivie pas à pas (calcul Fock exact,
e03.run_exchange) : bosons +1 à la fin, fermions −1."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from d03 import Slots, ket_tex
from e03 import EXCHANGE, run_exchange
from manim import LaggedStart, ReplacementTransform, Indicate, Flash, RoundedRectangle


class Symmetry(Narrated):
    def construct(self):
        self.chapter("3.4 · Bosons and fermions")
        q = eq(r"\hat a^\dagger_{p_1}\hat a^\dagger_{p_2}|0\rangle \;\overset{?}{=}\; \hat a^\dagger_{p_2}\hat a^\dagger_{p_1}|0\rangle",
               size=F_EQ, at=2.4)
        self.say("Does the order matter? Put a particle in p one, then one in p two, or the other way round. Either way "
                 "we end up with one particle in each state.", Write(q))
        lam = eq(r"\hat a^\dagger_{p_1}\hat a^\dagger_{p_2} = \lambda\,\hat a^\dagger_{p_2}\hat a^\dagger_{p_1},"
                 r"\qquad \lambda^2 = 1 \;\Rightarrow\; \lambda = \pm 1", size=40, color=GOLD, at=1.1)
        self.say("So the two orders can differ at most by a factor, lambda. Swapping twice must bring us back, so "
                 "lambda squared is one: lambda is plus one, or minus one. Those are the two kinds of particles.",
                 Write(lam), run_time=2.5)
        self.play(FadeOut(q), lam.animate.move_to([0, 2.6, 0]), run_time=0.8)

        bb = RoundedRectangle(width=6.2, height=4.6, corner_radius=0.2, color=TEAL, stroke_width=2).move_to([-3.4, -0.7, 0])
        fb = RoundedRectangle(width=6.2, height=4.6, corner_radius=0.2, color=PURPLE, stroke_width=2).move_to([3.4, -0.7, 0])
        bt = VGroup(Tex(r"bosons, $\lambda = +1$", font_size=36, color=TEAL),
                    MathTex(r"\big[\hat a_i, \hat a_j^\dagger\big] = \delta_{ij},\quad \big[\hat a_i^\dagger, \hat a_j^\dagger\big] = 0",
                            font_size=32)).arrange(DOWN, buff=0.25).move_to([-3.4, 0.85, 0])
        ft = VGroup(Tex(r"fermions, $\lambda = -1$", font_size=36, color=PURPLE),
                    MathTex(r"\big\{\hat c_i, \hat c_j^\dagger\big\} = \delta_{ij},\quad \big\{\hat c_i^\dagger, \hat c_j^\dagger\big\} = 0",
                            font_size=32)).arrange(DOWN, buff=0.25).move_to([3.4, 0.85, 0])
        self.say("For lambda equals plus one, creation operators commute, and we recover exactly the oscillator rules. "
                 "These particles are bosons.", FadeIn(bb), FadeIn(bt))
        ac = caption(r"anticommutator: $\{A, B\} = AB + BA$", size=F_NOTE + 2).next_to(ft, DOWN, buff=0.2)
        self.say("For lambda equals minus one, swapping two operators costs a minus sign: they anticommute. We call "
                 "them c, and these particles are fermions.", FadeIn(fb), FadeIn(ft), FadeIn(ac))
        pauli = MathTex(r"\hat c_i^\dagger\hat c_i^\dagger = -\hat c_i^\dagger\hat c_i^\dagger = 0", font_size=34, color=RED)
        pauli.next_to(ac, DOWN, buff=0.25)
        self.say("And here is the punchline. Take i equal to j: c dagger times c dagger equals minus itself, so it is "
                 "zero. You cannot put two fermions in the same state. That is the Pauli exclusion principle, falling "
                 "straight out of a sign.", Write(pauli), run_time=2.0)
        Sb = Slots(M=3, x0=-5.0, dx=1.6, y=-2.6, sub="p")
        Sf = Slots(M=3, x0=1.8, dx=1.6, y=-2.6, sub="p")
        self.play(Create(Sb.axis), Create(Sf.axis), run_time=0.8)
        d = self.voice("Try to pile particles into the same state. Bosons happily stack up. A second fermion is simply "
                       "annihilated: the result is zero.")
        bs = VGroup()
        for l in range(3):
            dt = Dot(Sb.spot(0, l), radius=0.13, color=TEAL)
            self.play(FadeIn(dt, shift=0.3 * DOWN), run_time=0.45)
            bs.add(dt)
        f1 = Dot(Sf.spot(0, 0), radius=0.13, color=PURPLE)
        self.play(FadeIn(f1, shift=0.3 * DOWN), run_time=0.45)
        f2 = Dot(Sf.spot(0, 1), radius=0.13, color=PURPLE)
        self.play(FadeIn(f2, shift=0.3 * DOWN), run_time=0.4)
        zero = MathTex("0", font_size=40, color=RED).next_to(f2, RIGHT, buff=0.25)
        self.play(Flash(f2, color=RED, flash_radius=0.35), FadeOut(f2), FadeIn(zero), run_time=0.8)
        if d - 3.45 > 0.05:
            self.wait(d - 3.45)
        self.clear(hold=0.5)

        # ---------- échange : |110⟩ → |101⟩ → |011⟩ → |110⟩
        S = Slots(M=3, x0=-2.4, dx=2.4, y=-0.6, sub=r"\text{state}\,")
        occ = [1, 1, 0]
        P = [Dot(S.spot(0, 0), radius=0.16, color=GOLD), Dot(S.spot(1, 0), radius=0.16, color=GOLD)]
        title = label(r"swap two particles, one move at a time", size=36).to_edge(UP, buff=0.9)
        self.say("Now let us check that this machinery really gets the exchange signs right. Take one particle in "
                 "state one and one in state two. We will swap them, using only annihilation and creation operators.",
                 FadeIn(title), Create(S.axis), FadeIn(P[0]), FadeIn(P[1]))
        sb, sf = run_exchange("boson"), run_exchange("fermion")
        rb = MathTex(r"\text{bosons: } +1", font_size=38, color=TEAL).move_to([-3.3, -2.6, 0])
        rf = MathTex(r"\text{fermions: } +1", font_size=38, color=PURPLE).move_to([3.3, -2.6, 0])
        kt = eq(ket_tex(occ), size=F_EQ, color=GOLD).move_to([0, 1.6, 0])
        rule = caption(r"fermion rule: each $\hat c_i$ or $\hat c_i^\dagger$ gives $(-1)$ per particle to the left of state $i$",
                       size=F_NOTE + 2).move_to([0, -3.4, 0])
        self.say("We keep score of the overall factor in front of the state, for bosons and for fermions. For "
                 "fermions there is one extra rule: every operator picks up a minus sign for each particle standing to "
                 "its left.", FadeIn(kt), FadeIn(rb), FadeIn(rf), FadeIn(rule))
        holder = {0: P[0], 1: P[1]}                  # quelle pastille occupe quel état
        moving = None
        texts = ["Move the particle in state two over to state three: annihilate it there, create it here.",
                 "Move the other one from state one to state two.",
                 "And the first one from state three back to state one."]
        steps = list(zip(EXCHANGE, sb, sf))
        for move in range(3):
            d = self.voice(texts[move])
            for (what, i), (ab, ob), (af, of) in steps[2 * move: 2 * move + 2]:
                opt = rf"\hat a_{{{i + 1}}}" if what == "a" else rf"\hat a_{{{i + 1}}}^\dagger"
                op = MathTex(opt, font_size=40, color=BLUE if what == "a" else GOLD).next_to(S.spot(i, 0), UP, buff=0.55)
                nk = eq(ket_tex(list(ob)), size=F_EQ, color=GOLD).move_to(kt)
                nb = MathTex(rf"\text{{bosons: }} {'+' if ab > 0 else '-'}1", font_size=38, color=TEAL).move_to(rb)
                nf = MathTex(rf"\text{{fermions: }} {'+' if af > 0 else '-'}1", font_size=38, color=PURPLE).move_to(rf)
                anims = [FadeIn(op), ReplacementTransform(kt, nk), ReplacementTransform(rb, nb), ReplacementTransform(rf, nf)]
                if what == "a":
                    moving = holder.pop(i)
                    anims.append(moving.animate.set_opacity(0.25))
                else:
                    anims.append(moving.animate.move_to(S.spot(i, 0)).set_opacity(1.0))
                    holder[i] = moving
                self.play(*anims, run_time=1.0)
                self.play(FadeOut(op), run_time=0.3)
                kt, rb, rf = nk, nb, nf
            if d - 2.6 > 0.05:
                self.wait(d - 2.6)
            self.wait(0.3)
        self.play(Indicate(rb, color=TEAL), Indicate(rf, color=RED), run_time=1.2)
        self.say("The two particles have traded places. For bosons, we are back to the very same state, with a plus "
                 "sign. For fermions, the state comes back with a minus sign. The operators know the exchange rules by "
                 "themselves.")
        self.clear(hold=0.8)
