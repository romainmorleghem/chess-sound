"""s06 · The pendulum: classical cloud (Liouville) vs quantum Wigner (split-step FFT); fringes appear in the folds;
negativity curve; position shadow stays a true probability."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, to_scene, curve, image_on, set_rgb, sign_legend, pend_panel, level_curves, ceiling, pendulum_mob)
from qsim import colorize
import qdata
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, Axes, ValueTracker, always_redraw, linear, DecimalNumber


class Pendulum(Narrated):
    def construct(self):
        self.chapter("6 · The pendulum: where Liouville breaks")
        d = qdata.pendulum(hbar=0.15)
        T = d["t"]; Wq, Wc = d["Wq"], d["Wc"]; vmax = 0.6 / (np.pi * 0.15)
        k = lambda s: int(np.clip(np.searchsorted(T, s), 0, len(T) - 1))
        intro = VGroup(MathTex(r"H = \frac{p^2}{2} - \cos\theta,\qquad \hbar = 0.15", font_size=36),
                       Tex(r"a tiny pendulum: about seventeen energy levels below the top", font_size=30, color=MUTED)
                       ).arrange(DOWN, buff=0.3).to_edge(UP, buff=0.9)
        self.say("Now a system that is not a spring: the pendulum of the Hamiltonian video. To see quantum effects, we take "
                 "a tiny pendulum, for which h bar is not negligible: only about seventeen energy levels fit below the "
                 "top of its swing.", Write(intro))
        self.clear(intro)
        axc, lc, tc = pend_panel(r"classical: Liouville flow", GREEN, 3.4 * LEFT + 0.7 * DOWN)
        axq, lq, tq = pend_panel(r"quantum: Wigner function", GOLD, 3.4 * RIGHT + 0.7 * DOWN)
        s = ValueTracker(0)
        ic = image_on(axc, colorize(Wc[0], vmax), (-PI, PI), (-2.6, 2.6))
        iq = image_on(axq, colorize(Wq[0], vmax), (-PI, PI), (-2.6, 2.6))
        ic.add_updater(lambda m: set_rgb(m, colorize(Wc[k(s.get_value())], vmax)))
        iq.add_updater(lambda m: set_rgb(m, colorize(Wq[k(s.get_value())], vmax)))
        levc = level_curves(axc, [-0.6, 0.0, 0.6, 1.0], opacity=0.25)
        levq = level_curves(axq, [-0.6, 0.0, 0.6, 1.0], opacity=0.25)
        tl = always_redraw(lambda: MathTex(rf"t = {s.get_value():.1f}", font_size=30).to_edge(DOWN, buff=0.35))
        leg = sign_legend(5.6 * RIGHT + 3.3 * UP)
        self.say("On the left, a cloud of three hundred thousand classical pendulums, drawn from the same initial spot, each "
                 "following Hamilton's equations. On the right, the Wigner function of the quantum pendulum, computed "
                 "by solving Schrödinger's equation.", Create(axc), FadeIn(lc), FadeIn(tc), FadeIn(ic), FadeIn(levc),
                 Create(axq), FadeIn(lq), FadeIn(tq), FadeIn(iq), FadeIn(levq), FadeIn(tl), FadeIn(leg))
        self.say("At first, they are twins. The spot swings, and since it is small, it barely feels that the pendulum is "
                 "not a spring.")
        self.play(s.animate.set_value(4.0), run_time=6, rate_func=linear)
        self.say("But the pendulum's period depends on its amplitude: the outer states lag behind. Classically, the spot "
                 "stretches into a thin filament, which winds around, exactly as in the Hamiltonian video.")
        self.play(s.animate.set_value(12.0), run_time=12, rate_func=linear)
        self.say("Quantum mechanically, something else happens. Wherever the filament folds back on itself, two pieces of "
                 "the wave lie side by side, and they interfere. Fringes appear, with negative stripes: little cats are "
                 "born in every fold.")
        self.play(s.animate.set_value(20.0), run_time=10, rate_func=linear)
        self.say("And the quantum filament cannot become thinner than the quantum pixel. Instead of an ever finer spiral, "
                 "we get a pattern of interference that fills the inside.")
        self.play(s.animate.set_value(30.0), run_time=10, rate_func=linear)
        ic.clear_updaters(); iq.clear_updaters()
        self.clear(axc, lc, tc, ic, levc, tl, leg)
        self.play(VGroup(axq, lq, tq, levq).animate.shift(6.8 * LEFT), iq.animate.shift(6.8 * LEFT), run_time=1.2)
        nax = Axes(x_range=[0, 30, 10], y_range=[0, 0.6, 0.2], x_length=5.2, y_length=2.6, tips=False,
                   axis_config=dict(color=MUTED, include_ticks=False)).move_to(3.4 * RIGHT + 0.5 * DOWN)
        nl = VGroup(MathTex(r"\text{negative volume } \iint_{W<0} |W|", font_size=28).next_to(nax, UP, buff=0.2),
                    MathTex("t", font_size=28).next_to(nax.x_axis, RIGHT, buff=0.1))
        ncur = curve(nax, T, d["neg"], BLUE)
        self.say("We can measure how quantum the state has become: add up the negative parts of W. Zero at the start; "
                 "then it grows steadily, as interference spreads through the filament.", Create(nax), FadeIn(nl), Create(ncur))
        pos = Tex(r"yet $\int W\,dp = |\psi(\theta)|^2 \ge 0$ at all times:\\ the negative stripes cancel in every shadow", font_size=28, color=MUTED).next_to(nax, DOWN, buff=0.4)
        self.say("Yet the position shadow stays a genuine probability at every instant: the negative stripes always cancel "
                 "when you add along p. The negativity hides between the shadows.", Write(pos))
        self.say("So here is the lesson. Quantum and classical agree as long as the spot stays smooth. The difference is born "
                 "where the classical flow folds phase space. We will soon see exactly why.")
        self.clear(axq, lq, tq, levq, iq, nax, nl, ncur, pos)
