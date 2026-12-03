"""s03b · Action stationnaire, pas minimale : masse au bout d'un ressort (m = k = 1, V = ½x²).
A. l'oscillation réelle x(t) = sin t, la masse et le graphe reliés ; B. aller du centre au centre en τ = 4 : sin t
s'annule en π et 2π, pas en 4 → le seul vrai trajet est x = 0 ; C. trajets d'essai ε sin(πt/τ) puis ε sin(2πt/τ) :
la masse les suit, barres K = ∫½ẋ², P = ∫½x², S = K − P en direct, le point (ε, S) trace la courbe :
K1 = π²/16 ε², P = ε² → S descend ; K2 = π²/4 ε² → S monte : un col."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, Rectangle, FadeIn, FadeOut, Create,
                Write, ValueTracker, DecimalNumber, always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE,
                TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT,
                F_NOTE)
from manim import smooth, linear, LaggedStart, Indicate, Square

TAU = 4.0
CX = -6.0                                     # colonne de la masse
Y_CEIL = 3.0
COEF = {1: (np.pi ** 2 / 16, 1.0), 2: (np.pi ** 2 / 4, 1.0)}      # (K, P) pour ε = 1 (validé)
COL = {1: TEAL, 2: PURPLE}


def eta(t, n):
    return np.sin(n * np.pi * t / TAU)


class Spring(Narrated):
    def construct(self):
        self.chapter("1.3 · The action", card=False)
        ax, al = plain_axes((0, 6.7), (-1.35, 1.35), 5.4, 3.2, xl="t", yl="x", fs=32)
        VGroup(ax, al).move_to([-2.2, 0.6, 0])

        def ym(x):
            return ax.c2p(0, x)[1]

        def spring_mass(x, color=GOLD):
            yb = ym(x)
            top, bot = Y_CEIL, yb + 0.25
            n = 12
            ys = np.linspace(top, bot, 2 * n + 3)
            xs = np.r_[0, [0.18 * (-1) ** i for i in range(2 * n + 1)], 0] + CX
            sp = VMobject(stroke_color=MUTED, stroke_width=2.5)
            sp.set_points_as_corners(np.c_[xs, ys, 0 * ys])
            box = Square(side_length=0.5, color=color, fill_color=color, fill_opacity=0.85).move_to([CX, yb, 0])
            return VGroup(sp, box)
        ceil = VGroup(Line([CX - 0.5, Y_CEIL, 0], [CX + 0.5, Y_CEIL, 0], color=FG, stroke_width=3),
                      *[Line([CX - 0.45 + 0.15 * i, Y_CEIL, 0], [CX - 0.3 + 0.15 * i, Y_CEIL + 0.15, 0], color=MUTED,
                             stroke_width=1.5) for i in range(7)])
        rest = DashedLine([CX - 0.6, ym(0), 0], ax.c2p(0, 0), color=MUTED, stroke_width=1.5, dash_length=0.06)

        # ---------- A. l'oscillation réelle
        T = ValueTracker(0.0)
        sm = always_redraw(lambda: spring_mass(np.sin(T.get_value())))
        trace = always_redraw(lambda: curve(ax, np.linspace(0, T.get_value(), 200), np.sin(np.linspace(0, T.get_value(), 200)),
                                            GOLD, 3.5) if T.get_value() > 0.02 else VGroup())
        link = always_redraw(lambda: VGroup(
            DashedLine([CX + 0.3, ym(np.sin(T.get_value())), 0], ax.c2p(T.get_value(), np.sin(T.get_value())),
                       color=GOLD, stroke_width=1.5, dash_length=0.06, stroke_opacity=0.7),
            Dot(ax.c2p(T.get_value(), np.sin(T.get_value())), radius=0.07, color=GOLD)))
        eqs = VGroup(eq(r"V(x) = \tfrac12 x^2", size=40), eq(r"L = \tfrac12\dot x^2 - \tfrac12 x^2", size=40, color=GOLD),
                     caption(r"(mass and stiffness set to 1)", size=F_NOTE + 2)).arrange(DOWN, buff=0.3).move_to([4.4, 1.2, 0])
        self.say("Take a different system: a small mass hanging on a spring. Its height x is measured from the rest "
                 "position.", FadeIn(ceil), FadeIn(sm), Create(ax), FadeIn(al), Create(rest))
        self.add(trace, link)
        self.during("Pull it down and let go: it bobs up and down. Plot its height against time, and you get a sine "
                    "wave, repeating every two pi.", T.animate.set_value(6.6), rate_func=linear)
        self.say("The spring stores potential energy, one half x squared. So the Lagrangian is one half x dot squared, "
                 "minus one half x squared.", Write(eqs))

        # ---------- B. du centre au centre en τ = 4
        zs = VGroup(*[VGroup(Dot(ax.c2p(z, 0), radius=0.07, color=FG),
                             MathTex(s, font_size=30).next_to(ax.c2p(z, 0), DOWN, buff=0.18).shift(0.12 * RIGHT))
                      for z, s in ((np.pi, r"\pi"), (2 * np.pi, r"2\pi"))])
        tl = DashedLine(ax.c2p(TAU, -1.3), ax.c2p(TAU, 1.3), color=RED, stroke_width=2.5, dash_length=0.08)
        tlab = MathTex(r"\tau = 4", font_size=32, color=RED).next_to(ax.c2p(TAU, 1.3), UP, buff=0.1)
        goal = caption(r"start at the centre at $t = 0$, be back at the centre at $t = \tau = 4$",
                       size=F_TXT, color=FG).move_to([0, -2.6, 0])
        self.say("Now ask: which path starts at the centre at time zero, and is back at the centre at time four?",
                 FadeOut(eqs), FadeIn(goal), Create(tl), FadeIn(tlab))
        self.say("A swinging mass passes the centre only at pi, two pi, and so on. Not at four. So the only true path "
                 "is not to move at all.", FadeIn(zs))
        self.remove(sm, link)
        flat = Line(ax.c2p(0, 0), ax.c2p(TAU, 0), color=GOLD, stroke_width=5)
        s0 = label(r"true path: $x(t) = 0$, \ $S = 0$", size=F_TXT, color=GOLD).move_to([0, -2.6, 0])
        rest_m = spring_mass(0.0)
        self.add(rest_m)
        self.say("The mass stays at rest. Its action is zero.", FadeOut(trace), Create(flat), FadeOut(goal),
                 FadeIn(s0))
        self.remove(trace)
        self.wait(0.3)
        self.play(FadeOut(s0), FadeOut(zs), run_time=0.6)

        # ---------- C. trajets d'essai : comment on obtient S(ε)
        E = ValueTracker(0.0)
        mode = {"n": 1}
        visited = {1: [0.0, 0.0], 2: [0.0, 0.0]}
        Tm = ValueTracker(0.0)
        Tm.add_updater(lambda m, dt: m.set_value((m.get_value() + 1.3 * dt) % TAU))
        self.add(Tm)

        def xt(t):
            return E.get_value() * eta(t, mode["n"])
        tg = np.linspace(0, TAU, 200)
        trial = always_redraw(lambda: curve(ax, tg, xt(tg), COL[mode["n"]], 3.5))
        mover = always_redraw(lambda: VGroup(spring_mass(xt(Tm.get_value()), COL[mode["n"]]),
                                             Dot(ax.c2p(Tm.get_value(), xt(Tm.get_value())), radius=0.07,
                                                 color=COL[mode["n"]])))
        # barres
        base_y, sc = 0.75, 0.6
        bxs = [2.75, 4.5, 6.25]
        heads = VGroup(MathTex(r"K = \int\tfrac12\dot x^2\,\dd t", font_size=24, color=RED),
                       MathTex(r"P = \int\tfrac12 x^2\,\dd t", font_size=24, color=BLUE),
                       MathTex(r"S = K - P", font_size=24, color=GOLD))
        for h, x in zip(heads, bxs):
            h.move_to([x, 2.75, 0])

        def kps():
            k, p = COEF[mode["n"]]
            e2 = E.get_value() ** 2
            return k * e2, p * e2, (k - p) * e2

        def bars():
            vals = kps()
            g = VGroup(Line([2.2, base_y, 0], [6.8, base_y, 0], color=MUTED, stroke_width=1.5))
            for v, x, c in zip(vals, bxs, (RED, BLUE, GOLD)):
                if abs(v) > 1e-3:
                    g.add(Rectangle(width=0.55, height=abs(v) * sc, stroke_width=0, fill_color=c, fill_opacity=0.85)
                          .move_to([x, base_y + v * sc / 2, 0]))
                g.add(MathTex(f"{v:+.2f}", font_size=26, color=c).move_to([x, base_y - 0.55, 0]))
            return g
        B = always_redraw(bars)
        bx, bl = plain_axes((-1.1, 1.1), (-0.6, 1.6), 4.0, 2.4, xl=r"\varepsilon", fs=30)
        VGroup(bx, bl).move_to([4.4, -2.1, 0])
        sl = MathTex(r"S(\varepsilon)", font_size=30, color=MUTED).next_to(bx.c2p(0, 1.6), RIGHT, buff=0.15)

        def traced():
            g = VGroup()
            for n in (1, 2):
                lo, hi = visited[n]
                if hi - lo > 0.01:
                    ee = np.linspace(lo, hi, 80)
                    k, p = COEF[n]
                    g.add(curve(bx, ee, (k - p) * ee ** 2, COL[n], 3))
            n = mode["n"]; e = E.get_value()
            visited[n][0] = min(visited[n][0], e); visited[n][1] = max(visited[n][1], e)
            k, p = COEF[n]
            g.add(Dot(bx.c2p(e, (k - p) * e * e), radius=0.07, color=COL[n]))
            return g
        TR = always_redraw(traced)
        trlab = MathTex(r"x(t) = \varepsilon\,\sin(\pi t/\tau)", font_size=34, color=COL[1]).move_to([-2.2, -1.65, 0])
        trlab2 = MathTex(r"x(t) = \varepsilon\,\sin(2\pi t/\tau)", font_size=34, color=COL[2]).move_to(trlab)
        self.remove(rest_m)
        self.add(trial, mover)
        self.during("Now try other paths with the same ends. First, a slow bump: up, and back to the centre at time "
                    "four. The mass would never do this on its own: we drive it along this path, just to compute its "
                    "action.", FadeIn(trlab), E.animate.set_value(0.8), rate_func=smooth)
        self.add(B)
        self.during("The action is the kinetic part, minus the potential part. Here the mass moves slowly, but spends a "
                    "long time away from the centre. The potential part is bigger, so the action is negative.",
                    FadeIn(heads))
        self.add(TR)
        self.during("Now change the size of the bump, and turn it upside down, recording the action every time. The "
                    "points draw a curve, S of epsilon. It bends down: along this direction, the true path, at epsilon "
                    "equals zero, is a maximum.", Create(bx), FadeIn(bl), FadeIn(sl),
                    E.animate.set_value(-1.0), rate_func=smooth)
        self.play(E.animate.set_value(1.0), run_time=3.0)
        self.play(E.animate.set_value(0.0), run_time=1.5)
        mode["n"] = 2
        self.play(FadeOut(trlab), FadeIn(trlab2), run_time=0.5)
        self.during("Second test: a faster wiggle, up, then down, then back. Now the mass has to move quickly: the "
                    "kinetic part wins, and the action goes up.", E.animate.set_value(0.8), rate_func=smooth)
        self.during("Record it for every size. This curve bends up: along this direction, the true path is a minimum.",
                    E.animate.set_value(-1.0), rate_func=smooth)
        self.play(E.animate.set_value(0.0), run_time=1.5)
        sad = label(r"a saddle: \emph{stationary}, not least", size=36, color=GOLD).move_to([-2.2, -2.7, 0])
        self.say("So the true path is neither a minimum nor a maximum: it is a saddle point. What nature really asks is "
                 "that the action be stationary. Least action is a historical name; stationary action is the truth.",
                 FadeIn(sad))
        Tm.clear_updaters()
        self.clear(hold=0.8)
        self.remove(trial, mover, B, TR, Tm)
