"""s00 · Accroche : citation d'Atiyah, « les spineurs tournent deux fois moins vite », « spineur = √vecteur », titre."""
from sc import (Narrated, np, VGroup, Tex, MathTex, FG, MUTED, VEC, SPIN, UP, DOWN, LEFT, RIGHT, ORIGIN, Dial)
from manim import FadeIn, FadeOut, Write, ValueTracker, always_redraw, linear, Circle


class Hook(Narrated):
    def construct(self):
        quote = VGroup(
            Tex(r"``No one fully understands spinors.", font_size=40),
            Tex(r"Their algebra is formally understood,", font_size=40),
            Tex(r"but their general significance is mysterious.", font_size=40),
            Tex(r"In some sense they describe the \emph{square root} of geometry.''", font_size=40),
            Tex(r"--- Michael Atiyah", font_size=32, color=MUTED)).arrange(DOWN, buff=0.28)
        quote[-1].align_to(quote[3], RIGHT)
        self.say("No one fully understands spinors. Their algebra is formally understood, but their general "
                 "significance is mysterious. In some sense, they describe the square root of geometry.",
                 FadeIn(quote[:4], lag_ratio=0.3), run_time=4.0)
        self.say("That was Michael Atiyah, one of the great mathematicians of the twentieth century.", FadeIn(quote[4]))
        self.play(FadeOut(quote), run_time=0.8)

        # deux slogans
        th = ValueTracker(0.0)
        dv = Dial(3.2 * LEFT + 0.3 * DOWN, R=1.5, color=VEC, label=r"\text{vector}")
        ds = Dial(3.2 * RIGHT + 0.3 * DOWN, R=1.5, color=SPIN, label=r"\text{spinor}")
        dv.add_updater(lambda m: m.set(np.exp(1j * th.get_value())))
        ds.add_updater(lambda m: m.set(np.exp(1j * th.get_value() / 2)))
        cnt = always_redraw(lambda: VGroup(
            MathTex(rf"{th.get_value() / (2 * np.pi):.2f}\ \text{{turn}}", font_size=34, color=VEC).move_to(3.2 * LEFT + 2.5 * UP),
            MathTex(rf"{th.get_value() / (4 * np.pi):.2f}\ \text{{turn}}", font_size=34, color=SPIN).move_to(3.2 * RIGHT + 2.5 * UP)))
        slogan = Tex(r"``Spinors turn half as fast as vectors.''", font_size=38).to_edge(UP, buff=0.35)
        self.add(dv, ds, cnt)
        self.say("Physicists like to say it this way: spinors are objects that turn half as fast as vectors.",
                 FadeIn(dv), FadeIn(ds), FadeIn(slogan))
        d = self.voice("Turn the vector once around. The spinor only makes half a turn: it ends up pointing the "
                       "other way. It takes two full turns to bring it back.")
        self.play(th.animate.set_value(4 * np.pi), run_time=d + 0.6, rate_func=linear)
        self.wait(0.4)
        for m in (dv, ds):
            m.clear_updaters()
        self.remove(cnt)
        self.play(FadeOut(VGroup(dv, ds, slogan)), run_time=0.8)

        eq = MathTex(r"\text{spinor}", r"=", r"\sqrt{\text{vector}}", font_size=72)
        eq[0].set_color(SPIN); eq[2].set_color(VEC)
        self.say("Mathematicians have their own slogan: a spinor is the square root of a vector.", Write(eq))
        self.say("But what could that possibly mean? We know how to take the square root of a number. What is the "
                 "square root of an arrow?")
        self.play(eq.animate.shift(1.2 * UP), run_time=0.8)
        plan = VGroup(Tex(r"in the plane: \emph{every} root works", font_size=36),
                      Tex(r"in space, and in every dimension: \emph{only} the square root", font_size=36, color=SPIN)
                      ).arrange(DOWN, buff=0.35).next_to(eq, DOWN, buff=0.7)
        self.say("In this video, we take the question literally. We will see that in the plane, you can take any root "
                 "you like: square roots, cube roots, anything.", FadeIn(plan[0]))
        self.say("But in three dimensions, and in every dimension beyond, there is exactly one way to do it: the "
                 "square root. That object is the spinor.", FadeIn(plan[1]))
        self.play(FadeOut(VGroup(eq, plan)), run_time=0.8)
        title = VGroup(Tex(r"The Square Root of a Vector", font_size=70, color=VEC),
                       Tex(r"a short story of spinors", font_size=38, color=SPIN)).arrange(DOWN, buff=0.4)
        self.play(Write(title[0]), run_time=1.6)
        self.play(FadeIn(title[1]), run_time=0.8)
        self.wait(2.0)
        self.play(FadeOut(title), run_time=0.8)
