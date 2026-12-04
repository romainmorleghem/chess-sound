"""Miniature YouTube 1280×720 : cd spinors/video/scenes && manim -s -r 1280,720 thumb.py Thumbnail
Épurée : √( vecteur 3D ) = ???, et « SQUARE ROOT OF A VECTOR » en bas."""
from sc import np, VGroup, MathTex, FG, MUTED, VEC, UP, DOWN, LEFT, RIGHT
from manim import ThreeDScene, Text, BOLD, Arrow3D, DashedLine, Dot3D, Polygon, DEGREES

PHI, THETA = 66 * DEGREES, -40 * DEGREES
RIGHT3 = np.array([-np.sin(THETA), np.cos(THETA), 0.0])
UP3 = np.array([-np.cos(PHI) * np.cos(THETA), -np.cos(PHI) * np.sin(THETA), np.sin(PHI)])


def screen(p):
    return np.array([np.dot(p, RIGHT3), np.dot(p, UP3), 0.0])


class Thumbnail(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=PHI, theta=THETA)
        rad = MathTex(r"\sqrt{\rule{0pt}{1.55em}\hspace{2.3em}}", color=FG).scale(3.55).move_to(2.25 * LEFT + 0.7 * UP)
        inside = rad.get_center() + 0.16 * rad.width * RIGHT + 0.12 * DOWN     # centre de l'intérieur du radical

        # vecteur + plancher (le carré sous lui) : on le met à l'échelle et on centre sa boîte écran sur `inside`
        tip, L = np.array([1.0, 1.35, 1.4]), 1.0
        floor = [np.zeros(3), np.array([1.6, 0, 0]), np.array([1.6, 1.75, 0]), np.array([0, 1.75, 0])]
        pts = np.array([screen(p) for p in floor + [tip]])
        k = 0.8 * rad.height / np.ptp(pts[:, 1])
        mid = (pts.min(0) + pts.max(0)) / 2 * k
        shift3 = (inside - mid)[0] * RIGHT3 + (inside - mid)[1] * UP3
        P = lambda p: k * np.asarray(p, float) + shift3
        foot = np.array([tip[0], tip[1], 0.0])
        plane = Polygon(*[P(p) for p in floor], fill_color=MUTED, fill_opacity=0.16, stroke_color=MUTED,
                        stroke_width=2.5, stroke_opacity=0.5)
        dash = dict(stroke_width=4, color=MUTED, dash_length=0.12)
        guides = VGroup(DashedLine(P(tip), P(foot), **dash), DashedLine(P(np.zeros(3)), P(foot), **dash))
        v = Arrow3D(P(np.zeros(3)), P(tip), color=VEC, thickness=0.1, height=0.6, base_radius=0.23, resolution=24)
        self.add(plane, guides, v, Dot3D(P(np.zeros(3)), radius=0.09, color=FG))

        eq = MathTex(r"=\;???", color=FG).scale(3.6).next_to(rad, RIGHT, buff=0.6).shift(0.25 * DOWN)
        t = Text("SQUARE ROOT OF A VECTOR", font="DejaVu Sans", weight=BOLD, font_size=80, color=VEC)
        t.scale_to_fit_width(12.0).move_to(2.85 * DOWN)
        self.add_fixed_in_frame_mobjects(rad, eq, t)
