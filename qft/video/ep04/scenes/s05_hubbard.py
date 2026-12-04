"""s05 · Modèle de Hubbard : H = −t Σ c†_{iσ}c_{jσ} + U Σ n_{i↑}n_{i↓}. Deux sites : un électron → E = −t (état liant) ;
deux électrons de spins opposés : 4 configurations, poids du fondamental en direct (diagonalisation exacte à partir des
opérateurs), E0 = U/2 − ½√(U² + 16t²), → −4t²/U ; la double occupation s'effondre quand U grandit."""
from qc import (Narrated, np, VGroup, Line, Dot, Rectangle, RoundedRectangle, MathTex, Tex, FadeIn, FadeOut, Create,
                Write, ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e04 import hubbard2_weights, hubbard2_formula
from manim import LaggedStart, smooth, linear, DashedVMobject, Arrow

UG = np.linspace(0, 20, 201)
WG = np.array([hubbard2_weights(u) for u in UG])
CONF = [("ud", ""), ("u", "d"), ("d", "u"), ("", "ud")]


def spins(s, c):
    g = VGroup()
    for k, ch in enumerate(s):
        off = (k - (len(s) - 1) / 2) * 0.28
        if ch == "u":
            g.add(Arrow(c + np.array([off, -0.22, 0]), c + np.array([off, 0.22, 0]), buff=0, color=TEAL, stroke_width=4,
                        max_tip_length_to_length_ratio=0.35))
        else:
            g.add(Arrow(c + np.array([off, 0.22, 0]), c + np.array([off, -0.22, 0]), buff=0, color=PURPLE, stroke_width=4,
                        max_tip_length_to_length_ratio=0.35))
    return g


def config(k, center):
    a, b = CONF[k]
    boxes = VGroup(*[RoundedRectangle(width=0.8, height=0.8, corner_radius=0.1, color=MUTED, stroke_width=2)
                     .move_to(center + dx * RIGHT) for dx in (-0.5, 0.5)])
    return VGroup(boxes, spins(a, center - 0.5 * RIGHT), spins(b, center + 0.5 * RIGHT))


class Hubbard(Narrated):
    def construct(self):
        self.chapter("4.5 · The Hubbard model")
        H = eq(r"\hat H = -t\sum_{\langle ij\rangle,\sigma}\hat c^\dagger_{i\sigma}\hat c_{j\sigma}"
               r" + U\sum_i \hat n_{i\uparrow}\hat n_{i\downarrow}", size=F_EQ + 2, color=GOLD, at=2.6)
        self.say("Combine hopping with interactions and you get one of the most important models in solid state "
                 "physics, the Hubbard model. Electrons hop between neighbouring sites, keeping their spin, up or down.",
                 Write(H), run_time=2.5)
        self.play(Create(keybox(H)), run_time=0.6)
        Ul = caption(r"$U$: energy cost of two electrons on the same site (Pauli: they must have opposite spins)",
                     size=F_TXT).next_to(H, DOWN, buff=0.35)
        self.say("And when two electrons sit on the same site, which Pauli allows only for opposite spins, they repel "
                 "each other and pay an energy U. Hopping wants to spread electrons out; U wants to keep them apart.",
                 FadeIn(Ul))
        self.play(FadeOut(Ul), run_time=0.4)
        # ---------- deux sites, deux électrons
        xs = [-5.2, -2.6, 0.0, 2.6]
        cfg = VGroup(*[config(k, np.array([x, 0.7, 0])) for k, x in enumerate(xs)])
        self.say("Take the smallest possible lattice: two sites, with one spin-up and one spin-down electron. There are "
                 "four arrangements: both on the left, one on each side in two ways, or both on the right.",
                 LaggedStart(*[FadeIn(c) for c in cfg], lag_ratio=0.3), run_time=2.0)
        Ut = ValueTracker(0.0)
        base = -1.9

        def bars():
            w = np.array([np.interp(Ut.get_value(), UG, WG[:, k]) for k in range(4)])
            g = VGroup(Line([xs[0] - 1.0, base, 0], [xs[-1] + 1.0, base, 0], color=MUTED, stroke_width=1.5))
            for k, x in enumerate(xs):
                h = 3.2 * w[k]
                col = RED if k in (0, 3) else GOLD
                if h > 1e-3:
                    g.add(Rectangle(width=0.9, height=h, stroke_width=0, fill_color=col, fill_opacity=0.85)
                          .move_to([x, base + h / 2, 0]))
                g.add(MathTex(f"{w[k]:.2f}", font_size=28, color=col).move_to([x, base - 0.35, 0]))
            return g
        B = always_redraw(bars)
        cfg.shift(0.45 * UP)
        wl = caption("probability of each arrangement in the ground state", size=F_TXT).move_to([-1.3, -3.25, 0])
        self.add(B)
        self.say("With no repulsion, U equals zero, the ground state spreads evenly over all four. Half of the time, "
                 "both electrons share a site.", FadeIn(wl))
        ax, al = plain_axes((0, 20.5), (-2.1, 0.2), 2.6, 3.4, xl="U/t", fs=26)
        VGroup(ax, al).move_to([5.3, 0.0, 0])
        Uf = np.linspace(0, 20, 200)
        ec = curve(ax, Uf, hubbard2_formula(Uf), GOLD, 3)
        Ua = np.linspace(2.5, 20, 100)
        asy = DashedVMobject(curve(ax, Ua, -4 / Ua, FG, 2), num_dashes=25)
        el = MathTex(r"E_0", font_size=28, color=GOLD).next_to(ax, UP, buff=0.1)
        dt = always_redraw(lambda: Dot(ax.c2p(Ut.get_value(), hubbard2_formula(Ut.get_value())), radius=0.07, color=GOLD))
        Ur = always_redraw(lambda: MathTex(rf"U = {Ut.get_value():.1f}\,t", font_size=32, color=FG).move_to([5.3, 2.4, 0]))
        self.add(dt, Ur)
        self.during("Now switch on the repulsion. The doubly occupied arrangements, in red, are pushed out. The "
                    "electrons learn to keep to their own sites, one on each.", Create(ax), FadeIn(al), Create(ec),
                    FadeIn(el), Ut.animate.set_value(20.0), rate_func=smooth)
        E0 = eq(r"E_0 = \frac U2 - \frac12\sqrt{U^2 + 16t^2}\;\approx\;-\frac{4t^2}{U}", size=34, color=GOLD).move_to([0, 3.35, 0])
        self.play(FadeOut(H), FadeOut(*[m for m in self.mobjects if m.__class__.__name__ == "SurroundingRectangle"]),
                  run_time=0.4)
        self.say("The exact ground-state energy follows from a four by four matrix. For strong repulsion it tends to "
                 "minus four t squared over U, the dashed curve: the electrons stay apart, and gain only a little "
                 "energy from brief, virtual hops onto each other's site.", Write(E0), Create(asy), run_time=2.5)
        self.clear(hold=0.8)
        self.remove(B, dt, Ur)
