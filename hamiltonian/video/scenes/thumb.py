"""YouTube thumbnail 1280×720 : manim -s -r 1280,720 thumb.py Thumbnail"""
from hc import (np, VGroup, VMobject, Circle, Dot, FG, MUTED, GOLD, RED, BLUE, TEAL, PURPLE, GREEN, BG, UP, DOWN, LEFT, RIGHT, PI,
                pend_level, flow, to_scene)
from manim import Scene, Text, MathTex, BOLD, RoundedRectangle, Axes, interpolate_color


class Thumbnail(Scene):
    def construct(self):
        ax = Axes(x_range=[-PI, PI, 1], y_range=[-2.7, 2.7, 1], x_length=6.6, y_length=5.6, tips=False,
                  axis_config=dict(color=MUTED, include_ticks=False, stroke_width=2, stroke_opacity=0.5)).shift(3.35 * LEFT + 0.1 * DOWN)
        lev = VGroup()
        Es = [-0.85, -0.6, -0.3, 0.05, 0.45, 0.8, 1.0, 1.35, 1.9]
        for k, E in enumerate(Es):
            col = interpolate_color(TEAL, BLUE, k / (len(Es) - 1)) if E != 1.0 else RED
            for th, p in pend_level(E, n=300):
                c = VMobject(stroke_color=col, stroke_width=5 if E == 1.0 else 3.5, stroke_opacity=0.9)
                c.set_points_smoothly(to_scene(ax, th, p)); lev.add(c)
        u = np.linspace(0, 2 * PI, 600, endpoint=False)
        t, TH, P = flow(1.25 + 0.42 * np.cos(u), 0.42 * np.sin(u), 9.0, n=200)
        blob = VMobject(stroke_color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.75)
        blob.set_points_as_corners(np.vstack([to_scene(ax, TH[-1], P[-1]), to_scene(ax, TH[-1][:1], P[-1][:1])]))
        blob0 = VMobject(stroke_color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.3)
        blob0.set_points_as_corners(np.vstack([to_scene(ax, TH[0], P[0]), to_scene(ax, TH[0][:1], P[0][:1])]))
        eq = MathTex(r"\omega = dp\wedge dq", font_size=62, color=FG).next_to(ax, DOWN, buff=-0.55)
        eq.set_stroke(BG, 8, background=True)
        tt = Text("DEEP MATH · PART 2", font="DejaVu Sans", weight=BOLD, font_size=26, color=FG)
        tag = VGroup(RoundedRectangle(corner_radius=0.12, width=tt.width + 0.5, height=tt.height + 0.32, fill_color=RED,
                                      fill_opacity=1, stroke_width=0).move_to(tt), tt)
        t1 = Text("HAMILTONIAN", font="DejaVu Sans", weight=BOLD, font_size=88, color=GOLD)
        t2 = Text("MECHANICS", font="DejaVu Sans", weight=BOLD, font_size=88, color=FG)
        t3 = Text("THE REAL MATH", font="DejaVu Sans", weight=BOLD, font_size=56, color=TEAL)
        t4 = Text("phase space · symplectic form · full proofs", font="DejaVu Sans", font_size=26, color=MUTED)
        txt = VGroup(t1, t2, t3, t4).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        txt.scale_to_fit_width(6.3).move_to(3.35 * RIGHT + 0.05 * DOWN)
        for m in (t1, t2, t3):
            m.set_stroke(BG, 6, background=True)
        tag.next_to(txt, UP, buff=0.4, aligned_edge=LEFT)
        mins = VGroup(Circle(radius=0.62, color=FG, stroke_width=4, fill_color=BG, fill_opacity=1),
                      Text("15", font="DejaVu Sans", weight=BOLD, font_size=34, color=FG), Text("min", font="DejaVu Sans", font_size=18, color=MUTED))
        mins[1].move_to(mins[0]).shift(0.1 * UP); mins[2].next_to(mins[1], DOWN, buff=0.02)
        mins.move_to(ax.get_corner(UP + LEFT) + np.array([0.55, -0.45, 0]))
        self.add(ax, lev, blob0, blob, eq, txt, tag, mins)
