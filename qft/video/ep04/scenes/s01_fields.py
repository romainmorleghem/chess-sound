"""s01 · Opérateurs de champ : ψ†(x) = V^{-1/2} Σ a_p† e^{−ip·x}, ψ(x) ; ⟨y|ψ†(x)|0⟩ = δ³(x − y) (noyau exact : aire 1,
hauteur (2M+1)/L) ; commutateurs ; densité ρ̂ = ψ†ψ."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e04 import kernel
from manim import linear, smooth, LaggedStart


class Fields(Narrated):
    def construct(self):
        self.chapter("4.1 · Creating a particle at a point")
        defs = aligned([(r"\hat\psi^\dagger(\vb x)", r"\frac{1}{\sqrt{\mathcal V}}\sum_{\vb p}\hat a^\dagger_{\vb p}\,\ee^{-\ii\vb p\cdot\vb x}"),
                        (r"\hat\psi(\vb x)", r"\frac{1}{\sqrt{\mathcal V}}\sum_{\vb p}\hat a_{\vb p}\,\ee^{\ii\vb p\cdot\vb x}")],
                       size=F_EQ, buff=0.4).move_to([0, 1.5, 0])
        defs[0][0].set_color(GOLD); defs[1][0].set_color(BLUE)
        self.say("This combination deserves a name. Psi dagger of x creates a particle at the point x. Its partner, "
                 "psi of x, destroys a particle at x. They are called field operators.", Write(defs), run_time=2.5)
        box = keybox(defs)
        self.play(Create(box), run_time=0.6)
        note = caption(r"($\mathcal V$: volume of the box)", size=F_TXT).next_to(defs, DOWN, buff=0.45)
        self.say("The script V is the volume of the box. Field operators are just creation and annihilation operators, "
                 "Fourier transformed from momentum to position.", FadeIn(note))
        self.clear(defs, box, note, hold=0.3)

        # ---------- la particule créée en x n'est trouvée qu'en x
        dl = eq(r"\langle \vb y|\hat\psi^\dagger(\vb x)|0\rangle = \frac{1}{\mathcal V}\sum_{\vb p}\ee^{-\ii\vb p\cdot(\vb x - \vb y)}"
                r"\;\longrightarrow\;\delta^{(3)}(\vb x - \vb y)", size=40).move_to([0, 2.6, 0])
        self.say("Check where the new particle is. The amplitude to find it at y is a sum of phases, the same sum as "
                 "before. As the box fills with more and more momenta, it becomes a Dirac delta: the particle is found "
                 "at x, and only at x.", Write(dl), run_time=2.5)
        ax, al = plain_axes((-0.5, 0.5), (-10, 85), 9.0, 3.6, xl=r"y - x", fs=30)
        VGroup(ax, al).move_to([-1.3, -1.1, 0])
        Y = np.linspace(-0.5, 0.5, 2500)
        M = ValueTracker(3)
        K = always_redraw(lambda: curve(ax, Y, kernel(Y, int(M.get_value())), GOLD, 3.5))
        rd = always_redraw(lambda: VGroup(
            MathTex(rf"\text{{height}} = {2 * int(M.get_value()) + 1}", font_size=32, color=GOLD),
            MathTex(r"\text{area} = 1.000", font_size=32, color=GREEN)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            .move_to([4.8, -0.6, 0]))
        self.add(K, rd)
        self.during("Taller and narrower, while the area under the curve stays exactly one.", Create(ax), FadeIn(al),
                    M.animate.set_value(40), rate_func=smooth)
        self.clear(dl, ax, al, K, rd, hold=0.3)
        self.remove(K, rd)

        cm = VGroup(eq(r"\big[\hat\psi(\vb x), \hat\psi^\dagger(\vb y)\big] = \delta^{(3)}(\vb x - \vb y)", size=F_EQ),
                    caption(r"bosons; for fermions, the anticommutator $\{\,,\}$", size=F_TXT),
                    eq(r"\hat\rho(\vb x) = \hat\psi^\dagger(\vb x)\,\hat\psi(\vb x)", size=F_EQ, color=GOLD),
                    caption(r"number density: how many particles at $\vb x$", size=F_TXT)).arrange(DOWN, buff=0.35)
        self.say("Field operators inherit the commutation rules: a delta function in space instead of a Kronecker "
                 "delta. And psi dagger times psi counts the particles at a point: it is the number density.",
                 LaggedStart(*[FadeIn(m) for m in cm], lag_ratio=0.4), run_time=3.0)
        self.clear(hold=0.8)
