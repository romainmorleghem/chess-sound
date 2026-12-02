"""s06 · Bilan : du cours de fentes à la règle de Feynman, puis aux espions et au monde classique ; retour à la fable."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                UP, DOWN, LEFT, RIGHT, ORIGIN, GAP)
from manim import FadeIn, FadeOut, Create, Write, LaggedStart, SurroundingRectangle

PROF, FEYN = "bm_george", "am_michael"


class Outro(Narrated):
    def construct(self):
        self.chapter("6 · What the student found")
        steps = VGroup(Tex(r"more holes, more plates: add one arrow per route", font_size=32),
                       Tex(r"no plate at all: a sum over every path", font_size=32),
                       MathTex(r"\text{amplitude} = \sum_{\text{all paths}} e^{\,iS/\hbar}", font_size=40, color=GOLD),
                       Tex(r"spies: arrows add only between routes nobody can tell apart", font_size=32),
                       Tex(r"spies everywhere: one path, a classical world", font_size=32, color=GOLD)
                       ).arrange(DOWN, buff=0.38).move_to(0.2 * UP)
        self.say("Let us retrace the student's questions.")
        for m, txt in zip(steps, ("More holes, more plates: each route brings an arrow, and the arrows add.",
                                  "No plate at all: the particle sums over every possible path.",
                                  "And each path's arrow turns by its action, divided by h-bar. That is Feynman's rule.",
                                  "Spies split the routes into groups that can no longer add their arrows.",
                                  "And with spies everywhere, each particle has a single path: the classical world.")):
            self.say(txt, FadeIn(m))
        self.play(FadeOut(steps), run_time=0.8)
        self.say_as(PROF, "Mister Feynman. Your question was absurd.")
        self.say_as(FEYN, "Yes, Professor. That is why it was a good one.")
        end = VGroup(Tex(r"No plate at all", font_size=64, color=GOLD),
                     Tex(r"a fable by A. Zee, told with Feynman", font_size=28, color=MUTED)).arrange(DOWN, buff=0.35)
        self.play(Write(end[0]), FadeIn(end[1]), run_time=1.6)
        self.wait(2.5)
        self.play(FadeOut(end), run_time=0.8)
