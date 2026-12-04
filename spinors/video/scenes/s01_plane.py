"""s01 · Racines dans le plan : la racine composante par composante échoue (longueurs, (−1, 0)) ; ℝ² = ℂ,
√z = √r e^{iθ/2} ; un tour du vecteur = un demi-tour de la racine, ±ψ ; racine cubique (3 tours). validate.py §s01."""
from sc import (Narrated, np, VGroup, Dot, Line, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, UP, DOWN, LEFT, RIGHT,
                ORIGIN, arrow, DashedLine, Circle)
from manim import (FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw, linear, TracedPath, ReplacementTransform,
                   Cross, Indicate)

U = 1.6                                   # unité (longueur 1 à l'écran)


class Plane(Narrated):
    def construct(self):
        self.chapter("1 · Roots in the plane")
        O = 2.6 * LEFT + 0.4 * DOWN
        ax = VGroup(Line(O + 2.4 * U * LEFT / 1.2, O + 2.4 * U * RIGHT / 1.2, color=MUTED, stroke_width=2),
                    Line(O + 1.9 * U * DOWN / 1.2, O + 1.9 * U * UP / 1.2, color=MUTED, stroke_width=2))
        unit = Circle(radius=U, color=MUTED, stroke_width=1.5, stroke_opacity=0.5).move_to(O)
        P = lambda x, y: O + U * np.array([x, y, 0.0])

        v = arrow(O, P(1, 0), VEC)
        vl = MathTex(r"\vec v = (x, y)", font_size=36, color=VEC).move_to(P(1.2, 1.55))
        self.say("Here is a vector in the plane: an arrow, or simply two numbers, x and y.",
                 Create(ax), FadeIn(unit), Create(v), FadeIn(vl))
        guess = MathTex(r"\sqrt{\vec v}", r"\overset{?}{=}", r"(\sqrt{x}, \sqrt{y})", font_size=44).move_to(3.6 * RIGHT + 2.2 * UP)
        guess[0].set_color(SPIN)
        self.say("The most naive guess for its square root: take the square root of each number.", Write(guess))

        # test : trois vecteurs de même longueur
        rows = VGroup()
        cases = [((1, 0), r"(1,\ 0)", r"(1,\ 0)", r"1"), ((0.7071, 0.7071), r"(0.71,\ 0.71)", r"(0.84,\ 0.84)", r"1.19"),
                 ((-1, 0), r"(-1,\ 0)", r"(\sqrt{-1},\ 0)", r"?")]
        head = VGroup(Tex(r"vector", font_size=28, color=VEC), Tex(r"naive root", font_size=28, color=SPIN),
                      Tex(r"its length", font_size=28, color=MUTED))
        for i, h in enumerate(head):
            h.move_to(np.array([1.8 + 2.05 * i, 1.0, 0]))
        self.say("A real square root should not care which way the arrow points. Three arrows of length one should "
                 "have three roots of the same length.", FadeIn(head))
        for k, ((x, y), a, b, L) in enumerate(cases):
            vv = arrow(O, P(x, y), VEC)
            row = VGroup(MathTex(a, font_size=32, color=VEC), MathTex(b, font_size=32, color=SPIN),
                         MathTex(L, font_size=32, color=RED if k else FG))
            for i, m in enumerate(row):
                m.move_to(np.array([1.8 + 2.05 * i, 0.3 - 0.7 * k, 0]))
            rows.add(row)
            txt = ["Along x, the root of one, zero is one, zero. Fine.",
                   "Tilt it by forty-five degrees: the naive root is longer, about one point one nine.",
                   "And point it backwards: we need the square root of minus one. The recipe breaks down."][k]
            self.say(txt, ReplacementTransform(v, vv), FadeIn(row), run_time=1.2)
            v = vv
        cross = Cross(guess, stroke_color=RED, stroke_width=5)
        self.say("Taking roots of the components ignores the geometry. We need a root that turns along with the arrow.",
                 Create(cross))
        self.play(FadeOut(VGroup(rows, head, guess, cross, vl)), run_time=0.8)

        # ---- le plan complexe
        cz = MathTex(r"z = x + iy = r\,e^{i\theta}", font_size=42, color=VEC).move_to(3.6 * RIGHT + 2.3 * UP)
        self.say("Here is the trick. A point of the plane is a complex number, z equals x plus i y, or r times e to "
                 "the i theta: a length and an angle.", Write(cz))
        cs = MathTex(r"\sqrt{z} = \sqrt{r}\,e^{i\theta/2}", font_size=42, color=SPIN).next_to(cz, DOWN, buff=0.45)
        self.say("And complex numbers have perfectly good square roots: take the root of the length, and half the "
                 "angle.", Write(cs))

        th = ValueTracker(0.35)
        r0 = 1.0
        self.play(v.animate.become(arrow(O, P(np.cos(0.35), np.sin(0.35)), VEC)), run_time=1.0)
        v.add_updater(lambda m: m.become(arrow(O, P(*(r0 * np.array([np.cos(th.get_value()), np.sin(th.get_value())]))), VEC)))
        psi = always_redraw(lambda: arrow(O, P(np.cos(th.get_value() / 2), np.sin(th.get_value() / 2)), SPIN))
        self.play(FadeIn(psi), run_time=0.8)
        rule = VGroup(Tex(r"length: square root", font_size=30), Tex(r"angle: half", font_size=30)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(cs, DOWN, buff=0.45)
        self.say("Here is the vector in gold and its square root in purple. Same length here, since the root of one "
                 "is one, and half the angle.", FadeIn(rule))
        cnt = always_redraw(lambda: VGroup(
            MathTex(rf"\text{{vector: }}{(th.get_value() - 0.35) / (2 * np.pi):.2f}\ \text{{turn}}", font_size=32, color=VEC),
            MathTex(rf"\text{{root: }}{(th.get_value() - 0.35) / (4 * np.pi):.2f}\ \text{{turn}}", font_size=32, color=SPIN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(3.6 * RIGHT + 1.6 * DOWN))
        self.add(cnt)
        trail = TracedPath(lambda: psi.get_end(), stroke_color=SPIN, stroke_width=2, stroke_opacity=0.5)
        self.add(trail)
        d = self.voice("Now turn the vector, slowly, all the way around. The root follows, at half the speed.")
        self.play(th.animate.set_value(0.35 + 2 * np.pi), run_time=d + 2.0, rate_func=linear)
        flip = MathTex(r"\psi \;\to\; -\psi", font_size=40, color=SPIN).move_to(3.6 * RIGHT + 2.75 * DOWN)
        self.say("The vector is back where it started. But the root is not: it points the opposite way.", Write(flip))
        self.say("Minus psi is just as good a square root, since minus psi squared is psi squared. Every vector has two "
                 "roots, and turning the vector once swaps them.")
        d = self.voice("Turn once more, and the root comes home. Two turns of the vector, one turn of its root.")
        self.play(th.animate.set_value(0.35 + 4 * np.pi), run_time=d + 0.5, rate_func=linear)
        self.wait(0.4)
        v.clear_updaters()
        self.remove(cnt, trail)
        self.play(FadeOut(VGroup(cs, rule, flip, psi)), run_time=0.8)

        # ---- racine cubique
        cc = MathTex(r"\sqrt[3]{z} = r^{1/3}\,e^{i\theta/3}", font_size=42, color=GREEN).next_to(cz, DOWN, buff=0.45)
        th.set_value(0.35)
        roots = always_redraw(lambda: VGroup(*[arrow(O, P(np.cos((th.get_value() + 2 * np.pi * k) / 3),
                                                          np.sin((th.get_value() + 2 * np.pi * k) / 3)), GREEN)
                                               for k in range(3)]))
        v.add_updater(lambda m: m.become(arrow(O, P(np.cos(th.get_value()), np.sin(th.get_value()) ), VEC)))
        self.say("Nothing special about two, though. The same idea gives cube roots: a third of the angle.",
                 Write(cc), FadeIn(roots))
        tag = Dot(color=GREEN, radius=0.08)
        tag.add_updater(lambda m: m.move_to(P(np.cos(th.get_value() / 3), np.sin(th.get_value() / 3)) * 1.0 + 0.0))
        self.add(tag)
        cnt3 = always_redraw(lambda: MathTex(rf"\text{{vector: }}{(th.get_value() - 0.35) / (2 * np.pi):.2f}\ \text{{turns}}",
                                             font_size=32, color=VEC).move_to(3.6 * RIGHT + 1.6 * DOWN))
        self.add(cnt3)
        d = self.voice("There are three cube roots. Follow the one with the dot: each turn of the vector moves it to the "
                       "next root. It takes three turns to come home.")
        self.play(th.animate.set_value(0.35 + 6 * np.pi), run_time=max(d + 1.0, 9.0), rate_func=linear)
        self.wait(0.3)
        v.clear_updaters(); tag.clear_updaters()
        self.remove(cnt3)
        self.say("In the plane, any root works: square, cube, or a hundredth root. Each one just counts turns in its "
                 "own way.")
        self.say("Keep that phrase in mind: counting turns. It is the whole story.")
        self.clear(VGroup(ax, unit, v, roots, tag, cz, cc), self.chapter_tag)
        self.chapter_tag = None
