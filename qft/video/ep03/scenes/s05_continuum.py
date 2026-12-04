"""s05 · Limite continue : L grandit, les impulsions permises 2πm/L se resserrent ; δ_ij → δ³(p − q), Σ → ∫ ;
H = ∫d³p E_p a_p†a_p. Densité de deux particules |Ψ(x, y)|² = 1 ± cos((p − q)(x − y)) (L = 1, p = 2π, q = 6π) :
fermions nuls sur x = y, bosons doublés (validé)."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, Rectangle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from e03 import pair_density
from manim import LaggedStart, ReplacementTransform, ImageMobject, smooth

BG = np.array([14, 17, 22]) / 255


def density_image(D, color, w, h, center):
    c = np.array(color.to_rgb())
    t = np.clip(D / 2.0, 0, 1)[..., None]
    rgb = (255 * (BG + (c - BG) * t)).astype(np.uint8)
    img = ImageMobject(rgb[::-1])                     # y vers le haut
    img.stretch_to_fit_width(w).stretch_to_fit_height(h).move_to(center)
    return img


class Continuum(Narrated):
    def construct(self):
        self.chapter("3.5 · The continuum limit")
        ax = Line([-6.2, 1.5, 0], [6.2, 1.5, 0], color=MUTED, stroke_width=2)
        pl = MathTex("p", font_size=32, color=MUTED).next_to(ax, RIGHT, buff=0.1)
        Lt = ValueTracker(3.0)

        def comb():
            L = Lt.get_value()
            dp = 2 * np.pi / L
            ms = np.arange(-int(3 / dp), int(3 / dp) + 1)
            return VGroup(*[Dot([2.0 * m * dp, 1.5, 0], radius=0.06, color=GOLD) for m in ms])
        cb = always_redraw(comb)
        rd = always_redraw(lambda: MathTex(rf"L = {Lt.get_value():.0f}", font_size=36, color=GOLD).move_to([0, 2.5, 0]))
        self.add(cb, rd)
        self.say("So far the particles live in a box. Make the box bigger and bigger.", Create(ax), FadeIn(pl))
        self.during("The allowed momenta, spaced by two pi over L, crowd closer and closer together, until they fill "
                    "the line: momentum becomes continuous.", Lt.animate.set_value(200.0), rate_func=smooth)
        self.remove(cb, rd)
        cont = Line([-6.0, 1.5, 0], [6.0, 1.5, 0], color=GOLD, stroke_width=5)
        self.add(cont)
        tr = aligned([(r"\delta_{ij}", r"\delta^{(3)}(\vb p - \vb q)"), (r"\sum_m", r"\int \dd^3 p")], size=40, buff=0.35,
                     sep=r"\;\longrightarrow\;").move_to([0, 0.0, 0])
        self.say("Sums over states become integrals, and the Kronecker delta becomes a Dirac delta function.",
                 Write(tr))
        fin = VGroup(eq(r"\big[\hat a_{\vb p}, \hat a^\dagger_{\vb q}\big] = \delta^{(3)}(\vb p - \vb q)", size=40),
                     eq(r"\hat H = \int \dd^3 p\; E_{\vb p}\,\hat a^\dagger_{\vb p}\hat a_{\vb p}", size=F_EQ + 4, color=GOLD)
                     ).arrange(DOWN, buff=0.4).move_to([0, -2.4, 0])
        self.say("The commutator now involves a delta function, and the energy is an integral: the energy of each "
                 "momentum, times the number of particles with that momentum.", Write(fin), run_time=2.0)
        self.play(Create(keybox(fin[1])), run_time=0.6)
        self.clear(hold=0.4)

        # ---------- deux particules : bosons et fermions
        psi = eq(r"\Psi(x, y) = \frac{1}{\sqrt2}\Big[\phi_p(x)\,\phi_q(y) \pm \phi_q(x)\,\phi_p(y)\Big]", size=40, at=2.6)
        self.say("Does all this reproduce ordinary quantum mechanics? Ask for the wave function of two particles, one "
                 "with momentum p and one with momentum q. The operators give the familiar answer, symmetric with a "
                 "plus sign for bosons, antisymmetric with a minus sign for fermions.", Write(psi), run_time=2.5)
        x = np.linspace(0, 1, 240)
        X, Y = np.meshgrid(x, x)
        W = 3.6
        cb_, cf_ = np.array([-3.3, -0.85, 0]), np.array([3.3, -0.85, 0])
        Db = density_image(pair_density(X, Y, 2 * np.pi, 6 * np.pi, +1), TEAL, W, W, cb_)
        Df = density_image(pair_density(X, Y, 2 * np.pi, 6 * np.pi, -1), PURPLE, W, W, cf_)
        frames = VGroup(*[Rectangle(width=W, height=W, color=MUTED, stroke_width=1.5).move_to(c) for c in (cb_, cf_)])
        diags = VGroup(*[DashedLine(c + W / 2 * (DOWN + LEFT), c + W / 2 * (UP + RIGHT), color=FG, stroke_width=2,
                                    dash_length=0.1) for c in (cb_, cf_)])
        labs = VGroup()
        for c in (cb_, cf_):
            labs.add(MathTex("x", font_size=30, color=MUTED).next_to(c + W / 2 * DOWN, DOWN, buff=0.1),
                     MathTex("y", font_size=30, color=MUTED).next_to(c + W / 2 * LEFT, LEFT, buff=0.1))
        tb = Tex(r"bosons $(+)$", font_size=34, color=TEAL).next_to(frames[0], UP, buff=0.15)
        tf = Tex(r"fermions $(-)$", font_size=34, color=PURPLE).next_to(frames[1], UP, buff=0.15)
        self.say("Here is the probability of finding one particle at x and the other at y, for both cases.",
                 FadeIn(Db), FadeIn(Df), Create(frames), FadeIn(labs), FadeIn(tb), FadeIn(tf))
        dl = caption(r"dashed line: $x = y$, both particles at the same place", size=F_TXT).to_edge(DOWN, buff=0.25)
        self.say("Look along the diagonal, where both particles are at the same place. Fermions are never found there: "
                 "the probability is exactly zero. Bosons, on the contrary, are twice as likely to be found together. "
                 "Fermions avoid each other; bosons bunch up.", Create(diags), FadeIn(dl), run_time=2.0)
        self.clear(hold=0.8)
