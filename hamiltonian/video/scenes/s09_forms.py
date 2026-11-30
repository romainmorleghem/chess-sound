"""s09 · Differential forms: 1-forms integrate along curves, the tautological form λ = p dq, 2-forms measure areas,
d and Stokes: ∮ p dq = enclosed area (numerical demo on the spring), ω = dλ."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene)
from manim import (FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, smooth, linear, Polygon,
                   DecimalNumber, DashedLine, TracedPath, Circle)


class Forms(Narrated):
    def construct(self):
        self.chapter("9 · Differential forms")
        d1 = VGroup(Tex(r"a \textbf{1-form} $\alpha$: a covector $\alpha_x$ at every point $x$", font_size=34),
                    MathTex(r"\int_\gamma\alpha = \int_a^b \alpha_{\gamma(t)}\big(\gamma'(t)\big)\,dt", font_size=40, color=GOLD),
                    MathTex(r"\int_\gamma df = f(\gamma(b)) - f(\gamma(a))", font_size=36),
                    MathTex(r"\int_\sigma p\,dq = \int_{t_1}^{t_2} p\,\dot q\,dt", font_size=36, color=TEAL)
                    ).arrange(DOWN, buff=0.45).to_edge(UP, buff=1.0)
        self.say("A covector at every point of a space is called a one-form. One-forms are made to be integrated along "
                 "curves.", Write(d1[0]))
        self.say("Walk along a curve; at each instant, feed your velocity to the form, and add up the numbers. That is the "
                 "integral of alpha along gamma. It does not depend on how fast you walk.", Write(d1[1]))
        self.say("For the differential of a function, the sum telescopes: you get the change of f between the two ends.", Write(d1[2]))
        self.say("And on phase space, integrating p d q along a path gives the integral of p q dot: the first half of the "
                 "phase-space action of chapter seven.", Write(d1[3]))
        self.clear(d1)
        # forme tautologique
        ax, lab = phase_axes(xr=(-0.5, 3.2), yr=(-0.4, 2.6), w=5.4, h=3.9, xl="q", yl="p")
        ax.shift(3.4 * LEFT + 0.9 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        x0 = np.array([1.2, 1.6]); X = np.array([0.9, 0.5])
        pt = Dot(ax.c2p(*x0), color=GOLD, radius=0.09)
        ptl = MathTex(r"(q, p)", font_size=28, color=GOLD).next_to(pt, UL, buff=0.08)
        Xa = Arrow(ax.c2p(*x0), ax.c2p(*(x0 + X)), buff=0, color=BLUE, stroke_width=6)
        Xl = MathTex("X", font_size=30, color=BLUE).next_to(Xa.get_end(), UR, buff=0.05)
        sh = Arrow(ax.c2p(x0[0], 0), ax.c2p(x0[0] + X[0], 0), buff=0, color=TEAL, stroke_width=6)
        shl = MathTex(r"\pi_*X", font_size=28, color=TEAL).next_to(sh, DOWN, buff=0.12)
        dl = VGroup(DashedLine(ax.c2p(*x0), ax.c2p(x0[0], 0), color=MUTED), DashedLine(ax.c2p(*(x0 + X)), ax.c2p(x0[0] + X[0], 0), color=MUTED))
        lam = VGroup(Tex(r"\textbf{tautological 1-form} on $T^*M$:", font_size=32),
                     MathTex(r"\lambda_{(q,p)}(X) = p\big(\pi_*X\big)", font_size=42, color=GOLD),
                     MathTex(r"\lambda = p_1\,dq^1 + \dots + p_n\,dq^n = p\,dq", font_size=38),
                     Tex(r"no Lagrangian, no coordinates, no choice", font_size=30, color=MUTED)
                     ).arrange(DOWN, buff=0.4).to_edge(RIGHT, buff=0.5).shift(0.2 * UP)
        self.say("Now something remarkable. Phase space carries a one-form of its own. Take a point of T star M: a position "
                 "q, and a covector p at q.", Create(ax), FadeIn(lab), FadeIn(pt), FadeIn(ptl))
        self.say("Take a tangent vector X at that point. It has a shadow on M, pi star X: just forget its momentum part.",
                 Create(Xa), FadeIn(Xl), Create(dl), Create(sh), FadeIn(shl))
        self.say("And p is a covector at q, so it can eat that shadow. That number defines lambda of X.", Write(lam[:2]))
        self.say("In coordinates, lambda is p d q. It is called the tautological form, because it just says: the momentum "
                 "is a covector. It needs no Lagrangian, no coordinates, no choice. The tangent bundle has nothing like it.",
                 Write(lam[2:]))
        self.clear(ax, lab, pt, ptl, Xa, Xl, sh, shl, dl, lam)
        # 2-formes
        top = VGroup(Tex(r"a \textbf{2-form}: eats two vectors, bilinear, antisymmetric", font_size=34),
                     MathTex(r"(\alpha\wedge\beta)(u, v) = \alpha(u)\,\beta(v) - \alpha(v)\,\beta(u) = \det\begin{pmatrix}\alpha(u) & \alpha(v)\\ \beta(u) & \beta(v)\end{pmatrix}", font_size=34)
                     ).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.9)
        self.say("One-forms measure lengths along a direction. To measure areas, we need two-forms: machines that eat two "
                 "vectors, linear in each, and that change sign when you swap them.", Write(top[0]))
        self.say("The basic way to build one is the wedge product of two one-forms: a two by two determinant.", Write(top[1]))
        ax, lab = phase_axes(xr=(-0.5, 3), yr=(-0.5, 2.6), w=4.4, h=3.4, xl="q", yl="p")
        ax.shift(4.3 * LEFT + 1.5 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        k = ValueTracker(0)
        uv = lambda a: (np.array([2.0, 0.4 + 0.6 * np.sin(a)]), np.array([0.6 + 0.8 * np.cos(a), 1.6]))
        def vecs():
            u, v = uv(k.get_value())
            o = ax.c2p(0, 0); U = ax.c2p(*u); V = ax.c2p(*v); W_ = ax.c2p(*(u + v))
            return VGroup(Polygon(o, U, W_, V, stroke_width=0, fill_color=PURPLE, fill_opacity=0.35),
                          Arrow(o, U, buff=0, color=BLUE, stroke_width=5), Arrow(o, V, buff=0, color=RED, stroke_width=5),
                          MathTex("u", font_size=30, color=BLUE).next_to(U, RIGHT, buff=0.08), MathTex("v", font_size=30, color=RED).next_to(V, UP, buff=0.08))
        vv = always_redraw(vecs)
        val = DecimalNumber(0, num_decimal_places=2, font_size=34, color=PURPLE)
        upd = lambda m: m.set_value((lambda u, v: u[1] * v[0] - u[0] * v[1])(*uv(k.get_value())))
        upd(val)
        vl = VGroup(MathTex(r"(dp\wedge dq)(u, v) =", font_size=32, color=PURPLE), val).arrange(RIGHT, buff=0.15).next_to(ax, DOWN, buff=0.25)
        expl = Tex(r"$dp\wedge dq$ = signed area of the\\ parallelogram in the $(q,p)$ plane", font_size=32, color=PURPLE).shift(2.8 * RIGHT + 0.6 * DOWN)
        self.say("In the phase plane, d p wedge d q of u and v is exactly the area of the parallelogram they span, with a "
                 "sign that records orientation.", Create(ax), FadeIn(lab), FadeIn(vv), FadeIn(vl), Write(expl))
        val.add_updater(upd)
        self.play(k.animate.set_value(2 * PI), run_time=5, rate_func=smooth)
        val.clear_updaters()
        self.clear(ax, lab, vv, vl, expl, top)
        # d et Stokes
        st = VGroup(Tex(r"the \textbf{exterior derivative} $d$: \ 1-forms $\to$ 2-forms, \ such that", font_size=32),
                    MathTex(r"\oint_{\partial D}\alpha = \int_D d\alpha\qquad(\text{Stokes})", font_size=40, color=GOLD),
                    MathTex(r"d(p\,dq) = dp\wedge dq\ \Rightarrow\ \oint_{\partial D} p\,dq = \text{area}(D)", font_size=36, color=TEAL)
                    ).arrange(DOWN, buff=0.35).to_edge(RIGHT, buff=0.4).shift(1.2 * UP)
        self.say("Last tool: the exterior derivative, d. It turns a one-form into a two-form, and it is designed so that "
                 "Stokes' theorem holds: the integral of alpha around the boundary of a region equals the integral of d "
                 "alpha over the region.", Write(st[:2]))
        self.say("For lambda equals p d q, d lambda is d p wedge d q. So the integral of p d q around a closed loop is the "
                 "area it encloses.", Write(st[2]))
        ax, lab = phase_axes(xr=(-1.8, 1.8), yr=(-1.8, 1.8), w=4.6, h=4.6, xl=r"\tilde q", yl=r"\tilde p")
        ax.shift(3.8 * LEFT + 0.6 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        r = 1.3
        th = ValueTracker(0)
        dot = always_redraw(lambda: Dot(ax.c2p(r * np.sin(th.get_value()), r * np.cos(th.get_value())), color=GOLD, radius=0.09))
        def arc_():
            a = np.linspace(0, max(th.get_value(), 1e-3), 120)
            m = VMobject(stroke_color=GOLD, stroke_width=4)
            m.set_points_as_corners(to_scene(ax, r * np.sin(a), r * np.cos(a)))
            return m
        tr = always_redraw(arc_)
        num = DecimalNumber(0, num_decimal_places=3, font_size=34, color=GOLD)
        num.add_updater(lambda m: m.set_value(r * r * (th.get_value() + 0.5 * np.sin(2 * th.get_value())) / 2))   # ∫ p dq, q = r sin θ, p = r cos θ
        il = VGroup(MathTex(r"\oint p\,dq =", font_size=34, color=GOLD), num).arrange(RIGHT, buff=0.15).next_to(st, DOWN, buff=0.5)
        ar = MathTex(rf"\pi r^2 = {PI * r * r:.3f}\quad\Rightarrow\quad P = \frac{{1}}{{2\pi}}\oint p\,dq", font_size=34, color=TEAL).next_to(il, DOWN, buff=0.35)
        self.add(dot, tr)
        self.say("Check it on the spring. The state goes round a circle of radius r, clockwise, the way states actually "
                 "move. Accumulate p d q along the way.", Create(ax), FadeIn(lab), FadeIn(il))
        self.play(th.animate.set_value(2 * PI), run_time=6, rate_func=linear)
        num.clear_updaters()
        self.say("After one turn: pi r squared, the area of the disk. And divided by two pi, it is exactly the variable P "
                 "of chapter two. The action variable is an area.", Write(ar))
        fin = MathTex(r"\omega := d\lambda = dp\wedge dq,\qquad d\omega = d\,d\lambda = 0", font_size=40, color=GOLD).to_edge(DOWN, buff=0.4)
        self.say("This two-form, d lambda, is the star of the show. It gets a name: omega. And since d of d is always zero, "
                 "d omega is zero.", Write(fin))
        self.clear(ax, lab, dot, tr, il, ar, st, fin)
