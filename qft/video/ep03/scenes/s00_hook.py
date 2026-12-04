"""s00 · Particules identiques : les étiquettes A, B, C ne veulent rien dire ; deux règles d'échange (bosons : même
état, fermions : signe moins)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD, RED,
                BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, F_EQ, F_TXT, F_NOTE)
from manim import LaggedStart, Swap, RoundedRectangle, Indicate


class Hook(Narrated):
    def construct(self):
        pos = [np.array([-2.5, 0.6, 0]), np.array([0.0, 0.6, 0]), np.array([2.5, 0.6, 0])]
        dots = VGroup(*[Dot(p, radius=0.3, color=GOLD) for p in pos])
        tags = VGroup(*[MathTex(s, font_size=40).next_to(d, UP, buff=0.25) for s, d in zip("ABC", dots)])
        self.say("Here are three electrons. To keep track of them, we give them names: A, B and C.",
                 LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.3), FadeIn(tags),
                 speech="Here are three electrons. To keep track of them, we give them names: eh, bee and see.")
        self.play(Swap(dots[0], dots[2]), Swap(tags[0], tags[2]), run_time=1.6)
        q = label("swap A and C: what changed?", size=36).move_to([0, -1.2, 0])
        self.say("Now swap A and C. What changed? Nothing. Nothing at all. No experiment, ever, could tell the "
                 "difference.", FadeIn(q),
                 speech="Now swap eh and see. What changed? Nothing. Nothing at all. No experiment, ever, could tell "
                        "the difference.")
        self.say("Identical particles are truly identical. The names we gave them mean nothing, and a "
                 "good theory should not even need them.", FadeOut(tags), FadeOut(q))
        self.clear(dots, hold=0.3)

        bb = RoundedRectangle(width=5.6, height=2.6, corner_radius=0.2, color=TEAL, stroke_width=2).move_to([-3.2, 0.3, 0])
        fb = RoundedRectangle(width=5.6, height=2.6, corner_radius=0.2, color=PURPLE, stroke_width=2).move_to([3.2, 0.3, 0])
        bt = VGroup(Tex("bosons", font_size=40, color=TEAL), Tex("swap two: the same state", font_size=F_TXT),
                    MathTex(r"|\dots\rangle \to +|\dots\rangle", font_size=40)).arrange(DOWN, buff=0.25).move_to(bb)
        ft = VGroup(Tex("fermions", font_size=40, color=PURPLE), Tex("swap two: a minus sign", font_size=F_TXT),
                    MathTex(r"|\dots\rangle \to -|\dots\rangle", font_size=40)).arrange(DOWN, buff=0.25).move_to(fb)
        self.say("Nature allows exactly two kinds of identical particles. Swap two bosons, like photons, and you get "
                 "back the very same state.", FadeIn(bb), FadeIn(bt))
        self.say("Swap two fermions, like electrons, and the state picks up a minus sign. A sign you cannot see "
                 "directly, but with enormous consequences.", FadeIn(fb), FadeIn(ft))
        self.say("In this episode we build a way of describing many particles that respects these two rules "
                 "automatically. The trick: stop naming particles, and start counting them.")
        self.clear(hold=0.3)
        self.chapter("3 · Occupation numbers")
        self.wait(0.5)
