"""s01 · A quantum state is not a point: Gaussian packet, position and momentum distributions, Δx Δp = ħ/2."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN,
                LEFT, RIGHT, PI, phase_axes, to_scene, curve)
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, smooth, Axes, Rectangle,
                   DecimalNumber, DashedLine)


class NotAPoint(Narrated):
    def construct(self):
        self.chapter("1 · A quantum state is not a point")
        ax, lab = phase_axes(xr=(-4, 4), yr=(-4, 4), w=4.4, h=4.4, xl="x", yl="p")
        ax.shift(3.3 * LEFT + 1.0 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        pt = Dot(ax.c2p(1.5, 1.0), color=GOLD, radius=0.1)
        ptl = MathTex(r"(x, p)", font_size=30, color=GOLD).next_to(pt, UR, buff=0.08)
        cl = Tex(r"classical: \ one state $=$ one point", font_size=32).to_edge(RIGHT, buff=0.8).shift(1.5 * UP)
        self.say("In the Hamiltonian video, the state of a system was a single point in phase space: a position and a "
                 "momentum, both known exactly.", Create(ax), FadeIn(lab), FadeIn(pt), FadeIn(ptl), Write(cl))
        q = VGroup(Tex(r"quantum: \ a wave function $\psi(x)$", font_size=32),
                   VGroup(MathTex(r"|\psi(x)|^2:\ \text{position}", font_size=32), MathTex(r"|\tilde\psi(p)|^2:\ \text{momentum}", font_size=32)).arrange(DOWN, buff=0.2),
                   MathTex(r"\tilde\psi(p) = \frac{1}{\sqrt{2\pi\hbar}}\int\psi(x)\,e^{-ipx/\hbar}\,dx", font_size=32)
                   ).arrange(DOWN, buff=0.3).next_to(cl, DOWN, buff=0.5)
        self.say("In quantum mechanics, the state is a wave function, psi of x.", Write(q[0]))
        self.say("Its squared modulus gives the probabilities of the positions. The probabilities of the momenta come from "
                 "another function, its Fourier transform.", Write(q[1:]))
        self.clear(pt, ptl, cl, q)
        top = Axes(x_range=[-4, 4, 1], y_range=[0, 1.3, 1], x_length=4.4, y_length=1.3, tips=False,
                   axis_config=dict(color=MUTED, include_ticks=False)).next_to(ax, UP, buff=0.25)
        side = Axes(x_range=[0, 1.3, 1], y_range=[-4, 4, 1], x_length=1.3, y_length=4.4, tips=False,
                    axis_config=dict(color=MUTED, include_ticks=False)).next_to(ax, RIGHT, buff=0.25)
        lt = MathTex(r"|\psi(x)|^2", font_size=28, color=GOLD).next_to(top, LEFT, buff=0.15)
        ls = MathTex(r"|\tilde\psi(p)|^2", font_size=28, color=TEAL).next_to(side, UP, buff=0.12)
        s = ValueTracker(1.0)
        xs = np.linspace(-4, 4, 300)
        def marg():
            sg = s.get_value()
            px = np.exp(-xs ** 2 / sg ** 2) / (np.sqrt(np.pi) * sg)
            pp = sg * np.exp(-(sg * xs) ** 2) / np.sqrt(np.pi)
            return VGroup(curve(top, xs, np.minimum(px, 1.3), GOLD), curve(side, np.minimum(pp, 1.3), xs, TEAL))
        mg = always_redraw(marg)
        def box():
            sg = s.get_value(); dx, dp = sg / np.sqrt(2), 1 / (np.sqrt(2) * sg)
            r = Rectangle(width=2 * dx * ax.x_length / 8, height=2 * dp * ax.y_length / 8, color=PURPLE, fill_opacity=0.25, stroke_width=3)
            return r.move_to(ax.c2p(0, 0))
        bx = always_redraw(box)
        self.say("Take the simplest wave, a Gaussian bump. Here is its position distribution, on top, and its momentum "
                 "distribution, on the side.", Create(top), Create(side), FadeIn(lt), FadeIn(ls), FadeIn(mg))
        self.say("Mark the typical spread in position, delta x, and in momentum, delta p. They define a small rectangle in "
                 "phase space.", FadeIn(bx))
        vals = VGroup(MathTex(r"\Delta x\,\Delta p =", font_size=34), DecimalNumber(0.5, num_decimal_places=3, font_size=34),
                      MathTex(r"\hbar", font_size=34)).arrange(RIGHT, buff=0.12).to_edge(RIGHT, buff=1.2).shift(1.6 * UP)
        vals[1].add_updater(lambda m: m.set_value(0.5))
        self.say("Now squeeze the wave in position. The momentum distribution spreads out. Stretch it: the momenta "
                 "concentrate. The rectangle changes shape, but never shrinks.", FadeIn(vals))
        self.play(s.animate.set_value(0.45), run_time=3, rate_func=smooth)
        self.play(s.animate.set_value(2.0), run_time=3.5, rate_func=smooth)
        self.play(s.animate.set_value(1.0), run_time=2.5, rate_func=smooth)
        hz = VGroup(MathTex(r"\Delta x\,\Delta p \;\ge\; \frac{\hbar}{2}", font_size=44, color=PURPLE),
                    Tex(r"(Heisenberg; equality for the Gaussian)", font_size=26, color=MUTED),
                    Tex(r"$\hbar$ is an \emph{action}:\\ an area in phase space", font_size=30)
                    ).arrange(DOWN, buff=0.3).next_to(vals, DOWN, buff=0.5).to_edge(RIGHT, buff=0.4)
        self.say("This is Heisenberg's uncertainty relation: the product of the two spreads is at least h bar over two. "
                 "The Gaussian is the best one can do.", Write(hz[:2]))
        self.say("And h bar is an action: position times momentum. In other words, an area in phase space, measured in the "
                 "same units as the integral of p d q we met in the Hamiltonian video.", Write(hz[2]))
        self.say("So a quantum state cannot be a point. At best, it is a blurred spot whose area is of order h bar. The "
                 "question is: can we still draw it?")
        self.clear(ax, lab, top, side, lt, ls, mg, bx, vals, hz)
