"""YouTube thumbnail 1280×720 : manim -s -r 1280,720 thumb.py Thumbnail"""
from qc import np, VGroup, FG, MUTED, GOLD, RED, BLUE, TEAL, BG, UP, DOWN, LEFT, RIGHT, PI, phase_axes, image_on
from qsim import colorize
import qdata
from manim import Scene, Text, MathTex, BOLD, RoundedRectangle, Group


class Thumbnail(Scene):
    def construct(self):
        d = qdata.kerr()
        W = d["W"][int(np.searchsorted(d["f"], 1 / 8))]
        ax, lab = phase_axes(xr=(-6, 6), yr=(-6, 6), w=6.6, h=6.6, xl="x", yl="p")
        ax.move_to(3.4 * LEFT)
        ax.set_stroke(opacity=0.35)
        img = image_on(ax, colorize(W, 0.2), (-6, 6), (-6, 6))
        eq = MathTex(r"W(x,p) < 0", font_size=60, color=FG).move_to(3.4 * LEFT + 3.0 * DOWN)
        eq.set_stroke(BG, 8, background=True)
        t1 = Text("QUANTUM", font="DejaVu Sans", weight=BOLD, font_size=88, color=GOLD)
        t2 = Text("PHASE SPACE", font="DejaVu Sans", weight=BOLD, font_size=88, color=FG)
        t3 = Text("NEGATIVE PROBABILITY?", font="DejaVu Sans", weight=BOLD, font_size=48, color=BLUE)
        t4 = Text("Wigner functions · our own simulations", font="DejaVu Sans", font_size=26, color=MUTED)
        txt = VGroup(t1, t2, t3, t4).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        txt.scale_to_fit_width(6.2).move_to(3.45 * RIGHT)
        for m in (t1, t2, t3):
            m.set_stroke(BG, 6, background=True)
        self.add(img, ax, eq, txt)
