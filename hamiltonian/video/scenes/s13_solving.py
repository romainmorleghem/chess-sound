"""s13 · Solving the oscillator by Hamilton–Jacobi; asymmetric Kepler separates; Schrödinger in the classical limit."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN, LEFT,
                RIGHT, PI)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, ValueTracker, always_redraw, linear, Axes, SurroundingRectangle


class Solving(Narrated):
    def construct(self):
        self.chapter("13 · Solving by Hamilton-Jacobi")
        st = VGroup(MathTex(r"H = \frac\omega2\,(p^2 + q^2)\ \Rightarrow\ \frac{\partial S}{\partial t} + \frac\omega2\Big(\Big(\frac{\partial S}{\partial q}\Big)^2 + q^2\Big) = 0", font_size=34),
                    MathTex(r"S = -Et + W(q):\quad \frac\omega2\big(W'^2 + q^2\big) = E\ \Rightarrow\ S = -Et + \int\sqrt{\frac{2E}{\omega} - q^2}\,dq", font_size=34),
                    MathTex(r"\beta = \frac{\partial S}{\partial E} = -t + \frac1\omega\arcsin\Big(\sqrt{\frac{\omega}{2E}}\,q\Big) = \text{const} = t_0", font_size=34),
                    MathTex(r"q(t) = \sqrt{\frac{2E}{\omega}}\,\sin\big(\omega(t + t_0)\big)", font_size=42, color=GOLD)
                    ).arrange(DOWN, buff=0.4).to_edge(UP, buff=0.9)
        self.say("Let's run it on the spring, in its rescaled form. The Hamilton-Jacobi equation reads like this.", Write(st[0]))
        self.say("Time and position separate: S is minus E t plus a function W of q. The equation for W is ordinary: W "
                 "prime is the square root of two E over omega minus q squared.", Write(st[1]), run_time=3)
        self.say("The new position is the derivative of S with respect to the constant E. Compute the integral: an arc "
                 "sine. Set it equal to a constant, t zero.", Write(st[2]), run_time=3)
        ax = Axes(x_range=[0, 7, 1], y_range=[-1.3, 1.3, 1], x_length=6.5, y_length=1.6, tips=False,
                  axis_config=dict(color=MUTED, include_ticks=False)).next_to(st, DOWN, buff=0.35)
        cur = ax.plot(lambda t: np.sin(1.8 * (t + 0.3)), x_range=[0, 7], color=GOLD, stroke_width=3)
        self.say("Solve for q: the familiar oscillation, with its amplitude fixed by the energy and its phase by t zero. "
                 "No equation of motion was ever written down.", Write(st[3]), Create(ax), Create(cur), run_time=3)
        self.play(FadeOut(VGroup(st, ax, cur)), run_time=0.6)
        kp = VGroup(Tex(r"an asymmetric Kepler problem: \ $V(r, \vartheta, \varphi) = a(r) + \dfrac{b(\vartheta)}{r^2}$", font_size=32),
                    MathTex(r"S = -\alpha_1 t + \alpha_2\varphi + \int\sqrt{\alpha_3 - 2m\,b(\vartheta) - \frac{\alpha_2^2}{\sin^2\vartheta}}\,d\vartheta + \int\sqrt{2m\big(\alpha_1 - a(r)\big) - \frac{\alpha_3}{r^2}}\,dr", font_size=32, color=GOLD),
                    Tex(r"three constants $\alpha_1 = E$, $\alpha_2 = p_\varphi$, $\alpha_3$: \ solved by quadratures", font_size=30, color=MUTED)
                    ).arrange(DOWN, buff=0.45).to_edge(UP, buff=1.0)
        self.say("The method shines when Newton gets stuck. Take a particle in a potential that is not spherically "
                 "symmetric: a radial part, plus an angular part divided by r squared.", Write(kp[0]))
        self.say("The Hamilton-Jacobi equation separates anyway, in spherical coordinates. Three constants appear: the "
                 "energy, the angular momentum about the axis, and a hidden third one. The motion is reduced to integrals.",
                 Write(kp[1:]), run_time=4)
        sch = VGroup(MathTex(r"i\hbar\,\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\Delta\psi + V\psi,\qquad \psi = A\,e^{iS/\hbar}", font_size=36),
                     MathTex(r"\hbar\to 0:\qquad \frac{\partial S}{\partial t} + \frac{|\nabla S|^2}{2m} + V = 0", font_size=40, color=PURPLE)
                     ).arrange(DOWN, buff=0.4).next_to(kp, DOWN, buff=0.6)
        self.say("And one last surprise. Write a quantum wave function as an amplitude times e to the i S over h bar. Plug "
                 "it into Schrödinger's equation, and let h bar go to zero: what remains is exactly the Hamilton-Jacobi "
                 "equation. Classical mechanics is the short-wavelength limit of quantum mechanics, and S is the phase.",
                 Write(sch), run_time=5)
        self.play(FadeOut(VGroup(kp, sch)), run_time=0.6)
