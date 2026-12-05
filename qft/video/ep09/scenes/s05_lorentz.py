"""s05 · Boosts : Λ(φ) = e^{iK·φ} (rapidité), K¹ explicite ; [K¹, K²] = −iJ³ : deux boosts ne commutent pas, leur boucle
x, y, −x, −y laisse une rotation d'angle ≈ φ² (calcul matriciel exact, angle lu en direct) ; [J^i, K^j] = iε^{ijk}K^k :
groupe de Lorentz ; + translations : groupe de Poincaré ; bilan."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e09 import boost_loop, polar_rotation
from manim import smooth, LaggedStart, DashedVMobject

PH = np.linspace(0, 1.0, 101)
ANG = np.array([np.arctan2(*polar_rotation(boost_loop(p))[[2, 1], [1, 1]]) for p in PH])


class Lorentz(Narrated):
    def construct(self):
        self.chapter("9.5 · Lorentz transformations")
        b = eq(r"\Lambda(\phi) = \ee^{\ii K^1\phi} = \begin{pmatrix}\cosh\phi & \sinh\phi & 0 & 0\\ \sinh\phi & \cosh\phi & 0 & 0\\"
               r" 0&0&1&0\\0&0&0&1\end{pmatrix}", size=36, at=2.0)
        self.say("Boosts are rotations in spacetime, with the rapidity phi in place of an angle. They too are "
                 "exponentials, of three new generators, K one, K two and K three.", Write(b), run_time=2.5)
        kk = eq(r"\big[K^1, K^2\big] = -\ii J^3", size=56, color=RED, at=-0.6)
        self.say("And here is a surprise. Two boost generators do not commute, and their commutator is not a boost: it "
                 "is a rotation.", Write(kk))
        self.play(Create(keybox(kk)), run_time=0.6)
        self.clear(hold=0.3)
        ax, al = plain_axes((0, 1.05), (0, 1.45), 5.0, 3.4, xl=r"\phi", fs=30)
        VGroup(ax, al).move_to([3.0, -0.6, 0])
        F = ValueTracker(0.0)
        cr = curve(ax, PH, ANG, GOLD, 3.5)
        par = DashedVMobject(curve(ax, PH, PH ** 2, FG, 2), num_dashes=30)
        pl = MathTex(r"\phi^2", font_size=30).next_to(ax.c2p(1.0, 1.0), RIGHT, buff=0.15)
        yl = MathTex(r"\text{rotation angle}", font_size=28, color=GOLD).next_to(ax, UP, buff=0.15)
        c = np.array([-3.6, -0.6, 0])

        def cross():
            a = np.interp(F.get_value(), PH, ANG)
            u = np.array([np.cos(a), np.sin(a), 0]); v = np.array([-np.sin(a), np.cos(a), 0])
            return VGroup(Line(c - 1.6 * RIGHT, c + 1.6 * RIGHT, color=MUTED, stroke_width=1.5),
                          Line(c - 1.6 * UP, c + 1.6 * UP, color=MUTED, stroke_width=1.5),
                          Arrow(c, c + 1.6 * u, buff=0, color=GOLD, stroke_width=5), Arrow(c, c + 1.6 * v, buff=0, color=GOLD, stroke_width=5),
                          Dot(ax.c2p(F.get_value(), a), radius=0.08, color=GOLD),
                          MathTex(rf"\phi = {F.get_value():.2f},\ \ \text{{rotation}} = {np.degrees(a):.1f}^\circ", font_size=32)
                          .move_to(c + 2.3 * DOWN))
        Cr = always_redraw(cross)
        ttl = caption(r"boost along $x$, then $y$, then back along $x$, then back along $y$", size=F_TXT).to_edge(UP, buff=0.9)
        self.add(Cr)
        self.say("Take a set of axes. Boost along x, then along y, then undo the x boost, then undo the y boost. You "
                 "might expect to be back where you started.", FadeIn(ttl), Create(ax), FadeIn(al), FadeIn(yl))
        self.during("You are not. The axes come back rotated, by an angle that grows like phi squared for small boosts, "
                    "exactly as the commutator predicts. This is the Thomas-Wigner rotation.", Create(cr), Create(par),
                    FadeIn(pl), F.animate.set_value(1.0), rate_func=smooth)
        self.clear(hold=0.3)
        self.remove(Cr)
        al2 = aligned([(r"\big[J^i, J^j\big]", r"\ii\varepsilon^{ijk}J^k"), (r"\big[J^i, K^j\big]", r"\ii\varepsilon^{ijk}K^k"),
                       (r"\big[K^i, K^j\big]", r"-\ii\varepsilon^{ijk}J^k")], size=F_EQ, buff=0.3).move_to([0, 1.3, 0])
        self.say("So boosts alone do not form a group. But rotations and boosts together do: their commutators close on "
                 "each other. This is the Lorentz group. Add the translations in spacetime, and you get the Poincaré "
                 "group, the full symmetry of special relativity.", Write(al2), run_time=3.0,
                 speech="So boosts alone do not form a group. But rotations and boosts together do: their commutators close "
                        "on each other. This is the Lorentz group. Add the translations in spacetime, and you get the "
                        "Poincaré group, the full symmetry of special relativity.")
        fl = eq(r"\hat U^\dagger(\phi)\,\hat{\boldsymbol\Phi}(x)\,\hat U(\phi) = D(\phi)\,\hat{\boldsymbol\Phi}\big(\Lambda^{-1}x\big)",
                size=40, color=GOLD, at=-1.6)
        self.say("The quantum fields we are looking for must transform under all of these like local objects.", Write(fl))
        self.clear(hold=0.5)
        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"translations $\mathrm{e}^{\mathrm{i}\hat p\cdot a}$: generated by energy and momentum", TEAL),
            (r"rotations $\mathrm{e}^{-\mathrm{i}\boldsymbol J\cdot\boldsymbol\theta}$: generated by angular momentum", GOLD),
            (r"representations: scalar, vector, spin $\frac12$ (sign flip after one turn)", PURPLE),
            (r"fields: $\hat U^\dagger\hat{\boldsymbol\Phi}(x)\hat U = D\,\hat{\boldsymbol\Phi}(\Lambda^{-1}x)$", FG),
            (r"boosts $\mathrm{e}^{\mathrm{i}\boldsymbol K\cdot\boldsymbol\phi}$: $[K^1, K^2] = -\mathrm{i}J^3$, Lorentz and Poincar\'e groups", RED)]]
                     ).arrange(DOWN, buff=0.42)
        self.say("Let us take stock. Every symmetry move is a unitary exponential of a generator: momentum for "
                 "translations, angular momentum for rotations, the K's for boosts. Different objects carry different "
                 "representations of the same algebra. And two boosts can combine into a rotation.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6), run_time=7.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
