"""f03 · Le cône. Un cône de papier tangent au globe le long du parallèle de Paris (48,85° N) : même plan tangent le
long du cercle → transporter une flèche sur le globe ou sur le cône, c'est pareil. On le coupe, on le déroule
(isométrie) : secteur plat d'angle 360°·sin λ = 271°. Sur le papier plat, la flèche garde sa direction ; le nord (vers
la pointe) tourne : par rapport au nord, la flèche tourne de 271° ; par rapport à son départ, de 89° (le coin manquant).
Vérifications : validate.py §f03."""
from sc import Narrated3D, np, VGroup, Tex, MathTex, FG, MUTED, VEC, RED, TEAL, PURPLE, UP, DOWN, LEFT, RIGHT
from manim import (FadeIn, FadeOut, ValueTracker, always_redraw, linear, smooth, DEGREES, Polygon, Line, Dot, Arc,
                   VMobject, Create, Rotate)
import sphgeo as g
from globe import R, PAPER, globe, mesh, polyline, flat_arrow, view_dir, hidden

PHI, THETA = 60 * DEGREES, -70 * DEGREES
V = view_dir(PHI, THETA)
RIGHT3 = np.array([-np.sin(THETA), np.cos(THETA), 0.0])
C = -2.7 * RIGHT3 + 0.9 * np.array([0, 0, -1.0])     # globe à gauche, un peu bas (le cône dépasse en haut)
TX = 3.45
LAT = np.radians(48.85)
MID = THETA                                          # génératrice fixe : face à la caméra
L = g.cone_slant(LAT)
TH = g.sector_angle(LAT)
VS = np.linspace(0.04, TH - 0.04, 9)                 # positions des flèches sur le cercle (coordonnée v du secteur)
D2 = np.array([-1.0, 0.0])                           # flèche constante : cap 0 (nord) au point v = 0


def deg(x):
    return np.degrees(x)


class Cone(Narrated3D):
    def txt(self, s, y, color=FG, fs=32, x=TX):
        return self.flat(Tex(s, font_size=fs, color=color).move_to(x * RIGHT + y * UP))

    def cone_mob(self, t, lift=0.0, arrows=True):
        up = np.array([0, 0, 1.0])
        f = lambda u, v: R * g.cone_point(LAT, t, u, v, MID) + lift * up
        m = mesh(f, np.linspace(0.03 * L, 1.22 * L, 10), np.linspace(0, TH, 73), PAPER, 0.9, view=V, z=2, stroke=0.4)

        def normal(v):
            h = 1e-5
            p = g.cone_point(LAT, t, L, v, MID)
            eu = (g.cone_point(LAT, t, L + h, v, MID) - p) / h
            ev = (g.cone_point(LAT, t, L, v + h, MID) - p) / h
            n = np.cross(eu, ev)
            n /= np.linalg.norm(n)
            return n if np.dot(n, g.cone_point(LAT, 0.0, L, v, MID)) > 0 else -n   # côté extérieur (continu en t)

        def seen(v):
            return np.dot(normal(v), V) > -0.02 and not hidden(f(L, v), V)

        out = VGroup(m)
        run = []
        for v in np.linspace(0, TH, 160):
            if seen(v):
                run.append(f(L, v))
            else:
                if len(run) > 1:
                    out.add(VMobject(stroke_color=VEC, stroke_width=4).set_points_as_corners(run).set_z_index(3))
                run = []
        if len(run) > 1:
            out.add(VMobject(stroke_color=VEC, stroke_width=4).set_points_as_corners(run).set_z_index(3))
        if arrows:
            for v in VS:
                if not seen(v):
                    continue
                n = normal(v)
                out.add(flat_arrow(f(L, v) + 0.01 * n, g.cone_vec(LAT, t, L, v, MID, D2), n, VEC, 0.55, 0.06, 0.18, z=5))
        return out.shift(C)

    def construct(self):
        self.chapter("4 · The cone")
        self.add_fixed_in_frame_mobjects(self.chapter_tag)
        self.set_camera_orientation(phi=PHI, theta=THETA)
        gl = globe(V).shift(C)
        par = polyline([R * 1.004 * g.sph(LAT, t) for t in np.linspace(0, 2 * np.pi, 241)], VEC, 4, 1.0, V, z=1).shift(C)
        c0 = self.txt(r"the parallel of Paris, $48.85^\circ$ north", 2.5, VEC)
        self.play(FadeIn(gl), run_time=0.8)
        self.say("Back to the parallel of Paris, at forty-nine degrees north.", FadeIn(par), FadeIn(c0))

        # ---- le cône descend et se pose sur le globe
        lift = ValueTracker(2.2)
        cone = always_redraw(lambda: self.cone_mob(0.0, lift.get_value(), arrows=False))
        c1 = self.txt(r"a paper cone, touching the globe\\ all along the parallel", 1.4)
        d = self.voice("Put a paper cone on the globe, like a lampshade, so that it touches the globe exactly along "
                       "this circle.")
        self.add(cone)
        self.play(lift.animate(rate_func=smooth).set_value(0.0), FadeIn(c1), run_time=max(d + 0.3, 3.5))
        self.remove(cone)
        cone = self.cone_mob(0.0, arrows=False)
        self.add(cone)
        c2 = self.txt(r"along the circle: same tilt,\\ an ant cannot tell them apart", 0.25)
        self.say("Along the circle, the cone and the globe have exactly the same tilt. An ant walking along the circle "
                 "could not tell which one it is walking on.", FadeIn(c2))
        cone_a = self.cone_mob(0.0)
        c3 = self.txt(r"so: carrying the arrow on the globe\\ $=$ carrying it on the cone", -0.9, VEC)
        self.say("So carrying an arrow along the circle without turning it is the same thing on the globe and on the "
                 "cone.", FadeIn(cone_a), FadeIn(c3))
        self.remove(cone)

        # ---- on coupe et on déroule
        t = ValueTracker(0.0)
        unroll = always_redraw(lambda: self.cone_mob(t.get_value()))
        self.add(unroll)
        self.remove(cone_a)
        c4 = self.txt(r"a cone is flat paper: cut it, unroll it", -2.05)
        d = self.voice("And a cone has one great advantage: it is made of flat paper. Cut it along a line, and unroll "
                       "it.")
        self.play(FadeOut(VGroup(c0, c1, c2, c3)), FadeIn(c4), run_time=0.8)
        self.play(t.animate(rate_func=smooth).set_value(1.0), run_time=max(d + 0.5, 5.0))
        self.wait(0.6)

        # ---- le secteur, à plat (schéma 2D au centre)
        O = np.array([0.0, 0.3, 0])
        S = 2.0 / L                                    # échelle : rayon du cercle de Paris = 2.0
        a0 = -np.pi / 2 + (2 * np.pi - TH) / 2         # le coin manquant est en bas
        P2 = lambda u, v: O + S * u * np.array([np.cos(a0 + v), np.sin(a0 + v), 0])
        Z = np.array([0, 0, 1.0])
        vs = np.linspace(0, TH, 120)
        sector = Polygon(O, *[P2(1.18 * L, v) for v in vs], fill_color=PAPER, fill_opacity=0.16, stroke_color=PAPER,
                         stroke_width=2, stroke_opacity=0.7)
        rays = VGroup(*[Line(P2(0.0, v), P2(1.18 * L, v), stroke_color=MUTED, stroke_width=1.5, stroke_opacity=0.6)
                        for v in np.linspace(0, TH, 10)])
        arcp = VMobject(stroke_color=VEC, stroke_width=5).set_points_as_corners([P2(L, v) for v in vs])
        th_lab = MathTex(r"271^\circ = 360^\circ \times \sin 48.85^\circ", font_size=36, color=FG).move_to(O + 2.95 * UP)
        diag = self.flat(VGroup(sector, rays, arcp))
        self.play(FadeOut(VGroup(unroll, gl, par, c4)), FadeIn(diag), run_time=1.2)
        self.remove(unroll)
        self.flat(th_lab)
        self.say("We get a flat sector. Its angle is two hundred and seventy-one degrees: three hundred and sixty "
                 "degrees, times the sine of the latitude.", FadeIn(th_lab))

        # ---- on marche le long de l'arc : la flèche garde sa direction, le nord tourne
        w = ValueTracker(0.0)
        dvec = -np.array([np.cos(a0), np.sin(a0), 0])          # direction constante (= nord au départ)

        def walker():
            v = w.get_value()
            p = P2(L, v)
            nth = -np.array([np.cos(a0 + v), np.sin(a0 + v), 0])
            gold = flat_arrow(p, dvec, Z, VEC, 0.85, 0.07, 0.24, z=6)
            grey = flat_arrow(p, nth, Z, MUTED, 0.85, 0.05, 0.2, z=5)
            return VGroup(grey, gold, Dot(p, radius=0.06, color=FG))

        wk = self.live(walker)
        self.remove(wk)
        numlab = Tex(r"arrow vs north:", font_size=36, color=FG).move_to(np.array([-0.55, -2.8, 0]))
        num = self.live(lambda: MathTex(f"{np.degrees(w.get_value()):.0f}" + r"^\circ", font_size=38, color=VEC)
                            .next_to(numlab, RIGHT, buff=0.2))
        self.remove(num)
        self.flat(numlab)
        num = VGroup(numlab, num)
        nl = self.txt(r"grey: towards the tip $=$ north", -3.4, MUTED, 28, x=0)
        self.say("On flat paper, carrying an arrow without turning it is easy: it simply keeps the same direction. The "
                 "grey arrows point to the tip of the cone: on the globe, they are the meridians. They point north.",
                 FadeIn(wk), FadeIn(num), FadeIn(nl))
        d = self.voice("Now walk along the circle. The arrow keeps its direction. North does not: it turns.")
        self.play(w.animate(rate_func=linear).set_value(TH), run_time=max(d + 1.0, 8.0))
        self.say("All the way around, the arrow has turned by two hundred and seventy-one degrees with respect to "
                 "north.")

        # ---- et par rapport au départ : on recolle les deux bords (rotation autour de la pointe)
        start = flat_arrow(P2(L, 0), dvec, Z, VEC, 0.85, 0.07, 0.24, z=6).set_opacity(0.5)
        wedge = Polygon(O, P2(1.18 * L, TH), *[O + S * 1.18 * L * np.array([np.cos(a), np.sin(a), 0])
                                               for a in np.linspace(a0 + TH, a0 + 2 * np.pi, 30)],
                        fill_color=PURPLE, fill_opacity=0.25, stroke_width=0)
        gap = 2 * np.pi - TH
        gap_lab = MathTex(r"89^\circ", font_size=34, color=PURPLE).move_to(O + 1.75 * DOWN)
        self.flat(start, wedge)
        self.say("And with respect to where it started? Here it is, at the start. The two edges of the cut are the "
                 "same meridian.", FadeIn(start), FadeIn(wedge))
        end = flat_arrow(P2(L, TH), dvec, Z, VEC, 0.85, 0.07, 0.24, z=7)
        dot_end = Dot(P2(L, TH), radius=0.06, color=FG).set_z_index(7)
        self.flat(end, dot_end)
        self.add(end, dot_end)
        self.remove(wk)
        d = self.voice("Glue them back: turn the end of the walk around the tip, onto the start.")
        self.play(Rotate(VGroup(end, dot_end), angle=gap, about_point=O), run_time=max(d + 0.3, 2.5))
        p0 = P2(L, 0)
        a_s = np.arctan2(dvec[1], dvec[0])
        ang = Arc(radius=0.55, start_angle=a_s, angle=gap, arc_center=p0, stroke_color=PURPLE, stroke_width=5)
        lab = MathTex(r"89^\circ", font_size=34, color=PURPLE).move_to(p0 + 0.85 * np.array([np.cos(a_s + gap / 2), np.sin(a_s + gap / 2), 0]))
        self.flat(ang, lab, gap_lab)
        self.say("The arrow comes back turned by eighty-nine degrees: exactly the angle of the missing wedge.",
                 Create(ang), FadeIn(lab), FadeIn(gap_lab))
        self.say("On a flat table, nothing would be missing, and the arrow would come back unchanged. These "
                 "eighty-nine degrees are the curvature of the globe, caught by the loop.")
        self.clear(VGroup(diag, th_lab, num, nl, start, wedge, gap_lab, end, dot_end, ang, lab))
