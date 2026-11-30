"""s17 · Recap, one idea at a time."""
from hc import Narrated, VGroup, FG, MUTED, GOLD, UP, DOWN, LEFT
from manim import FadeIn, FadeOut, Tex, Write


class Outro(Narrated):
    def construct(self):
        self.chapter("Recap")
        lines = (
            (r"$H(q,p) = p\dot q - L$: the Legendre transform of $L$; \ $\dot q = \partial H/\partial p$, \ $\dot p = -\partial H/\partial q$",
             "The Hamiltonian is the Legendre transform of the Lagrangian, and it turns second-order equations into a "
             "first-order flow on phase space."),
            (r"the flow preserves volume (Liouville): no attractors, Poincaré recurrence",
             "That flow preserves volume: no attractors, and recurrence."),
            (r"momenta are covectors: phase space $= T^*M$, \ $\lambda = p\,dq$, \ $\omega = d\lambda = dp\wedge dq$",
             "Momenta are covectors, so phase space is the cotangent bundle, which carries the form p d q, and its "
             "derivative omega, the symplectic form."),
            (r"$X_H = J(dH)$; \ the flow preserves $\omega$ (Cartan), hence volume and energy",
             "The energy, turned by omega, gives the Hamiltonian vector field, and its flow preserves omega."),
            (r"$\{f, g\} = df(X_g)$: \ conservation $\iff \{f, H\} = 0$ $\iff$ symmetry",
             "Poisson brackets turn conservation laws and symmetries into one piece of algebra."),
            (r"canonical transformations; \ $K = 0$ \ $\Rightarrow$ \ Hamilton--Jacobi; \ $\psi = Ae^{iS/\hbar}$",
             "And the right canonical change of variables, given by Hamilton-Jacobi, makes the motion stand still."))
        items = VGroup(*[Tex(r"\mbox{" + t + "}", font_size=30) for t, _ in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.38)
        items.scale_to_fit_width(min(items.width, 12.8))
        self.say("Let's recap.")
        for it, (_, sp) in zip(items, lines):
            self.say(sp, FadeIn(it))
        self.clear(items, hold=1.5)
        end = VGroup(Tex(r"Mechanics is geometry.", font_size=58, color=GOLD),
                     Tex(r"An energy function, and a way to turn its gradient by a quarter turn.", font_size=32, color=MUTED)).arrange(DOWN, buff=0.4)
        self.say("Mechanics is geometry: an energy function, and a way to turn its gradient by a quarter turn.", Write(end[0]), FadeIn(end[1]))
        self.wait(2.5)
        self.play(FadeOut(end), run_time=1.2)
        self.wait(0.5)
