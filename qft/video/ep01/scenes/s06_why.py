"""s06 · Pourquoi ça marche : chaque trajet x_cl + εη porte la phase e^{iS/ħ}, S(ε) = S0 + c ε² (c = π²/4τ, exact) ;
flèches mises bout à bout (spirale de Cornu) : seuls les trajets proches du trajet stationnaire s'ajoutent ; ħ → petit :
il ne reste que le trajet classique. Lumière : phase = ωt → Fermat. Bilan de l'épisode."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, plain_axes, curve, F_EQ, F_TXT, F_NOTE, lerp_color)
from e01 import TAU, TT, x_cl, eta
from manim import smooth, linear, LaggedStart

C2 = np.pi ** 2 / (4 * TAU)                          # S(ε) − S0 = C2 ε² (validé)
EPS = np.linspace(-1.6, 1.6, 321)
D_EPS = EPS[1] - EPS[0]
CENTER = np.array([3.5, -0.2, 0])
SCALE = 5.5                                           # longueur de flèche = SCALE · dε


def chain_points(hbar, upto=None):
    ph = C2 * EPS ** 2 / hbar
    steps = SCALE * D_EPS * np.c_[np.cos(ph), np.sin(ph)]
    pts = np.vstack([[0, 0], np.cumsum(steps, axis=0)])
    full = pts.copy()
    mid = (full.min(0) + full.max(0)) / 2
    pts = pts - mid
    if upto is not None:
        pts = pts[:upto + 1]
    return np.c_[pts, np.zeros(len(pts))] + CENTER, None


class Why(Narrated):
    def construct(self):
        self.chapter("1.6 · Why does it work?")
        q = label("Why should nature make the action stationary?", size=40).to_edge(UP, buff=1.0)
        self.say("Back to our question. Why should nature care about making the action stationary? And how does a "
                 "ray of light know which route is quickest?", FadeIn(q))
        ph = eq(r"\text{each path contributes } \ee^{\,\ii S/\hbar}", size=F_EQ + 4, color=GOLD).next_to(q, DOWN, buff=0.6)
        self.say("Quantum mechanics answers: it does not choose. A particle explores every path at once, and each "
                 "path contributes a little arrow, a phase, e to the i S over h-bar: its action, measured in units of "
                 "Planck's constant.", Write(ph), run_time=2.5)
        self.clear(q, ph, hold=0.3)

        # ---------- trajets et flèches
        ax, al = plain_axes((0, 2.15), (-1.2, 2.6), 5.2, 4.2, xl="t", yl="x", fs=32)
        VGroup(ax, al).move_to([-3.6, -0.3, 0])
        H = ValueTracker(0.15)
        N = ValueTracker(0)
        sel = np.arange(0, len(EPS), 16)

        def bundle():
            h = H.get_value()
            g = VGroup()
            for j in sel:
                e = EPS[j]
                w = np.clip(1.6 - C2 * e * e / (np.pi * h), 0, 1)        # 1 tant que la phase tourne de moins de π/2
                g.add(curve(ax, TT, x_cl(TT) + e * eta(TT), lerp_color(MUTED, GOLD, w), 2.2, 0.35 + 0.65 * w))
            return g
        paths = always_redraw(bundle)

        def arrows():
            n = int(N.get_value())
            if n < 1:
                return VGroup()
            pts, _ = chain_points(H.get_value(), n)
            m = VGroup()
            from qc import VMobject
            seg = VMobject(stroke_color=TEAL, stroke_width=3)
            seg.set_points_as_corners(pts)
            m.add(seg, Dot(pts[-1], radius=0.06, color=TEAL))
            j = min(n, len(EPS) - 1)
            m.add(curve(ax, TT, x_cl(TT) + EPS[j] * eta(TT), TEAL, 3.5))
            return m
        arr = always_redraw(arrows)
        self.say("Take the thrown ball again, and a whole family of paths around the true one.", Create(ax), FadeIn(al),
                 FadeIn(paths))
        self.add(arr)
        self.during("Now put the arrows of all these paths head to tail, one path after the other. Far from the true "
                    "path, the action changes quickly, so the arrows spin round, and curl up into tight spirals that "
                    "go nowhere.", N.animate.set_value(110), rate_func=linear)
        self.during("Near the true path, the action is stationary. Neighbouring paths have almost the same action, "
                    "their arrows point the same way, and they add up. This straight stretch is where the answer comes "
                    "from.", N.animate.set_value(210), rate_func=linear)
        self.play(N.animate.set_value(len(EPS) - 1), run_time=3.0, rate_func=linear)

        def total():
            pts, _ = chain_points(H.get_value())
            return Arrow(pts[0], pts[-1], buff=0, color=GOLD, stroke_width=5, max_tip_length_to_length_ratio=0.08)
        tot = always_redraw(total)
        self.say("The total, from the first arrow to the last, comes almost entirely from the paths close to the "
                 "stationary one, shown in gold.", FadeIn(tot))
        hb = always_redraw(lambda: MathTex(rf"\hbar = {H.get_value():.3f}", font_size=36, color=GOLD)
                           .move_to(CENTER + np.array([0, 3.0, 0])))
        self.add(hb)
        self.during("Now make h-bar smaller, as it effectively is for a ball you can hold in your hand. The gold bundle "
                    "shrinks onto a single path: the classical one. Stationary action is what quantum mechanics looks "
                    "like when h-bar is tiny.", H.animate.set_value(0.02), rate_func=smooth)
        self.wait(0.5)
        self.clear(hold=0.3)
        self.remove(paths, arr, tot, hb)

        light = eq(r"\text{light: } \ee^{-\ii\omega t} \;\Longrightarrow\; \text{stationary phase} = \text{stationary time}",
                   size=40, at=1.0)
        self.say("And light? For a ray of light, the phase is set by the travel time. Stationary phase means "
                 "stationary time. That is Fermat's principle. Light is not in a hurry: the other routes simply cancel "
                 "out.", Write(light), run_time=2.5)
        self.clear(light, hold=0.4)

        # ---------- bilan
        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"Fermat: light takes the route of stationary time", TEAL),
            (r"the Lagrangian $L = T - V$, the action $S = \int L\,\dd t$", GOLD),
            (r"true paths make $S$ stationary (not always least): $\delta S = 0$", GOLD),
            (r"Euler--Lagrange: $\partial L/\partial x - \frac{\dd}{\dd t}\,\partial L/\partial\dot x = 0$", FG),
            (r"fields: $S = \int \dd^4x\,\mathcal{L}$, \ $(\partial^2 + m^2)\phi = 0$", PURPLE),
            (r"why: every path carries $\ee^{\ii S/\hbar}$; only stationary ones survive", GREEN)]]).arrange(DOWN, buff=0.38)
        self.say("Let us take stock. Light follows the route of stationary time. Mechanics is summarised by one "
                 "function, the Lagrangian, kinetic minus potential energy, and true paths make its integral, the "
                 "action, stationary. The Euler-Lagrange equation turns any Lagrangian into equations of motion, for "
                 "particles and for fields alike. And the reason it all works is quantum: every path carries a phase, "
                 "and only the stationary ones survive.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6), run_time=8.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
