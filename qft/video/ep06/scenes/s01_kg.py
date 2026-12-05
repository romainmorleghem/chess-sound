"""s01 · La même recette en relativité : E = √(p² + m²) → racine carrée d'un opérateur ; on élève au carré :
(∂² + m²)φ = 0 ; ondes planes : E = ±√(p² + m²) ; deux branches, écart 2m, parabole de Schrödinger m + p²/2m tangente à la
branche du haut ; la branche du bas n'a pas de fond ; phaseurs tournant dans les deux sens."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e06 import E_of
from s00_hook import phasor_row
from manim import linear, LaggedStart, DashedVMobject, DoubleArrow


class KleinGordon(Narrated):
    def construct(self):
        self.chapter("6.1 · Squaring the energy")
        rel = eq(r"E = \sqrt{\vb p^2 c^2 + m^2c^4}", size=F_EQ + 4, at=2.5)
        self.say("Now try the same trick with Einstein's energy, the square root of p squared c squared plus m squared c "
                 "to the fourth.", Write(rel))
        bad = eq(r"\ii\hbar\frac{\partial\phi}{\partial t} = \sqrt{-\hbar^2c^2\nabla^2 + m^2c^4}\;\phi", size=F_EQ, at=1.0)
        prob = caption(r"the square root of a derivative? and time and space treated differently", size=F_TXT, color=RED)
        prob.next_to(bad, DOWN, buff=0.3)
        self.say("You get the square root of a differential operator, a strange beast. And one time derivative against "
                 "two space derivatives: hardly the even-handed treatment relativity demands.", Write(bad), FadeIn(prob))
        sq = eq(r"-\hbar^2\frac{\partial^2\phi}{\partial t^2} = \big(-\hbar^2c^2\nabla^2 + m^2c^4\big)\,\phi", size=F_EQ, at=-0.8)
        self.say("So side-step the problem: square the energy first, then substitute.", Write(sq))
        kg = eq(r"\big(\partial^2 + m^2\big)\,\phi = 0", size=64, color=GOLD, at=-2.5)
        self.say("In natural units, this is the Klein-Gordon equation, the same equation we met as a field equation. "
                 "It treats space and time on an equal footing.", Write(kg))
        self.play(Create(keybox(kg)), run_time=0.6)
        self.clear(hold=0.3)

        # ---------- dispersion à deux branches
        ax, al = plain_axes((-3.2, 3.2), (-3.6, 3.6), 6.0, 5.6, xl="p", yl="E", fs=32)
        VGroup(ax, al).move_to([-2.6, -0.4, 0])
        P = np.linspace(-3.2, 3.2, 300)
        up = curve(ax, P, E_of(P), GOLD, 4)
        dn = curve(ax, P, -E_of(P), RED, 4)
        sch = DashedVMobject(curve(ax, P[np.abs(P) < 2.3], 1 + P[np.abs(P) < 2.3] ** 2 / 2, FG, 2), num_dashes=30)
        de = eq(r"E = \pm\sqrt{\vb p^2 + m^2}", size=F_EQ, color=GOLD).move_to([3.6, 2.5, 0])
        self.say("Try a plane wave. It works, provided E squared equals p squared plus m squared. But taking the square "
                 "root, the energy can be positive, or negative.", Create(ax), FadeIn(al), Write(de), Create(up), Create(dn),
                 run_time=2.0)
        sl = MathTex(r"m + \frac{p^2}{2m}", font_size=32, color=FG).next_to(ax.c2p(2.0, 3.0), RIGHT, buff=0.1)
        self.say("The upper branch is what we expect: at low momentum it hugs Schrödinger's parabola, dashed, shifted "
                 "up by the rest energy m.", Create(sch), FadeIn(sl))
        gap = DoubleArrow(ax.c2p(0.25, -1), ax.c2p(0.25, 1), buff=0, color=FG, stroke_width=3, max_tip_length_to_length_ratio=0.12)
        gl = MathTex(r"2m", font_size=32).next_to(gap, RIGHT, buff=0.1)
        nb = VGroup(label(r"negative energies:", size=F_TXT, color=RED), label(r"no floor!", size=F_TXT, color=RED)).arrange(DOWN, buff=0.12)
        nb.move_to([3.6, -2.4, 0])
        self.say("The lower branch is the trouble. It has no bottom: a particle could keep falling to ever more negative "
                 "energies, giving off energy forever. Nothing would be stable.", Create(gap), FadeIn(gl), FadeIn(nb))
        T = ValueTracker(0.0)
        xs = np.linspace(1.0, 6.0, 11)
        rows = always_redraw(lambda: VGroup(phasor_row(xs, -1.4 * T.get_value() + xs, 1.0, color=GOLD),
                                            phasor_row(xs, +1.4 * T.get_value() + xs, -0.6, color=RED)))
        rl = VGroup(MathTex(r"E > 0", font_size=32, color=GOLD).move_to([3.6, 1.55, 0]),
                    MathTex(r"E < 0", font_size=32, color=RED).move_to([3.6, -0.05, 0]))
        self.add(rows)
        self.during("In the language of phases: positive energy turns one way, negative energy turns the other way.",
                    FadeIn(rl), T.animate.set_value(6.0), rate_func=linear)
        self.clear(hold=0.6)
        self.remove(rows)
