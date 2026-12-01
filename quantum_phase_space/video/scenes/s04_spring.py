"""s04 · The spring: a coherent state rotates rigidly; energy eigenstates are rings; W_n(0,0) = (−1)^n/πħ (proof);
rings sit on the classical orbits with ∮ p dq = (n + ½) h."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, Circle, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene, curve, image_on, set_rgb, sign_legend)
from qsim import colorize, fock_wigner
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, Axes, ValueTracker, always_redraw, linear, LaggedStart, Group


class Spring(Narrated):
    def construct(self):
        self.chapter("4 · The spring: rotating spots and rings")
        g = np.linspace(-4.5, 4.5, 221)
        XX, PP = np.meshgrid(g, g)
        A = 2.6
        def W_at(t):
            x0 = XX * np.cos(t) - PP * np.sin(t); p0 = PP * np.cos(t) + XX * np.sin(t)
            return np.exp(-(x0 - A) ** 2 - p0 ** 2) / np.pi
        pax, lab = phase_axes(xr=(-4.5, 4.5), yr=(-4.5, 4.5), w=4.6, h=4.6, xl="x", yl="p")
        pax.shift(3.3 * LEFT + 1.1 * DOWN); lab[0].next_to(pax.x_axis, RIGHT, buff=0.1); lab[1].next_to(pax.y_axis, UP, buff=0.1)
        t = self.clock(0.9)
        img = image_on(pax, colorize(W_at(0), 1 / np.pi), (-4.5, 4.5), (-4.5, 4.5))
        img.add_updater(lambda m: set_rgb(m, colorize(W_at(t.get_value()), 1 / np.pi)))
        orbit = Circle(radius=A * pax.x_length / 9, color=GREEN, stroke_width=2, stroke_opacity=0.5).move_to(pax.c2p(0, 0))
        top = Axes(x_range=[-4.5, 4.5, 1], y_range=[0, 0.65, 1], x_length=4.6, y_length=1.0, tips=False,
                   axis_config=dict(color=MUTED, include_ticks=False)).next_to(pax, UP, buff=0.2)
        def mx():
            c = A * np.cos(t.get_value())
            return curve(top, g, np.exp(-(g - c) ** 2) / np.sqrt(np.pi), GOLD)
        mg = always_redraw(mx)
        h = MathTex(r"H = \frac{p^2}{2m} + \frac12 m\omega^2x^2\qquad(\text{units } m = \omega = 1;\ \text{pictures with } \hbar = 1)", font_size=30).to_edge(UP, buff=0.9).shift(2.6 * RIGHT)
        self.say("Next, the spring: the harmonic oscillator, in units where the mass and the frequency are one. In the pictures, h bar is one too.",
                 Write(h))
        self.say("Start with the Gaussian spot, pulled away from the centre. This is called a coherent state.",
                 Create(pax), FadeIn(lab), FadeIn(img), Create(orbit))
        self.say("It simply turns around the origin, rigidly, along the classical orbit, without spreading. Its shadow on "
                 "x swings back and forth like the classical mass: the most classical quantum state there is.", Create(top), FadeIn(mg))
        self.wait(3)
        img.clear_updaters()
        self.clear(pax, lab, img, orbit, top, mg, h)
        # états propres
        gg = np.linspace(-4, 4, 161); XG, PG = np.meshgrid(gg, gg)
        panels = Group()
        for n in range(6):
            a, l = phase_axes(xr=(-4, 4), yr=(-4, 4), w=2.5, h=2.5, xl="x", yl="p")
            for m_ in l: m_.scale(0.7)
            im = image_on(a, colorize(fock_wigner(n, XG, PG), 1 / np.pi), (-4, 4), (-4, 4))
            lbl = MathTex(rf"n = {n}", font_size=28).next_to(a, UP, buff=0.05)
            panels.add(Group(im, a, lbl))
        panels.arrange_in_grid(rows=2, cols=3, buff=(0.5, 0.45)).shift(0.4 * DOWN)
        leg = sign_legend(3.0 * UP + 5.0 * RIGHT)
        self.say("Now the states of definite energy, the ones with a precise energy level n. Here are their Wigner "
                 "functions, for n from zero to five.", LaggedStart(*[FadeIn(p) for p in panels], lag_ratio=0.25), FadeIn(leg), run_time=3)
        self.say("Each one is a set of concentric rings. They are perfectly round, so the rotation of phase space leaves "
                 "them unchanged: that is why these states do not evolve.")
        self.say("And look at the colours. Blue means negative. From n equals one on, W takes negative values: at the "
                 "very centre for odd n, and on alternating rings.")
        self.clear(panels, leg)
        pr = VGroup(MathTex(r"W(0, 0) = \frac{1}{\pi\hbar}\int \psi^*(y)\,\psi(-y)\,dy", font_size=40),
                    MathTex(r"\psi_1(-y) = -\psi_1(y)\ \ \Rightarrow\ \ W_1(0,0) = -\frac{1}{\pi\hbar}\int|\psi_1|^2 = -\frac{1}{\pi\hbar}", font_size=40, color=BLUE),
                    Tex(r"in general $W_n(0,0) = (-1)^n/\pi\hbar$: \ negativity is forced by symmetry", font_size=30, color=MUTED)
                    ).arrange(DOWN, buff=0.45).to_edge(UP, buff=1.1)
        self.say("Is this a numerical accident? No, and the proof takes one line. At the origin, the recipe compares the wave "
                 "at y and at minus y.", Write(pr[0]))
        self.say("The first excited state is odd: psi of minus y is minus psi of y. So the integral is minus the total "
                 "probability: W at the centre is exactly minus one over pi h bar.", Write(pr[1]))
        self.say("No probability can be negative. W is something else.", Write(pr[2]))
        self.clear(pr)
        n = 4
        a2, l2 = phase_axes(xr=(-4.2, 4.2), yr=(-4.2, 4.2), w=4.4, h=4.4, xl="x", yl="p")
        a2.shift(4.1 * LEFT + 0.6 * DOWN); l2[0].next_to(a2.x_axis, RIGHT, buff=0.1); l2[1].next_to(a2.y_axis, UP, buff=0.1)
        g2 = np.linspace(-4.2, 4.2, 211); X2, P2 = np.meshgrid(g2, g2)
        im2 = image_on(a2, colorize(fock_wigner(n, X2, P2), 1 / np.pi), (-4.2, 4.2), (-4.2, 4.2))
        rr = np.sqrt(2 * n + 1)
        circ = Circle(radius=rr * a2.x_length / 8.4, color=GREEN, stroke_width=3).move_to(a2.c2p(0, 0))
        bs = VGroup(MathTex(r"E_n = \Big(n + \tfrac12\Big)\hbar\omega", font_size=40),
                    MathTex(r"H = \tfrac12\big(p^2 + x^2\big) = E_n", font_size=36, color=GREEN),
                    MathTex(r"\underbrace{x^2 + p^2}_{r^2} = (2n+1)\,\hbar", font_size=38, color=GREEN),
                    VGroup(MathTex(r"\oint p\,dq = \pi r^2 = \pi(2n+1)\,\hbar", font_size=36, color=GOLD),
                           MathTex(r"= \Big(n + \tfrac12\Big)\,2\pi\hbar = \Big(n + \tfrac12\Big)h", font_size=36, color=GOLD)).arrange(DOWN, buff=0.2),
                    MathTex(r"\Longleftrightarrow\quad \frac{1}{2\pi}\oint p\,dq = \Big(n + \tfrac12\Big)\hbar", font_size=36, color=GOLD)
                    ).arrange(DOWN, buff=0.32).to_edge(RIGHT, buff=0.3)
        self.say("One last look, at n equals four. The energy of level n is n plus one half, times h bar omega.", Create(a2), FadeIn(l2), FadeIn(im2), Write(bs[0]))
        self.say("Draw the classical orbit with that energy, in green. With m and omega equal to one, it is a circle whose "
                 "radius squared is two n plus one, times h bar. The outer ring of W sits right on it.", Create(circ), Write(bs[1:3]))
        self.say("The area enclosed by this orbit, the integral of p d q, is pi r squared: n plus one half, times two pi h "
                 "bar, that is, times Planck's constant h.", Write(bs[3]))
        self.say("Equivalently, divided by two pi, it is n plus one half, times h bar. The energy levels are the orbits "
                 "enclosing a whole number of quantum cells, plus a half.", Write(bs[4]))
        self.clear(a2, l2, im2, circ, bs)
