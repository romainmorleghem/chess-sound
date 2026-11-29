"""YouTube thumbnail 1280×720 : manim -s -r 1280,720 thumb.py Thumbnail"""
from lc import np, VGroup, Line, Dot, Circle, FG, MUTED, GOLD, RED, BLUE, TEAL, PURPLE, BG, UP, DOWN, LEFT, RIGHT, ORIGIN, PI
from manim import Scene, Text, MathTex, BOLD, RoundedRectangle, interpolate_color, Arc


class Thumbnail(Scene):
    def construct(self):
        c, R = 3.55 * LEFT + 0.15 * DOWN, 1.75
        glow = VGroup(*[Circle(radius=R + 0.9 + 0.18 * k, color=GOLD, stroke_width=14, stroke_opacity=0.035).move_to(c) for k in range(6)])
        tang = VGroup()
        for k, a in enumerate(np.linspace(0, 2 * PI, 19)[:-1]):
            p = c + R * np.array([np.cos(a), np.sin(a), 0]); u = np.array([-np.sin(a), np.cos(a), 0])
            col = interpolate_color(GOLD, RED, 0.5 + 0.5 * np.sin(a))
            tang.add(Line(p - 1.55 * u, p + 1.55 * u, color=col, stroke_width=4, stroke_opacity=0.9))
        circ = Circle(radius=R, color=TEAL, stroke_width=9).move_to(c)
        th = 0.55
        bob = c + R * np.array([np.sin(th), -np.cos(th), 0])
        rod = Line(c, bob, color=FG, stroke_width=5)
        b = Dot(bob, radius=0.2, color=GOLD).set_z_index(3)
        piv = Dot(c, radius=0.07, color=FG)
        eq = MathTex(r"\delta S = 0", font_size=64, color=FG).next_to(circ, DOWN, buff=0.95)
        eq.set_stroke(BG, 6, background=True)
        tt = Text("DEEP MATH · PART 1", font="DejaVu Sans", weight=BOLD, font_size=26, color=FG)
        tag = VGroup(RoundedRectangle(corner_radius=0.12, width=tt.width + 0.5, height=tt.height + 0.32, fill_color=RED,
                                      fill_opacity=1, stroke_width=0).move_to(tt), tt)
        t1 = Text("LAGRANGIAN", font="DejaVu Sans", weight=BOLD, font_size=88, color=GOLD)
        t2 = Text("MECHANICS", font="DejaVu Sans", weight=BOLD, font_size=88, color=FG)
        t3 = Text("THE REAL MATH", font="DejaVu Sans", weight=BOLD, font_size=56, color=TEAL)
        t4 = Text("manifolds · tangent bundle · full proofs", font="DejaVu Sans", font_size=26, color=MUTED)
        txt = VGroup(t1, t2, t3, t4).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        txt.scale_to_fit_width(6.3).move_to(3.35 * RIGHT + 0.05 * DOWN)
        for t in (t1, t2, t3):
            t.set_stroke(BG, 6, background=True)
        tag.next_to(txt, UP, buff=0.4, aligned_edge=LEFT)
        mins = VGroup(Circle(radius=0.62, color=FG, stroke_width=4, fill_color=BG, fill_opacity=1),
                      Text("15", font="DejaVu Sans", weight=BOLD, font_size=34, color=FG), Text("min", font="DejaVu Sans", font_size=18, color=MUTED))
        mins[1].move_to(mins[0]).shift(0.1 * UP); mins[2].next_to(mins[1], DOWN, buff=0.02)
        mins.move_to(c + np.array([R + 1.1, R + 0.95, 0]))
        self.add(tang, circ, rod, piv, b, eq, txt, tag, mins)
