"""s10 · The Moyal bracket: ∂W/∂t = {{H, W}}, Poisson deformed by ħ; ħ → 0 on the pendulum (ħ = 0.3, 0.15, 0.06) and
blurring by one quantum pixel (W ↦ positive, close to classical)."""
from qc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, Line, Arrow, VMobject, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE,
                UP, DOWN, LEFT, RIGHT, PI, image_on, set_rgb, pend_panel, sign_legend)
from qsim import colorize
import qdata
from scipy.ndimage import gaussian_filter
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, Group, LaggedStart


def smooth_by_pixel(W, hbar, xs, ps):
    """Convolution par la gaussienne d'un état cohérent (variances ħ/2) : donne la fonction de Husimi, positive."""
    s = np.sqrt(hbar / 2)
    return gaussian_filter(W, [s / (ps[1] - ps[0]), s / (xs[1] - xs[0])], mode="constant")


class Moyal(Narrated):
    def construct(self):
        self.chapter("10 · The Moyal bracket")
        rec = VGroup(Tex(r"Hamiltonian video: \ $\dfrac{\partial\rho}{\partial t} = \{H, \rho\}$, \ "
                         r"$\{f, g\} = \dfrac{\partial f}{\partial x}\dfrac{\partial g}{\partial p} - \dfrac{\partial f}{\partial p}\dfrac{\partial g}{\partial x}$", font_size=32),
                     MathTex(r"\frac{\partial W}{\partial t} = \{\!\{H, W\}\!\}", font_size=50, color=GOLD),
                     MathTex(r"\{\!\{f, g\}\!\} = \frac{2}{\hbar}\, f\,\sin\!\Big(\frac{\hbar}{2}\big(\overleftarrow{\partial_x}\overrightarrow{\partial_p} - \overleftarrow{\partial_p}\overrightarrow{\partial_x}\big)\Big)\, g", font_size=40),
                     Tex(r"arrows: differentiate $f$ (left) or $g$ (right); \ expand the sine as a series", font_size=28, color=MUTED)
                     ).arrange(DOWN, buff=0.45).to_edge(UP, buff=0.9)
        self.say("In the Hamiltonian video, the classical density evolved by the Poisson bracket with H.", Write(rec[0]))
        self.say("The quantum equation we just derived can be packed in exactly the same form, with a new bracket, the "
                 "Moyal bracket, found by José Moyal in 1949.", Write(rec[1]))
        self.say("It looks frightening, but read it calmly. The little arrows say whether a derivative acts on f, on the "
                 "left, or on g, on the right. And the sine is to be expanded as a power series.", Write(rec[2:]))
        exp_ = MathTex(r"\{\!\{f, g\}\!\} = \{f, g\} \;-\; \frac{\hbar^2}{24}\Big(\partial_x^3 f\,\partial_p^3 g - 3\,\partial_x^2\partial_p f\,\partial_x\partial_p^2 g + \dots\Big) + O(\hbar^4)", font_size=34, color=TEAL).next_to(rec, DOWN, buff=0.5)
        self.say("The first term of the series is the Poisson bracket, exactly. Then come corrections in h bar squared, h "
                 "bar to the fourth, and so on. For H equals p squared over two m plus V, they reproduce the terms of the "
                 "previous chapter.", Write(exp_))
        self.say("So the Moyal bracket is the Poisson bracket, deformed by h bar. When h bar goes to zero, quantum "
                 "dynamics turns smoothly into classical dynamics.")
        self.clear(rec, exp_)
        # ħ → 0 sur le pendule
        t_show = 20.0
        cols = VGroup()
        imgs = Group()
        for j, hb in enumerate((0.3, 0.15, 0.06)):
            d = qdata.pendulum(hbar=hb) if hb == 0.15 else qdata.pendulum(hbar=hb, nframes=121)
            k = int(np.searchsorted(d["t"], t_show))
            ax, lab, tt = pend_panel(rf"$\hbar = {hb}$", GOLD, (j - 1) * 4.4 * RIGHT + 1.2 * UP, w=3.6, h=2.5)
            vmax = float(np.percentile(np.abs(d["Wq"][k]), 99.7))
            im = image_on(ax, colorize(d["Wq"][k], vmax), (-PI, PI), (-2.6, 2.6))
            Ws = smooth_by_pixel(d["Wq"][k], hb, qdata.PEND_XS, qdata.PEND_PS)
            ax2, lab2, tt2 = pend_panel(r"blurred by one pixel", TEAL, (j - 1) * 4.4 * RIGHT + 2.2 * DOWN, w=3.6, h=2.5)
            im2 = image_on(ax2, colorize(Ws, float(np.percentile(np.abs(Ws), 99.7))), (-PI, PI), (-2.6, 2.6))
            cols.add(VGroup(ax, lab, tt), VGroup(ax2, lab2, tt2)); imgs.add(im, im2)
        self.say("Let's watch this limit happen. Here is the same quantum pendulum, at the same moment, for three values of "
                 "h bar, from large to small.", *[FadeIn(cols[2 * j]) for j in range(3)], *[FadeIn(imgs[2 * j]) for j in range(3)])
        self.say("As h bar shrinks, the fringes get finer and finer, and the spiral filament of the classical flow emerges "
                 "more and more clearly.")
        self.say("Now blur each picture over one quantum pixel, the smallest area allowed by the uncertainty principle. "
                 "The fringes average out, every negative value disappears, and what remains is the classical filament, "
                 "slightly smeared.", *[FadeIn(cols[2 * j + 1]) for j in range(3)], *[FadeIn(imgs[2 * j + 1]) for j in range(3)])
        self.say("This is the deep sense in which classical mechanics emerges from quantum mechanics: it is what you see "
                 "when you cannot resolve details smaller than h bar.")
        self.clear(cols, imgs)
