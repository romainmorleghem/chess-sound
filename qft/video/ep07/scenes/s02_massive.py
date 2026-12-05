"""s02 · Champ massif : on ajoute U(φ) = ½m²φ² (le coût d'avoir du champ) ; Klein–Gordon ; dispersion avec gap m ;
même bosse lâchée au repos : sans masse elle se scinde proprement en deux ; avec masse elle laisse au centre un
sillage qui oscille à la fréquence m (simulation sur réseau)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e07 import Field, run, gauss
from d07 import plot, baseline, frame_at
from manim import linear, DashedVMobject, DoubleArrow

F0 = run(Field(gauss(0, 1.0, 1.2), 0 * gauss(0), m=0.0), 14.0, 5)
F1 = run(Field(gauss(0, 1.0, 1.2), 0 * gauss(0), m=1.0), 14.0, 5)


class Massive(Narrated):
    def construct(self):
        self.chapter("7.2 · A massive scalar field")
        L = eq(r"\mathcal L = \tfrac12(\partial_\mu\phi)^2 - \tfrac12 m^2\phi^2", size=F_EQ + 4, color=GOLD).move_to([2.8, 2.4, 0])
        ax, al = plain_axes((-2, 2), (0, 2.2), 3.6, 2.6, xl=r"\phi", yl=r"U", fs=30)
        VGroup(ax, al).move_to([-4.0, 1.4, 0])
        Ph = np.linspace(-2, 2, 200)
        U = curve(ax, Ph, 0.5 * Ph ** 2, RED, 3.5)
        self.say("Now let the Lagrangian depend on the field itself, not only on its changes. Add a potential energy U "
                 "of phi: the cost of having any field at all. The simplest choice is a parabola, one half m squared phi "
                 "squared.", Create(ax), FadeIn(al), Create(U), Write(L), run_time=2.5)
        kg = eq(r"\big(\partial^2 + m^2\big)\phi = 0,\qquad E = \sqrt{\vb p^2 + m^2}", size=40).move_to([2.8, 1.0, 0])
        self.say("The equation of motion is the Klein-Gordon equation, and the dispersion now has a gap: even at rest, "
                 "a wave costs energy m. The parameter m is the mass of the particle.", Write(kg))
        self.play(FadeOut(VGroup(ax, al, U)), run_time=0.4)
        S = ValueTracker(0.0)
        y0, y1 = -0.6, -2.6
        r0 = always_redraw(lambda: plot(frame_at(F0, S.get_value()), y0, h=1.0, color=TEAL))
        r1 = always_redraw(lambda: plot(frame_at(F1, S.get_value()), y1, h=1.0, color=GOLD))
        tags = VGroup(MathTex(r"m = 0", font_size=32, color=TEAL).move_to([-5.6, y0 + 0.7, 0]),
                      MathTex(r"m = 1", font_size=32, color=GOLD).move_to([-5.6, y1 + 0.7, 0]))
        self.add(baseline(y0), baseline(y1), r0, r1)
        self.say("Release the same bump of field, at rest, in both theories.", FadeIn(tags))
        self.during("Without mass, it splits into two pulses racing away at the speed of light, and leaves nothing "
                    "behind. With mass, the pieces are slower and spread out, and the centre keeps ringing, at a "
                    "frequency set by the mass.", S.animate.set_value(len(F0) - 1), rate_func=linear)
        self.clear(hold=0.8)
        self.remove(r0, r1)
