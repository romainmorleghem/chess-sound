"""s11 · Poisson brackets: observables, df/dt = {f, H}, definition {f, g} = df(X_g), properties, Poisson algebra, conservation, Noether, Dirac."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Arrow, Axes, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN,
                LEFT, RIGHT, PI)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, LaggedStart, SurroundingRectangle, ValueTracker, always_redraw


class Poisson(Narrated):
    def construct(self):
        self.chapter("11 · Poisson brackets")
        ob = VGroup(Tex(r"an \textbf{observable}: a smooth $f : T^*M\to\mathbb R$ \quad (energy, position, momentum, \dots)", font_size=30),
                    MathTex(r"\frac{df}{dt} = \frac{\partial f}{\partial q}\dot q + \frac{\partial f}{\partial p}\dot p = \frac{\partial f}{\partial q}\frac{\partial H}{\partial p} - \frac{\partial f}{\partial p}\frac{\partial H}{\partial q} =: \{f, H\}", font_size=36, color=GOLD)
                    ).arrange(DOWN, buff=0.4).to_edge(UP, buff=0.9)
        self.say("A function on phase space is an observable. How does it change along the motion?", Write(ob[0]))
        self.say("Chain rule, then Hamilton's equations. The result has a name: the Poisson bracket of f with H.", Write(ob[1]))
        dfn = VGroup(MathTex(r"\{f, g\} = df(X_g) = \omega(X_g, X_f) = \sum_i\Big(\frac{\partial f}{\partial q^i}\frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i}\frac{\partial g}{\partial q^i}\Big)", font_size=34),
                     MathTex(r"\{q^i, p_j\} = \delta^i_j,\qquad \{q^i, q^j\} = \{p_i, p_j\} = 0", font_size=34, color=TEAL)
                     ).arrange(DOWN, buff=0.35).next_to(ob, DOWN, buff=0.5)
        self.say("In general, f bracket g is the rate of change of f along the flow of g: omega evaluated on the two "
                 "Hamiltonian fields. And q bracket p is one.", Write(dfn), run_time=4)
        pr = VGroup(Tex(r"antisymmetric, bilinear: \ $\{f,g\} = -\{g,f\}$", font_size=30),
                    Tex(r"Leibniz: \ $\{fg, h\} = f\{g,h\} + \{f,h\}\,g$", font_size=30),
                    Tex(r"Jacobi: \ $\{f,\{g,h\}\} + \{g,\{h,f\}\} + \{h,\{f,g\}\} = 0$", font_size=30),
                    Tex(r"$\big(C^\infty(T^*M),\ \cdot\,,\ \{\,,\}\big)$: \ a \textbf{Poisson algebra}", font_size=32, color=GOLD)
                    ).arrange(DOWN, buff=0.28, aligned_edge=LEFT).next_to(dfn, DOWN, buff=0.45)
        self.say("It is antisymmetric, obeys Leibniz's rule and the Jacobi identity, which comes from omega being closed: "
                 "a Poisson algebra.",
                 Write(pr), run_time=4)
        self.play(FadeOut(VGroup(ob, dfn, pr)), run_time=0.6)
        cons = VGroup(MathTex(r"f \text{ conserved}\iff \{f, H\} = 0", font_size=40, color=GOLD),
                      MathTex(r"\{H, H\} = 0\ \Rightarrow\ \text{energy is conserved}", font_size=34),
                      MathTex(r"\text{free fall: } H = \frac{p_x^2 + p_y^2}{2m} + mgy,\qquad \{p_x, H\} = -\frac{\partial H}{\partial x} = 0", font_size=34),
                      MathTex(r"\text{pendulum: } H = \frac{p^2}{2m\ell^2} - mg\ell\cos\theta,\qquad \{p, H\} = -mg\ell\sin\theta \neq 0", font_size=34)
                      ).arrange(DOWN, buff=0.35).to_edge(UP, buff=0.9)
        self.say("Conservation laws become algebra. f is conserved exactly when its bracket with H vanishes. H with itself "
                 "is zero, by antisymmetry: energy is conserved.", Write(cons[:2]), run_time=3)
        self.say("For the falling ball, the horizontal momentum commutes with H: it is conserved. For the pendulum, the "
                 "momentum does not: gravity changes it.", Write(cons[2:]), run_time=3)
        noe = VGroup(MathTex(r"\{p_x, H\} = 0", font_size=40, color=GOLD),
                     Tex(r"read one way: $p_x$ is constant along the flow of $H$", font_size=30),
                     Tex(r"read the other way: $H$ is invariant under the flow of $p_x$, \ $X_{p_x} = \partial/\partial x$: translations", font_size=30)
                     ).arrange(DOWN, buff=0.3).next_to(cons, DOWN, buff=0.5)
        self.say("And here is Noether's theorem, in its Hamiltonian form. Read the bracket the other way: the flow generated "
                 "by p x is a translation in x, and H does not change under it. A symmetry and a conserved quantity are the "
                 "same equation, read in two directions.", Write(noe), run_time=4)
        self.play(FadeOut(VGroup(cons, noe)), run_time=0.6)
        q = VGroup(Tex(r"Jacobi $\Rightarrow$ if $f, g$ are conserved, so is $\{f, g\}$ \ (Poisson)", font_size=32),
                   MathTex(r"\{f, g\}\ \longrightarrow\ \frac{1}{i\hbar}\,[\hat f, \hat g], \qquad \{q, p\} = 1\ \longrightarrow\ [\hat q, \hat p] = i\hbar", font_size=40, color=PURPLE),
                   Tex(r"Dirac: quantum mechanics keeps the algebra and changes the product", font_size=30, color=MUTED)
                   ).arrange(DOWN, buff=0.45)
        self.say("By Jacobi, the bracket of two conserved quantities is conserved. And this algebra is the door to quantum "
                 "mechanics: Dirac replaced Poisson brackets by commutators over i h bar.", Write(q), run_time=5)
        self.play(FadeOut(q), run_time=0.6)
