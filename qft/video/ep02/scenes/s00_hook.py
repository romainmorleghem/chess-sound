"""s00 · Première quantification (les particules se comportent comme des ondes) et deuxième quantification (les ondes
se comportent comme des particules) ; le fil rouge : une masse au bout d'un ressort."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, Rectangle, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, F_EQ, F_TXT, F_NOTE)
from d02 import hanging, ceiling
from manim import linear, smooth, LaggedStart, RoundedRectangle, Transform


def wavy(cx, cy, t, w=4.2, color=PURPLE):
    xs = np.linspace(-w / 2, w / 2, 300)
    env = np.exp(-xs ** 2 / 0.9)
    m = VMobject(stroke_color=color, stroke_width=3.5)
    m.set_points_as_corners(np.c_[cx + xs, cy + 0.8 * env * np.cos(7 * xs - 3 * t), 0 * xs])
    return m


class Hook(Narrated):
    def construct(self):
        L, R = -3.5, 3.5
        boxes = VGroup(*[RoundedRectangle(width=6.4, height=4.6, corner_radius=0.2, color=MUTED, stroke_width=1.5)
                         .move_to([c, 0.2, 0]) for c in (L, R)])
        t1 = VGroup(Tex("first quantization", font_size=34, color=PURPLE),
                    Tex("particles behave like waves", font_size=F_TXT)).arrange(DOWN, buff=0.15).next_to(boxes[0], UP, buff=0.25)
        t2 = VGroup(Tex("second quantization", font_size=34, color=GOLD),
                    Tex("waves behave like particles", font_size=F_TXT)).arrange(DOWN, buff=0.15).next_to(boxes[1], UP, buff=0.25)
        # gauche : une particule devient une onde
        dot = Dot([L, 0.3, 0], radius=0.14, color=PURPLE)
        T = ValueTracker(0.0)
        wv = always_redraw(lambda: wavy(L, 0.3, T.get_value()))
        e1 = eq(r"p \;\to\; -\ii\hbar\,\frac{\partial}{\partial x}", size=36).move_to([L, -1.4, 0])
        self.say("A hundred years ago, quantum mechanics taught us that things we thought were particles, like "
                 "electrons, are in fact waves. That is called first quantization.", FadeIn(boxes[0]), FadeIn(t1),
                 FadeIn(dot))
        self.add(wv)
        self.during("The particle's momentum becomes a derivative, and the particle is described by a wave function.",
                    FadeOut(dot), FadeIn(e1), T.animate.set_value(4.0), rate_func=linear)
        # droite : une onde arrive en paquets
        xs = np.linspace(-2.6, 2.6, 300)
        wave = VMobject(stroke_color=GOLD, stroke_width=3.5)
        wave.set_points_as_corners(np.c_[R + xs, 0.9 + 0.5 * np.sin(4 * xs), 0 * xs])
        lumps = VGroup(*[Rectangle(width=0.55, height=0.32, stroke_width=0, fill_color=GOLD, fill_opacity=0.85)
                         .move_to([R - 1.8 + 0.72 * i, -1.0, 0]) for i in range(6)])
        e2 = eq(r"E = n\,\hbar\omega", size=36).move_to([R, -1.75, 0])
        self.say("It also taught us the reverse. Things we thought were waves, like light, or the vibrations of a "
                 "crystal, come in lumps that behave like particles: photons, and phonons. That is second "
                 "quantization.", FadeIn(boxes[1]), FadeIn(t2), Create(wave),
                 LaggedStart(*[FadeIn(l, shift=0.2 * DOWN) for l in lumps], lag_ratio=0.15), FadeIn(e2), run_time=3.0)
        self.add(T)
        self.say("Quantum field theory is where the two ideas meet: behind both waves and particles there is a single "
                 "object, a quantum field. In this episode we focus on the less familiar half, waves turning into "
                 "particles.", T.animate.set_value(9.0), run_time=4.0)
        self.clear(hold=0.4)
        self.remove(wv)

        # ---------- le fil rouge : la masse au bout d'un ressort
        S = ValueTracker(0.0)
        cl = ceiling(0, 3.0, half=0.6)
        hm = always_redraw(lambda: hanging(0, 3.0, -0.6 + 1.0 * np.sin(2 * S.get_value())))
        self.add(cl, hm)
        self.during("And we start with the most famous wave phenomenon of all: a mass bobbing on a spring. It looks "
                    "humble, but almost everything in quantum field theory is built out of it.", FadeIn(cl),
                    S.animate.set_value(8.0), rate_func=linear)
        self.clear(cl, hm, hold=0.2)
        self.remove(hm)
        self.chapter("2 · The harmonic oscillator")
        self.wait(0.5)
