"""s06 · Bilan : trois systèmes quadratiques, résultat exact = préfacteur × e^{iS_cl/ħ} ; au-delà ; retour à la fable."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                UP, DOWN, LEFT, RIGHT, ORIGIN, GAP)
from manim import FadeIn, FadeOut, Create, Write, LaggedStart, RoundedRectangle


class Outro(Narrated):
    def construct(self):
        self.chapter("6 · What the student found")
        hdr = VGroup(Tex("system", font_size=30, color=MUTED), Tex("classical path", font_size=30, color=MUTED),
                     Tex("sum over all paths", font_size=30, color=MUTED))
        rows = [(r"free particle", r"straight line", r"\sqrt{\tfrac{m}{2\pi i\hbar t}}\, e^{iS_{\rm cl}/\hbar}"),
                (r"thrown ball", r"parabola", r"\sqrt{\tfrac{m}{2\pi i\hbar t}}\, e^{iS_{\rm cl}/\hbar}"),
                (r"spring", r"refocusing sine", r"\sqrt{\tfrac{m\omega}{2\pi i\hbar \sin\omega t}}\, e^{iS_{\rm cl}/\hbar}")]
        tab = VGroup(*[VGroup(Tex(a, font_size=30), Tex(b, font_size=30), MathTex(c, font_size=32, color=GOLD)) for a, b, c in rows])
        grid = VGroup(hdr, *tab)
        for row in grid:
            for j, m in enumerate(row):
                m.move_to(np.array([-4.3 + 4.0 * j, 0, 0]))
        for i, row in enumerate(grid):
            row.shift((1.9 - 1.0 * i) * UP)
        self.say("Let us collect what the student's question gave us.", FadeIn(hdr))
        self.say("A free particle, a thrown ball, a spring. In all three, the sum over all paths can be done exactly, "
                 "and it gives one arrow, the classical path's, times a prefactor built from all the others.",
                 LaggedStart(*[FadeIn(r) for r in tab], lag_ratio=0.4), run_time=3.0)
        beyond = VGroup(Tex(r"beyond these: several classical paths, caustics,", font_size=30),
                        Tex(r"tunnelling, quantum fields\ldots", font_size=30),
                        Tex(r"the sum over all paths is still the definition", font_size=32, color=GOLD)
                        ).arrange(DOWN, buff=0.2).move_to(1.9 * DOWN)
        self.say("This works whenever the action is quadratic. Beyond that, there can be several classical paths, "
                 "caustics, tunnelling, and eventually quantum fields. Exact answers become rare, but the sum over all "
                 "paths remains the definition of quantum mechanics.", FadeIn(beyond))
        self.play(FadeOut(grid), FadeOut(beyond), run_time=0.8)
        q = VGroup(Tex(r"``What if we drill so many holes", font_size=42),
                   Tex(r"that there is no plate left at all?''", font_size=42)).arrange(DOWN, buff=0.2)
        self.say("So the student's absurd question was the right one. Drill enough holes, and empty space itself turns "
                 "out to be a sum over every possible history.", Write(q), run_time=2.5)
        self.wait(1.5)
        self.play(FadeOut(q), run_time=0.8)
        end = Tex(r"No plate at all", font_size=64, color=GOLD)
        self.play(Write(end), run_time=1.4)
        self.wait(2.0)
        self.play(FadeOut(end), run_time=0.8)
