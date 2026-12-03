"""s03 · Indices en haut, en bas : quadrivecteurs, produit scalaire de Minkowski, métrique, convention d'Einstein,
abaisser un indice, couche de masse E² − p² = m² (boost le long de l'hyperbole), ∂_μ et le d'alembertien."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT,
                ORIGIN, eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e00 import boost
from manim import LaggedStart, smooth, Indicate, TransformMatchingTex, ReplacementTransform

SPACE = [r"x^1", r"x^2", r"x^3", r"a^1", r"a^2", r"a^3", r"-a^1", r"-a^2", r"-a^3", r"\vb{x}", r"\vb{p}", r"\vb{a}"]


def paint(m):
    for s in m.submobjects:
        t = getattr(s, "tex_string", "")
        if t in (r"x^0", r"t", r"a^0", r"E", r"a^0 b^0", r"E^2"):
            s.set_color(RED)
        elif t in SPACE or t in (r"\vb{a}\cdot\vb{b}", r"\vb{p}^2", r"\nabla", r"\nabla^2"):
            s.set_color(BLUE)
    return m


class Indices(Narrated):
    def construct(self):
        self.chapter("0.3 · Up and down")
        x4 = paint(eq([r"x^\mu", "=", "(", r"x^0", ",", r"x^1", ",", r"x^2", ",", r"x^3", ")", "=", "(", r"t", ",",
                       r"\vb{x}", ")"], size=F_EQ + 6, at=1.8))
        rng = VGroup(label(r"Greek index $\mu = 0, 1, 2, 3$", size=F_TXT),
                     label(r"Latin index $i = 1, 2, 3$ (space only)", size=F_TXT, color=MUTED)).arrange(DOWN, buff=0.2)
        rng.next_to(x4, DOWN, buff=0.5)
        self.say("An event has four coordinates. We bundle them into a four-vector, x super mu, with a Greek index "
                 "running from zero to three. Component zero is time, in red. Components one to three are space, in "
                 "blue.", Write(x4), FadeIn(rng), run_time=2.5)
        self.clear(rng, hold=0.2)
        self.play(x4.animate.move_to([0, 2.7, 0]), run_time=0.8)

        dot = paint(eq([r"a\cdot b", "=", r"a^0 b^0", "-", r"\vb{a}\cdot\vb{b}"], size=F_EQ + 4, at=1.3))
        xx = paint(eq([r"x\cdot x", "=", r"t^2 - x^2 - y^2 - z^2"], size=F_EQ, at=0.1))
        xx[2].set_color(GREEN)
        self.say("The dot product of two four-vectors has a minus sign in front of the space part.", Write(dot))
        self.say("Take the dot product of x with itself, and you get exactly the invariant we just met.", FadeIn(xx))
        self.clear(xx, hold=0.3)

        # ---------- métrique et convention de sommation
        full = eq([r"a\cdot b", "=", r"\sum_{\mu=0}^{3}\sum_{\nu=0}^{3}", r"g_{\mu\nu}", r"a^\mu", r"b^\nu"], size=F_EQ + 4)
        full.move_to([-2.2, -0.6, 0])
        g = eq(r"g_{\mu\nu} = \begin{pmatrix}1&0&0&0\\0&-1&0&0\\0&0&-1&0\\0&0&0&-1\end{pmatrix}", size=36)
        g.move_to([3.6, -0.6, 0])
        g[0][7].set_color(RED)
        self.say("To keep track of those signs, we use a table of numbers called the metric, g mu nu: plus one for "
                 "time, minus one for each direction of space.", FadeIn(g))
        self.say("The dot product is a double sum over both indices, weighted by the metric.", Write(full))
        short = eq([r"a\cdot b", "=", r"g_{\mu\nu}", r"a^\mu", r"b^\nu"], size=F_EQ + 4).move_to(full)
        rule = label(r"an index repeated once up, once down is summed", size=F_TXT, color=GOLD).to_edge(DOWN, buff=0.7)
        self.say("Einstein noticed that he was always summing over an index appearing twice, once upstairs and once "
                 "downstairs. So he stopped writing the sums. This convention is used everywhere from now on.",
                 TransformMatchingTex(full, short), FadeIn(rule), run_time=2.0)
        self.clear(dot, short, g, rule, hold=0.4)

        # ---------- abaisser un indice
        up = paint(eq([r"a^\mu", "=", "(", r"a^0", ",", r"a^1", ",", r"a^2", ",", r"a^3", ")"], size=F_EQ + 4, at=1.2))
        lo = paint(eq([r"a_\mu", "=", r"g_{\mu\nu}a^\nu", "=", "(", r"a^0", ",", r"-a^1", ",", r"-a^2", ",", r"-a^3", ")"],
                      size=F_EQ + 4, at=-0.1))
        self.say("The metric also lets us move an index downstairs. Lowering an index simply flips the sign of the "
                 "three space components.", FadeIn(up), run_time=1.0)
        self.play(TransformMatchingTex(up.copy(), lo), run_time=1.8)
        dd = eq([r"a\cdot b", "=", r"a_\mu b^\mu"], size=F_EQ + 8, at=-1.6)
        self.say("And the dot product becomes as short as it can be: a sub mu, b super mu.", Write(dd))
        self.play(Create(keybox(dd)), run_time=0.7)
        self.clear(x4, up, lo, dd, *[m for m in self.mobjects if m.__class__.__name__ == "SurroundingRectangle"], hold=0.6)

        # ---------- couche de masse
        ax, al = plain_axes((-3, 3), (0, 3.6), 6.0, 4.2, xl=r"p", yl=r"E", fs=34)
        VGroup(ax, al).move_to([-3.2, -0.5, 0])
        P = np.linspace(-3, 3, 300)
        shell = curve(ax, P, np.sqrt(P ** 2 + 1), GOLD, 3.5)
        cone = VGroup(curve(ax, P[P >= -3], np.abs(P[P >= -3]), MUTED, 1.5, 0.6))
        pmu = paint(eq([r"p^\mu", "=", "(", r"E", ",", r"\vb{p}", ")"], size=F_EQ, at=2.3).shift(3.7 * RIGHT))
        pp = paint(eq([r"p\cdot p", "=", r"E^2", "-", r"\vb{p}^2", "=", r"m^2"], size=F_EQ, at=1.2).shift(3.7 * RIGHT))
        pp[-1].set_color(GREEN)
        self.say("The most important four-vector after position is energy-momentum: E for the time component, the "
                 "momentum for the space components.", FadeIn(pmu), Create(ax), FadeIn(al))
        self.say("Its length squared is the mass squared. In the plane of momentum and energy, a particle of mass m "
                 "lives on this hyperbola, the mass shell.", Write(pp), Create(shell), FadeIn(cone))
        V = ValueTracker(0.0)
        E0, p0 = np.sqrt(1 + 0.8 ** 2), 0.8
        Ep = lambda: boost(V.get_value(), E0, p0)                                            # noqa: E731
        d = always_redraw(lambda: Dot(ax.c2p(Ep()[1], Ep()[0]), radius=0.1, color=FG))

        def ro(tex, f, c):
            n = DecimalNumber(f(), num_decimal_places=3, font_size=36, color=c, include_sign=True)
            n.add_updater(lambda m: m.set_value(f()))
            return VGroup(MathTex(tex, font_size=36, color=c), n).arrange(RIGHT, buff=0.15)
        R = VGroup(ro(r"E =", lambda: Ep()[0], RED), ro(r"p =", lambda: Ep()[1], BLUE),
                   ro(r"\sqrt{E^2 - p^2} =", lambda: np.sqrt(Ep()[0] ** 2 - Ep()[1] ** 2), GREEN)
                   ).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([3.7, -1.1, 0])
        self.add(d)
        self.during("Change observer. Energy and momentum both change, and the point slides along the hyperbola. But "
                    "every observer computes the same mass.", FadeIn(R), V.animate.set_value(0.75), rate_func=smooth)
        self.play(V.animate.set_value(-0.85), run_time=3.0)
        self.play(V.animate.set_value(0.0), run_time=1.5)
        self.clear(hold=0.4)
        self.remove(d)

        # ---------- dérivées
        dm = paint(eq([r"\partial_\mu", "=", r"\frac{\partial}{\partial x^\mu}", "=", "(", r"\partial_t", ",", r"\nabla", ")"],
                      size=F_EQ + 4, at=1.6))
        dm[5].set_color(RED)
        note = caption(r"the derivative comes with its index naturally downstairs", size=F_TXT).next_to(dm, DOWN, buff=0.35)
        self.say("Derivatives get the same treatment. Differentiating with respect to x super mu gives an object "
                 "with its index downstairs: d sub mu.", Write(dm), FadeIn(note))
        box2 = eq([r"\partial^2", "=", r"\partial^\mu\partial_\mu", "=", r"\partial_t^2", "-", r"\nabla^2"], size=F_EQ + 8,
                  at=-0.9)
        box2[4].set_color(RED); box2[6].set_color(BLUE)
        self.say("Contract it with itself and you get the four-dimensional wave operator, the d'Alembertian: second "
                 "derivative in time, minus the Laplacian. It will sit at the heart of almost every equation in this "
                 "series.", Write(box2), run_time=2.0)
        self.play(Create(keybox(box2)), run_time=0.7)
        self.clear(hold=0.8)
