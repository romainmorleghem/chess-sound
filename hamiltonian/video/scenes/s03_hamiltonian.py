"""s03 · From Lagrange to Hamilton: p = ∂L/∂q̇, H(q, p) = p q̇ − L, theorem + proof; L = ½mq̇² − V; vectors vs 1-forms."""
from hc import Narrated, np, VGroup, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN, LEFT, RIGHT
from manim import FadeIn, FadeOut, Write, Tex, MathTex, SurroundingRectangle, Create, Indicate


class Hamiltonian(Narrated):
    def construct(self):
        self.chapter("3 · From Lagrange to Hamilton")
        rec = VGroup(MathTex(r"L(q,\dot q,t)", r"\ \leadsto\ ", r"\frac{d}{dt}\frac{\partial L}{\partial\dot q} = \frac{\partial L}{\partial q}", font_size=38),
                     MathTex(r"p = \frac{\partial L}{\partial\dot q}", r"\qquad E = p\,\dot q - L", font_size=38)
                     ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).to_edge(UP, buff=1.0).shift(1.5 * LEFT)
        self.say("Where does this come from? Recall part one: a Lagrangian, the Euler-Lagrange equation, the momentum p, "
                 "derivative of L with respect to q dot, and the energy, p q dot minus L.", Write(rec), run_time=3)
        Hdef = MathTex(r"H(q,p,t) = p\,\dot q - L(q,\dot q,t)", r"\quad\text{where } \dot q = \dot q(q,p) \text{ solves } p = \frac{\partial L}{\partial\dot q}",
                       font_size=36).next_to(rec, DOWN, buff=0.55).set_x(0)
        Hdef[0].set_color(GOLD)
        self.say("Hamilton's idea: write the energy as a function of q and p instead of q and q dot, by inverting p "
                 "equals dL by d q dot. The result is the Hamiltonian, H.", Write(Hdef), run_time=3)
        th = VGroup(Tex(r"\textbf{Theorem.} Along every solution of Euler-Lagrange,", font_size=32),
                    MathTex(r"\dot q = \frac{\partial H}{\partial p},\qquad \dot p = -\frac{\partial H}{\partial q},\qquad \frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t}", font_size=40, color=GOLD)
                    ).arrange(DOWN, buff=0.3).next_to(Hdef, DOWN, buff=0.6)
        self.say("Theorem: along every motion, q dot is dH by d p, and p dot is minus dH by d q. Hamilton's equations.", Write(th))
        self.play(FadeOut(VGroup(rec, th)), Hdef.animate.to_edge(UP, buff=1.0), run_time=0.7)
        pr = VGroup(MathTex(r"dH = \dot q\,dp + p\,d\dot q - \frac{\partial L}{\partial q}dq - \frac{\partial L}{\partial\dot q}d\dot q - \frac{\partial L}{\partial t}dt", font_size=36),
                    MathTex(r"dH = \dot q\,dp - \frac{\partial L}{\partial q}dq - \frac{\partial L}{\partial t}dt", font_size=36),
                    MathTex(r"\frac{\partial H}{\partial p} = \dot q,\qquad \frac{\partial H}{\partial q} = -\frac{\partial L}{\partial q} \overset{\text{E-L}}{=} -\frac{d}{dt}\frac{\partial L}{\partial\dot q} = -\dot p", font_size=36, color=GOLD)
                    ).arrange(DOWN, buff=0.45).next_to(Hdef, DOWN, buff=0.6)
        self.say("Proof. Take the differential of H.", Write(pr[0]), run_time=3)
        self.say("The two d q dot terms cancel, precisely because p is dL by d q dot.", Write(pr[1]))
        self.say("Read off the coefficients. dH by dp is q dot, an identity. dH by dq is minus dL by dq, which by "
                 "Euler-Lagrange is minus p dot. Done.", Write(pr[2]))
        self.play(FadeOut(VGroup(pr, Hdef)), run_time=0.6)
        ex = VGroup(MathTex(r"L = \tfrac12 m\dot q^2 - V(q)", r"\ \Rightarrow\ p = m\dot q", r"\ \Rightarrow\ H = \frac{p^2}{2m} + V(q)", font_size=38),
                    MathTex(r"\dot q = \frac pm,\qquad \dot p = -V'(q) = \text{force}", font_size=38, color=GOLD),
                    VGroup(Tex(r"free fall: $V = mgy$", font_size=30, color=TEAL), Tex(r"spring: $V = \tfrac12 kq^2$", font_size=30, color=TEAL),
                           Tex(r"pendulum: $V = -mg\ell\cos\theta$, \ $m\to m\ell^2$", font_size=30, color=TEAL)).arrange(RIGHT, buff=0.6)
                    ).arrange(DOWN, buff=0.45).to_edge(UP, buff=1.1)
        self.say("Example: kinetic minus potential. Then p is m q dot, and H is p squared over two m plus V: kinetic "
                 "plus potential, written with momentum.", Write(ex[0]), run_time=3)
        self.say("Velocity is momentum over mass, and momentum changes by the force: Newton's law, split into two "
                 "first-order equations. Free fall, the spring and the pendulum are all of this form.", Write(ex[1]), FadeIn(ex[2]), run_time=3)
        nd = VGroup(MathTex(r"(q^1,\dots,q^n)", r"\ \text{positions: components of a \emph{vector}}", font_size=32),
                    MathTex(r"(p_1,\dots,p_n)", r"\ \text{momenta: components of a \emph{1-form}}", font_size=32),
                    MathTex(r"H = \sum_i p_i\,\dot q^i - L", font_size=36, color=GOLD)
                    ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(ex, DOWN, buff=0.7)
        nd[0][0].set_color(BLUE); nd[1][0].set_color(RED)
        self.say("With n degrees of freedom, positions get an upper index and momenta a lower one. Not cosmetic: momenta "
                 "are a different kind of object, linear forms. We will see why.", Write(nd), run_time=3.5)
        self.play(FadeOut(VGroup(ex, nd)), run_time=0.6)
