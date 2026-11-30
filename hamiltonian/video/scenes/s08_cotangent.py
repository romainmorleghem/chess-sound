"""s08 · Momenta are covectors: change of units, stack-of-lines picture, T*M, T*S¹ cylinder, tautological 1-form λ = p dq."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene, level_curves)
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, smooth, Rectangle, DashedLine,
                   SurroundingRectangle, CurvedArrow, LaggedStart, Integer)


def clip(a, b, k, L=2.0):
    """Segment of {a x + b y = k} inside the square [-L, L]²."""
    pts = []
    for x in (-L, L):
        if abs(b) > 1e-9:
            y = (k - a * x) / b
            if -L <= y <= L: pts.append((x, y))
    for y in (-L, L):
        if abs(a) > 1e-9:
            x = (k - b * y) / a
            if -L <= x <= L: pts.append((x, y))
    if len(pts) < 2:
        return None
    pts = sorted(set((round(x, 6), round(y, 6)) for x, y in pts))
    return pts[0], pts[-1]


class Cotangent(Narrated):
    def construct(self):
        self.chapter("8 · Momenta are covectors: the cotangent bundle")
        rec = VGroup(Tex(r"part 1: \ $M$ configuration manifold, \ $TM$ its tangent bundle, \ $L : TM\to\mathbb R$", font_size=30),
                     MathTex(r"v = \dot q^1\frac{\partial}{\partial q^1} + \dots + \dot q^n\frac{\partial}{\partial q^n}\in T_qM", font_size=34)
                     ).arrange(DOWN, buff=0.3).to_edge(UP, buff=0.9)
        self.say("In part one, positions formed a manifold M, and velocities lived in its tangent bundle, T M.", Write(rec))
        units = VGroup(MathTex(r"q \to 2q", r"\ \Rightarrow\ \dot q \to 2\dot q", font_size=36, color=BLUE),
                       MathTex(r"p = \frac{\partial L}{\partial\dot q}\ \to\ \frac p2", font_size=36, color=RED),
                       MathTex(r"p\,\dot q \ \text{ unchanged}", font_size=36, color=GOLD)).arrange(DOWN, buff=0.35).next_to(rec, DOWN, buff=0.5)
        self.say("Change units so that every coordinate doubles. Velocities double too: that's how vectors behave.", Write(units[0]))
        self.say("But the momentum, the derivative of L with respect to q dot, is halved. And the product p q dot does not "
                 "change at all.", Write(units[1]), Write(units[2]))
        self.play(FadeOut(rec), units.animate.scale(0.85).to_edge(RIGHT, buff=0.6).shift(0.9 * UP), run_time=0.7)
        # dessin : covecteur = pile de droites
        s = ValueTracker(1.0)
        a, b = 1.25, 1.25
        cen = 3.3 * LEFT + 0.5 * DOWN
        def mp(x, y):
            return cen + np.array([s.get_value() * x * 0.9, y * 0.9, 0])
        def stack():
            g = VGroup()
            for k in np.arange(-5, 6):
                c = clip(a, b, k)
                if c: g.add(Line(mp(*c[0]), mp(*c[1]), color=RED, stroke_width=2.5))
            g.add(Rectangle(width=4 * 0.9 * s.get_value(), height=4 * 0.9, color=MUTED, stroke_width=1.5).move_to(cen))
            g.add(Arrow(mp(0, 0), mp(1.2, 1.2), buff=0, color=BLUE, stroke_width=6))
            return g
        st = always_redraw(stack)
        cnt = VGroup(MathTex(r"\alpha(v) = ", font_size=34), Integer(3, font_size=34)).arrange(RIGHT, buff=0.15).next_to(cen, DOWN, buff=2.1)
        self.say("So p is not a vector: it eats a velocity and returns a number. It is a linear form, a covector. Picture "
                 "it as a stack of lines; its value on a vector counts the lines the arrow crosses.", FadeIn(st), FadeIn(cnt), run_time=2)
        self.say("Stretch the units: the arrow gets longer, the lines get further apart, and the count stays the same.",
                 s.animate.set_value(1.9), run_time=3)
        self.play(s.animate.set_value(1.0), run_time=1.2)
        self.play(FadeOut(VGroup(st, cnt, units)), run_time=0.6)
        df = VGroup(MathTex(r"T_q^*M = \{\text{linear maps } T_qM\to\mathbb R\},\quad \text{basis } dq^1,\dots,dq^n:\ dq^i\Big(\frac{\partial}{\partial q^j}\Big) = \delta^i_j", font_size=32),
                    MathTex(r"\alpha = p_1\,dq^1 + \dots + p_n\,dq^n", font_size=36, color=RED),
                    MathTex(r"T^*M = \bigsqcup_{q\in M} T_q^*M,\qquad \pi : T^*M\to M,\qquad \text{coordinates } (q^1,\dots,q^n,p_1,\dots,p_n)", font_size=32, color=GOLD)
                    ).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.9)
        self.say("Covectors at q form the cotangent space, with the dual basis d q i. Any covector is p i d q i: the "
                 "momenta are its components.", Write(df[:2]), run_time=3)
        self.say("Gather all cotangent spaces: the cotangent bundle T star M, a manifold of dimension two n, with "
                 "coordinates q and p. This is phase space.", Write(df[2]))
        ax, lab = phase_axes(w=6.0, h=3.0)
        ax.shift(2.9 * LEFT + 2.1 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        lev = level_curves(ax, [-0.6, 0.3, 1.0, 1.6], opacity=0.5)
        e1 = Line(ax.c2p(-PI, -2.6), ax.c2p(-PI, 2.6), color=PURPLE, stroke_width=4)
        e2 = Line(ax.c2p(PI, -2.6), ax.c2p(PI, 2.6), color=PURPLE, stroke_width=4)
        cyl = MathTex(r"T^*S^1 = S^1\times\mathbb R", font_size=34, color=PURPLE).move_to(3.6 * RIGHT + 1.5 * DOWN)
        cy2 = Tex(r"glue $\theta=-\pi$ to $\theta=\pi$: a cylinder", font_size=28, color=MUTED).next_to(cyl, DOWN, buff=0.25)
        self.say("For the pendulum, M is a circle, and T star of the circle is a cylinder: the phase portrait we drew, with "
                 "its left and right edges glued together.", Create(ax), FadeIn(lab), FadeIn(lev), Create(e1), Create(e2), Write(cyl), FadeIn(cy2), run_time=3)
        self.play(FadeOut(VGroup(ax, lab, lev, e1, e2, cyl, cy2)), df.animate.scale(0.8).to_edge(UP, buff=0.7), run_time=0.7)
        lam = VGroup(Tex(r"\textbf{The tautological 1-form} $\lambda$ on $T^*M$: \ at a point $(q,p)$, for $X\in T_{(q,p)}(T^*M)$,", font_size=30),
                     MathTex(r"\lambda_{(q,p)}(X) = p\big(\pi_* X\big)", font_size=42, color=GOLD),
                     MathTex(r"\text{in coordinates:}\quad \lambda = p_1\,dq^1 + \dots + p_n\,dq^n = p\,dq", font_size=36))
        lam.arrange(DOWN, buff=0.35).next_to(df, DOWN, buff=0.55)
        self.say("And here is what makes T star M special. It carries a one-form that needs no Lagrangian and no "
                 "coordinates. At a point q p, take a tangent vector X; push it down to M, and feed it to p itself.",
                 Write(lam[:2]), run_time=3)
        self.say("In coordinates, this tautological form is p d q: the integrand of the phase-space action. The tangent "
                 "bundle has nothing like it.",
                 Write(lam[2]))
        self.play(FadeOut(VGroup(df, lam)), run_time=0.6)
