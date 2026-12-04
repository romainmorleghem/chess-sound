"""s04b · Pourquoi seulement la racine carrée (2/2), en 3D : la boule des rotations (axe × angle, rayon π), points opposés
du bord identifiés ; un cube coloré montre la rotation correspondant au point courant. Boucle « 1 tour » (diamètre avec un
saut) : la paire de sauts erre sur la sphère, toujours opposée, jamais réunie. Boucle « 2 tours » : la paire verte glisse
le long d'un méridien jusqu'à la paire dorée, les sauts s'annulent, la boucle se rétracte. validate.py §s04."""
from scipy.spatial.transform import Rotation as _Rot
from sc import (Narrated3D, np, VGroup, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, TEAL, BLUE, UP, DOWN,
                LEFT, RIGHT, ORIGIN, VMobject, ManimColor)
from manim import (FadeIn, FadeOut, Create, ValueTracker, always_redraw, linear, smooth, Sphere, Dot3D, Cube,
                   DEGREES, Flash)

PI = np.pi
C = np.array([-2.6, 0.0, 0.0])          # centre de la boule (coordonnées de la scène)
RB = 2.35                                 # rayon à l'écran
K = RB / PI
Q = np.array([3.7, 0.0, 1.0])            # position du cube
ZH = np.array([0.0, 0.0, 1.0])


def to(p):
    return C + K * np.asarray(p, float)


def surf(theta, az):
    """Point de la sphère de rayon π (angle polaire theta, azimut az), en coordonnées de la boule."""
    return PI * np.array([np.sin(theta) * np.cos(az), np.sin(theta) * np.sin(az), np.cos(theta)])


def bez(a, b, bend, n=50):
    """Arc quadratique de a à b (coordonnées de la boule), renflé de bend × |b − a|."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ctrl = (a + b) / 2 + np.asarray(bend, float) * np.linalg.norm(b - a)
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * a + 2 * t * (1 - t) * ctrl + t ** 2 * b


def curve(pts, color, width=6, opacity=1.0):
    pts = np.array([to(p) for p in pts])
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    if np.ptp(pts, axis=0).max() < 1e-3:
        m.set_points_as_corners([pts[0], pts[0] + 1e-4 * RIGHT]).set_stroke(opacity=0)
    else:
        m.set_points_smoothly(pts)
    return m


def dot(p, color, r=0.09):
    return Dot3D(to(p), radius=r, color=color, resolution=(8, 8))


def cube(rotvec):
    c = Cube(side_length=1.35, fill_opacity=0.95, stroke_width=1, stroke_color=ManimColor("#0E1116"))
    cols = [GOLD, RED, TEAL, ManimColor("#8E2F1A"), ManimColor("#1F6E63"), ManimColor("#8A6418")]   # +z +x +y −x −y −z
    for f, col in zip(c, cols):
        f.set_fill(col, 0.95)
    c.apply_matrix(_Rot.from_rotvec(np.asarray(rotvec, float)).as_matrix())
    return c.shift(Q)


def wrap_z(a):
    """Rotation d'angle a autour de z → point de la boule (angle ramené dans (−π, π])."""
    w = (a + PI) % (2 * PI) - PI
    if abs(w + PI) < 1e-9:
        w = PI
    return w * ZH


class Ball(Narrated3D):
    def construct(self):
        self.set_camera_orientation(phi=72 * DEGREES, theta=-108 * DEGREES)
        self.chapter("4 · Why only two?", animate=False)
        self.add_fixed_in_frame_mobjects(self.chapter_tag)

        # ---- la boule, le cube
        ball = Sphere(center=C, radius=RB, resolution=(18, 36), fill_opacity=0.07, stroke_width=0,
                      checkerboard_colors=False, fill_color=MUTED)
        rings = VGroup(curve([surf(PI / 2, a) for a in np.linspace(0, 2 * PI, 90)], MUTED, 1.5, 0.55),
                       *[curve([surf(t, az) for t in np.linspace(0, 2 * PI, 90)], MUTED, 1.0, 0.3)
                         for az in (0, PI / 3, 2 * PI / 3)])
        ctr = dot(np.zeros(3), FG, 0.07)
        cap = self.flat(Tex(r"rotations of space: a ball of radius $\pi$", font_size=34).move_to(2.6 * LEFT + 3.25 * UP))
        cur = ValueTracker(0.0)                 # paramètre générique ; la rotation affichée est lue dans self.rv
        self.rv = np.zeros(3)
        box = always_redraw(lambda: cube(self.rv))
        boxcap = self.flat(Tex(r"the rotation itself", font_size=28, color=MUTED).move_to(3.7 * RIGHT + 0.85 * DOWN))
        self.say("In space, a rotation has an axis and an angle. Here is a way to draw all of them at once.",
                 FadeIn(ball), Create(rings), FadeIn(ctr), FadeIn(cap), run_time=2.0)
        self.move_camera(theta=-82 * DEGREES, run_time=2.5)
        self.say("On the right, a coloured cube, so that we can see each rotation in action.", FadeIn(box), FadeIn(boxcap))

        # exemple : axe + angle
        n = np.array([np.cos(0.6) * np.sin(0.9), np.sin(0.6) * np.sin(0.9), np.cos(0.9)])
        amt = ValueTracker(0.0)
        arr = always_redraw(lambda: VGroup(curve([np.zeros(3), amt.get_value() * n], TEAL, 6),
                                           dot(amt.get_value() * n, TEAL, 0.1)))
        self.add(arr)

        def follow(p):
            self.rv = np.asarray(p, float)

        amt.add_updater(lambda m: follow(m.get_value() * n))
        self.add(amt)
        d = self.voice("Start from the centre, which is no rotation at all. Walk along the axis, a distance equal to "
                       "the angle. As the point moves out, the cube turns about that axis.")
        self.play(amt.animate.set_value(0.6 * PI), run_time=d + 0.3, rate_func=smooth)
        self.say("Angles go up to half a turn, so every rotation of space is a point in a ball of radius pi.")
        d = self.voice("But look at the surface. Push the point all the way out: a half turn about this axis.")
        self.play(amt.animate.set_value(PI), run_time=d + 0.3, rate_func=smooth)
        anti = dot(-PI * n, RED, 0.12)
        here = dot(PI * n, RED, 0.12)
        self.add(here)
        self.say("A half turn about the opposite axis gives exactly the same cube. So these two opposite points are "
                 "the same rotation.", FadeIn(anti))
        amt.clear_updaters()
        self.play(FadeOut(VGroup(arr, here, anti)), run_time=0.6)
        self.remove(arr)
        pairs = VGroup()
        for th_, az in ((0.0, 0.0), (1.1, 0.4), (1.9, 2.3), (0.7, 4.0), (1.5, 5.3)):
            u = surf(th_, az)
            pairs.add(VGroup(curve([-u, u], RED, 1.5, 0.35), dot(u, RED, 0.09), dot(-u, RED, 0.09)))
        glue = self.flat(Tex(r"opposite points of the surface\\are the \emph{same} rotation", font_size=30, color=RED
                             ).move_to(3.7 * RIGHT + 2.3 * DOWN))
        self.say("The same holds everywhere on the surface: opposite points are glued together. That gluing is the "
                 "whole secret.", FadeIn(pairs, lag_ratio=0.25), FadeIn(glue), run_time=2.5)
        self.play(FadeOut(pairs), FadeOut(glue), run_time=0.7)
        self.rv = np.zeros(3)

        # ---- un tour autour de z
        a = ValueTracker(0.0)
        a.add_updater(lambda m: follow(wrap_z(m.get_value())))
        self.add(a)

        def turn_path(n_turns):
            def build():
                v = a.get_value()
                g = VGroup()
                g.add(curve([np.zeros(3), min(v, PI) * ZH], VEC))
                k = 1
                while v > (2 * k - 1) * PI:                     # passages S → … après chaque saut
                    top = min(v - 2 * k * PI, PI if k < n_turns else 0.0)
                    g.add(curve([-PI * ZH, top * ZH], VEC))
                    k += 1
                g.add(dot(wrap_z(v), VEC, 0.11))
                if v > PI - 1e-6:
                    g.add(dot(PI * ZH, RED, 0.12), dot(-PI * ZH, RED, 0.12))
                return g
            return always_redraw(build)

        p1 = turn_path(1)
        lab = self.flat(Tex(r"one full turn about the vertical axis", font_size=30, color=VEC).move_to(3.7 * RIGHT + 1.6 * DOWN))
        self.add(p1)
        self.play(FadeIn(lab), run_time=0.6)
        d = self.voice("Now, one full turn about the vertical axis. The point climbs from the centre to the top.")
        self.play(a.animate.set_value(PI), run_time=d + 0.3, rate_func=linear)
        d = self.voice("At half a turn it reaches the surface, reappears at the bottom, which is the same rotation, and "
                       "climbs back to the centre. The cube has turned once: a closed loop.")
        self.play(a.animate.set_value(2 * PI), run_time=d + 0.3, rate_func=linear)
        a.clear_updaters()
        self.remove(p1)

        # coincée : la paire de sauts erre, toujours opposée
        u = ValueTracker(0.0)

        def np_(v):
            return surf(1.05 * np.sin(PI * v) ** 2 + 0.0, 2 * PI * 1.25 * v)

        def loop1():
            Np = np_(u.get_value())
            side = np.cross(Np, np.array([0.3, 0.2, 1.0]))
            side = side / (np.linalg.norm(side) + 1e-9) * 0.25 * np.sin(PI * u.get_value()) ** 2
            return VGroup(curve(bez(-Np, Np, side), VEC), dot(Np, RED, 0.12), dot(-Np, RED, 0.12))

        l1 = always_redraw(loop1)
        self.add(l1)
        self.play(FadeOut(box), FadeOut(boxcap), run_time=0.6)
        self.remove(box)
        q = self.flat(Tex(r"can we shrink it to a point?", font_size=30).move_to(3.7 * RIGHT + 0.6 * UP))
        self.say("Can we deform this loop, little by little, until it shrinks to nothing? That would undo the turn "
                 "without ever tearing it.", FadeIn(q))
        d = self.voice("Let us try. The trouble is the jump. Move the exit point anywhere on the sphere: the entry point "
                       "has to stay exactly opposite. However we wander, the two never meet.")
        self.play(u.animate.set_value(1.0), run_time=d + 1.5, rate_func=smooth)
        stuck = self.flat(Tex(r"stuck: one turn cannot be undone", font_size=30, color=RED).move_to(3.7 * RIGHT + 0.0 * UP))
        self.say("This loop is stuck. One turn in space can never be undone.", FadeIn(stuck))
        self.play(FadeOut(VGroup(l1, lab, q, stuck)), run_time=0.7)
        self.remove(l1)

        # ---- deux tours
        self.rv = np.zeros(3)
        box = always_redraw(lambda: cube(self.rv))
        a.set_value(0.0)
        a.add_updater(lambda m: follow(wrap_z(m.get_value())))
        p2 = turn_path(2)
        lab2 = self.flat(Tex(r"two full turns", font_size=30, color=VEC).move_to(3.7 * RIGHT + 1.6 * DOWN))
        self.add(p2)
        self.play(FadeIn(box), FadeIn(boxcap), FadeIn(lab2), run_time=0.8)
        d = self.voice("Now two full turns. The point goes through the ball twice, and jumps twice.")
        self.play(a.animate.set_value(4 * PI), run_time=d + 2.5, rate_func=linear)
        a.clear_updaters()
        self.remove(p2)
        self.play(FadeOut(box), FadeOut(boxcap), run_time=0.6)
        self.remove(box)

        al = 0.7                                  # méridien suivi par la paire verte
        nm = np.array([-np.sin(al), np.cos(al), 0.0])
        phi = ValueTracker(0.0)
        sp = ValueTracker(0.0)                    # écartement des deux passages

        def loop2():
            f = phi.get_value()
            Np = surf(f, al)
            S, N = -PI * ZH, PI * ZH
            b = 0.28 * sp.get_value() * nm
            g = VGroup(curve(bez(S, Np, b), VEC), curve(bez(-Np, N, -b), VEC),
                       dot(N, GOLD, 0.12), dot(S, GOLD, 0.12))
            if f < PI - 1e-3:
                g.add(dot(Np, GREEN, 0.12), dot(-Np, GREEN, 0.12))
            return g

        l2 = always_redraw(loop2)
        self.add(l2)
        lab3 = self.flat(Tex(r"two jumps: a gold pair, a green pair", font_size=30, color=VEC).move_to(3.7 * RIGHT + 1.6 * DOWN))
        self.play(FadeOut(lab2), FadeIn(lab3), run_time=0.6)
        self.say("Let us spread the loop apart to see it better. One jump goes through the gold pair of points, the "
                 "other through the green pair.", sp.animate.set_value(1.0), run_time=2.0)
        d = self.voice("This time, slide the green pair over the surface, keeping its two points opposite.")
        self.play(phi.animate.set_value(0.55 * PI), run_time=d + 0.5, rate_func=smooth)
        d = self.voice("Halfway round, the green pair lands on the gold pair, upside down. The two jumps cancel each "
                       "other, and each piece of the loop shrinks away.")
        self.play(phi.animate.set_value(PI), run_time=d + 0.5, rate_func=smooth)
        l2.clear_updaters()
        pt = ValueTracker(PI)
        last = always_redraw(lambda: dot(pt.get_value() * ZH, VEC, 0.13))
        self.play(FadeOut(l2), FadeIn(last), run_time=0.6)
        self.say("What is left is a single point, which slides back to the centre. Two turns can be undone.",
                 pt.animate.set_value(0.0), run_time=2.0)
        self.play(FadeOut(VGroup(last, lab3)), run_time=0.5)
        self.remove(last)

        concl = self.flat(VGroup(Tex(r"in space, turns count only modulo 2", font_size=32, color=VEC),
                                 Tex(r"$1$ turn $\neq 0$, \ $2$ turns $= 0$, \ $3$ turns $= 1$", font_size=30),
                                 Tex(r"a root can only notice: even or odd", font_size=30),
                                 Tex(r"$\Rightarrow$ only $\pm\psi$: the square root", font_size=34, color=SPIN)
                                 ).arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to(3.55 * RIGHT + 0.2 * DOWN))
        self.say("So in space, turns only count modulo two. One turn is not nothing, but two turns are, and three turns "
                 "are the same as one.", FadeIn(concl[0]), FadeIn(concl[1]))
        self.say("A root, whatever it is, can only notice whether the number of turns is even or odd. Two "
                 "possibilities: psi, or minus psi. That is a square root, and nothing else is possible.",
                 FadeIn(concl[2]), FadeIn(concl[3]))
        self.say("The same is true in four dimensions, five, a hundred: the space of rotations always has exactly this "
                 "two-fold twist. And you can feel it in your own arm: a waiter can turn a plate twice around and come "
                 "back untwisted, but not once.")
        self.clear(ball, rings, ctr, cap, concl, self.chapter_tag, hold=0.4)
        self.chapter_tag = None
