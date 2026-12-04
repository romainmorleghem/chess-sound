"""s05 · Algèbres de Clifford : définition {e_μ, e_ν} = 2η_μν, Cl_{p,q} ; zoo : Cl₀,₁ = ℂ, Cl₀,₂ = ℍ, Cl₂,₀ = M₂(ℝ),
Cl₃,₀ = M₂(ℂ) ; dimension 2ⁿ (chaque générateur présent ou absent). validate.py §s05."""
from sc import (Narrated, np, VGroup, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, TEAL, UP, DOWN, LEFT,
                RIGHT, ORIGIN)
from manim import FadeIn, FadeOut, Write, Create, SurroundingRectangle, RoundedRectangle, LaggedStart, Indicate

FS = 36


def card(title, lines, result, w=6.1, h=2.35):
    t = Tex(title, font_size=32, color=GOLD)
    body = VGroup(*[MathTex(l, font_size=30) for l in lines]).arrange(DOWN, buff=0.18)
    res = MathTex(result, font_size=40, color=SPIN)
    g = VGroup(t, body, res).arrange(DOWN, buff=0.22)
    frame = RoundedRectangle(corner_radius=0.15, width=w, height=h, stroke_color=MUTED, stroke_width=2)
    g.move_to(frame)
    return VGroup(frame, g)


class Clifford(Narrated):
    def construct(self):
        self.chapter("5 · Clifford's rules")
        d1 = Tex(r"generators $e_1, \dots, e_n$ \ with", font_size=FS).move_to(2.5 * UP)
        d2 = MathTex(r"e_\mu e_\nu + e_\nu e_\mu = 2\,\eta_{\mu\nu}", font_size=50, color=GOLD).next_to(d1, DOWN, buff=0.4)
        d3 = MathTex(r"\eta = \mathrm{diag}(\underbrace{1,\dots,1}_{p},\ \underbrace{-1,\dots,-1}_{q})", font_size=38
                     ).next_to(d2, DOWN, buff=0.45)
        self.say("The rules we keep meeting were written down by William Clifford in eighteen seventy-eight. Take n "
                 "symbols, one per direction.", FadeIn(d1))
        self.say("Each one squares to plus one, and any two different ones anticommute. In one line: e mu e nu plus "
                 "e nu e mu equals two eta mu nu.", Write(d2),
                 speech="Each one squares to plus one, and any two different ones anticommute. In one line: e mu, e nu, "
                 "plus e nu, e mu, equals two eta mu nu.")
        self.say("We even allow some directions to square to minus one, which is what happens to time in relativity. "
                 "With p plus signs and q minus signs, the algebra you get is called C l p q.", FadeIn(d3),
                 speech="We even allow some directions to square to minus one, which is what happens to time in "
                 "relativity. With p plus signs and q minus signs, this is the Clifford algebra C L, p, q.")
        name = MathTex(r"\mathrm{Cl}_{p,q}", font_size=50, color=SPIN).next_to(d3, DOWN, buff=0.45)
        self.play(Write(name), run_time=1.0)
        self.clear(d1, d2, d3, name, hold=0.8)

        cards = VGroup(
            card(r"one generator, $e^2 = -1$", [r"(a + b\,e)(c + d\,e) = (ac - bd) + (ad + bc)\,e"],
                 r"\mathrm{Cl}_{0,1} \simeq \mathbb C"),
            card(r"two generators, squares $-1$", [r"i = e_1,\ j = e_2,\ k = e_1e_2", r"i^2 = j^2 = k^2 = ijk = -1"],
                 r"\mathrm{Cl}_{0,2} \simeq \mathbb H"),
            card(r"two generators, squares $+1$", [r"\gamma_1 = \begin{pmatrix}1&0\\0&-1\end{pmatrix},\ "
                                                   r"\gamma_2 = \begin{pmatrix}0&1\\1&0\end{pmatrix}"],
                 r"\mathrm{Cl}_{2,0} \simeq M_2(\mathbb R)"),
            card(r"three generators, squares $+1$", [r"\sigma_1,\ \sigma_2,\ \sigma_3 \ \text{(Pauli)}"],
                 r"\mathrm{Cl}_{3,0} \simeq M_2(\mathbb C)")).arrange_in_grid(2, 2, buff=(0.35, 0.35)).move_to(0.15 * DOWN)
        self.say("Let us meet a few of them. One symbol whose square is minus one: that is the imaginary number i. "
                 "This Clifford algebra is just the complex numbers.", FadeIn(cards[0]))
        self.say("Two symbols squaring to minus one: e one, e two, and their product all square to minus one. These "
                 "are Hamilton's quaternions, i, j, k.", FadeIn(cards[1]))
        self.say("Two symbols squaring to plus one: these are our two matrices from the plane. Together they generate "
                 "all real two by two matrices.", FadeIn(cards[2]))
        self.say("And three of them: the Pauli matrices, which generate all complex two by two matrices.", FadeIn(cards[3]))
        self.say("Complex numbers, quaternions, matrices: they were all Clifford algebras in disguise.")
        self.clear(cards, hold=0.4)

        # ---- dimension 2^n
        top = Tex(r"a basis of $\mathrm{Cl}_{3,0}$: each generator is in, or out", font_size=34).move_to(2.6 * UP)
        rows = VGroup(MathTex(r"\mathbf 1", font_size=40),
                      MathTex(r"e_1,\quad e_2,\quad e_3", font_size=40),
                      MathTex(r"e_1e_2,\quad e_1e_3,\quad e_2e_3", font_size=40),
                      MathTex(r"e_1e_2e_3", font_size=40)).arrange(DOWN, buff=0.35).move_to(0.3 * UP)
        cnts = VGroup(*[MathTex(c, font_size=34, color=MUTED).next_to(rows[i], RIGHT, buff=0.8).set_x(3.6)
                        for i, c in enumerate(("1", "3", "3", "1"))])
        self.say("How big are these algebras? Any product can be reordered and simplified, until each generator "
                 "appears at most once.", FadeIn(top))
        self.say("So a basis is: one, then each generator, then each pair, then the triple. Each generator is either "
                 "in, or out.", LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.4), FadeIn(cnts), run_time=2.5)
        tot = MathTex(r"\dim \mathrm{Cl}_{p,q} = 2^{\,n}", font_size=48, color=GOLD).move_to(2.3 * DOWN)
        self.say("Eight elements for three generators. With n generators, two to the n.", Write(tot))
        sp = Tex(r"spinors: the columns these matrices act on", font_size=34, color=SPIN).move_to(3.15 * DOWN)
        self.say("And spinors are the columns on which these algebras act as matrices. Now, how do they turn?", FadeIn(sp))
        self.clear(top, rows, cnts, tot, sp, self.chapter_tag, hold=0.4)
        self.chapter_tag = None
