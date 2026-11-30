"""s16 · Where to go next: integrable systems and invariant tori (Arnold–Liouville), KAM and chaos (standard map, computed),
Bohr–Sommerfeld (the action is an area), reading list."""
from hc import (UL, UR, DL, DR, Narrated, np, VGroup, Dot, VMobject, Line, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE, PURPLE, UP, DOWN,
                LEFT, RIGHT, PI)
from manim import FadeIn, FadeOut, Create, Write, Tex, MathTex, LaggedStart, Axes, interpolate_color, Rectangle


def torus_curves():
    R, r = 1.6, 0.65
    def proj(u, v):
        x = (R + r * np.cos(v)) * np.cos(u); y = (R + r * np.cos(v)) * np.sin(u); z = r * np.sin(v)
        return np.array([x, 0.45 * y + 0.8 * z, 0])
    g = VGroup()
    for v in np.linspace(0, 2 * PI, 9)[:-1]:
        m = VMobject(stroke_color=MUTED, stroke_width=1.5, stroke_opacity=0.6)
        m.set_points_smoothly([proj(u, v) for u in np.linspace(0, 2 * PI, 80)]); g.add(m)
    for u in np.linspace(0, 2 * PI, 17)[:-1]:
        m = VMobject(stroke_color=MUTED, stroke_width=1.5, stroke_opacity=0.6)
        m.set_points_smoothly([proj(u, v) for v in np.linspace(0, 2 * PI, 40)]); g.add(m)
    w = VMobject(stroke_color=GOLD, stroke_width=3)
    t = np.linspace(0, 2 * PI * 7, 1400)
    w.set_points_smoothly([proj(tt, np.sqrt(2) * tt) for tt in t])
    return g, w


class Further(Narrated):
    def construct(self):
        self.chapter("16 · Where to go next")
        txt = VGroup(Tex(r"\textbf{integrable systems:} $n$ conserved quantities with $\{f_i, f_j\} = 0$", font_size=28),
                     Tex(r"Arnold--Liouville: compact level sets are \textbf{tori} $T^n$,\\ and in action--angle coordinates $(I, \varphi)$:", font_size=28),
                     MathTex(r"H = H(I),\qquad \dot I = 0,\qquad \dot\varphi = \frac{\partial H}{\partial I} = \text{const}", font_size=34, color=GOLD)
                     ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(RIGHT, buff=0.4).shift(1.2 * UP)
        grid, wind = torus_curves()
        tor = VGroup(grid, wind).scale(0.78).move_to(4.4 * LEFT + 0.6 * DOWN)
        self.say("Everything we built opens onto living mathematics. A few doors.", Create(grid))
        self.say("First, integrable systems. Suppose a system with n degrees of freedom has n conserved quantities whose "
                 "brackets all vanish.", Write(txt[0]))
        self.say("Then the theorem of Arnold and Liouville says that the motion lives on tori, and that there are "
                 "action-angle coordinates in which it is as trivial as the spring of chapter two: actions constant, angles "
                 "turning at constant speeds.", Write(txt[1:]), Create(wind), run_time=3)
        self.clear(tor, txt)
        # application standard (Chirikov) : symplectique, calculée
        K = 0.97
        rng = np.random.default_rng(2)
        pts = []
        for k in range(70):
            th, p = rng.uniform(0, 2 * PI), rng.uniform(0, 2 * PI)
            for n in range(110):
                p = (p + K * np.sin(th)) % (2 * PI); th = (th + p) % (2 * PI)
                pts.append((th, p, k))
        ax = Axes(x_range=[0, 2 * PI, 1], y_range=[0, 2 * PI, 1], x_length=5.0, y_length=5.0, tips=False,
                  axis_config=dict(color=MUTED, include_ticks=False)).shift(4.2 * LEFT + 0.3 * DOWN)
        cloud = VGroup(*[Dot(ax.c2p(a, b), radius=0.012, color=interpolate_color(TEAL, GOLD, (k % 10) / 9)) for a, b, k in pts])
        kt = VGroup(Tex(r"\textbf{KAM theorem:} perturb an integrable system slightly;\\ most tori survive, deformed", font_size=28),
                    Tex(r"between them: \textbf{chaos}", font_size=30, color=RED),
                    MathTex(r"p' = p + K\sin\theta,\qquad \theta' = \theta + p'\qquad (K = 0.97)", font_size=30, color=MUTED),
                    Tex(r"a symplectic map: \ $dp'\wedge d\theta' = dp\wedge d\theta$", font_size=28, color=MUTED)
                    ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).to_edge(RIGHT, buff=0.4).shift(0.4 * UP)
        self.say("But integrable systems are rare. What happens if you perturb one a little? The Kolmogorov, Arnold, Moser "
                 "theorem says that most tori survive, slightly deformed.", Create(ax), Write(kt[0]))
        self.say("Between them, chaos appears. Here is a computed example, the standard map, a symplectic map of the "
                 "cylinder: smooth curves, chains of islands, and a chaotic sea, all in the same picture.",
                 LaggedStart(*[FadeIn(d) for d in cloud], lag_ratio=0.0004), Write(kt[1:]), run_time=4)
        self.wait(1.5)
        self.clear(ax, cloud, kt)
        bs = VGroup(Tex(r"\textbf{Bohr--Sommerfeld:} the action variable is quantized", font_size=32),
                    MathTex(r"\oint p\,dq = \Big(n + \tfrac12\Big)h\quad\Rightarrow\quad\text{spring: } E = \omega P = \Big(n + \tfrac12\Big)\hbar\omega", font_size=36, color=PURPLE),
                    Tex(r"the area of chapter nine, counted in units of Planck's constant", font_size=30, color=MUTED)
                    ).arrange(DOWN, buff=0.4).to_edge(UP, buff=1.0)
        self.say("Third door: quantum mechanics. In the old quantum theory, the area enclosed by an orbit, the integral of p "
                 "d q, comes in whole units of Planck's constant. For the spring, that gives exactly the energy levels of "
                 "the quantum oscillator.", Write(bs))
        books = VGroup(Tex(r"\textbf{To go further}", font_size=34, color=GOLD),
                       Tex(r"V. I. Arnold, \emph{Mathematical Methods of Classical Mechanics}", font_size=30),
                       Tex(r"A. Cannas da Silva, \emph{Lectures on Symplectic Geometry}", font_size=30),
                       Tex(r"J. V. José \& E. J. Saletan, \emph{Classical Dynamics: A Contemporary Approach}", font_size=30),
                       Tex(r"D. McDuff \& D. Salamon, \emph{Introduction to Symplectic Topology}", font_size=30)
                       ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(bs, DOWN, buff=0.6)
        self.say("If you want to go further, here are four books. Arnold's is the classic, and it is beautiful. Cannas da "
                 "Silva is a clear first course in symplectic geometry. José and Saletan for the physics, and McDuff and "
                 "Salamon for the topology.", Write(books))
        self.clear(bs, books, hold=2.0)
