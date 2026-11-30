"""s04 · Legendre transform: geometry (max gap), examples, involution dg = q dp; thermodynamics aside; L ↦ H."""
from hc import Narrated, np, VGroup, Dot, Line, DashedLine, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN, LEFT, RIGHT
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, Axes, SurroundingRectangle,
                   Arrow, CurvedArrow, Rectangle, smooth, UL, UR, DL, DR)


class Legendre(Narrated):
    def construct(self):
        self.chapter("4 · The Legendre transform")
        ax = Axes(x_range=[-0.5, 3, 1], y_range=[-0.5, 4.5, 1], x_length=6, y_length=5.2, tips=False,
                  axis_config=dict(color=MUTED, include_ticks=False)).shift(3.3 * LEFT + 0.4 * DOWN)
        lx = MathTex("q", font_size=32, color=MUTED).next_to(ax.x_axis, RIGHT, buff=0.1)
        f = lambda q: 0.5 * q * q + 0.3
        gr = ax.plot(f, x_range=[-0.5, 2.85], color=FG, stroke_width=3)
        fl = MathTex("f(q)", font_size=32).next_to(ax.c2p(2.85, f(2.85)), LEFT, buff=0.15)
        hyp = MathTex(r"f \text{ smooth},\ f'' > 0", font_size=32, color=MUTED).to_edge(UP, buff=1.0).shift(2.8 * RIGHT)
        self.say("The step from L to H has a name: the Legendre transform. Take a smooth function f, strictly convex.",
                 Create(ax), FadeIn(lx), Create(gr), FadeIn(fl), FadeIn(hyp))
        p = ValueTracker(1.0)
        line = always_redraw(lambda: Line(ax.c2p(0, 0), ax.c2p(min(3, 4.4 / p.get_value()), min(3, 4.4 / p.get_value()) * p.get_value()), color=RED, stroke_width=3))
        def gap():
            pp = p.get_value(); q = pp           # f'(q) = q = p
            return VGroup(Line(ax.c2p(q, f(q)), ax.c2p(q, pp * q), color=PURPLE, stroke_width=6),
                          Dot(ax.c2p(q, f(q)), color=GOLD, radius=0.08),
                          DashedLine(ax.c2p(q - 0.8, f(q) - 0.8 * pp), ax.c2p(min(q + 0.8, 3), f(q) + (min(q + 0.8, 3) - q) * pp), color=GOLD, stroke_width=2))
        gp = always_redraw(gap)
        dfn = VGroup(MathTex(r"g(p) = \max_q\big(p\,q - f(q)\big)", font_size=40, color=PURPLE),
                     MathTex(r"= p\,q - f(q)\quad\text{where } f'(q) = p", font_size=36)).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(hyp, DOWN, buff=0.5)
        self.say("Pick a slope p, and draw the line through the origin with that slope, in red. Look at the vertical gap "
                 "between the line and the graph, p q minus f of q.", Create(line))
        self.say("The gap is largest exactly where the graph is parallel to the line: where f prime of q equals p. That "
                 "maximal gap, in purple, is the Legendre transform g of p.", FadeIn(gp), Write(dfn), run_time=3)
        self.play(p.animate.set_value(2.2), run_time=2.5, rate_func=smooth)
        self.play(p.animate.set_value(0.6), run_time=2.5, rate_func=smooth)
        exs = VGroup(MathTex(r"q^2 \ \longleftrightarrow\ \frac{p^2}{4}", font_size=34),
                     MathTex(r"e^q \ \longleftrightarrow\ p\,(\ln p - 1)", font_size=34),
                     MathTex(r"\frac{q^\alpha}{\alpha}\ \longleftrightarrow\ \frac{p^\beta}{\beta},\quad \frac1\alpha + \frac1\beta = 1", font_size=34),
                     MathTex(r"\tfrac12 m\dot q^2 \ \longleftrightarrow\ \frac{p^2}{2m}", font_size=38, color=GOLD)
                     ).arrange(DOWN, buff=0.32, aligned_edge=LEFT).next_to(dfn, DOWN, buff=0.5)
        self.say("Examples. q squared becomes p squared over four; the exponential, p log p minus p; a power alpha, the "
                 "conjugate power beta. And kinetic energy becomes p squared over two m.", Write(exs), run_time=4)
        self.play(FadeOut(VGroup(exs, dfn, hyp)), run_time=0.5)
        inv = VGroup(MathTex(r"dg = d(pq - f) = q\,dp + p\,dq - f'(q)\,dq = q\,dp", font_size=34),
                     MathTex(r"\Rightarrow\ g'(p) = q,\qquad f(q) = p\,q - g(p)", font_size=36, color=GOLD),
                     MathTex(r"f \ \overset{\mathcal L}{\longleftrightarrow}\ g, \qquad df = p\,dq,\quad dg = q\,dp", font_size=36, color=TEAL)
                     ).arrange(DOWN, buff=0.4).to_edge(RIGHT, buff=0.5).shift(0.6 * UP)
        self.say("Why is this the right operation? Differentiate g: the p d q terms cancel, and d g is q d p. So the "
                 "derivative of g gives back q, and applying the transform twice returns f.", Write(inv[0]), Write(inv[1]), run_time=3.5)
        self.say("Same information, other variable: nothing is lost. Thermodynamics uses the very same trick, from "
                 "internal energy to free energy and enthalpy.", Write(inv[2]))
        self.play(FadeOut(VGroup(ax, lx, gr, fl, line, gp, inv)), run_time=0.6)
        fin = VGroup(MathTex(r"H(q,p,t) = \max_{\dot q}\big(p\,\dot q - L(q,\dot q,t)\big)", font_size=44, color=GOLD),
                     Tex(r"Legendre transform of $L$ in the velocity, $q$ and $t$ frozen;\\ requires $\dfrac{\partial^2 L}{\partial\dot q^2} > 0$ (e.g.\ $m > 0$)", font_size=32, color=MUTED)
                     ).arrange(DOWN, buff=0.45)
        self.say("Back to mechanics. The Hamiltonian is the Legendre transform of the Lagrangian in the velocity "
                 "variable, with position and time frozen. It needs L to be convex in q dot, which a positive mass "
                 "guarantees.", Write(fin), run_time=3)
        self.play(FadeOut(fin), run_time=0.6)
