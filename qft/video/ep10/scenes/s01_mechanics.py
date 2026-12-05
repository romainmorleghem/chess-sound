"""s01 · Mécanique : ∂L/∂x^μ = ṗ^μ, si L ne dépend pas de x, p est constant ; potentiel central (symétrie de rotation) :
moment cinétique L conservé ; potentiel anisotrope : L oscille ; l'énergie est conservée dans les deux (RK4, 1e−13)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from e10 import orbit, grad_central, grad_aniso, ang_mom, energy
from manim import linear, Ellipse

S_C = orbit(grad_central, [1.2, 0.0], [0.0, 0.9])
S_A = orbit(grad_aniso, [1.2, 0.0], [0.0, 0.9])
SC = 1.25
CL, CR = np.array([-3.4, -0.9, 0]), np.array([3.4, -0.9, 0])


class Mechanics(Narrated):
    def construct(self):
        self.chapter("10.1 · Invariance and conservation")
        e = eq(r"\frac{\partial L}{\partial x^\mu} = \frac{\dd}{\dd t}\frac{\partial L}{\partial\dot x^\mu} = \dot p_\mu", size=F_EQ, at=2.6)
        self.say("Mechanics already shows it. The Euler-Lagrange equation says that the rate of change of momentum is the "
                 "derivative of the Lagrangian with respect to position. If the Lagrangian does not depend on position at "
                 "all, momentum cannot change.", Write(e), run_time=2.5)
        cont = VGroup()
        for c, aniso in ((CL, False), (CR, True)):
            for lvl in (0.6, 1.2, 1.9):
                if aniso:
                    cont.add(Ellipse(width=2 * SC * lvl, height=2 * SC * lvl / 1.6, color=MUTED, stroke_width=1.2).move_to(c))
                else:
                    cont.add(Circle(radius=SC * lvl, color=MUTED, stroke_width=1.2).move_to(c))
        tt = VGroup(Tex("round bowl", font_size=F_TXT, color=TEAL).move_to(CL + 2.6 * UP + 1.5 * LEFT),
                    Tex("squashed bowl", font_size=F_TXT, color=PURPLE).move_to(CR + 2.6 * UP + 1.5 * RIGHT))
        T = ValueTracker(0)
        n = len(S_C) - 1

        def draw():
            k = int(T.get_value())
            g = VGroup()
            for S, c, col, aniso in ((S_C, CL, TEAL, False), (S_A, CR, PURPLE, True)):
                tr = VMobject(stroke_color=col, stroke_width=2.2)
                pts = S[:k + 1:40, :2]
                if len(pts) > 1:
                    tr.set_points_as_corners([c + SC * np.array([x, y, 0]) for x, y in pts])
                    g.add(tr)
                g.add(Dot(c + SC * np.array([S[k, 0], S[k, 1], 0]), radius=0.1, color=col))
                Lk = ang_mom(S[k:k + 1])[0]; Ek = energy(S[k:k + 1], aniso)[0]
                g.add(MathTex(rf"L = {Lk:+.3f}", font_size=32, color=GOLD).move_to(c + 2.3 * DOWN + 1.0 * LEFT),
                      MathTex(rf"E = {Ek:.3f}", font_size=32, color=GREEN).move_to(c + 2.3 * DOWN + 1.3 * RIGHT))
            return g
        D = always_redraw(draw)
        self.add(D)
        self.say("Now let a ball roll in two bowls. On the left, a perfectly round bowl: turning it changes nothing. On "
                 "the right, a squashed bowl.", FadeOut(e), FadeIn(cont), FadeIn(tt))
        self.during("In the round bowl, the angular momentum L stays fixed forever. In the squashed bowl, it swings back "
                    "and forth, even changing sign. Energy is conserved in both, because neither bowl changes with time.",
                    T.animate.set_value(n), rate_func=linear)
        self.clear(hold=0.6)
        self.remove(D)
