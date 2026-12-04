"""s04 · Pourquoi seulement la racine carrée (1/2) : une racine compte les tours ; rotations du plan = cercle, on compte
les tours dans ℤ, racine k-ième = modulo k. La suite (boule des rotations, en 3D) est dans s04b_ball.py."""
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
        txt = VGroup(Tex(r"loops around a circle: counted by an integer", font_size=28),
                     Tex(r"$0, \pm1, \pm2, \pm3, \dots$ \ never undone", font_size=28, color=VEC),
                     Tex(r"$k$-th root: counts turns modulo $k$", font_size=28, color=GREEN)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        txt.move_to(0.3 * UP).align_to(0.9 * RIGHT, LEFT)
        self.say("A loop around a circle cannot be undone by wiggling it: the number of turns is an integer, and it "
                 "never changes. Every integer is available.", FadeIn(txt[0]), FadeIn(txt[1]))
        self.say("A cube root simply reads that integer modulo three. A k-th root, modulo k. That is why every root "
                 "works in the plane.", FadeIn(txt[2]))
        self.clear(circ, idl, idt, cap, dot, wind, txt, hold=0.4)

        # la boule des rotations : scène 3D séparée (s04b_ball.py)
