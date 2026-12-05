"""s02 · Théorème de Noether : φ → φ + Dφ δλ ; Π^μ = ∂ℒ/∂(∂_μφ) ; sur les solutions δℒ = ∂_μ(Π^μDφ)δλ ; symétrie :
δℒ = ∂_μW^μ δλ ⇒ J^μ_N = Π^μ Dφ − W^μ, ∂_μJ^μ = 0 ; charge Q = ∫d³x J⁰, dQ/dt = 0 ; la recette en 5 étapes."""
from qc import (Narrated, np, VGroup, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD, RED, BLUE, GREEN,
                PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from manim import LaggedStart, RoundedRectangle


class Noether(Narrated):
    def construct(self):
        self.chapter("10.2 · Noether's theorem")
        s1 = eq(r"\phi \to \phi + D\phi\,\delta\lambda", size=F_EQ, at=2.7)
        self.say("Let a symmetry change the field by a small amount: D phi times a tiny parameter delta lambda. For a "
                 "shift along a, D phi is a mu, d mu phi.", Write(s1),
                 speech="Let a symmetry change the field by a small amount: D phi times a tiny parameter delta lambda. "
                        "For a shift along eh, D phi is eh mu, d mu phi.")
        s2 = eq(r"\Pi^\mu = \frac{\partial\mathcal L}{\partial(\partial_\mu\phi)},\qquad"
                r" \delta\mathcal L = \partial_\mu\big(\Pi^\mu D\phi\big)\,\delta\lambda", size=40, at=1.4)
        cap2 = caption(r"(using the equation of motion)", size=F_TXT).next_to(s2, DOWN, buff=0.15)
        self.say("Define the momentum density, pi mu. Then, whenever the field obeys its equation of motion, the change "
                 "in the Lagrangian density is a total derivative.", Write(s2), FadeIn(cap2), run_time=2.0)
        s3 = eq(r"\text{symmetry:}\quad \delta\mathcal L = \partial_\mu W^\mu\,\delta\lambda", size=40, at=-0.1)
        self.say("A symmetry means the action does not change. The density may still change, but only by a total "
                 "derivative of something, W mu, which integrates away.", Write(s3))
        J = eq(r"J^\mu_N = \Pi^\mu D\phi - W^\mu,\qquad \partial_\mu J^\mu_N = 0", size=48, color=GOLD, at=-1.6)
        self.say("Subtract the two, and out comes a current, the Noether current, whose four-divergence vanishes.",
                 Write(J))
        self.play(Create(keybox(J)), run_time=0.6)
        self.clear(hold=0.3)
        Q = aligned([(r"Q_N", r"\int \dd^3x\; J^0_N"),
                     (r"\frac{\dd Q_N}{\dd t}", r"-\int \dd^3x\;\nabla\cdot\vb J_N = -\oint \dd\vb A\cdot\vb J_N = 0")],
                    size=F_EQ, buff=0.4).move_to([0, 1.6, 0])
        self.say("Integrate its time component over all of space: that is the Noether charge. Its rate of change is the "
                 "flux of the current through a surface far away, which is zero. The charge is conserved.", Write(Q),
                 run_time=2.5)
        steps = [r"I.\ \ find $D\phi = \partial\phi/\partial\lambda$", r"II.\ \ find $\Pi^\mu = \partial\mathcal L/\partial(\partial_\mu\phi)$",
                 r"III.\ \ find $W^\mu$ from $D\mathcal L = \partial_\mu W^\mu$", r"IV.\ \ write $J^\mu_N = \Pi^\mu D\phi - W^\mu$",
                 r"V.\ \ integrate $Q_N = \int \mathrm{d}^3x\, J^0_N$"]
        rec = VGroup(*[Tex(s, font_size=F_TXT, color=FG) for s in steps]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        box = RoundedRectangle(width=rec.width + 0.8, height=rec.height + 0.6, corner_radius=0.2, color=GOLD, stroke_width=2)
        VGroup(box, rec).move_to([0, -1.6, 0])
        rec.move_to(box)
        self.say("So here is a recipe that works for every continuous symmetry, in five steps.", Create(box),
                 LaggedStart(*[FadeIn(r) for r in rec], lag_ratio=0.3), run_time=3.0)
        self.clear(hold=0.8)
