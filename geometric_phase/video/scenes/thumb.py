"""Miniature YouTube 1280×720 (ép. 1) : cd geometric_phase/video/scenes && manim -s -r 1280,720 thumb.py Thumbnail
Transport parallèle : le triangle pôle → équateur → pôle sur le globe, les flèches transportées le long du chemin, et au
pôle la flèche de départ (blanche) et celle d'arrivée (or), qui ne pointent plus au même endroit. « I NEVER TURNED IT »."""
from sc import np, VGroup, FG, MUTED, VEC, PURPLE, BG, UP, DOWN, LEFT, RIGHT
from manim import ThreeDScene, Text, BOLD, DEGREES
import sphgeo as g
from globe import R, globe, mesh, polyline, tarrow, view_dir
from f01_transport import walk, LA, LB, path_pts

PHI, THETA = 50 * DEGREES, -70 * DEGREES
V = view_dir(PHI, THETA)
RIGHT3 = np.array([-np.sin(THETA), np.cos(THETA), 0.0])
UP3 = np.array([-np.cos(PHI) * np.cos(THETA), -np.cos(PHI) * np.sin(THETA), np.sin(PHI)])
C = -2.15 * RIGHT3 - 0.2 * UP3


class Thumbnail(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=PHI, theta=THETA, zoom=1.3)
        tri = mesh(lambda la, lo: R * 1.002 * g.sph(la, lo), np.linspace(0, np.pi / 2, 18), np.linspace(LA, LB, 18),
                   PURPLE, 0.45, view=V, z=1, stroke=0).shift(C)
        path = polyline(path_pts(3.0, 300), VEC, 7, 1.0, V, z=2).shift(C)
        trail = VGroup(*[tarrow(*walk(s), VEC, 0.62, lift=1.01, width=0.075, head=0.22, opacity=0.75).shift(C)
                         for s in (0.45, 0.85, 1.25, 1.75, 2.2, 2.6)])
        la, lo, psi = walk(0.0)
        start = tarrow(la, lo, psi, FG, 1.05, lift=1.015, width=0.11, head=0.32, z=7).shift(C)
        la, lo, psi = walk(3.0)
        end = tarrow(la, lo, psi, VEC, 1.05, lift=1.015, width=0.11, head=0.32, z=8).shift(C)
        self.add(globe(V, res=(48, 96)).shift(C), tri, path, trail, start, end)
        t1 = Text("I NEVER", font="DejaVu Sans", weight=BOLD, font_size=96, color=FG)
        t2 = Text("TURNED IT", font="DejaVu Sans", weight=BOLD, font_size=96, color=VEC)
        t3 = Text("so why did it turn?", font="DejaVu Sans", font_size=40, color=MUTED)
        txt = VGroup(t1, t2, t3).arrange(DOWN, buff=0.3).scale_to_fit_width(5.6).move_to(np.array([3.75, 0.0, 0]))
        for m in (t1, t2):
            m.set_stroke(BG, 8, background=True)
        self.add_fixed_in_frame_mobjects(txt)
