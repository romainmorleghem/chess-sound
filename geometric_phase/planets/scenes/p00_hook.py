"""p00 · Accroche. Rappel (ép. 1) : 360° sin λ par jour (pôle 360°, Paris 271°, équateur 0°). Et si la Terre avait
une autre forme ? Plate, cylindre, donut, trompette. Règles du jeu : un tour par jour autour de l'axe ; le sol est
« horizontal » partout (le pendule pend droit dans le sol). Vérifications : validate_planets.py."""
from pl import *  # noqa
from manim import Write

SPH = rg.sphere()


class Hook(Narrated):
    def construct(self):
        pl = Planet(SPH, d3.Cam(22, -90, 2.0, (-2.6, -0.3)))
        spots = [(1.555, -PI / 2), (np.radians(48.85), -PI / 2), (0.0, -PI / 2)]
        body = pl.body()
        day = Day(pl, spots, 0.3)
        labs = day.labels([(-0.95, 0.15), (-0.95, 0), (-0.95, 0)])
        names = VGroup(*[Tex(s, font_size=26, color=MUTED).next_to(l, DOWN, buff=0.08)
                         for s, l in zip(("pole", "Paris", "equator"), labs)])
        ck = clock(day, np.array([-2.6, -3.1, 0]))
        self.play(FadeIn(body), FadeIn(day.mobs), run_time=1.0)
        d = self.voice("In the last video, we saw why Foucault's pendulum turns. In one day: three hundred and sixty "
                       "degrees, times the sine of the latitude.")
        self.add(ck)
        self.play(day.t.animate(rate_func=linear).set_value(1.0), FadeIn(labs), FadeIn(names), run_time=max(d, 6.0))
        self.say("A full turn at the pole. Two hundred and seventy-one degrees in Paris. Nothing at the equator. And "
                 "all of this came from the geometry of a sphere.")
        self.play(FadeOut(VGroup(body, day.mobs, labs, names, ck)), run_time=0.8)

        # ---- et si la Terre était...
        q = Tex(r"what if the Earth had another shape?", font_size=44, color=FG).move_to(3.0 * UP)
        shapes = [(rg.rounded_cylinder(1.15, 0.07, 0.05), d3.Cam(25, -90, 1.15, (-5.2, 0.2)), "flat"),
                  (rg.rounded_cylinder(0.8, 0.8, 0.14), d3.Cam(20, -90, 1.15, (-1.75, 0.2)), "a cylinder"),
                  (rg.torus(), d3.Cam(35, -90, 1.25, (1.75, 0.2)), "a doughnut"),
                  (rg.pseudosphere(), d3.Cam(14, -90, 0.95, (5.2, -0.9)), "a trumpet")]
        grp = VGroup()
        for S, cam, name in shapes:
            P = Planet(S, cam, nv=56)
            grp.add(VGroup(P.body(), Tex(name, font_size=32, color=FG).move_to(np.array([cam.c[0], -1.85, 0]))))
        self.say("But what if the Earth had another shape? Flat. A cylinder. A doughnut. Or a strange trumpet. What "
                 "would Foucault's pendulum do there?", FadeIn(q), FadeIn(grp, lag_ratio=0.3), run_time=2.5)
        r = VGroup(Tex(r"two rules of the game:", font_size=32, color=MUTED),
                   Tex(r"the planet turns once a day around its axis", font_size=32, color=FG),
                   Tex(r"the ground is level everywhere: the pendulum hangs straight into it", font_size=32,
                       color=FG)).arrange(DOWN, buff=0.15).move_to(2.85 * DOWN)
        self.say("Two rules of the game. The planet turns once a day around its axis. And everywhere, the ground is "
                 "level: the pendulum hangs straight into it.", FadeIn(r))
        self.play(FadeOut(VGroup(q, grp, r)), run_time=0.8)
        title = VGroup(Tex(r"Foucault's pendulum", font_size=70, color=FG),
                       Tex(r"on other planets", font_size=48, color=VEC)).arrange(DOWN, buff=0.3)
        self.play(Write(title[0]), FadeIn(title[1]), run_time=1.6)
        self.wait(1.8)
        self.play(FadeOut(title), run_time=0.8)
