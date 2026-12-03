"""s05 · Des espions partout : deux faisceaux qui interfèrent ; espions sur des plaques ouvertes (résolution δ) ;
les franges disparaissent (visibilité lue dans les données) ; une seule expérience : les rapports dessinent une trajectoire ;
prix : le nuage s'élargit (3.60 → 5.98, = formule exacte du coup de pied). Matrice densité et expériences uniques (pisim.watched_*), validées."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, plain_axes, curve)
from boards import density_image, place, eye
import pidata
from manim import (FadeIn, FadeOut, Create, Write, ReplacementTransform, FadeTransform, LaggedStart, DashedLine,
                   ValueTracker, always_redraw, linear)

T = 12.0


class Watched(Narrated):
    def construct(self):
        self.chapter("5 · Spies everywhere")
        ax, lab = plain_axes((0, T), (-9, 9), 8.4, 5.2, r"t", "x")
        ax.move_to(2.3 * LEFT + 0.35 * DOWN)
        ax.x_axis.move_to(ax.c2p(T / 2, -9)); lab[0].next_to(ax.c2p(T, -9), RIGHT, buff=0.1)
        lab[1].next_to(ax.c2p(0, 9), UP, buff=0.1)
        p0, p1 = ax.c2p(0, -9), ax.c2p(T, 9)

        def img(d, color=(63, 200, 180)):
            return place(density_image(d["dens"], color), p0, p1)

        d0 = pidata.watched(0, 0.5)
        im = img(d0)
        side = lambda *ts: VGroup(*ts).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(4.9 * RIGHT + 0.9 * UP)
        t0 = side(Tex(r"two beams, no spies", font_size=30), Tex(rf"fringes: visibility {float(d0['vis']):.2f}", font_size=28, color=GOLD))
        self.say("Open all the plates, and start from two beams, like two slits. Left alone, they spread, overlap, and "
                 "paint interference fringes.", Create(ax), FadeIn(lab), FadeIn(im), FadeIn(t0), run_time=2.5)

        def spy_lines(n):
            zs = np.linspace(0, T, n + 2)[1:-1]
            return VGroup(*[DashedLine(ax.c2p(z, -9), ax.c2p(z, 9), color=GOLD, stroke_width=1.5, dash_length=0.08,
                                       stroke_opacity=0.7) for z in zs])

        d3 = pidata.watched(3, 1.0); im3 = img(d3); s3 = spy_lines(3)
        t3 = side(Tex(r"3 rows of spies, short-sighted", font_size=30), Tex(rf"visibility {float(d3['vis']):.2f}", font_size=28, color=GOLD))
        self.say("Post three rows of spies, a bit short-sighted: each one only reports roughly where the particle is, "
                 "to within one unit. The fringes are already washed out.", FadeIn(s3), FadeTransform(im, im3),
                 FadeTransform(t0, t3), run_time=2.5)
        d48 = pidata.watched(48, 0.5); im48 = img(d48); s48 = spy_lines(48)
        t48 = side(Tex(r"48 rows of sharp spies", font_size=30), Tex(rf"visibility {float(d48['vis']):.2f}", font_size=28, color=GOLD))
        self.say("Now spies everywhere, all along the way, and sharp-eyed. The fringes are gone. On average, we just see "
                 "two blurry streams, like two jets of sand.", ReplacementTransform(s3, s48), FadeTransform(im3, im48),
                 FadeTransform(t3, t48), run_time=2.5)

        # ---------------- une seule expérience
        runs = [pidata.watched(48, 0.5, s) for s in (1, 2, 3)]
        r1 = runs[0]; imr = img(r1, (242, 181, 68))
        rep = VGroup(*[Dot(ax.c2p(z, x), radius=0.05, color=FG).set_z_index(5) for z, x in r1["reports"]])
        path = VMobject(stroke_color=FG, stroke_width=2.5).set_z_index(5)
        path.set_points_as_corners([ax.c2p(0, np.sign(r1["reports"][0][1]) * 1.2)] + [ax.c2p(z, x) for z, x in r1["reports"]])
        t1 = side(Tex(r"one single experiment", font_size=30), Tex(r"white dots: the spies' reports", font_size=26, color=MUTED))
        self.play(FadeOut(s48), run_time=0.5)
        self.say("But that is an average. Follow one single particle instead. In one experiment, every spy writes down a "
                 "position. Join the dots.", FadeTransform(im48, imr), FadeTransform(t48, t1),
                 LaggedStart(*[FadeIn(r) for r in rep], lag_ratio=0.05), run_time=3.0)
        self.say("A path! A single, slightly jittery trajectory. Each time a spy looks, the wave is squeezed around the "
                 "reported position. Between looks, it has no time to spread. The particle now behaves like a little "
                 "classical ball.", Create(path), run_time=2.5)
        others = VGroup()
        for r, c in zip(runs[1:], (TEAL, RED)):
            pth = VMobject(stroke_color=c, stroke_width=2.5).set_z_index(5)
            pth.set_points_as_corners([ax.c2p(0, np.sign(r["reports"][0][1]) * 1.2)] + [ax.c2p(z, x) for z, x in r["reports"]])
            others.add(pth)
        self.say("Run it again: another path, in one stream or the other. Each run, one path. Average many runs, and "
                 "you get the two blurry streams, with no fringes.", FadeOut(rep), Create(others), run_time=2.5)

        w0, w48 = float(np.sqrt(d0["x2"])), float(np.sqrt(d48["x2"]))
        zj = np.linspace(0, T, 50)[1:-1]
        wf = float(np.sqrt(d0["x2"] + np.sum(0.1 ** 2 * (T - zj) ** 2 / (4 * 0.5 ** 2))))
        price = side(Tex(r"the price: every look kicks", font_size=30),
                     Tex(rf"final width: {w0:.1f} without spies,", font_size=26, color=GOLD),
                     Tex(rf"{w48:.1f} with spies everywhere", font_size=26, color=GOLD),
                     MathTex(r"\langle x^2\rangle = \langle x^2\rangle_{\rm free} + \sum_j \frac{\hbar^2 (T-t_j)^2}{4\delta^2}",
                             font_size=26),
                     Tex(rf"exact kick formula: {wf:.1f}", font_size=24, color=MUTED))
        self.say("There is a price. Every look gives the particle a little kick: the more precisely you know where it "
                 "is, the less you know where it is going. Each kick adds the same spread of speeds, and the kicks add "
                 "up: with spies everywhere, the cloud ends up two thirds wider than without, exactly as this formula "
                 "predicts.", FadeTransform(t1, price), run_time=2.5)
        moral = VGroup(Tex(r"The world is full of spies:", font_size=30),
                       Tex(r"air molecules, light, heat\ldots", font_size=26, color=MUTED),
                       Tex(r"that is why a baseball", font_size=30, color=GOLD),
                       Tex(r"has a path.", font_size=30, color=GOLD)).arrange(DOWN, buff=0.2)
        moral.move_to(4.9 * RIGHT + 2.55 * DOWN)
        self.say("And here is the twist. Our world is full of spies: air molecules, light, heat, all keeping traces "
                 "of where things are. A baseball is watched everywhere, all the time. That is why it has a path, and "
                 "why we never see it interfere. Physicists call this decoherence.", FadeIn(moral), run_time=2.5)
        self.clear(ax, lab, imr, path, others, price, moral)
