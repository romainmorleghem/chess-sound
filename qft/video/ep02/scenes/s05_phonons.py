"""s05 · Phonons : chaîne de N = 12 atomes reliés par des ressorts (anneau, m = K = a = 1), déplacements dessinés
verticalement. Mouvement désordonné (couplé) ; un mode propre garde sa forme et oscille à une seule fréquence ;
relation de dispersion ω_k = 2|sin(ka/2)| ; tout mouvement = somme de modes indépendants (barres oscillant chacune à
sa fréquence, la somme redonne la chaîne exactement) ; H = Σ ħω_k (a_k†a_k + ½) : les quanta sont des phonons."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, Rectangle, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e02 import chain_modes, chain_evolve, omega_k
from d02 import zigzag
from manim import linear, smooth, LaggedStart, ArcBetweenPoints

N = 12
XJ = np.linspace(-5.5, 5.5, N)
YC = 2.1
SC = 1.1                                     # échelle d'affichage des déplacements


def chain(u, color=TEAL):
    pts = [np.array([x, YC + SC * v, 0]) for x, v in zip(XJ, u)]
    g = VGroup(*[zigzag(pts[j], pts[j + 1], n=5, w=0.09, width=2) for j in range(N - 1)])
    g.add(*[Dot(p, radius=0.13, color=color) for p in pts])
    return g


class Phonons(Narrated):
    def construct(self):
        self.chapter("2.5 · Phonons")
        rng = np.random.default_rng(4)
        u0 = rng.normal(size=N) * 0.3
        u0 -= u0.mean()
        M = chain_modes(u0)
        T = ValueTracker(0.0)
        ring = ArcBetweenPoints(np.array([XJ[-1], YC - 0.4, 0]), np.array([XJ[0], YC - 0.4, 0]), angle=-0.5,
                                color=MUTED, stroke_width=1.5).set_fill(opacity=0).set_stroke(opacity=0.6)
        ringl = caption(r"(the two ends are joined: a ring)", size=F_NOTE).next_to(ring, DOWN, buff=0.05)
        C = always_redraw(lambda: chain(chain_evolve(M, T.get_value())))
        self.add(C)
        self.during("Now the real thing. A chain of atoms, each tied to its neighbours by springs. Shake them at random "
                    "and let go. The motion is a mess: each atom pulls on the next, and the oscillators are coupled.",
                    FadeIn(C), FadeIn(ring), FadeIn(ringl), T.animate.set_value(10.0), rate_func=linear)
        Hc = eq(r"\hat H = \sum_j \frac{\hat p_j^2}{2m} + \frac12 K\big(\hat x_{j+1} - \hat x_j\big)^2", size=40).move_to([0, -0.6, 0])
        self.during("The energy now contains differences between neighbours, so no atom can be treated on its own.",
                    Write(Hc), T.animate.set_value(15.0), rate_func=linear)
        self.play(FadeOut(Hc), run_time=0.5)

        # ---------- modes propres
        ax, al = plain_axes((-np.pi, np.pi), (0, 2.25), 6.0, 2.6, xl="k", fs=30)
        VGroup(ax, al).move_to([-3.4, -1.9, 0])
        K = np.linspace(-np.pi, np.pi, 300)
        disp = curve(ax, K, omega_k(K), GOLD, 3)
        ks = M["k"]
        kd = VGroup(*[Dot(ax.c2p(k, omega_k(k)), radius=0.07, color=FG) for k in ks])
        dl = eq(r"\omega_k = 2\sqrt{K/m}\,\Big|\sin\frac{ka}{2}\Big|", size=36, color=GOLD).next_to(ax, UP, buff=0.15)
        ticks = VGroup(*[MathTex(s, font_size=26, color=MUTED).next_to(ax.c2p(v, 0), DOWN, buff=0.12)
                         for v, s in ((-np.pi, r"-\pi/a"), (0, "0"), (np.pi, r"\pi/a"))])

        def mode(m):
            k = 2 * np.pi * m / N
            return {"k": np.array([k]), "c": np.array([0.45]), "N": N}
        mm = {"m": 1}
        T2 = ValueTracker(0.0)
        self.remove(C)
        C2 = always_redraw(lambda: chain(chain_evolve(mode(mm["m"]), T2.get_value())))
        hl = always_redraw(lambda: Dot(ax.c2p(2 * np.pi * mm["m"] / N, omega_k(2 * np.pi * mm["m"] / N)), radius=0.12,
                                       color=TEAL))
        self.add(C2)
        self.during("But there are special motions. Start the chain in the shape of a wave, and it keeps that shape: "
                    "every atom swings in step, at one single frequency. This is a normal mode.",
                    T2.animate.set_value(8.0), rate_func=linear)
        self.add(hl)
        self.during("Each mode is labelled by its wavenumber k, and its frequency follows this curve, the dispersion "
                    "relation. A long, lazy wave swings slowly.", Create(ax), FadeIn(al), FadeIn(ticks), Create(disp),
                    FadeIn(kd), Write(dl), T2.animate.set_value(16.0), rate_func=linear)
        mm["m"] = 4
        T2.set_value(0.0)
        self.during("A short wave swings much faster. On a ring of twelve atoms, there are exactly twelve modes.",
                    T2.animate.set_value(9.0), rate_func=linear)
        self.remove(C2, hl)

        # ---------- tout mouvement = somme de modes indépendants
        bx, bl = plain_axes((-np.pi, np.pi), (-0.2, 0.2), 6.0, 2.6, xl="k", fs=30)
        VGroup(bx, bl).move_to([3.4, -1.9, 0])
        bt = Tex(r"mode amplitudes", font_size=F_TXT, color=MUTED).next_to(bx, UP, buff=0.15).align_to(dl, DOWN)
        T.set_value(0.0)

        def bars():
            t = T.get_value()
            g = VGroup()
            for k, c in zip(ks, M["c"]):
                h = (c * np.cos(omega_k(k) * t)).real
                y0, y1 = bx.c2p(k, 0)[1], bx.c2p(k, h)[1]
                g.add(Line([bx.c2p(k, 0)[0], y0, 0], [bx.c2p(k, 0)[0], y1, 0], color=TEAL, stroke_width=7))
            return g
        Bs = always_redraw(bars)
        C = always_redraw(lambda: chain(chain_evolve(M, T.get_value())))
        self.add(C, Bs)
        self.during("Now the key fact. The messy motion is nothing but a sum of these twelve modes. Each mode amplitude "
                    "swings on its own, at its own frequency, ignoring all the others. Add them up, and you get back the "
                    "chain, exactly.", Create(bx), FadeIn(bl), FadeIn(bt), T.animate.set_value(14.0), rate_func=linear)
        self.clear(ax, al, ticks, disp, kd, dl, bx, bl, bt, Bs, hold=0.2)
        self.remove(Bs)
        Hk = eq(r"\hat H = \sum_k \hbar\omega_k\Big(\hat a_k^\dagger\hat a_k + \frac12\Big)", size=56, color=GOLD).move_to([0, -0.9, 0])
        same = caption(r"exactly the independent oscillators of the previous section", size=F_TXT).next_to(Hk, DOWN, buff=0.35)
        self.during("Do the same change of variables in quantum mechanics, a Fourier transform, and the coupled chain "
                    "becomes a sum of independent oscillators, one per mode, each with its own creation and annihilation "
                    "operators.", Write(Hk), FadeIn(same), T.animate.set_value(24.0), rate_func=linear)
        self.play(Create(keybox(Hk)), run_time=0.6)
        ph = label(r"the quanta of mode $k$, each of energy $\hbar\omega_k$, are \textbf{phonons}", size=36,
                   color=GOLD).to_edge(DOWN, buff=0.45)
        self.during("Each mode can only hold a whole number of quanta, h-bar omega k each. These quanta behave like "
                    "particles, travelling along the crystal. They are called phonons, particles of sound.", Write(ph),
                    T.animate.set_value(32.0), rate_func=linear)
        self.clear(hold=0.8)
        self.remove(C)
