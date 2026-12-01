"""s09 · The equation for W: derivation sketch from Schrödinger; Liouville + ħ² V''' ∂p³ + …; consequences for the free
particle and the spring (exactly classical), the pendulum, the Kerr oscillator and the double well."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, curve)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, Axes, SurroundingRectangle, Brace


class Equation(Narrated):
    def construct(self):
        self.chapter("9 · The equation behind it all")
        q = Tex(r"how does $W$ evolve? \ start from $\ i\hbar\,\partial_t\psi = -\dfrac{\hbar^2}{2m}\partial_x^2\psi + V\psi$", font_size=32).to_edge(UP, buff=0.9)
        self.say("Everything we have seen comes from one equation: the equation of motion of W itself. Let's derive it "
                 "from Schrödinger's equation, step by step, without hurrying.", Write(q))
        st = VGroup(Tex(r"\textbf{1.} differentiate $\psi^*(x+y)\,\psi(x-y)$ in time, use Schrödinger", font_size=30),
                    Tex(r"\textbf{2.} kinetic part: after an integration by parts, \ $-\dfrac pm\,\dfrac{\partial W}{\partial x}$ \ (exactly)", font_size=30),
                    MathTex(r"\textbf{3.}\ \text{potential part: } \frac{1}{\pi\hbar}\int \frac{V(x-y) - V(x+y)}{i\hbar}\,\psi^*(x+y)\psi(x-y)\,e^{2ipy/\hbar}\,dy", font_size=32),
                    MathTex(r"V(x-y) - V(x+y) = -2y\,V'(x) - \frac{y^3}{3}V'''(x) - \dots", font_size=34),
                    MathTex(r"y\,e^{2ipy/\hbar} = \frac{\hbar}{2i}\,\frac{\partial}{\partial p}\,e^{2ipy/\hbar}", font_size=34)
                    ).arrange(DOWN, buff=0.32, aligned_edge=LEFT).next_to(q, DOWN, buff=0.45)
        self.say("Differentiate the product inside W with respect to time, and replace the time derivatives of psi using "
                 "Schrödinger's equation.", Write(st[0]))
        self.say("The kinetic energy term gives, after an integration by parts, minus p over m times the derivative of W "
                 "with respect to x. Exactly what we saw for the free particle.", Write(st[1]))
        self.say("The potential gives this integral, involving the difference of the potential at the two points x minus y "
                 "and x plus y.", Write(st[2]))
        self.say("Expand that difference in powers of y. Only odd powers survive: the slope, V prime, then the third "
                 "derivative, and so on.", Write(st[3]))
        self.say("And here is the trick: inside the Fourier transform, multiplying by y is the same as differentiating "
                 "with respect to p, times h bar over two i.", Write(st[4]))
        self.clear(q, st)
        eq = MathTex(r"\frac{\partial W}{\partial t}", r"=", r"-\frac pm\frac{\partial W}{\partial x} + V'(x)\,\frac{\partial W}{\partial p}",
                     r"\;-\;\frac{\hbar^2}{24}\,V'''(x)\,\frac{\partial^3 W}{\partial p^3}", r"\;+\;O(\hbar^4)", font_size=46).shift(1.6 * UP)
        self.say("Put everything together. This is the equation of motion of the Wigner function.", Write(eq))
        b1 = Brace(eq[2], DOWN, color=GREEN); t1 = Tex(r"Liouville: the classical flow", font_size=30, color=GREEN).next_to(b1, DOWN, buff=0.15)
        b2 = Brace(eq[3:], DOWN, color=BLUE); t2 = Tex(r"quantum corrections", font_size=30, color=BLUE).next_to(b2, DOWN, buff=0.15)
        self.say("The first two terms are exactly Liouville's equation, the classical flow of the Hamiltonian video: "
                 "states slide with velocity p over m, and are pushed by the force, minus V prime.", Create(b1), Write(t1))
        self.say("Everything quantum is in the rest: a term proportional to h bar squared, to the third derivative of the "
                 "potential, and to the third derivative of W in momentum. Then smaller ones, with higher powers of h bar.",
                 Create(b2), Write(t2))
        cons = VGroup(Tex(r"free particle, spring: \ $V''' = 0$ \ $\Rightarrow$ \ \textbf{exactly classical flow} \ (chapters 3, 4)", font_size=30, color=GREEN),
                      Tex(r"pendulum: \ $V = -\cos\theta$, \ $V''' = -\sin\theta \neq 0$ \ (chapter 6)", font_size=30),
                      Tex(r"$\partial_p^3 W$ is large where $W$ varies fast in $p$: \ in the thin folds", font_size=30, color=BLUE),
                      Tex(r"Kerr oscillator, double well: higher-degree terms (chapters 7, 8)", font_size=30)
                      ).arrange(DOWN, buff=0.32, aligned_edge=LEFT).next_to(VGroup(t1, t2), DOWN, buff=0.6)
        self.say("Now everything falls into place. For the free particle and the spring, the potential is at most quadratic, "
                 "its third derivative is zero, and the quantum flow is exactly the classical one. That's why they looked "
                 "so classical.", Write(cons[0]))
        self.say("For the pendulum, the third derivative is minus sine theta: not zero.", Write(cons[1]))
        self.say("And the correction multiplies the third derivative of W in momentum, which is small for a smooth spot, "
                 "but huge in the thin folds of the filament. That is exactly where the fringes appeared.", Write(cons[2]))
        self.say("The Kerr oscillator and the double well also have quantum terms, which bend the flow away from the "
                 "classical curves.", Write(cons[3]))
        self.clear(eq, b1, t1, b2, t2, cons)
