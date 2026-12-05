"""s00 · Transformations actives (on déplace l'objet) et passives (on déplace les axes) ; on veut des opérateurs Û qui
transforment les états quantiques : unitaires, U(0) = 1, composables — un groupe de Lie."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from manim import smooth, Polygon, Rotate


def frame(c, ang=0.0, col=MUTED):
    u = np.array([np.cos(ang), np.sin(ang), 0]); v = np.array([-np.sin(ang), np.cos(ang), 0])
    return VGroup(Arrow(c - 0.2 * u, c + 2.2 * u, buff=0, color=col, stroke_width=2.5, max_tip_length_to_length_ratio=0.08),
                  Arrow(c - 0.2 * v, c + 2.2 * v, buff=0, color=col, stroke_width=2.5, max_tip_length_to_length_ratio=0.08))


def flag(c, ang=0.0):
    pts = np.array([[0.6, 0.4], [1.6, 0.4], [1.6, 1.0], [0.9, 1.4]])
    R = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]])
    q = (R @ pts.T).T
    return Polygon(*[c + np.array([x, y, 0]) for x, y in q], color=GOLD, fill_color=GOLD, fill_opacity=0.6, stroke_width=2)


class Hook(Narrated):
    def construct(self):
        cl, cr = np.array([-5.0, -1.6, 0]), np.array([1.6, -1.6, 0])
        A = ValueTracker(0.0)
        act = always_redraw(lambda: VGroup(frame(cl), flag(cl, A.get_value())))
        pas = always_redraw(lambda: VGroup(frame(cr, -A.get_value(), TEAL), flag(cr, 0.0)))
        t = VGroup(Tex("active: move the object", font_size=F_TXT, color=GOLD).move_to(cl + np.array([1.2, 3.2, 0])),
                   Tex("passive: move the axes", font_size=F_TXT, color=TEAL).move_to(cr + np.array([1.2, 3.2, 0])))
        self.add(act, pas)
        self.say("There are two ways to rotate something. Turn the object itself, keeping the axes fixed. Or keep the "
                 "object, and turn the axes the other way. The first is called active, the second passive.", FadeIn(t))
        self.during("Either way, the object ends up at the same angle relative to the axes.", A.animate.set_value(0.8),
                    rate_func=smooth)
        self.clear(hold=0.3)
        self.remove(act, pas)
        want = aligned([(r"\hat U^\dagger\hat U", r"1"), (r"\hat U(0)", r"1"), (r"\hat U(a)\,\hat U(b)", r"\hat U(a + b)")],
                       size=F_EQ, buff=0.35).move_to([0, 0.6, 0])
        self.say("In quantum mechanics we want operators that move whole states around, actively. They must preserve "
                 "probabilities, so they are unitary. Doing nothing is the identity. And two moves in a row are a single "
                 "move.", Write(want), run_time=2.5)
        gr = label(r"a continuous group: a \textbf{Lie group}", size=36, color=GOLD).move_to([0, -1.6, 0])
        self.say("Such operators form a group, and since the moves vary continuously, a Lie group.", Write(gr),
                 speech="Such operators form a group, and since the moves vary continuously, a Lee group.")
        self.clear(hold=0.4)
        self.chapter("9 · Transformations")
        self.wait(0.5)
