"""s00 · Le temps en mécanique quantique : pas d'opérateur « temps », un simple paramètre ; deux façons de le loger :
dans l'état (Schrödinger) ou dans les opérateurs (Heisenberg)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD,
                RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, F_EQ, F_TXT)
from manim import RoundedRectangle, LaggedStart


class Hook(Narrated):
    def construct(self):
        sch = eq(r"\ii\frac{\partial\psi}{\partial t} = \hat H\psi", size=F_EQ + 6, at=2.3)
        self.say("In quantum mechanics, time is a strange thing. Position and momentum are operators, things you can "
                 "measure. Time is not: there is no time operator. It is just a parameter, a label on the wave function.",
                 Write(sch), run_time=2.5)
        bs = VGroup(*[RoundedRectangle(width=5.8, height=2.6, corner_radius=0.2, color=c, stroke_width=2).move_to([x, -0.9, 0])
                      for x, c in ((-3.3, TEAL), (3.3, GOLD))])
        ts = VGroup(VGroup(Tex("Schr\\\"odinger picture", font_size=36, color=TEAL),
                           Tex(r"states move, operators stay", font_size=F_TXT),
                           MathTex(r"|\psi(t)\rangle,\ \hat O", font_size=40)).arrange(DOWN, buff=0.22).move_to(bs[0]),
                    VGroup(Tex("Heisenberg picture", font_size=36, color=GOLD),
                           Tex(r"states stay, operators move", font_size=F_TXT),
                           MathTex(r"|\psi\rangle,\ \hat O(t)", font_size=40)).arrange(DOWN, buff=0.22).move_to(bs[1]))
        self.say("Where should time live, then? In the wave function, as Schrödinger chose, or in the operators, as "
                 "Heisenberg chose? Both work, and they always agree.", FadeIn(bs), FadeIn(ts), run_time=2.0)
        self.say("Following the passage of time carefully will lead somewhere unexpected: to the death of "
                 "single-particle quantum mechanics, and the need for quantum fields.")
        self.clear(hold=0.4)
        self.chapter("8 · The passage of time")
        self.wait(0.5)
