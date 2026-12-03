"""s03 · Dérivées fonctionnelles de T̄ et V̄ ; Newton ⇒ elles sont égales ⇒ L = T − V, S = ∫L dt, δS/δx = 0.
Trajets voisins aléatoires : tous ont S > S_vrai (chute libre). Ressort, τ = 4 > π : le vrai trajet est un col
(S descend dans la direction sin(πt/τ), monte dans sin(2πt/τ)) → action stationnaire, pas minimale."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, Rectangle, FadeIn, FadeOut, Create, Write,
                ValueTracker, DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL,
                UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e01 import TAU, TT, x_cl, eta, action
from manim import smooth, linear, LaggedStart, TransformMatchingTex, Indicate

S_CL = action(x_cl(TT))
rng = np.random.default_rng(1)
WIGGLES = []
for _ in range(8):
    c = rng.normal(size=4) * 0.3
    WIGGLES.append(sum(ci * eta(TT, k + 1) for k, ci in enumerate(c)))
S_W = [action(x_cl(TT) + w) for w in WIGGLES]

TS = np.linspace(0, 4.0, 4001)                                    # ressort ω = 1, τ = 4, x(0) = x(τ) = 0
SPRING = lambda x: 0.5 * x ** 2                                   # noqa: E731
E1, E2 = np.sin(np.pi * TS / 4), np.sin(2 * np.pi * TS / 4)
EG = np.linspace(-1, 1, 81)
S1 = np.array([action(e * E1, TS, SPRING) for e in EG])
S2 = np.array([action(e * E2, TS, SPRING) for e in EG])


class Action(Narrated):
    def construct(self):
        self.chapter("1.3 · The action")
        fd = aligned([(r"\frac{\delta \bar V}{\delta x(t)}", r"\frac{V'\big(x(t)\big)}{\tau}"),
                      (r"\frac{\delta \bar T}{\delta x(t)}", r"-\,\frac{m\,\ddot x(t)}{\tau}")], size=F_EQ, buff=0.4)
        fd.move_to([0, 1.6, 0])
        fd[0][0].set_color(BLUE); fd[1][0].set_color(RED)
        self.say("With these rules, we can compute how the two averages respond when the path is nudged at a time t. "
                 "The potential average responds with the force, the slope of V. The kinetic average responds with the "
                 "mass times the acceleration, with a minus sign.", Write(fd), run_time=3.0)
        nt = eq(r"m\ddot x = -V'(x)", size=F_EQ, color=MUTED, at=-0.2)
        self.say("Newton's law says precisely that these two are equal. So, on the true path, nudging it changes T bar "
                 "and V bar by the same amount, at every instant. This is what we saw on the graph.", FadeIn(nt))
        st = eq(r"\frac{\delta}{\delta x(t)}\big(\bar T - \bar V\big) = 0", size=F_EQ + 4, color=GOLD, at=-1.8)
        self.say("Newton's law, rewritten: the difference of the two averages is stationary.", Write(st))
        self.clear(fd, nt, st, hold=0.4)

        # ---------- le lagrangien et l'action
        L = eq(r"L = T - V", size=72, color=GOLD, at=1.7)
        lb = keybox(L)
        self.say("That difference deserves a name. The kinetic energy minus the potential energy is called the "
                 "Lagrangian.", Write(L), Create(lb))
        S = eq(r"S = \int_0^\tau L\,\dd t", size=F_EQ + 8, at=0.0)
        unit = caption(r"units: energy $\times$ time, the same as $\hbar$", size=F_TXT).next_to(S, DOWN, buff=0.3)
        self.say("And its integral over time is called the action, S. Notice its units: energy times time, the same "
                 "as Planck's constant. That is not a coincidence.", Write(S), FadeIn(unit))
        pr = eq(r"\frac{\delta S}{\delta x(t)} = 0", size=F_EQ + 8, color=GOLD, at=-2.3)
        pb = keybox(pr)
        self.say("Newton's law is now a single statement: the true path makes the action stationary. This is "
                 "Hamilton's principle of least action.", Write(pr), Create(pb))
        self.clear(hold=0.5)

        # ---------- trajets voisins
        ax, al = plain_axes((0, 2.15), (-0.7, 2.0), 5.6, 3.8, xl="t", yl="x", fs=32)
        VGroup(ax, al).move_to([-3.4, -0.2, 0])
        true = curve(ax, TT, x_cl(TT), GOLD, 4)
        HMAX = 1.1 * max(S_W) - 1.1 * S_CL
        bx, bl = plain_axes((0, 9), (0, HMAX), 5.2, 3.2)
        VGroup(bx, bl).move_to([3.6, -0.6, 0])
        bt = MathTex(r"S - S_{\text{true}}", font_size=34, color=MUTED).next_to(bx, UP, buff=0.3)
        self.say("Let us test it. Here is the true path of the ball, and its action.", Create(ax), FadeIn(al),
                 Create(true), Create(bx), FadeIn(bt))
        paths, bars = VGroup(), VGroup()
        for i, (w, s) in enumerate(zip(WIGGLES, S_W)):
            paths.add(curve(ax, TT, x_cl(TT) + w, TEAL, 2.2, 0.75))
            h = s - S_CL
            bars.add(Rectangle(width=0.4, height=bx.c2p(0, h)[1] - bx.c2p(0, 0)[1], stroke_width=0, fill_color=TEAL,
                               fill_opacity=0.8).move_to(bx.c2p(i + 1, h / 2)))
        self.during("Now draw other paths with the same ends, at random, and compute the action of each. Every single "
                    "one has a larger action than the true path.",
                    LaggedStart(*[LaggedStart(Create(p), FadeIn(b, shift=0.2 * UP), lag_ratio=0.5)
                                  for p, b in zip(paths, bars)], lag_ratio=0.4))
        self.clear(hold=0.4)

        # ---------- le ressort : un col
        ax2, al2 = plain_axes((0, 4.3), (-1.2, 1.2), 5.6, 3.4, xl="t", yl="x", fs=32)
        VGroup(ax2, al2).move_to([-3.4, 0.2, 0])
        bx2, bl2 = plain_axes((-1.05, 1.05), (-0.5, 1.6), 5.0, 3.4, xl=r"\varepsilon", fs=32)
        VGroup(bx2, bl2).move_to([3.6, 0.2, 0])
        st2 = label(r"a mass on a spring, travel time $\tau = 4$", size=F_TXT, color=MUTED).to_edge(UP, buff=0.9)
        E = ValueTracker(0.0)
        P1 = always_redraw(lambda: curve(ax2, TS, E.get_value() * E1, TEAL, 3))
        P2 = always_redraw(lambda: curve(ax2, TS, E.get_value() * E2, PURPLE, 3))
        c1 = curve(bx2, EG, S1, TEAL, 3)
        c2 = curve(bx2, EG, S2, PURPLE, 3)
        d1 = always_redraw(lambda: Dot(bx2.c2p(E.get_value(), np.interp(E.get_value(), EG, S1)), radius=0.07, color=TEAL))
        d2 = always_redraw(lambda: Dot(bx2.c2p(E.get_value(), np.interp(E.get_value(), EG, S2)), radius=0.07, color=PURPLE))
        sl = MathTex(r"S(\varepsilon)", font_size=34, color=MUTED).next_to(bx2, UP, buff=0.2)
        true2 = Line(ax2.c2p(0, 0), ax2.c2p(4, 0), color=GOLD, stroke_width=4)
        self.say("But least is not quite the right word. Take a mass on a spring, starting and ending at the centre, "
                 "over a long time. The true path is to stay put, with zero action.", FadeIn(st2), Create(ax2),
                 FadeIn(al2), Create(true2), Create(bx2), FadeIn(bl2), FadeIn(sl))
        self.add(P1, P2, d1, d2)
        self.during("Deform it in two different ways. One way, the action goes up. The other way, the action goes "
                    "down.", Create(c1), Create(c2), E.animate.set_value(1.0), rate_func=smooth)
        self.play(E.animate.set_value(-1.0), run_time=2.5)
        self.play(E.animate.set_value(0.0), run_time=1.2)
        sad = label(r"a saddle: \emph{stationary}, not least", size=36, color=GOLD).to_edge(DOWN, buff=0.6)
        self.say("The true path is neither a minimum nor a maximum: it is a saddle point. What nature really asks is "
                 "that the action be stationary. Least action is a historical name; stationary action is the truth.",
                 FadeIn(sad))
        self.clear(hold=0.8)
        self.remove(P1, P2, d1, d2)
