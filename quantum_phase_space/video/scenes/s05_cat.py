"""s05 · Schrödinger's cat: two spots and fringes; shadows (two bumps in x, fringes in p); spacing h / separation;
decoherence erases the fringes."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene, curve, image_on, set_rgb, sign_legend)
from qsim import colorize, cat_wigner
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, Axes, ValueTracker, always_redraw, smooth, DecimalNumber


class Cat(Narrated):
    def construct(self):
        self.chapter("5 · Schrödinger's cat in phase space")
        gx = np.linspace(-5.5, 5.5, 261); gp = np.linspace(-3.2, 3.2, 161)
        XX, PP = np.meshgrid(gx, gp)
        a = ValueTracker(2.5); c = ValueTracker(1.0)
        Wf = lambda: cat_wigner(a.get_value(), XX, PP, c.get_value())
        pax, lab = phase_axes(xr=(-5.5, 5.5), yr=(-3.2, 3.2), w=6.6, h=3.85, xl="x", yl="p")
        pax.shift(2.6 * LEFT + 1.4 * DOWN); lab[0].next_to(pax.x_axis, RIGHT, buff=0.1); lab[1].next_to(pax.y_axis, UP, buff=0.1)
        img = image_on(pax, colorize(Wf(), 0.32), (-5.5, 5.5), (-3.2, 3.2))
        img.add_updater(lambda m: set_rgb(m, colorize(Wf(), 0.32)))
        st = MathTex(r"\psi = \frac{1}{\mathcal N}\Big(\psi_{\text{left}} + \psi_{\text{right}}\Big)", font_size=36).to_edge(UP, buff=0.9).shift(2.6 * LEFT)
        leg = sign_legend(4.6 * RIGHT + 3.0 * UP)
        self.say("Now the most famous quantum state: a superposition of two different places. A particle that is both on "
                 "the left and on the right. Schrödinger's cat, in its simplest form.", Write(st))
        self.say("Its Wigner function shows two spots, one at each place, as you would expect.", Create(pax), FadeIn(lab), FadeIn(img), FadeIn(leg))
        self.say("But between them, where there is no particle at all, a striped pattern appears, alternating positive and "
                 "negative. These fringes are the quantum part of the state.")
        dg = (gx[1] - gx[0])
        top = Axes(x_range=[-5.5, 5.5, 1], y_range=[0, 0.6, 1], x_length=6.6, y_length=1.0, tips=False,
                   axis_config=dict(color=MUTED, include_ticks=False)).next_to(pax, UP, buff=0.2)
        side = Axes(x_range=[0, 1.0, 1], y_range=[-3.2, 3.2, 1], x_length=1.2, y_length=3.85, tips=False,
                    axis_config=dict(color=MUTED, include_ticks=False)).next_to(pax, RIGHT, buff=0.2)
        mx = always_redraw(lambda: curve(top, gx, Wf().sum(axis=0) * (gp[1] - gp[0]), GOLD))
        mp = always_redraw(lambda: curve(side, Wf().sum(axis=1) * dg, gp, TEAL))
        self.say("Look at the shadows. On the position axis, the fringes cancel out: just two bumps, left and right.",
                 Create(top), FadeIn(mx))
        self.say("On the momentum axis they survive: the momentum distribution has interference fringes, exactly like the "
                 "pattern behind a double slit. A double slit, seen in phase space.", Create(side), FadeIn(mp))
        sp = VGroup(Tex(r"fringe spacing in $p$:", font_size=30), MathTex(r"\Delta p = \frac{h}{\text{separation}}", font_size=40, color=GOLD)
                    ).arrange(DOWN, buff=0.25).to_edge(RIGHT, buff=0.4).shift(1.2 * UP)
        self.say("Pull the two halves further apart. The fringes get finer and finer: their spacing is Planck's constant "
                 "divided by the separation.", Write(sp))
        self.play(a.animate.set_value(4.0), run_time=4, rate_func=smooth)
        self.say("For a real cat, the separation is enormous compared with the quantum pixel, so the fringes are absurdly "
                 "fine, and extremely fragile.")
        dec = VGroup(Tex(r"\textbf{decoherence}:\\ the environment\\ blurs the fringes", font_size=30, color=RED)).next_to(sp, DOWN, buff=0.6).to_edge(RIGHT, buff=0.4)
        self.say("Let the particle interact a little with its environment, a few stray photons or air molecules. The "
                 "fringes fade away.", Write(dec))
        self.play(c.animate.set_value(0.0), run_time=5, rate_func=smooth)
        self.say("What remains is two ordinary spots: a particle that is either left or right, with probability one half "
                 "each, like a classical coin. The negative regions were the signature of the superposition; when they "
                 "vanish, the quantum behaviour vanishes with them.")
        img.clear_updaters()
        self.clear(pax, lab, img, st, leg, top, side, mx, mp, sp, dec)
