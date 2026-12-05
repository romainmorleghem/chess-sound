"""s04 · Vive les champs : mesures locales ; points séparés par un intervalle de genre espace (Terre / Andromède) :
[Ô(x), Ô(y)] = 0 ; il faut des champs à valeurs opérateurs φ̂(x) ; bilan."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD,
                RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, plain_axes, F_EQ,
                F_TXT, F_NOTE)
from manim import LaggedStart, Polygon


class Fields(Narrated):
    def construct(self):
        self.chapter("8.4 · Long live fields")
        ax, al = plain_axes((-4, 4), (-0.3, 3.2), 7.0, 3.6, xl="x", yl="t", fs=30)
        VGroup(ax, al).move_to([-2.4, -0.3, 0])
        o, a = ax.c2p(-2.6, 0.8), ax.c2p(2.4, 1.0)
        cone = Polygon(o, ax.c2p(-0.4, 3.0), ax.c2p(-4.0, 3.0), ax.c2p(-4.0, 2.2),   # cône futur |Δx| ≤ Δt, coupé à x = −4
                       stroke_width=0, fill_color=GOLD, fill_opacity=0.15)
        pts = VGroup(Dot(o, radius=0.1, color=TEAL), Dot(a, radius=0.1, color=PURPLE),
                     Tex("here, now", font_size=28, color=TEAL).next_to(o, DOWN, buff=0.15),
                     Tex("Andromeda, one second later", font_size=28, color=PURPLE).next_to(a, DOWN, buff=0.15))
        sep = DashedLine(o, a, color=RED, stroke_width=2.5)
        self.say("So what do we do instead? Think about what an observer can actually measure. You can measure things "
                 "here and now, at your own point in spacetime.", Create(ax), FadeIn(al), FadeIn(pts[0]), FadeIn(pts[2]),
                 FadeIn(cone))
        self.say("You cannot measure what happens in the Andromeda galaxy one second later: no signal could reach you. "
                 "The two events are separated by a space-like interval.", FadeIn(pts[1]), FadeIn(pts[3]), Create(sep),
                 speech="You cannot measure what happens in the Andromeda galaxy one second later: no signal could reach "
                        "you. The two events are separated by a space-like interval.")
        cm = eq(r"\big[\hat O(x), \hat O(y)\big] = 0\quad\text{if } (x - y)^2 < 0", size=40, color=GOLD).move_to([3.6, 1.6, 0])
        self.say("Quantum mechanically, measurements at two such points must not influence each other: the operators "
                 "measuring them must commute.", Write(cm))
        f = VGroup(MathTex(r"\hat\phi(x)", font_size=60, color=GOLD),
                   Tex(r"an operator at every point", font_size=F_TXT), Tex(r"of spacetime", font_size=F_TXT)).arrange(DOWN, buff=0.2)
        f.move_to([3.6, -1.0, 0])
        self.say("This is exactly what fields are good at: a quantity defined at each point, measured locally. So we "
                 "need fields whose values are operators: quantum fields, phi hat of x.", FadeIn(f))
        self.clear(hold=0.5)
        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"$\hat U(t_2, t_1) = \mathrm{e}^{-\mathrm{i}\hat H(t_2 - t_1)}$: composes, inverts, unitary", GOLD),
            (r"Schr\"odinger: states evolve; Heisenberg: operators evolve, same predictions", TEAL),
            (r"$\mathrm{d}\hat O_H/\mathrm{d}t = \mathrm{i}[\hat H, \hat O_H]$", FG),
            (r"one relativistic particle leaks outside its light cone; squeezing it makes pairs", RED),
            (r"the cure: operator-valued fields $\hat\phi(x)$, commuting at space-like separation", PURPLE)]]).arrange(DOWN, buff=0.42)
        self.say("Let us take stock. Time evolution is a unitary operator, the exponential of the Hamiltonian. We can "
                 "put the time dependence in the states or in the operators. But a single relativistic particle leaks "
                 "outside its light cone, and squeezing it creates pairs. The way out is quantum fields.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6), run_time=7.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
