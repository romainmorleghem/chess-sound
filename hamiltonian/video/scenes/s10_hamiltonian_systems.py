"""s10 · Hamiltonian systems intrinsically: X_H = J(dH); Legendre map τ_L; flows preserve ω (Cartan); dH(X_H) = 0; Liouville in any dimension."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Arrow, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN, LEFT,
                RIGHT, PI, phase_axes, to_scene, level_curves)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, LaggedStart, SurroundingRectangle


class HamiltonianSystems(Narrated):
    def construct(self):
        self.chapter("10 · Hamiltonian systems, intrinsically")
        dfn = VGroup(Tex(r"\textbf{Definition.} A \textbf{Hamiltonian system} is a pair $(M, H)$, \ $H : T^*M\to\mathbb R$ smooth.", font_size=29),
                     MathTex(r"X_H = J(dH)", font_size=42, color=GOLD),
                     MathTex(r"J(dH) = \frac{\partial H}{\partial q}J(dq) + \frac{\partial H}{\partial p}J(dp) = \frac{\partial H}{\partial p}\frac{\partial}{\partial q} - \frac{\partial H}{\partial q}\frac{\partial}{\partial p}", font_size=34)
                     ).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.9)
        self.say("Now, with no coordinates at all: a Hamiltonian system is a manifold M and a smooth function H on T star M.", Write(dfn[0]))
        self.say("Its differential d H is a one-form; the symplectic form turns it into a vector field, X H, the "
                 "Hamiltonian vector field.", Write(dfn[1]))
        self.say("Expand it with the two values of J we just computed.", Write(dfn[2]))
        ax, lab = phase_axes(w=5.0, h=2.9)
        ax.shift(3.6 * LEFT + 2.2 * DOWN); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        lev = level_curves(ax, [-0.6, 0.3, 1.0, 1.6], opacity=0.35)
        field = VGroup()
        for th in np.linspace(-2.8, 2.8, 11):
            for p in np.linspace(-2.2, 2.2, 7):
                v = np.array([p, -np.sin(th)]); n = np.hypot(*v) + 1e-9
                field.add(Arrow(to_scene(ax, th, p)[0], to_scene(ax, th + 0.35 * v[0] / n, p + 0.35 * v[1] / n)[0], buff=0,
                                color=BLUE, stroke_width=2.5, max_tip_length_to_length_ratio=0.35))
        fl = VGroup(MathTex(r"\dot q = \frac{\partial H}{\partial p},\qquad \dot p = -\frac{\partial H}{\partial q}", font_size=38, color=GOLD),
                    Tex(r"integral curves of $X_H$ \;=\; Hamilton's equations", font_size=28, color=MUTED)).arrange(DOWN, buff=0.25).shift(3.2 * RIGHT + 2.1 * DOWN)
        self.say("Its integral curves are the solutions of Hamilton's equations. The arrows on the pendulum's phase space "
                 "were J of d H all along: the gradient of energy, turned by omega.",
                 Create(ax), FadeIn(lab), FadeIn(lev), LaggedStart(*[Create(a) for a in field], lag_ratio=0.01), Write(fl), run_time=4)
        self.play(FadeOut(VGroup(dfn, ax, lab, lev, field, fl)), run_time=0.6)
        leg = VGroup(Tex(r"From $(M, L)$: the \textbf{Legendre map} (fibre derivative)", font_size=32),
                     MathTex(r"\tau_L : TM\to T^*M,\qquad (q,\dot q)\mapsto\Big(q,\ \frac{\partial L}{\partial\dot q}\Big),\qquad \tau_L^*\lambda = \frac{\partial L}{\partial\dot q^i}\,dq^i", font_size=34),
                     Tex(r"$L$ \textbf{non-degenerate}: $\Big(\dfrac{\partial^2 L}{\partial\dot q^i\partial\dot q^j}\Big)$ invertible $\Rightarrow$ $\tau_L$ local diffeomorphism", font_size=30),
                     MathTex(r"H\circ\tau_L = E = \dot q^i\frac{\partial L}{\partial\dot q^i} - L", font_size=38, color=GOLD),
                     MathTex(r"\text{pendulum: } \tau_L(\theta,\dot\theta) = (\theta,\ m\ell^2\dot\theta)", font_size=32, color=TEAL)
                     ).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.9)
        self.say("The bridge from part one: a Lagrangian gives a map from T M to T star M, replacing each velocity by the "
                 "momentum it produces.", Write(leg[:2]), run_time=3)
        self.say("If the Hessian of L in the velocities is invertible, this Legendre map is a local diffeomorphism, and H "
                 "is the energy carried over. For the pendulum, it just stretches the velocity axis.", Write(leg[2:]), run_time=4)
        self.play(FadeOut(leg), run_time=0.6)
        th = VGroup(Tex(r"\textbf{Theorem.} The flow $\varphi_t$ of $X_H$ preserves $\omega$: \ $\varphi_t^*\omega = \omega$.", font_size=34, color=RED),
                    MathTex(r"\frac{d}{dt}\varphi_t^*\omega = \varphi_t^*\,\mathcal L_{X_H}\omega,\qquad \mathcal L_X\omega = d(\iota_X\omega) + \iota_X(d\omega)", font_size=34),
                    MathTex(r"\iota_{X_H}\omega = \omega(X_H,\cdot\,) = -\,\omega(\,\cdot\,, J(dH)) = -dH", font_size=34),
                    MathTex(r"\mathcal L_{X_H}\omega = -\,d\,dH + \iota_{X_H}0 = 0", font_size=38, color=GOLD)
                    ).arrange(DOWN, buff=0.4).to_edge(UP, buff=0.9)
        self.say("Now the central theorem: the Hamiltonian flow preserves the symplectic form itself.", Write(th[0]))
        self.say("Proof. The rate of change of omega along the flow is its Lie derivative, and Cartan's formula says: d "
                 "of the contraction, plus the contraction of d omega.", Write(th[1]), run_time=3)
        self.say("By definition of J, contracting omega with X H gives minus d H.", Write(th[2]))
        self.say("So the first term is minus d d H, zero, and the second vanishes because omega is closed.", Write(th[3]), run_time=3)
        cor = VGroup(MathTex(r"\Rightarrow\ \varphi_t^*\Big(\frac{\omega^n}{n!}\Big) = \frac{\omega^n}{n!}\ \ (\text{Liouville, any } n)", font_size=34, color=TEAL),
                     MathTex(r"\frac{dH}{dt} = dH(X_H) = \omega(X_H, X_H) = 0\ \ (\text{energy, by antisymmetry})", font_size=34, color=TEAL)
                     ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(th, DOWN, buff=0.5)
        self.say("Two corollaries. The volume form, omega to the n over n factorial, is preserved: Liouville's theorem in "
                 "any dimension. And energy is conserved because omega of a vector with itself is zero. Conservation of "
                 "energy is antisymmetry.", Write(cor), run_time=4)
        self.play(FadeOut(VGroup(th, cor)), run_time=0.6)
