"""s08 · Ouverture et bilan : Dirac prend la racine de l'opérateur de Klein–Gordon → γ^μ de Cl₃,₁, ψ à 4 composantes ;
neutrons (1975) : il faut 720° ; récapitulatif ; retour à Atiyah. validate.py §s08."""
from sc import (Narrated, np, VGroup, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, TEAL, UP, DOWN, LEFT,
                RIGHT, ORIGIN)
from manim import FadeIn, FadeOut, Write, Create, SurroundingRectangle, Cross

FS = 40


class Outro(Narrated):
    def construct(self):
        self.chapter("8 · The square root of an equation")
        a = MathTex(r"E^2 = m^2 + p^2", font_size=46).move_to(2.7 * UP)
        self.say("Nineteen twenty-eight. Paul Dirac wants an equation for the electron that respects relativity, where "
                 "energy, mass and momentum obey E squared equals m squared plus p squared.", Write(a), run_time=2.0)
        b = MathTex(r"(-\partial_t^2 + \nabla^2)\,\psi = m^2\,\psi", font_size=42).next_to(a, DOWN, buff=0.4)
        self.say("Turned into a wave equation, this involves second derivatives. Dirac wanted first derivatives. In "
                 "other words, he wanted the square root of this operator.", Write(b),
                 speech="Turned into a wave equation, this involves second derivatives. Dirac wanted first derivatives. "
                 "In other words, he wanted the square root of this operator.")
        c = MathTex(r"D = \gamma^0\partial_t + \gamma^1\partial_x + \gamma^2\partial_y + \gamma^3\partial_z", r"\qquad",
                    r"D^2 = -\partial_t^2 + \nabla^2", font_size=38).next_to(b, DOWN, buff=0.5)
        c[2].set_color(GOLD)
        self.say("He wrote the most general first-order operator, with four unknown coefficients, and demanded that its "
                 "square be the operator he started from.", Write(c), run_time=2.0)
        d = MathTex(r"(\gamma^0)^2 = -1,\quad (\gamma^i)^2 = +1,\quad \gamma^\mu\gamma^\nu = -\gamma^\nu\gamma^\mu",
                    font_size=38, color=GOLD).next_to(c, DOWN, buff=0.45)
        self.say("Exactly as with Pythagoras, the cross terms must cancel. The coefficients must square to plus or minus "
                 "one, and anticommute. Clifford's rules, again. Numbers cannot do it: they must be four by four "
                 "matrices.", Write(d), run_time=2.0)
        e = MathTex(r"\gamma^\mu\partial_\mu\,\psi = m\,\psi", font_size=50, color=SPIN).next_to(d, DOWN, buff=0.5)
        re = SurroundingRectangle(e, color=SPIN, buff=0.18)
        self.say("And so the electron's wave psi is a column the gammas act on. The electron is a spinor. Its four "
                 "components describe spin up, spin down, and their mirror images: antimatter, predicted before it was "
                 "seen.", Write(e), Create(re), run_time=2.0)
        self.clear(a, b, c, d, e, re, hold=0.6)

        n1 = VGroup(Tex(r"1975: neutrons in an interferometer,", font_size=36),
                    Tex(r"spin turned in one arm by a magnetic field", font_size=36),
                    MathTex(r"360^\circ:\ \text{interference flips}\qquad 720^\circ:\ \text{back to normal}", font_size=38,
                            color=SPIN)).arrange(DOWN, buff=0.35)
        self.say("Is the minus sign real, or just bookkeeping? In nineteen seventy-five, physicists split a beam of "
                 "neutrons in two, and slowly turned the spin of the neutrons in one arm with a magnetic field.",
                 FadeIn(n1[:2]), run_time=2.0)
        self.say("After a full turn, the interference pattern flipped: bright became dark. It took seven hundred and "
                 "twenty degrees to bring it back. Nature does keep track of the sign.", FadeIn(n1[2]))
        self.clear(n1, self.chapter_tag, hold=0.6)
        self.chapter_tag = None

        # ---- bilan
        steps = VGroup(
            Tex(r"in the plane: $\sqrt{z} = \sqrt r\,e^{i\theta/2}$, and every other root", font_size=32),
            Tex(r"a recipe: $x_\mu = \psi^\dagger\gamma_\mu\psi$, \ $(x_\mu\gamma_\mu)^2 = |x|^2$", font_size=32),
            Tex(r"in space, turns count modulo 2: only the square root survives", font_size=32, color=SPIN),
            Tex(r"Clifford algebras in every dimension, period 8, $N = \sqrt{\dim}$", font_size=32),
            Tex(r"Dirac: the square root of an equation is a spinor", font_size=32, color=GOLD)
        ).arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to(0.2 * UP)
        self.say("Let us retrace our steps.")
        for m, t in zip(steps, (
                "In the plane, complex numbers give the square root of a vector, and every other root too.",
                "A recipe with matrices: the vector is quadratic in the spinor, and the matrices are themselves square "
                "roots of the length.",
                "In space, and in every higher dimension, turns only count modulo two. Only the square root survives.",
                "Clifford's algebras do the job in every dimension, with a period of eight, and the size of a spinor is "
                "itself a square root.",
                "And taking the square root of an equation, Dirac found that the electron is a spinor.")):
            self.say(t, FadeIn(m))
        self.play(FadeOut(steps), run_time=0.8)
        q = VGroup(Tex(r"``In some sense they describe", font_size=40),
                   Tex(r"the \emph{square root} of geometry.''", font_size=40)).arrange(DOWN, buff=0.25)
        self.say("Atiyah said that spinors describe, in some sense, the square root of geometry. We have seen that this "
                 "is meant quite literally.", FadeIn(q))
        self.play(FadeOut(q), run_time=0.8)
        end = VGroup(Tex(r"The Square Root of a Vector", font_size=64, color=VEC),
                     Tex(r"a short story of spinors", font_size=34, color=SPIN)).arrange(DOWN, buff=0.35)
        self.play(Write(end[0]), FadeIn(end[1]), run_time=1.6)
        self.wait(2.5)
        self.play(FadeOut(end), run_time=0.8)
