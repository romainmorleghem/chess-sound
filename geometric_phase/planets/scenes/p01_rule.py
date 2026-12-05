"""p01 · La règle physique. Le pendule ne sent que la part de la rotation autour de SA verticale : 360° × cos(angle
entre la verticale et l'axe) par jour (sur une sphère : sin λ). Seule la direction de la verticale compte, pas la forme.
Vérifications : validate_planets.py (transport = φ·n_z sur toutes les formes)."""
from pl import *  # noqa
from manim import Circle, Arrow, Line, Arc, DashedLine, Dot, Create, GrowArrow

O = np.array([-2.6, -0.4, 0])
RC = 2.0


class Rule(Narrated):
    def construct(self):
        self.chapter("1 · Only the vertical matters")
        disc = Circle(radius=RC, color=MUTED, stroke_width=3, fill_color=ManimColor("#1F3B5C"), fill_opacity=0.6).move_to(O)
        ax = Arrow(O + 2.6 * DOWN, O + 3.3 * UP, buff=0, color=FG, stroke_width=4, max_tip_length_to_length_ratio=0.05)
        axl = MathTex(r"\text{axis}", font_size=28, color=FG).next_to(ax.get_end(), RIGHT, buff=0.15)
        self.say("Why the sine of the latitude? Here is the physics, in one picture. This is a slice through the "
                 "planet, with its axis.", FadeIn(disc), GrowArrow(ax), FadeIn(axl))
        lam = ValueTracker(np.radians(48.85))

        def parts():
            l = lam.get_value()
            n = np.array([np.cos(l), np.sin(l), 0])
            P = O + RC * n
            vert = Arrow(P, P + 1.5 * n, buff=0, color=VEC, stroke_width=6, max_tip_length_to_length_ratio=0.18)
            spin = Arrow(P, P + 1.5 * UP, buff=0, color=FG, stroke_width=4, max_tip_length_to_length_ratio=0.15).set_opacity(0.75)
            proj = 1.5 * np.sin(l)
            part = Arrow(P, P + proj * n, buff=0, color=PURPLE, stroke_width=9, max_tip_length_to_length_ratio=0.25) \
                if proj > 0.12 else VGroup()
            drop = DashedLine(P + 1.5 * UP, P + proj * n, color=MUTED, stroke_width=2)
            ang = Arc(radius=0.55, start_angle=np.pi / 2, angle=l - np.pi / 2, arc_center=P, color=FG, stroke_width=3) \
                if abs(l - np.pi / 2) > 0.05 else VGroup()
            return VGroup(drop, spin, vert, part, ang, Dot(P, radius=0.07, color=FG))

        pic = always_redraw(parts)
        TX = 3.4
        t1 = Tex(r"gold: the vertical of the pendulum", font_size=30, color=VEC).move_to(np.array([TX, 2.6, 0]))
        t2 = Tex(r"white: the planet's spin", font_size=30, color=FG).move_to(np.array([TX, 2.05, 0]))
        t3 = Tex(r"violet: the part of the spin\\ around the vertical", font_size=30, color=PURPLE).move_to(np.array([TX, 1.25, 0]))
        self.say("Here is a pendulum, with its vertical in gold. The planet's spin is in white. The pendulum only feels "
                 "the part of the spin around its own vertical: in violet.", FadeIn(pic), FadeIn(t1), FadeIn(t2),
                 FadeIn(t3))
        f = MathTex(r"\text{per day: } 360^\circ \times \cos(\text{angle between vertical and axis})", font_size=34,
                    color=FG).move_to(np.array([0.9, -3.2, 0]))
        val = always_redraw(lambda: MathTex(f"{360 * np.sin(lam.get_value()):.0f}" + r"^\circ", font_size=44,
                                            color=PURPLE).move_to(np.array([TX, -0.2, 0])))
        self.add(val)
        self.say("Per day: three hundred and sixty degrees, times the cosine of the angle between the vertical and the "
                 "axis.", FadeIn(f))
        d = self.voice("At the pole, the vertical is the axis: the pendulum feels everything, a full turn.")
        self.play(lam.animate.set_value(np.radians(89.5)), run_time=max(d, 2.5))
        d = self.voice("At the equator, the vertical is perpendicular to the axis: it feels nothing.")
        self.play(lam.animate.set_value(np.radians(0.5)), run_time=max(d, 3.0))
        self.play(lam.animate.set_value(np.radians(48.85)), run_time=2.0)
        t4 = Tex(r"on a sphere: $\cos(\text{angle}) = \sin(\text{latitude})$", font_size=30, color=MUTED).move_to(np.array([TX, -1.0, 0]))
        self.say("On a sphere, that cosine is exactly the sine of the latitude.", FadeIn(t4))
        t5 = Tex(r"the shape does not matter:\\ only the direction of the vertical", font_size=34, color=VEC).move_to(np.array([TX, -2.0, 0]))
        self.say("Notice: this rule does not care about the shape of the planet. Only about the direction of the "
                 "vertical. So, let us go planet hunting.", FadeIn(t5))
        self.clear(VGroup(disc, ax, axl, pic, t1, t2, t3, f, val, t4, t5))
