"""s05 · Symétrie de Lorentz : six charges J^{μνρ} = x^μT^{νρ} − x^νT^{μρ} ; rotations → moment cinétique ; boosts →
le centre d'énergie se déplace à vitesse constante P/E, même à travers la collision (simulation, validé) ; bilan."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from e10 import Lattice, run, mover
from d10 import filled, baseline, at, sx
from manim import linear, LaggedStart

a0, a1 = mover(-12, 1.2, 1.2, +0.6)
b0, b1 = mover(12, 1.0, 1.0, -0.5)
FR = run(Lattice(a0 + b0, a1 + b1, lam=3.0), 24.0, 10)


class Boost(Narrated):
    def construct(self):
        self.chapter("10.5 · Rotations and boosts")
        Q = aligned([(r"Q^{ij}", r"\int \dd^3x\,\big(x^iT^{j0} - x^jT^{i0}\big)"),
                     (r"Q^{0i}", r"\int \dd^3x\,\big(x^0T^{i0} - x^iT^{00}\big)")], size=40, buff=0.35).move_to([0, 2.0, 0])
        self.say("Lorentz symmetry, rotations and boosts, gives six more conserved charges. Three of them are the "
                 "components of angular momentum.", Write(Q[0]))
        self.say("The other three, from boosts, are less familiar. Their conservation says that the centre of energy "
                 "moves in a straight line, at constant speed: the total momentum divided by the total energy.",
                 Write(Q[1]), run_time=2.0)
        self.play(FadeOut(Q), run_time=0.5)
        S = ValueTracker(0)
        ye = -0.6
        T0, Xc0 = FR[0][0], FR[0][5]
        v = FR[0][4] / FR[0][3]

        def draw():
            t, f, H, E, P, Xc = at(FR, S.get_value())
            pred = Xc0 + v * (t - T0)
            return VGroup(filled(H, ye, 1.0, GOLD),
                          Line([sx(Xc), ye - 0.3, 0], [sx(Xc), ye + 2.6, 0], color=RED, stroke_width=4),
                          Dot([sx(pred), ye - 0.45, 0], radius=0.09, color=FG),
                          MathTex(rf"x_{{\text{{centre}}}} = {Xc:+.3f}", font_size=32, color=RED).move_to([-3.2, 2.6, 0]),
                          MathTex(rf"x_0 + \tfrac{{P}}{{E}}\,t = {pred:+.3f}", font_size=32).move_to([3.2, 2.6, 0]))
        D = always_redraw(draw)
        self.add(baseline(ye), D)
        self.during("Here is the same collision. The red line marks the centre of energy, the white dot a point moving "
                    "steadily at speed P over E. Through the whole messy collision, they never part.",
                    S.animate.set_value(len(FR) - 1), rate_func=linear)
        self.clear(hold=0.5)
        self.remove(D)
        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"invariant: same in every frame; conserved: same before and after", FG),
            (r"Noether: continuous symmetry $\Rightarrow$ current $J^\mu_N = \Pi^\mu D\phi - W^\mu$, $\partial_\mu J^\mu_N = 0$", GOLD),
            (r"charge $Q_N = \int \mathrm{d}^3x\,J^0_N$, conserved locally", TEAL),
            (r"spacetime translations: $T^{\mu\nu}$, energy and momentum", BLUE),
            (r"break the symmetry, lose the conservation law", RED),
            (r"Lorentz: angular momentum, and a centre of energy in uniform motion", PURPLE)]]).arrange(DOWN, buff=0.38)
        self.say("Let us take stock. Invariance and conservation are different, but Noether's theorem ties them "
                 "together: every continuous symmetry gives a conserved current and a conserved charge. Shifts in space "
                 "and time give momentum and energy. Break the symmetry, and the conservation law is gone.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6), run_time=7.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
