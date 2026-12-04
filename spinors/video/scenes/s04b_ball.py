"""s04b · Pourquoi seulement la racine carrée (2/2), en 3D. La boule des rotations (axe × angle, rayon π, points opposés
du bord recollés) ; un curseur blanc dans la boule et, à droite, le cube qui subit CETTE rotation, en continu.
Un tour : la boucle a un saut ; on la déforme (la paire de sauts erre), elle ne se défait jamais.
Deux tours = 1er tour (vert) + 2e tour (or), chacun avec son saut. On incline l'axe du 1er tour jusqu'à la verticale
inversée : il défait alors le 2e (aller-retour). On raccourcit l'aller-retour : sous le demi-tour, les deux sauts
disparaissent ENSEMBLE, la boucle se réduit au centre. Leçon : les sauts vont par paires → un tour reste coincé.
Géométrie : ballgeo.py ; vérifications (déformations, relevé spinoriel ±1, parité des sauts) : validate.py §s04b."""
from sc import (Narrated3D, np, VGroup, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, TEAL, BLUE, UP, DOWN, LEFT,
                RIGHT, ORIGIN, VMobject, ManimColor)
from manim import (FadeIn, FadeOut, Create, ValueTracker, always_redraw, linear, smooth, Sphere, Dot3D, Cube, DEGREES,
                   Polygon)
import ballgeo as bg

PI = np.pi
C = np.array([-2.6, 0.0, 0.0])          # centre de la boule (coordonnées de la scène)
RB = 2.35
K = RB / PI
Q = np.array([3.7, 0.0, 1.0])            # position du cube
VIEW = np.array([np.sin(72 * np.pi / 180) * np.cos(-82 * np.pi / 180), np.sin(72 * np.pi / 180) * np.sin(-82 * np.pi / 180),
                 np.cos(72 * np.pi / 180)])          # direction de la caméra (φ = 72°, θ = −82°)
DELTA = 0.24


def side(s):
    """Direction d'écartement vert / or : perpendiculaire à l'axe du tour vert ET à la ligne de visée (donc à l'écran)."""
    w = np.cross(bg.axis_two(s), VIEW)
    return w / np.linalg.norm(w)
TX = 3.7                                   # colonne des textes (à droite, sous le cube)


def to(p):
    return C + K * np.asarray(p, float)


def curve(pts, color, width=6, opacity=1.0):
    pts = np.array([to(p) for p in pts])
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    if len(pts) < 2 or np.ptp(pts, axis=0).max() < 1e-3:
        return m.set_points_as_corners([pts[0], pts[0] + 1e-4 * RIGHT]).set_stroke(opacity=0)
    return m.set_points_smoothly(pts)


def dot(p, color, r=0.1):
    return Dot3D(to(p), radius=r, color=color, resolution=(8, 8))


def cube(rotvec):
    c = Cube(side_length=1.35, fill_opacity=0.95, stroke_width=1, stroke_color=ManimColor("#0E1116"))
    cols = [GOLD, RED, TEAL, ManimColor("#3F7FC8"), ManimColor("#6CCB8B"), ManimColor("#C792EA")]   # +z +x +y −x −y −z
    for f, col in zip(c, cols):
        f.set_fill(col, 0.95)
    c.apply_matrix(bg.matrix(rotvec))
    return c.shift(Q)


def head(p, d, color, scale=1.0, L=0.38, w=0.17):
    """Pointe de flèche PLATE en p (coordonnées de la boule), dans le plan de l'écran, dirigée selon la projection de d."""
    d = np.asarray(d, float)
    e = d - np.dot(d, VIEW) * VIEW
    e = e / (np.linalg.norm(e) + 1e-12)
    f = np.cross(VIEW, e)
    q, L, w = to(p), L * scale, w * scale
    return Polygon(q + 0.6 * L * e, q - 0.4 * L * e + w * f, q - 0.4 * L * e - w * f,
                   fill_color=color, fill_opacity=1, stroke_width=0)


def arrows(fn, specs, tmax=1.0, offs=lambda t: np.zeros(3)):
    """Flèches à des positions FIXES (τ exacts) : specs = [(τ, couleur), …] ; une flèche n'apparaît que lorsque le
    tracé l'a dépassée (tmax). Sens = dérivée de la boucle en τ (différence finie)."""
    g, h = VGroup(), 1e-3
    for t, col in specs:
        if tmax >= t + 0.04:
            d = bg.ball(fn(t + h)) - bg.ball(fn(t - h))
            g.add(head(bg.ball(fn(t)) + offs(t), d, col))
    return g


def arrows_back_forth(A):
    """Aller-retour d'amplitude A : le vert descend (−z), l'or remonte (+z), aux milieux de chaque morceau ; les pointes
    rapetissent avec leur morceau et disparaissent avec lui."""
    g, z, off = VGroup(), bg.Z, DELTA * side(1.0)
    runs = [(-min(A, PI) / 2 * z, min(A, PI))]
    if A > PI:
        runs.append(((PI - (A - PI) / 2) * z, A - PI))
    for mid, ln in runs:
        k = min(ln / 1.2, 1.0)
        if k > 0.05:
            g.add(head(mid + off, -z, GREEN, k), head(mid - off, z, GOLD, k))
    return g


def loop_mob(fn, tmax=1.0, color=lambda t: VEC, offs=lambda t: np.zeros(3), n=220):
    """Boucle τ ∈ [0, tmax] dessinée dans la boule : coupée à chaque saut (bord) et à chaque changement de couleur ;
    un point de la couleur du morceau marque chaque passage par la surface."""
    ts = np.linspace(0, tmax, n) + 1e-7
    P = np.array([bg.ball(fn(t)) for t in ts])
    cols = [color(t) for t in ts]
    g, run = VGroup(), [0]
    for i in range(1, n + 1):
        if i == n or np.linalg.norm(P[i] - P[i - 1]) > 1.0 or cols[i] != cols[i - 1]:
            idx = run
            if len(idx) >= 2:
                pts = [P[k] + offs(ts[k]) for k in idx]
                g.add(curve(pts, cols[idx[0]]))
            for k in (idx[0], idx[-1]):
                if np.linalg.norm(P[k]) > PI - 0.06:
                    g.add(dot(P[k] / np.linalg.norm(P[k]) * PI + offs(ts[k]), cols[k], 0.12))
            run = [i]
        else:
            run.append(i)
    return g


class Ball(Narrated3D):
    def txt(self, s, y, color=FG, fs=30):
        return self.flat(Tex(s, font_size=fs, color=color).move_to(TX * RIGHT + y * UP))

    def construct(self):
        self.set_camera_orientation(phi=72 * DEGREES, theta=-108 * DEGREES)
        self.chapter("4 · Why only two?", animate=False)
        self.add_fixed_in_frame_mobjects(self.chapter_tag)

        # ---- la boule, le curseur, le cube : le cube montre TOUJOURS la rotation du curseur
        ball = Sphere(center=C, radius=RB, resolution=(18, 36), fill_opacity=0.07, stroke_width=0,
                      checkerboard_colors=False, fill_color=MUTED)
        rings = VGroup(curve([PI * bg.surf_dir(PI / 2, a) for a in np.linspace(0, 2 * PI, 90)], MUTED, 1.5, 0.55),
                       *[curve([PI * bg.surf_dir(t, az) for t in np.linspace(0, 2 * PI, 90)], MUTED, 1.0, 0.3)
                         for az in (0, PI / 3, 2 * PI / 3)])
        cap = self.flat(Tex(r"rotations of space: a ball of radius $\pi$", font_size=34).move_to(2.6 * LEFT + 2.85 * UP))
        self.rv = np.zeros(3)
        cursor = always_redraw(lambda: dot(bg.ball(self.rv), FG, 0.11))
        box = always_redraw(lambda: cube(self.rv))
        boxcap = self.flat(Tex(r"the rotation of the white point", font_size=26, color=MUTED).move_to(TX * RIGHT + 0.45 * DOWN))
        self.say("In space, a rotation has an axis and an angle. Here is a way to draw all of them at once.",
                 FadeIn(ball), Create(rings), FadeIn(cap), run_time=2.0)
        self.move_camera(theta=-82 * DEGREES, run_time=2.5)
        self.say("Every point of this ball will be a rotation. The white point is the one we are looking at, and the "
                 "cube on the right always shows that rotation, applied to the cube.", FadeIn(cursor), FadeIn(box),
                 FadeIn(boxcap), run_time=2.0)

        # exemple : axe + angle, aller et retour (le cube suit en continu)
        n = np.array([np.cos(0.6) * np.sin(0.9), np.sin(0.6) * np.sin(0.9), np.cos(0.9)])
        amt = ValueTracker(0.0)
        amt.add_updater(lambda m: setattr(self, "rv", m.get_value() * n))
        axis = always_redraw(lambda: curve([np.zeros(3), amt.get_value() * n], TEAL, 5))
        self.add(amt, axis)
        d = self.voice("The centre is no rotation at all. Now walk away from it along some direction: that direction "
                       "is the axis, and the distance walked is the angle. The cube turns about that axis.")
        self.play(amt.animate.set_value(0.6 * PI), run_time=d + 0.3, rate_func=smooth)
        self.say("Angles go up to half a turn, so every rotation of space is somewhere in a ball of radius pi.")
        d = self.voice("Now push all the way to the surface: a half turn about this axis.")
        self.play(amt.animate.set_value(PI), run_time=d + 0.3, rate_func=smooth)
        anti = dot(-PI * n, RED, 0.12)
        here = dot(PI * n, RED, 0.12)
        self.add(here)
        self.say("But a half turn about the opposite axis gives exactly the same cube. So the opposite point of the "
                 "surface is the very same rotation: these two red points are one and the same.", FadeIn(anti))
        self.play(FadeOut(VGroup(here, anti)), run_time=0.5)
        self.play(amt.animate.set_value(0.0), run_time=1.5, rate_func=smooth)
        amt.clear_updaters()
        self.remove(axis, amt)
        pairs = VGroup()
        for th_, az in ((0.0, 0.0), (1.1, 0.4), (1.9, 2.3), (0.7, 4.0), (1.5, 5.3)):
            u = PI * bg.surf_dir(th_, az)
            pairs.add(VGroup(curve([-u, u], RED, 1.5, 0.35), dot(u, RED, 0.09), dot(-u, RED, 0.09)))
        glue = self.txt(r"opposite points of the surface\\are the \emph{same} rotation", -1.6, RED)
        self.say("The same holds all over the surface: opposite points are glued together. Reaching the surface on one "
                 "side means coming back in from the other side. Let us call that a jump.",
                 FadeIn(pairs, lag_ratio=0.25), FadeIn(glue), run_time=2.5)
        self.play(FadeOut(pairs), FadeOut(glue), run_time=0.7)

        # ---- un tour
        a = ValueTracker(0.0)
        a.add_updater(lambda m: setattr(self, "rv", bg.one_turn(m.get_value())))
        p1 = always_redraw(lambda: VGroup(loop_mob(bg.one_turn, max(a.get_value(), 1e-3), lambda t: VEC),
                                       arrows(bg.one_turn, [(0.25, VEC), (0.75, VEC)], a.get_value())))
        self.add(a, p1)
        lab = self.txt(r"one full turn: one jump", -1.25, VEC)
        self.play(FadeIn(lab), run_time=0.5)
        d = self.voice("Now one full turn of the cube, about the vertical axis. The white point climbs from the centre "
                       "to the top.")
        self.play(a.animate.set_value(0.5), run_time=d + 0.3, rate_func=linear)
        d = self.voice("At half a turn it reaches the surface, jumps to the bottom, which is the same rotation, and climbs "
                       "back to the centre. The cube has turned once. That is a closed loop, with one jump.")
        self.play(a.animate.set_value(1.0), run_time=d + 0.3, rate_func=linear)
        a.clear_updaters()
        self.remove(a, p1)

        # coincée : la boucle se déforme, le curseur la parcourt sans cesse
        u, tau = ValueTracker(0.0), ValueTracker(0.5)
        upd = lambda m: setattr(self, "rv", bg.stuck(u.get_value(), tau.get_value() % 1.0))
        tau.add_updater(upd)
        l1 = always_redraw(lambda: VGroup(loop_mob(lambda t: bg.stuck(u.get_value(), t), 1.0, lambda t: VEC),
                                       arrows(lambda t: bg.stuck(u.get_value(), t), [(0.5, VEC)])))
        self.add(tau, l1)
        q = self.txt(r"can we shrink it to nothing?", -1.85)
        self.say("Can we undo this turn smoothly? In the ball, that means deforming the loop, little by little, until "
                 "it shrinks to a single point.", FadeIn(q))
        d = self.voice("Let us try. The white point keeps running around the loop, and the cube keeps doing the "
                       "movement. But the jump is a problem. Move it anywhere you like on the sphere: the point where we "
                       "come back in must stay exactly opposite. They can never meet, so the jump can never go away.")
        self.play(u.animate(rate_func=smooth).set_value(1.0), tau.animate(rate_func=linear).set_value(5.5),
                  run_time=max(d + 1.0, 16.0))
        tau.clear_updaters()
        self.rv = np.zeros(3)
        stuck = self.txt(r"stuck: one turn cannot be undone", -2.45, RED)
        self.say("This loop is stuck. One turn in space can never be undone.", FadeIn(stuck))
        self.play(FadeOut(VGroup(l1, lab, q, stuck)), run_time=0.7)
        self.remove(l1, tau)

        # ---- deux tours : 1er tour vert, 2e tour or, orientés par des flèches
        col2 = lambda t: GREEN if t < 0.5 else GOLD
        off2 = lambda t: (DELTA if t < 0.5 else -DELTA) * side(s.get_value())
        s, tau = ValueTracker(0.0), ValueTracker(0.0)
        tau.add_updater(lambda m: setattr(self, "rv", bg.two_turns(s.get_value(), m.get_value() % 1.0)))
        p2 = always_redraw(lambda: VGroup(
            loop_mob(lambda t: bg.two_turns(0.0, t), max(tau.get_value(), 1e-3), col2, off2),
            arrows(lambda t: bg.two_turns(0.0, t), [(0.125, GREEN), (0.375, GREEN), (0.625, GOLD), (0.875, GOLD)], tau.get_value(), off2)))
        self.add(tau, p2)
        lab = VGroup(self.txt(r"first turn", -1.25, GREEN), self.txt(r"second turn", -1.25, GOLD))
        lab[0].shift(1.05 * LEFT); lab[1].shift(1.05 * RIGHT)
        self.play(FadeIn(lab[0]), run_time=0.5)
        d = self.voice("Now two full turns. The first one, in green.")
        self.play(tau.animate.set_value(0.5), run_time=max(d + 0.5, 4.0), rate_func=linear)
        self.play(FadeIn(lab[1]), run_time=0.5)
        d = self.voice("The second one, in gold.")
        self.play(tau.animate.set_value(1.0), run_time=max(d + 0.5, 4.0), rate_func=linear)
        self.remove(p2)
        l2 = always_redraw(lambda: VGroup(loop_mob(lambda t: bg.two_turns(s.get_value(), t), 1.0, col2, off2),
                                       arrows(lambda t: bg.two_turns(s.get_value(), t), [(0.125, GREEN), (0.375, GREEN), (0.625, GOLD), (0.875, GOLD)], 1.0, off2)))
        self.add(l2)
        a1 = self.txt(r"green $\uparrow$ \quad gold $\uparrow$: \ the turns add up", -1.85, FG, 30)
        self.say("The arrows show the way each turn goes. Both point up: the two turns add up.", FadeIn(a1))

        # on renverse le tour vert : on incline son axe jusqu'en bas
        t1 = self.txt(r"tilt the green turn", -2.45, GREEN)
        d = self.voice("Now tilt the green turn, little by little, until it is upside down.")
        self.play(FadeIn(t1), s.animate(rate_func=smooth).set_value(1.0), tau.animate(rate_func=linear).set_value(4.0),
                  run_time=max(d + 1.0, 14.0))
        tau.clear_updaters()
        self.rv = np.zeros(3)
        a2 = self.txt(r"green $\downarrow$ \quad gold $\uparrow$: \ same road, opposite ways", -1.85, FG, 30)
        self.play(FadeOut(a1), FadeOut(t1), run_time=0.4)
        self.say("Look at the arrows. The green turn now goes down, the gold turn comes back up: the same road, in "
                 "opposite directions.", FadeIn(a2))
        self.remove(l2)

        # aller-retour : les flèches opposées se résorbent, les deux sauts disparaissent ensemble
        A = ValueTracker(2 * PI)
        tau.add_updater(lambda m: setattr(self, "rv", bg.back_forth(A.get_value(), m.get_value() % 1.0)))
        l3 = always_redraw(lambda: VGroup(loop_mob(lambda t: bg.back_forth(A.get_value(), t), 1.0, col2, off2),
                                       arrows_back_forth(A.get_value())))
        self.add(l3)
        t3 = self.txt(r"going and coming back $=$ nothing", -2.45, VEC)
        d = self.voice("Going somewhere and coming back is the same as not moving. So shrink the trip.")
        self.play(FadeIn(t3), A.animate(rate_func=smooth).set_value(0.0), tau.animate(rate_func=linear).set_value(8.0),
                  run_time=max(d + 1.0, 12.0))
        tau.clear_updaters()
        self.rv = np.zeros(3)
        self.say("The green and gold jumps vanish together, and nothing is left. Two turns: undone.")
        self.play(FadeOut(VGroup(l3, lab, a2, t3)), run_time=0.6)
        self.remove(l3, tau)

        # ---- la leçon : les sauts vont par paires
        concl = self.flat(VGroup(Tex(r"jumps only appear or vanish in pairs", font_size=30, color=VEC),
                                 Tex(r"one turn: $1$ jump, stuck \quad two turns: $2$, undone", font_size=28),
                                 Tex(r"turns count only modulo $2$", font_size=28),
                                 Tex(r"$\Rightarrow$ a root sees only $\pm\psi$: the square root", font_size=30, color=SPIN)
                                 ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(TX * RIGHT + 2.1 * DOWN))
        self.say("Jumps only vanish in pairs. One turn has a single jump: stuck. Two turns have two: they cancel.",
                 FadeIn(concl[0]), FadeIn(concl[1]), run_time=2.0)
        self.say("So turns only count modulo two. A root can only tell even from odd: psi, or minus psi. That is the "
                 "square root, and nothing else.", FadeIn(concl[2]), FadeIn(concl[3]), run_time=2.0)
        self.say("The same holds in every dimension above two. A waiter can feel it: turn a plate twice around, and the "
                 "arm comes back untwisted. Once, it does not.")
        self.clear(ball, rings, cap, cursor, box, boxcap, concl, self.chapter_tag, hold=0.4)
        self.chapter_tag = None
