"""Miniature YouTube 1280×720 (ép. 1) : cd geometric_phase/video/scenes && manim -s -r 1280,720 thumb.py Thumbnail
Le schéma de f04 : globe vu d'au-dessus du pôle, le parallèle de Paris, et tout autour les sols tangents (disques) avec
le nord (blanc) et le plan d'oscillation (rouge), transporté sans tourner (cap = φ sin λ). Au point de départ : le plan au
départ (pâle) et après un tour (vif). « FOUCAULT'S PENDULUM IS PURE GEOMETRY »."""
from sc import np, VGroup, FG, MUTED, VEC, BG, UP, DOWN, LEFT, RIGHT
from manim import ThreeDScene, Text, BOLD, DEGREES, Sphere, Polygon, ManimColor
import sphgeo as g
from globe import R, PAPER, OCEAN, grid, polyline, flat_arrow, view_dir
from f04_pendulum import seg

PHI, THETA = 30 * DEGREES, -90 * DEGREES
V = view_dir(PHI, THETA)
C = np.array([-2.35, -0.15, 0.0])
LAT = np.radians(48.85)
LON0 = -np.pi / 2
SIZE = 0.48
SWING = ManimColor("#E5484D")                 # le pendule (plan d'oscillation) : rouge, comme « FOUCAULT'S PENDULUM »


def station(phi, swing_color=SWING, opacity=1.0, z=5, start_line=False):
    lon = LON0 + phi
    n = g.sph(LAT, lon)
    p = R * 1.01 * n
    nth, est = g.north(LAT, lon), g.east(LAT, lon)
    out = VGroup(Polygon(*[p + SIZE * (np.cos(a) * nth + np.sin(a) * est) for a in np.linspace(0, 2 * np.pi, 48)],
                         fill_color=PAPER, fill_opacity=0.28 * opacity, stroke_color=PAPER, stroke_width=2,
                         stroke_opacity=0.7 * opacity).set_z_index(z - 1),
                 flat_arrow(p, nth, n, FG, 0.6 * SIZE / 0.62, 0.06, 0.18, z=z, opacity=0.85 * opacity))
    if start_line:
        out.add(seg(p, g.tangent(LAT, lon, 0.0), n, 0.97 * SIZE, FG, 0.1, z + 1, 0.45))
    out.add(seg(p, g.tangent(LAT, lon, g.heading_parallel(LAT, phi)), n, 0.97 * SIZE, swing_color, 0.12, z + 2, opacity))
    return out.shift(C)


class Thumbnail(ThreeDScene):
    def construct(self):
        self.set_camera_orientation(phi=PHI, theta=THETA, zoom=1.25)
        sph = Sphere(radius=R, resolution=(48, 96), fill_opacity=1, stroke_width=0, checkerboard_colors=False,
                     fill_color=OCEAN).shift(C)
        gr = grid(parallels=(0, 30, 60), view=V).shift(C)
        ring = [R * 1.004 * g.sph(LAT, t) for t in np.linspace(0, 2 * np.pi, 241)]
        BRIGHT = ManimColor("#FFC93C")
        par = VGroup(polyline(ring, BRIGHT, 22, 0.18, V, z=1), polyline(ring, BRIGHT, 12, 0.35, V, z=1),
                     polyline(ring, ManimColor("#FFE08A"), 6, 1.0, V, z=2)).shift(C)   # halo + trait vif
        ghosts = VGroup(*[station(p, opacity=0.6, z=3) for p in np.radians(np.arange(45, 360, 45))])
        final = station(2 * np.pi, start_line=True, z=6)
        self.add(sph, gr, par, ghosts, final)
        t1 = Text("FOUCAULT'S", font="DejaVu Sans", weight=BOLD, font_size=96, color=SWING)
        t2 = Text("PENDULUM", font="DejaVu Sans", weight=BOLD, font_size=96, color=SWING)
        t3 = Text("IS PURE", font="DejaVu Sans", weight=BOLD, font_size=96, color=VEC)
        t4 = Text("GEOMETRY", font="DejaVu Sans", weight=BOLD, font_size=96, color=VEC)
        txt = VGroup(t1, t2, t3, t4).arrange(DOWN, buff=0.22).scale_to_fit_width(5.6).move_to(np.array([3.95, 0.0, 0]))
        for m in txt:
            m.set_stroke(BG, 8, background=True)
        self.add_fixed_in_frame_mobjects(txt)
