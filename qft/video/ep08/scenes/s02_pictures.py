"""s02 · ⟨O⟩ = ⟨ψ(0)|U†ÔU|ψ(0)⟩ lu de deux façons ; oscillateur (m = ω = 1), état cohérent dans le plan (x, p) :
Schrödinger = la tache tourne, l'axe x reste ; Heisenberg = la tache reste, l'axe x_H(t) = x cos t + p sin t tourne ;
même ⟨x⟩ lu en direct (exact) ; équation de Heisenberg dÔ_H/dt = i[Ĥ, Ô_H] ; a†(t) = a† e^{iEt}."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, DashedLine, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, aligned, plain_axes, F_EQ, F_TXT, F_NOTE)
from e08 import coherent_center, heisenberg_axis
from manim import linear, LaggedStart

X0, P0 = 1.3, 0.4
SC = 1.05


class Pictures(Narrated):
    def construct(self):
        self.chapter("8.2 · Two pictures")
        ev = MathTex(r"\langle\hat O\rangle(t) = \langle\psi(0)|", r"\hat U^\dagger", r"\,\hat O\,", r"\hat U", r"|\psi(0)\rangle",
                     font_size=48).move_to([0, 2.6, 0])
        self.say("Everything we measure is an expectation value. Write the state at time t as U acting on the state at "
                 "time zero.", Write(ev))
        b1 = VGroup(ev[1], ev[2], ev[3])
        self.say("Now group the pieces differently. Either U goes with the states, which then evolve: that is "
                 "Schrödinger's picture. Or U and its adjoint go with the operator, which then evolves, while the state is "
                 "frozen at time zero: that is Heisenberg's picture.", ev[0].animate.set_color(TEAL), ev[4].animate.set_color(TEAL),
                 b1.animate.set_color(GOLD), run_time=2.5)
        OH = eq(r"\hat O_H(t) = \hat U^\dagger\,\hat O\,\hat U", size=40, color=GOLD).next_to(ev, DOWN, buff=0.35)
        self.play(FadeIn(OH), run_time=0.8)
        self.wait(0.5)
        self.play(FadeOut(ev), FadeOut(OH), run_time=0.5)

        cl, cr = np.array([-3.4, -0.6, 0]), np.array([3.4, -0.6, 0])
        axes = VGroup()
        for c in (cl, cr):
            axes.add(Line(c + 2.3 * LEFT, c + 2.3 * RIGHT, color=MUTED, stroke_width=1.5),
                     Line(c + 2.3 * DOWN, c + 2.3 * UP, color=MUTED, stroke_width=1.5),
                     MathTex("x", font_size=28, color=MUTED).next_to(c + 2.3 * RIGHT, DOWN, buff=0.1),
                     MathTex("p", font_size=28, color=MUTED).next_to(c + 2.3 * UP, LEFT, buff=0.1))
        tt = VGroup(Tex("Schr\\\"odinger", font_size=36, color=TEAL).next_to(cl + 2.3 * UP, UP, buff=0.15),
                    Tex("Heisenberg", font_size=36, color=GOLD).next_to(cr + 2.3 * UP, UP, buff=0.15))
        T = ValueTracker(0.0)

        def blob(c, x, p, col):
            g = VGroup()
            for r, o in ((0.62, 0.15), (0.42, 0.3), (0.22, 0.55)):
                g.add(Circle(radius=r * SC, stroke_width=0, fill_color=col, fill_opacity=o).move_to(c + SC * np.array([x, p, 0])))
            return g

        def left():
            x, p = coherent_center(X0, P0, T.get_value())
            m = c_l = cl + SC * np.array([x, 0, 0])
            return VGroup(blob(cl, x, p, TEAL), DashedLine(cl + SC * np.array([x, p, 0]), m, color=TEAL, stroke_width=2),
                          Dot(c_l, radius=0.07, color=TEAL),
                          MathTex(rf"\langle x\rangle = {x:+.3f}", font_size=34, color=TEAL).move_to(cl + 2.95 * DOWN))

        def right():
            u = heisenberg_axis(T.get_value())
            d = np.array([u[0], u[1], 0])
            proj = X0 * u[0] + P0 * u[1]
            foot = cr + SC * proj * d
            return VGroup(blob(cr, X0, P0, GOLD), Line(cr - 2.3 * d, cr + 2.3 * d, color=GOLD, stroke_width=3),
                          MathTex(r"x_H(t)", font_size=28, color=GOLD).move_to(cr + 2.75 * d + 0.3 * UP),
                          DashedLine(cr + SC * np.array([X0, P0, 0]), foot, color=GOLD, stroke_width=2),
                          Dot(foot, radius=0.07, color=GOLD),
                          MathTex(rf"\langle x_H\rangle = {proj:+.3f}", font_size=34, color=GOLD).move_to(cr + 2.95 * DOWN))
        L, R = always_redraw(left), always_redraw(right)
        self.add(L, R)
        self.say("Take a quantum oscillator in a state that looks like a little blob in the plane of position and "
                 "momentum.", FadeIn(axes), FadeIn(tt))
        self.during("On the left, Schrödinger: the blob circles around, and we read its position off the fixed x axis. "
                    "On the right, Heisenberg: the blob stays put, and it is the position operator itself that turns, "
                    "the other way. The two readings are identical at every instant.", T.animate.set_value(2 * np.pi),
                    rate_func=linear)
        self.clear(hold=0.3)
        self.remove(L, R)
        he = eq(r"\frac{\dd\hat O_H}{\dd t} = \ii\,\big[\hat H, \hat O_H\big]", size=56, color=GOLD, at=1.6)
        self.say("Differentiate the Heisenberg operator, and you get its equation of motion: the time derivative of an "
                 "operator is i times its commutator with the Hamiltonian. It is the quantum cousin of the Poisson "
                 "bracket rule.", Write(he))
        self.play(Create(keybox(he)), run_time=0.6)
        exs = aligned([(r"\hat x_H(t)", r"\hat x\cos t + \hat p\sin t"), (r"\hat a^\dagger_{\vb k}(t)", r"\hat a^\dagger_{\vb k}\,\ee^{\ii E_{\vb k}t}")],
                      size=40, buff=0.35).move_to([0, -1.2, 0])
        self.say("For the oscillator, the position operator rotates into the momentum operator. And a creation "
                 "operator simply picks up a phase, turning at a rate set by its energy.", Write(exs))
        self.clear(hold=0.8)
