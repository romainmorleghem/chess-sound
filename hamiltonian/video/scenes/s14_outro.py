"""s14 · Recap."""
from hc import Narrated, VGroup, FG, MUTED, GOLD, UP, DOWN, LEFT
from manim import FadeIn, FadeOut, Tex, MathTex, LaggedStart, Write


class Outro(Narrated):
    def construct(self):
        self.chapter("Recap")
        items = VGroup(*[Tex(r"\mbox{" + t + "}", font_size=31) for t in (
            r"$H(q,p) = p\dot q - L$: the Legendre transform of $L$; \ $\dot q = \partial H/\partial p$, \ $\dot p = -\partial H/\partial q$",
            r"phase space $T^*M$: momenta are covectors; \ $\lambda = p\,dq$, \ $\omega = d\lambda = dp\wedge dq$",
            r"$X_H = J(dH)$; \ its flow preserves $\omega$, hence volume (Liouville): no attractors, recurrence",
            r"$\{f, g\} = df(X_g)$: \ conservation $\iff \{f, H\} = 0$; \ symmetries $\leftrightarrow$ conserved quantities",
            r"canonical transformations; \ $K = 0$ \ $\Rightarrow$ \ Hamilton--Jacobi; \ $\psi = Ae^{iS/\hbar}$")]).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        items.scale_to_fit_width(min(items.width, 12.8))
        self.say("Let's recap. The Hamiltonian is the Legendre transform of the Lagrangian, and it turns second-order "
                 "equations into a first-order flow. Momenta are covectors, so phase space is the cotangent bundle, which "
                 "carries the form p d q and the symplectic form omega. The energy, turned by omega, gives the Hamiltonian "
                 "vector field; its flow preserves omega and volume. Poisson brackets turn conservation laws into algebra. "
                 "And the right canonical change of variables, given by Hamilton-Jacobi, makes the motion stand still.",
                 LaggedStart(*[FadeIn(i) for i in items], lag_ratio=0.8), run_time=12)
        self.play(FadeOut(items), run_time=0.6)
        end = VGroup(Tex(r"Mechanics is geometry.", font_size=58, color=GOLD),
                     Tex(r"An energy function, and a way to turn its gradient by a quarter turn.", font_size=32, color=MUTED)).arrange(DOWN, buff=0.4)
        self.say("Mechanics is geometry: an energy function, and a way to turn its gradient by a quarter turn.", Write(end[0]), FadeIn(end[1]))
        self.wait(1.5)
        self.play(FadeOut(end), run_time=1)
