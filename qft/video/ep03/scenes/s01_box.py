"""s01 · Particule dans une boîte périodique : ψ = e^{ipx}/√L ; sur l'anneau, la phase doit se raccorder après un tour
(e^{ipL} = 1) → p_m = 2πm/L (curseur sur p : raccord seulement pour m entier) ; impulsions permises ; énergie et
impulsion de particules sans interaction s'additionnent (ħ = 1)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, DashedLine, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN,
                LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from manim import linear, smooth, LaggedStart, Arc

C = np.array([-3.6, 0.0, 0])
R = 1.9
NP = 36


class Box(Narrated):
    def construct(self):
        self.chapter("3.1 · A particle in a box")
        ring = Circle(radius=R, color=MUTED, stroke_width=2.5).move_to(C)
        seam = Line(C + (R - 0.35) * RIGHT, C + (R + 0.35) * RIGHT, color=RED, stroke_width=4)
        sl = MathTex(r"x = 0 \equiv L", font_size=30, color=RED).next_to(seam, RIGHT, buff=0.15)
        self.say("Put a single particle in a box of length L. To keep things simple, we glue the two ends together: "
                 "leaving on the right, the particle comes back on the left. The box is a ring.", Create(ring),
                 Create(seam), FadeIn(sl))
        P = ValueTracker(2.0)                      # p en unités de 2π/L

        def hands():
            g = VGroup()
            m = P.get_value()
            for j in range(NP):
                th = 2 * np.pi * j / NP
                c = C + R * np.array([np.cos(th), np.sin(th), 0])
                ph = 2 * np.pi * m * j / NP           # p x avec x = L j / NP
                g.add(Line(c, c + 0.32 * np.array([np.cos(ph), np.sin(ph), 0]), color=PURPLE, stroke_width=3))
            # raccord : aiguille « après un tour » comparée à celle de départ
            ph_end = 2 * np.pi * m
            c0 = C + R * RIGHT
            g.add(Line(c0, c0 + 0.5 * np.array([np.cos(ph_end), np.sin(ph_end), 0]), color=GOLD, stroke_width=4))
            mis = (ph_end + np.pi) % (2 * np.pi) - np.pi
            col = GREEN if abs(mis) < 0.05 else RED
            g.add(Dot(c0, radius=0.09, color=col))
            return g
        Hd = always_redraw(hands)
        psi = eq(r"\psi(x) = \frac{1}{\sqrt L}\,\ee^{\ii p x}", size=F_EQ + 4).move_to([3.4, 2.4, 0])
        self.add(Hd)
        self.say("A particle of definite momentum p is a plane wave, e to the i p x: a phase that turns steadily as "
                 "you move along. Each little hand shows that phase.", Write(psi))
        rd = always_redraw(lambda: MathTex(rf"pL/2\pi = {P.get_value():.2f}", font_size=36, color=GOLD).move_to([3.4, 1.0, 0]))
        self.add(rd)
        self.say("Go once around the ring. The phase must come back to where it started, otherwise the wave would "
                 "clash with itself at the seam. Here it does: the seam is green.")
        self.during("Change the momentum a little, and the hands no longer match at the seam. Red: forbidden.",
                    P.animate.set_value(2.6), rate_func=smooth)
        self.during("Only when p times L is a whole number of turns does the wave fit.", P.animate.set_value(3.0),
                    rate_func=smooth)
        cond = eq(r"\ee^{\ii pL} = 1 \;\Longrightarrow\; p_m = \frac{2\pi m}{L}", size=F_EQ, color=GOLD).move_to([3.4, -0.4, 0])
        self.say("So momentum is quantized: p equals two pi m over L, with m a whole number.", Write(cond))
        self.play(Create(keybox(cond)), run_time=0.6)
        ax = Line([0.6, -2.0, 0], [6.4, -2.0, 0], color=MUTED, stroke_width=2)
        pd = VGroup(*[Dot([3.5 + 0.55 * m, -2.0, 0], radius=0.07, color=GOLD) for m in range(-5, 6)])
        pl = MathTex(r"p", font_size=30, color=MUTED).next_to(ax, RIGHT, buff=0.1)
        br = MathTex(r"\tfrac{2\pi}{L}", font_size=28).next_to(VGroup(pd[5], pd[6]), DOWN, buff=0.15)
        self.say("The allowed momenta form a comb, evenly spaced by two pi over L.", Create(ax), FadeIn(pl),
                 LaggedStart(*[FadeIn(d, scale=0.5) for d in pd], lag_ratio=0.08), FadeIn(br))
        self.clear(hold=0.4)
        self.remove(Hd, rd)

        tw = aligned([(r"\hat p\,|p_1 p_2\rangle", r"(p_1 + p_2)\,|p_1 p_2\rangle"),
                      (r"\hat H\,|p_1 p_2\rangle", r"(E_{p_1} + E_{p_2})\,|p_1 p_2\rangle")], size=F_EQ, buff=0.4)
        tw.move_to([0, 0.9, 0])
        Ep = eq(r"E_p = \frac{p^2}{2m}", size=40, color=MUTED).next_to(tw, UP, buff=0.5)
        nb = caption(r"($\hbar = 1$; the particles do not interact)", size=F_TXT).next_to(tw, DOWN, buff=0.5)
        self.say("Now put in several particles that do not interact. Each has its own momentum and its own energy, and "
                 "the totals simply add up.", FadeIn(Ep), Write(tw), FadeIn(nb), run_time=2.5)
        self.clear(hold=0.8)
