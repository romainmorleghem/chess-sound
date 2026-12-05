"""Miniature YouTube 1280×720 (ép. 1) : cd geometric_phase/video/scenes && manim -s -r 1280,720 thumb.py Thumbnail
Transport parallèle le long du parallèle 30° N : le vecteur part vers le nord (blanc), est transporté sans tourner
(cap = φ sin λ, flèches or le long du chemin) et revient au même point pointé vers le sud (or) : retourné, car
l'holonomie vaut 2π(1 − sin 30°) = 180° (validate.py §f01). « FOUCAULT'S PENDULUM IS PURE GEOMETRY »."""
from sc import np, VGroup, FG, MUTED, VEC, BG, UP, DOWN, LEFT, RIGHT
from manim import ThreeDScene, Text, BOLD, DEGREES
import sphgeo as g
from globe import R, globe, polyline, tarrow, view_dir

PHI, THETA = 50 * DEGREES, -70 * DEGREES
V = view_dir(PHI, THETA)
RIGHT3 = np.array([-np.sin(THETA), np.cos(THETA), 0.0])
UP3 = np.array([-np.cos(PHI) * np.cos(THETA), -np.cos(PHI) * np.sin(THETA), np.sin(PHI)])
C = -2.15 * RIGHT3 - 0.2 * UP3
LAT = np.radians(30)
LON0 = THETA                                     # le point de départ, face à la caméra


class Thumbnail(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=PHI, theta=THETA, zoom=1.3)
        par = polyline([R * 1.004 * g.sph(LAT, t) for t in np.linspace(0, 2 * np.pi, 361)], VEC, 6, 1.0, V, z=2).shift(C)
        trail = VGroup()
        for phi in np.radians(np.arange(30, 340, 30)):
            lon = LON0 + phi
            if np.dot(g.sph(LAT, lon), V) < 0.45:       # caché ou trop rasant (près du bord du disque)
                continue
            trail.add(tarrow(LAT, lon, g.heading_parallel(LAT, phi), VEC, 0.62, lift=1.01, width=0.075, head=0.22,
                             opacity=0.75).shift(C))
        start = tarrow(LAT, LON0, 0.0, FG, 1.05, lift=1.015, width=0.11, head=0.32, z=7).shift(C)
        end = tarrow(LAT, LON0, g.heading_parallel(LAT, 2 * np.pi), VEC, 1.05, lift=1.015, width=0.11, head=0.32,
                     z=8).shift(C)
        self.add(globe(V, res=(48, 96)).shift(C), par, trail, start, end)
        t1 = Text("FOUCAULT'S", font="DejaVu Sans", weight=BOLD, font_size=96, color=FG)
        t2 = Text("PENDULUM", font="DejaVu Sans", weight=BOLD, font_size=96, color=FG)
        t3 = Text("IS PURE", font="DejaVu Sans", weight=BOLD, font_size=96, color=VEC)
        t4 = Text("GEOMETRY", font="DejaVu Sans", weight=BOLD, font_size=96, color=VEC)
        txt = VGroup(t1, t2, t3, t4).arrange(DOWN, buff=0.22).scale_to_fit_width(5.6).move_to(np.array([3.95, 0.0, 0]))
        for m in txt:
            m.set_stroke(BG, 8, background=True)
        self.add_fixed_in_frame_mobjects(txt)
