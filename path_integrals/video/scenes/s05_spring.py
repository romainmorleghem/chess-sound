"""s05 · Le ressort, exactement : formule de Mehler ; tous les chemins classiques issus d'un point se refocalisent à
t = π/ω ; un nuage asymétrique y réapparaît inversé, exactement, avec un quart de tour (−90°) : phase de Maslov."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, plain_axes, to_scene, curve, box)
import pidata
from manim import (FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw, linear, smooth, LaggedStart,
                   ImageMobject, DashedLine, Star, interpolate_color)
from manim.constants import RESAMPLING_ALGORITHMS

PI = np.pi


class Spring(Narrated):
    def construct(self):
        self.chapter("5 · The spring, exactly")
        mf = MathTex(r"K = \sqrt{\frac{m\omega}{2\pi i\hbar\,\sin\omega t}}\;\; e^{\,iS_{\text{classical}}/\hbar}",
                     font_size=40).move_to(2.7 * UP)
        self.say("Now a particle on a spring. Here too, the sum over all paths can be done exactly. The result, found by "
                 "Mehler more than a century ago, has the same shape: one classical arrow, times a prefactor.", Write(mf))
        ax, lab = plain_axes((0, 2 * PI), (-3.0, 3.0), 7.6, 4.2, r"\omega t", "x")
        ax.move_to(2.0 * LEFT + 0.75 * DOWN)
        ax.x_axis.move_to(ax.c2p(PI, -3)); lab[0].next_to(ax.c2p(2 * PI, -3), RIGHT, buff=0.1)
        lab[1].next_to(ax.c2p(0, 3), UP, buff=0.1)
        ticks = VGroup(*[MathTex(t_, font_size=26, color=MUTED).next_to(ax.c2p(v, -3), DOWN, buff=0.12)
                         for t_, v in ((r"\pi", PI), (r"2\pi", 2 * PI))])
        tt = np.linspace(0, 2 * PI, 300)
        vs = np.linspace(-2.2, 2.2, 15)
        fan = VGroup(*[curve(ax, tt, 1.5 * np.cos(tt) + v * np.sin(tt), interpolate_color(BLUE, GOLD, (v + 2.2) / 4.4),
                             width=2, opacity=0.8) for v in vs])
        self.say("Launch the particle from the same point, with every possible speed. Every classical path meets again "
                 "at the very same place, half a period later, and again after a full period.",
                 Create(ax), FadeIn(lab), FadeIn(ticks), LaggedStart(*[Create(f) for f in fan], lag_ratio=0.06), run_time=3.0)
        st = VGroup(*[Star(n=5, outer_radius=0.18, inner_radius=0.07, color=FG, fill_opacity=1, stroke_width=0)
                      .move_to(ax.c2p(v, y)).set_z_index(6) for v, y in ((PI, -1.5), (2 * PI, 1.5))])
        self.say("A perfect focus. At that instant, sine of omega t vanishes, and the prefactor blows up: the particle "
                 "is entirely at the focus.", FadeIn(st))

        # ---------------- le nuage asymétrique : image inversée
        D = pidata.packet_map("spring", 0.2, 2 * PI, nt=315, xlo=-3.0, xhi=3.0)
        r = D["rho"].T[::-1]
        a = np.clip(r / np.percentile(r, 99.5), 0, 1) ** 0.6
        bg, tl = np.array([14, 17, 22]), np.array([63, 200, 180])
        rgb = (bg + a[..., None] * (tl - bg)).astype(np.uint8)
        img = ImageMobject(rgb); img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
        p0_, p1_ = ax.c2p(0, -3), ax.c2p(2 * PI, 3)
        img.stretch_to_fit_width(p1_[0] - p0_[0]).stretch_to_fit_height(p1_[1] - p0_[1]).move_to((p0_ + p1_) / 2).set_z_index(-1)
        # profils à t = 0 et t = π, à droite
        xs = D["xs"]; k0, kpi = 0, int(np.argmin(abs(D["ts"] - PI)))
        prof = []
        for j, (k, name) in enumerate(((k0, r"t = 0"), (kpi, r"\omega t = \pi"))):
            px, _ = plain_axes((-3, 3), (0, 1.1), 2.6, 1.4)
            px.move_to(np.array([5.3, 0.55 - 2.1 * j, 0]))
            rr = D["rho"][k] / D["rho"][k0].max()
            prof.append(VGroup(px, curve(px, xs, rr, TEAL, width=3),
                               MathTex(name, font_size=28).next_to(px, UP, buff=0.1)))
        self.play(FadeOut(fan), FadeOut(st), FadeOut(mf), run_time=0.8)
        self.say("Now put in a lopsided cloud: a big bump on the right, a small one closer to the middle. Watch it "
                 "evolve in time, from left to right.", FadeIn(img), FadeIn(prof[0]), run_time=2.0)
        self.say("Half a period later, the cloud is back, every detail in place, but mirrored: the big bump is now on "
                 "the left. The spring is a perfect lens.", FadeIn(prof[1]))
        mas = VGroup(Tex(r"computed at $\omega t = \pi$:", font_size=28),
                     MathTex(rf"\psi(x) = e^{{i\varphi}}\,\psi_0(-x),\quad \varphi = {np.degrees(D['phase_pi']):.1f}^\circ",
                             font_size=32, color=GOLD),
                     Tex(r"a quarter turn lost at the focus", font_size=28)).arrange(DOWN, buff=0.2)
        mas.move_to(0.6 * RIGHT + 2.75 * UP)
        self.say("And the phase? Passing through the focus, the square root of sine changes sign, and the arrow loses "
                 "exactly a quarter turn. The simulation agrees: a mirror image, with a phase of minus ninety degrees.",
                 Write(mas), run_time=2.5)
        self.say("The same quarter turn we met with focal points in general. For quadratic actions, nothing is "
                 "approximate: the classical path and its quarter turns are the whole answer.")
        self.clear(ax, lab, ticks, img, *prof, mas)
