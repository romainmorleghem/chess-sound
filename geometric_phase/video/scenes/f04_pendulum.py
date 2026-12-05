"""f04 · Le pendule = la flèche transportée. Aucune force ne tord le plan d'oscillation autour de la verticale : en un
tour de la Terre, ce plan est transporté le long du parallèle ; vu du sol, il tourne de 360°·sin λ (271° à Paris).
(Approximation : le pendule oscille des milliers de fois par jour ; le calcul complet avec Coriolis donne la même chose.)
Toutes les latitudes : équateur (cylindre → bande, 0°), Paris (secteur, 271°), pôle (disque, 360° : la Terre tourne
sous le pendule). Vérifications : validate.py §f00, §f01, §f03."""
from sc import Narrated3D, np, VGroup, Tex, MathTex, FG, MUTED, VEC, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN
from manim import (FadeIn, FadeOut, ValueTracker, linear, DEGREES, always_redraw, Polygon, Line, Dot, Axes, VMobject, Create,
                   Rectangle, Circle)
import sphgeo as g
from globe import R, PAPER, GRID, OCEAN, globe, grid, polyline, flat_arrow, view_dir
from manim import Sphere

PHI, THETA = 30 * DEGREES, -90 * DEGREES
V = view_dir(PHI, THETA)
C = np.array([-2.7, 0.35, 0.0])
TX = 3.5
LAT = np.radians(48.85)
LON0 = -np.pi / 2                                   # Paris au départ : face à la caméra


def seg(p, d, n, half, color, width, z, opacity=1.0):
    """Segment épais posé dans le plan de normale n."""
    d = d - np.dot(d, n) * n
    d /= np.linalg.norm(d)
    s = np.cross(n, d)
    return Polygon(p - half * d + width / 2 * s, p + half * d + width / 2 * s, p + half * d - width / 2 * s,
                   p - half * d - width / 2 * s, fill_color=color, fill_opacity=opacity, stroke_width=0).set_z_index(z)


def station(phi, opacity=1.0, z=5):
    """Le pendule de Paris après que la Terre a tourné de φ : sol (disque tangent), nord (gris), plan d'oscillation (or)."""
    lon = LON0 + phi
    n = g.sph(LAT, lon)
    p = R * 1.01 * n
    nth, est = g.north(LAT, lon), g.east(LAT, lon)
    disc = Polygon(*[p + 0.64 * (np.cos(a) * nth + np.sin(a) * est) for a in np.linspace(0, 2 * np.pi, 40)],
                   fill_color=PAPER, fill_opacity=0.25 * opacity, stroke_color=PAPER, stroke_width=1.5,
                   stroke_opacity=0.6 * opacity).set_z_index(z - 1)
    north_tick = flat_arrow(p, nth, n, FG, 0.62, 0.06, 0.18, z=z, opacity=0.8 * opacity)
    swing = seg(p, g.tangent(LAT, lon, g.heading_parallel(LAT, phi)), n, 0.62, VEC, 0.11, z + 1, opacity)
    return VGroup(disc, north_tick, swing).shift(C)


class Pendulum(Narrated3D):
    def txt(self, s, y, color=FG, fs=32, x=TX):
        return self.flat(Tex(s, font_size=fs, color=color).move_to(x * RIGHT + y * UP))

    def construct(self):
        self.chapter("5 · The pendulum, explained")
        self.add_fixed_in_frame_mobjects(self.chapter_tag)
        q1 = self.txt(r"gravity pulls down, the wire pulls up:\\ no force twists the plane of swing\\ around the vertical", 1.0, FG, 34, x=0)
        self.say("Now, the pendulum. Why should it behave like our arrow? It swings in a plane. Gravity pulls the ball "
                 "down, the wire pulls it towards the hook. Neither force can twist the plane of swing around the "
                 "vertical.", FadeIn(q1))
        q2 = self.txt(r"$\Rightarrow$ as the Earth turns, the plane of swing\\ is \emph{carried without turning}", -0.6,
                      VEC, 34, x=0)
        self.say("So, as the Earth turns, the pendulum is carried around its circle of latitude, and its plane is "
                 "carried without turning. It is exactly our arrow.", FadeIn(q2))
        self.play(FadeOut(VGroup(q1, q2)), run_time=0.6)

        # ---- une journée, vue d'au-dessus du pôle Nord
        self.set_camera_orientation(phi=PHI, theta=THETA)
        sph = Sphere(radius=R, resolution=(24, 48), fill_opacity=1, stroke_width=0, checkerboard_colors=False,
                     fill_color=OCEAN).shift(C)
        pars = grid(parallels=(0, 30, 60), meridians=[], view=V).shift(C)
        phi = ValueTracker(0.0)

        def meridians():
            out = VGroup()
            for k in range(6):
                lo = phi.get_value() + k * np.pi / 6
                out.add(polyline([R * 1.002 * np.array([np.cos(t) * np.cos(lo), np.cos(t) * np.sin(lo), np.sin(t)])
                                  for t in np.linspace(0, 2 * np.pi, 121)], GRID, 1.2, 0.55, V))
            return out.shift(C)

        mer = always_redraw(meridians)
        par = polyline([R * 1.004 * g.sph(LAT, t) for t in np.linspace(0, 2 * np.pi, 241)], VEC, 2.5, 0.6, V, z=1).shift(C)
        st = always_redraw(lambda: station(phi.get_value()))
        c0 = self.txt(r"one turn of the Earth,\\ seen from above the North Pole", 2.7)
        self.play(FadeIn(sph), FadeIn(pars), FadeIn(mer), FadeIn(par), FadeIn(c0), run_time=1.0)
        self.add(st)
        leg = VGroup(Tex(r"gold: the plane of swing", font_size=28, color=VEC),
                     Tex(r"white arrow: north, on the ground", font_size=28, color=FG)).arrange(DOWN, buff=0.15)
        leg.move_to(TX * RIGHT + 1.7 * UP)
        self.flat(leg)
        self.say("Watch one turn of the Earth, from above the North Pole. Paris travels around its circle.",
                 FadeIn(st), FadeIn(leg))
        lab_e = Tex(r"Earth has turned:", font_size=30, color=FG).move_to(np.array([TX - 0.5, 0.45, 0]))
        lab_s = Tex(r"swing vs north:", font_size=30, color=VEC).move_to(np.array([TX - 0.5, -0.15, 0]))
        self.flat(lab_e, lab_s)
        ne = self.live(lambda: MathTex(f"{np.degrees(phi.get_value()):.0f}" + r"^\circ", font_size=34, color=FG)
                       .next_to(lab_e, RIGHT, buff=0.2))
        ns = self.live(lambda: MathTex(f"{np.degrees(phi.get_value()) * np.sin(LAT):.0f}" + r"^\circ", font_size=34,
                                       color=VEC).next_to(lab_s, RIGHT, buff=0.2))
        self.remove(ne, ns)
        self.play(FadeIn(lab_e), FadeIn(lab_s), FadeIn(ne), FadeIn(ns), run_time=0.5)
        ghosts = VGroup()
        d = self.voice("The plane of swing is carried without turning. With respect to north, it slowly turns.")
        for k in range(1, 9):
            self.play(phi.animate(rate_func=linear).set_value(k * np.pi / 4), run_time=max(d + 3, 12) / 8)
            if k < 8:
                gh = station(phi.get_value(), opacity=0.35, z=3)
                ghosts.add(gh)
                self.add(gh)
        r1 = self.txt(r"$271^\circ$ in one turn of the Earth\\ (23\,h\,56\,min): a full turn in 31.8\,h", -1.1, VEC)
        self.say("After one turn of the Earth, the swing has turned by two hundred and seventy-one degrees with respect "
                 "to the ground: exactly what the cone told us.", FadeIn(r1))
        r2 = self.txt(r"(the pendulum swings thousands of times a day;\\ the full calculation, with the Coriolis force,\\ gives the same result)", -2.55, MUTED, 26)
        self.say("One remark: this works because the pendulum swings thousands of times while the Earth turns once. "
                 "The complete calculation, with the Coriolis force, gives exactly the same answer.", FadeIn(r2))
        self.play(FadeOut(VGroup(sph, pars, mer, par, st, ghosts, c0, leg, lab_e, lab_s, ne, ns, r1, r2)), run_time=0.9)
        self.remove(mer, st, ne, ns)

        # ---- toutes les latitudes (schémas plats)
        self.set_camera_orientation(phi=0, theta=-90 * DEGREES)
        ax = Axes(x_range=[0, 90, 30], y_range=[0, 360, 90], x_length=5.2, y_length=2.3, tips=False,
                  axis_config=dict(color=MUTED, include_ticks=True, stroke_width=2))
        ax.move_to(np.array([0.0, 1.55, 0]))
        curve = ax.plot(lambda x: 360 * np.sin(np.radians(x)), x_range=[0, 90], color=VEC, stroke_width=4)
        xl = Tex(r"latitude", font_size=26, color=MUTED).next_to(ax.x_axis, RIGHT, buff=0.15)
        yl = MathTex(r"\text{turn per day} = 360^\circ \sin(\text{latitude})", font_size=28, color=VEC).next_to(ax, UP, buff=0.15)
        ticks = VGroup(*[MathTex(f"{x}^\\circ", font_size=22, color=MUTED).next_to(ax.c2p(x, 0), DOWN, buff=0.12)
                         for x in (0, 30, 60, 90)],
                       *[MathTex(f"{y}^\\circ", font_size=22, color=MUTED).next_to(ax.c2p(0, y), LEFT, buff=0.12)
                         for y in (0, 180, 360)])
        pts = VGroup(*[Dot(ax.c2p(x, 360 * np.sin(np.radians(x))), radius=0.07, color=c)
                       for x, c in ((0, TEAL), (48.85, VEC), (90, PURPLE))])
        graph = self.flat(VGroup(ax, curve, xl, yl, ticks, pts))
        self.say("The same picture works at every latitude.", FadeIn(graph))

        Z = np.array([0, 0, 1.0])

        def unrolled(kind, center, size=1.15):
            out = VGroup()
            if kind == "strip":                     # équateur : cylindre déroulé
                w = 2.6 * size
                out.add(Rectangle(width=w, height=0.9 * size, fill_color=PAPER, fill_opacity=0.18, stroke_color=PAPER,
                                  stroke_width=2).move_to(center))
                out.add(Line(center + w / 2 * LEFT, center + w / 2 * RIGHT, stroke_color=TEAL, stroke_width=4))
                for x in np.linspace(-0.4, 0.4, 3) * w:
                    p = center + x * RIGHT
                    out.add(Line(p + 0.45 * size * DOWN, p + 0.45 * size * UP, stroke_color=MUTED, stroke_width=1.5))
                    out.add(flat_arrow(p, UP, Z, MUTED, 0.38, 0.035, 0.12, z=4),
                            flat_arrow(p, UP + 0.6 * RIGHT, Z, VEC, 0.45, 0.05, 0.15, z=5))
                return out
            th = 2 * np.pi if kind == "disc" else g.sector_angle(LAT)
            r = 0.95 * size
            a0 = -np.pi / 2 + (2 * np.pi - th) / 2
            vs = np.linspace(0, th, 90)
            out.add(Polygon(center, *[center + 1.15 * r * np.array([np.cos(a0 + v), np.sin(a0 + v), 0]) for v in vs],
                            fill_color=PAPER, fill_opacity=0.18, stroke_color=PAPER, stroke_width=2))
            out.add(VMobject(stroke_color=VEC if kind != "disc" else PURPLE, stroke_width=4)
                    .set_points_as_corners([center + r * np.array([np.cos(a0 + v), np.sin(a0 + v), 0]) for v in vs]))
            dvec = -np.array([np.cos(a0), np.sin(a0), 0])
            for v in np.linspace(0, th * 0.999, 5)[:-1] if kind == "disc" else np.linspace(0, th, 4):
                p = center + r * np.array([np.cos(a0 + v), np.sin(a0 + v), 0])
                out.add(flat_arrow(p, -np.array([np.cos(a0 + v), np.sin(a0 + v), 0]), Z, MUTED, 0.38, 0.035, 0.12, z=4),
                        flat_arrow(p, dvec, Z, VEC, 0.45, 0.05, 0.15, z=5))
            return out

        y0 = -1.55
        sh = VGroup(unrolled("strip", np.array([-4.3, y0, 0])), unrolled("sector", np.array([0.0, y0 + 0.1, 0])),
                    unrolled("disc", np.array([4.3, y0 + 0.1, 0])))
        labs = VGroup(Tex(r"equator: a cylinder, unrolled:\\ a straight strip $\to 0^\circ$", font_size=26, color=TEAL),
                      Tex(r"Paris: a cone $\to 271^\circ$", font_size=26, color=VEC),
                      Tex(r"pole: a flat disc $\to 360^\circ$", font_size=26, color=PURPLE))
        for l, x in zip(labs, (-4.3, 0.0, 4.3)):
            l.move_to(np.array([x, -3.25, 0]))
        self.flat(sh[0], labs[0])
        self.say("At the equator, the cone becomes a cylinder. Unrolled, it is a straight strip: north always points "
                 "the same way, and nothing turns. The equator is a great circle: our straight paper strip lay flat on "
                 "it.", FadeIn(sh[0]), FadeIn(labs[0]))
        self.flat(sh[1], labs[1])
        self.say("In Paris, the cone we unrolled.", FadeIn(sh[1]), FadeIn(labs[1]))
        self.flat(sh[2], labs[2])
        self.say("At the pole, the cone becomes completely flat: a full disc. North turns once around, the arrow does "
                 "not turn at all. The pendulum stays fixed in space, and the Earth simply turns underneath it.",
                 FadeIn(sh[2]), FadeIn(labs[2]))
        self.say("And in between: three hundred and sixty degrees, times the sine of the latitude.")
        self.clear(VGroup(graph, sh, labs))
