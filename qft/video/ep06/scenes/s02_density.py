"""s02 · Courant conservé ∂_μ j^μ = 0, j = −i(φ*∇φ − φ∇φ*), ρ = i(φ*∂_tφ − φ∂_tφ*) ; onde plane : ρ = 2|N|²E ;
paquet mêlant fréquences positives (en x = −6) et négatives (en x = +6) : ρ(x, t) a un lobe positif et un lobe négatif,
∫ρ dx = 0.4004 constant (calcul exact, validé)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, aligned, plain_axes, curve, to_scene, F_EQ, F_TXT, F_NOTE)
from e06 import KGPacket
from manim import linear, Polygon

XS = np.linspace(-14, 14, 700)
PK = KGPacket(1.0, 0.8, s=0.8, x0=-9.0, xb=-1.0)
XQ = np.linspace(-90, 90, 9001)                     # grille large pour l'intégrale (le paquet ne la quitte jamais)
DX = XS[1] - XS[0]


class Density(Narrated):
    def construct(self):
        self.chapter("6.2 · Negative probability?")
        ct = eq(r"\partial_\mu j^\mu = \frac{\partial\rho}{\partial t} + \nabla\cdot\vb j = 0", size=F_EQ, at=2.6)
        self.say("In quantum mechanics, probability flows like a fluid: a density rho and a current j, linked by a "
                 "continuity equation, so that probability is never lost.", Write(ct))
        dj = aligned([(r"\vb j", r"-\ii\,\big(\phi^*\nabla\phi - \phi\nabla\phi^*\big)"),
                      (r"\rho", r"\ii\,\big(\phi^*\partial_t\phi - \phi\,\partial_t\phi^*\big)")], size=40, buff=0.3).move_to([0, 0.8, 0])
        dj[1][0].set_color(GOLD)
        self.say("For the Klein-Gordon equation, the conserved current looks like this. The density contains a time "
                 "derivative: that is the price of having two time derivatives in the equation.", Write(dj), run_time=2.0)
        pw = eq(r"\phi = N\ee^{-\ii(Et - \vb p\cdot\vb x)} \;\Rightarrow\; \rho = 2|N|^2 E", size=F_EQ, color=GOLD, at=-1.3)
        self.say("For a plane wave, the density is proportional to the energy. And the energy can be negative.", Write(pw))
        self.play(Create(keybox(pw)), run_time=0.6)
        self.clear(hold=0.3)

        ax, al = plain_axes((-14, 14), (-0.45, 0.65), 12.0, 4.0, xl="x", fs=30)
        VGroup(ax, al).move_to([0, -0.6, 0])
        T = ValueTracker(0.0)

        def dens():
            r = PK.rho(XS, T.get_value())
            pos = np.clip(r, 0, None); neg = np.clip(r, None, 0)
            g = VGroup()
            for part, c in ((pos, GOLD), (neg, RED)):
                pts = list(to_scene(ax, XS, part)) + [ax.c2p(XS[-1], 0), ax.c2p(XS[0], 0)]
                g.add(Polygon(*pts, stroke_width=0, fill_color=c, fill_opacity=0.75))
            Q = PK.rho(XQ, T.get_value()).sum() * (XQ[1] - XQ[0])
            g.add(MathTex(rf"\int\rho\,\dd x = {Q:.4f}", font_size=36, color=GREEN).move_to([4.6, 2.2, 0]))
            return g
        D = always_redraw(dens)
        lb = VGroup(MathTex(r"\text{positive energy part}", font_size=30, color=GOLD).move_to([4.6, 1.6, 0]),
                    MathTex(r"\text{negative energy part}", font_size=30, color=RED).move_to([4.6, 1.15, 0]))
        self.add(D)
        self.say("Here is a wave made of two pieces: positive energy on the left, negative energy on the right. Its "
                 "density is positive in one place, and negative in the other.", Create(ax), FadeIn(al), FadeIn(lb))
        self.during("Let it evolve. Both lumps drift and spread, and the total is perfectly conserved. But a density "
                    "that can be negative cannot be a probability.", T.animate.set_value(10.0), rate_func=linear)
        dk = label(r"as a one-particle wave equation, Klein--Gordon is in trouble", size=F_TXT, color=RED).to_edge(DOWN, buff=0.35)
        self.say("This is why Schrödinger, who found this equation first, threw it away. As a description of a single "
                 "particle, it seems doomed.", FadeIn(dk))
        self.clear(hold=0.6)
        self.remove(D)
