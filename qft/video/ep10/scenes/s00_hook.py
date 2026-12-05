"""s00 · Invariant (même valeur pour tous les observateurs) ≠ conservé (même valeur avant et après) ; et pourtant :
translation ↔ impulsion, rotation ↔ moment cinétique, temps ↔ énergie."""
from qc import (Narrated, np, VGroup, Line, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD, RED, BLUE,
                GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, F_EQ, F_TXT)
from manim import LaggedStart, RoundedRectangle


class Hook(Narrated):
    def construct(self):
        d = VGroup(VGroup(Tex(r"\textbf{invariant}", font_size=38, color=TEAL),
                          Tex(r"the same value when transformed", font_size=F_TXT),
                          Tex(r"(e.g. electric charge, seen from any frame)", font_size=F_TXT - 4, color=MUTED)).arrange(DOWN, buff=0.15),
                   VGroup(Tex(r"\textbf{conserved}", font_size=38, color=GOLD),
                          Tex(r"the same value before and after", font_size=F_TXT),
                          Tex(r"(e.g. total momentum, in a collision)", font_size=F_TXT - 4, color=MUTED)).arrange(DOWN, buff=0.15)
                   ).arrange(RIGHT, buff=1.4).move_to([0, 1.6, 0])
        self.say("Two words that are easy to confuse. A quantity is invariant if it takes the same value when you "
                 "transform the system, for example by changing frame. It is conserved if it takes the same value before "
                 "and after something happens.", FadeIn(d[0]), FadeIn(d[1]), run_time=2.5)
        pairs = [("translations in space", "momentum", BLUE), ("rotations", "angular momentum", PURPLE),
                 ("translations in time", "energy", RED)]
        rows = VGroup()
        for a, b, c in pairs:
            rows.add(VGroup(Tex(a, font_size=F_TXT + 2, color=TEAL), MathTex(r"\Longleftrightarrow", font_size=40),
                            Tex(b, font_size=F_TXT + 2, color=GOLD)).arrange(RIGHT, buff=0.5))
        rows.arrange(DOWN, buff=0.35).move_to([0, -1.4, 0])
        self.say("And yet the two are deeply linked. If physics does not change when you shift everything in space, "
                 "momentum is conserved. If it does not change under rotations, angular momentum is conserved. If it does "
                 "not change from one moment to the next, energy is conserved.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rows], lag_ratio=0.5), run_time=4.0)
        self.say("This is Emmy Noether's theorem: every continuous symmetry comes with a conservation law.")
        self.clear(hold=0.4)
        self.chapter("10 · Symmetry")
        self.wait(0.5)
