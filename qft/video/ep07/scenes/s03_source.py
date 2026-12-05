"""s03 · Source extérieure : ℒ + Jφ ⇒ (∂² + m²)φ = J. Source ponctuelle statique : φ = e^{−m|x|}/2m (réseau, curseur m :
portée 1/m). Source oscillante Ω = 1 : m = 0.6 < Ω rayonne des ondes ; m = 1.6 > Ω reste accroché (simulation)."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, F_EQ, F_TXT, F_NOTE)
from e07 import Field, run, static_source, osc_source, X
from d07 import plot, baseline, frame_at, sx
from manim import linear, smooth, DashedVMobject

FHI = run(Field(0 * X, 0 * X, m=0.6, source=osc_source(1.0)), 24.0, 5)
FLO = run(Field(0 * X, 0 * X, m=1.6, source=osc_source(1.0)), 24.0, 5)


class Source(Narrated):
    def construct(self):
        self.chapter("7.3 · An external source")
        L = eq(r"\mathcal L = \tfrac12(\partial_\mu\phi)^2 - \tfrac12 m^2\phi^2 + J(x)\,\phi", size=F_EQ, color=GOLD, at=2.6)
        E = eq(r"\big(\partial^2 + m^2\big)\phi = J(x)", size=F_EQ + 4, at=1.4)
        self.say("Next, let the field be pushed by something outside it, a source J of x, which enters the Lagrangian "
                 "as J times phi. The wave equation now has a right-hand side.", Write(L), Write(E))
        M = ValueTracker(1.0)
        y = -2.3
        src = Dot([0, y, 0], radius=0.1, color=RED)
        prof = always_redraw(lambda: plot(2 * M.get_value() * static_source(M.get_value()), y, h=2.6, color=GOLD))
        rd = always_redraw(lambda: MathTex(rf"m = {M.get_value():.2f},\quad \text{{range}}\ 1/m = {1 / M.get_value():.2f}",
                                           font_size=32, color=GOLD).move_to([3.6, 0.3, 0]))
        fm = eq(r"\phi(x) = \frac{\ee^{-m|x|}}{2m}", size=40, color=GOLD).move_to([-3.8, 0.2, 0])
        self.add(baseline(y), prof, rd)
        self.say("Hold a point source still. The field settles into a lump around it, falling off exponentially: e to "
                 "the minus m times the distance.", FadeIn(src), Write(fm))
        self.during("Make the mass larger, and the lump shrinks: a heavy field only reaches a distance of about one "
                    "over m. A light field reaches far.", M.animate.set_value(3.0), rate_func=smooth)
        self.play(M.animate.set_value(0.35), run_time=3.0)
        self.clear(fm, prof, rd, src, hold=0.3)
        self.remove(prof, rd)
        self.play(FadeOut(L), E.animate.move_to([0, 2.6, 0]), run_time=0.6)
        S = ValueTracker(0.0)
        y0, y1 = 0.3, -2.1
        r0 = always_redraw(lambda: plot(frame_at(FHI, S.get_value()), y0, h=1.4, color=TEAL))
        r1 = always_redraw(lambda: plot(frame_at(FLO, S.get_value()), y1, h=1.4, color=GOLD))
        tg = VGroup(MathTex(r"m = 0.6 < \Omega", font_size=30, color=TEAL).move_to([-5.0, y0 + 1.0, 0]),
                    MathTex(r"m = 1.6 > \Omega", font_size=30, color=GOLD).move_to([-5.0, y1 + 1.0, 0]))
        om = MathTex(r"J = \delta(x)\cos\Omega t,\quad \Omega = 1", font_size=34).move_to([0, 1.6, 0])
        dots = VGroup(Dot([0, y0, 0], radius=0.08, color=RED), Dot([0, y1, 0], radius=0.08, color=RED))
        self.add(baseline(y0), baseline(y1), r0, r1, dots)
        self.say("Now shake the source up and down at a fixed frequency omega, in two theories with different masses.",
                 FadeIn(om), FadeIn(tg))
        self.during("If omega is above the mass, the source has enough energy to make real waves, and they stream away. "
                    "If omega is below the mass, it cannot: the field just jiggles near the source, and nothing gets "
                    "out.", S.animate.set_value(len(FHI) - 1), rate_func=linear)
        self.clear(hold=0.8)
        self.remove(r0, r1)
