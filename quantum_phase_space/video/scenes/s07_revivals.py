"""s07 · Fractional revivals (Kerr oscillator): the spot smears into a ring, then reassembles into 4, 3, 2 copies and
finally one; explanation with the phases e^{-iχn²t}."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, image_on, set_rgb, sign_legend)
from qsim import colorize
import qdata
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, linear, smooth, Axes, Triangle


class Revivals(Narrated):
    def construct(self):
        self.chapter("7 · Fractional revivals")
        d = qdata.kerr()
        F, W = d["f"], d["W"]; vmax = 0.25
        k = lambda s: int(np.clip(np.searchsorted(F, s), 0, len(F) - 1))
        intro = VGroup(Tex(r"the \textbf{Kerr oscillator}: a slightly \emph{non-linear} oscillator", font_size=32),
                       Tex(r"its frequency depends a little on its energy (like the pendulum); \\ seen in the frame that turns with it", font_size=30, color=MUTED),
                       MathTex(r"E_n = \hbar\omega\,n + \hbar\chi\,n^2", font_size=42, color=GOLD)
                       ).arrange(DOWN, buff=0.3).to_edge(UP, buff=0.9)
        self.say("The pendulum's trouble was that its frequency depends on its energy. Let's isolate that effect in the "
                 "cleanest possible system: the Kerr oscillator, a slightly non-linear oscillator, used in quantum optics. "
                 "Its energy levels are unevenly spaced, by a term proportional to n squared. We watch it in a frame that "
                 "turns with the oscillator.", Write(intro))
        self.clear(intro)
        ax, lab = phase_axes(xr=(-6, 6), yr=(-6, 6), w=5.4, h=5.4, xl="x", yl="p")
        ax.shift(3.0 * LEFT + 0.4 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        s = ValueTracker(0)
        img = image_on(ax, colorize(W[0], vmax), (-6, 6), (-6, 6))
        img.add_updater(lambda m: set_rgb(m, colorize(W[k(s.get_value())], vmax)))
        bar = Axes(x_range=[0, 0.5, 0.125], y_range=[0, 1, 1], x_length=5.2, y_length=0.3, tips=False,
                   axis_config=dict(color=MUTED, include_ticks=False)).to_edge(RIGHT, buff=0.6).shift(2.6 * UP)
        ticks = VGroup(*[VGroup(Line(bar.c2p(f, 0), bar.c2p(f, 0.6), color=MUTED), MathTex(lbl, font_size=24).next_to(bar.c2p(f, 0), DOWN, buff=0.12))
                         for f, lbl in ((0, "0"), (1 / 8, r"\tfrac T8"), (1 / 6, r"\tfrac T6"), (1 / 4, r"\tfrac T4"), (1 / 2, r"\tfrac T2"))])
        cur = always_redraw(lambda: Triangle(color=GOLD, fill_opacity=1).scale(0.09).rotate(PI).move_to(bar.c2p(s.get_value(), 0.9)))
        leg = sign_legend(bar.get_center() + 1.0 * DOWN)
        self.say("Start, as always, with a Gaussian spot in the Kerr oscillator. Classically, states with more energy turn a bit faster, so the "
                 "spot would smear out into a ring, and stay smeared forever.", Create(ax), FadeIn(lab), FadeIn(img), Create(bar), FadeIn(ticks), FadeIn(cur), FadeIn(leg))
        self.play(s.animate.set_value(0.03), run_time=6, rate_func=linear)
        self.say("Quantum mechanically, it starts the same way: the spot spreads around a ring, covered with interference "
                 "fringes.")
        self.play(s.animate.set_value(1 / 8), run_time=8, rate_func=linear)
        lab4 = Tex(r"$t = T/8$: \ four copies", font_size=32, color=GOLD).next_to(leg, DOWN, buff=0.6)
        self.say("But then, at one eighth of a special time T, the ring gathers itself into four sharp copies of the original "
                 "spot, linked by interference patterns.", Write(lab4))
        self.wait(1.5)
        self.play(s.animate.set_value(1 / 6), run_time=4, rate_func=smooth)
        lab3 = Tex(r"$t = T/6$: \ three copies", font_size=32, color=GOLD).move_to(lab4)
        self.say("At one sixth, three copies.", FadeOut(lab4), Write(lab3))
        self.wait(1.0)
        self.play(s.animate.set_value(1 / 4), run_time=4, rate_func=smooth)
        lab2 = Tex(r"$t = T/4$: \ two copies: a cat", font_size=32, color=GOLD).move_to(lab4)
        self.say("At one quarter, two copies on opposite sides: a Schrödinger cat, made by the dynamics itself.", FadeOut(lab3), Write(lab2))
        self.wait(1.0)
        self.play(s.animate.set_value(1 / 2), run_time=6, rate_func=smooth)
        lab1 = Tex(r"$t = T/2$: \ one spot again", font_size=32, color=GOLD).move_to(lab4)
        self.say("And at half the time, a single spot again, perfectly reassembled on the other side. At time T it returns "
                 "to its starting point. A classical smear never undoes itself; a quantum one does.", FadeOut(lab2), Write(lab1))
        img.clear_updaters()
        self.clear(ax, lab, img, bar, ticks, cur, leg, lab1)
        why = VGroup(MathTex(r"\psi(t) = \sum_n c_n\,e^{-i\chi n^2 t}\,\psi_n,\qquad T = \frac{2\pi}{\chi}", font_size=40),
                     MathTex(r"t = \frac T4:\quad e^{-i\pi n^2/2} = \begin{cases} 1 & n \text{ even}\\ -i & n \text{ odd}\end{cases}", font_size=40, color=GOLD),
                     Tex(r"the phase only depends on $n$ modulo a small number \\ $\Rightarrow$ the state is a sum of a few rotated copies", font_size=30),
                     Tex(r"possible only because energies are \emph{discrete}: \ $n^2$ is an integer", font_size=30, color=MUTED)
                     ).arrange(DOWN, buff=0.4).to_edge(UP, buff=1.0)
        self.say("Why? Each energy level turns with its own phase, which grows like n squared.", Write(why[0]))
        self.say("At a quarter of T, that phase is one for even n, and minus i for odd n. The even and odd parts of the "
                 "state are just two simpler states, and they turn out to be two copies of the spot.", Write(why[1]))
        self.say("At other simple fractions of T, the phase depends only on n modulo a small number, and the state splits "
                 "into that many copies.", Write(why[2]))
        self.say("This works only because the energies are discrete: n squared is a whole number. It is a purely quantum "
                 "rhythm, with no classical counterpart at all.", Write(why[3]))
        self.clear(why)
