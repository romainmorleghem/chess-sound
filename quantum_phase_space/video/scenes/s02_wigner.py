"""s02 · The Wigner function: the wish (shadows), the recipe, the shadows checked numerically, properties, ground state."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene, curve, image_on, sign_legend)
from qsim import coherent_packet, wigner, colorize
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, Axes, ValueTracker, always_redraw, DashedLine, smooth, Brace


class Wigner(Narrated):
    def construct(self):
        self.chapter("2 · A picture of a quantum state")
        wish = VGroup(Tex(r"we want a function $W(x, p)$ on phase space whose shadows are", font_size=32),
                      MathTex(r"\int W(x,p)\,dp = |\psi(x)|^2,\qquad \int W(x,p)\,dx = |\tilde\psi(p)|^2", font_size=38, color=GOLD)
                      ).arrange(DOWN, buff=0.35).to_edge(UP, buff=1.0)
        self.say("Here is the wish. We want a function W of x and p, spread over phase space, whose shadows are the two "
                 "probability distributions: summed over all momenta, it should give the probability of each position; "
                 "summed over all positions, the probability of each momentum.", Write(wish))
        rec = VGroup(MathTex(r"W(x,p) = \frac{1}{\pi\hbar}\int \psi^*(x+y)\,\psi(x-y)\,e^{2ipy/\hbar}\,dy", font_size=44, color=GOLD),
                     Tex(r"Eugene Wigner, 1932", font_size=28, color=MUTED)).arrange(DOWN, buff=0.3).next_to(wish, DOWN, buff=0.6)
        self.say("Eugene Wigner found such a function in 1932. Take it as a recipe for now.", Write(rec))
        self.clear(wish)
        self.play(rec.animate.to_edge(UP, buff=0.9), run_time=1.0)
        # la recette illustrée
        ax = Axes(x_range=[-5, 5, 1], y_range=[-1, 1, 1], x_length=9, y_length=2.2, tips=False,
                  axis_config=dict(color=MUTED, include_ticks=False)).shift(0.6 * DOWN)
        xs = np.linspace(-5, 5, 600)
        psi = np.exp(-(xs - 0.5) ** 2 / 2) * np.cos(3 * xs)
        wave = curve(ax, xs, 0.9 * psi, BLUE)
        x0, y = 0.5, ValueTracker(0.9)
        def marks():
            a, b = x0 - y.get_value(), x0 + y.get_value()
            g = VGroup(DashedLine(ax.c2p(x0, -1), ax.c2p(x0, 1), color=MUTED),
                       Dot(ax.c2p(a, 0.9 * np.exp(-(a - 0.5) ** 2 / 2) * np.cos(3 * a)), color=RED),
                       Dot(ax.c2p(b, 0.9 * np.exp(-(b - 0.5) ** 2 / 2) * np.cos(3 * b)), color=RED))
            g.add(MathTex("x", font_size=28).next_to(ax.c2p(x0, -1), DOWN, buff=0.1),
                  MathTex("x-y", font_size=26, color=RED).next_to(ax.c2p(a, -1), DOWN, buff=0.1),
                  MathTex("x+y", font_size=26, color=RED).next_to(ax.c2p(b, -1), DOWN, buff=0.1))
            return g
        mk = always_redraw(marks)
        self.say("Read it slowly. Stand at a position x. Look at the wave at two points placed symmetrically around x, at "
                 "distance y on each side, and multiply the two values.", Create(ax), Create(wave), FadeIn(mk))
        self.play(y.animate.set_value(2.2), run_time=2.5, rate_func=smooth)
        self.play(y.animate.set_value(1.3), run_time=2.0, rate_func=smooth)
        expl = Tex(r"this product measures how the wave at $x$ \emph{correlates with itself}; \\ its Fourier transform in $y$ "
                   r"tells which wavelengths, hence which momenta, are present near $x$", font_size=30).to_edge(DOWN, buff=0.5)
        self.say("This product tells you how the wave around x correlates with itself. Its oscillations in y reveal the "
                 "wavelengths present near x, and a wavelength is a momentum: the Fourier transform in y turns them into "
                 "a distribution over p. That is W: what is happening near x, at momentum p.", Write(expl))
        self.clear(ax, wave, mk, expl)
        # image et ombres
        pax, lab = phase_axes(xr=(-4, 4), yr=(-4, 4), w=4.2, h=4.2, xl="x", yl="p")
        pax.shift(3.6 * LEFT + 1.3 * DOWN); lab[0].next_to(pax.x_axis, RIGHT, buff=0.1); lab[1].next_to(pax.y_axis, UP, buff=0.1)
        x = np.linspace(-12, 12, 512, endpoint=False)
        gx = np.linspace(-4, 4, 201)
        psi = coherent_packet(x, 1.0, 1.5, 1.0)
        W = wigner(psi, x, 1.0, gx, gx)
        img = image_on(pax, colorize(W, 1 / np.pi), (-4, 4), (-4, 4))
        top = Axes(x_range=[-4, 4, 1], y_range=[0, 0.7, 1], x_length=4.2, y_length=1.1, tips=False,
                   axis_config=dict(color=MUTED, include_ticks=False)).next_to(pax, UP, buff=0.2)
        side = Axes(x_range=[0, 0.7, 1], y_range=[-4, 4, 1], x_length=1.1, y_length=4.2, tips=False,
                    axis_config=dict(color=MUTED, include_ticks=False)).next_to(pax, RIGHT, buff=0.2)
        dgx = gx[1] - gx[0]
        mx = curve(top, gx, W.sum(axis=0) * dgx, GOLD); mp = curve(side, W.sum(axis=1) * dgx, gx, TEAL)
        self.say("Let's compute it for a Gaussian wave packet centred at x equals one, moving with momentum one and a "
                 "half. W is a smooth bump, sitting exactly where a classical particle would be.", Create(pax), FadeIn(lab), FadeIn(img))
        ar1 = Arrow(pax.c2p(-3.5, -3.5), pax.c2p(-3.5, 3.5), buff=0, color=GOLD, stroke_width=3)
        ar2 = Arrow(pax.c2p(-3.5, -3.5), pax.c2p(3.5, -3.5), buff=0, color=TEAL, stroke_width=3)
        self.say("Add up W along each vertical line: you get, numerically, exactly the position distribution of the wave.",
                 Create(top), GrowArrow_(ar1), Create(mx))
        self.say("Add up along each horizontal line: exactly the momentum distribution. The two shadows are right.",
                 Create(side), GrowArrow_(ar2), Create(mp))
        props = VGroup(Tex(r"$W$ is real, \ $\iint W\,dx\,dp = 1$", font_size=30),
                       Tex(r"its shadows are true probabilities", font_size=30),
                       Tex(r"but $W$ itself is \textbf{not} a probability: \\ it can be negative", font_size=30, color=BLUE),
                       Tex(r"a \emph{quasi-probability}", font_size=30, color=MUTED)
                       ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(RIGHT, buff=0.5).shift(0.2 * DOWN)
        self.say("W is a real function, its total is one, and its shadows are genuine probabilities.", Write(props[:2]))
        self.say("But W itself is not a probability density. It can take negative values, and we will soon see them. "
                 "That's why it is called a quasi-probability. Here, for a simple Gaussian, it happens to be positive "
                 "everywhere.", Write(props[2:]))
        self.clear(pax, lab, img, top, side, mx, mp, ar1, ar2, props)
        gs = VGroup(MathTex(r"\psi_0(x) = \frac{1}{(\pi\sigma^2)^{1/4}}\,e^{-x^2/2\sigma^2}", font_size=38),
                    MathTex(r"\Longrightarrow\quad W_0(x, p) = \frac{1}{\pi\hbar}\exp\!\Big(-\frac{x^2}{\sigma^2} - \frac{\sigma^2p^2}{\hbar^2}\Big)", font_size=40, color=GOLD),
                    Tex(r"a Gaussian spot of area $\sim\hbar$: \ the quantum pixel", font_size=30, color=MUTED)
                    ).arrange(DOWN, buff=0.4).next_to(rec, DOWN, buff=0.7)
        self.say("For the record: for a Gaussian of width sigma, the recipe gives a Gaussian spot in phase space, of width "
                 "sigma in position and h bar over sigma in momentum. Its area is of order h bar: the quantum pixel.", Write(gs))
        self.clear(rec, gs)


def GrowArrow_(m):
    from manim import GrowArrow
    return GrowArrow(m)
