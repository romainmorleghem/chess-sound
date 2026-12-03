"""s02 · Fonction (nombre → nombre) et fonctionnelle (fonction → nombre) ; F[f] = ∫₀¹ f, aire en direct ;
dérivée fonctionnelle mesurée : on pique f avec une bosse étroite d'aire ε en x0, ΔG/ε tracé point par point → 2f(x0)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, DashedLine, MathTex, Tex, RoundedRectangle, FadeIn, FadeOut,
                Create, Write, ValueTracker, DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE,
                TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, plain_axes, curve, to_scene,
                F_EQ, F_TXT, F_NOTE)
from manim import smooth, linear, Polygon, LaggedStart, TransformMatchingTex

XS = np.linspace(0, 1, 2001)


def trap(y, x):
    return float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)


def f0(x):
    return 0.6 + 0.4 * np.sin(2 * np.pi * x) * np.exp(-x)


def area(ax, xs, ys, color, op=0.35):
    pts = list(to_scene(ax, xs, ys)) + [ax.c2p(xs[-1], 0), ax.c2p(xs[0], 0)]
    return Polygon(*pts, stroke_width=0, fill_color=color, fill_opacity=op)


def machine(name, w=2.2, h=1.3, color=TEAL):
    box = RoundedRectangle(width=w, height=h, corner_radius=0.18, color=color, stroke_width=3)
    return VGroup(box, Tex(name, font_size=34, color=color).move_to(box))


class Functionals(Narrated):
    def construct(self):
        self.chapter("1.2 · Functionals")
        # ---------- fonction vs fonctionnelle
        m1 = machine("function").move_to([0, 2.0, 0])
        i1 = MathTex("3", font_size=48).next_to(m1, LEFT, buff=1.3)
        o1 = MathTex("27", font_size=48, color=GOLD).next_to(m1, RIGHT, buff=1.3)
        a1 = VGroup(Arrow(i1.get_right(), m1.get_left(), buff=0.15, color=MUTED), Arrow(m1.get_right(), o1.get_left(), buff=0.15, color=MUTED))
        f1 = eq(r"f(x) = 3x^2", size=36, color=MUTED).next_to(m1, DOWN, buff=0.2)
        self.say("To make this precise, we need one new piece of mathematics. A function is a machine that turns a "
                 "number into a number: feed three into three x squared, out comes twenty-seven.", FadeIn(m1), FadeIn(i1),
                 Create(a1), FadeIn(o1), FadeIn(f1), run_time=2.5)
        m2 = machine("functional", w=2.6, color=GOLD).move_to([0, -1.3, 0])
        ax0, _ = plain_axes((0, 1), (0, 1.1), 1.8, 1.2)
        ax0.next_to(m2, LEFT, buff=1.2)
        icon = VGroup(ax0, curve(ax0, XS, XS ** 2, TEAL, 3))
        o2 = MathTex(r"\tfrac13", font_size=48, color=GOLD).next_to(m2, RIGHT, buff=1.3)
        a2 = VGroup(Arrow(icon.get_right(), m2.get_left(), buff=0.15, color=MUTED), Arrow(m2.get_right(), o2.get_left(), buff=0.15, color=MUTED))
        f2 = eq(r"F[f] = \int_0^1 f(x)\,\dd x", size=36, color=MUTED).next_to(m2, DOWN, buff=0.25)
        self.say("A functional is a machine that eats a whole function and returns a single number. Feed it the curve "
                 "x squared, and this one returns its area, one third. Square brackets remind us that the input is an "
                 "entire function.", FadeIn(m2), FadeIn(icon), Create(a2), FadeIn(o2), FadeIn(f2), run_time=2.5)
        self.say("Our averages T bar and V bar are functionals of the path: give them a path, they return a number.")
        self.clear(hold=0.3)

        # ---------- la fonctionnelle G[f] = ∫ f² et sa dérivée
        ax, al = plain_axes((0, 1.05), (0, 2.6), 6.2, 3.8, xl="x", fs=32)
        VGroup(ax, al).move_to([-2.9, -0.4, 0])
        Gdef = eq(r"G[f] = \int_0^1 f(x)^2\,\dd x", size=F_EQ).move_to([3.6, 2.3, 0])
        X0 = ValueTracker(0.12)
        BUMP_VIS = 0.07                                   # largeur affichée de la bosse (la mesure utilise 0.004)

        def poked():
            x0 = X0.get_value()
            return f0(XS) + 0.35 * np.exp(-(XS - x0) ** 2 / (2 * BUMP_VIS ** 2))
        fcur = always_redraw(lambda: curve(ax, XS, poked(), TEAL, 3.5))
        base = curve(ax, XS, f0(XS), MUTED, 2, 0.7)
        sq = area(ax, XS, f0(XS) ** 2, GOLD, 0.25)
        G0 = trap(f0(XS) ** 2, XS)
        Gv = VGroup(MathTex(rf"G[f] = {G0:.4f}", font_size=36, color=GOLD)).next_to(Gdef, DOWN, buff=0.45)
        self.say("Take a functional slightly more interesting: G of f, the integral of f squared. Here is a function f, "
                 "and the area under f squared.", Create(ax), FadeIn(al), Create(base), FadeIn(sq), Write(Gdef),
                 FadeIn(Gv))
        q = VGroup(label("how does $G$ change", size=F_TXT), label("if we nudge $f$ at one point?", size=F_TXT)
                   ).arrange(DOWN, buff=0.15).move_to([3.6, 0.4, 0])
        self.say("How does the number change, if we nudge the function at a single place, x zero, and nowhere else?",
                 FadeIn(q), FadeIn(fcur))
        dfn = eq(r"\frac{\delta G}{\delta f(x_0)} = \lim_{\varepsilon\to 0}"
                 r"\frac{G[f + \varepsilon\,\delta_{x_0}] - G[f]}{\varepsilon}", size=36).move_to([3.6, 0.3, 0])
        self.say("Add a very narrow bump of area epsilon at x zero, compute the change in G, and divide by epsilon. "
                 "That ratio is the functional derivative.", FadeOut(q), Write(dfn), run_time=2.0)

        # mesure réelle : bosse d'aire 1 de largeur 0.004, ε = 1e-6
        xf = np.linspace(0, 1, 100001)
        Gf = trap(f0(xf) ** 2, xf)

        def measured(x0, w=0.004, e=1e-6):
            b = np.exp(-(xf - x0) ** 2 / (2 * w * w)) / (np.sqrt(2 * np.pi) * w)
            return (trap((f0(xf) + e * b) ** 2, xf) - Gf) / e
        x0s = np.linspace(0.06, 0.96, 31)
        vals = [measured(x) for x in x0s]
        seen = always_redraw(lambda: VGroup(*[Dot(ax.c2p(x, v), radius=0.05, color=GOLD)
                                               for x, v in zip(x0s, vals) if x <= X0.get_value() + 1e-9]))
        self.add(seen)
        rd = always_redraw(lambda: MathTex(rf"x_0 = {X0.get_value():.2f}\qquad \delta G/\delta f = "
                                           rf"{measured(X0.get_value()):.3f}", font_size=32, color=GOLD).move_to([3.6, -1.0, 0]))
        self.during("Do it at every point, one after the other, and plot the result. The answer is not a single "
                    "number: it is a whole new function of x.", FadeIn(rd), X0.animate.set_value(0.96), rate_func=linear)
        two = curve(ax, XS, 2 * f0(XS), GOLD, 2.5)
        res = eq(r"\frac{\delta G}{\delta f(x)} = 2 f(x)", size=F_EQ + 4, color=GOLD).move_to([3.6, -2.4, 0])
        self.say("And it is exactly twice f of x, just as if we had differentiated f squared with respect to f. "
                 "Functional derivatives follow the ordinary rules of calculus.", Create(two), FadeOut(rd), Write(res))
        self.play(Create(keybox(res)), run_time=0.6)
        self.clear(hold=0.8)
        self.remove(fcur, seen, rd)
