"""s05 · Phase space, Hamiltonian flow, Liouville's theorem: free-fall shear, pendulum blob with constant area, proof."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN, LEFT,
                RIGHT, PI, phase_axes, to_scene, level_curves, flow, sample, shoelace)
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, linear, DecimalNumber,
                   SurroundingRectangle, LaggedStart)


class Liouville(Narrated):
    def construct(self):
        self.chapter("5 · Phase space and Liouville's theorem")
        hd = VGroup(Tex(r"configuration space $M$: \ dimension $n$", font_size=30),
                    Tex(r"phase space: \ dimension $2n$, \ points $(q, p)$", font_size=30),
                    MathTex(r"X_H = \Big(\frac{\partial H}{\partial p},\, -\frac{\partial H}{\partial q}\Big), \qquad \varphi_t : (q,p)_0 \mapsto (q,p)_t", font_size=34, color=GOLD)
                    ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).to_corner(UR, buff=0.4).shift(0.45 * DOWN)
        ax, lab = phase_axes(w=6.6, h=4.6)
        ax.shift(3.2 * LEFT + 0.9 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        lev = level_curves(ax, [-0.9, -0.6, -0.2, 0.3, 0.7, 1.0, 1.4, 2.0], opacity=0.3)
        field = VGroup()
        for th in np.linspace(-2.8, 2.8, 13):
            for p in np.linspace(-2.2, 2.2, 9):
                v = np.array([p, -np.sin(th)]); n = np.hypot(*v) + 1e-9
                a, b = to_scene(ax, th, p)[0], to_scene(ax, th + 0.32 * v[0] / n, p + 0.32 * v[1] / n)[0]
                field.add(Arrow(a, b, buff=0, color=BLUE, stroke_width=2.5, max_tip_length_to_length_ratio=0.35))
        self.say("Positions alone live in a space of dimension n. Positions and momenta together form phase space, of "
                 "dimension two n. Hamilton's equations are a vector field on it, and following that field for a time t "
                 "gives the flow, phi t.", Create(ax), FadeIn(lab), FadeIn(lev), Write(hd), LaggedStart(*[Create(a) for a in field], lag_ratio=0.005), run_time=4)
        thm = Tex(r"\textbf{Theorem (Liouville).}\\ The Hamiltonian flow preserves volume\\ in phase space.", font_size=34, color=RED)
        thm.next_to(hd, DOWN, buff=0.5).to_edge(RIGHT, buff=0.6)
        self.say("First great theorem, due to Liouville: the flow preserves volume. Take any region of initial "
                 "states; let every point flow; the region moves and deforms, but its volume never changes.", Write(thm))
        # pendule : une tache
        n = 500
        u = np.linspace(0, 2 * PI, n, endpoint=False)
        th0, p0 = 1.25 + 0.42 * np.cos(u), 0.0 + 0.42 * np.sin(u)
        T, TH, P = flow(th0, p0, 24, n=2400)
        s = ValueTracker(0)
        def blob():
            a, b = sample(T, TH, s.get_value()), sample(T, P, s.get_value())
            m = VMobject(stroke_color=GOLD, stroke_width=2.5, fill_color=GOLD, fill_opacity=0.45)
            m.set_points_as_corners(np.vstack([to_scene(ax, a, b), to_scene(ax, a[:1], b[:1])]))
            return m
        bl = always_redraw(blob)
        A0 = shoelace(th0, p0)
        area = DecimalNumber(1.0, num_decimal_places=3, font_size=34, color=GOLD)
        area.add_updater(lambda m: m.set_value(shoelace(sample(T, TH, s.get_value()), sample(T, P, s.get_value())) / A0))
        al = VGroup(Tex("area / initial area $=$", font_size=30, color=GOLD), area).arrange(RIGHT, buff=0.2).next_to(ax, DOWN, buff=0.25)
        self.play(FadeOut(field), FadeIn(bl), FadeIn(al), run_time=0.8)
        d = self.voice("Watch it on the pendulum. A disk of initial conditions: inner states swing faster than outer ones, "
                       "so the disk shears and stretches into a long filament. Yet its area, computed numerically "
                       "below, stays exactly one.")
        self.play(s.animate.set_value(24), run_time=max(d, 10), rate_func=linear)
        self.play(FadeOut(VGroup(bl, al, lev)), run_time=0.5)
        # chute libre : cisaillement
        ax2, lab2 = phase_axes(xr=(-1, 3), yr=(-3, 3), w=6.0, h=4.4, xl="y", yl="p")
        ax2.move_to(ax); lab2[0].next_to(ax2.x_axis, RIGHT, buff=0.1); lab2[1].next_to(ax2.y_axis, UP, buff=0.1)
        tt = ValueTracker(0)
        sq = np.array([[0.2, 1.0], [0.8, 1.0], [0.8, 2.2], [0.2, 2.2]])        # (y, p), m = 1, g = 1
        def para():
            t = tt.get_value()
            y = sq[:, 0] + sq[:, 1] * t - 0.5 * t * t; p = sq[:, 1] - t
            m = VMobject(stroke_color=TEAL, stroke_width=3, fill_color=TEAL, fill_opacity=0.45)
            m.set_points_as_corners(np.vstack([to_scene(ax2, y, p), to_scene(ax2, y[:1], p[:1])]))
            return m
        pg = always_redraw(para)
        ff = MathTex(r"y_t = y + \frac pm t - \tfrac12 g t^2,\quad p_t = p - mgt", font_size=30, color=TEAL).next_to(ax2, DOWN, buff=0.25)
        self.play(FadeOut(VGroup(ax, lab)), FadeIn(VGroup(ax2, lab2)), run_time=0.5)
        d = self.voice("Free fall is even simpler: the flow is a shear plus a translation. A square of initial states "
                       "becomes a parallelogram, with the same base and the same height.")
        self.play(FadeIn(pg), Write(ff), run_time=1)
        self.play(tt.animate.set_value(2.6), run_time=max(d - 1, 2), rate_func=linear)
        self.play(FadeOut(VGroup(ax2, lab2, pg, ff, hd)), thm.animate.to_edge(UP, buff=0.9).set_x(0), run_time=0.7)
        pr = VGroup(MathTex(r"\varphi_t(q,p) = \Big(q + t\,\frac{\partial H}{\partial p},\ p - t\,\frac{\partial H}{\partial q}\Big) + O(t^2)", font_size=36),
                    MathTex(r"\det D\varphi_t = \begin{vmatrix} 1 + t\,H_{pq} & t\,H_{pp} \\ -t\,H_{qq} & 1 - t\,H_{qp}\end{vmatrix} + O(t^2) = 1 + t\,(H_{pq} - H_{qp}) + O(t^2) = 1 + O(t^2)", font_size=32),
                    MathTex(r"\frac{d}{dt}\Big|_{t=0}\operatorname{vol}(\varphi_t D) = \int_D \operatorname{div} X_H = \int_D \Big(\frac{\partial^2 H}{\partial q\,\partial p} - \frac{\partial^2 H}{\partial p\,\partial q}\Big) = 0", font_size=32),
                    MathTex(r"\varphi_{t+s} = \varphi_s\circ\varphi_t\ \Rightarrow\ \frac{d}{dt}\operatorname{vol}(\varphi_t D) = 0 \text{ for all } t", font_size=32, color=GOLD)
                    ).arrange(DOWN, buff=0.4).next_to(thm, DOWN, buff=0.5)
        self.say("Proof, in one degree of freedom. For a short time t, the flow moves each point by t times the field, "
                 "plus order t squared.", Write(pr[0]))
        self.say("Its Jacobian determinant is one, plus t times the difference of the two mixed second derivatives of H, "
                 "which is zero. Volume does not change to first order.", Write(pr[1]), run_time=3)
        self.say("Said differently, the divergence of the Hamiltonian field vanishes, by symmetry of second "
                 "derivatives.", Write(pr[2]))
        self.say("And since flowing for t plus s is flowing for t then for s, the derivative vanishes at every time: "
                 "the volume is constant. The same computation works in any dimension.", Write(pr[3]))
        self.play(FadeOut(VGroup(pr, thm)), run_time=0.6)
