"""s02 · Espace-temps : diagramme de Minkowski (c = 1), transformation de Lorentz, événements qui glissent sur leurs
hyperboles t² − x² = cste quand on change d'observateur, forme matricielle, rapidité (les rapidités s'ajoutent)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from e00 import Minkowski, boost
from manim import LaggedStart, smooth, Indicate

EV = [(0.8, 1.6), (-1.2, 2.1), (1.6, 0.7), (-0.7, -1.5), (2.1, -0.9), (0.2, 2.6), (-2.3, 0.6), (1.1, -2.3)]
RX = 3.75                                           # centre de la colonne de droite


def readout(tex, getter, color=FG, places=3):
    lab = MathTex(tex, font_size=36, color=color)
    num = DecimalNumber(getter(), num_decimal_places=places, include_sign=True, font_size=36, color=color)
    g = VGroup(lab, num).arrange(RIGHT, buff=0.15)
    num.add_updater(lambda m: m.set_value(getter()))
    return g


class Spacetime(Narrated):
    def construct(self):
        self.chapter("0.2 · Spacetime")
        M = Minkowski(c=[-3.4, -0.35, 0], u=1.05, R=3.0)
        ax, light = M.axes(), M.light()
        self.say("Fields live on spacetime, so before anything else we need to know how different observers label "
                 "the same event. Draw time upward and space sideways.", Create(ax))
        c1 = eq(r"c = 1", size=F_EQ, color=GOLD).move_to([RX, 2.4, 0])
        c1b = caption(r"1 second of time $\leftrightarrow$ 299\,792\,458 m of space").next_to(c1, DOWN, buff=0.2)
        self.say("We measure time and distance in the same units, so that the speed of light is one. A light ray is "
                 "then a line at forty-five degrees.", Create(light), Write(c1), FadeIn(c1b))

        V = ValueTracker(0.0)
        def ev_dot(i, x, t):
            tb, xb = boost(V.get_value(), t, x)
            inside = max(abs(tb), abs(xb)) <= M.R - 0.05          # hors du carré du diagramme : invisible
            return Dot(M.p(xb, tb), radius=0.08 if i else 0.11, color=GOLD if i == 0 else FG,
                       fill_opacity=1.0 if inside else 0.0)
        dots = always_redraw(lambda: VGroup(*[ev_dot(i, x, t) for i, (x, t) in enumerate(EV)]))
        self.say("Now scatter a few events: a flash here, a click there. Each one has a time and a place.",
                 FadeIn(dots))
        self.clear(c1, c1b, hold=0.2)

        lor = aligned([(r"\bar t", r"\gamma\,(t - v x)"), (r"\bar x", r"\gamma\,(x - v t)"),
                       (r"\bar y", r"y"), (r"\bar z", r"z")], size=40, buff=0.22)
        gam = eq(r"\gamma = \frac{1}{\sqrt{1 - v^2}}", size=40).next_to(lor, DOWN, buff=0.35)
        L = VGroup(lor, gam).move_to([RX, 1.5, 0])
        self.say("An observer moving at speed v along x labels the same events differently. Her coordinates, t bar "
                 "and x bar, are given by the Lorentz transformation.", Write(lor), run_time=2.5)
        self.say("Gamma is one when v is zero, and grows without bound as v approaches the speed of light.",
                 FadeIn(gam))

        hyp = VGroup(*[M.hyperbola(t * t - x * x, branch=np.sign(t) if t * t > x * x else np.sign(x)) for x, t in EV])
        vr = readout(r"v =", lambda: V.get_value(), color=TEAL, places=2)
        A = lambda: boost(V.get_value(), EV[0][1], EV[0][0])                                    # noqa: E731
        r1 = readout(r"\bar t_A =", lambda: A()[0], color=GOLD)
        r2 = readout(r"\bar x_A =", lambda: A()[1], color=GOLD)
        r3 = readout(r"\bar t_A^{\,2} - \bar x_A^{\,2} =", lambda: A()[0] ** 2 - A()[1] ** 2, color=GREEN)
        R = VGroup(vr, r1, r2, r3).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([RX, -2.0, 0])
        self.add(R)
        self.remove(R)
        self.during("Let us dial up her speed and watch what happens to the events, as she sees them.", FadeIn(R),
                    V.animate.set_value(0.6), rate_func=smooth)
        self.during("They move, but not anywhere. Each event slides along its own hyperbola, and the combination t "
                    "squared minus x squared does not change at all.", Create(hyp),
                    V.animate.set_value(-0.5), rate_func=smooth)
        self.during("And look at the light lines: they stay put. Every observer measures the same speed of light. That "
                    "single fact is what the Lorentz transformation is built to respect.",
                    V.animate.set_value(0.0), Indicate(light, color=GOLD), rate_func=smooth)
        inv = eq(r"t^2 - x^2 - y^2 - z^2", size=40, color=GREEN)
        inv_l = label("the same for every observer", size=F_NOTE + 4, color=GREEN)
        I = VGroup(inv, inv_l).arrange(DOWN, buff=0.18).move_to([RX, -2.1, 0])
        self.say("In three dimensions of space, the invariant is t squared minus x squared minus y squared minus z "
                 "squared. This minus sign is the whole of special relativity in one line.", FadeOut(R),
                 FadeIn(I), run_time=1.2)
        self.play(Create(keybox(inv, color=GREEN)), run_time=0.8)
        self.wait(0.6)
        self.clear(*[m for m in self.mobjects if m not in (self.chapter_tag, ax, light, dots, hyp)], hold=0.3)

        # ---------- forme matricielle
        mat = eq(r"\begin{pmatrix}\bar t\\ \bar x\\ \bar y\\ \bar z\end{pmatrix} = "
                 r"\begin{pmatrix}\gamma & -\gamma v & 0 & 0\\ -\gamma v & \gamma & 0 & 0\\ 0&0&1&0\\ 0&0&0&1\end{pmatrix}"
                 r"\begin{pmatrix}t\\ x\\ y\\ z\end{pmatrix}", size=30).move_to([RX, 1.6, 0])
        short = eq(r"\bar x^{\mu} = \Lambda^{\mu}{}_{\nu}\, x^{\nu}", size=F_EQ + 4).move_to([RX, -0.3, 0])
        self.say("The same rule, written as a matrix acting on the column of four coordinates.", Write(mat), run_time=2.2)
        self.say("Or, for short, x bar super mu equals Lambda mu nu, x super nu. Lambda is the Lorentz matrix.",
                 FadeIn(short, shift=0.2 * UP))
        self.clear(mat, short, hold=0.3)

        # ---------- rapidité
        rap = aligned([(r"v", r"\tanh\eta"), (r"\gamma", r"\cosh\eta"), (r"\gamma v", r"\sinh\eta")], size=40, buff=0.2)
        rap.move_to([RX, 2.1, 0])
        rot = eq(r"\Lambda = \begin{pmatrix}\cosh\eta & -\sinh\eta\\ -\sinh\eta & \cosh\eta\end{pmatrix}", size=36)
        rot.next_to(rap, DOWN, buff=0.35)
        self.say("A useful trick: write the speed as a hyperbolic tangent of a number eta, the rapidity.", Write(rap))
        self.say("Then the boost looks just like a rotation, with hyperbolic sines and cosines instead of ordinary "
                 "ones. A boost is a rotation in spacetime.", FadeIn(rot))
        add = eq(r"\eta_{\text{total}} = \eta_1 + \eta_2", size=40, color=GOLD).next_to(rot, DOWN, buff=0.4)
        vadd = eq(r"v_{\text{total}} = \frac{v_1 + v_2}{1 + v_1 v_2}", size=40).next_to(add, DOWN, buff=0.3)
        self.say("Just as rotation angles add up, rapidities add up when you boost twice.", Write(add))
        vr2 = readout(r"v =", lambda: V.get_value(), color=TEAL, places=4).next_to(vadd, DOWN, buff=0.35)
        self.during("Boost at zero point six, then again at zero point seven. Speeds do not simply add: the total is "
                    "zero point nine one five five, still below the speed of light.",
                    FadeIn(vadd), FadeIn(vr2), V.animate.set_value(0.6), rate_func=smooth)
        self.play(V.animate.set_value((0.6 + 0.7) / (1 + 0.42)), run_time=2.5)
        self.wait(0.8)
        self.clear(hold=0.6)
