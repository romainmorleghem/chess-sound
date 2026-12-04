"""s06 · Bilan de l'épisode."""
from qc import (Narrated, VGroup, Tex, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, RIGHT, DOWN, F_TXT)
from manim import LaggedStart, FadeIn


class Outro(Narrated):
    def construct(self):
        self.chapter("4.6 · Taking stock")
        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"field operators $\hat\psi^\dagger(\boldsymbol x)$, $\hat\psi(\boldsymbol x)$ create and destroy a particle at a point", GOLD),
            (r"any one-particle operator: $\hat{\mathcal A} = \sum \mathcal A_{\alpha\beta}\,\hat a^\dagger_\alpha \hat a_\beta$", FG),
            (r"tight binding: $\hat H = -t\sum \hat c^\dagger_i \hat c_{i+\tau}$, diagonal in $\boldsymbol k$", TEAL),
            (r"two-particle operators are normal ordered: $\langle 0|\hat V|0\rangle = 0$", PURPLE),
            (r"Hubbard: hopping $t$ against on-site repulsion $U$", RED)]]).arrange(DOWN, buff=0.42)
        self.say("Let us take stock. Field operators create and destroy particles at points of space. Any operator of "
                 "ordinary quantum mechanics can be upgraded into this language: destroy, weigh, create. Electrons "
                 "hopping on a lattice become simple in momentum space. Interactions are written normal ordered, so "
                 "that the vacuum stays empty. And the Hubbard model pits hopping against repulsion.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6), run_time=7.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
