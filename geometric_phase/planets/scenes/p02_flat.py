"""p02 · Terre plate. Un disque qui tourne : la verticale est l'axe partout → 360° par jour partout, au centre comme au
bord. Foucault mesure ~270° à Paris : exclu. Un disque immobile sous un ciel qui tourne : 0°, exclu aussi. Sur un sol
plat, rien ne change d'un endroit à l'autre. Vérifications : validate_planets.py."""
from pl import *  # noqa

TX = 3.7


class Flat(Narrated):
    def txt(self, s, y, color=FG, fs=32):
        return Tex(s, font_size=fs, color=color).move_to(np.array([TX, y, 0]))

    def construct(self):
        self.chapter("2 · A flat Earth")
        S = rg.rounded_cylinder(1.6, 0.08, 0.06)
        pl = Planet(S, d3.Cam(30, -90, 1.85, (-2.7, -0.4)), nv=96)
        body = pl.body()
        top = S.seg[4]
        spots = [(top + 1.4, -PI / 2), (top + 0.8, -PI / 2), (top + 0.2, -PI / 2), (top + 0.9, -PI / 2 + 1.2)]
        ax = VGroup(d3.axis(pl.cam, 0.1, 1.1), d3.spin_arrow(pl.cam, 0.85, 0.25))
        self.say("First, a flat Earth: a big disc, spinning once a day around its axis.", FadeIn(body), FadeIn(ax))
        day = Day(pl, spots, 0.24)
        ck = clock(day, np.array([-2.7, -2.9, 0]))
        c1 = self.txt(r"everywhere, the vertical\\ \emph{is} the axis", 2.3)
        self.say("Here, wherever you stand, the vertical points straight along the axis. Everybody is at the pole!",
                 FadeIn(day.mobs), FadeIn(c1))
        d = self.voice("So every pendulum makes a full turn in one day: at the centre, halfway, and right at the edge.")
        self.add(ck)
        self.play(day.t.animate(rate_func=linear).set_value(1.0), run_time=max(d + 1, 7.0))
        c2 = self.txt(r"$360^\circ$ per day, everywhere", 1.3, VEC, 36)
        self.play(FadeIn(c2), run_time=0.6)
        c3 = self.txt(r"Paris (Foucault): about $270^\circ$\\ $\Rightarrow$ not a spinning flat Earth", 0.1, FG)
        self.say("But in Paris, Foucault measured about two hundred and seventy degrees per day, not three hundred and "
                 "sixty. So the Earth is not a spinning flat disc.", FadeIn(c3))
        c4 = self.txt(r"a flat Earth that does not spin\\ (the sky turns instead): $0^\circ$", -1.3, MUTED)
        self.say("And a flat Earth that does not spin at all, with the sky turning above it? Then the pendulum would "
                 "never turn. Not two hundred and seventy either.", FadeIn(c4))
        c5 = self.txt(r"flat ground: the same everywhere", -2.5, FG)
        self.say("Notice one more thing: on flat ground, the answer is the same everywhere. Keep that in mind.",
                 FadeIn(c5))
        self.clear(VGroup(body, ax, day.mobs, ck, c1, c2, c3, c4, c5))
