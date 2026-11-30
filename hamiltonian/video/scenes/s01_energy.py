"""s01 · Energy draws the motion: pendulum energy, level curves in (θ, p), velocity ⟂ grad E → Hamilton's equations."""
from hc import (Narrated, np, VGroup, Dot, Arrow, FG, MUTED, GOLD, RED, GREEN, TEAL, UP, DOWN, LEFT, RIGHT, PI, phase_axes,
                to_scene, level_curves, flow, sample, pendulum_mob, ceiling)
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, linear, SurroundingRectangle,
                   TransformMatchingTex)


class Energy(Narrated):
    def construct(self):
        self.chapter("1 · Energy draws the motion")
        c, R = 4.5 * LEFT + 1.3 * UP, 1.6
        top = ceiling(1.6, c)
        t, TH, P = flow(1.1, 0.0, 40, n=2000)
        s = ValueTracker(0)
        pend = always_redraw(lambda: pendulum_mob(c, R, sample(t, TH, s.get_value())[0]))
        e1 = MathTex(r"E = \tfrac12 m\ell^2\dot\theta^2 - mg\ell\cos\theta", font_size=40).shift(2.2 * RIGHT + 2.3 * UP)
        self.add(top, pend)
        d = self.voice("Start with something you already know: the energy of the pendulum. Kinetic, one half m l "
                       "squared theta dot squared, plus potential, minus m g l cosine theta.")
        self.play(Write(e1), s.animate.set_value(4), run_time=d + 0.3, rate_func=linear)
        e2 = MathTex(r"\frac{dE}{dt} = m\ell\,\dot\theta\,\big(\ell\ddot\theta + g\sin\theta\big) = 0", font_size=38).next_to(e1, DOWN, buff=0.45)
        e3 = MathTex(r"\ddot\theta + \frac g\ell\sin\theta = 0", font_size=42, color=GOLD).next_to(e2, DOWN, buff=0.45)
        d = self.voice("Energy is conserved. Differentiate: you get theta dot times the equation of motion. So, "
                       "whenever the pendulum moves, conservation of energy alone gives the equation of motion.")
        self.play(Write(e2), s.animate.set_value(4 + d * 0.6), run_time=d * 0.6, rate_func=linear)
        self.play(Write(e3), s.animate.set_value(4 + d), run_time=d * 0.4 + 0.3, rate_func=linear)
        e4 = MathTex(r"p = m\ell^2\dot\theta", r"\qquad E = \frac{p^2}{2m\ell^2} - mg\ell\cos\theta", font_size=38, color=TEAL).next_to(e3, DOWN, buff=0.5)
        d = self.voice("Now a small change of variable. Instead of the angular velocity, use the angular momentum, p "
                       "equals m l squared theta dot. The energy becomes a function of theta and p.")
        self.play(Write(e4), s.animate.set_value(4 + 1.5 * d), run_time=d, rate_func=linear)
        self.play(FadeOut(VGroup(e1, e2, e3)), e4.animate.to_edge(UP, buff=0.75).set_x(2.4), run_time=0.8)
        ax, lab = phase_axes(w=7.4, h=4.4)
        ax.shift(2.4 * RIGHT + 0.9 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.12); lab[1].next_to(ax.y_axis, UP, buff=0.12)
        lev = level_curves(ax, [-0.9, -0.6, -0.2, 0.3, 0.7, 1.0, 1.4, 2.0], opacity=0.6)
        d = self.voice("Draw its level curves in the plane of theta and p. Small closed loops: the pendulum swings. "
                       "Open curves at the top and bottom: it goes all the way round. Between them, the separatrix.")
        self.play(Create(ax), FadeIn(lab), Create(lev), s.animate.set_value(4 + 1.5 * 8), run_time=d + 0.3)
        # point, gradient et vitesse
        t0 = 4 + 1.5 * 8
        pt = always_redraw(lambda: Dot(to_scene(ax, sample(t, TH, s.get_value()), sample(t, P, s.get_value()))[0], color=GOLD, radius=0.1).set_z_index(5))
        self.add(pt)

        def arrows():
            th, p = sample(t, TH, s.get_value())[0], sample(t, P, s.get_value())[0]
            o = to_scene(ax, th, p)[0]
            g = np.array([np.sin(th), p]); v = np.array([p, -np.sin(th)])
            sc = 0.55
            return VGroup(Arrow(o, to_scene(ax, th + sc * g[0], p + sc * g[1])[0], buff=0, color=RED, stroke_width=5, max_tip_length_to_length_ratio=0.25),
                          Arrow(o, to_scene(ax, th + sc * v[0], p + sc * v[1])[0], buff=0, color=GREEN, stroke_width=5, max_tip_length_to_length_ratio=0.25))
        arr = always_redraw(arrows)
        d = self.voice("Since energy is conserved, the state never leaves its level curve. Its velocity in this plane "
                       "is tangent to the curve, so it is perpendicular to the gradient of E, in red.")
        self.play(FadeIn(arr), s.animate.set_value(t0 + d), run_time=d + 0.3, rate_func=linear)
        g1 = MathTex(r"\nabla E = \begin{pmatrix}\partial E/\partial\theta\\ \partial E/\partial p\end{pmatrix}", font_size=32, color=RED)
        g2 = MathTex(r"\begin{pmatrix}\dot\theta\\ \dot p\end{pmatrix} = \begin{pmatrix}\ \ \partial E/\partial p\\ -\partial E/\partial\theta\end{pmatrix}", font_size=32, color=GREEN)
        g = VGroup(g1, g2).arrange(DOWN, buff=0.3).to_edge(LEFT, buff=0.5).shift(1.6 * DOWN)
        t1 = t0 + d
        d = self.voice("In a plane, perpendicular to a vector means: that vector, turned by a quarter turn. Turn the "
                       "gradient, and check against Newton: the factor is exactly one.")
        self.play(Write(g), s.animate.set_value(t1 + d), run_time=d + 0.3, rate_func=linear)
        chk = VGroup(MathTex(r"\frac{\partial E}{\partial p} = \frac{p}{m\ell^2} = \dot\theta", font_size=32),
                     MathTex(r"-\frac{\partial E}{\partial\theta} = -mg\ell\sin\theta = \dot p", font_size=32)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(g, UP, buff=0.4).to_edge(LEFT, buff=0.4)
        t2 = t1 + d
        d = self.voice("Theta dot is the derivative of E with respect to p, and p dot is minus the derivative with "
                       "respect to theta. These are Hamilton's equations. The energy function draws the motion.")
        self.play(FadeOut(VGroup(pend, top)), Write(chk), s.animate.set_value(t2 + d), run_time=d + 0.3, rate_func=linear)
        self.play(FadeOut(VGroup(ax, lab, lev, pt, arr, g, chk, e4)), run_time=0.6)
