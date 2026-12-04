"""s02 · La formule : x₁ = ψ₁² − ψ₂², x₂ = 2ψ₁ψ₂ ; |x| = |ψ|² ; x_μ = ψᵀγ_μψ ; γ² = 1, anticommutation
⇔ (x₁γ₁ + x₂γ₂)² = |x|² 1 (racine de Pythagore). validate.py §s02."""
from sc import (Narrated, np, VGroup, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, UP, DOWN, LEFT, RIGHT,
                ORIGIN, box)
from manim import FadeIn, FadeOut, Write, TransformMatchingTex, SurroundingRectangle, Create, Indicate, Underline

FS = 40


class Formula(Narrated):
    def construct(self):
        self.chapter("2 · The recipe")
        a = MathTex(r"\psi = \psi_1 + i\,\psi_2", font_size=FS, color=SPIN).move_to(2.6 * UP)
        self.say("Let us go backwards: from the root to the vector. Write the root psi as psi one plus i psi two.",
                 Write(a), speech="Let us go backwards: from the root to the vector. Write the root, psi, as psi one plus "
                 "i, psi two.")
        b = MathTex(r"z = \psi^2 = (\psi_1^2 - \psi_2^2) + i\,(2\psi_1\psi_2)", font_size=FS).next_to(a, DOWN, buff=0.4)
        self.say("Squaring it gives the vector: psi one squared minus psi two squared, plus i times two psi one psi two.",
                 Write(b))
        c = MathTex(r"x_1 = \psi_1^2 - \psi_2^2", r"\qquad", r"x_2 = 2\,\psi_1\psi_2", font_size=46).next_to(b, DOWN, buff=0.55)
        c[0].set_color(VEC); c[2].set_color(VEC)
        rc = SurroundingRectangle(c, color=VEC, buff=0.2)
        self.say("So here is the vector, written with its root. No square roots in sight: only squares and products. "
                 "The vector is quadratic in the spinor.", FadeIn(c), Create(rc))
        d = MathTex(r"x_1^2 + x_2^2 = (\psi_1^2 + \psi_2^2)^2", r"\quad\Longrightarrow\quad", r"|\vec x| = |\psi|^2",
                    font_size=FS).next_to(rc, DOWN, buff=0.5)
        self.say("And lengths behave: the length of the vector is the length of the root, squared.", Write(d))
        self.clear(a, b, d, hold=0.6)
        self.play(VGroup(c, rc).animate.move_to(2.7 * UP), run_time=0.8)

        # ---- matrices
        m1 = MathTex(r"x_1 = \begin{pmatrix}\psi_1 & \psi_2\end{pmatrix}", r"\begin{pmatrix}1&0\\0&-1\end{pmatrix}",
                     r"\begin{pmatrix}\psi_1\\ \psi_2\end{pmatrix}", font_size=FS)
        m2 = MathTex(r"x_2 = \begin{pmatrix}\psi_1 & \psi_2\end{pmatrix}", r"\begin{pmatrix}0&1\\1&0\end{pmatrix}",
                     r"\begin{pmatrix}\psi_1\\ \psi_2\end{pmatrix}", font_size=FS)
        mm = VGroup(m1, m2).arrange(RIGHT, buff=1.0).move_to(0.6 * UP)
        for m in (m1, m2):
            m[1].set_color(GOLD)
        g1 = MathTex(r"\gamma_1", font_size=38, color=GOLD).next_to(m1[1], DOWN, buff=0.25)
        g2 = MathTex(r"\gamma_2", font_size=38, color=GOLD).next_to(m2[1], DOWN, buff=0.25)
        self.say("Now let us forget complex numbers, and write the spinor as a column of two real numbers. Each "
                 "component of the vector is then the column, a two by two matrix, and the column again.",
                 FadeIn(mm), run_time=2.5)
        self.say("Call these two matrices gamma one and gamma two.", FadeIn(g1), FadeIn(g2))
        rec = MathTex(r"x_\mu = \psi^{\mathsf T}\,\gamma_\mu\,\psi", font_size=50, color=VEC).move_to(1.25 * DOWN)
        self.say("One compact formula: x mu equals psi transpose, gamma mu, psi.", Write(rec),
                 speech="One compact formula: x mu equals psi, gamma mu, psi.")
        self.clear(mm, g1, g2, VGroup(c, rc), hold=0.4)
        self.play(rec.animate.move_to(2.8 * UP), run_time=0.8)

        # ---- règles
        r1 = MathTex(r"\gamma_1^2 = \gamma_2^2 = \mathbf 1", font_size=FS, color=GOLD)
        r2 = MathTex(r"\gamma_1\gamma_2 = \begin{pmatrix}0&1\\-1&0\end{pmatrix} = -\,\gamma_2\gamma_1", font_size=FS, color=GOLD)
        rules = VGroup(r1, r2).arrange(DOWN, buff=0.4).move_to(1.2 * UP)
        self.say("What is special about these two matrices? Two things. Each one squares to the identity.", Write(r1))
        self.say("And they anticommute: gamma one gamma two is minus gamma two gamma one. Swapping them costs a sign.",
                 Write(r2))
        self.say("Why these rules? Here is the beautiful part.")
        p = MathTex(r"(x_1\gamma_1 + x_2\gamma_2)^2", r"= x_1^2\,\gamma_1^2 + x_2^2\,\gamma_2^2",
                    r"+ x_1x_2\,(\gamma_1\gamma_2 + \gamma_2\gamma_1)", font_size=38).move_to(0.75 * DOWN)
        self.say("Combine the matrices with the components of a vector, and square.", Write(p[0]))
        self.say("The squares give x one squared plus x two squared, because each gamma squares to one.", Write(p[1]))
        self.say("And the cross terms cancel exactly, because the matrices anticommute.", Write(p[2]))
        res = MathTex(r"(x_1\gamma_1 + x_2\gamma_2)^2 = (x_1^2 + x_2^2)\,\mathbf 1", font_size=46, color=VEC).move_to(2.1 * DOWN)
        rr = SurroundingRectangle(res, color=VEC, buff=0.18)
        self.say("What is left is Pythagoras: the length of the vector, squared.", Write(res), Create(rr))
        cap = Tex(r"$x_1\gamma_1 + x_2\gamma_2$ is a square root of $x_1^2 + x_2^2$", font_size=34, color=MUTED).move_to(3.1 * DOWN)
        self.say("So the gammas are square roots too: they take the square root of the length itself, as a matrix. "
                 "Clifford's rules are exactly what makes this work.", FadeIn(cap))
        self.clear(rec, rules, p, res, rr, cap, hold=0.6)
        recipe = VGroup(Tex(r"The recipe, in any dimension $n$", font_size=42, color=FG),
                        Tex(r"1. find $n$ matrices with $\gamma_\mu^2 = \mathbf 1$ and $\gamma_\mu\gamma_\nu = -\gamma_\nu\gamma_\mu$",
                            font_size=36, color=GOLD),
                        Tex(r"2. a spinor $\psi$ is a column the matrices act on", font_size=36, color=SPIN),
                        Tex(r"3. its vector is $x_\mu = \psi^\dagger\gamma_\mu\psi$", font_size=36, color=VEC)
                        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        self.say("And this recipe no longer mentions complex numbers or angles. Find one matrix per direction, each "
                 "squaring to one, all anticommuting.", FadeIn(recipe[0]), FadeIn(recipe[1]))
        self.say("A spinor is a column these matrices act on. And its vector comes out of a quadratic formula.",
                 FadeIn(recipe[2]), FadeIn(recipe[3]))
        self.say("Let us try it in three dimensions.")
        self.clear(recipe, self.chapter_tag, hold=0.4)
        self.chapter_tag = None
