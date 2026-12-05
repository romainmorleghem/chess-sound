"""p04 · Planète donut. Taux = 360° × sin(latitude sur le tube) : équateur extérieur 0°, 45° → 255°, dessus 360°,
135° → 255°, équateur intérieur 0° ; dessous : −360° (sens inverse). Courbure : + dehors (bombé), − dedans (selle) ;
monter de l'équateur extérieur au dessus traverse +360° de courbure, continuer jusqu'à l'équateur intérieur en
traverse −360°. Vérifications : validate_planets.py."""
from pl import *  # noqa

TX = 3.9


class Doughnut(Narrated):
    def txt(self, s, y, color=FG, fs=32):
        return Tex(s, font_size=fs, color=color).move_to(np.array([TX, y, 0]))

    def construct(self):
        self.chapter("4 · A doughnut")
        S = rg.torus(1.0, 0.45)
        cam = d3.Cam(38, -90, 2.35, (-2.4, -0.55))
        pl = Planet(S, cam, nv=96)
        body = pl.body()
        ax = VGroup(d3.axis(cam, 0.0, 1.25), d3.spin_arrow(cam, 1.05, 0.22))
        self.say("Now, a doughnut planet, spinning around the axis through its hole.", FadeIn(body), FadeIn(ax))
        F, B = -PI / 2, PI / 2                                   # méridien de devant, méridien du fond
        spots = [(0.0, F), (PI / 4, F), (PI / 2, F), (3 * PI / 4, B), (PI - 0.02, B)]
        day = Day(pl, spots, 0.17)
        labs = day.labels([(-0.7, -0.05), (-0.75, 0.0), (-0.72, 0.12), (0.72, 0.1), (0.7, -0.12)], fs=28)
        names = VGroup(Tex(r"outer equator", font_size=24, color=MUTED).next_to(pl.place(0.0, F), DOWN, buff=0.3),
                       Tex(r"inner equator", font_size=24, color=MUTED).move_to(pl.place(PI, B) + np.array([0.0, 0.42, 0])))
        ck = clock(day, np.array([-2.4, -3.3, 0]))
        c1 = self.txt(r"the vertical tilts like on a ball,\\ going round the tube", 2.4)
        self.say("Walk from the outer equator, over the top, and down into the hole. Your vertical tilts just like "
                 "on a ball.", FadeIn(day.mobs), FadeIn(names), FadeIn(c1))
        d = self.voice("One day.")
        self.add(ck)
        self.play(day.t.animate(rate_func=linear).set_value(1.0), run_time=max(d + 1, 8.0))
        c2 = self.txt(r"outer equator $0^\circ$, top $360^\circ$,\\ inner equator $0^\circ$ again", 1.3, VEC)
        self.say("At the outer equator: nothing. On top: a full turn. And down at the inner equator, inside the hole: "
                 "nothing again.", FadeIn(labs), FadeIn(c2))
        c3 = self.txt(r"(underneath: $360^\circ$ the other way)", 0.45, MUTED, 28)
        self.say("Underneath, a full turn the other way, like in the southern hemisphere.", FadeIn(c3))
        # ---- courbure
        curv = pl.body(kmax=2.2)
        self.play(FadeOut(VGroup(c1, c2, c3)), run_time=0.5)
        k1 = self.txt(r"outside: bulging, like a ball", 2.4, d3.POS)
        k2 = self.txt(r"inside: shaped like a saddle", 1.85, d3.NEG)
        self.say("Color it by curvature. Outside, the ground bulges like a ball: positive curvature, in red. Inside, "
                 "the ground is shaped like a saddle: negative curvature, in blue.", FadeIn(curv), FadeIn(k1),
                 FadeIn(k2), run_time=1.5)
        k3 = self.txt(r"outer equator $\to$ top: $+360^\circ$ of curvature\\ the pendulum: $0^\circ \to 360^\circ$",
                      0.75, FG, 30)
        self.say("Climb from the outer equator to the top: you cross plus three hundred and sixty degrees of "
                 "curvature, and the pendulum goes from zero to a full turn.", FadeIn(k3))
        k4 = self.txt(r"top $\to$ inner equator: $-360^\circ$ of curvature\\ the pendulum: $360^\circ \to 0^\circ$",
                      -0.55, FG, 30)
        self.say("Go on, down into the hole: you cross minus three hundred and sixty degrees. The saddle takes it all "
                 "back: zero.", FadeIn(k4))
        self.clear(VGroup(body, curv, ax, day.mobs, labs, names, ck, k1, k2, k3, k4))
