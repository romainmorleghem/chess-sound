"""Miniature YouTube 1280×720 : cd spinors/video/scenes && manim -s -r 1280,720 thumb.py Thumbnail"""
from sc import np, VGroup, MathTex, FG, MUTED, VEC, SPIN, BG, UP, DOWN, LEFT, RIGHT
from manim import Scene, Text, BOLD, Arrow, Circle, DEGREES, VMobject, Polygon


def vec(a, b, color, width=16):
    return Arrow(a, b, buff=0, color=color, stroke_width=width,
                 max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=20)


def polar(c, r, deg):
    return c + r * np.array([np.cos(deg * DEGREES), np.sin(deg * DEGREES), 0.0])


def arc(c, r, a0, a1, color, width=10, tip=0.34):
    """Arc fléché de centre c, du degré a0 au degré a1 (sens direct), pointe triangulaire au bout."""
    pts = [polar(c, r, a) for a in np.linspace(a0, a1 - 6, 80)]
    line = VMobject(stroke_color=color, stroke_width=width).set_points_smoothly(pts)
    e = polar(c, r, a1)
    t = np.array([-np.sin(a1 * DEGREES), np.cos(a1 * DEGREES), 0.0])
    n = np.array([np.cos(a1 * DEGREES), np.sin(a1 * DEGREES), 0.0])
    b = e - tip * t
    return VGroup(line, Polygon(e + 0.25 * tip * t, b + 0.55 * tip * n, b - 0.55 * tip * n, fill_color=color,
                                fill_opacity=1, stroke_width=0))


class Thumbnail(Scene):
    def construct(self):
        # √( vecteur ) = ± spineur
        rad = MathTex(r"\sqrt{\phantom{MM}}", color=FG).scale(2.5).move_to(4.75 * LEFT + 1.95 * UP)
        x0, x1 = rad.get_left()[0] + 0.42 * rad.width, rad.get_right()[0] - 0.15
        y0, y1 = rad.get_bottom()[1] + 0.2, rad.get_top()[1] - 0.35
        v = vec(np.array([x0 + 0.1, y0, 0]), np.array([x1, y1, 0]), VEC)
        eq = MathTex(r"=\,\pm", color=FG).scale(2.2).next_to(rad, RIGHT, buff=0.3).shift(0.2 * DOWN)
        o = eq.get_right() + 0.35 * RIGHT + 0.75 * DOWN
        s = vec(o, polar(o, 1.6, 28), SPIN)

        # cadran : le vecteur fait un tour complet, le spineur seulement un demi-tour → −ψ
        c = 4.7 * RIGHT + 1.8 * UP
        ring = Circle(radius=1.45, color=MUTED, stroke_width=3).move_to(c)
        full = arc(c, 1.18, 8, 344, VEC)
        half = arc(c, 0.72, 8, 172, SPIN)
        l1 = MathTex(r"360^\circ", color=VEC).scale(1.15).move_to(polar(c, 1.9, 40))
        l2 = MathTex(r"-\psi", color=SPIN).scale(1.35).move_to(c + 0.42 * DOWN)
        dial = VGroup(ring, full, half, l1, l2)

        t1 = Text("SQUARE ROOT", font="DejaVu Sans", weight=BOLD, font_size=88, color=FG)
        t2 = Text("OF A VECTOR?", font="DejaVu Sans", weight=BOLD, font_size=88, color=VEC)
        txt = VGroup(t1, t2).arrange(DOWN, buff=0.3).scale_to_fit_width(11.6).move_to(1.55 * DOWN)
        t3 = Text("turn it once… it comes back negative", font="DejaVu Sans", font_size=34, color=SPIN)
        t3.scale_to_fit_width(8.6).next_to(txt, DOWN, buff=0.35)
        self.add(rad, v, eq, s, dial, txt, t3)
