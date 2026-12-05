"""p06 · Conclusion : le long d'un méridien, la rotation quotidienne du pendule change exactement de la courbure
traversée (Gauss–Bonnet pour une bande) : sol bombé → elle augmente, sol plat → elle ne change pas, selle → elle
diminue. Un pendule de Foucault est un courbure-mètre. Vérifications : validate_planets.py (« la règle »)."""
from pl import *  # noqa


class Meter(Narrated):
    def construct(self):
        self.chapter("6 · A curvature meter")
        items = [(rg.sphere(), d3.Cam(22, -90, 1.0, (-5.4, 1.2)), 1.4),
                 (rg.rounded_cylinder(1.15, 0.07, 0.05), d3.Cam(25, -90, 1.0, (-2.75, 1.2)), 1.4),
                 (rg.rounded_cylinder(0.8, 0.8, 0.14), d3.Cam(20, -90, 1.0, (0.0, 1.2)), 2.0),
                 (rg.torus(), d3.Cam(35, -90, 1.15, (2.8, 1.2)), 2.2),
                 (rg.pseudosphere(), d3.Cam(14, -90, 0.8, (5.5, 0.35)), 2.2)]
        grp = VGroup(*[Planet(S, cam, nv=56).body(kmax=km) for S, cam, km in items])
        self.say("Let us put all our planets side by side, colored by curvature.", FadeIn(grp, lag_ratio=0.2),
                 run_time=2.0)
        rule = VGroup(Tex(r"walk across a planet: the pendulum's daily turn", font_size=36, color=FG),
                      Tex(r"changes by exactly the curvature you cross", font_size=36, color=VEC)).arrange(DOWN, buff=0.15)
        rule.move_to(1.2 * DOWN)
        self.say("And here is the rule they all obey. Walk across a planet: the daily turn of the pendulum changes by "
                 "exactly the curvature you cross on the way.", FadeIn(rule))
        three = VGroup(Tex(r"bulging ground: it grows", font_size=32, color=d3.POS),
                       Tex(r"flat ground: it stays", font_size=32, color=d3.FLAT),
                       Tex(r"saddle ground: it shrinks", font_size=32, color=d3.NEG)).arrange(RIGHT, buff=0.8)
        three.move_to(2.6 * DOWN)
        self.say("Bulging ground makes it grow. Flat ground leaves it alone. Saddle ground makes it shrink. This is "
                 "the theorem of Gauss and Bonnet, once more.", FadeIn(three, lag_ratio=0.3))
        end = Tex(r"a Foucault pendulum is a curvature meter", font_size=40, color=FG).move_to(3.4 * DOWN)
        self.say("A Foucault pendulum is a curvature meter.", FadeIn(end))
        self.clear(VGroup(grp, rule, three, end), hold=2.0)
