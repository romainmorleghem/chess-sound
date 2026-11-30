"""s11 · Hamiltonian systems intrinsically: (M, H), X_H = J(dH) in coordinates; the Legendre map τ_L, H∘τ_L = E."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Arrow, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN, LEFT,
                RIGHT, PI, phase_axes, to_scene, level_curves)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, LaggedStart


class HamiltonianSystems(Narrated):
    def construct(self):
        self.chapter("11 · Hamiltonian systems, intrinsically")
        dfn = VGroup(Tex(r"\textbf{Definition.} A \textbf{Hamiltonian system} is a pair $(M, H)$, with $H : T^*M\to\mathbb R$ smooth.", font_size=30),
                     MathTex(r"X_H = J(dH)", font_size=44, color=GOLD),
                     MathTex(r"X_H = \frac{\partial H}{\partial q}J(dq) + \frac{\partial H}{\partial p}J(dp) = \frac{\partial H}{\partial p}\frac{\partial}{\partial q} - \frac{\partial H}{\partial q}\frac{\partial}{\partial p}", font_size=34)
                     ).arrange(DOWN, buff=0.4).to_edge(UP, buff=0.9)
        self.say("We can now say what a Hamiltonian system is, without choosing any coordinates: a configuration manifold "
                 "M, and a smooth function H on its cotangent bundle.", Write(dfn[0]))
        self.say("The differential d H is a one-form, and the symplectic form turns it into a vector field: X H, the "
                 "Hamiltonian vector field of H.", Write(dfn[1]))
        self.say("To see that nothing has changed, expand it in coordinates, using J of d q and J of d p.", Write(dfn[2]))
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
                    Tex(r"integral curves of $X_H$ \;=\; solutions of Hamilton's equations", font_size=28, color=MUTED)).arrange(DOWN, buff=0.25).shift(3.2 * RIGHT + 2.1 * DOWN)
        self.say("Its components are d H by d p along q, and minus d H by d q along p. So following this vector field is "
                 "exactly solving Hamilton's equations.", Create(ax), FadeIn(lab), FadeIn(lev),
                 LaggedStart(*[Create(a) for a in field], lag_ratio=0.01), Write(fl), run_time=2.5)
        self.say("The definition is short, and every word in it is intrinsic: a manifold, a function, a canonical two-form. "
                 "That is why Hamiltonian mechanics works in any coordinates, on any phase space.")
        self.clear(dfn, ax, lab, lev, field, fl)
        leg = VGroup(Tex(r"From $(M, L)$: the \textbf{Legendre map} (fibre derivative)", font_size=32),
                     MathTex(r"\tau_L : TM\to T^*M,\qquad (q,\dot q)\mapsto\Big(q,\ \frac{\partial L}{\partial\dot q}\Big)", font_size=36),
                     MathTex(r"\tau_L^*\lambda = \frac{\partial L}{\partial\dot q^i}\,dq^i", font_size=36),
                     Tex(r"$L$ \textbf{non-degenerate}: $\Big(\dfrac{\partial^2 L}{\partial\dot q^i\partial\dot q^j}\Big)$ invertible $\Rightarrow$ $\tau_L$ is a local diffeomorphism", font_size=30),
                     MathTex(r"H\circ\tau_L = E = \dot q^i\frac{\partial L}{\partial\dot q^i} - L", font_size=40, color=GOLD),
                     MathTex(r"\text{pendulum: } \tau_L(\theta,\dot\theta) = (\theta,\ m\ell^2\dot\theta)", font_size=32, color=TEAL)
                     ).arrange(DOWN, buff=0.32).to_edge(UP, buff=0.85)
        self.say("And here is the bridge from part one, made precise. A Lagrangian gives a map from the tangent bundle to "
                 "the cotangent bundle: keep the position, and replace each velocity by the momentum it produces.", Write(leg[:2]))
        self.say("This is the Legendre transform of chapter four, seen geometrically. It carries the tautological form back "
                 "to d L by d q dot, d q.", Write(leg[2]))
        self.say("If the Hessian of L in the velocities is invertible, the Legendre map is a local diffeomorphism, and the "
                 "Hamiltonian is simply the energy, transported to phase space.", Write(leg[3:5]))
        self.say("For the pendulum, it just stretches the velocity axis by m l squared: the cylinder of velocities becomes "
                 "the cylinder of momenta.", Write(leg[5]))
        self.clear(leg)
