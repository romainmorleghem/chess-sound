"""s06 · Bilan de l'épisode."""
from qc import (Narrated, VGroup, Tex, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, RIGHT, DOWN, F_TXT)
from manim import LaggedStart, FadeIn


class Outro(Narrated):
    def construct(self):
        self.chapter("3.6 · Taking stock")
        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"identical particles: count them, do not name them: $|n_1 n_2 \dots\rangle$", FG),
            (r"in a box of length $L$: $p_m = 2\pi m / L$", MUTED),
            (r"every state $=$ creation operators acting on the vacuum $|0\rangle$", GOLD),
            (r"bosons commute: $[\hat a_i, \hat a_j^\dagger] = \delta_{ij}$", TEAL),
            (r"fermions anticommute: $\{\hat c_i, \hat c_j^\dagger\} = \delta_{ij}$, so $(\hat c^\dagger)^2 = 0$: Pauli", PURPLE),
            (r"continuum: $\hat H = \int \mathrm{d}^3 p\, E_{\boldsymbol p}\,\hat a^\dagger_{\boldsymbol p}\hat a_{\boldsymbol p}$", GREEN)]]
                     ).arrange(DOWN, buff=0.38)
        self.say("Let us take stock. Identical particles are described by counting them, not naming them. Every state "
                 "is built from the vacuum by creation operators. If those operators commute, the particles are "
                 "bosons; if they anticommute, they are fermions, and the Pauli exclusion principle comes for free, "
                 "along with the right signs under exchange. And in an infinite box, sums become integrals.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6), run_time=8.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
