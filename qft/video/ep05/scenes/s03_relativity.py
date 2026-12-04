"""s03 · Particule libre relativiste : L = −mc²/γ, S = −mc² ∫dτ ; diagramme d'espace-temps A → B : la ligne droite a le
plus grand temps propre (τ calculé pour chaque trajet tordu, validé) ; p = γmv, E = γmc², limite ½mv²."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e05 import proper_time, wiggly
from manim import LaggedStart, DashedLine

T = 10.0
WIG = [(0.8, 1, TEAL), (0.5, 3, PURPLE), (0.3, 6, BLUE), (1.5, 2, RED)]


class Relativistic(Narrated):
    def construct(self):
        self.chapter("5.3 · A relativistic particle")
        L = eq(r"L = -\frac{mc^2}{\gamma} = -mc^2\sqrt{1 - v^2/c^2}", size=F_EQ, color=GOLD).move_to([3.4, 2.6, 0])
        S = eq(r"S = \int L\,\dd t = -mc^2\int \dd\tau", size=F_EQ).next_to(L, DOWN, buff=0.4)
        self.say("Now let us include relativity. The action of a free particle must be the same for every observer. "
                 "The simplest choice is minus m c squared over gamma.", Write(L))
        self.say("Since d t over gamma is the time ticking on the particle's own clock, its proper time, the action is "
                 "just minus m c squared times the proper time along the path.", Write(S))
        ax, al = plain_axes((-1.9, 1.9), (0, 10.5), 3.8, 6.2, xl="x", yl="t", fs=30)
        VGroup(ax, al).move_to([-3.6, -0.5, 0])
        t = np.linspace(0, T, 2001)
        A, B = Dot(ax.c2p(0, 0), color=FG), Dot(ax.c2p(0, T), color=FG)
        ab = VGroup(MathTex("A", font_size=30).next_to(A, RIGHT, buff=0.12), MathTex("B", font_size=30).next_to(B, RIGHT, buff=0.12))
        straight = Line(ax.c2p(0, 0), ax.c2p(0, T), color=GOLD, stroke_width=4)
        self.say("Draw two events in spacetime, A and B, at the same place, ten seconds apart. The particle can just "
                 "sit still. Its clock ticks ten seconds.", Create(ax), FadeIn(al), FadeIn(A), FadeIn(B), FadeIn(ab),
                 Create(straight), speech="Draw two events in spacetime, eh and bee, at the same place, ten seconds apart. "
                 "The particle can just sit still. Its clock ticks ten seconds.")
        rows = VGroup(MathTex(rf"\tau = {proper_time(t, 0 * t):.3f}", font_size=34, color=GOLD))
        paths = VGroup()
        for a, n, c in WIG:
            paths.add(curve(ax, wiggly(t, T, a, n), t, c, 3))
            rows.add(MathTex(rf"\tau = {proper_time(t, wiggly(t, T, a, n)):.3f}", font_size=34, color=c))
        rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([3.4, -1.4, 0])
        self.say("Or it can wander off and come back. Every wiggly path reaches B with less time on its clock. Moving "
                 "clocks run slow.", LaggedStart(*[Create(p) for p in paths], lag_ratio=0.3), FadeIn(rows), run_time=3.0,
                 speech="Or it can wander off and come back. Every wiggly path reaches bee with less time on its clock. "
                        "Moving clocks run slow.")
        self.play(FadeOut(S), run_time=0.4)
        mx = VGroup(label(r"free particle: straight line", size=F_TXT, color=GOLD),
                    label(r"$=$ maximum proper time $=$ least action", size=F_TXT, color=GOLD)).arrange(DOWN, buff=0.12)
        mx.move_to([3.4, -3.25, 0])
        self.say("So minimizing the action means maximizing the proper time, and the winner is the straight world line: "
                 "a free particle moves in a straight line at constant speed. The traveller who zigzags comes back "
                 "younger: that is the twin paradox.", FadeIn(mx), run_time=1.5)
        self.clear(hold=0.4)

        pe = aligned([(r"p", r"\frac{\partial L}{\partial v} = \gamma m v"),
                      (r"E", r"p\,v - L = \gamma m c^2")], size=F_EQ + 2, buff=0.4).move_to([0, 1.3, 0])
        pe[0][0].set_color(BLUE); pe[1][0].set_color(RED)
        self.say("From this Lagrangian, the canonical momentum is gamma m v, and the Hamiltonian, the energy, is gamma m "
                 "c squared: the famous relativistic formulas fall straight out.", Write(pe), run_time=2.0)
        lo = eq(r"v \ll c:\quad L \approx -mc^2 + \tfrac12 m v^2", size=40, color=MUTED).move_to([0, -1.2, 0])
        self.say("And at low speed, the Lagrangian becomes a constant plus one half m v squared: the familiar kinetic "
                 "energy is back.", Write(lo))
        self.clear(hold=0.8)
