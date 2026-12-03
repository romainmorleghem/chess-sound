"""s06 · Bilan de l'épisode (sans annonce de la suite)."""
from qc import (Narrated, np, VGroup, Line, Dot, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED,
                GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption,
                F_EQ, F_TXT, F_NOTE, lerp_color)
from manim import LaggedStart, Indicate, ManimColor

class Outro(Narrated):
    def construct(self):
        self.chapter("0.6 · Taking stock")
        recap = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"a field: one value attached to every event $x^\mu$", GOLD),
            (r"Lorentz: $t^2 - \vb{x}^2$ and $E^2 - \vb{p}^2 = m^2$ are invariant", TEAL),
            (r"indices: $a\cdot b = g_{\mu\nu}a^\mu b^\nu = a_\mu b^\mu$", BLUE),
            (r"Fourier: every $\dd k$ comes with a $2\pi$", PURPLE),
            (r"units: $\hbar = c = 1$, \ $\alpha = e^2/4\pi \approx 1/137$", GREEN)]]).arrange(DOWN, buff=0.38)
        self.say("Let us take stock. A field is one value attached to every event. Different observers disagree about "
                 "times, distances, energies and momenta, but agree on the invariants. Indices go up and down with the "
                 "metric. Every d k comes with a two pi. And h-bar and c are both one.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in recap], lag_ratio=0.5), run_time=6.0)
        self.clear(recap, hold=1.5)

        self.wait(0.5)
