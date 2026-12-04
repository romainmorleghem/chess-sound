"""s04 · Pourquoi seulement la racine carrée : rotations du plan = cercle (on compte les tours dans ℤ) ; rotations de
l'espace = boule de rayon π, points opposés du bord identifiés ; boucle « 1 tour » coincée, boucle « 2 tours » qui se
rétracte (une paire de sauts glisse jusqu'à l'autre). validate.py §s04."""
from sc import (Narrated, np, VGroup, Dot, Line, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, TEAL, UP, DOWN,
                LEFT, RIGHT, ORIGIN, arrow, DashedLine, Circle, VMobject)
from manim import (FadeIn, FadeOut, Write, Create, ValueTracker, always_redraw, linear, smooth, Flash, TracedPath,
                   Indicate)

RB = 2.4
C = 2.6 * LEFT + 0.3 * DOWN


def bez(a, b, bend, n=60):
    """Arc quadratique de a à b, courbé de bend × longueur ; dégénère en point si a = b."""
    m = (a + b) / 2
    d = b - a
    perp = np.array([-d[1], d[0], 0.0])
    ctrl = m + bend * perp
    t = np.linspace(0, 1, n)[:, None]
    return (1 - t) ** 2 * a + 2 * t * (1 - t) * ctrl + t ** 2 * b


def path_mob(pts, color, width=5):
    m = VMobject(stroke_color=color, stroke_width=width)
    if np.linalg.norm(pts[-1] - pts[0]) + np.linalg.norm(pts[len(pts) // 2] - pts[0]) < 1e-3:
        m.set_points_as_corners([pts[0], pts[0] + 1e-4 * RIGHT])
        m.set_stroke(opacity=0)
    else:
        m.set_points_smoothly(pts)
    return m


def mid_arrow(pts, color):
    k = len(pts) // 2
    d = pts[k + 1] - pts[k - 1]
    if np.linalg.norm(d) < 1e-3:
        return VGroup()
    d = d / np.linalg.norm(d)
    from manim import Triangle
    tri = Triangle(color=color, fill_opacity=1, stroke_width=0).scale(0.11)
    tri.rotate(np.arctan2(d[1], d[0]) - np.pi / 2).move_to(pts[k])
    return tri


class WhyTwo(Narrated):
    def construct(self):
        self.chapter("4 · Why only two?")
        # ---- le plan : un cercle de rotations
        Cp, Rp = 3.2 * LEFT + 0.2 * DOWN, 1.8
        circ = Circle(radius=Rp, color=MUTED, stroke_width=3).move_to(Cp)
        idl = Dot(Cp + Rp * RIGHT, color=FG, radius=0.07)
        idt = Tex(r"no rotation", font_size=26, color=MUTED).next_to(idl, RIGHT, buff=0.15)
        cap = Tex(r"rotations of the plane: a circle", font_size=34).next_to(circ, UP, buff=0.35)
        self.say("A root is a way of counting turns. So let us look at the space of all rotations, and at the loops "
                 "you can draw in it.", Create(circ), FadeIn(idl), FadeIn(idt), FadeIn(cap), run_time=2.0)
        th = ValueTracker(0.0)
        dot = always_redraw(lambda: Dot(Cp + Rp * np.array([np.cos(th.get_value()), np.sin(th.get_value()), 0]),
                                        color=VEC, radius=0.1))
        wind = always_redraw(lambda: MathTex(rf"\text{{turns}} = {int(np.floor(th.get_value() / (2 * np.pi) + 1e-6))}",
                                             font_size=36, color=VEC).move_to(Cp + 2.55 * DOWN))
        self.add(dot, wind)
        d = self.voice("In the plane, a rotation is just an angle: rotations form a circle. Turning once means going "
                       "once around this circle. Turning three times, three times around.")
        self.play(th.animate.set_value(6 * np.pi), run_time=d + 0.5, rate_func=linear)
        txt = VGroup(Tex(r"loops around a circle: counted by an integer", font_size=32),
                     Tex(r"$0, \pm1, \pm2, \pm3, \dots$ \ never undone", font_size=32, color=VEC),
                     Tex(r"$k$-th root: counts turns modulo $k$", font_size=32, color=GREEN)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        txt.move_to(0.3 * UP).align_to(1.1 * RIGHT, LEFT)
        self.say("A loop around a circle cannot be undone by wiggling it: the number of turns is an integer, and it "
                 "never changes. Every integer is available.", FadeIn(txt[0]), FadeIn(txt[1]))
        self.say("A cube root simply reads that integer modulo three. A k-th root, modulo k. That is why every root "
                 "works in the plane.", FadeIn(txt[2]))
        self.clear(circ, idl, idt, cap, dot, wind, txt, hold=0.4)

        # ---- la boule des rotations
        ball = Circle(radius=RB, color=MUTED, stroke_width=3, fill_color=MUTED, fill_opacity=0.08).move_to(C)
        ctr = Dot(C, color=FG, radius=0.07)
        ctl = Tex(r"no rotation", font_size=24, color=MUTED).next_to(ctr, DOWN, buff=0.12)
        cap = Tex(r"rotations of space: a ball of radius $\pi$", font_size=34).next_to(ball, UP, buff=0.3)
        self.say("In space, a rotation has an axis and an angle. Draw it as a point: go from the centre along the axis, "
                 "a distance equal to the angle.", Create(ball), FadeIn(ctr), FadeIn(ctl), FadeIn(cap))
        ang = 0.6
        dirn = np.array([np.cos(np.radians(35)), np.sin(np.radians(35)), 0])
        ax_arrow = arrow(C, C + ang * RB * dirn, TEAL, width=5)
        ex = VGroup(ax_arrow, Tex(r"axis, angle $0.6\pi$", font_size=26, color=TEAL).next_to(C + ang * RB * dirn, RIGHT, buff=0.1))
        self.say("Angles go up to half a turn, so all rotations fill a ball of radius pi.", FadeIn(ex))
        self.play(FadeOut(ex), run_time=0.5)
        pairs = VGroup()
        for a in (90, 20, -50):
            u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a)), 0])
            pairs.add(VGroup(DashedLine(C + RB * u, C - RB * u, color=RED, stroke_width=1.5, stroke_opacity=0.5),
                             Dot(C + RB * u, color=RED, radius=0.08), Dot(C - RB * u, color=RED, radius=0.08)))
        glue = Tex(r"opposite points of the surface\\are the \emph{same} rotation", font_size=30, color=RED
                   ).move_to(3.6 * RIGHT + 2.0 * UP)
        self.say("But there is a twist. A half turn around an axis is the same rotation as a half turn around the "
                 "opposite axis. So opposite points on the surface of the ball are the same point.",
                 FadeIn(pairs, lag_ratio=0.3), FadeIn(glue), run_time=2.5)
        self.play(FadeOut(pairs), run_time=0.6)

        # ---- un tour
        N, S = C + RB * UP, C + RB * DOWN
        s = ValueTracker(0.0)

        def one_pos():
            v = s.get_value()
            return C + (2 * v * RB * UP if v <= 0.5 else (2 * v - 2) * RB * UP)

        mover = always_redraw(lambda: Dot(one_pos(), color=VEC, radius=0.1))
        line1 = VGroup(path_mob(np.array([C + RB * UP * t for t in np.linspace(0, 1, 30)]), VEC),
                       path_mob(np.array([S + (C - S) * t for t in np.linspace(0, 1, 30)]), VEC))
        lab1 = Tex(r"one turn about the vertical axis", font_size=30, color=VEC).move_to(3.6 * RIGHT + 0.6 * UP)
        self.add(mover)
        self.say("Now, one full turn about the vertical axis. The angle grows, and the point climbs from the centre to "
                 "the top.", FadeIn(lab1), s.animate.set_value(0.5), Create(line1[0]), run_time=3.0)
        jp = VGroup(Dot(N, color=RED, radius=0.11), Dot(S, color=RED, radius=0.11))
        self.play(FadeIn(jp), Flash(N, color=RED), Flash(S, color=RED), run_time=0.8)
        self.say("At half a turn, it reaches the surface, and reappears on the opposite side, which is the same "
                 "rotation. It climbs back to the centre. A closed loop.", s.animate.set_value(1.0), Create(line1[1]),
                 run_time=3.0)
        self.remove(mover)
        phi = ValueTracker(0.0)
        Np = lambda: C + RB * np.array([-np.sin(phi.get_value()), np.cos(phi.get_value()), 0])
        loop1 = always_redraw(lambda: VGroup(path_mob(bez(2 * C - Np(), Np(), 0.18), VEC),
                                             mid_arrow(bez(2 * C - Np(), Np(), 0.18), VEC),
                                             Dot(Np(), color=RED, radius=0.11), Dot(2 * C - Np(), color=RED, radius=0.11)))
        self.remove(line1, *line1, jp)
        self.add(loop1)
        q = Tex(r"can we shrink it to a point?", font_size=30).next_to(lab1, DOWN, buff=0.4)
        self.say("Can we deform this loop, little by little, until it shrinks to nothing? That would mean undoing the "
                 "turn without ever tearing it.", FadeIn(q))
        d = self.voice("Let us try. The trouble is the jump. Move the exit point, and the entry point must stay exactly "
                       "opposite. However we slide them, they never meet.")
        self.play(phi.animate.set_value(np.pi), run_time=d + 0.4, rate_func=smooth)
        stuck = Tex(r"stuck: one turn cannot be undone", font_size=30, color=RED).next_to(q, DOWN, buff=0.35)
        self.say("This loop is stuck. One turn in space can never be undone.", FadeIn(stuck))
        self.play(FadeOut(VGroup(loop1, lab1, q, stuck)), run_time=0.7)
        self.remove(loop1)

        # ---- deux tours
        phi.set_value(0.0)

        def loop2():
            a, b = S, Np()                      # morceau 1 : S → N'
            c, d = 2 * C - Np(), N              # morceau 2 : S' → N
            p1, p2 = bez(a, b, 0.22), bez(c, d, -0.22)
            g = VGroup(path_mob(p1, VEC), path_mob(p2, VEC), mid_arrow(p1, VEC), mid_arrow(p2, VEC),
                       Dot(N, color=GOLD, radius=0.11), Dot(S, color=GOLD, radius=0.11))
            if phi.get_value() < np.pi - 1e-3:
                g.add(Dot(b, color=GREEN, radius=0.11), Dot(c, color=GREEN, radius=0.11))
            return g

        lp2 = always_redraw(loop2)
        lab2 = Tex(r"two turns: two jumps", font_size=30, color=VEC).move_to(3.6 * RIGHT + 0.6 * UP)
        self.say("Now two full turns. The loop goes through the ball twice, and jumps twice: once through the gold pair "
                 "of points, once through the green pair.", FadeIn(lp2), FadeIn(lab2), run_time=2.0)
        d = self.voice("This time, slide the green pair around the surface, keeping its two points opposite.")
        self.play(phi.animate.set_value(0.55 * np.pi), run_time=d + 0.3, rate_func=smooth)
        d = self.voice("Halfway round, the green pair lands on the gold pair, upside down. The two jumps cancel each "
                       "other, and each piece of the loop shrinks away.")
        self.play(phi.animate.set_value(np.pi), run_time=d + 0.3, rate_func=smooth)
        lp2.clear_updaters()
        dot = Dot(N, color=VEC, radius=0.12)
        self.play(FadeOut(lp2), FadeIn(dot), run_time=0.6)
        self.say("What is left is a single point, which slides back to the centre. Two turns can be undone.",
                 dot.animate.move_to(C), run_time=2.0)
        self.play(FadeOut(VGroup(dot, lab2)), run_time=0.5)
        concl = VGroup(Tex(r"in space, turns count only modulo 2", font_size=34, color=VEC),
                       Tex(r"$1$ turn $\neq 0$, \quad $2$ turns $= 0$, \quad $3$ turns $= 1$", font_size=32),
                       Tex(r"a root can only notice: even or odd", font_size=32),
                       Tex(r"$\Rightarrow$ only $\pm\psi$: the square root", font_size=36, color=SPIN)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to(3.5 * RIGHT + 0.4 * DOWN)
        self.say("So in space, turns only count modulo two. One turn is not nothing, but two turns are, and three turns "
                 "are the same as one.", FadeIn(concl[0]), FadeIn(concl[1]))
        self.say("A root, whatever it is, can only notice whether the number of turns is even or odd. Two "
                 "possibilities: psi, or minus psi. That is a square root, and nothing else is possible.",
                 FadeIn(concl[2]), FadeIn(concl[3]))
        self.say("The same is true in four dimensions, five, a hundred: the space of rotations always has exactly this "
                 "two-fold twist. And you can feel it in your own arm: a waiter can turn a plate twice around and come "
                 "back untwisted, but not once.")
        self.clear(ball, ctr, ctl, cap, glue, concl, self.chapter_tag, hold=0.4)
        self.chapter_tag = None
