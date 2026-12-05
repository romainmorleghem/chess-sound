"""f02 · Un ruban de papier. Une bande droite épouse l'équateur (cylindre tangent) ; posée à plat vers l'est à 50° N,
elle quitte le parallèle et suit un grand cercle (géodésique) ; forcée le long du parallèle, elle plisse (le bord nord
est plus court). Une bande qui tient à plat sur ce parallèle doit être courbe → le cône (f03).
Vérifications : validate.py §f02."""
from sc import Narrated3D, np, VGroup, Tex, MathTex, FG, MUTED, VEC, RED, TEAL, UP, DOWN, LEFT, RIGHT
from manim import FadeIn, FadeOut, ValueTracker, always_redraw, linear, DEGREES, Polygon
import sphgeo as g
from globe import R, PAPER, GRID, globe, mesh, polyline, view_dir

PHI, THETA = 60 * DEGREES, -70 * DEGREES
V = view_dir(PHI, THETA)
RIGHT3 = np.array([-np.sin(THETA), np.cos(THETA), 0.0])
C = -2.7 * RIGHT3                                    # centre du globe : à gauche de l'écran
TX = 3.4                                             # colonne des textes
W = 0.11                                             # demi-largeur du ruban (radians)
LAT = np.radians(50)
LON0 = np.radians(-150)
SPAN = np.radians(160)


def rot_z(p, a):
    return np.array([p[0] * np.cos(a) - p[1] * np.sin(a), p[0] * np.sin(a) + p[1] * np.cos(a), p[2]])


class Tape(Narrated3D):
    def txt(self, s, y, color=FG, fs=32):
        return self.flat(Tex(s, font_size=fs, color=color).move_to(TX * RIGHT + y * UP))

    def surf(self, fn, umax, nu=181, nv=5):
        m = mesh(lambda u, v: R * fn(u, v), np.linspace(0, umax, max(2, int(nu * umax / SPAN) + 2)),
                 np.linspace(-W, W, nv), PAPER, view=V)
        return m.shift(C)

    def construct(self):
        self.chapter("3 · A strip of paper")
        self.add_fixed_in_frame_mobjects(self.chapter_tag)
        self.set_camera_orientation(phi=PHI, theta=THETA)
        gl = globe(V).shift(C)
        self.play(FadeIn(gl), run_time=1.0)
        q0 = self.txt(r"a straight strip of paper,\\ laid on the globe without folding", 2.3)
        self.say("Here is a way to feel what carrying without turning means. Take a straight strip of paper, and lay "
                 "it on the globe, without folding it.", FadeIn(q0))

        # ---- l'équateur : la bande s'enroule sans un pli
        u = ValueTracker(1e-3)
        eq = always_redraw(lambda: self.surf(lambda a, w: g.tape_cylinder(LON0 + a, w), u.get_value()))
        self.add(eq)
        c1 = self.txt(r"equator: it lies perfectly flat", 0.9, TEAL)
        d = self.voice("Along the equator, it works perfectly. The strip wraps around the globe, flat, without a single "
                       "wrinkle.")
        self.play(u.animate(rate_func=linear).set_value(SPAN), FadeIn(c1), run_time=max(d + 0.3, 4.0))
        self.wait(0.5)
        self.play(FadeOut(eq), FadeOut(c1), run_time=0.6)
        self.remove(eq)

        # ---- 50° N, posée à plat vers l'est : elle suit un grand cercle
        par = polyline([R * 1.004 * g.sph(LAT, t) for t in np.linspace(0, 2 * np.pi, 241)], VEC, 4, 1.0, V, z=1).shift(C)
        c2 = self.txt(r"the parallel at $50^\circ$ north", 0.9, VEC)
        self.say("Now try a parallel further north, at fifty degrees. Start heading east, exactly along it.",
                 FadeIn(par), FadeIn(c2))
        p0, d0 = g.sph(LAT, LON0), g.east(LAT, LON0)

        def gc(a, w):
            q = g.great_circle(p0, d0, a)
            side = np.cross(q, np.cos(a) * d0 - np.sin(a) * p0)
            return q + w * side

        u.set_value(1e-3)
        gcm = always_redraw(lambda: self.surf(gc, u.get_value(), 121, 3))
        self.add(gcm)
        c3 = self.txt(r"laid flat, it leaves the parallel:\\ it goes straight, along a \emph{great circle}", 0.0, FG)
        d = self.voice("Lay the paper down, flat. It refuses to follow the parallel: it drifts south, towards the "
                       "equator.")
        self.play(u.animate(rate_func=linear).set_value(SPAN), run_time=max(d + 0.3, 4.5))
        self.say("Straight paper on a sphere follows a great circle: the straightest possible line, called a geodesic. "
                 "The equator is a great circle. The other parallels are not: they bend towards the pole.", FadeIn(c3))
        self.play(FadeOut(gcm), FadeOut(c3), run_time=0.6)
        self.remove(gcm)

        # ---- forcée le long du parallèle : des plis
        u.set_value(1e-3)

        def wr(a, w):
            return rot_z(g.tape_wrinkled(LAT, a, w, W, SPAN, n_wr=7), LON0)

        wrm = always_redraw(lambda: self.surf(wr, u.get_value(), 201, 7))
        self.add(wrm)
        c4 = self.txt(r"forced along the parallel: wrinkles", 0.0, RED)
        d = self.voice("Now force it along the parallel. It crumples.")
        self.play(u.animate(rate_func=linear).set_value(SPAN), FadeIn(c4), run_time=max(d + 0.3, 4.5))
        edges = VGroup(
            polyline([R * 1.012 * g.sph(LAT + W, t) for t in np.linspace(LON0, LON0 + SPAN, 120)], RED, 5, 1.0, V, z=5),
            polyline([R * 1.012 * g.sph(LAT - W, t) for t in np.linspace(LON0, LON0 + SPAN, 120)], TEAL, 5, 1.0, V, z=5)).shift(C)
        c5 = VGroup(self.txt(r"north edge: a smaller circle", -0.9, RED, 30),
                    self.txt(r"south edge: a bigger circle", -1.45, TEAL, 30))
        self.say("Why? The north edge of the strip lies on a smaller circle than the south edge. But the paper has two "
                 "edges of the same length. The extra paper on the north side has nowhere to go: it bulges.",
                 FadeIn(edges), FadeIn(c5))
        self.play(FadeOut(VGroup(wrm, edges, c2, c4, c5, q0)), run_time=0.7)
        self.remove(wrm)

        # ---- une bande qui tient à plat ici doit être courbe
        L = g.cone_slant(LAT)                               # rayon de courbure de la bande (sur la sphère unité)
        sc_, arc_ang = 2.4, 1.0
        a_s = np.linspace(np.pi / 2 - arc_ang / 2, np.pi / 2 + arc_ang / 2, 60)
        pts = [sc_ * (L + W) * np.array([np.cos(a), np.sin(a), 0]) for a in a_s] + \
              [sc_ * (L - W) * np.array([np.cos(a), np.sin(a), 0]) for a in a_s[::-1]]
        band = Polygon(*pts, fill_color=PAPER, fill_opacity=1, stroke_width=0).move_to(TX * RIGHT + 0.2 * DOWN)
        c6 = self.txt(r"a strip that lies flat on this parallel\\ must be \emph{curved}", 1.6, FG)
        c7 = self.txt(r"where does this curve come from?", -1.4, VEC)
        self.flat(band)
        self.say("So a strip that lies flat along this parallel cannot be straight: it has to be curved, like this. "
                 "And there is a beautiful way to find exactly which curve.", FadeIn(c6), FadeIn(band))
        self.say("Where does it come from?", FadeIn(c7))
        self.clear(VGroup(gl, par, c6, c7, band))
