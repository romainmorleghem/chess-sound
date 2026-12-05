"""f00 · Accroche. Le pendule du Panthéon (1851, fil de 67 m, boule de 28 kg) : son plan d'oscillation tourne
d'environ 11° par heure (sens horaire vu d'en haut) ; un tour en 31,8 h à Paris, 23 h 56 au pôle, jamais à l'équateur.
Pourquoi ? Réponse par la géométrie : la phase géométrique. Vérifications : validate.py §f00."""
from sc import Narrated3D, np, VGroup, Tex, MathTex, FG, MUTED, VEC, BG, UP, DOWN, LEFT, RIGHT, ORIGIN
from manim import (FadeIn, FadeOut, ValueTracker, always_redraw, linear, DEGREES, Line, Circle, Dot3D, Write,
                   VMobject, Line3D)

PHI, THETA = 64 * DEGREES, -90 * DEGREES
TOP = np.array([0, 0, 6.5])          # point d'attache (hors champ)
H = -0.15                             # hauteur de la boule au repos
A = 2.1                               # amplitude
RATE = 11.33                          # degrés par heure (Paris)


def swing_dir(psi):
    """Direction de la ligne d'oscillation de cap ψ (depuis le « nord » de l'écran, sens horaire vu d'en haut)."""
    return np.array([np.sin(psi), np.cos(psi), 0.0])


class Hook(Narrated3D):
    def construct(self):
        self.set_camera_orientation(phi=PHI, theta=THETA, zoom=0.95)
        floor = Circle(radius=2.75, stroke_color=MUTED, stroke_width=3, fill_color=MUTED, fill_opacity=0.12)
        ticks = VGroup(*[Line(2.55 * np.array([np.cos(a), np.sin(a), 0]), 2.75 * np.array([np.cos(a), np.sin(a), 0]),
                              stroke_color=MUTED, stroke_width=2 if k % 3 else 4)
                         for k, a in enumerate(np.linspace(0, 2 * np.pi, 36, endpoint=False))])
        floor = VGroup(floor, ticks).shift(1.0 * DOWN * 0)
        hours = ValueTracker(0.0)          # temps « réel » affiché (heures)
        ph = ValueTracker(0.0)             # phase de l'oscillation (accélérée, pour l'œil)
        ph.add_updater(lambda m, dt: m.increment_value(dt * 2 * np.pi / 2.2))
        psi = lambda: np.radians(70 + RATE * hours.get_value())   # départ : de gauche à droite

        def bob_pos():
            x = A * np.sin(ph.get_value())
            p = x * swing_dir(psi())
            drop = 6.65 - np.sqrt(6.65 ** 2 - x ** 2)
            return p + np.array([0, 0, H + drop])

        wire = always_redraw(lambda: Line(TOP, bob_pos(), stroke_color=FG, stroke_width=2))
        bob = always_redraw(lambda: Dot3D(bob_pos(), radius=0.22, color=VEC, resolution=(10, 10)))
        line_now = always_redraw(lambda: Line(-A * swing_dir(psi()) + 0.01 * UP * 0, A * swing_dir(psi()),
                                              stroke_color=VEC, stroke_width=4).set_z_index(2))
        self.add(ph, floor)
        t0 = self.flat(Tex(r"Paris, the Panth\'eon, 1851", font_size=40, color=FG).move_to(np.array([-4.3, 3.1, 0])))
        t1 = self.flat(Tex(r"a 28\,kg ball, on a wire 67\,m long", font_size=30, color=MUTED).move_to(np.array([-4.3, 2.5, 0])))
        self.say("Paris, 1851. In the Panthéon, Léon Foucault hangs a heavy ball from a wire sixty-seven metres long, "
                 "and lets it swing.", FadeIn(t0), FadeIn(t1), FadeIn(wire), FadeIn(bob), FadeIn(line_now))

        # ---- le plan tourne : traces au sol, horloge
        fan = VGroup()
        clock = self.live(lambda: Tex(f"{hours.get_value():4.1f} hours" if hours.get_value() < 10 else
                                          f"{hours.get_value():.0f} hours", font_size=34, color=FG)
                              .move_to(np.array([4.6, -2.9, 0])))
        deg = self.live(lambda: MathTex(f"{RATE * hours.get_value():.0f}" + r"^\circ", font_size=40, color=VEC)
                            .move_to(np.array([4.6, -2.25, 0])))
        lab_tl = self.flat(Tex(r"time-lapse", font_size=26, color=MUTED).move_to(np.array([4.6, -3.45, 0])))
        self.add(clock, deg)
        d = self.voice("Nothing pushes it sideways. And yet, hour after hour, the line along which it swings slowly "
                       "turns: about eleven degrees every hour.")
        self.play(FadeIn(lab_tl), run_time=0.3)
        for k in range(1, 9):
            self.play(hours.animate(rate_func=linear).set_value(k * 1.5), run_time=max(d, 8.0) / 8)
            fan.add(Line(-A * swing_dir(psi()), A * swing_dir(psi()), stroke_color=VEC, stroke_width=2,
                         stroke_opacity=0.35))
            self.add(fan[-1])
        self.wait(0.5)

        # ---- les trois latitudes
        self.play(FadeOut(VGroup(t0, t1)), run_time=0.5)
        rows = VGroup(
            Tex(r"North Pole: a full turn in 23\,h\,56\,min", font_size=32, color=FG),
            Tex(r"Paris: $11.3^\circ$ per hour, a full turn in 31.8\,h", font_size=32, color=VEC),
            Tex(r"equator: it never turns", font_size=32, color=FG)).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        rows.move_to(np.array([-3.7, 2.85, 0]))
        self.flat(rows)
        self.say("At the North Pole, it would make a full turn in one day. At the equator, it would not turn at all. "
                 "And in Paris, a full turn takes almost thirty-two hours.", FadeIn(rows, lag_ratio=0.4))
        why = self.flat(Tex(r"why $\sin(\text{latitude})$\,?", font_size=40, color=VEC).move_to(np.array([3.6, 1.2, 0])))
        self.say("Why? The usual explanation speaks of forces in a turning frame of reference. In this video we take "
                 "another road: pure geometry.", FadeIn(why))
        self.say("We will see that the pendulum does what any arrow does, when you carry it around on a curved "
                 "surface. And this is our first meeting with a deep idea of physics: the geometric phase.")
        ph.clear_updaters()
        self.play(FadeOut(VGroup(wire, bob, line_now, fan, floor, rows, why, clock, deg, lab_tl)), run_time=0.9)
        title = self.flat(VGroup(Tex(r"Foucault's pendulum", font_size=72, color=FG),
                                 Tex(r"a geometric phase", font_size=44, color=VEC)).arrange(DOWN, buff=0.35))
        self.play(Write(title[0]), FadeIn(title[1]), run_time=1.6)
        self.wait(2.0)
        self.play(FadeOut(title), run_time=0.8)
