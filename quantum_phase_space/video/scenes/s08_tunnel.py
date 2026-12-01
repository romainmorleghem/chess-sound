"""s08 · Tunnelling in phase space: double well, the Wigner function leaks through the barrier across classical
level curves; probability on the right, quantum vs classical."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, image_on, set_rgb, sign_legend, contour_mobs, curve)
from qsim import colorize
import qdata
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, linear, Axes, Dot as Dot_


class Tunnel(Narrated):
    def construct(self):
        self.chapter("8 · Tunnelling, seen from above")
        lam, a = 0.1, 2.0
        d = qdata.double_well(lam=lam, a=a)
        T, W, xs, ps = d["t"], d["W"], d["xs"], d["ps"]; vmax = 0.22
        k = lambda s: int(np.clip(np.searchsorted(T, s), 0, len(T) - 1))
        pot = Axes(x_range=[-4, 4, 1], y_range=[0, 2.6, 1], x_length=5.6, y_length=1.6, tips=False,
                   axis_config=dict(color=MUTED, include_ticks=False)).to_edge(UP, buff=0.9).shift(3.0 * LEFT)
        gx = np.linspace(-3.6, 3.6, 300)
        vc = curve(pot, gx, np.minimum(lam * (gx ** 2 - a ** 2) ** 2, 2.6), FG)
        el = Line(pot.c2p(-3.4, d["E"]), pot.c2p(3.4, d["E"]), color=GOLD, stroke_width=2)
        txt = VGroup(MathTex(r"V(x) = \lambda\,(x^2 - a^2)^2", font_size=34),
                     Tex(r"the particle's energy (gold) \\ is below the barrier", font_size=28, color=GOLD)
                     ).arrange(DOWN, buff=0.3).to_edge(RIGHT, buff=0.6).shift(2.3 * UP)
        self.say("One more quantum classic: tunnelling. A particle in a double well, two valleys separated by a hill. Its "
                 "energy, in gold, is below the top of the hill.", Create(pot), Create(vc), Create(el), Write(txt))
        ax, lab = phase_axes(xr=(-4, 4), yr=(-3.2, 3.2), w=5.6, h=4.2, xl="x", yl="p")
        ax.next_to(pot, DOWN, buff=0.35); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        XX, PP = np.meshgrid(np.linspace(-4, 4, 300), np.linspace(-3.2, 3.2, 240))
        H = PP ** 2 / 2 + lam * (XX ** 2 - a ** 2) ** 2
        lev = contour_mobs(ax, XX, PP, H, [0.4, 0.9, lam * a ** 4, 2.4], opacity=0.5)
        s = ValueTracker(0)
        img = image_on(ax, colorize(W[0], vmax), (-4, 4), (-3.2, 3.2))
        img.add_updater(lambda m: set_rgb(m, colorize(W[k(s.get_value())], vmax)))
        self.say("In phase space, the classical level curves form a figure of eight. Inside each loop, a classical "
                 "particle stays forever in its valley: it cannot cross the curve that passes over the top.",
                 Create(ax), FadeIn(lab), Create(lev))
        pr = Axes(x_range=[0, 40, 10], y_range=[0, 1, 0.5], x_length=5.0, y_length=2.4, tips=False,
                  axis_config=dict(color=MUTED, include_ticks=False)).to_edge(RIGHT, buff=0.6).shift(1.2 * DOWN)
        prl = VGroup(Tex(r"probability on the right", font_size=28).next_to(pr, UP, buff=0.2),
                     Tex(r"quantum", font_size=26, color=GOLD).next_to(pr, DOWN, buff=0.2).shift(1.2 * LEFT),
                     Tex(r"classical cloud", font_size=26, color=GREEN).next_to(pr, DOWN, buff=0.2).shift(1.2 * RIGHT))
        cq = always_redraw(lambda: curve(pr, T[:k(s.get_value()) + 1], d["PR"][:k(s.get_value()) + 1], GOLD))
        cc = always_redraw(lambda: curve(pr, T[:k(s.get_value()) + 1], d["PRc"][:k(s.get_value()) + 1], GREEN))
        self.play(FadeOut(txt), run_time=0.6)
        self.say("Launch a quantum spot in the left valley, and plot the probability of finding the particle on the "
                 "right.", FadeIn(img), Create(pr), FadeIn(prl), FadeIn(cq), FadeIn(cc))
        self.play(s.animate.set_value(12), run_time=10, rate_func=linear)
        self.say("Watch the Wigner function: part of it slides across the middle, cutting through the classical curves, "
                 "and builds up in the right valley.")
        self.play(s.animate.set_value(40), run_time=18, rate_func=linear)
        self.say("After a while, nearly all of the probability has moved to the right. The classical cloud, in green, only "
                 "lets through the few states of its fuzzy edge that are above the barrier.")
        self.say("In phase space, tunnelling has a precise meaning: the quantum flow does not follow the classical level "
                 "curves; the shape of the potential pushes W across them. Exactly how, is the next question.")
        img.clear_updaters()
        self.clear(pot, vc, el, ax, lab, lev, img, pr, prl, cq, cc)
