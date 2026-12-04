"""s02 · Seconde quantification d'un opérateur à une particule : Â = Σ A_αβ a_α† a_β (détruire en β, pondérer, recréer
en α) ; nombre, impulsion, énergie cinétique (diagonaux) ; potentiel V̂ = Σ Ṽ_{p1−p2} a†_{p1} a_{p2} (non diagonal : la
particule passe de p2 à p1) ; exemple à trois niveaux : fondamental E0 − 3V/2, superposition 1:1:1 (validé)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e04 import three_level
from manim import LaggedStart, CurvedArrow, Indicate, Rectangle


class SecondQuantized(Narrated):
    def construct(self):
        self.chapter("4.2 · Upgrading an operator")
        A = eq(r"\hat{\mathcal A} = \sum_{\alpha\beta} \mathcal A_{\alpha\beta}\;\hat a^\dagger_\alpha\,\hat a_\beta", size=56,
               color=GOLD).move_to([-2.6, 1.0, 0])
        self.say("In ordinary quantum mechanics, an operator acts on the state of one particle, with matrix elements A "
                 "alpha beta. Upgrading it to many particles is remarkably compact.", Write(A), run_time=2.0)
        self.play(Create(keybox(A)), run_time=0.6)
        # diagramme du processus
        cx = 3.6
        blob = Circle(radius=0.45, color=GOLD, fill_color=GOLD, fill_opacity=0.25).move_to([cx, 0.6, 0])
        ab = MathTex(r"\mathcal A_{\alpha\beta}", font_size=34).next_to(blob, RIGHT, buff=0.2)
        lin = VGroup(Arrow([cx, -1.9, 0], blob.get_bottom(), buff=0.05, color=BLUE, stroke_width=4),
                     Arrow(blob.get_top(), [cx, 3.0, 0], buff=0.05, color=GOLD, stroke_width=4))
        lb = VGroup(MathTex(r"\hat a_\beta", font_size=34, color=BLUE).next_to([cx, -1.3, 0], LEFT, buff=0.25),
                    MathTex(r"\hat a^\dagger_\alpha", font_size=34, color=GOLD).next_to([cx, 2.4, 0], LEFT, buff=0.25))
        self.say("Read it from right to left: remove a particle from state beta, weigh the process by A alpha beta, and "
                 "put the particle back in state alpha. Summed over all such processes.", Create(lin), FadeIn(blob),
                 FadeIn(ab), FadeIn(lb))
        dot = Dot([cx, -1.9, 0], radius=0.12, color=FG)
        self.play(FadeIn(dot), run_time=0.3)
        self.play(dot.animate.move_to(blob.get_center()), run_time=0.8)
        self.play(dot.animate.move_to([cx, 3.0, 0]).set_color(GOLD), run_time=0.8)
        self.play(FadeOut(dot), run_time=0.3)
        ex = aligned([(r"\hat n", r"\sum_\alpha \hat a^\dagger_\alpha\hat a_\alpha"),
                      (r"\hat{\vb P}", r"\sum_{\vb p}\vb p\;\hat a^\dagger_{\vb p}\hat a_{\vb p}"),
                      (r"\hat H_{\text{kin}}", r"\sum_{\vb p}\frac{\vb p^2}{2m}\;\hat a^\dagger_{\vb p}\hat a_{\vb p}")],
                     size=38, buff=0.3).move_to([-2.6, -2.0, 0])
        self.say("Examples. The identity becomes the total number of particles. Momentum becomes the sum of every "
                 "particle's momentum. Kinetic energy, the sum of every particle's kinetic energy. These are diagonal: "
                 "they only count.", FadeOut(A), FadeOut(*[m for m in self.mobjects if m.__class__.__name__ == "SurroundingRectangle"]),
                 Write(ex), run_time=2.5)
        self.clear(hold=0.4)

        # ---------- potentiel : non diagonal
        V = eq(r"\hat V = \int \dd^3x\;\hat\psi^\dagger(\vb x)\,V(\vb x)\,\hat\psi(\vb x)"
               r" = \sum_{\vb p_1\vb p_2}\tilde V_{\vb p_1 - \vb p_2}\;\hat a^\dagger_{\vb p_1}\hat a_{\vb p_2}", size=40, at=2.5)
        self.say("A potential energy is more interesting. In momentum language, it removes a particle with momentum p "
                 "two, and puts it back with momentum p one, with an amplitude given by the Fourier transform of the "
                 "potential.", Write(V), run_time=2.5)
        xs = [-4.0 + 2.0 * i for i in range(5)]
        axl = VGroup(Line([-5.0, -1.4, 0], [5.0, -1.4, 0], color=MUTED, stroke_width=2.5),
                     *[MathTex(rf"p_{i + 1}", font_size=30, color=MUTED).next_to([x, -1.4, 0], DOWN, buff=0.15) for i, x in enumerate(xs)])
        d = Dot([xs[3], -1.1, 0], radius=0.14, color=GOLD)
        self.play(Create(axl), FadeIn(d), run_time=0.8)
        arr = CurvedArrow([xs[3], -0.8, 0], [xs[1], -0.8, 0], angle=0.9, color=PURPLE, stroke_width=3)
        vl = MathTex(r"\tilde V_{\vb p_2 - \vb p_4}", font_size=34, color=PURPLE).next_to(arr, UP, buff=0.1)
        self.say("The particle is kicked from one momentum to another: the potential scatters it.", Create(arr),
                 FadeIn(vl), d.animate.move_to([xs[1], -1.1, 0]), run_time=1.8)
        self.clear(hold=0.4)

        # ---------- exemple à trois niveaux
        H = eq(r"\hat H = E_0\sum_{p}\hat d^\dagger_p\hat d_p - \frac{V}{2}\sum_{p_1p_2}\hat d^\dagger_{p_1}\hat d_{p_2}", size=40,
               at=2.6)
        Hm = eq(r"H = E_0\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix} - \frac V2\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}",
                size=36).move_to([-3.2, 0.5, 0])
        self.say("Here is a tiny example: three momentum states, all with the same energy, and a potential that can "
                 "move a particle from any state to any other.", Write(H))
        self.say("With one particle, the operator becomes a three by three matrix.", Write(Hm))
        ax, al = plain_axes((0, 1.05), (-0.7, 1.3), 4.2, 3.2, xl="V", yl="E", fs=30)
        VGroup(ax, al).move_to([3.6, -0.3, 0])
        Vs = np.linspace(0, 1.0, 60)
        Ev = np.array([np.linalg.eigvalsh(three_level(v)) for v in Vs])
        lines = VGroup(curve(ax, Vs, Ev[:, 0], GOLD, 3.5), curve(ax, Vs, Ev[:, 1], MUTED, 3), curve(ax, Vs, Ev[:, 2], MUTED, 3))
        gl = MathTex(r"E_0 - \tfrac32 V", font_size=30, color=GOLD).next_to(ax.c2p(1.0, Ev[-1, 0]), RIGHT, buff=0.1)
        self.say("As the potential is switched on, two levels stay at E zero, but one is pushed down, to E zero minus "
                 "three halves V.", Create(ax), FadeIn(al), Create(lines), FadeIn(gl), run_time=2.0)
        gs = eq(r"|\Omega\rangle = \frac{1}{\sqrt3}\big(|100\rangle + |010\rangle + |001\rangle\big)", size=38, color=GOLD).move_to([-3.2, -2.3, 0])
        self.say("The new ground state is an equal mixture of all three: the particle no longer has a definite "
                 "momentum. The potential has mixed them.", Write(gs))
        self.clear(hold=0.8)
