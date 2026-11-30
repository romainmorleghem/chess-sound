"""s00 · Cold open: the pendulum and its phase-space point; the whole plane flows; title."""
from hc import (Narrated, np, VGroup, Dot, FG, MUTED, GOLD, GREEN, TEAL, UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene,
                level_curves, flow, sample, pendulum_mob, ceiling)
from manim import FadeIn, FadeOut, Create, Write, Tex, Text, ValueTracker, always_redraw, linear, TracedPath, MathTex


class ColdOpen(Narrated):
    def construct(self):
        c, R = 4.4 * LEFT + 1.8 * UP, 2.0
        top = ceiling(1.8, c + 0.02 * UP)
        ax, lab = phase_axes(w=7.0, h=4.6)
        ax.shift(2.0 * RIGHT + 0.3 * DOWN); lab = phase_axes(w=7.0, h=4.6)[1]
        lab[0].next_to(ax.x_axis, RIGHT, buff=0.12); lab[1].next_to(ax.y_axis, UP, buff=0.12)
        lev = level_curves(ax, [-0.9, -0.6, -0.2, 0.3, 0.7, 1.4], opacity=0.35)
        t, TH, P = flow(1.3, 0.0, 30, n=1500)
        s = ValueTracker(0)
        pend = always_redraw(lambda: pendulum_mob(c, R, sample(t, TH, s.get_value())[0]))
        pt = always_redraw(lambda: Dot(to_scene(ax, sample(t, TH, s.get_value()), sample(t, P, s.get_value()))[0], color=GOLD, radius=0.1).set_z_index(4))
        self.play(FadeIn(top), FadeIn(pend), run_time=0.8)
        d = self.voice("In part one, a motion was a path, chosen by the action. Here is the same pendulum, seen "
                       "through Hamilton's eyes.")
        self.play(s.animate.set_value(3.0), run_time=d + 0.3, rate_func=linear)
        d = self.voice("Record two numbers at every instant: the angle, and the momentum. The state of the pendulum "
                       "becomes a single point in a plane, and the motion is a closed loop.")
        self.play(Create(ax), FadeIn(lab), FadeIn(pt), s.animate.set_value(3.6), run_time=1.2, rate_func=linear)
        tr = TracedPath(pt.get_center, stroke_color=GOLD, stroke_width=3)
        self.add(tr)
        self.play(s.animate.set_value(3.6 + 7.5), run_time=max(d - 1.2, 2), rate_func=linear)
        # tout le plan s'écoule
        rng = np.random.default_rng(1)
        th0 = rng.uniform(-PI, PI, 260); p0 = rng.uniform(-2.4, 2.4, 260)
        T2, TH2, P2 = flow(th0, p0, 12, n=900)
        dots = VGroup(*[Dot(radius=0.035, color=TEAL) for _ in th0])
        u = ValueTracker(0)

        def upd(g):
            a = sample(T2, TH2, u.get_value()); b = sample(T2, P2, u.get_value())
            a = (a + PI) % (2 * PI) - PI
            for d_, q in zip(g, to_scene(ax, a, b)):
                d_.move_to(q)
        dots.add_updater(upd); upd(dots)
        self.play(FadeOut(tr), FadeIn(lev), run_time=0.6)
        d = self.voice("Now do this for every possible state at once. The whole plane starts to flow, like a fluid, "
                       "and Hamilton's equations are the law of that flow.")
        self.play(FadeIn(dots), s.animate.set_value(11.1), run_time=0.6, rate_func=linear)
        self.play(u.animate.set_value(6.0), s.animate.set_value(11.1 + 6.0), run_time=max(d - 0.6, 3), rate_func=linear)
        d = self.voice("This fluid has strange, rigid rules: it never compresses, it never forgets, and its "
                       "geometry, called symplectic, is the deep math we are going to build.")
        self.play(u.animate.set_value(12.0), s.animate.set_value(23.1), run_time=d + 0.3, rate_func=linear)
        dots.clear_updaters()
        self.play(FadeOut(VGroup(dots, lev, ax, lab, pt, pend, top)), run_time=0.8)
        title = Tex(r"Hamiltonian Mechanics", font_size=80, color=FG)
        sub = Tex(r"phase space $\cdot$ Legendre $\cdot$ Liouville $\cdot$ symplectic geometry", font_size=36, color=GOLD)
        eq = MathTex(r"\dot q = \frac{\partial H}{\partial p},\qquad \dot p = -\frac{\partial H}{\partial q}", font_size=44, color=MUTED)
        grp = VGroup(title, sub, eq).arrange(DOWN, buff=0.45)
        d = self.voice("Fifteen minutes to understand the deep math behind Hamiltonian mechanics.")
        self.play(Write(title), FadeIn(sub, shift=0.2 * UP), run_time=2)
        self.play(FadeIn(eq), run_time=0.8)
        self.wait(max(0.5, d - 2.8) + 1)
        self.play(FadeOut(grp), run_time=0.8)
