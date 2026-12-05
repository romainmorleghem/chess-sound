"""s05 · Deux champs φ1, φ2 de même masse, U = g(φ1² + φ2²)² ; le champ en chaque point = une flèche dans le plan
(φ1, φ2) ; évolution (réseau) ; rotation interne d'angle θ : énergie inchangée (lue en direct) ; tourner puis évoluer
= évoluer puis tourner (fantômes superposés) : symétrie SO(2), un degré de liberté interne."""
from qc import (Narrated, np, VGroup, Line, Dot, Circle, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, F_EQ, F_TXT, F_NOTE)
from e07 import Field, run, gauss, rotate, X
from d07 import arrows, baseline, frame_at
from manim import linear, smooth

PHI0 = np.stack([gauss(-4, 1.2, 1.2), gauss(3, 0.9, -0.9)], 1)
V0 = np.stack([0 * X, gauss(0, 1.6, 0.6)], 1)
FA = run(Field(PHI0, V0, m=1.0, g=0.3), 12.0, 5)
TH = 0.9
FB = run(Field(rotate(PHI0, TH), rotate(V0, TH), m=1.0, g=0.3), 12.0, 5)


class TwoFields(Narrated):
    def construct(self):
        self.chapter("7.5 · Two scalar fields")
        L = eq(r"\mathcal L = \tfrac12(\partial_\mu\phi_1)^2 + \tfrac12(\partial_\mu\phi_2)^2 - \tfrac12 m^2\big(\phi_1^2 + \phi_2^2\big)"
               r" - g\big(\phi_1^2 + \phi_2^2\big)^2", size=36, color=GOLD, at=2.8)
        self.say("Another way to get interactions: two different fields, phi one and phi two, with the same mass, and a "
                 "potential that couples them through the cross term in phi one squared plus phi two squared, squared.",
                 Write(L), run_time=2.5)
        y = -0.4
        S = ValueTracker(0.0)
        T = ValueTracker(0.0)
        cur = always_redraw(lambda: arrows(rotate(frame_at(FA, S.get_value()), T.get_value()), y))
        key = VGroup(Circle(radius=0.75, color=MUTED, stroke_width=1.5),
                     Arrow(ORIGIN, 0.75 * RIGHT, buff=0, color=TEAL, stroke_width=3),
                     MathTex(r"\phi_1", font_size=26, color=MUTED).move_to(1.05 * RIGHT),
                     MathTex(r"\phi_2", font_size=26, color=MUTED).move_to(1.0 * UP)).move_to([-5.4, -2.6, 0])
        self.add(baseline(y), cur)
        self.say("Picture the pair as a little arrow at every point: phi one along, phi two up.", FadeIn(key))
        self.during("Let it evolve: the arrows swing and twist as the two fields push on each other.",
                    S.animate.set_value(len(FA) - 1), rate_func=linear)

        def energy():
            f = rotate(FA[0], T.get_value()); v = rotate(V0, T.get_value())
            F = Field(f, v, m=1.0, g=0.3)
            return F.energy()
        er = always_redraw(lambda: VGroup(MathTex(rf"\theta = {T.get_value():.2f}", font_size=34),
                                          MathTex(rf"E = {energy():.6f}", font_size=34, color=GREEN)
                                          ).arrange(RIGHT, buff=0.6).move_to([2.6, -2.6, 0]))
        S.set_value(0)
        self.add(er)
        self.during("Now turn every arrow by the same angle theta. The Lagrangian only cares about phi one squared plus "
                    "phi two squared, the length of each arrow, so nothing changes: the energy stays exactly the same.",
                    T.animate.set_value(TH), rate_func=smooth)
        ghost = always_redraw(lambda: arrows(frame_at(FB, S.get_value()), y, ghost=True, color=GOLD))
        self.add(ghost)
        lg = caption(r"thick gold: started rotated, then evolved", size=F_TXT, color=GOLD).move_to([0, 1.6, 0])
        self.during("And the motion respects it. Start from the rotated arrows and let them evolve, in gold: they stay "
                    "glued to the evolved arrows turned by theta. Rotating and evolving commute.", FadeIn(lg),
                    S.animate.set_value(len(FA) - 1), rate_func=linear)
        sym = label(r"symmetry under rotations in the $(\phi_1, \phi_2)$ plane: SO(2)", size=F_TXT + 2, color=GOLD).move_to([0, 1.6, 0])
        self.say("The particles carry an internal dial, an extra degree of freedom, and the physics does not depend on "
                 "where the dial points. This is a symmetry, rotations in a plane, called S O two.", FadeOut(lg), FadeIn(sym))
        self.clear(hold=0.8)
        self.remove(cur, er, ghost)
