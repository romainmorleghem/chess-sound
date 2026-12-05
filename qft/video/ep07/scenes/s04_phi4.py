"""s04 · Théorie φ⁴ : ℒ − λφ⁴/4! ; (∂² + m²)φ = −(λ/3!)φ³ ; potentiel qui n'est plus une parabole ; collision de deux
impulsions (sans masse) : λ = 0 elles se traversent ; λ = 6 elles se déforment et la somme des impulsions isolées
(pointillés) ne décrit plus rien (écart 1.26)."""
from qc import (Narrated, np, VGroup, Line, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw,
                FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption,
                plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e07 import Field, run, mover
from d07 import plot, baseline, frame_at
from manim import linear, DashedVMobject

a0, a1 = mover(-9, 0.8, 1.5, +1)
b0, b1 = mover(9, 0.8, 1.5, -1)
F0 = run(Field(a0 + b0, a1 + b1), 18.0, 5)
F6 = run(Field(a0 + b0, a1 + b1, lam=6.0), 18.0, 5)
S6 = run(Field(a0, a1, lam=6.0), 18.0, 5) + run(Field(b0, b1, lam=6.0), 18.0, 5)


class PhiFour(Narrated):
    def construct(self):
        self.chapter(r"7.4 · The $\phi^4$ theory")
        L = eq(r"\mathcal L = \tfrac12(\partial_\mu\phi)^2 - \tfrac12 m^2\phi^2 - \frac{\lambda}{4!}\phi^4", size=F_EQ, color=GOLD).move_to([2.6, 2.6, 0])
        ax, al = plain_axes((-2, 2), (0, 2.4), 3.6, 2.6, xl=r"\phi", yl=r"U", fs=30)
        VGroup(ax, al).move_to([-4.2, 1.6, 0])
        Ph = np.linspace(-2, 2, 200)
        Up = DashedVMobject(curve(ax, Ph, 0.5 * Ph ** 2, MUTED, 2.5), num_dashes=24)
        U4 = curve(ax, Ph[np.abs(Ph) < 1.75], 0.5 * Ph[np.abs(Ph) < 1.75] ** 2 + Ph[np.abs(Ph) < 1.75] ** 4 / 8, RED, 3.5)
        self.say("How do we make particles interact? The simplest recipe: add a fourth power of the field to the "
                 "potential. The potential is no longer a parabola.", Write(L), Create(ax), FadeIn(al), Create(Up), Create(U4))
        E = eq(r"\big(\partial^2 + m^2\big)\phi = -\frac{\lambda}{3!}\,\phi^3", size=F_EQ).move_to([2.6, 1.2, 0])
        self.say("The equation of motion picks up a phi cubed term: it is no longer linear. Lambda measures the "
                 "strength of the interaction.", Write(E))
        self.play(FadeOut(VGroup(ax, al, Up, U4)), run_time=0.5)
        S = ValueTracker(0.0)
        y0, y1 = -0.9, -2.8
        r0 = always_redraw(lambda: plot(frame_at(F0, S.get_value()), y0, h=0.8, color=TEAL))
        r1 = always_redraw(lambda: plot(frame_at(F6, S.get_value()), y1, h=0.8, color=GOLD))
        sp = always_redraw(lambda: DashedVMobject(plot(frame_at(S6, S.get_value()), y1, h=0.8, color=FG, width=2), num_dashes=90))
        tg = VGroup(MathTex(r"\lambda = 0", font_size=30, color=TEAL).move_to([-5.7, y0 + 0.9, 0]),
                    MathTex(r"\lambda = 6", font_size=30, color=GOLD).move_to([-5.7, y1 + 0.9, 0]))
        self.add(baseline(y0), baseline(y1), r0, r1)
        self.during("Collide two pulses, without and with the interaction. Without it, they pass through each other. "
                    "With it, they distort each other as they meet, and come out changed.", FadeIn(tg),
                    S.animate.set_value(len(F0) - 1), rate_func=linear)
        S.set_value(0)
        self.add(sp)
        lg = caption(r"dashed: what each pulse would do alone", size=F_TXT).move_to([3.6, y1 + 1.0, 0])
        self.during("Dashed, the sum of what each pulse would do on its own. After the collision it no longer describes "
                    "anything: the waves have scattered off each other. Unfortunately, this also makes the theory "
                    "impossible to solve exactly.", FadeIn(lg), S.animate.set_value(len(F0) - 1), rate_func=linear)
        self.clear(hold=0.8)
        self.remove(r0, r1, sp)
