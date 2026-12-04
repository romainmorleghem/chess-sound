"""s04b · Pourquoi seulement la racine carrée (2/2), en 3D. La boule des rotations (axe × angle, rayon π, points opposés
du bord recollés) ; un curseur blanc dans la boule et, à droite, le cube qui subit CETTE rotation, en continu.
Un tour : la boucle a un saut ; on la déforme (la paire de sauts erre), elle ne se défait jamais.
Deux tours = 1er tour (vert) + 2e tour (or), chacun avec son saut. On incline l'axe du 1er tour jusqu'à la verticale
inversée : il défait alors le 2e (aller-retour). On raccourcit l'aller-retour : sous le demi-tour, les deux sauts
disparaissent ENSEMBLE, la boucle se réduit au centre. Leçon : les sauts vont par paires → un tour reste coincé.
Géométrie : ballgeo.py ; vérifications (déformations, relevé spinoriel ±1, parité des sauts) : validate.py §s04b."""
from sc import (Narrated3D, np, VGroup, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, TEAL, BLUE, UP, DOWN, LEFT,
                RIGHT, ORIGIN, VMobject, ManimColor)
from manim import FadeIn, FadeOut, Create, ValueTracker, always_redraw, linear, smooth, Sphere, Dot3D, Cube, DEGREES
import ballgeo as bg

PI = np.pi
C = np.array([-2.6, 0.0, 0.0])          # centre de la boule (coordonnées de la scène)
RB = 2.35
K = RB / PI
Q = np.array([3.7, 0.0, 1.0])            # position du cube
NM = np.array([-np.sin(bg.AL), np.cos(bg.AL), 0.0])     # normale au méridien d'inclinaison (sert à écarter vert / or)
DELTA = 0.13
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
                g.add(curve([P[k] + offs(ts[k]) for k in idx], cols[idx[0]]))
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
        p1 = always_redraw(lambda: loop_mob(bg.one_turn, max(a.get_value(), 1e-3), lambda t: VEC))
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
        l1 = always_redraw(lambda: loop_mob(lambda t: bg.stuck(u.get_value(), t), 1.0, lambda t: VEC))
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

        # ---- deux tours : 1er tour vert, 2e tour or
        col2 = lambda t: GREEN if t < 0.5 else GOLD
        off2 = lambda t: (DELTA if t < 0.5 else -DELTA) * NM
        s, tau = ValueTracker(0.0), ValueTracker(0.0)
        tau.add_updater(lambda m: setattr(self, "rv", bg.two_turns(s.get_value(), m.get_value() % 1.0)))
        p2 = always_redraw(lambda: loop_mob(lambda t: bg.two_turns(0.0, t), max(tau.get_value(), 1e-3), col2, off2))
        self.add(tau, p2)
        lab = VGroup(self.txt(r"first turn", -1.25, GREEN), self.txt(r"second turn", -1.75, GOLD))
        lab[0].shift(1.0 * LEFT); lab[1].move_to(lab[0]).shift(2.1 * RIGHT)
        self.play(FadeIn(lab[0]), run_time=0.5)
        d = self.voice("Now two full turns. Let us colour them. The first turn, in green: up, jump, back to the centre.")
        self.play(tau.animate.set_value(0.5), run_time=d + 0.5, rate_func=linear)
        self.play(FadeIn(lab[1]), run_time=0.5)
        d = self.voice("Then the second turn, in gold: the same again. Two turns, so two jumps: a green one and a gold one.")
        self.play(tau.animate.set_value(1.0), run_time=d + 0.5, rate_func=linear)
        self.remove(p2)
        l2 = always_redraw(lambda: loop_mob(lambda t: bg.two_turns(s.get_value(), t), 1.0, col2, off2))
        self.add(l2)

        # inclinaison de l'axe du premier tour (le curseur parcourt la boucle en boucle)
        t1 = self.txt(r"tilt the axis of the \emph{first} turn", -2.3)
        self.say("Here is the trick. Nobody forces the first turn to be about the vertical axis. Let us tilt its axis, "
                 "little by little, and keep watching the cube.", FadeIn(t1))
        d = self.voice("It is still two full turns: first one about a tilted axis, then one about the vertical axis. The "
                       "green part of the loop simply swings over.")
        self.play(s.animate(rate_func=smooth).set_value(0.5), tau.animate(rate_func=linear).set_value(3.0),
                  run_time=max(d + 1.0, 12.0))
        d = self.voice("Keep tilting, all the way, until the axis of the first turn points straight down.")
        self.play(s.animate(rate_func=smooth).set_value(1.0), tau.animate(rate_func=linear).set_value(5.0),
                  run_time=max(d + 1.0, 9.0))
        t2 = self.txt(r"first turn: backwards $\;\Rightarrow\;$ it undoes the second", -2.85, VEC, 28)
        d = self.voice("Now look. A turn about the downward axis is a turn the other way round. The first turn goes "
                       "backwards, and the second turn brings the cube back. The cube turns one way, then turns back.")
        self.play(FadeIn(t2), tau.animate(rate_func=linear).set_value(6.0), run_time=max(d + 0.5, 5.0))
        tau.clear_updaters()
        self.remove(l2)

        # aller-retour qu'on raccourcit : les deux sauts disparaissent ENSEMBLE
        A = ValueTracker(2 * PI)
        tau.add_updater(lambda m: setattr(self, "rv", bg.back_forth(A.get_value(), m.get_value() % 1.0)))
        l3 = always_redraw(lambda: loop_mob(lambda t: bg.back_forth(A.get_value(), t), 1.0, col2, off2))
        self.add(l3)
        self.play(FadeOut(t1), run_time=0.4)
        turn = always_redraw(lambda: dot(bg.ball(bg.back_forth(A.get_value(), 0.5)), BLUE, 0.1))
        self.add(turn)
        t3 = self.txt(r"turning point (blue): move it up", -2.3)
        d = self.voice("Follow the white point. Down in green, out through the bottom, back in at the top, down to the "
                       "blue point. There it turns around, and comes back up in gold: out through the top, back in at the "
                       "bottom, and home.")
        self.play(FadeIn(turn), FadeIn(t3), tau.animate(rate_func=linear).set_value(9.0), run_time=max(d + 0.5, 12.0))
        d = self.voice("A movement that goes and comes back can simply be made smaller. Move the turning point up: turn "
                       "back a little less, and come back a little less.")
        self.play(A.animate(rate_func=smooth).set_value(1.08 * PI), tau.animate(rate_func=linear).set_value(11.0),
                  run_time=max(d + 0.5, 8.0))
        t4 = self.txt(r"out and straight back in: the two jumps cancel", -2.85, VEC, 28)
        self.play(FadeOut(t2), run_time=0.3)
        d = self.voice("Now the turning point is right at the top. Look at the jumps: the point goes out through the "
                       "bottom and comes in at the top, in green, turns around at once, and jumps straight back to the "
                       "bottom, in gold. A jump, then the same jump backwards: they cancel each other.")
        self.play(FadeIn(t4), A.animate(rate_func=smooth).set_value(1.0 * PI), tau.animate(rate_func=linear).set_value(13.0),
                  run_time=max(d + 0.5, 9.0))
        d = self.voice("So both jumps disappear together, as a pair. What is left never reaches the surface: it shrinks to "
                       "the centre, and the cube stays still. Two turns have been undone.")
        self.play(A.animate(rate_func=smooth).set_value(0.0), tau.animate(rate_func=linear).set_value(16.0),
                  run_time=max(d + 0.5, 8.0))
        self.remove(turn)
        tau.clear_updaters()
        self.rv = np.zeros(3)
        self.play(FadeOut(VGroup(l3, lab, t3, t4)), run_time=0.6)
        self.remove(l3, tau)

        # ---- la leçon : les sauts vont par paires
        concl = self.flat(VGroup(Tex(r"jumps only appear or vanish in pairs", font_size=30, color=VEC),
                                 Tex(r"one turn: $1$ jump, stuck \quad two turns: $2$, undone", font_size=28),
                                 Tex(r"turns count only modulo $2$", font_size=28),
                                 Tex(r"$\Rightarrow$ a root sees only $\pm\psi$: the square root", font_size=30, color=SPIN)
                                 ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to(TX * RIGHT + 2.1 * DOWN))
        self.say("That is the whole story. When you deform a loop, jumps can only appear or disappear in pairs, like the "
                 "green and gold ones. One turn has a single jump, so it is stuck forever. Two turns have two jumps, "
                 "and they can cancel.", FadeIn(concl[0]), FadeIn(concl[1]), run_time=2.0)
        self.say("So in space, turns only count modulo two: three turns are the same as one. A root, whatever it is, can "
                 "only notice whether the number of turns is even or odd. Two possibilities: psi, or minus psi. That is "
                 "a square root, and nothing else is possible.", FadeIn(concl[2]), FadeIn(concl[3]), run_time=2.0)
        self.say("The same is true in four dimensions, five, a hundred. And you can feel it in your own arm: a waiter "
                 "can turn a plate twice around and come back untwisted, but not once.")
        self.clear(ball, rings, cap, cursor, box, boxcap, concl, self.chapter_tag, hold=0.4)
        self.chapter_tag = None
