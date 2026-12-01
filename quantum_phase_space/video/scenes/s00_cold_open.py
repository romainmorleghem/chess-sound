"""s00 · Cold open: the classical blob of the pendulum and its quantum twin; fringes and negative values appear; title."""
from qc import (Narrated, np, VGroup, FG, MUTED, GOLD, GREEN, BLUE, UP, DOWN, LEFT, RIGHT, PI, image_on, set_rgb, pend_panel,
                level_curves, sign_legend)
from qsim import colorize
import qdata
from manim import FadeIn, FadeOut, Create, Write, Tex, ValueTracker, linear


class ColdOpen(Narrated):
    def construct(self):
        d = qdata.pendulum(hbar=0.15)
        T = d["t"]; Wq, Wc = d["Wq"], d["Wc"]; vmax = 0.6 / (np.pi * 0.15)
        k = lambda s: int(np.clip(np.searchsorted(T, s), 0, len(T) - 1))
        axc, lc, tc = pend_panel(r"classical", GREEN, 3.4 * LEFT + 0.3 * DOWN)
        axq, lq, tq = pend_panel(r"quantum", GOLD, 3.4 * RIGHT + 0.3 * DOWN)
        s = ValueTracker(0)
        ic = image_on(axc, colorize(Wc[0], vmax), (-PI, PI), (-2.6, 2.6))
        iq = image_on(axq, colorize(Wq[0], vmax), (-PI, PI), (-2.6, 2.6))
        ic.add_updater(lambda m: set_rgb(m, colorize(Wc[k(s.get_value())], vmax)))
        iq.add_updater(lambda m: set_rgb(m, colorize(Wq[k(s.get_value())], vmax)))
        levc = level_curves(axc, [-0.6, 0.0, 0.6, 1.0], opacity=0.25)
        levq = level_curves(axq, [-0.6, 0.0, 0.6, 1.0], opacity=0.25)
        self.play(Create(axc), FadeIn(lc), FadeIn(ic), Create(axq), FadeIn(lq), FadeIn(iq), FadeIn(levc), FadeIn(levq), run_time=1.5)
        self.say("Two pendulums, drawn in phase space: angle horizontally, momentum vertically. On the left, a blurred "
                 "cloud of classical states. On the right, the same pendulum, described by quantum mechanics.", FadeIn(tc), FadeIn(tq))
        self.play(s.animate.set_value(3.0), run_time=4.5, rate_func=linear)
        self.say("For a while, they move together.")
        self.play(s.animate.set_value(8.0), run_time=6, rate_func=linear)
        leg = sign_legend(5.6 * RIGHT + 3.4 * UP)
        self.say("Then the quantum picture starts to grow stripes. And the blue stripes are negative values. Negative, in "
                 "what is supposed to be a probability.", FadeIn(leg))
        self.play(s.animate.set_value(16.0), run_time=8, rate_func=linear)
        self.say("What is this picture, why does it go negative, and what does it tell us about the boundary between the "
                 "classical and the quantum world? That is the story of this video.")
        ic.clear_updaters(); iq.clear_updaters()
        self.play(FadeOut(VGroup(axc, lc, tc, levc, axq, lq, tq, levq, leg)), FadeOut(ic), FadeOut(iq), run_time=1.2)
        self.wait(0.3)
        title = Tex(r"Quantum Mechanics in Phase Space", font_size=70, color=FG)
        sub = Tex(r"when probability goes negative", font_size=40, color=GOLD)
        grp = VGroup(title, sub).arrange(DOWN, buff=0.4)
        self.say("Quantum mechanics in phase space.", Write(title), FadeIn(sub, shift=0.2 * UP))
        self.clear(grp, hold=1.5)
