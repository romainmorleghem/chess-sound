"""p05 · Planète trompette : la pseudosphère (Beltrami, 1868), courbure négative et constante (chaque point est une
petite selle). Taux = 360° × r/R : 324°, 216°, 126°, 65°… (r/R = 0,9 ; 0,6 ; 0,35 ; 0,18) en montant le pavillon (la verticale se
couche). Chaque pas vers le haut traverse de la courbure négative : le pendule tourne de moins en moins.
Vérifications : validate_planets.py."""
from pl import *  # noqa

TX = 3.8


class Trumpet(Narrated):
    def txt(self, s, y, color=FG, fs=32):
        return Tex(s, font_size=fs, color=color).move_to(np.array([TX, y, 0]))

    def construct(self):
        self.chapter("5 · A trumpet")
        S = rg.pseudosphere(1.0)
        cam = d3.Cam(14, -90, 1.55, (-2.5, -2.0))
        pl = Planet(S, cam, nv=96)
        body = pl.body()
        ztop = S.z(2.8)
        ax = VGroup(d3.axis(cam, ztop + 0.05, ztop + 0.65), d3.spin_arrow(cam, ztop + 0.45, 0.18))
        c0 = self.txt(r"the pseudosphere (Beltrami, 1868)", 2.5, FG)
        c1 = self.txt(r"negative curvature, the same everywhere:\\ every point is a little saddle", 1.75, d3.NEG, 30)
        self.say("Last planet: a trumpet. This surface is famous. It is the pseudosphere, studied by Beltrami in "
                 "1868, one of the first models of hyperbolic geometry.", FadeIn(body), FadeIn(ax), FadeIn(c0))
        self.say("Its curvature is negative, and the same everywhere: every point is a little saddle.", FadeIn(c1))
        spots = [(-np.log(r), -PI / 2) for r in (0.9, 0.6, 0.35, 0.18)]
        day = Day(pl, spots, 0.21)
        labs = day.labels([(-0.85, 0.0)] * 4, fs=28)
        ck = clock(day, np.array([-2.5, -3.35, 0]))
        d = self.voice("At the bottom, the ground is nearly level, the vertical nearly along the axis. Then climb the "
                       "horn. One day.")
        self.add(day.mobs, ck)
        self.play(day.t.animate(rate_func=linear).set_value(1.0), run_time=max(d + 1, 8.0))
        c2 = self.txt(r"$324^\circ,\ 216^\circ,\ 126^\circ,\ 65^\circ\ \dots$", 0.7, VEC, 36)
        self.say("Three hundred and twenty-four degrees near the bottom. Then two hundred and sixteen, one hundred and "
                 "twenty-six, sixty-five: the higher you climb, the more the vertical tips over, and the less the pendulum turns.",
                 FadeIn(labs), FadeIn(c2))
        curv = pl.body(kmax=2.2)
        c3 = self.txt(r"each step up crosses saddle ground:\\ the pendulum turns less", -0.5, FG, 30)
        self.say("Color it by curvature: blue everywhere. Every step up the horn crosses saddle-shaped ground, and "
                 "every step takes a little rotation away.", FadeIn(curv), FadeIn(c3), run_time=1.5)
        self.clear(VGroup(body, curv, ax, day.mobs, labs, ck, c0, c1, c2, c3))
