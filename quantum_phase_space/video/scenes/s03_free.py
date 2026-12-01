"""s03 · Free particle: the packet spreads because W shears; ∂W/∂t = −(p/m) ∂W/∂x exactly (Liouville)."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene, curve, image_on, set_rgb)
from qsim import colorize
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, Axes, ValueTracker, always_redraw, linear, smooth


class Free(Narrated):
    def construct(self):
        self.chapter("3 · The free particle: spreading is a shear")
        X0, SG = -1.0, 1.0
        gx = np.linspace(-4, 6, 251); gp = np.linspace(-3, 3, 151)
        XX, PP = np.meshgrid(gx, gp)
        W_at = lambda t: np.exp(-(XX - PP * t - X0) ** 2 / SG ** 2 - SG ** 2 * PP ** 2) / np.pi
        pax, lab = phase_axes(xr=(-4, 6), yr=(-3, 3), w=7.0, h=4.2, xl="x", yl="p")
        pax.shift(2.4 * LEFT + 1.2 * DOWN); lab[0].next_to(pax.x_axis, RIGHT, buff=0.1); lab[1].next_to(pax.y_axis, UP, buff=0.1)
        t = ValueTracker(0)
        img = image_on(pax, colorize(W_at(0), 1 / np.pi), (-4, 6), (-3, 3))
        img.add_updater(lambda m: set_rgb(m, colorize(W_at(t.get_value()), 1 / np.pi)))
        top = Axes(x_range=[-4, 6, 1], y_range=[0, 1.1, 1], x_length=7.0, y_length=1.2, tips=False,
                   axis_config=dict(color=MUTED, include_ticks=False)).next_to(pax, UP, buff=0.25)
        def mx():
            tt = t.get_value(); s2 = SG ** 2 * (1 + (tt / SG ** 2) ** 2)        # largeur² de |ψ|² (m = ħ = 1)
            return curve(top, gx, np.exp(-(gx - X0) ** 2 / s2) / np.sqrt(np.pi * s2), GOLD)
        mg = always_redraw(mx)
        lt = MathTex(r"|\psi(x,t)|^2", font_size=28, color=GOLD).next_to(top, RIGHT, buff=0.15)
        self.say("Let's put W to work, starting with the simplest system of all: a free particle, with no force. A "
                 "Gaussian wave packet, at rest on average.", Create(pax), FadeIn(lab), FadeIn(img), Create(top), FadeIn(mg), FadeIn(lt))
        self.say("Quantum mechanics says the packet spreads out as time goes on. Watch both pictures at once.")
        self.play(t.animate.set_value(2.5), run_time=7, rate_func=linear)
        expl = VGroup(Tex(r"fast states ($p>0$) move right,\\ slow ones ($p<0$) move left", font_size=30),
                      Tex(r"the spot is \textbf{sheared};\\ its shadow on $x$ widens", font_size=30, color=GOLD),
                      Tex(r"its shadow on $p$ does not change", font_size=30, color=TEAL)
                      ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(RIGHT, buff=0.35).shift(0.3 * DOWN)
        self.say("In phase space the explanation is plain. The parts with positive momentum move to the right, those with "
                 "negative momentum move to the left. The spot is sheared.", Write(expl[0]))
        self.say("Its shadow on the position axis gets wider: that is the spreading of the wave packet. Its shadow on the "
                 "momentum axis does not change: momentum is conserved.", Write(expl[1:]))
        self.play(t.animate.set_value(0), run_time=2.5, rate_func=smooth)
        self.play(t.animate.set_value(2.5), run_time=3.0, rate_func=linear)
        self.clear(expl)
        eq = VGroup(MathTex(r"\frac{\partial W}{\partial t} = -\frac{p}{m}\,\frac{\partial W}{\partial x}", font_size=44, color=GOLD),
                    MathTex(r"W(x, p, t) = W\Big(x - \frac{p}{m}t,\ p,\ 0\Big)", font_size=38),
                    Tex(r"exactly Liouville's equation \\ (free fall's shear, in the Hamiltonian video)", font_size=28, color=MUTED)
                    ).arrange(DOWN, buff=0.4).to_edge(RIGHT, buff=0.35).shift(0.2 * DOWN)
        self.say("And this is exact. For a free particle, the equation for W, derived from Schrödinger's equation, is "
                 "precisely Liouville's equation: every bit of W slides at its own speed, p over m.", Write(eq[:2]))
        self.say("It's the same shear as the square of initial conditions in free fall, in the Hamiltonian video. "
                 "Quantum spreading, seen in phase space, is just classical motion of a blurred spot.", Write(eq[2]))
        img.clear_updaters()
        self.clear(pax, lab, img, top, mg, lt, eq)
