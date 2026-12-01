"""s12 · Recap, the experiment (Haroche 2008), closing line."""
from qc import Narrated, VGroup, FG, MUTED, GOLD, BLUE, UP, DOWN, LEFT
from manim import FadeIn, FadeOut, Tex, Write


class Outro(Narrated):
    def construct(self):
        self.chapter("Recap")
        lines = (
            (r"a quantum state cannot be a point: \ its smallest spot has area $\sim\hbar$",
             "A quantum state cannot be a point in phase space: its smallest spot has an area of order h bar."),
            (r"the Wigner function $W(x,p)$: \ true shadows, \ but negative values",
             "The Wigner function draws it anyway: its shadows are true probabilities, but it can be negative."),
            (r"quadratic potentials: \ the classical flow, exactly",
             "For the free particle and the spring, it follows the classical flow exactly."),
            (r"elsewhere: \ fringes in the folds, \ cats, \ revivals, \ tunnelling",
             "Elsewhere, interference appears in the folds of the flow: cats, revivals, tunnelling."),
            (r"$\partial_t W = \{\!\{H, W\}\!\}$: \ Poisson, deformed by $\hbar$; \ $f\star g$",
             "Behind it all, one equation: the Poisson bracket, deformed by h bar, and a new product."))
        items = VGroup(*[Tex(r"\mbox{" + t + "}", font_size=30) for t, _ in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        items.scale_to_fit_width(min(items.width, 12.8))
        self.say("Let's recap.")
        for it, (_, sp) in zip(items, lines):
            self.say(sp, FadeIn(it))
        self.clear(items, hold=1.5)
        exp = VGroup(Tex(r"2008: Serge Haroche's team measures the Wigner function \\ of photons trapped in a cavity", font_size=34),
                     Tex(r"negative regions, cats, \ and their decoherence, \ observed", font_size=30, color=BLUE)
                     ).arrange(DOWN, buff=0.4)
        self.say("And this is not just a mathematical picture. In 2008, Serge Haroche's team, in Paris, measured the Wigner "
                 "function of light trapped between two mirrors: negative regions, cat states, and their decoherence, "
                 "observed in the laboratory.", Write(exp))
        self.clear(exp)
        end = VGroup(Tex(r"The classical world is the blurred shadow", font_size=50, color=GOLD),
                     Tex(r"of a quantum phase space.", font_size=50, color=GOLD)).arrange(DOWN, buff=0.25)
        self.say("The classical world is the blurred shadow of a quantum phase space.", Write(end))
        self.wait(2.5)
        self.play(FadeOut(end), run_time=1.2)
        self.wait(0.5)
