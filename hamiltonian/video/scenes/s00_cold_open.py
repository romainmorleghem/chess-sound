"""s00 · Cold open: the pendulum and its phase-space point; the whole plane flows; title (spoken length read from duration.txt)."""
from pathlib import Path
from hc import (Narrated, np, VGroup, Dot, FG, MUTED, GOLD, GREEN, TEAL, UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene,
                level_curves, flow, sample, pendulum_mob, ceiling)
from manim import FadeIn, FadeOut, Create, Write, Tex, always_redraw, TracedPath, MathTex

MINUTES = (Path(__file__).with_name("duration.txt").read_text().strip()
           if Path(__file__).with_name("duration.txt").exists() else "Twenty-five")


class ColdOpen(Narrated):
    def construct(self):
        c, R = 4.4 * LEFT + 1.8 * UP, 2.0
        top = ceiling(1.8, c + 0.02 * UP)
        ax, lab = phase_axes(w=7.0, h=4.6)
        ax.shift(2.0 * RIGHT + 0.3 * DOWN)
        lab[0].next_to(ax.x_axis, RIGHT, buff=0.12); lab[1].next_to(ax.y_axis, UP, buff=0.12)
        lev = level_curves(ax, [-0.9, -0.6, -0.2, 0.3, 0.7, 1.4], opacity=0.35)
        t, TH, P = flow(1.3, 0.0, 200, n=8000)
        s = self.clock()
        pend = always_redraw(lambda: pendulum_mob(c, R, sample(t, TH, s.get_value())[0]))
        pt = always_redraw(lambda: Dot(to_scene(ax, sample(t, TH, s.get_value()), sample(t, P, s.get_value()))[0], color=GOLD, radius=0.1).set_z_index(4))
        self.play(FadeIn(top), FadeIn(pend), run_time=1.0)
        self.say("In part one, a motion was a path, chosen by the action. Here is the same pendulum, seen through "
                 "Hamilton's eyes.")
        self.say("Record two numbers at every instant: the angle, and the momentum. The state of the pendulum becomes "
                 "a single point in a plane.", Create(ax), FadeIn(lab), FadeIn(pt))
        tr = TracedPath(pt.get_center, stroke_color=GOLD, stroke_width=3)
        self.add(tr)
        self.say("As the pendulum swings, the point goes round a closed loop.")
        self.wait(2)
        rng = np.random.default_rng(1)
        th0 = rng.uniform(-PI, PI, 260); p0 = rng.uniform(-2.4, 2.4, 260)
        T2, TH2, P2 = flow(th0, p0, 60, n=3000)
        dots = VGroup(*[Dot(radius=0.035, color=TEAL) for _ in th0])
        u = self.clock(0.8)

        def upd(g):
            a = (sample(T2, TH2, u.get_value()) + PI) % (2 * PI) - PI; b = sample(T2, P2, u.get_value())
            for d_, q in zip(g, to_scene(ax, a, b)):
                d_.move_to(q)
        self.play(FadeOut(tr), FadeIn(lev), run_time=0.8)
        u.set_value(0); upd(dots); dots.add_updater(upd)
        self.say("Now do this for every possible state at once. The whole plane starts to flow, like a fluid, and "
                 "Hamilton's equations are the law of that flow.", FadeIn(dots))
        self.say("This fluid obeys strange, rigid rules. It never compresses. It never forgets where it came from. And "
                 "its geometry, called symplectic, is what we are going to build, step by step.")
        self.wait(1.5)
        dots.clear_updaters()
        self.play(FadeOut(VGroup(dots, lev, ax, lab, pt, pend, top)), run_time=1.0)
        self.wait(0.3)
        title = Tex(r"Hamiltonian Mechanics", font_size=80, color=FG)
        sub = Tex(r"phase space $\cdot$ Legendre $\cdot$ Liouville $\cdot$ symplectic geometry", font_size=36, color=GOLD)
        eq = MathTex(r"\dot q = \frac{\partial H}{\partial p},\qquad \dot p = -\frac{\partial H}{\partial q}", font_size=44, color=MUTED)
        grp = VGroup(title, sub, eq).arrange(DOWN, buff=0.45)
        self.say(f"{MINUTES} minutes to understand the deep math behind Hamiltonian mechanics.", Write(title), FadeIn(sub, shift=0.2 * UP))
        self.play(FadeIn(eq), run_time=1.0)
        self.clear(grp, hold=1.5)
