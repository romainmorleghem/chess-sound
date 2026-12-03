"""s01 · Qu'est-ce qu'un champ ? Une règle point → valeur (sonde sur une carte de couleur), l'entrée est un événement
(le champ évolue), sorties possibles (scalaire, vecteur, complexe), lignes de champ de Faraday (dipôle, intégrées)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, Circle, FadeIn, FadeOut, Create, Write,
                ValueTracker, DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL,
                UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE, Rectangle)
from e00 import heat_image, colormap, phasors
from manim import LaggedStart, linear, smooth, there_and_back

KS = np.array([[1.1, 0.5], [-0.6, 1.0], [0.4, -1.3]])
PH = np.array([0.0, 1.0, 2.0])
AM = np.array([1.0, 0.9, 0.7])


def phi(x, y, t):
    """Champ scalaire libre et sans masse (somme d'ondes planes, ω = |k|), normalisé dans [−1, 1]."""
    v = 0.0
    for k, p, a in zip(KS, PH, AM):
        v = v + a * np.cos(k[0] * x + k[1] * y - np.hypot(*k) * t + p)
    return v / AM.sum()


class Field(Narrated):
    def construct(self):
        self.chapter("0.1 · What is a field?")
        W, H, C = 6.6, 4.2, np.array([-3.2, -0.2, 0])
        L = 6.0                                     # demi-largeur physique du panneau
        gx, gy = np.meshgrid(np.linspace(-L, L, 220), np.linspace(L * H / W, -L * H / W, 140))
        T = ValueTracker(0.0)
        img = heat_image(phi(gx, gy, 0), W, H, C)
        img.add_updater(lambda m: m.pixel_array.__setitem__(slice(None), np.dstack(
            [colormap(phi(gx, gy, T.get_value())), np.full(gx.shape, 255, np.uint8)])))
        frame = Rectangle(width=W, height=H, color=MUTED, stroke_width=1.5).move_to(C)

        def s2p(x, y):
            return C + np.array([x * W / (2 * L), y * W / (2 * L), 0])

        S = ValueTracker(0.0)                       # paramètre du trajet de la sonde

        def probe_xy():
            s = S.get_value()
            return 4.2 * np.sin(0.9 * s), 2.2 * np.sin(1.7 * s + 0.4)

        probe = always_redraw(lambda: VGroup(Circle(radius=0.13, color=FG, stroke_width=2.5).move_to(s2p(*probe_xy())),
                                             Dot(s2p(*probe_xy()), radius=0.03, color=FG)))
        val = DecimalNumber(0, num_decimal_places=2, include_sign=True, font_size=F_EQ, color=GOLD)
        val.add_updater(lambda m: m.set_value(phi(*probe_xy(), T.get_value())))
        read = VGroup(MathTex(r"\phi(x, y) =", font_size=F_EQ), val).arrange(RIGHT, buff=0.2).move_to([3.6, 1.6, 0])
        val.add_updater(lambda m: m.next_to(read[0], RIGHT, buff=0.2))
        self.during("What exactly is a field? Think of it as a rule. You give it a point, and it gives you back a "
                    "value. Here the value is a single number, shown as a colour: red for positive, blue for negative.",
                    FadeIn(img), Create(frame))
        self.add(probe, read)
        self.during("Move the probe around, and read the number off. That number, at that point, is the field.",
                    S.animate.set_value(3.2), rate_func=smooth)

        # ---------- l'entrée est un événement
        self.during("But the field also changes with time. Keep the probe still, and the reading keeps changing. So "
                    "the real input is not a point of space: it is a point of space and time, an event.",
                    T.animate.set_value(5.0), rate_func=linear)
        m1 = eq(r"\phi : (t, x, y, z) \longmapsto \phi(t, x, y, z)", size=36).move_to([3.6, 0.0, 0])
        m2 = eq(r"\phi(x^\mu), \qquad x^\mu = (t, \vb{x})", size=F_EQ, substrings_to_isolate=["x^\\mu"]).move_to([3.6, -1.3, 0])
        m2.set_color_by_tex("x^\\mu", TEAL)
        self.during("Four numbers in, one number out. We will write the four numbers as x super mu, so the field is "
                    "phi of x super mu.", Write(m1), FadeIn(m2, shift=0.2 * UP), T.animate.set_value(9.0),
                    rate_func=linear)
        self.clear(img, frame, probe, read, m1, m2, hold=0.4)
        img.clear_updaters(); val.clear_updaters()
        self.remove(probe)

        # ---------- trois sortes de sorties
        cx = [-4.6, 0.0, 4.6]
        pw, ph = 3.9, 3.0
        frames = VGroup(*[Rectangle(width=pw, height=ph, color=MUTED, stroke_width=1.2).move_to([c, 0.4, 0]) for c in cx])
        sx, sy = np.meshgrid(np.linspace(-3, 3, 120), np.linspace(2.3, -2.3, 92))
        sc = heat_image(phi(sx, sy, 0), pw, ph, frames[0].get_center())
        # vecteur : champ électrique d'un dipôle (charges ±1 en x = ±1.2), flèches de longueur bornée
        qs = [(1.0, np.array([-1.0, 0.0])), (-1.0, np.array([1.0, 0.0]))]

        def E(p):
            e = np.zeros(2)
            for q, r0 in qs:
                d = p - r0
                e += q * d / np.linalg.norm(d) ** 3
            return e
        sc_v = pw / 6.0                              # scène / unité physique dans les petits panneaux
        arrows = VGroup()
        for X in np.linspace(-2.6, 2.6, 9):
            for Y in np.linspace(-1.9, 1.9, 7):
                e = E(np.array([X, Y])); n = np.linalg.norm(e)
                if n > 12 or n == 0:
                    continue
                d = e / n * 0.27 * min(1, 0.4 + n)
                c0 = frames[1].get_center() + sc_v * np.array([X, Y, 0])
                arrows.add(Arrow(c0 - d[0] * RIGHT / 2 - d[1] * UP / 2, c0 + d[0] * RIGHT / 2 + d[1] * UP / 2, buff=0,
                                 color=TEAL, stroke_width=2.5, max_tip_length_to_length_ratio=0.35,
                                 max_stroke_width_to_length_ratio=12))
        chg = VGroup(Dot(frames[1].get_center() + sc_v * np.array([-1, 0, 0]), radius=0.09, color=RED),
                     Dot(frames[1].get_center() + sc_v * np.array([1, 0, 0]), radius=0.09, color=BLUE))
        # complexe : ψ = e^{i(kx − ωt)}, une aiguille par point
        Tc = ValueTracker(0.0)
        px = np.linspace(-1.6, 1.6, 9)
        py = np.linspace(-1.1, 1.1, 5)
        clocks = always_redraw(lambda: VGroup(*[phasors(frames[2].get_center()[0] + px,
                                                        2.2 * px - 2.2 * Tc.get_value(),
                                                        frames[2].get_center()[1] + y, r=0.17) for y in py]))
        labs = VGroup(
            VGroup(Tex("scalar", font_size=F_TXT, color=GOLD), MathTex(r"\phi(x)\in\mathbb{R}", font_size=36)),
            VGroup(Tex("vector", font_size=F_TXT, color=TEAL), MathTex(r"\vb{E}(x)", font_size=36)),
            VGroup(Tex("complex", font_size=F_TXT, color=PURPLE), MathTex(r"\psi(x)\in\mathbb{C}", font_size=36)))
        for l, f in zip(labs, frames):
            l.arrange(DOWN, buff=0.15).next_to(f, DOWN, buff=0.3)
        self.say("The output need not be a single number.", FadeIn(frames), FadeIn(sc), FadeIn(labs[0]))
        self.say("It can be an arrow at every point, like the electric field around two charges.",
                 LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.01), FadeIn(chg), FadeIn(labs[1]), run_time=2.5)
        self.add(clocks)
        self.during("Or a complex number: a length and a phase, drawn as a little clock hand. In a wave, the hands "
                    "turn together, each slightly behind its neighbour.", FadeIn(labs[2]),
                    Tc.animate.set_value(4.0), rate_func=linear)
        more = label(r"later: spinors $\psi_\alpha(x)$, tensors $T^{\mu\nu}(x)$, \dots", color=MUTED).to_edge(DOWN, buff=0.45)
        self.say("Later in the series we will meet stranger outputs, spinors and tensors. The rule is always the same: "
                 "one object, attached to every event.", FadeIn(more))
        self.clear(frames, sc, arrows, chg, clocks, labs, more, hold=0.4)
        self.remove(clocks)

        # ---------- Faraday : lignes de champ (intégrées numériquement)
        u = 1.25
        q2 = [(1.0, np.array([-1.6, 0.0])), (-1.0, np.array([1.6, 0.0]))]

        def E2(p):
            e = np.zeros(2)
            for q, r0 in q2:
                d = p - r0
                e += q * d / np.linalg.norm(d) ** 3
            return e
        lines = VGroup()
        for a in np.linspace(0, 2 * np.pi, 18, endpoint=False) + np.pi / 18:
            p = q2[0][1] + 0.12 * np.array([np.cos(a), np.sin(a)])
            pts = [p.copy()]
            for _ in range(3000):
                k1 = E2(p); k1 /= np.linalg.norm(k1)
                k2 = E2(p + 0.01 * k1); k2 /= np.linalg.norm(k2)
                p = p + 0.02 * k2
                pts.append(p.copy())
                if np.linalg.norm(p - q2[1][1]) < 0.1 or abs(p[0]) * u > 6.8 or p[1] * u - 0.3 > 2.25 or p[1] * u - 0.3 < -3.7:
                    break
            from manim import VMobject
            m = VMobject(stroke_color=TEAL, stroke_width=2.2)
            m.set_points_smoothly([np.array([x * u, y * u - 0.3, 0]) for x, y in pts[::4]])
            lines.add(m)
        ch = VGroup(Dot([q2[0][1][0] * u, -0.3, 0], radius=0.14, color=RED),
                    Dot([q2[1][1][0] * u, -0.3, 0], radius=0.14, color=BLUE),
                    MathTex("+", font_size=30, color="#0E1116").move_to([q2[0][1][0] * u, -0.3, 0]),
                    MathTex("-", font_size=30, color="#0E1116").move_to([q2[1][1][0] * u, -0.3, 0]))
        names = VGroup(Tex("Faraday: lines of force", font_size=F_TXT, color=TEAL),
                       Tex("Maxwell: equations for them", font_size=F_TXT, color=FG)).arrange(RIGHT, buff=1.2).to_edge(UP, buff=1.0)
        self.say("The idea is older than quantum mechanics. Michael Faraday pictured lines of force filling the space "
                 "around charges and magnets, as something real in their own right.", FadeIn(ch), FadeIn(names[0]),
                 LaggedStart(*[Create(l) for l in lines], lag_ratio=0.08), run_time=4.0)
        self.say("James Clerk Maxwell turned those pictures into equations, and found that light is a ripple of the "
                 "electromagnetic field.", FadeIn(names[1]))
        concl = label(r"QFT: \emph{matter} is made of field ripples too.", size=36, color=GOLD).to_edge(DOWN, buff=0.5)
        self.say("Quantum field theory takes the last step. Matter itself, electrons and quarks, is made of ripples "
                 "of fields.", Write(concl))
        self.clear(hold=0.8)
