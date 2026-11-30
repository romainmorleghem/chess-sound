"""s06 · Consequences of Liouville: no attractors (damped vs Hamiltonian pendulum), Poincaré recurrence (pigeonhole)."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN,
                LEFT, RIGHT, PI, phase_axes, to_scene, level_curves, flow, sample, shoelace)
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, linear, DecimalNumber, Rectangle,
                   Ellipse, LaggedStart, Indicate)


class Recurrence(Narrated):
    def construct(self):
        self.chapter("6 · No attractors, and Poincaré recurrence")
        n = 400
        u = np.linspace(0, 2 * PI, n, endpoint=False)
        th0, p0 = 1.6 + 0.35 * np.cos(u), 0.3 + 0.35 * np.sin(u)
        A0 = shoelace(th0, p0)
        s = ValueTracker(0)
        panels = VGroup()
        for k, (gam, title, col) in enumerate(((0.0, r"Hamiltonian pendulum", GOLD), (0.35, r"with friction (not Hamiltonian)", RED))):
            ax, lab = phase_axes(w=5.6, h=3.8)
            ax.shift((3.4 if k else -3.4) * RIGHT + 0.6 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
            lev = level_curves(ax, [-0.9, -0.6, -0.2, 0.3, 0.7, 1.0, 1.4], opacity=0.25)
            tl = Tex(title, font_size=30, color=col).next_to(ax, UP, buff=0.45)
            T, TH, P = flow(th0, p0, 16, n=1600, gamma=gam)
            def blob(ax=ax, T=T, TH=TH, P=P, col=col):
                a, b = sample(T, TH, s.get_value()), sample(T, P, s.get_value())
                m = VMobject(stroke_color=col, stroke_width=2.5, fill_color=col, fill_opacity=0.45)
                m.set_points_as_corners(np.vstack([to_scene(ax, a, b), to_scene(ax, a[:1], b[:1])]))
                return m
            num = DecimalNumber(1.0, num_decimal_places=3, font_size=30, color=col)
            num.add_updater(lambda m, T=T, TH=TH, P=P: m.set_value(shoelace(sample(T, TH, s.get_value()), sample(T, P, s.get_value())) / A0))
            al = VGroup(Tex("area:", font_size=28, color=col), num).arrange(RIGHT, buff=0.15).next_to(ax, DOWN, buff=0.2)
            panels.add(VGroup(ax, lab, lev, tl, always_redraw(blob), al))
        self.say("Liouville's theorem has striking consequences. Compare the pendulum with a pendulum that has friction. "
                 "Friction is not Hamiltonian.", FadeIn(panels), run_time=1.5)
        d = self.voice("With friction, every nearby state is sucked into the bottom position, and the area of the blob "
                       "goes to zero. Without friction, the blob swirls forever, with constant area.")
        self.play(s.animate.set_value(16), run_time=max(d, 8), rate_func=linear)
        self.play(FadeOut(panels), run_time=0.6)
        cons = VGroup(Tex(r"(1) \ no asymptotically stable equilibrium: a neighbourhood $U$ would be squeezed onto a point,"
                          r" so $\mathrm{vol}(\varphi_t U)\to 0$", font_size=30),
                      Tex(r"(2) \ no attracting limit cycle either (squeezed onto a curve of zero area)", font_size=30)
                      ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(UP, buff=1.0)
        for c in cons:
            c.scale_to_fit_width(min(c.width, 12.6))
        self.say("So a Hamiltonian system has no asymptotically stable equilibrium: nearby states would be squeezed onto a "
                 "point. Nor a stable limit cycle. No attractors at all.", Write(cons), run_time=4)
        thm = Tex(r"\textbf{Theorem (Poincaré recurrence).} If the flow preserves a region $D$ of finite volume, then for every open"
                  r" $U\subset D$, almost every point of $U$ returns to $U$ infinitely often.", font_size=30, color=RED)
        thm.scale_to_fit_width(12.4).next_to(cons, DOWN, buff=0.5)
        self.say("Even stranger, Poincaré recurrence. If the motion stays in a region of finite volume, for instance a "
                 "bounded energy level, almost every state comes back arbitrarily close to where it started, again and again.", Write(thm), run_time=4)
        self.play(FadeOut(cons), thm.animate.to_edge(UP, buff=0.9), run_time=0.6)
        box = Rectangle(width=6.0, height=3.4, color=FG, stroke_width=2.5).shift(2.6 * LEFT + 1.3 * DOWN)
        bl = Tex("$D$", font_size=32).next_to(box, UL, buff=0.1)
        rng = np.random.default_rng(5)
        pos = [box.get_center() + np.array([rng.uniform(-2.4, 2.4), rng.uniform(-1.25, 1.25), 0]) for _ in range(11)]
        pos[0] = box.get_center() + np.array([-1.8, 0.6, 0])
        pos[10] = pos[0] + np.array([0.45, -0.25, 0])
        Us = VGroup(*[Ellipse(width=1.3, height=0.8, color=(GOLD if k == 0 else TEAL), fill_opacity=0.35, stroke_width=2).move_to(q) for k, q in enumerate(pos)])
        labs = VGroup(MathTex("U", font_size=28, color=GOLD).move_to(Us[0]),
                      *[MathTex(rf"\varphi_{{{k}\tau}}U" if k > 1 else r"\varphi_\tau U", font_size=22, color=TEAL).move_to(Us[k]) for k in range(1, 11)])
        pf = VGroup(Tex(r"$U, \varphi_\tau U, \varphi_{2\tau}U, \dots$ all have the same volume,", font_size=28),
                    Tex(r"and all fit in $D$: they cannot be disjoint.", font_size=28),
                    MathTex(r"\varphi_{j\tau}U\cap\varphi_{k\tau}U \neq \emptyset \ \Rightarrow\ \varphi_{(k-j)\tau}U\cap U\neq\emptyset", font_size=30, color=GOLD)
                    ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(RIGHT, buff=0.35).shift(1.0 * DOWN)
        self.say("Why? U and its images after one, two, three units of time all have the same volume, inside a finite "
                 "volume. They cannot all be disjoint.", Create(box), FadeIn(bl), LaggedStart(*[FadeIn(VGroup(Us[k], labs[k])) for k in range(11)], lag_ratio=0.3), Write(pf[:2]), run_time=5)
        self.say("So two of them overlap, and flowing back, some image of U meets U itself: some states return. A "
                 "refinement of this argument gives almost every state, infinitely often.", Indicate(VGroup(Us[0], Us[10]), color=RED), Write(pf[2]), run_time=2.5)
        self.say("A gas in a box will eventually return close to its initial state. But its phase space has more than ten "
                 "to the twenty three dimensions, and the waiting time dwarfs the age of the universe.")
        self.play(FadeOut(VGroup(box, bl, Us, labs, pf, thm)), run_time=0.6)
