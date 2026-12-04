"""s00 · Lagrange décrit le mouvement par position et vitesse ; Hamilton par position et impulsion : l'espace des phases.
La masse au bout d'un ressort (x = cos t) trace une ellipse (exacte) dans le plan (q, p)."""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from d05 import hanging
from manim import linear, Line as _L


class Hook(Narrated):
    def construct(self):
        cx, yc, y0, A = -5.2, 3.1, 0.2, 1.3
        ceil = _L([cx - 0.5, yc, 0], [cx + 0.5, yc, 0], color=FG, stroke_width=3)
        ax, al = plain_axes((-1.5, 1.5), (-1.5, 1.5), 4.6, 4.6, xl="q", yl="p", fs=34)
        VGroup(ax, al).move_to([1.6, -0.1, 0])
        T = ValueTracker(0.0)
        hm = always_redraw(lambda: hanging(cx, yc, y0 + A * np.cos(T.get_value())))
        self.add(hm)
        self.say("In the Lagrangian picture, motion is described by position and velocity. There is a second, equally "
                 "powerful picture, due to William Rowan Hamilton.", FadeIn(ceil), FadeIn(hm))
        tr = always_redraw(lambda: curve(ax, np.cos(np.linspace(0, T.get_value(), 200)),
                                         -np.sin(np.linspace(0, T.get_value(), 200)), GOLD, 3.5)
                           if T.get_value() > 0.02 else VGroup())
        pt = always_redraw(lambda: Dot(ax.c2p(np.cos(T.get_value()), -np.sin(T.get_value())), radius=0.1, color=GOLD))
        self.add(tr, pt)
        self.during("Hamilton uses position and momentum, as two independent coordinates of a plane: phase space. As "
                    "the mass bobs, its state is a single point in this plane, and one full oscillation draws a closed "
                    "loop.", Create(ax), FadeIn(al), T.animate.set_value(2 * np.pi), rate_func=linear)
        self.during("Every possible motion of the spring is one of these loops, nested inside each other. The whole "
                    "dynamics becomes a flow in phase space.", T.animate.set_value(4 * np.pi), rate_func=linear)
        self.clear(hold=0.3)
        self.remove(hm, tr, pt)
        self.chapter("5 · Hamiltonians and fields")
        self.wait(0.5)
