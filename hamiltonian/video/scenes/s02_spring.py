"""s02 · The spring: ellipses in phase space, rescaling to circles, polar coordinates (P, Q): E = ωP, Ṗ = 0, Q̇ = ω."""
from hc import (Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN,
                LEFT, RIGHT, PI, phase_axes, to_scene)
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, linear, Square, Rectangle,
                   ReplacementTransform, DashedLine, Arc, UR)

M, W = 1.0, 2.0          # masse, pulsation (k = mω² = 4)
SQ = np.sqrt(M * W)


def spring(x0, x1, y, coils=9, h=0.18):
    xs = np.linspace(x0, x1, 2 * coils + 3)
    ys = [y] + [y + (h if k % 2 else -h) for k in range(1, len(xs) - 1)] + [y]
    m = VMobject(stroke_color=MUTED, stroke_width=3)
    m.set_points_as_corners([np.array([x, yy, 0]) for x, yy in zip(xs, ys)])
    return m


class Spring(Narrated):
    def construct(self):
        self.chapter("2 · The spring, and the right coordinates")
        r = 1.35                                   # rayon dans les coordonnées réduites
        tt = ValueTracker(0)
        qt = lambda: r * np.sin(W * tt.get_value())          # q̃
        pt = lambda: r * np.cos(W * tt.get_value())          # p̃
        y0, x0, sc = 2.45, -6.2, 1.0
        wall = VGroup(Line([x0, y0 - 0.5, 0], [x0, y0 + 0.5, 0], color=MUTED, stroke_width=4))
        def sys_():
            x = -3.4 + sc * qt() / SQ
            return VGroup(spring(x0, x - 0.3, y0), Rectangle(width=0.6, height=0.6, color=GOLD, fill_opacity=1).move_to([x, y0, 0]))
        mass = always_redraw(sys_)
        eq = VGroup(MathTex(r"E = \frac{p^2}{2m} + \frac12 k q^2", font_size=38),
                    MathTex(r"\dot p = -\frac{\partial E}{\partial q} = -kq,\qquad \dot q = \frac{\partial E}{\partial p} = \frac pm", font_size=34),
                    MathTex(r"\ddot q + \omega^2 q = 0,\qquad \omega^2 = \frac km", font_size=34, color=GOLD)
                    ).arrange(DOWN, buff=0.35).shift(3.3 * RIGHT + 1.3 * UP)
        self.play(FadeIn(wall), FadeIn(mass), run_time=0.6)
        d = self.voice("Second example, new in this episode: a mass on a spring. Its energy is p squared over two m, "
                       "plus one half k q squared.")
        self.play(Write(eq[0]), tt.animate.set_value(d), run_time=d + 0.3, rate_func=linear)
        t1 = d + 0.3
        d = self.voice("Apply the same recipe: p dot is minus the derivative with respect to q, q dot the derivative "
                       "with respect to p. Out comes the harmonic oscillator, with omega squared equal to k over m.")
        self.play(Write(eq[1]), Write(eq[2]), tt.animate.set_value(t1 + d), run_time=d + 0.3, rate_func=linear)
        t1 += d + 0.3
        ax, lab = phase_axes(xr=(-2.2, 2.2), yr=(-2.2, 2.2), w=4.4, h=4.4, xl="q", yl="p")
        ax.shift(3.9 * LEFT + 1.25 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        u = np.linspace(0, 2 * PI, 200)
        def ell(k, rr, color=GREEN, op=0.6):
            c = VMobject(stroke_color=color, stroke_width=2.5, stroke_opacity=op)
            a = (1 - k) / SQ + k * 1.0; b = (1 - k) * SQ + k * 1.0      # k : 0 → ellipse (q, p), 1 → cercle (q̃, p̃)
            c.set_points_smoothly(to_scene(ax, a * rr * np.sin(u), b * rr * np.cos(u)))
            return c
        kk = ValueTracker(0)
        curves = always_redraw(lambda: VGroup(*[ell(kk.get_value(), rr) for rr in (0.45, 0.9, 1.35)]))
        def dot_():
            k = kk.get_value(); a = (1 - k) / SQ + k; b = (1 - k) * SQ + k
            return Dot(to_scene(ax, a * qt(), b * pt())[0], color=GOLD, radius=0.09).set_z_index(5)
        dt_ = always_redraw(dot_)
        d = self.voice("In the phase plane, the level curves of the energy are ellipses, and the state goes round "
                       "them, clockwise.")
        self.play(Create(ax), FadeIn(lab), FadeIn(curves), FadeIn(dt_), eq.animate.scale(0.8).to_corner(UR, buff=0.4).shift(0.5 * DOWN),
                  tt.animate.set_value(t1 + d), run_time=d + 0.3, rate_func=linear)
        t1 += d + 0.3
        rs = VGroup(MathTex(r"\tilde p = \frac{p}{\sqrt{m\omega}},\qquad \tilde q = \sqrt{m\omega}\,q", font_size=34, color=TEAL),
                    MathTex(r"E = \frac{\omega}{2}\left(\tilde p^2 + \tilde q^2\right)", font_size=38, color=TEAL),
                    Tex(r"$[\tilde p^2] = [\tilde q^2] = \mathrm{kg\,m^2\,s^{-1}}$ \;(an action)", font_size=28, color=MUTED)
                    ).arrange(DOWN, buff=0.3).shift(2.6 * RIGHT + 0.6 * DOWN)
        lab2 = VGroup(MathTex(r"\tilde q", font_size=32, color=MUTED).move_to(lab[0]), MathTex(r"\tilde p", font_size=32, color=MUTED).move_to(lab[1]))
        d = self.voice("Ellipses are circles in disguise. Rescale: divide p and multiply q by the square root of m omega. "
                       "Now both coordinates have the same units, those of an action, and the energy is omega over two "
                       "times p squared plus q squared: circles.")
        self.play(Write(rs), kk.animate.set_value(1), ReplacementTransform(lab, lab2), tt.animate.set_value(t1 + d), run_time=d + 0.3, rate_func=linear)
        t1 += d + 0.3
        # coordonnées polaires
        def polar():
            q, p = qt(), pt()
            o = ax.c2p(0, 0); x = to_scene(ax, q, p)[0]
            ang = np.arctan2(q, p) % (2 * PI)
            arc = Arc(radius=0.55, start_angle=PI / 2, angle=-ang, arc_center=o, color=PURPLE, stroke_width=4)
            return VGroup(Line(o, x, color=TEAL, stroke_width=3), arc)
        pol = always_redraw(polar)
        pq = VGroup(MathTex(r"P = \tfrac12\left(\tilde p^2 + \tilde q^2\right),\qquad Q = \arctan\frac{\tilde q}{\tilde p}", font_size=34),
                    MathTex(r"E = \omega P", font_size=40, color=GOLD)).arrange(DOWN, buff=0.3).move_to(rs)
        d = self.voice("Last step: polar coordinates. Call P half the squared radius, and Q the angle. Then the energy is "
                       "simply omega times P.")
        self.play(FadeOut(rs), FadeIn(pol), Write(pq), tt.animate.set_value(t1 + d), run_time=d + 0.3, rate_func=linear)
        t1 += d + 0.3
        hq = VGroup(MathTex(r"\dot P = -\frac{\partial E}{\partial Q} = 0,\qquad \dot Q = \frac{\partial E}{\partial P} = \omega", font_size=36, color=GOLD),
                    MathTex(r"\text{check: }\ \dot Q = \frac{d}{dt}\arctan\frac{\tilde q}{\tilde p} = \frac{\dot{\tilde q}\,\tilde p - \tilde q\,\dot{\tilde p}}{\tilde p^2 + \tilde q^2} = \frac{\omega\tilde p^2 + \omega\tilde q^2}{\tilde p^2 + \tilde q^2} = \omega", font_size=26)
                    ).arrange(DOWN, buff=0.35).next_to(pq, DOWN, buff=0.45).set_x(2.6)
        d = self.voice("And here is the surprise: Hamilton's equations still hold in the new coordinates. P dot is minus "
                       "the derivative with respect to Q, zero. Q dot is the derivative with respect to P: omega. A direct "
                       "computation confirms it.")
        self.play(Write(hq), tt.animate.set_value(t1 + d), run_time=d + 0.3, rate_func=linear)
        t1 += d + 0.3
        ax2, l2 = phase_axes(xr=(0, 2 * PI), yr=(0, 1.6), w=4.6, h=1.6, xl="Q", yl="P")
        ax2.to_edge(DOWN, buff=0.35).set_x(-3.6); l2[0].next_to(ax2.x_axis, RIGHT, buff=0.1); l2[1].next_to(ax2.y_axis, UP, buff=0.1)
        Pv = 0.5 * r * r
        line = Line(ax2.c2p(0, Pv), ax2.c2p(2 * PI, Pv), color=GREEN, stroke_width=3)
        d2 = always_redraw(lambda: Dot(ax2.c2p((W * tt.get_value()) % (2 * PI), Pv), color=GOLD, radius=0.08))
        self.play(FadeOut(VGroup(ax, lab2, curves, dt_, pol)), run_time=0.5)
        d = self.voice("In these coordinates the motion is trivial: P stays fixed, Q grows at a constant rate. Changes "
                       "of variables that preserve the form of Hamilton's equations are called canonical. Finding the "
                       "one that makes the motion trivial will be our final goal.")
        self.play(Create(ax2), FadeIn(l2), Create(line), FadeIn(d2), tt.animate.set_value(t1 + d), run_time=d + 0.3, rate_func=linear)
        self.play(FadeOut(VGroup(ax2, l2, line, d2, hq, pq, eq, mass, wall)), run_time=0.6)
