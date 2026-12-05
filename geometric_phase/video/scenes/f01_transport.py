"""f01 · Transporter une flèche sans la tourner. Sur une table : elle revient identique. Sur le globe : pôle → équateur
→ quart d'équateur → pôle (un triangle à trois angles droits, un huitième du globe) : la flèche revient tournée de 90°
= 270° − 180° = l'aire du triangle (π/2 sur un globe de rayon 1). Le long de chaque côté (grand cercle), la flèche garde
le même angle avec le chemin. Vérifications : validate.py §f01."""
from sc import Narrated3D, np, VGroup, Tex, MathTex, FG, MUTED, VEC, PURPLE, UP, DOWN, LEFT, RIGHT
from manim import (FadeIn, FadeOut, ValueTracker, always_redraw, linear, DEGREES, VMobject, Create, Dot,
                   Polygon, Arc, Circle, Line)
import sphgeo as g
from globe import R, globe, mesh, polyline, flat_arrow, tarrow, view_dir

PHI, THETA = 58 * DEGREES, -70 * DEGREES
V = view_dir(PHI, THETA)
RIGHT3 = np.array([-np.sin(THETA), np.cos(THETA), 0.0])
C = -2.7 * RIGHT3 + 0.3 * np.array([0, 0, -1.0])
TX = 3.4
LA, LB = THETA - np.pi / 4, THETA + np.pi / 4        # méridiens du triangle (face à la caméra)
EPS = 1e-3


def walk(s):
    """Point et cap de la flèche après une avancée s ∈ [0, 3] (3 côtés) ; la flèche pointe toujours vers le sud."""
    if s <= 1:
        return np.pi / 2 - EPS - s * (np.pi / 2 - EPS), LA, np.pi
    if s <= 2:
        return 0.0, LA + (s - 1) * (LB - LA), np.pi
    return (s - 2) * (np.pi / 2 - EPS), LB, np.pi


def path_pts(smax, n=240):
    out = []
    for s in np.linspace(0, smax, n):
        la, lo, _ = walk(s)
        out.append(R * 1.004 * g.sph(la, lo))
    return out


class Transport(Narrated3D):
    def txt(self, s, y, color=FG, fs=32, x=TX):
        return self.flat(Tex(s, font_size=fs, color=color).move_to(x * RIGHT + y * UP))

    def construct(self):
        self.chapter("2 · Carrying an arrow")
        self.add_fixed_in_frame_mobjects(self.chapter_tag)

        # ---- sur une table plate (caméra par défaut : vue de dessus)
        loop = [np.array([-2.2, -1.3, 0]), np.array([2.4, -1.6, 0]), np.array([0.6, 2.0, 0])]
        tri = Polygon(*loop, stroke_color=VEC, stroke_width=4, fill_opacity=0)
        d0 = np.array([0.55, 0.85, 0.0])
        u = ValueTracker(0.0)

        def pos(x):
            k = int(min(x, 2.999))
            f = x - k
            return loop[k] * (1 - f) + loop[(k + 1) % 3] * f

        Z = np.array([0, 0, 1.0])
        mover = always_redraw(lambda: flat_arrow(pos(u.get_value()), d0, Z, VEC, 0.9, 0.08, 0.26, z=5))
        ghost = flat_arrow(loop[0], d0, Z, VEC, 0.9, 0.08, 0.26, z=4).set_opacity(0.35)
        t0 = Tex(r"on a flat table: carry an arrow around a loop,\\ without ever turning it", font_size=32,
                 color=FG).move_to(2.9 * UP)
        self.add_fixed_in_frame_mobjects(t0)
        self.remove(t0)
        self.say("Take an arrow on a flat table, and carry it around a loop, without ever turning it.", FadeIn(t0),
                 Create(tri), FadeIn(ghost), FadeIn(mover))
        d = self.voice("Whatever the loop, it comes back exactly as it was.")
        self.play(u.animate(rate_func=linear).set_value(3.0), run_time=max(d + 0.5, 4.0))
        t1 = Tex(r"it comes back unchanged", font_size=32, color=VEC).move_to(2.9 * DOWN)
        self.add_fixed_in_frame_mobjects(t1)
        self.remove(t1)
        self.play(FadeIn(t1), run_time=0.6)
        self.wait(0.8)
        self.play(FadeOut(VGroup(tri, mover, ghost, t0, t1)), run_time=0.8)
        self.remove(mover)

        # ---- sur le globe
        self.set_camera_orientation(phi=PHI, theta=THETA)
        gl = globe(V).shift(C)
        self.play(FadeIn(gl), run_time=1.0)
        q = self.txt(r"on a globe: the arrow stays flat\\ on the surface, and never spins\\ around the vertical", 2.4)
        self.say("Now do the same on a globe. Without turning means: at every step, the arrow stays flat on the "
                 "surface, and never spins around the vertical. Mathematicians call this parallel transport.", FadeIn(q))

        s = ValueTracker(0.0)

        def arrow_now():
            la, lo, psi = walk(s.get_value())
            return tarrow(la, lo, psi, VEC, 0.75, lift=1.01, width=0.08, head=0.24).shift(C)

        trail = always_redraw(lambda: polyline(path_pts(max(s.get_value(), 1e-3)), VEC, 4, 1.0, V, z=2).shift(C))
        arr = always_redraw(arrow_now)
        start_ghost = tarrow(*walk(0.0), VEC, 0.75, lift=1.01, width=0.08, head=0.24, opacity=0.4).shift(C)
        self.add(trail, start_ghost, arr)
        c1 = self.txt(r"start at the North Pole", 0.9)
        self.play(FadeIn(arr), FadeIn(c1), run_time=0.8)
        legs = [("Walk down to the equator. The arrow points straight ahead.",
                 r"1. down to the equator: the arrow points ahead"),
                ("Turn left, and walk along the equator. The arrow does not turn: now it points to the right.",
                 r"2. along the equator: it points to the right"),
                ("Turn left again, and walk back up to the pole. Now the arrow points backwards.",
                 r"3. back up to the pole: it points backwards")]
        cs = VGroup()
        for k, (say, cap) in enumerate(legs):
            c = self.txt(cap, 0.25 - 0.55 * k, FG, 27)
            cs.add(c)
            d = self.voice(say)
            self.play(s.animate(rate_func=linear).set_value(k + 1.0), FadeIn(c), run_time=max(d + 0.4, 3.5))
        self.remove(arr)
        arr = arrow_now()
        self.add(arr)

        # ---- l'angle au pôle (petit en 3D) + encart vu d'au-dessus du pôle
        apex = C + R * 1.012 * np.array([0, 0, 1.0])
        ang = polyline([apex + 0.55 * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(LA, LB, 30)],
                       PURPLE, 5, 1.0, None, z=6)
        self.play(FadeOut(VGroup(q, c1, cs)), run_time=0.5)
        P = np.array([TX, 0.75, 0])
        up2 = -np.array([np.cos(THETA), np.sin(THETA), 0])
        scr = lambda lo: np.array([np.dot([np.cos(lo), np.sin(lo), 0], RIGHT3), np.dot([np.cos(lo), np.sin(lo), 0], up2), 0])
        Z = np.array([0, 0, 1.0])
        disc = Circle(radius=1.35, stroke_color=MUTED, stroke_width=2, fill_color=MUTED, fill_opacity=0.08).move_to(P)
        rays = VGroup(*[Line(P, P + 1.35 * scr(lo), stroke_color=VEC, stroke_width=3, stroke_opacity=0.6) for lo in (LA, LB)])
        a_start = flat_arrow(P, scr(LA), Z, VEC, 1.15, 0.08, 0.26, z=5, opacity=0.45)
        a_end = flat_arrow(P, scr(LB), Z, VEC, 1.15, 0.08, 0.26, z=6)
        aa, ab = np.arctan2(scr(LA)[1], scr(LA)[0]), np.arctan2(scr(LB)[1], scr(LB)[0])
        arc2 = Arc(radius=0.6, start_angle=aa, angle=(ab - aa + np.pi) % (2 * np.pi) - np.pi, arc_center=P,
                   stroke_color=PURPLE, stroke_width=5)
        mid = (aa + ab) / 2 if abs(ab - aa) < np.pi else (aa + ab) / 2 + np.pi
        l90 = MathTex(r"90^\circ", font_size=36, color=PURPLE).move_to(P + 0.95 * np.array([np.cos(mid), np.sin(mid), 0]))
        ttl = Tex(r"seen from above the pole", font_size=28, color=MUTED).move_to(P + 1.75 * UP)
        lg = Tex(r"faint: at the start \quad bright: at the end", font_size=24, color=VEC).move_to(P + 1.65 * DOWN)
        inset = self.flat(VGroup(disc, rays, a_start, a_end, arc2, l90, ttl, lg))
        r1 = self.txt(r"back at the pole: turned by $90^\circ$,\\ though we never turned it", -1.75, PURPLE)
        self.say("Back at the pole, the arrow has turned by a quarter of a turn, ninety degrees, although we never "
                 "turned it.", Create(ang), FadeIn(inset), FadeIn(r1))

        # ---- d'où viennent les 90° : l'aire du triangle
        tri3 = mesh(lambda la, lo: R * 1.002 * g.sph(la, lo), np.linspace(0, np.pi / 2, 16), np.linspace(LA, LB, 16),
                    PURPLE, 0.35, view=V, z=1, stroke=0).shift(C)
        self.play(FadeOut(VGroup(inset, r1)), run_time=0.6)
        e1 = self.txt(r"three right angles: $270^\circ$, not $180^\circ$", 2.3)
        e2 = self.txt(r"the extra $90^\circ$ $=$ the rotation", 1.6, PURPLE)
        e3 = self.txt(r"$=$ the area of the triangle: $\tfrac18$ of the globe", 0.9, PURPLE)
        e4 = self.txt(r"(on a globe of radius 1: $\tfrac{4\pi}{8} = \tfrac{\pi}{2}$, that is $90^\circ$)", 0.3, MUTED, 27)
        self.say("Where do these ninety degrees come from? Look at the triangle we walked: it has three right angles. "
                 "Two hundred and seventy degrees, instead of the hundred and eighty of a flat triangle.",
                 FadeIn(tri3), FadeIn(e1))
        self.say("The extra ninety degrees is exactly the rotation of the arrow. And it is also the area of the "
                 "triangle: one eighth of the globe. On a globe of radius one, that area is pi over two: ninety "
                 "degrees.", FadeIn(e2), FadeIn(e3), FadeIn(e4))
        rule = self.txt(r"carried around a loop, the arrow turns by\\ \emph{the area inside} $\div$ radius$^2$", -0.75,
                        VEC, 34)
        self.say("This is the rule. Carried around a loop on a sphere, an arrow comes back turned by the area inside "
                 "the loop, divided by the square of the radius. That is what curvature means: a flat table has none, "
                 "a sphere has some everywhere.", FadeIn(rule))
        g2 = self.txt(r"along each side (a great circle), the arrow keeps\\ the same angle with the road", -2.0, MUTED, 27)
        self.say("Notice also: along each side, a great circle, the arrow kept the same angle with the road. Remember "
                 "this: great circles will come back in a moment.", FadeIn(g2))
        self.clear(VGroup(gl, trail, start_ghost, arr, ang, tri3, e1, e2, e3, e4, rule, g2))
