"""s04 · Lancer une balle : S = ∫(½v² − g x)dt ; actions de quelques chemins ; flèches et spirale de Cornu, tube
(largeur indépendante de g), curseur ħ ; vraie balle : tube de 5·10⁻¹⁷ m ; paquet d'ondes : centre = parabole (exact)."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, BG, UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, plain_axes, to_scene, curve, box)
from pisim import parabola
import pidata
from manim import (FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw, linear, smooth, DecimalNumber, Polygon,
                   LaggedStart, ImageMobject, SurroundingRectangle)
from manim.constants import RESAMPLING_ALGORITHMS

G, T, NT = 9.8, 2.0, 64
TS = np.linspace(0, T, NT + 1)
XC = parabola(0.0, 0.0, T, TS, G)
MODE = np.sin(np.pi * TS / T)


def action(X):
    e = T / NT
    return np.sum(np.diff(X, axis=-1) ** 2, -1) / (2 * e) - e * np.sum(G * (X[..., 1:] + X[..., :-1]) / 2, -1)


S_CL = action(XC)
K2 = action(XC + MODE) - S_CL                                 # ΔS = K2 a² (indépendant de g)


class Ball(Narrated):
    def speak_during(self, text, *anims, extra=0.0, rate_func=smooth):
        d = self.voice(text)
        self.play(*anims, run_time=d + GAP + extra, rate_func=rate_func)

    def construct(self):
        self.chapter("4 · Throwing a ball")
        ax, lab = plain_axes((0, T), (-2, 10.5), 5.6, 5.4, "t", r"\text{height}")
        ax.move_to(3.4 * LEFT + 0.35 * DOWN)
        ax.x_axis.move_to(ax.c2p(T / 2, 0)); lab[0].next_to(ax.c2p(T, 0), RIGHT, buff=0.1)
        lab[1].next_to(ax.c2p(0, 10.5), UP, buff=0.1)
        A = Dot(ax.c2p(0, 0), radius=0.09, color=FG).set_z_index(6); Bd = Dot(ax.c2p(T, 0), radius=0.09, color=FG).set_z_index(6)
        sf = MathTex(r"S = \int \Big(\tfrac12 m v^2 - m g\, x\Big)\, dt", font_size=40).move_to(3.6 * RIGHT + 2.7 * UP)
        self.say("With a force, the action gets a second term: kinetic energy minus potential energy, added up along "
                 "the path. For a ball, the potential energy is m g times the height.", Write(sf))
        self.say("Throw a ball straight up, and catch it at the same height, two seconds later.",
                 Create(ax), FadeIn(lab), FadeIn(A, Bd))

        # ---------------- quelques chemins et leurs actions
        rng = np.random.default_rng(4)
        wig = XC * 0.6 + sum(rng.normal() * 1.2 / k * np.sin(np.pi * k * TS / T) for k in range(2, 7))
        cands = [("Newton's parabola", XC, GOLD), ("staying on the ground", 0 * TS, BLUE),
                 ("twice as high", 2 * XC, RED), ("a wild path", wig, TEAL)]
        rows = VGroup(); curves = VGroup()
        for name, X_, c in cands:
            curves.add(curve(ax, TS, np.clip(X_, -2, 10.5), c, width=4 if c == GOLD else 3))
            rows.add(VGroup(Line(ORIGIN, 0.4 * RIGHT, color=c, stroke_width=5), Tex(name, font_size=26),
                            MathTex(rf"S = {action(X_):+.1f}", font_size=30, color=c)).arrange(RIGHT, buff=0.2))
        for r in rows:
            r[2].align_to(rows[0][2], LEFT) if False else None
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to(3.7 * RIGHT + 0.5 * UP)
        units = Tex(r"(m = 1 kg, actions in joule-seconds)", font_size=22, color=MUTED).next_to(rows, DOWN, buff=0.25)
        self.say("Here are four ways of getting from A to B, with their action: Newton's parabola, staying on the "
                 "ground, going twice as high, and a wild zigzag.",
                 LaggedStart(*[Create(c) for c in curves], lag_ratio=0.3), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3),
                 FadeIn(units), run_time=3.5)
        self.say("The parabola has the smallest action. But the ball does not compute actions. What singles out the "
                 "parabola is something else: near it, the action barely changes.", Indicate_(rows[0]))
        self.play(FadeOut(VGroup(*curves[1:])), FadeOut(rows), FadeOut(units), run_time=0.8)

        # ---------------- spirale de Cornu, tube, curseur ħ
        hb = ValueTracker(0.3)
        aa = ValueTracker(-2.6)
        NA = 2400
        AG = np.linspace(-2.6, 2.6, NA)
        SC = 1.7
        P0 = np.array([3.7, 0.3, 0])

        def spiral():
            h = hb.get_value()
            z = np.concatenate([[0], np.cumsum(np.exp(1j * K2 * AG ** 2 / h) * (AG[1] - AG[0]))])
            z = z - z[NA // 2]
            pts = P0 + SC * np.stack([z.real, z.imag, 0 * z.real], -1)
            n = int(np.clip(np.searchsorted(AG, aa.get_value()), 1, NA))
            g = VGroup(); m = VMobject(stroke_color=FG, stroke_width=2.5); m.set_points_as_corners(pts[:n + 1]); g.add(m)
            ap = np.sqrt(np.pi * h / K2); i0, i1 = np.searchsorted(AG, -ap), min(np.searchsorted(AG, ap), n)
            if i1 > i0:
                gm = VMobject(stroke_color=GOLD, stroke_width=6); gm.set_points_as_corners(pts[i0:i1 + 1]); g.add(gm)
            g.add(Dot(pts[n], radius=0.06, color=TEAL))
            return g

        def band():
            ap = np.sqrt(np.pi * hb.get_value() / K2)
            up = to_scene(ax, TS, XC + ap * MODE); dn = to_scene(ax, TS, XC - ap * MODE)
            return Polygon(*up, *dn[::-1], stroke_width=0, fill_color=GOLD, fill_opacity=0.28).set_z_index(1)

        cur = always_redraw(lambda: curve(ax, TS, XC + aa.get_value() * MODE, TEAL, width=3).set_z_index(3))
        spi = always_redraw(spiral)
        fr = box(6.2, 4.6, P0, color=MUTED, width=1)
        ft = Tex(r"arrows $e^{iS/\hbar}$, head to tail", font_size=26, color=MUTED).next_to(fr, UP, buff=0.1)
        self.play(FadeOut(sf), run_time=0.5)
        self.say("Give each path its arrow, e to the i S over h-bar, and bend the parabola up and down. Pretend the "
                 "ball is quantum, with a huge h-bar.", FadeIn(fr), FadeIn(ft), FadeIn(cur), FadeIn(spi))
        self.speak_during("Far from the parabola, the arrows spin and curl into tight spirals. Near it, they line up.",
                          aa.animate.set_value(2.6), rate_func=linear)
        tube = always_redraw(band)
        self.play(FadeOut(cur), run_time=0.4)
        self.say("Again, a tube of paths does the work, around the parabola. Notice something: the width of the tube "
                 "does not depend on gravity at all. Gravity moves the tube; it does not change it.", FadeIn(tube))
        sl = Line(LEFT * 1.3, RIGHT * 1.3, color=MUTED, stroke_width=3).move_to(3.7 * RIGHT + 2.35 * DOWN)
        knob = always_redraw(lambda: Dot(sl.point_from_proportion(float(np.log(hb.get_value() / 0.01) / np.log(30))),
                                         radius=0.1, color=GOLD))
        hl = VGroup(MathTex(r"\hbar =", font_size=30), DecimalNumber(0.3, num_decimal_places=3, font_size=30, color=GOLD)
                    ).arrange(RIGHT, buff=0.1).next_to(sl, LEFT, buff=0.25)
        hl[1].add_updater(lambda m: m.set_value(hb.get_value()))
        self.add(sl, knob, hl)
        self.speak_during("Turn h-bar down, and the tube closes onto Newton's parabola.", hb.animate.set_value(0.012), extra=1.0)
        hl[1].clear_updaters(); spi.clear_updaters(); tube.clear_updaters(); knob.clear_updaters()
        real = VGroup(Tex(r"a real ball: $m = 0.1$ kg, $\hbar = 1.05\times 10^{-34}$ J\,s", font_size=28),
                      Tex(r"tube width $\approx 5 \times 10^{-17}$ m", font_size=34, color=GOLD),
                      Tex(r"(a proton is $10^{-15}$ m)", font_size=26, color=MUTED)).arrange(DOWN, buff=0.25)
        real.move_to(P0)
        self.play(FadeOut(spi), FadeOut(fr), FadeOut(ft), FadeOut(sl), FadeOut(knob), FadeOut(hl), run_time=0.7)
        self.say("For a real ball, of a hundred grams, h-bar is ten to the minus thirty-four. The tube is then fifty "
                 "billionths of a billionth of a metre wide: a hundred times thinner than a proton. That is why "
                 "baseball players can trust Newton.", FadeIn(real), run_time=2.5)
        self.play(FadeOut(real), FadeOut(tube), run_time=0.7)

        # ---------------- paquet d'ondes : le nuage quantique suit la parabole
        D = pidata.packet_map("ball", 0.3, T, xlo=-3, xhi=8)
        r = D["rho"].T[::-1]                                   # lignes = hauteur décroissante, colonnes = t
        a = np.clip(r / np.percentile(r, 99.5), 0, 1) ** 0.7
        bg, gd = np.array([14, 17, 22]), np.array([242, 181, 68])
        rgb = (bg + a[..., None] * (gd - bg)).astype(np.uint8)
        img = ImageMobject(rgb); img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
        p0_, p1_ = ax.c2p(0, -2), ax.c2p(T, 8.0)
        frac_lo = (-2 - (-3)) / 11.0; frac_hi = 1.0
        crop = rgb[int((1 - frac_hi) * rgb.shape[0]):int((1 - frac_lo) * rgb.shape[0])]
        img = ImageMobject(crop); img.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
        img.stretch_to_fit_width(p1_[0] - p0_[0]).stretch_to_fit_height(p1_[1] - p0_[1]).move_to((p0_ + p1_) / 2).set_z_index(-1)
        res = VGroup(Tex(r"Schrödinger's equation, quantum ball ($\hbar = 0.3$):", font_size=28),
                     Tex(r"the cloud spreads,", font_size=28),
                     Tex(r"its centre follows the parabola", font_size=28),
                     Tex(r"to 13 digits", font_size=30, color=GREEN)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        res.move_to(3.7 * RIGHT + 1.2 * UP)
        mc = curve(ax, D["ts"], D["mean"], FG, width=2).set_z_index(4)
        self.say("Now solve Schrödinger's equation for a quantum ball thrown upward. The cloud of probability spreads "
                 "out as it flies, but its centre follows the parabola exactly.", FadeIn(img), FadeIn(res), Create(mc), run_time=2.5)
        ex = VGroup(Tex(r"sum over all paths, done exactly:", font_size=28),
                    MathTex(r"K = \sqrt{\frac{m}{2\pi i\hbar t}}\; e^{\,iS_{\text{parabola}}/\hbar}", font_size=38, color=GOLD)
                    ).arrange(DOWN, buff=0.25).move_to(3.7 * RIGHT + 1.7 * DOWN)
        self.say("And for gravity, the sum over all paths can be carried out exactly. The answer is a single arrow, the "
                 "parabola's, times the same prefactor as for a free particle. All the other paths only build up this "
                 "prefactor.", Write(ex))
        self.clear(ax, lab, A, Bd, curves[0], img, mc, res, ex)


def Indicate_(m):
    from manim import Indicate
    return Indicate(m, color=GOLD, scale_factor=1.08)
