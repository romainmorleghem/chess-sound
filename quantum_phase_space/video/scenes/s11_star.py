"""s11 · The star product: quantum mechanics without operators; x⋆p − p⋆x = iħ; Moyal = commutator of ⋆; expectation
values; H⋆W = EW; classical vs quantum table."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, Table, SurroundingRectangle


class Star(Narrated):
    def construct(self):
        self.chapter("11 · Quantum mechanics without operators")
        st = VGroup(MathTex(r"f \star g = f\,\exp\!\Big(\frac{i\hbar}{2}\big(\overleftarrow{\partial_x}\overrightarrow{\partial_p} - \overleftarrow{\partial_p}\overrightarrow{\partial_x}\big)\Big)\,g", font_size=44, color=GOLD),
                    MathTex(r"= f g + \frac{i\hbar}{2}\{f, g\} + O(\hbar^2)", font_size=40),
                    MathTex(r"\{\!\{f, g\}\!\} = \frac{f\star g - g\star f}{i\hbar}", font_size=42, color=TEAL)
                    ).arrange(DOWN, buff=0.4).to_edge(UP, buff=0.9)
        self.say("There is an even simpler way to say all this. Define a new way of multiplying two functions on phase "
                 "space: the star product. Same arrows as before, but with an exponential.", Write(st[0]))
        self.say("To first order, it is the ordinary product, plus i h bar over two times the Poisson bracket.", Write(st[1]))
        self.say("The star product is not commutative: f star g is not g star f. And the Moyal bracket is nothing but their "
                 "difference, divided by i h bar.", Write(st[2]))
        ex = VGroup(MathTex(r"x\star p = xp + \frac{i\hbar}{2},\qquad p\star x = xp - \frac{i\hbar}{2}", font_size=38),
                    MathTex(r"x\star p - p\star x = i\hbar", font_size=44, color=PURPLE),
                    Tex(r"Dirac's rule from the Hamiltonian video: \ $\{x, p\} = 1 \ \to\ [\hat x, \hat p] = i\hbar$, \\ "
                        r"now with ordinary functions of $(x, p)$", font_size=30, color=MUTED)
                    ).arrange(DOWN, buff=0.35).next_to(st, DOWN, buff=0.5)
        self.say("Try it on the simplest functions, position and momentum. x star p is x p plus i h bar over two; p star x "
                 "is x p minus i h bar over two.", Write(ex[0]))
        self.say("Their difference is i h bar: the canonical commutation relation of quantum mechanics, which we met at "
                 "the end of the Hamiltonian video. But here there are no operators, no Hilbert space: only ordinary "
                 "functions of x and p, multiplied in a new way.", Write(ex[1:]))
        self.clear(st, ex)
        more = VGroup(MathTex(r"\langle A\rangle = \iint A(x,p)\,W(x,p)\,dx\,dp", font_size=42),
                      Tex(r"averages computed like in classical statistical mechanics", font_size=30, color=MUTED),
                      MathTex(r"H\star W = E\,W", font_size=46, color=GOLD),
                      Tex(r"energy levels: the rings of chapter 4 solve this equation, \ $E_n = (n+\tfrac12)\hbar\omega$", font_size=30, color=MUTED)
                      ).arrange(DOWN, buff=0.35).to_edge(UP, buff=1.0)
        self.say("Averages are computed as in classical statistical physics: multiply the observable by W, and integrate over "
                 "phase space.", Write(more[:2]))
        self.say("And the energy levels? They are the W's that satisfy H star W equals E times W. For the spring, the "
                 "solutions are exactly the rings of chapter four, with energies n plus one half, h bar omega.", Write(more[2:]))
        self.clear(more)
        tab = Table([[r"state", r"density $\rho \ge 0$", r"$W$, can be negative"],
                     [r"observables", r"functions $f(x,p)$", r"the same functions"],
                     [r"product", r"$f\,g$", r"$f\star g$"],
                     [r"dynamics", r"$\partial_t\rho = \{H, \rho\}$", r"$\partial_t W = \{\!\{H, W\}\!\}$"],
                     [r"limit", r"", r"$\hbar\to 0$: \ $\star\to\cdot$, \ $\{\!\{\,,\}\!\}\to\{\,,\}$"]],
                    col_labels=[Tex(""), Tex(r"classical", color=GREEN), Tex(r"quantum", color=GOLD)],
                    element_to_mobject=lambda s: Tex(s, font_size=30), include_outer_lines=False,
                    line_config=dict(color=MUTED, stroke_width=1)).scale(0.9).shift(0.2 * DOWN)
        self.say("Here is the whole picture, side by side.", FadeIn(tab.get_col_labels()), FadeIn(tab.get_horizontal_lines()), FadeIn(tab.get_vertical_lines()))
        rows = tab.get_rows()
        self.say("The stage is the same: phase space. The observables are the same functions.", FadeIn(rows[1]), FadeIn(rows[2]))
        self.say("What changes is the product. Quantum mechanics multiplies with a star, which remembers h bar.", FadeIn(rows[3]))
        self.say("The dynamics follows: Poisson becomes Moyal, and the state may take negative values.", FadeIn(rows[4]))
        self.say("When h bar goes to zero, the star product becomes the ordinary product, the Moyal bracket becomes the "
                 "Poisson bracket, and we are back to the Hamiltonian video. Quantum mechanics is classical mechanics, "
                 "deformed.", FadeIn(rows[5]))
        self.wait(1.5)
        self.clear(tab)
