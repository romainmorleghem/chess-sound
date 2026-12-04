"""s02 · Crochet de Poisson : {A, B} ; dF/dt = {F, H} ; F conservé si le flot reste sur ses lignes de niveau (F = H oui,
F = q non) ; {q, p} = 1 ; règle de quantification {A, B} → (1/iħ)[Â, B̂] ⇒ [q̂, p̂] = iħ."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e05 import rk4_path
from d05 import contour_lines, flow_arrows
from manim import linear, LaggedStart


class Poisson(Narrated):
    def construct(self):
        self.chapter("5.2 · The Poisson bracket")
        pb = eq(r"\{A, B\} = \frac{\partial A}{\partial q}\frac{\partial B}{\partial p} - \frac{\partial A}{\partial p}"
                r"\frac{\partial B}{\partial q}", size=F_EQ + 2, at=2.6)
        self.say("Hamilton's equations hide a neat piece of algebra, the Poisson bracket of two quantities A and B.",
                 Write(pb), speech="Hamilton's equations hide a neat piece of algebra, the Poisson bracket of two "
                                   "quantities eh and bee.")
        dF = eq(r"\frac{\dd F}{\dd t} = \{F, H\}", size=56, color=GOLD, at=1.1)
        self.say("With it, the rate of change of any quantity F is simply its bracket with the Hamiltonian. If the "
                 "bracket vanishes, F is conserved.", Write(dF))
        self.play(Create(keybox(dF)), run_time=0.6)
        self.wait(0.4)
        self.play(FadeOut(pb), dF.animate.scale(0.7).move_to([5.4, 2.7, 0]),
                  FadeOut(*[m for m in self.mobjects if m.__class__.__name__ == "SurroundingRectangle"]), run_time=0.8)
        ax, al = plain_axes((-np.pi, np.pi), (-2.6, 2.6), 9.0, 4.6, xl="q", yl="p", fs=32)
        VGroup(ax, al).move_to([-1.2, -0.9, 0])
        fa = flow_arrows(ax)
        self.play(Create(ax), FadeIn(al), FadeIn(fa), run_time=1.0)
        cH = contour_lines(ax, [-0.6, 0.0, 0.6, 1.4], color=GOLD, width=3, opacity=0.9)
        tH = MathTex(r"F = H:\ \{H, H\} = 0", font_size=30, color=GOLD).move_to([5.4, 1.6, 0])
        self.say("Draw the lines along which F is constant. If F is the energy, the flow runs exactly along them: the "
                 "energy never changes.", Create(cH), FadeIn(tH))
        cq = VGroup(*[Line(ax.c2p(q, -2.6), ax.c2p(q, 2.6), color=RED, stroke_width=3) for q in (-2.0, -1.0, 0.0, 1.0, 2.0)])
        tq = MathTex(r"F = q:\ \{q, H\} = p \neq 0", font_size=30, color=RED).move_to([5.4, 0.8, 0])
        self.say("If F is the position, its lines are vertical, and the flow cuts straight across them: position "
                 "changes, at a rate p. The bracket measures how fast the flow crosses the lines of F.", FadeOut(cH),
                 Create(cq), FadeIn(tq))
        self.clear(hold=0.4)

        qp = eq(r"\{q, p\} = 1", size=56, at=1.8)
        self.say("Now compute the bracket of position with momentum. It is exactly one.", Write(qp))
        rule = eq(r"\{A, B\} \;\longrightarrow\; \frac{1}{\ii\hbar}\,\big[\hat A, \hat B\big]", size=F_EQ + 4, color=PURPLE, at=0.3)
        self.say("And here is the bridge to quantum mechanics, found by Dirac. Replace every Poisson bracket by a "
                 "commutator divided by i h-bar.", Write(rule))
        qq = eq(r"\big[\hat q, \hat p\big] = \ii\hbar", size=60, color=GOLD, at=-1.4)
        self.say("Position and momentum then give the famous commutator: q p minus p q equals i h-bar. Classical "
                 "mechanics, written in Hamilton's language, is one step away from quantum mechanics.", Write(qq))
        self.play(Create(keybox(qq)), run_time=0.6)
        self.clear(hold=0.8)
