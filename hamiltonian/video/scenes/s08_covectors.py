"""s08 · Vectors and covectors: tangent vectors (recap), df as the prototype covector (level lines), dq^i, momenta are covectors, T*M."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene, level_curves)
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, smooth, Rectangle, DashedLine,
                   SurroundingRectangle, CurvedArrow, LaggedStart, Integer, UR, UL, DR, DL)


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


class Covectors(Narrated):
    def construct(self):
        self.chapter("8 · Vectors and covectors")
        intro = Tex(r"from here on: the \emph{geometry} behind Hamilton's equations", font_size=34, color=MUTED).to_edge(UP, buff=1.0)
        self.say("From here on, we slow down. You know Hamilton's equations; now we want to understand what kind of "
                 "objects appear in them, so that they make sense on any space, in any coordinates.", FadeIn(intro))
        rec = VGroup(Tex(r"$M$: configuration manifold, locally like $\mathbb R^n$, coordinates $q^1,\dots,q^n$ (labels on a patch)", font_size=30),
                     Tex(r"tangent vector at $q$: the velocity $\gamma'(0)$ of a curve through $q$", font_size=30),
                     MathTex(r"v = v^1\frac{\partial}{\partial q^1} + \dots + v^n\frac{\partial}{\partial q^n}\in T_qM", font_size=36, color=BLUE)
                     ).arrange(DOWN, buff=0.35).next_to(intro, DOWN, buff=0.6)
        self.say("A quick reminder from part one. Positions form a manifold M: a space that looks like ordinary space "
                 "near each point, where coordinates are just labels. For the pendulum, a circle.", Write(rec[0]))
        self.say("A tangent vector at a point is the velocity of a curve passing through it.", Write(rec[1]))
        self.say("Velocities at q form a vector space, the tangent space, with one basis vector per coordinate: d by d q "
                 "i, the velocity of moving along the i-th coordinate.", Write(rec[2]))
        self.clear(intro, rec)
        # le prototype : df
        title = Tex(r"a \textbf{covector} at $q$: a linear map $T_qM\to\mathbb R$", font_size=36, color=RED).to_edge(UP, buff=0.9)
        self.say("Now the new object. A covector at q is a linear map that eats a tangent vector and returns a number.", Write(title))
        cen = 3.6 * LEFT + 0.8 * DOWN
        lev = VGroup()
        for c in (0.25, 0.6, 1.0, 1.5, 2.1, 2.8):
            tt_ = np.linspace(0, 2 * PI, 160)
            m = VMobject(stroke_color=RED, stroke_width=2.5, stroke_opacity=0.8)
            m.set_points_smoothly([cen + 0.9 * np.array([np.sqrt(2 * c) * np.cos(t_), np.sqrt(c) * np.sin(t_), 0]) for t_ in tt_])
            lev.add(m)
        x0 = np.array([1.2, 0.6])
        P0 = cen + 0.9 * np.array([x0[0], x0[1], 0])
        pt = Dot(P0, color=GOLD, radius=0.08)
        box = Rectangle(width=0.7, height=0.7, color=FG, stroke_width=2).move_to(P0)
        fl = MathTex(r"f(x, y)", font_size=30, color=RED).next_to(lev, UP, buff=0.15)
        self.say("The prototype is the differential of a function. Take a function f, here drawn by its level lines, like "
                 "a contour map.", Create(lev), FadeIn(fl))
        zc = 3.0 * RIGHT + 0.8 * DOWN
        g = np.array([x0[0], 2 * x0[1]])
        def zoom():
            grp = VGroup()
            for k in range(-6, 7):
                c_ = clip(g[0], g[1], k * 0.55, L=1.6)
                if c_: grp.add(Line(zc + 1.2 * np.array([*c_[0], 0]), zc + 1.2 * np.array([*c_[1], 0]), color=RED, stroke_width=2.5))
            grp.add(Rectangle(width=3.84, height=3.84, color=FG, stroke_width=2).move_to(zc))
            return grp
        zm = zoom()
        links = VGroup(DashedLine(box.get_corner(UR), zm[-1].get_corner(UL), color=MUTED), DashedLine(box.get_corner(DR), zm[-1].get_corner(DL), color=MUTED))
        self.say("Zoom in near a point. The level lines become straight, parallel and equally spaced: a stack of lines.",
                 FadeIn(pt), Create(box), Create(links), FadeIn(zm), run_time=2.0)
        v = Arrow(zc, zc + 1.2 * np.array([1.1, 0.6, 0]), buff=0, color=BLUE, stroke_width=6)
        vl = MathTex("v", font_size=32, color=BLUE).next_to(v.get_end(), UR, buff=0.05)
        dfv = MathTex(r"df_q(v) = \text{rate of change of } f \text{ along } v \approx \text{lines crossed}", font_size=30).next_to(zm, DOWN, buff=0.25).set_x(0.5)
        self.say("That stack is the covector d f at this point. Feed it a velocity v: the number d f of v is how fast f "
                 "changes when you move with velocity v. Picture it as the number of lines the arrow crosses.", GrowArrow_(v), FadeIn(vl), Write(dfv))
        self.wait(1.0)
        self.clear(lev, fl, pt, box, links, zm, v, vl, dfv, title)
        basis = VGroup(Tex(r"coordinate functions $q^i$ \ $\Rightarrow$ \ covectors $dq^i$:", font_size=32),
                       MathTex(r"dq^i\Big(\frac{\partial}{\partial q^j}\Big) = \delta^i_j,\qquad dq^i(v) = v^i", font_size=38),
                       MathTex(r"\alpha = p_1\,dq^1 + \dots + p_n\,dq^n,\qquad df = \frac{\partial f}{\partial q^1}dq^1 + \dots + \frac{\partial f}{\partial q^n}dq^n", font_size=36, color=RED),
                       Tex(r"vectors: upper indices \quad$\cdot$\quad covectors: lower indices", font_size=30, color=MUTED)
                       ).arrange(DOWN, buff=0.4).to_edge(UP, buff=1.0)
        self.say("Each coordinate q i is itself a function, so it has a differential, d q i. Fed a vector, it simply reads "
                 "off its i-th component.", Write(basis[0]), Write(basis[1]))
        self.say("These form a basis of covectors. Any covector is p i d q i, and the differential of f has components "
                 "the partial derivatives of f.", Write(basis[2]))
        self.say("So the partial derivatives of a function naturally carry a lower index. The gradient we turned in chapter "
                 "one was really this covector, d E.", Write(basis[3]))
        self.clear(basis)
        units = VGroup(MathTex(r"q \to 2q", r"\ \Rightarrow\ \dot q \to 2\dot q", font_size=36, color=BLUE),
                       MathTex(r"p = \frac{\partial L}{\partial\dot q}\ \to\ \frac p2", font_size=36, color=RED),
                       MathTex(r"p\,\dot q \ \text{ unchanged}", font_size=36, color=GOLD)).arrange(DOWN, buff=0.35).to_edge(RIGHT, buff=0.8).shift(0.6 * UP)
        self.say("Now the key claim: momentum is a covector, not a vector. First, a quick test. Change units so that "
                 "every coordinate doubles. Velocities double too: that's how vectors behave.", Write(units[0]))
        self.say("But the momentum, the derivative of L with respect to q dot, is halved, and the product p q dot does not "
                 "change at all.", Write(units[1]), Write(units[2]))
        s = ValueTracker(1.0)
        a, b = 1.25, 1.25
        cen2 = 3.3 * LEFT + 0.3 * DOWN
        def mp(x, y):
            return cen2 + np.array([s.get_value() * x * 0.9, y * 0.9, 0])
        def stack():
            gg = VGroup()
            for k in np.arange(-5, 6):
                c_ = clip(a, b, k)
                if c_: gg.add(Line(mp(*c_[0]), mp(*c_[1]), color=RED, stroke_width=2.5))
            gg.add(Rectangle(width=4 * 0.9 * s.get_value(), height=4 * 0.9, color=MUTED, stroke_width=1.5).move_to(cen2))
            gg.add(Arrow(mp(0, 0), mp(1.2, 1.2), buff=0, color=BLUE, stroke_width=6))
            return gg
        st = always_redraw(stack)
        cnt = MathTex(r"p(v) = 3", font_size=34).next_to(cen2, DOWN, buff=2.1)
        self.say("In pictures: the momentum is a stack of lines, the velocity an arrow. Stretch the units: the arrow gets "
                 "longer, the lines get further apart, and the count stays the same.", FadeIn(st), FadeIn(cnt))
        self.play(s.animate.set_value(1.9), run_time=2.5)
        self.play(s.animate.set_value(1.0), run_time=1.5)
        self.clear(st, cnt, units)
        why = VGroup(MathTex(r"p = \frac{\partial L}{\partial\dot q}:\qquad \delta v\ \longmapsto\ \frac{\partial L}{\partial\dot q}\,\delta v \;=\; \text{change of } L", font_size=36),
                     Tex(r"$p$ is the differential of $L$ in the velocity directions: \ $p\in T_q^*M$", font_size=32, color=RED)
                     ).arrange(DOWN, buff=0.4).to_edge(UP, buff=1.1)
        self.say("And the real reason. p is the derivative of L with respect to the velocity: it tells you how much L "
                 "changes when you change the velocity by a small amount delta v. Exactly like d f: p is a differential, "
                 "a covector on the space of velocities at q.", Write(why), run_time=2.5)
        tb = VGroup(MathTex(r"T^*M = \bigsqcup_{q\in M} T_q^*M,\qquad \pi : T^*M\to M", font_size=36, color=GOLD),
                    Tex(r"coordinates $(q^1,\dots,q^n,p_1,\dots,p_n)$: \ dimension $2n$. \ \textbf{This is phase space.}", font_size=32)
                    ).arrange(DOWN, buff=0.35).next_to(why, DOWN, buff=0.6)
        self.say("Gather all the cotangent spaces, one above each point of M: that is the cotangent bundle, T star M. A "
                 "point of it is a position together with a momentum. It is a manifold of dimension two n, and it is "
                 "phase space.", Write(tb))
        self.clear(why, tb)
        ax, lab = phase_axes(w=6.0, h=3.4)
        ax.shift(2.9 * LEFT + 0.6 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        lev2 = level_curves(ax, [-0.6, 0.3, 1.0, 1.6], opacity=0.5)
        e1 = Line(ax.c2p(-PI, -2.6), ax.c2p(-PI, 2.6), color=PURPLE, stroke_width=4)
        e2 = Line(ax.c2p(PI, -2.6), ax.c2p(PI, 2.6), color=PURPLE, stroke_width=4)
        cyl = MathTex(r"T^*S^1 = S^1\times\mathbb R", font_size=36, color=PURPLE).move_to(3.6 * RIGHT + 0.2 * UP)
        cy2 = Tex(r"glue $\theta=-\pi$ to $\theta=\pi$: a cylinder", font_size=28, color=MUTED).next_to(cyl, DOWN, buff=0.25)
        self.say("For the pendulum, M is a circle, and T star of the circle is a cylinder: the phase portrait we have been "
                 "drawing, with its left and right edges glued together.", Create(ax), FadeIn(lab), FadeIn(lev2), Create(e1), Create(e2), Write(cyl), FadeIn(cy2))
        self.clear(ax, lab, lev2, e1, e2, cyl, cy2)


def GrowArrow_(m):
    from manim import GrowArrow
    return GrowArrow(m)
