"""s03 · Mort de la mécanique quantique à une particule. A(x, t) = ⟨x|e^{−iHt}|0⟩, E_p = √(p² + m²) (1D, m = 1, départ
étalé sur ε = 0.2) : forme fermée A = i m τ K1(m s)/(π s) (validée) ; |A| tracé à t croissant avec le cône de lumière :
une queue ∝ e^{−m s} hors du cône. Boîte plus petite que ~1/m : E − m ≥ 2m (L ≤ π/√8) : création de paires."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, Rectangle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, plain_axes, curve, to_scene, F_EQ, F_TXT, F_NOTE)
from e08 import amp_exact, box_energy, L_PAIR
from manim import linear, smooth, Polygon

XG = np.linspace(-8, 8, 1601)


class Death(Narrated):
    def construct(self):
        self.chapter("8.3 · The death of single-particle quantum mechanics")
        A = eq(r"\mathcal A(x, t) = \langle x|\,\ee^{-\ii\hat Ht}\,|x = 0\rangle,\qquad E_{\vb p} = \sqrt{\vb p^2 + m^2}",
               size=40, at=2.7)
        self.say("Now a simple question. A relativistic particle starts at the origin. What is the amplitude to find it, "
                 "a time t later, at a distance x greater than t, outside its light cone? Relativity says that should be "
                 "impossible.", Write(A), run_time=2.5)
        ax, al = plain_axes((-8, 8), (0, 1.05), 12.0, 4.0, xl="x", yl=r"\log|\mathcal A|", fs=30)
        VGroup(ax, al).move_to([0.3, -0.9, 0])
        T = ValueTracker(0.3)

        def plot():
            t = T.get_value()
            a = np.clip((np.log10(np.abs(amp_exact(XG, t))) + 5) / 5, 0, 1)       # échelle log : 1e−5 … 1
            inside = np.abs(XG) <= t
            g = VGroup()
            g.add(Rectangle(width=ax.c2p(t, 0)[0] - ax.c2p(-t, 0)[0], height=4.0, stroke_width=0, fill_color=GOLD,
                            fill_opacity=0.08).move_to(ax.c2p(0, 0.5)))
            for side in (-1, 1):
                g.add(DashedLine(ax.c2p(side * t, 0), ax.c2p(side * t, 1.05), color=GOLD, stroke_width=2))
            out = ~inside
            for sel, c in ((inside, TEAL), (out & (XG > 0), RED), (out & (XG < 0), RED)):
                if sel.sum() > 1:
                    pts = list(to_scene(ax, XG[sel], a[sel])) + [ax.c2p(XG[sel][-1], 0), ax.c2p(XG[sel][0], 0)]
                    g.add(Polygon(*pts, stroke_width=0, fill_color=c, fill_opacity=0.7))
            g.add(MathTex(rf"t = {t:.1f}", font_size=34).move_to([5.2, 1.4, 0]))
            return g
        P = always_redraw(plot)
        ticks = VGroup(*[VGroup(Line(ax.c2p(-8, (k + 5) / 5), ax.c2p(-7.8, (k + 5) / 5), color=MUTED, stroke_width=2),
                                MathTex(rf"10^{{{k}}}" if k else "1", font_size=24, color=MUTED).next_to(ax.c2p(-8, (k + 5) / 5), LEFT, buff=0.08))
                         for k in (0, -2, -4)])
        lg = VGroup(caption(r"gold band: inside the light cone $|x| \le t$", size=F_TXT, color=GOLD),
                    caption(r"red: outside, $|x| > t$", size=F_TXT, color=RED)).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([-3.7, 1.4, 0])
        self.add(P)
        self.say("Here is the size of that amplitude, computed exactly, on a logarithmic scale. The gold band is the "
                 "region light could reach. Each step down the scale is a factor of a hundred.", FadeIn(ticks),
                 Create(ax), FadeIn(al), FadeIn(lg))
        self.during("As time goes on, most of the amplitude stays inside. But there is always a tail outside the light "
                    "cone, in red, falling off like e to the minus m times the distance. Tiny, but never zero.",
                    T.animate.set_value(4.0), rate_func=linear)
        res = eq(r"\mathcal A \propto \ee^{-m\sqrt{x^2 - t^2}} \neq 0\quad (|x| > t)", size=40, color=RED).move_to([0, 2.7, 0])
        self.say("A particle described by a single wave function can be found where no signal could have carried it. "
                 "Single-particle quantum mechanics and relativity do not mix.", FadeOut(A), Write(res))
        self.clear(hold=0.3)
        self.remove(P)

        # ---------- boîte de Compton
        Lt = ValueTracker(4.0)
        bx = always_redraw(lambda: Rectangle(width=Lt.get_value(), height=1.6, color=FG, stroke_width=3).move_to([-3.0, 0.2, 0]))
        p = Dot([-3.0, 0.2, 0], radius=0.12, color=GOLD)
        ba, bl = plain_axes((0, 1), (0, 4.6), 1.0, 4.2)
        ba.move_to([3.6, -0.4, 0])

        def bar():
            E = box_energy(Lt.get_value() / 2.0)               # 2 unités de scène = 1 unité physique
            top = ba.c2p(0.5, E)
            col = RED if E - 1 >= 2 else GOLD
            return VGroup(Rectangle(width=0.8, height=top[1] - ba.c2p(0, 0)[1], stroke_width=0, fill_color=col,
                                    fill_opacity=0.85).move_to([ba.c2p(0.5, 0)[0], (top[1] + ba.c2p(0, 0)[1]) / 2, 0]),
                          MathTex(rf"E = {E:.2f}\,m", font_size=32, color=col).next_to(top, RIGHT, buff=0.5),
                          MathTex(rf"L = {Lt.get_value() / 2:.2f}/m", font_size=32).next_to(bx, DOWN, buff=0.3))
        B = always_redraw(bar)
        thr = VGroup(DashedLine(ba.c2p(-0.3, 3), ba.c2p(1.3, 3), color=RED, stroke_width=2),
                     MathTex(r"m + 2m", font_size=28, color=RED).next_to(ba.c2p(-0.3, 3), LEFT, buff=0.1))
        self.add(bx, B)
        self.say("Another way to see the problem. Squeeze a particle of mass m into a box of size L. The smaller the "
                 "box, the larger its momentum, by the uncertainty principle, and the larger its energy.", FadeIn(p),
                 Create(ba), FadeIn(thr))
        self.during("Once the box is smaller than about one over m, its Compton wavelength, the extra energy exceeds two m: "
                    "enough to create a particle and an antiparticle out of nothing. Then the box no longer holds one "
                    "particle, and a one-particle theory cannot even describe it.", Lt.animate.set_value(1.6),
                    rate_func=smooth)
        self.clear(hold=0.8)
        self.remove(bx, B)
