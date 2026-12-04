"""s06 · Image « oscillateur » ⇔ image « particules » ; bilan de l'épisode."""
from qc import (Narrated, np, VGroup, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD, RED, BLUE, GREEN,
                PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, F_EQ, F_TXT, F_NOTE)
from manim import RoundedRectangle, DoubleArrow, LaggedStart


class Outro(Narrated):
    def construct(self):
        self.chapter("2.6 · Two pictures, one reality")
        osc = VGroup(Tex("oscillator picture", font_size=F_TXT, color=MUTED),
                     Tex(r"mode $k$ on rung $n$", font_size=36),
                     MathTex(r"E = \Big(n + \tfrac12\Big)\hbar\omega_k", font_size=44, color=TEAL)).arrange(DOWN, buff=0.25)
        par = VGroup(Tex("particle picture", font_size=F_TXT, color=MUTED),
                     Tex(r"$n$ particles", font_size=36),
                     MathTex(r"\text{each of energy } \hbar\omega_k", font_size=44, color=GOLD)).arrange(DOWN, buff=0.25)
        bo = RoundedRectangle(width=5.2, height=2.6, corner_radius=0.2, color=TEAL, stroke_width=2).move_to([-3.4, 1.4, 0])
        bp = RoundedRectangle(width=5.2, height=2.6, corner_radius=0.2, color=GOLD, stroke_width=2).move_to([3.4, 1.4, 0])
        osc.move_to(bo); par.move_to(bp)
        arr = DoubleArrow(bo.get_right(), bp.get_left(), buff=0.15, color=FG, stroke_width=3)
        self.say("Here is the heart of it. An oscillator sitting on rung n of its ladder, and n particles each "
                 "carrying a lump h-bar omega, are two descriptions of the same thing.", FadeIn(bo), FadeIn(osc),
                 FadeIn(bp), FadeIn(par), Create(arr), run_time=2.5)
        self.say("Wave problems have oscillator solutions, and oscillators come with quanta that behave like particles. "
                 "Phonons are the quanta of sound in a crystal; photons are the quanta of light.")
        self.clear(hold=0.4)
        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"particles behave like waves, and waves behave like particles", FG),
            (r"quantum oscillator: $E_n = (n + \frac12)\hbar\omega$, evenly spaced, zero-point energy $\frac12\hbar\omega$", TEAL),
            (r"$\hat a^\dagger$ climbs, $\hat a$ descends: $\hat H = \hbar\omega(\hat a^\dagger\hat a + \frac12)$, $\hat a|0\rangle = 0$", GOLD),
            (r"many oscillators: states $|n_1, n_2, \dots\rangle$, the occupation numbers", PURPLE),
            (r"coupled chain $=$ independent modes, $\omega_k = 2\sqrt{K/m}\,|\sin(ka/2)|$: phonons", GREEN)]]
                     ).arrange(DOWN, buff=0.4)
        self.say("Let us take stock. Particles behave like waves, and waves behave like particles. The quantum "
                 "oscillator has evenly spaced levels, starting half a quantum above zero. The raising and lowering "
                 "operators climb that ladder, and the lowest rung is the vacuum. Many oscillators are described by "
                 "occupation numbers. And a coupled chain splits into independent modes, whose quanta are phonons.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6), run_time=8.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
