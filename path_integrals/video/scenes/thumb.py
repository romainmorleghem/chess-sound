"""Miniature YouTube 1280×720 : cd path_integrals/video/scenes && manim -s -r 1280,720 thumb.py Thumbnail"""
from itertools import product
from pc import np, VGroup, FG, MUTED, GOLD, TEAL, BLUE, RED, BG, UP, DOWN, LEFT, RIGHT
from boards import Board, slits, intensity, eye
from manim import Scene, Text, BOLD, interpolate_color, Dot


class Thumbnail(Scene):
    def construct(self):
        B = Board(z1=13.0, xr=4.2, center=3.75 * LEFT + 0.1 * DOWN, width=5.9, height=7.2)
        ZS = [3.0, 6.0, 9.0]
        WL = [slits(3, 0.45, 1.6), slits(6, 0.3, 0.95), slits(16, 0.22, 0.45)]   # de plus en plus de trous
        walls = VGroup(*[B.wall(z, h, color=MUTED, width=8 - 2 * k) for k, (z, h) in enumerate(zip(ZS, WL))])
        walls[2].set_opacity(0.45)                                                  # la dernière plaque se dissout
        rng = np.random.default_rng(2)
        routes = VGroup()
        seqs = list(product(range(3), range(6), range(16)))
        for k in rng.choice(len(seqs), 170, replace=False):
            a, b, c = seqs[k]
            xs = [0, np.mean(WL[0][a]), np.mean(WL[1][b]), np.mean(WL[2][c]), rng.uniform(-0.4, 0.4)]
            col = interpolate_color(TEAL, GOLD, (xs[2] + 2.5) / 5)
            routes.add(B.route([0] + ZS + [13.0], xs, col, 1.6, 0.55))
        X = np.linspace(-4.2, 4.2, 500)
        I, _ = intensity([slits(3, 0.45, 1.6)], [3.0], X, 13.0)
        pat = B.pattern(X, I, scale=0.75, color=GOLD, width=5)
        src = Dot(B.p(0, 0), radius=0.16, color=GOLD).set_z_index(5)
        spy = eye(B.p(6.0, np.mean(WL[1][2])) + 0.5 * RIGHT, RED, s=0.42)
        t1 = Text("INFINITELY", font="DejaVu Sans", weight=BOLD, font_size=80, color=FG)
        t2 = Text("MANY SLITS", font="DejaVu Sans", weight=BOLD, font_size=80, color=GOLD)
        t3 = Text("= NO WALL?", font="DejaVu Sans", weight=BOLD, font_size=80, color=TEAL)
        t4 = Text("Feynman's path integral, hole by hole", font="DejaVu Sans", font_size=26, color=MUTED)
        txt = VGroup(t1, t2, t3, t4).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        txt.scale_to_fit_width(5.6).move_to(4.05 * RIGHT + 0.1 * UP)
        for m in (t1, t2, t3):
            m.set_stroke(BG, 8, background=True)
        self.add(routes, walls, pat, src, spy, txt)
