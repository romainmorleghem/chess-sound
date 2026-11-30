"""s12 · Why the flow preserves ω: transported parallelogram (numerical), pull-back, Lie derivative, Cartan, proof;
corollaries (Liouville in any dimension, energy); symplectic is more than volume: Gromov's non-squeezing."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Arrow, Line, VMobject, Circle, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, UP, DOWN, LEFT, RIGHT, PI, phase_axes, to_scene, level_curves, flow, sample)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, always_redraw, linear, Polygon, DecimalNumber, Rectangle, Ellipse


class Flow(Narrated):
    def construct(self):
        self.chapter("12 · Why the flow preserves $\\omega$")
        ax, lab = phase_axes(w=6.8, h=4.6)
        ax.shift(2.8 * LEFT + 0.6 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        lev = level_curves(ax, [-0.9, -0.6, -0.2, 0.3, 0.7, 1.0, 1.4], opacity=0.3)
        eps, k = 1e-4, 0.35
        x0 = np.array([1.3, 0.2]); u0 = np.array([1.0, 0.0]); v0 = np.array([0.3, 1.0])
        th0 = np.array([x0[0], x0[0] + eps * u0[0], x0[0] + eps * v0[0]]); p0 = np.array([x0[1], x0[1] + eps * u0[1], x0[1] + eps * v0[1]])
        T, TH, P = flow(th0, p0, 40, n=6000)
        s = self.clock(0.35)
        def state():
            a, b = sample(T, TH, s.get_value()), sample(T, P, s.get_value())
            u = np.array([a[1] - a[0], b[1] - b[0]]) / eps; v = np.array([a[2] - a[0], b[2] - b[0]]) / eps
            return np.array([a[0], b[0]]), u, v
        def para():
            x, u, v = state()
            o = to_scene(ax, *x)[0]; U = to_scene(ax, *(x + k * u))[0]; V = to_scene(ax, *(x + k * v))[0]; W_ = to_scene(ax, *(x + k * (u + v)))[0]
            return VGroup(Polygon(o, U, W_, V, stroke_width=0, fill_color=PURPLE, fill_opacity=0.45),
                          Arrow(o, U, buff=0, color=BLUE, stroke_width=4, max_tip_length_to_length_ratio=0.2),
                          Arrow(o, V, buff=0, color=RED, stroke_width=4, max_tip_length_to_length_ratio=0.2), Dot(o, color=GOLD, radius=0.07))
        pg = always_redraw(para)
        num = DecimalNumber(1.0, num_decimal_places=4, font_size=34, color=PURPLE)
        num.add_updater(lambda m: m.set_value((lambda x, u, v: (u[1] * v[0] - u[0] * v[1]) / (u0[1] * v0[0] - u0[0] * v0[1]))(*state())))
        side = VGroup(Tex(r"two small vectors $u, v$ carried by the flow:", font_size=30),
                      MathTex(r"u_t = D\varphi_t(u),\quad v_t = D\varphi_t(v)", font_size=34),
                      VGroup(MathTex(r"\omega(u_t, v_t)\,/\,\omega(u, v) =", font_size=32, color=PURPLE), num).arrange(RIGHT, buff=0.15)
                      ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(RIGHT, buff=0.35).shift(0.8 * UP)
        self.say("In chapter five, the flow preserved areas of whole regions. Now look at something finer. Take a state, "
                 "and two tiny displacement vectors attached to it. Let everything flow.", Create(ax), FadeIn(lab), FadeIn(lev), FadeIn(pg), Write(side[:2]))
        self.say("The parallelogram is dragged along, sheared and turned. But omega of the two transported vectors, its "
                 "symplectic area, stays exactly the same, as the computation on the right shows.", FadeIn(side[2]))
        self.wait(3.0)
        num.clear_updaters()
        self.clear(ax, lab, lev, pg, side)
        thm = VGroup(Tex(r"\textbf{Theorem.} The flow $\varphi_t$ of $X_H$ preserves $\omega$:", font_size=34, color=RED),
                     MathTex(r"\varphi_t^*\omega = \omega,\qquad\text{i.e.}\quad \omega\big(D\varphi_t\,u,\, D\varphi_t\,v\big) = \omega(u, v)", font_size=38, color=RED)
                     ).arrange(DOWN, buff=0.3).to_edge(UP, buff=0.9)
        self.say("That is the central theorem of the subject. In symbols: the pull-back of omega by the flow is omega. "
                 "Pull-back just means: transport the vectors first, then measure.", Write(thm))
        tools = VGroup(MathTex(r"\frac{d}{dt}\,\varphi_t^*\omega = \varphi_t^*\big(\mathcal L_{X_H}\omega\big)", font_size=36),
                       Tex(r"Lie derivative $\mathcal L_X$: rate of change of a form along the flow of $X$", font_size=30, color=MUTED),
                       MathTex(r"\mathcal L_X\omega = d\big(\iota_X\omega\big) + \iota_X\big(d\omega\big)\qquad(\text{Cartan})", font_size=36, color=TEAL),
                       Tex(r"$\iota_X\omega = \omega(X, \cdot\,)$: plug $X$ into the first slot", font_size=30, color=MUTED)
                       ).arrange(DOWN, buff=0.3).next_to(thm, DOWN, buff=0.5)
        self.say("To prove it, we need the rate of change of a form along a flow. It has a name, the Lie derivative, and "
                 "the time derivative of the transported omega is the transported Lie derivative.", Write(tools[:2]))
        self.say("There is a famous formula to compute it, Cartan's magic formula: d of the contraction, plus the "
                 "contraction of d. Contracting means plugging X into the first slot of the form.", Write(tools[2:]))
        self.clear(tools)
        pr = VGroup(MathTex(r"\iota_{X_H}\omega = \omega(X_H, \cdot\,) = -\,\omega(\,\cdot\,, J(dH)) = -\,dH", font_size=38),
                    MathTex(r"\mathcal L_{X_H}\omega = d(-dH) + \iota_{X_H}(0) = 0 - 0 = 0", font_size=40, color=GOLD),
                    Tex(r"the two ingredients: \ $\omega$ is closed, \ and $X_H$ comes from a function", font_size=30, color=MUTED)
                    ).arrange(DOWN, buff=0.45).next_to(thm, DOWN, buff=0.6)
        self.say("Now the proof is three lines. Plug X H into omega: by antisymmetry and by the definition of J, you get "
                 "minus d H.", Write(pr[0]))
        self.say("So the first term of Cartan's formula is minus d of d H, which is zero, since d of d is always zero. "
                 "The second term vanishes because omega is closed.", Write(pr[1]))
        self.say("Look at what was used: omega is closed, and the vector field comes from a function. Nothing else.", Write(pr[2]))
        self.clear(pr, thm)
        cor = VGroup(Tex(r"\textbf{Corollaries}", font_size=36),
                     MathTex(r"\varphi_t^*\Big(\frac{\omega^n}{n!}\Big) = \frac{\omega^n}{n!}\quad\Rightarrow\quad\text{Liouville in any dimension}", font_size=36, color=TEAL),
                     MathTex(r"\frac{dH}{dt} = dH(X_H) = \omega(X_H, X_H) = 0", font_size=36, color=TEAL)
                     ).arrange(DOWN, buff=0.45).to_edge(UP, buff=1.0)
        self.say("Two corollaries. Omega wedged with itself n times is a volume form on phase space; since the flow "
                 "preserves omega, it preserves volume. That is Liouville's theorem, in any dimension.", Write(cor[:2]))
        self.say("And energy is conserved, by antisymmetry, as we saw.", Write(cor[2]))
        self.clear(cor)
        gr = VGroup(Tex(r"preserving $\omega$ is \emph{much} stronger than preserving volume", font_size=34),
                    Tex(r"\textbf{Gromov's non-squeezing theorem (1985):} a ball of radius $R$ can be sent into the cylinder"
                        r" $\{q_1^2 + p_1^2 < r^2\}$ by a symplectic map only if $R\le r$.", font_size=30, color=GOLD)
                    ).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.9)
        for m_ in gr:
            m_.scale_to_fit_width(min(m_.width, 12.6))
        ball_ = Circle(radius=1.4, color=TEAL, fill_opacity=0.3).shift(4.0 * LEFT + 1.4 * DOWN)
        bl = MathTex("B(R)", font_size=30, color=TEAL).move_to(ball_)
        cyl = VGroup(Line([-1.2, -0.4, 0], [5.6, -0.4, 0], color=FG), Line([-1.2, -2.4, 0], [5.6, -2.4, 0], color=FG))
        cl = MathTex(r"q_1^2 + p_1^2 < r^2", font_size=30).next_to(cyl, DOWN, buff=0.2)
        squash = Ellipse(width=5.2, height=0.9, color=RED, fill_opacity=0.3).move_to([2.2, -1.4, 0])
        sl = Tex(r"same volume, but forbidden", font_size=26, color=RED).next_to(squash, UP, buff=0.25)
        self.say("And preserving omega is much stronger than preserving volume. Gromov proved in 1985 that a symplectic map "
                 "cannot squeeze a ball through a cylinder of smaller radius, if the cylinder is taken in a position and "
                 "momentum plane.", Write(gr), FadeIn(ball_), FadeIn(bl), Create(cyl), FadeIn(cl))
        self.say("A volume-preserving map could easily flatten the ball and push it through. A Hamiltonian flow never can. "
                 "This is the start of symplectic topology, a whole modern field born from mechanics.", FadeIn(squash), FadeIn(sl))
        self.clear(gr, ball_, bl, cyl, cl, squash, sl)
