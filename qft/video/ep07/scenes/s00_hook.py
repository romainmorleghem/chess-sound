"""s00 · Écrire une théorie = écrire un lagrangien : la chaîne ℒ → Euler–Lagrange → équation → ondes → particules."""
from qc import (Narrated, np, VGroup, Line, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD, RED,
                BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, F_EQ, F_TXT)
from manim import LaggedStart, RoundedRectangle


class Hook(Narrated):
    def construct(self):
        steps = [(r"$\mathcal L$", "a Lagrangian", GOLD), (r"$\partial\mathcal L/\partial\phi = \partial_\mu\,\partial\mathcal L/\partial(\partial_\mu\phi)$",
                                                          "Euler--Lagrange", FG),
                 (r"equation of motion", "", TEAL), (r"waves, $E(\boldsymbol p)$", "", PURPLE), (r"particles", "", RED)]
        boxes = VGroup()
        for t, sub, c in steps:
            b = VGroup(Tex(t, font_size=30, color=c))
            if sub:
                b.add(Tex(sub, font_size=22, color=MUTED))
            b.arrange(DOWN, buff=0.1)
            boxes.add(VGroup(RoundedRectangle(width=max(2.0, b.width + 0.4), height=1.2, corner_radius=0.15, color=c,
                                              stroke_width=2), b))
        boxes.arrange(RIGHT, buff=0.55).move_to([0, 0.3, 0])
        if boxes.width > 13.2:
            boxes.scale_to_fit_width(13.2)
        arrs = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.06, color=MUTED, stroke_width=3,
                              max_tip_length_to_length_ratio=0.3) for i in range(len(boxes) - 1)])
        self.say("How do physicists write down a new theory? Almost always the same way. They write down a Lagrangian.",
                 FadeIn(boxes[0]))
        self.say("Feed it to the Euler-Lagrange equation, and out comes an equation of motion for the field.",
                 Create(arrs[0]), FadeIn(boxes[1]), Create(arrs[1]), FadeIn(boxes[2]))
        self.say("Its solutions are waves, with a relation between energy and momentum. And, once quantized, those "
                 "waves are particles.", Create(arrs[2]), FadeIn(boxes[3]), Create(arrs[3]), FadeIn(boxes[4]))
        why = label(r"choose the simplest $\mathcal L$ with the right symmetry", size=36, color=GOLD).move_to([0, -2.0, 0])
        self.say("So the whole art is in choosing the Lagrangian: the simplest one that contains the physics, with the "
                 "right symmetries. In this episode we build a small gallery of them, and watch what each one does.",
                 Write(why))
        self.clear(hold=0.4)
        self.chapter("7 · How to write down a theory")
        self.wait(0.5)
