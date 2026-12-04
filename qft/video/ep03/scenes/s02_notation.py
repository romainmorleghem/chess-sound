"""s02 · Changer de notation : |p1 p2 p1⟩ (A, B, C) → on compte : |2100…⟩ ; H|n1 n2 …⟩ = Σ n_m E_m ;
chaque colonne devient une échelle d'oscillateur : particules dans l'état p_m ↔ quanta dans l'oscillateur k."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD, RED,
                BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, F_EQ,
                F_TXT, F_NOTE)
from d03 import Slots, ket_tex
from manim import LaggedStart, ReplacementTransform, Indicate, TransformMatchingShapes

OCC = [2, 1, 0, 0, 0]


class Notation(Narrated):
    def construct(self):
        self.chapter("3.2 · Counting instead of naming")
        S = Slots(M=5, x0=-4.0, dx=2.0, y=-1.2)
        A = Dot(S.spot(0, 0), radius=0.13, color=GOLD)
        B = Dot(S.spot(1, 0), radius=0.13, color=GOLD)
        Cc = Dot(S.spot(0, 1), radius=0.13, color=GOLD)
        tags = VGroup(MathTex("A", font_size=30).next_to(A, LEFT, buff=0.15),
                      MathTex("B", font_size=30).next_to(B, LEFT, buff=0.15),
                      MathTex("C", font_size=30).next_to(Cc, LEFT, buff=0.15))
        old = eq(r"|p_1\,p_2\,p_1\rangle", size=F_EQ + 4).move_to([0, 2.3, 0])
        cap = caption(r"particle A in $p_1$, B in $p_2$, C in $p_1$", size=F_TXT).next_to(old, DOWN, buff=0.25)
        self.say("Here is the old way. Three particles, each in a momentum state. We write particle A in p one, B in p "
                 "two, and C in p one again.", Create(S.axis), FadeIn(A), FadeIn(B), FadeIn(Cc), FadeIn(tags),
                 Write(old), FadeIn(cap),
                 speech="Here is the old way. Three particles, each in a momentum state. We write particle eh in p one, "
                        "bee in p two, and see in p one again.")
        new = eq(ket_tex(OCC) + r"\cdots", size=F_EQ + 8, color=GOLD).move_to(old)
        cap2 = caption(r"two particles in $p_1$, one in $p_2$, none elsewhere", size=F_TXT).next_to(new, DOWN, buff=0.25)
        nums = VGroup(*[MathTex(str(n), font_size=40, color=GOLD).move_to(S.spot(i, 0) + 2.2 * UP) for i, n in enumerate(OCC)])
        self.say("But the names carry no information. All that matters is how many particles sit in each state. So "
                 "just write the counts: two, one, zero, zero, and so on. This is the occupation number "
                 "representation.", FadeOut(tags), ReplacementTransform(old, new), ReplacementTransform(cap, cap2),
                 FadeIn(nums), run_time=2.0)
        self.wait(0.5)
        H = eq(r"\hat H\,|n_1 n_2 \dots\rangle = \Big(\sum_m n_m E_m\Big)\,|n_1 n_2 \dots\rangle", size=40).move_to([0, 0.75, 0])
        self.say("The energy of such a state is easy: the number of particles in each state, times that state's energy, "
                 "summed.", FadeOut(nums), Write(H))
        self.wait(0.3)

        # ---------- l'analogie avec les oscillateurs
        self.play(FadeOut(H), FadeOut(cap2), run_time=0.5)
        rungs = VGroup()
        balls = VGroup()
        for i, n in enumerate(OCC):
            for k in range(4):
                y = S.y + 0.3 + k * 0.42
                rungs.add(Line([S.x(i) - 0.55, y, 0], [S.x(i) + 0.55, y, 0], color=TEAL if k else MUTED, stroke_width=2.5))
            balls.add(Dot([S.x(i), S.y + 0.3 + n * 0.42 + 0.1, 0], radius=0.1, color=TEAL))
        stack = VGroup(A, B, Cc)
        self.say("Now look at this list with fresh eyes. Two quanta here, one there. That is exactly how we described "
                 "independent harmonic oscillators: a number of quanta on each ladder.", Create(rungs),
                 ReplacementTransform(stack, VGroup(balls[0], balls[1])), FadeIn(VGroup(*balls[2:])), run_time=2.5)
        tab = aligned([(r"\text{quanta in oscillator } k", r"\text{particles in momentum state } p_m"),
                       (r"E = \sum_k n_k\,\hbar\omega_k", r"E = \sum_m n_m\,E_m")], size=34, buff=0.3, sep=r"\longleftrightarrow")
        tab.move_to([0, 2.3, 0])
        self.play(FadeOut(new), run_time=0.4)
        self.say("Quanta in oscillators, particles in momentum states: the counting is identical. Every momentum "
                 "state behaves like an oscillator, and the number of particles in it is its number of quanta.",
                 Write(tab), run_time=2.5)
        self.clear(hold=0.8)
