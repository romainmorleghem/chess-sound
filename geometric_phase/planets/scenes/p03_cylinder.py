"""p03 · Planète cylindre. Flanc : verticale ⟂ axe → 0° partout (« équateur partout ») ; dessus : 360° ; arête arrondie :
entre les deux (45° du congé : 255°). Flanc et faces plats : toute la courbure (360°) est dans l'arête ; la traverser fait
passer de 0° à 360°. Vérifications : validate_planets.py."""
from pl import *  # noqa

TX = 3.7


class Cylinder(Narrated):
    def txt(self, s, y, color=FG, fs=32):
        return Tex(s, font_size=fs, color=color).move_to(np.array([TX, y, 0]))

    def construct(self):
        self.chapter("3 · A cylinder")
        S = rg.rounded_cylinder(0.95, 0.95, 0.2)
        cam = d3.Cam(22, -90, 2.05, (-2.7, -0.35))
        pl = Planet(S, cam, nv=96)
        body = pl.body()
        sg = S.seg
        ax = VGroup(d3.axis(cam, 0.97, 1.75), d3.spin_arrow(cam, 1.5, 0.25))
        self.say("Next, a cylinder planet, spinning around its axis.", FadeIn(body), FadeIn(ax))
        v0 = -PI / 2
        spots = [(sg[2] + 0.15, v0), (sg[2] + 0.8, v0), (sg[3] - 0.15, v0),
                 ((sg[3] + sg[4]) / 2, v0), (sg[4] + 0.45, v0)]
        day = Day(pl, spots, 0.2)
        labs = day.labels([(-0.75, 0), (-0.75, 0), (-0.75, 0), (-0.8, 0.1), (-0.8, 0.12)])
        ck = clock(day, np.array([-2.7, -3.15, 0]))
        c1 = self.txt(r"on the side: vertical $\perp$ axis\\ like the equator, everywhere", 2.4)
        self.say("On the side, the vertical is horizontal, perpendicular to the axis. Exactly like the equator, "
                 "everywhere.", FadeIn(day.mobs), FadeIn(c1))
        c2 = self.txt(r"on top: vertical $=$ axis, like the pole", 1.35)
        self.say("On the flat top, the vertical is the axis: like the pole. And on the rounded edge, something in "
                 "between.", FadeIn(c2))
        d = self.voice("One day.")
        self.add(ck)
        self.play(day.t.animate(rate_func=linear).set_value(1.0), run_time=max(d + 1, 7.0))
        self.say("On the side, the pendulums never turn. On top, a full turn. On the edge, two hundred and fifty-five "
                 "degrees.", FadeIn(labs))
        # ---- la courbure est dans l'arête
        curv = pl.body(kmax=1 / 0.2 * 0.4)
        c3 = self.txt(r"side and top are flat:\\ all the curvature hides in the edge", 0.1, d3.POS)
        self.say("Now color the planet by its curvature. The side is flat: you could roll it out of paper. The top is "
                 "flat. All the curvature of this planet hides in its edges.", FadeIn(curv), FadeIn(c3), run_time=1.5)
        c4 = self.txt(r"cross the edge: $0^\circ \to 360^\circ$", -1.1, VEC, 36)
        self.say("And crossing an edge, the pendulum goes from nothing at all to a full turn. On flat ground, nothing "
                 "changes; it all happens where the ground bends.", FadeIn(c4))
        self.clear(VGroup(body, curv, ax, day.mobs, labs, ck, c1, c2, c3, c4))
