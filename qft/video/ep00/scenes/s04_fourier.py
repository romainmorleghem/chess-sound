"""s04 · Fourier : onde plane (phaseurs), k^μ = p^μ, une bosse construite onde par onde (sommes partielles exactes),
Δx·Δk = 1/2 calculé en direct, conventions du livre (2π avec chaque dk), fonction delta (σ → 0)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e00 import phasors
from manim import LaggedStart, smooth, linear, Indicate

X = np.linspace(-6, 6, 600)
K = np.linspace(-6, 6, 600)


class Fourier(Narrated):
    def construct(self):
        self.chapter("0.4 · Fourier")
        # ---------- onde plane
        T = ValueTracker(0.0)
        k0, w0 = 1.4, 1.4
        xs = np.linspace(-6, 6, 25)
        ax, _ = plain_axes((-6.2, 6.2), (-1.3, 1.3), 12.0, 1.8)
        ax.move_to([0, -0.9, 0])
        ph = always_redraw(lambda: phasors(xs, k0 * xs - w0 * T.get_value(), 1.0, r=0.36))
        re = always_redraw(lambda: curve(ax, X, np.cos(k0 * X - w0 * T.get_value()), PURPLE, 3))
        pw = eq(r"\ee^{-\ii k\cdot x}, \qquad k\cdot x = \omega t - \vb{k}\cdot\vb{x}", size=F_EQ, at=2.6)
        self.add(ph)
        self.during("The building block of Fourier analysis is the plane wave. Picture a clock hand at every point. "
                    "The hands turn as time passes, and each one lags a little behind its neighbour.",
                    FadeIn(ph), T.animate.set_value(3.0), rate_func=linear)
        self.during("Their shadow on the horizontal is a travelling wave. Omega counts turns per unit time, k counts "
                    "turns per unit length.", Write(pw), Create(ax), FadeIn(re), T.animate.set_value(7.0),
                    rate_func=linear)
        kp = eq(r"E = \hbar\omega,\quad \vb{p} = \hbar\vb{k} \quad\Longrightarrow\quad k^\mu = (\omega, \vb{k}) = p^\mu",
                size=F_EQ - 4, at=-2.7)
        self.during("Quantum mechanics ties them to energy and momentum. With h-bar equal to one, the wave four-vector "
                    "k is the energy-momentum four-vector p. Frequency is energy; wavenumber is momentum.",
                    Write(kp), T.animate.set_value(12.0), rate_func=linear)
        self.clear(ph, re, ax, pw, kp, hold=0.3)
        self.remove(ph, re)

        # ---------- une bosse construite onde par onde
        axx, lx = plain_axes((-6, 6), (-0.3, 1.25), 9.0, 2.4, xl="x", fs=32)
        axk, lk = plain_axes((-6, 6), (0, 2.8), 9.0, 2.2, xl="k", fs=32)
        VGroup(axx, lx).move_to([-1.5, 1.6, 0]); VGroup(axk, lk).move_to([-1.5, -2.0, 0])
        tx = MathTex(r"f(x)", font_size=36, color=GOLD).next_to(axx, RIGHT, buff=0.6).shift(0.6 * UP)
        tk = MathTex(r"\tilde f(k)", font_size=36, color=TEAL).next_to(axk, RIGHT, buff=0.6).shift(0.6 * UP)
        dk = 0.25
        kj = dk * np.arange(-24, 25)
        ft = lambda k, s: np.sqrt(2 * np.pi) * s * np.exp(-(s * k) ** 2 / 2)          # noqa: E731
        N = ValueTracker(0)

        def partial():
            n = int(round(N.get_value()))
            sel = np.abs(kj) <= n * dk + 1e-9
            return (ft(kj[sel], 1.0)[:, None] * np.cos(np.outer(kj[sel], X))).sum(0) * dk / (2 * np.pi)

        def bars():
            n = int(round(N.get_value()))
            g = VGroup()
            for k in kj[np.abs(kj) <= n * dk + 1e-9]:
                g.add(Line(axk.c2p(k, 0), axk.c2p(k, ft(k, 1.0)), color=TEAL, stroke_width=3))
            return g
        target = curve(axx, X, np.exp(-X ** 2 / 2), MUTED, 2, 0.6)
        fx = always_redraw(lambda: curve(axx, X, partial(), GOLD, 3.5))
        fk = always_redraw(bars)
        self.say("Now the magic. Add plane waves together, with the right weights, and you can build any shape. "
                 "Here is a smooth bump, and below it, the weight of each wave.", Create(axx), Create(axk), FadeIn(lx),
                 FadeIn(lk), FadeIn(tx), FadeIn(tk), FadeIn(target))
        self.add(fx, fk)
        self.during("Start with the slowest wave, then add faster and faster ones. Each new wave cancels a little more "
                    "of the field away from the centre.", N.animate.set_value(16), rate_func=linear)
        self.remove(fx, fk)
        S = ValueTracker(1.0)
        fx2 = always_redraw(lambda: curve(axx, X, np.exp(-X ** 2 / (2 * S.get_value() ** 2)), GOLD, 3.5))
        fk2 = always_redraw(lambda: curve(axk, K, ft(K, S.get_value()), TEAL, 3.5))

        def widths():
            s = S.get_value()
            px = np.exp(-X ** 2 / s ** 2); pk = ft(K, s) ** 2
            return np.sqrt((px * X ** 2).sum() / px.sum()) * np.sqrt((pk * K ** 2).sum() / pk.sum())
        prod = DecimalNumber(widths(), num_decimal_places=3, font_size=40, color=GREEN)
        prod.add_updater(lambda m: m.set_value(widths()))
        pr = VGroup(MathTex(r"\Delta x\,\Delta k =", font_size=40, color=GREEN), prod).arrange(RIGHT, buff=0.15)
        pr.move_to([4.6, -0.2, 0])
        self.add(fx2, fk2)
        self.remove(target)
        self.during("Squeeze the bump, and you need more and more waves: its spectrum spreads out. Widen it, and the "
                    "spectrum narrows. The product of the two widths stays fixed at one half.",
                    FadeIn(pr), S.animate.set_value(0.45), rate_func=smooth)
        self.play(S.animate.set_value(2.2), run_time=2.5)
        self.say("With k equal to momentum, that is the uncertainty principle, already hiding inside Fourier analysis.",
                 S.animate.set_value(1.0), run_time=2.0)
        self.clear(axx, axk, lx, lk, tx, tk, fx2, fk2, pr, hold=0.3)
        self.remove(fx2, fk2)

        # ---------- conventions
        c1 = eq(r"\tilde f(k) = \int \dd^4x\; \ee^{\ii k\cdot x} f(x)", size=F_EQ + 4)
        c2 = eq(r"f(x) = \int \frac{\dd^4k}{(2\pi)^4}\; \ee^{-\ii k\cdot x}\, \tilde f(k)", size=F_EQ + 4)
        C = VGroup(c1, c2).arrange(DOWN, buff=0.5).move_to([0, 1.2, 0])
        self.say("In four dimensions, the book's convention reads like this. Going to k, integrate over all of "
                 "spacetime with the phase e to the i k dot x.", Write(c1))
        self.say("Coming back, integrate over all four-momenta, with the opposite phase, and a factor two pi for each "
                 "of the four integrals.", Write(c2))
        rule = label(r"every $\dd k$ comes with a $2\pi$", size=40, color=GOLD).move_to([0, -1.3, 0])
        warn = caption(r"$(2\pi)^4$ upstairs instead of downstairs: off by $(2\pi)^8 \approx 2.5$ million",
                       size=F_TXT).next_to(rule, DOWN, buff=0.45)
        self.say("One rule of thumb keeps you safe: every d k comes with a two pi. Put the two pi to the fourth on the "
                 "wrong floor, and your answer is off by two and a half million.", Write(rule), FadeIn(warn))
        self.play(Create(keybox(rule)), run_time=0.6)
        self.clear(C, rule, warn, *[m for m in self.mobjects if m.__class__.__name__ == "SurroundingRectangle"], hold=0.6)

        # ---------- delta
        axx, lx = plain_axes((-3, 3), (0, 2.4), 5.4, 3.2, xl="x", fs=32)
        axk, lk = plain_axes((-12, 12), (0, 1.3), 5.4, 3.2, xl="k", fs=32)
        VGroup(axx, lx).move_to([-3.4, 0.2, 0]); VGroup(axk, lk).move_to([3.4, 0.2, 0])
        Xd = np.linspace(-3, 3, 800); Kd = np.linspace(-12, 12, 600)
        Sd = ValueTracker(1.0)
        gx = always_redraw(lambda: curve(axx, Xd, np.minimum(np.exp(-Xd ** 2 / (2 * Sd.get_value() ** 2))
                                                             / (np.sqrt(2 * np.pi) * Sd.get_value()), 2.4), GOLD, 3.5))
        gk = always_redraw(lambda: curve(axk, Kd, np.exp(-(Sd.get_value() * Kd) ** 2 / 2), TEAL, 3.5))
        area = caption(r"area $= 1$", size=F_TXT, color=GOLD).next_to(axx, UP, buff=0.1)
        self.say("Last tool. Take a bump of area one, and squeeze it to nothing. In the limit, it is the Dirac delta "
                 "function: zero everywhere except at one point, yet still of area one.", Create(axx), Create(axk),
                 FadeIn(lx), FadeIn(lk), FadeIn(gx), FadeIn(gk), FadeIn(area))
        self.during("Its Fourier transform flattens out to exactly one: a perfectly localized spike contains every "
                    "wave, in equal amounts.", Sd.animate.set_value(0.06), rate_func=smooth)
        d1 = eq(r"\tilde\delta(k) = 1, \qquad \int\frac{\dd^4k}{(2\pi)^4}\,\ee^{-\ii k\cdot x} = \delta^{(4)}(x)",
                size=F_EQ, at=-2.8)
        self.say("Read backwards, an integral over all plane waves gives a delta function. We will use this identity "
                 "again and again.", Write(d1))
        self.play(Create(keybox(d1)), run_time=0.6)
        self.clear(hold=0.8)
