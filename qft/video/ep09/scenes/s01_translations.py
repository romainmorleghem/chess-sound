"""s01 · Translations : ψ(x + δa) = (1 + δa d/dx)ψ = (1 + i p̂ δa)ψ : p̂ engendre les translations ; U(a) = e^{−ip̂a},
ψ → ψ(x − a) (paquet déplacé pas à pas, exact) ; un état d'impulsion ne bouge pas, il prend la phase e^{−iqa} ;
temps : e^{iĤt} ; espace-temps : e^{ip̂·a}, p̂^μ = (Ĥ, p̂)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e09 import XT, packet, translate_exact
from manim import linear, smooth, LaggedStart

SEL = np.abs(XT) <= 10


class Translations(Narrated):
    def construct(self):
        self.chapter("9.1 · Translations")
        e1 = eq(r"\psi(x + \delta a) = \psi(x) + \delta a\,\frac{\dd\psi}{\dd x} = \big(1 + \ii\hat p\,\delta a\big)\,\psi(x)",
                size=40, at=2.6)
        self.say("Shift a wave function by a tiny distance delta a. To first order, the change is delta a times the "
                 "slope. And the slope is, up to a factor i, the momentum operator.", Write(e1), run_time=2.5)
        gen = label(r"momentum \textbf{generates} translations", size=36, color=GOLD).next_to(e1, DOWN, buff=0.35)
        self.say("We say that momentum generates translations.", FadeIn(gen))
        ax, _ = plain_axes((-10, 10), (-1.1, 1.1), 12.0, 2.6)
        ax.move_to([0, -1.2, 0])
        A = ValueTracker(0.0)
        psi = packet()

        def draw():
            f = translate_exact(psi, A.get_value())
            g = VGroup(curve(ax, XT[SEL], f.real[SEL], PURPLE, 2.5), curve(ax, XT[SEL], np.abs(f)[SEL], GOLD, 3.5),
                       curve(ax, XT[SEL], -np.abs(f)[SEL], GOLD, 1.5, 0.5))
            return g
        D = always_redraw(draw)
        Ua = eq(r"\hat U(a) = \lim_{N\to\infty}\Big(1 - \frac{\ii\hat p a}{N}\Big)^N = \ee^{-\ii\hat p a}", size=40, color=GOLD).move_to([0, 0.6, 0])
        self.add(D)
        self.play(Create(ax), run_time=0.6)
        d = self.voice("Repeat many tiny shifts. The wave packet slides along, step by step.")
        for k in range(1, 7):
            self.play(A.animate.set_value(k * 1.0), run_time=d / 6, rate_func=smooth)
        self.say("Infinitely many infinitesimal steps add up to an exponential. The operator that moves a state by a "
                 "distance a is e to the minus i p hat a.", FadeOut(gen), Write(Ua))
        self.play(Create(keybox(Ua)), run_time=0.6)
        self.play(A.animate.set_value(0.0), run_time=1.5)
        self.clear(e1, Ua, *[m for m in self.mobjects if m.__class__.__name__ == "SurroundingRectangle"], hold=0.2)
        self.remove(D)
        # état d'impulsion : seule la phase change
        q = 2 * np.pi * 7 / 24
        P = ValueTracker(0.0)
        xs = np.linspace(-9, 9, 25)

        def ph():
            g = VGroup()
            for x in xs:
                c = ax.c2p(x, 0)
                a = q * x - q * P.get_value()
                g.add(Line(c, c + 0.45 * np.array([np.cos(a), np.sin(a), 0]), color=PURPLE, stroke_width=3))
            return g
        Ph = always_redraw(ph)
        mq = eq(r"\hat U(a)\,|q\rangle = \ee^{-\ii q a}\,|q\rangle", size=F_EQ, color=PURPLE, at=2.4)
        self.add(Ph)
        self.during("A state of definite momentum is spread over all of space: translating it changes nothing you could "
                    "see. It only picks up a phase, e to the minus i q a.", Write(mq), P.animate.set_value(4.0), rate_func=linear)
        self.clear(hold=0.2)
        self.remove(Ph)
        tt = aligned([(r"\text{time:}\quad \hat U(t)", r"\ee^{\ii\hat H t}"),
                      (r"\text{spacetime:}\quad \hat U(a)", r"\ee^{\ii\hat p\cdot a},\qquad \hat p^\mu = (\hat H, \hat{\vb p})")],
                     size=F_EQ, buff=0.45).move_to([0, 0.6, 0])
        self.say("In the same way, the Hamiltonian generates translations in time. Energy and momentum together, the "
                 "four-momentum, generate translations in spacetime.", Write(tt), run_time=2.5)
        self.clear(hold=0.8)
