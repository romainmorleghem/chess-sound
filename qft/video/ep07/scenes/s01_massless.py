"""s01 · Champ scalaire sans masse : ℒ = ½(∂_μφ)² = ½φ̇² − ½(∇φ)² ; ∂²φ = 0 ; simulation exacte sur réseau : deux
impulsions se croisent et ressortent intactes (φ = φ_a + φ_b à 1e−14) ; dispersion E = |p| sans gap."""
from qc import (Narrated, np, VGroup, Line, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw,
                FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label,
                caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e07 import Field, run, mover
from d07 import plot, baseline, frame_at
from manim import linear, DashedVMobject

a0, a1 = mover(-9, 0.8, 1.0, +1)
b0, b1 = mover(9, 0.8, 0.7, -1)
FR = run(Field(a0 + b0, a1 + b1), 18.0, 5)
FA = run(Field(a0, a1), 18.0, 5)
FB = run(Field(b0, b1), 18.0, 5)


class Massless(Narrated):
    def construct(self):
        self.chapter("7.1 · A massless scalar field")
        L = eq(r"\mathcal L = \tfrac12\,\partial_\mu\phi\,\partial^\mu\phi = \tfrac12\dot\phi^2 - \tfrac12(\nabla\phi)^2",
               size=F_EQ, color=GOLD, at=2.6)
        self.say("The simplest possible choice: one real field, phi, and the simplest Lorentz invariant made from its "
                 "derivatives. It has the look of kinetic energy, from changes in time, minus potential energy, from "
                 "changes in space.", Write(L), run_time=2.5)
        E = eq(r"\partial_\mu\partial^\mu\phi = \frac{\partial^2\phi}{\partial t^2} - \nabla^2\phi = 0", size=F_EQ, at=1.3)
        self.say("Euler-Lagrange gives the wave equation.", Write(E))
        S = ValueTracker(0.0)
        y = -1.0
        top = always_redraw(lambda: plot(frame_at(FR, S.get_value()), y, h=1.2))
        ga = always_redraw(lambda: plot(frame_at(FA, S.get_value()), y, h=1.2, color=TEAL, width=2, opacity=0.6))
        gb = always_redraw(lambda: plot(frame_at(FB, S.get_value()), y, h=1.2, color=PURPLE, width=2, opacity=0.6))
        self.add(baseline(y), top)
        self.during("Send two pulses towards each other. They travel at the speed of light, meet, and pass straight "
                    "through each other.", S.animate.set_value(len(FR) - 1), rate_func=linear)
        S.set_value(0)
        self.add(ga, gb)
        lg = VGroup(caption(r"teal, purple: each pulse alone", size=F_TXT), caption(r"gold: both together", size=F_TXT, color=GOLD)
                    ).arrange(DOWN, buff=0.12).move_to([3.8, -2.6, 0])
        self.during("Run it again, together with each pulse on its own. The pair is always exactly the sum of the two: "
                    "the waves do not feel each other at all. The particles of this theory never interact.", FadeIn(lg),
                    S.animate.set_value(len(FR) - 1), rate_func=linear)
        self.clear(hold=0.3)
        self.remove(top, ga, gb)
        ax, al = plain_axes((-3, 3), (0, 3.2), 5.0, 3.4, xl=r"p", yl=r"E", fs=32)
        VGroup(ax, al).move_to([-3.0, -0.4, 0])
        P = np.linspace(-3, 3, 200)
        disp = curve(ax, P, np.abs(P), GOLD, 4)
        de = eq(r"\phi \propto \ee^{-\ii(Et - \vb p\cdot\vb x)},\qquad E = |\vb p|", size=F_EQ, color=GOLD).move_to([3.3, 0.6, 0])
        gl = caption(r"no gap: $E \to 0$ as $\boldsymbol p \to 0$", size=F_TXT).next_to(de, DOWN, buff=0.4)
        self.say("Plane waves solve it when the energy equals the size of the momentum. A V-shaped dispersion, with no "
                 "gap at zero momentum: these are massless particles.", Create(ax), FadeIn(al), Create(disp), Write(de),
                 FadeIn(gl))
        self.clear(hold=0.8)
