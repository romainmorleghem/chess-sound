"""s03 · Liaisons fortes : électrons sautant de site en site, H = −t Σ c_i† c_{i+τ} ; anneau de 16 sites, électron parti
d'un site, évolution exacte (diagonalisation) : |ψ_j|² s'étale ; transformée de Fourier → H = Σ E_k c_k† c_k,
E_k = −2t cos ka (16 points sur la courbe) ; 2D : E_k = −2t(cos k_x a + cos k_y a), carte et ligne E = 0 (losange)."""
from qc import (Narrated, np, VGroup, Line, Dot, Circle, Rectangle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT,
                RIGHT, ORIGIN, eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e04 import ring_evolve, E2d
from manim import linear, smooth, LaggedStart, CurvedArrow, ImageMobject, Polygon, UR, DL

N = 16
C = np.array([-3.7, -0.2, 0])
R = 2.2
BGc = np.array([14, 17, 22]) / 255


def site(j):
    th = np.pi / 2 - 2 * np.pi * j / N
    return C + R * np.array([np.cos(th), np.sin(th), 0])


class TightBinding(Narrated):
    def construct(self):
        self.chapter("4.3 · Electrons hopping on a lattice")
        sites = VGroup(*[Circle(radius=0.12, color=MUTED, stroke_width=2).move_to(site(j)) for j in range(N)])
        ring = Circle(radius=R, color=GRID_C, stroke_width=1).move_to(C)
        self.say("A first application, from the physics of solids. Atoms sit on a lattice, here a ring of sixteen "
                 "sites, and electrons can hop from one atom to its neighbour.", Create(ring), FadeIn(sites))
        H = eq(r"\hat H = -t\sum_{i,\,\tau}\hat c^\dagger_i\,\hat c_{i+\tau}", size=F_EQ + 4, color=GOLD).move_to([3.3, 1.8, 0])
        out = lambda j, r=0.45: site(j) + r * (site(j) - C) / R                                   # noqa: E731
        hop = CurvedArrow(out(0), out(1), angle=-1.0, color=PURPLE, stroke_width=4)
        hl = VGroup(MathTex(r"\hat c^\dagger_{i}\hat c_{j}", font_size=34, color=PURPLE),
                    MathTex("j", font_size=28, color=MUTED).move_to(out(0, 0.0) + 0.42 * LEFT),
                    MathTex("i", font_size=28, color=MUTED).move_to(out(1, 0.0) + 0.42 * DOWN + 0.15 * LEFT))
        hl[0].next_to(hop, UR, buff=0.0)
        cap = VGroup(caption(r"destroy the electron on site $j$, recreate it on site $i$", size=F_TXT),
                     caption(r"$\tau$: nearest neighbours;\ $t$: energy saved by hopping", size=F_TXT)).arrange(DOWN, buff=0.15)
        cap.next_to(H, DOWN, buff=0.35)
        self.say("Each hop is one annihilation and one creation: destroy the electron on site j, recreate it on site "
                 "i. Hopping lets the electron spread out, which lowers its kinetic energy by an amount t.", Write(H),
                 Create(hop), FadeIn(hl), FadeIn(cap), run_time=2.5)
        T = ValueTracker(0.0)
        psi0 = np.zeros(N); psi0[0] = 1.0
        times = np.linspace(0, 9, 271)
        PS = np.array([np.abs(p) ** 2 for p in ring_evolve(psi0, times, N)])

        def blobs():
            k = int(round(np.interp(T.get_value(), times, np.arange(len(times)))))
            return VGroup(*[Dot(site(j), radius=0.06 + 0.42 * np.sqrt(PS[k, j]), color=GOLD, fill_opacity=0.9)
                            for j in range(N) if PS[k, j] > 1e-4])
        B = always_redraw(blobs)
        self.add(B)
        self.during("Put one electron on a single site and let quantum mechanics run. The probability leaks to the "
                    "neighbours, then to their neighbours, spreading both ways around the ring.", FadeOut(hop), FadeOut(hl),
                    T.animate.set_value(9.0), rate_func=linear)
        self.clear(cap, hold=0.2)

        # ---------- Fourier : diagonal en k
        Hk = eq(r"\hat H = \sum_{\vb k} E_{\vb k}\,\hat c^\dagger_{\vb k}\hat c_{\vb k},\qquad E_k = -2t\cos ka", size=38,
                color=GOLD).move_to([3.3, 0.6, 0])
        ax, al = plain_axes((-np.pi, np.pi), (-2.3, 2.3), 4.6, 2.6, xl="k", yl="E", fs=28)
        VGroup(ax, al).move_to([3.3, -1.8, 0])
        K = np.linspace(-np.pi, np.pi, 300)
        disp = curve(ax, K, -2 * np.cos(K), GOLD, 3)
        ks = 2 * np.pi * np.arange(-N // 2 + 1, N // 2 + 1) / N
        kd = VGroup(*[Dot(ax.c2p(k, -2 * np.cos(k)), radius=0.06, color=FG) for k in ks])
        self.say("The hopping operator is not diagonal: it moves electrons around. But the usual trick, a Fourier "
                 "transform from sites to wave numbers, makes it diagonal. Each wave number k gets an energy E k, minus "
                 "two t cosine k a.", Write(Hk), Create(ax), FadeIn(al), Create(disp), FadeIn(kd), run_time=3.0)
        self.say("On sixteen sites there are sixteen allowed wave numbers, exactly the sixteen energies of the "
                 "Hamiltonian. The electron's lowest state is the wave with k equals zero, spread over every site.")
        self.clear(hold=0.4)
        self.remove(B)

        # ---------- 2D
        E2 = eq(r"E_{\vb k} = -2t\,\big(\cos k_x a + \cos k_y a\big)", size=F_EQ, color=GOLD).move_to([3.4, 1.6, 0])
        n = 300
        kk = np.linspace(-np.pi, np.pi, n)
        KX, KY = np.meshgrid(kk, kk[::-1])
        E = E2d(KX, KY)
        t_ = np.abs(E / 4)[..., None]
        red, blue = np.array([0xE4, 0x57, 0x2E]) / 255, np.array([0x3F, 0x7F, 0xC8]) / 255
        rgb = np.where((E >= 0)[..., None], BGc + (red - BGc) * t_, BGc + (blue - BGc) * t_)
        img = ImageMobject((255 * rgb).astype(np.uint8))
        W = 4.6
        img.stretch_to_fit_width(W).stretch_to_fit_height(W).move_to([-3.0, -0.3, 0])
        frame = Rectangle(width=W, height=W, color=MUTED, stroke_width=1.5).move_to(img)
        c0 = img.get_center()
        diamond = Polygon(c0 + W / 2 * RIGHT, c0 + W / 2 * UP, c0 + W / 2 * LEFT, c0 + W / 2 * DOWN, color=FG, stroke_width=2.5)
        labs = VGroup(MathTex(r"k_x", font_size=30, color=MUTED).next_to(frame, DOWN, buff=0.15),
                      MathTex(r"k_y", font_size=30, color=MUTED).next_to(frame, LEFT, buff=0.15),
                      MathTex(r"-4t", font_size=28, color=BLUE).move_to(c0 + 0.35 * DOWN + 0.35 * RIGHT),
                      MathTex(r"+4t", font_size=28, color=RED).next_to(frame.get_corner(UR), DL, buff=0.15))
        self.say("On a square lattice, the energy depends on both components of the wave vector. Blue is low energy, "
                 "around the centre; red is high, in the corners.", Write(E2), FadeIn(img), Create(frame), FadeIn(labs),
                 run_time=2.0)
        e0 = caption(r"white line: $E_{\vb k} = 0$, a perfect square", size=F_TXT).next_to(E2, DOWN, buff=0.4)
        self.say("The line of zero energy is a perfect tilted square. Shapes like this, the energy landscape of "
                 "electrons in a crystal, decide whether a material conducts or not.", Create(diamond), FadeIn(e0))
        self.clear(hold=0.8)


GRID_C = "#262D38"
