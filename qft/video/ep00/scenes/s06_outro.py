"""s06 · Bilan et carte de la série (11 parties, 51 chapitres), prochain épisode."""
from qc import (Narrated, np, VGroup, Line, Dot, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED,
                GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption,
                F_EQ, F_TXT, F_NOTE, lerp_color)
from manim import LaggedStart, Indicate, ManimColor

PARTS = [("I", "harmonic oscillators", 1, 4), ("II", "Lagrangians", 5, 7), ("III", "quantum fields", 8, 15),
         ("IV", "propagators", 16, 20), ("V", "statistical physics", 21, 22), ("VI", "path integrals", 23, 28),
         ("VII", "topology", 29, 30), ("VIII", "renormalization", 31, 35), ("IX", "spin, QED", 36, 41),
         ("X", "condensed matter", 42, 45), ("XI", "particle physics", 46, 50)]


class Outro(Narrated):
    def construct(self):
        self.chapter("0.6 · The road ahead")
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
        self.clear(recap, hold=0.6)

        # ---------- carte de la série
        xs = np.linspace(-5.2, 6.2, len(PARTS))
        cols = [lerp_color(TEAL, GOLD, i / (len(PARTS) - 1)) for i in range(len(PARTS))]
        st = {}
        g = VGroup()
        zero = VGroup(Circle(radius=0.24, color=FG, stroke_width=3).move_to([-6.4, 2.2, 0]),
                      MathTex("0", font_size=26).move_to([-6.4, 2.2, 0]))
        st[0] = zero
        heads = VGroup()
        for (rn, name, a, b), x, c in zip(PARTS, xs, cols):
            heads.add(MathTex(r"\text{" + rn + "}", font_size=30, color=c).move_to([x, 3.05, 0]))
            for j, ch in enumerate(range(a, b + 1)):
                y = 2.2 - 0.66 * j
                s = VGroup(Circle(radius=0.24, color=c, stroke_width=2.5).move_to([x, y, 0]),
                           MathTex(str(ch), font_size=24, color=c).move_to([x, y, 0]))
                st[ch] = s
                g.add(s)
        self.say("Here is the road ahead: fifty-one chapters in eleven parts. We start with the universe as a set of "
                 "harmonic oscillators, learn to write down Lagrangians, and discover why we need quantum fields at "
                 "all.", FadeIn(zero), FadeIn(heads), LaggedStart(*[FadeIn(s, scale=0.6) for s in g], lag_ratio=0.02),
                 run_time=4.0)
        name = label("", size=F_TXT)

        def show(i):
            rn, nm, a, b = PARTS[i]
            t = label(rf"{rn} $\cdot$ {nm}", size=F_TXT + 2, color=cols[i]).move_to([0, -3.15, 0])
            return t
        cur = show(3)
        self.say("Then come propagators and Feynman diagrams, a detour through statistical physics, path integrals, "
                 "and topology.", FadeIn(cur), *[Indicate(st[c], color=cols[3]) for c in range(16, 21)])
        nxt = show(7)
        self.say("Then the taming of infinities, renormalization; spin and quantum electrodynamics; and finally "
                 "superfluids, superconductors, the Higgs mechanism and the fate of the false vacuum.",
                 FadeOut(cur), FadeIn(nxt), *[Indicate(st[c], color=cols[7]) for c in range(31, 36)])
        path = Line(st[0][0].get_right(), st[1][0].get_left(), color=GOLD, stroke_width=4)
        self.say("Next time, chapter one: Lagrangians, and the strange fact that nature seems to choose its paths by "
                 "making a single number stationary.", FadeOut(nxt), Create(path),
                 st[1][0].animate.set_fill(GOLD, opacity=0.25).set_stroke(GOLD, width=4), run_time=2.0)
        self.clear(hold=0.8)
        end = VGroup(Tex("next", font_size=F_TXT, color=MUTED), Tex(r"1 $\cdot$ Lagrangians", font_size=56, color=GOLD)
                     ).arrange(DOWN, buff=0.3)
        self.play(FadeIn(end), run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(end), run_time=0.8)
