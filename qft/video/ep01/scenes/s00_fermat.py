"""s00 · Fermat : rayon air → verre, curseur sur le point de passage, T(x) tracé en direct, minimum = loi de Snell
(n1 sin θ1 = n2 sin θ2 lus en direct), puis la question : pourquoi la lumière serait-elle pressée ?"""
from qc import (Narrated, np, VGroup, Line, Dot, DashedLine, MathTex, Tex, Rectangle, FadeIn, FadeOut, Create, Write,
                ValueTracker, DecimalNumber, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL,
                UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e01 import N1, N2, A_H, B_H, D, travel, x_star
from manim import Arc, smooth, Indicate

O = np.array([-5.7, -0.1, 0])            # point (0, 0) de l'interface, en coordonnées de scène
U = 1.15                                # unités de scène par unité physique


def P(x, y):
    return O + U * np.array([x, y, 0])


class Fermat(Narrated):
    def construct(self):
        glass = Rectangle(width=U * 5.2, height=U * 3.0, stroke_width=0, fill_color=BLUE, fill_opacity=0.16)
        glass.move_to(P(2.0, -1.5))
        iface = Line(P(-0.6, 0), P(4.6, 0), color=MUTED, stroke_width=2)
        tags = VGroup(label(r"air, $n = 1$", size=F_NOTE + 2, color=MUTED).move_to(P(3.6, 2.5)),
                      label(r"glass, $n = 1.5$", size=F_NOTE + 2, color=BLUE).move_to(P(3.4, -2.75)))
        A, B = Dot(P(0, A_H), radius=0.09, color=FG), Dot(P(D, -B_H), radius=0.09, color=FG)
        AB = VGroup(MathTex("A", font_size=34).next_to(A, LEFT, buff=0.15), MathTex("B", font_size=34).next_to(B, RIGHT, buff=0.15))
        xs = x_star()
        ray = VGroup(Line(P(0, A_H), P(xs, 0), color=GOLD, stroke_width=4), Line(P(xs, 0), P(D, -B_H), color=GOLD, stroke_width=4))
        self.say("Shine a ray of light from a point A in the air to a point B inside a block of glass.",
                 FadeIn(glass), Create(iface), FadeIn(tags), FadeIn(A), FadeIn(B), FadeIn(AB))
        self.say("The ray does not go straight. It bends where it enters the glass.", Create(ray), run_time=2.0)

        # ---------- le temps de parcours en fonction du point de passage
        ax, al = plain_axes((0, 4.2), (6.8, 8.9), 5.0, 3.6, xl=r"x", fs=32)
        VGroup(ax, al).move_to([3.7, -0.3, 0])
        ylab = MathTex(r"\text{travel time } T(x)", font_size=32, color=MUTED).next_to(ax, UP, buff=0.25)
        X = ValueTracker(0.0)
        trial = always_redraw(lambda: VGroup(
            DashedLine(P(0, A_H), P(X.get_value(), 0), color=TEAL, stroke_width=3, dash_length=0.1),
            DashedLine(P(X.get_value(), 0), P(D, -B_H), color=TEAL, stroke_width=3, dash_length=0.1),
            Dot(P(X.get_value(), 0), radius=0.07, color=TEAL)))
        xg = np.linspace(0, 4.2, 300)
        reach = [0.0]                                    # plus grande valeur de x déjà balayée : la courbe reste

        def traced():
            reach[0] = max(reach[0], X.get_value())
            sel = xg <= reach[0]
            return curve(ax, xg[sel], travel(xg[sel]), TEAL, 3) if sel.sum() > 1 else VGroup()
        trace = always_redraw(traced)
        pt = always_redraw(lambda: Dot(ax.c2p(X.get_value(), travel(X.get_value())), radius=0.08, color=TEAL))
        law = eq(r"T = n_1 L_1 + n_2 L_2", size=38).next_to(ylab, UP, buff=0.35)
        self.say("Pierre de Fermat had a striking idea. Of all the routes from A to B, light takes the quickest one. "
                 "Light is slower in glass, by a factor n, so the travel time is n one times the length in air, plus n "
                 "two times the length in glass.", FadeOut(ray), Create(ax), FadeIn(al), FadeIn(ylab), Write(law),
                 run_time=2.5)
        self.add(trial, trace, pt)
        X.set_value(0.0)
        self.during("Slide the crossing point along the surface, and plot the travel time. Going straight is not the "
                    "quickest: it is better to spend a little less time in the slow glass.",
                    X.animate.set_value(4.2), rate_func=smooth)
        self.play(X.animate.set_value(xs), run_time=2.5)

        # ---------- angles et loi de Snell
        Pp = P(xs, 0)
        normal = DashedLine(Pp + 1.5 * UP, Pp + 1.5 * DOWN, color=MUTED, stroke_width=2, dash_length=0.08)
        th1 = np.arctan2(xs, A_H); th2 = np.arctan2(D - xs, B_H)
        a1 = Arc(radius=0.75, start_angle=np.pi / 2, angle=th1, arc_center=Pp, color=GOLD, stroke_width=3)
        a2 = Arc(radius=0.75, start_angle=-np.pi / 2, angle=th2, arc_center=Pp, color=GOLD, stroke_width=3)
        l1 = MathTex(r"\theta_1", font_size=32, color=GOLD).move_to(Pp + 1.05 * np.array([-np.sin(th1 / 2), np.cos(th1 / 2), 0]))
        l2 = MathTex(r"\theta_2", font_size=32, color=GOLD).move_to(Pp + 1.05 * np.array([np.sin(th2 / 2), -np.cos(th2 / 2), 0]))
        r1 = VGroup(MathTex(rf"n_1\sin\theta_1 = {N1 * np.sin(th1):.3f}", font_size=34),
                    MathTex(rf"n_2\sin\theta_2 = {N2 * np.sin(th2):.3f}", font_size=34)).arrange(DOWN, buff=0.18)
        r1.next_to(ax, DOWN, buff=0.35)
        self.say("At the bottom of the valley, measure the angles from the vertical, on each side.",
                 Create(normal), Create(a1), Create(a2), FadeIn(l1), FadeIn(l2))
        self.say("n one sine theta one, and n two sine theta two, come out exactly equal. That is Snell's law of "
                 "refraction, derived from a single principle: least time.", FadeIn(r1), run_time=2.0)
        snell = eq(r"n_1\sin\theta_1 = n_2\sin\theta_2", size=F_EQ, color=GOLD).move_to(r1)
        self.play(FadeOut(r1), FadeIn(snell), run_time=0.8)
        self.play(Create(keybox(snell)), run_time=0.6)
        self.wait(0.8)

        # ---------- la question
        self.clear(hold=0.4)
        self.remove(trial, trace, pt)
        q = VGroup(label("Elegant. But why should light be in a hurry?", size=42),
                   label("How could it know which route is quickest?", size=36, color=MUTED)).arrange(DOWN, buff=0.4)
        self.say("It is elegant. But it is also strange. Why should light be in a hurry? And how could it know, in "
                 "advance, which route is the quickest?", FadeIn(q[0]), FadeIn(q[1], shift=0.2 * UP), run_time=2.5)
        self.say("Keep that question in mind. The answer is quantum mechanics, and on the way there, we will meet the "
                 "single most useful object in field theory: the Lagrangian.")
        self.clear(q, hold=0.3)
        self.chapter("1 · Lagrangians")
        self.wait(0.5)
