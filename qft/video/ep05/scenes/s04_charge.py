"""s04 · Charge dans un champ électromagnétique : L = −mc²/γ + qA·v − qV ; impulsion canonique p = γmv + qA ≠ γmv ;
B = ∇×A, E = −∂A/∂t − ∇V. Orbite cyclotron relativiste (v = 0.6, intégrée par RK4, rayon γmv/qB = 0.75) ; à chaque
instant : γmv (or) et p = γmv + qA (violet) pour A = ½B×r (origine au centre) : p = ½γmv."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from e05 import cyclotron
from manim import linear, LaggedStart, Circle

V0 = 0.6
G = 1 / np.sqrt(1 - V0 * V0)
R = G * V0                                    # q = B = m = 1
SC = 2.3
O = np.array([-3.4, -0.4, 0])                 # centre de l'orbite à l'écran
PATH = cyclotron(V0, T=4 * np.pi / (1 / G), n=8000)


def P(x, y):
    """Coordonnées physiques (départ en (0,0), centre en (0, −R)) → écran (centre en O)."""
    return O + SC * np.array([x, y + R, 0])


class Charge(Narrated):
    def construct(self):
        self.chapter("5.4 · A charge in a field")
        L = eq(r"L = -\frac{mc^2}{\gamma} + q\,\vb A\cdot\vb v - qV", size=F_EQ, color=GOLD).move_to([3.4, 2.6, 0])
        self.say("Give the particle an electric charge q, and let it move through an electromagnetic field, described "
                 "by a scalar potential V and a vector potential, bold eh.", Write(L))
        fl = aligned([(r"\vb B", r"\nabla\times\vb A"), (r"\vb E", r"-\frac{\partial\vb A}{\partial t} - \nabla V")],
                     size=36, buff=0.25).next_to(L, DOWN, buff=0.4)
        self.say("The familiar fields are derivatives of these potentials.", FadeIn(fl))
        dots = VGroup(*[VGroup(Circle(radius=0.07, color=MUTED, stroke_width=1.2), Dot(radius=0.02, color=MUTED))
                        .move_to(O + np.array([x, y, 0])) for x in np.arange(-2.8, 2.9, 0.8) for y in np.arange(-2.8, 2.9, 0.8)])
        bl = MathTex(r"\vb B \text{ out of the screen}", font_size=28, color=MUTED).next_to(dots, UP, buff=0.1)
        T = ValueTracker(0.0)
        n = len(PATH) - 1
        Ttot = 4 * np.pi * G

        def state():
            k = min(n, int(T.get_value() / Ttot * n))
            return PATH[k]

        orbit = always_redraw(lambda: Dot(P(*state()[:2]), radius=0.13, color=FG))
        trail = always_redraw(lambda: VGroup(*[Line(P(*PATH[i][:2]), P(*PATH[i + 40][:2]), color=TEAL, stroke_width=2.5)
                                               for i in range(0, max(0, min(n, int(T.get_value() / Ttot * n)) - 40), 40)]))
        self.add(trail, orbit)
        self.during("In a uniform magnetic field, the charge goes round in a circle, a little faster or slower "
                    "depending on its energy. Its radius is gamma m v over q B.", FadeIn(dots), FadeIn(bl),
                    T.animate.set_value(Ttot / 2), rate_func=linear)
        p = eq(r"\vb p = \frac{\partial L}{\partial\vb v} = \gamma m\vb v + q\vb A", size=F_EQ, color=PURPLE).move_to([3.4, -0.6, 0])
        self.say("Now compute the canonical momentum from this Lagrangian. Surprise: it is not just gamma m v. It "
                 "picks up an extra piece, q times eh.", Write(p))

        def arrows():
            x, y, vx, vy = state()
            c = P(x, y)
            kin = np.array([vx, vy, 0]) * G
            r = np.array([x, y + R, 0])                     # depuis le centre
            A = 0.5 * np.array([-r[1], r[0], 0])            # ½ B × r
            can = kin + A
            return VGroup(Arrow(c, c + 1.6 * kin, buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.2),
                          Arrow(c, c + 1.6 * can, buff=0, color=PURPLE, stroke_width=5, max_tip_length_to_length_ratio=0.3))
        Ar = always_redraw(arrows)
        leg = VGroup(MathTex(r"\gamma m\vb v", font_size=34, color=GOLD), MathTex(r"\vb p = \gamma m\vb v + q\vb A", font_size=34,
                                                                               color=PURPLE)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        leg.move_to([3.4, -2.2, 0])
        self.add(Ar)
        self.during("Gold: the ordinary momentum, along the velocity. Purple: the canonical momentum. With this choice "
                    "of eh, it is only half as long. The canonical momentum depends on how we choose the potential; the "
                    "motion itself does not.", FadeIn(leg), T.animate.set_value(Ttot), rate_func=linear)
        self.clear(hold=0.8)
        self.remove(trail, orbit, Ar)
