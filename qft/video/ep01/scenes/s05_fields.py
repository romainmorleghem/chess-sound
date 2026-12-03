"""s05 · Des perles à la corde : densité lagrangienne ℒ, équation d'onde, v = √(𝒯/ρ) (deux cordes, 𝒯 et 4𝒯 : impulsions
exactes de d'Alembert) ; version relativiste : S = ∫d⁴x ℒ(φ, ∂_μφ), ℒ = ½(∂_μφ)² − ½m²φ² → (∂² + m²)φ = 0."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, VMobject,
                UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from e01 import Packet
from manim import smooth, linear, LaggedStart, ReplacementTransform, Indicate

XL, XR = -6.0, 6.0


def string(y, vals, xs, color=TEAL, width=3.5, h=0.9):
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_as_corners(np.c_[xs, y + h * vals, 0 * xs])
    return m


class Fields(Narrated):
    def construct(self):
        self.chapter("1.5 · From paths to fields")
        # ---------- perles → corde
        xs = np.linspace(XL, XR, 400)
        n = 24
        xb = np.linspace(XL, XR, n + 2)
        T = ValueTracker(0.0)
        mode = lambda x, t: 0.8 * np.sin(np.pi * (x - XL) / (XR - XL)) * np.cos(0.9 * t) \
            + 0.35 * np.sin(3 * np.pi * (x - XL) / (XR - XL)) * np.cos(2.7 * t)           # noqa: E731
        beads = always_redraw(lambda: VGroup(*[Dot([x, 1.6 + 0.9 * mode(x, T.get_value()), 0], radius=0.07, color=TEAL)
                                               for x in xb]))
        self.add(beads)
        self.during("So far: one particle, one path. A field has a value at every point of space. Think of a string "
                    "made of many beads, each with its own little path in time.", FadeIn(beads),
                    T.animate.set_value(5.0), rate_func=linear)
        cont = always_redraw(lambda: string(1.6, mode(xs, T.get_value()), xs))
        self.during("Make the beads finer and finer, and the string becomes continuous. Its height psi of x and t is "
                    "a field.", FadeOut(beads), FadeIn(cont), T.animate.set_value(9.0), rate_func=linear)
        self.remove(beads)
        en = aligned([(r"T", r"\int \dd x\;\tfrac{\rho}{2}\Big(\frac{\partial\psi}{\partial t}\Big)^2"),
                      (r"V", r"\int \dd x\;\tfrac{\mathcal{T}}{2}\Big(\frac{\partial\psi}{\partial x}\Big)^2")],
                     size=38, buff=0.3).move_to([-3.4, -1.6, 0])
        en[0][0].set_color(RED); en[1][0].set_color(BLUE)
        cap = VGroup(caption(r"$\rho$: mass per unit length", size=F_TXT), caption(r"$\mathcal{T}$: tension", size=F_TXT)
                     ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(en, DOWN, buff=0.3)
        self.during("The kinetic energy adds up the motion of every little piece. The potential energy is the cost of "
                    "stretching the string, its slope squared, times the tension.", Write(en), FadeIn(cap),
                    T.animate.set_value(15.0), rate_func=linear)
        Ld = eq(r"\mathcal{L} = \frac{\rho}{2}\Big(\frac{\partial\psi}{\partial t}\Big)^2"
                r" - \frac{\mathcal{T}}{2}\Big(\frac{\partial\psi}{\partial x}\Big)^2", size=40, color=GOLD).move_to([3.4, -1.3, 0])
        SS = eq(r"S = \int \dd t \int \dd x\;\mathcal{L}", size=40).next_to(Ld, DOWN, buff=0.4)
        self.during("So the Lagrangian is itself an integral over space, of a Lagrangian density, written with a curly "
                    "L. And the action is an integral over space and time.", Write(Ld), FadeIn(SS),
                    T.animate.set_value(21.0), rate_func=linear)
        self.clear(cont, en, cap, Ld, SS, hold=0.3)
        self.remove(cont)

        # ---------- équation d'onde
        elf = eq(r"\frac{\partial\mathcal{L}}{\partial\psi} - \frac{\partial}{\partial t}"
                 r"\frac{\partial\mathcal{L}}{\partial(\partial_t\psi)} - \frac{\partial}{\partial x}"
                 r"\frac{\partial\mathcal{L}}{\partial(\partial_x\psi)} = 0", size=40, at=2.4)
        self.say("The Euler-Lagrange equation carries over, with one derivative term for time, and one for space.",
                 Write(elf), run_time=2.5)
        we = eq(r"\frac{\partial^2\psi}{\partial x^2} = \frac{1}{v^2}\frac{\partial^2\psi}{\partial t^2},"
                r"\qquad v = \sqrt{\mathcal{T}/\rho}", size=F_EQ, color=GOLD, at=0.9)
        self.say("Plug in the string's Lagrangian density, and out comes the wave equation, with waves travelling at "
                 "the square root of tension over density.", Write(we), run_time=2.0)
        self.play(Create(keybox(we)), run_time=0.6)
        P = ValueTracker(0.0)
        pulse = lambda x, c: np.exp(-((x - (-5.0 + c * P.get_value())) / 0.45) ** 2)        # noqa: E731
        xs2 = np.linspace(XL, XR, 500)
        s1 = always_redraw(lambda: string(-1.0, pulse(xs2, 1.0), xs2, TEAL, 3, 0.7))
        s2 = always_redraw(lambda: string(-2.8, pulse(xs2, 2.0), xs2, PURPLE, 3, 0.7))
        lab = VGroup(caption(r"tension $\mathcal{T}$", size=F_NOTE + 2, color=TEAL).move_to([-5.6, -0.5, 0]),
                     caption(r"tension $4\mathcal{T}$", size=F_NOTE + 2, color=PURPLE).move_to([-5.6, -2.3, 0]))
        self.add(s1, s2)
        self.during("Pull the string four times harder, and the pulse travels twice as fast.", FadeIn(lab),
                    P.animate.set_value(5.2), rate_func=linear)
        self.clear(elf, we, s1, s2, lab, *[m for m in self.mobjects if m.__class__.__name__ == "SurroundingRectangle"],
                   hold=0.3)
        self.remove(s1, s2)

        # ---------- relativiste
        S4 = eq(r"S = \int \dd^4x\;\mathcal{L}(\phi, \partial_\mu\phi)", size=F_EQ + 4, at=2.5)
        self.say("Now the version we will use in field theory. A field phi lives on spacetime, and its Lagrangian "
                 "density depends on phi and on its derivatives d mu phi.", Write(S4))
        el4 = eq(r"\frac{\partial\mathcal{L}}{\partial\phi} - \partial_\mu\Big(\frac{\partial\mathcal{L}}"
                 r"{\partial(\partial_\mu\phi)}\Big) = 0", size=F_EQ + 4, color=GOLD, at=0.9)
        self.say("Time and space derivatives merge into one term, summed over mu. This is the Euler-Lagrange equation "
                 "for fields.", Write(el4))
        self.play(Create(keybox(el4)), run_time=0.6)
        self.wait(0.6)
        self.play(FadeOut(S4), FadeOut(*[m for m in self.mobjects if m.__class__.__name__ == "SurroundingRectangle"]),
                  el4.animate.scale(0.75).move_to([0, 2.7, 0]), run_time=1.0)
        kg = eq(r"\mathcal{L} = \tfrac12(\partial_\mu\phi)^2 - \tfrac12 m^2\phi^2", size=F_EQ + 2, at=1.3)
        self.say("The simplest example: one half d mu phi squared, minus one half m squared phi squared.", Write(kg))
        kge = eq(r"\big(\partial^2 + m^2\big)\,\phi = 0", size=60, color=GOLD, at=-0.1)
        self.say("Apply the equation, and you get d'Alembertian plus m squared, acting on phi, equals zero. It is "
                 "called the Klein-Gordon equation.", Write(kge))
        self.play(Create(keybox(kge)), run_time=0.6)
        Pk = Packet(x0=-4.0, k0=2.5, s=0.7)
        xs3 = np.linspace(-6.5, 6.5, 500)
        Tk = ValueTracker(0.0)
        wave = always_redraw(lambda: string(-2.3, Pk(xs3 * 1.0, Tk.get_value()), xs3, GOLD, 3.5, 1.2))
        self.add(wave)
        self.during("Its solutions are exactly the ripples we met at the very start: lumps of field that travel "
                    "slower than light, because of the mass term.", Tk.animate.set_value(8.0), rate_func=linear)
        self.clear(hold=0.8)
        self.remove(wave)
