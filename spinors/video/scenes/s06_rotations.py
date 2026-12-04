"""s06 · Comment tournent les spineurs : générateurs J_μν, relations de commutation (**) ; J^spin = −¼[γ_μ, γ_ν] vérifie
les mêmes (n = 2..8) ; R = exp(θJ₁₂) en n = 3 : R^vec(2π) = 1, R^spin(2π) = −1. validate.py §s03, §s05/s06."""
from sc import (Narrated, np, VGroup, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, TEAL, UP, DOWN, LEFT,
                RIGHT, ORIGIN, Dial)
from manim import (FadeIn, FadeOut, Write, Create, SurroundingRectangle, ValueTracker, always_redraw, linear,
                   DecimalMatrix, Matrix, DecimalNumber, Indicate)


class Rotations(Narrated):
    def construct(self):
        self.chapter("6 · How spinors turn")
        jv = MathTex(r"J^{\text{vec}}_{12} = \begin{pmatrix}0&-1&0\\1&0&0\\0&0&0\end{pmatrix}", font_size=40, color=VEC
                     ).move_to(2.0 * UP + 3.2 * LEFT)
        jt = Tex(r"a small rotation\\in the plane $(x_1, x_2)$", font_size=30, color=MUTED).next_to(jv, RIGHT, buff=0.5)
        self.say("Any rotation is built from small rotations, one in each plane: the plane of directions mu and nu. "
                 "For vectors, the small rotation in the plane one two is this matrix, called J one two.",
                 FadeIn(jv), FadeIn(jt), run_time=2.0)
        cr = MathTex(r"[J_{\mu\nu}, J_{\rho\sigma}] = -\delta_{\nu\rho}J_{\mu\sigma} + \delta_{\mu\rho}J_{\nu\sigma}"
                     r" - \delta_{\mu\sigma}J_{\nu\rho} + \delta_{\nu\sigma}J_{\mu\rho}", font_size=36).move_to(0.2 * DOWN)
        box = SurroundingRectangle(cr, color=GOLD, buff=0.2)
        self.say("Everything about rotations is hidden in one rule: how these generators fail to commute. In three "
                 "dimensions, for instance, a small turn about x then y differs from y then x by a turn about z.",
                 Write(cr), Create(box), run_time=2.5)
        q = Tex(r"any other matrices obeying the same rule?", font_size=34, color=GOLD).move_to(1.6 * DOWN)
        self.say("Rotations are anything that obeys this rule. So, is there another way to obey it?", FadeIn(q))
        js = MathTex(r"J^{\text{spin}}_{\mu\nu} = -\tfrac14\,[\gamma_\mu, \gamma_\nu]", font_size=46, color=SPIN
                     ).move_to(2.7 * DOWN)
        self.say("Take Clifford's matrices, and form a quarter of their commutator, with a minus sign.", Write(js),
                 speech="Take Clifford's matrices, and form minus a quarter of their commutator.")
        self.say("A short computation, using only the anticommutation rules, shows that these obey exactly the same "
                 "rule. We checked it numerically in every dimension from two to eight.")
        self.say("Two different solutions to the same rule: two ways for rotations to act. On vectors, and on spinors.")
        self.clear(jv, jt, cr, box, q, js, hold=0.4)

        # ---- exponentielle, n = 3
        e1 = MathTex(r"R(\theta) = \exp\!\big(\theta\, J_{12}\big)", font_size=42).move_to(2.85 * UP)
        e2 = MathTex(r"J^{\text{spin}}_{12} = -\tfrac14[\sigma_1, \sigma_2] = -\tfrac{i}{2}\,\sigma_3", font_size=38,
                     color=SPIN).next_to(e1, DOWN, buff=0.3)
        self.say("A full rotation by an angle theta is the exponential of theta times the generator. In three "
                 "dimensions, with the Pauli matrices, the spin generator is minus i over two, sigma three.",
                 FadeIn(e1), FadeIn(e2), run_time=2.0, speech="A full rotation by an angle theta is the exponential of "
                 "theta times the generator. In three dimensions, with the Pauli matrices, the spin generator is minus "
                 "i over two, times sigma three.")
        th = ValueTracker(0.0)
        M = DecimalMatrix([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]], element_to_mobject_config=dict(
            num_decimal_places=2, font_size=30), h_buff=1.25, v_buff=0.75).set_color(VEC)
        ent = M.get_entries()
        f = [lambda t: np.cos(t), lambda t: -np.sin(t), lambda t: 0.0, lambda t: np.sin(t), lambda t: np.cos(t),
             lambda t: 0.0, lambda t: 0.0, lambda t: 0.0, lambda t: 1.0]
        for e, fn in zip(ent, f):
            e.add_updater(lambda m, fn=fn: m.set_value(fn(th.get_value()) + 0.0))
        lv = MathTex(r"R^{\text{vec}}(\theta) =", font_size=36, color=VEC)
        gv = VGroup(lv, M).arrange(RIGHT, buff=0.25).move_to(3.4 * LEFT + 0.6 * DOWN)
        S = Matrix([["a", "0"], ["0", "b"]], h_buff=1.5, v_buff=1.35, element_to_mobject_config=dict(font_size=30))
        S.get_brackets().set_color(SPIN)
        S.get_entries()[1].set_color(MUTED); S.get_entries()[2].set_color(MUTED)
        ls = MathTex(r"R^{\text{spin}}(\theta) =", font_size=36, color=SPIN)
        gs = VGroup(ls, S).arrange(RIGHT, buff=0.25).move_to(3.3 * RIGHT + 0.6 * DOWN)
        da = Dial(S.get_entries()[0].get_center(), R=0.5, color=SPIN)
        db = Dial(S.get_entries()[3].get_center(), R=0.5, color=SPIN)
        S.get_entries()[0].set_opacity(0); S.get_entries()[3].set_opacity(0)
        da.add_updater(lambda m: m.set(np.exp(-0.5j * th.get_value())))
        db.add_updater(lambda m: m.set(np.exp(0.5j * th.get_value())))
        ph = VGroup(MathTex(r"e^{-i\theta/2}", font_size=26, color=SPIN).next_to(S, DOWN, buff=0.25).align_to(da, LEFT),
                    MathTex(r"e^{+i\theta/2}", font_size=26, color=SPIN).next_to(S, DOWN, buff=0.25).align_to(db, RIGHT))
        ang = always_redraw(lambda: MathTex(rf"\theta = {np.degrees(th.get_value()):.0f}^\circ", font_size=40
                                            ).move_to(2.6 * DOWN))
        self.say("On the left, the rotation matrix for vectors: cosines and sines. On the right, the one for spinors: "
                 "two phases, drawn as dials.", FadeIn(gv), FadeIn(gs), FadeIn(da), FadeIn(db), FadeIn(ph), FadeIn(ang),
                 run_time=2.0)
        d = self.voice("Let theta grow. The vector matrix goes through its cosines and sines; the spinor phases turn at "
                       "half the speed.")
        self.play(th.animate.set_value(2 * np.pi), run_time=d + 2.5, rate_func=linear)
        res = VGroup(MathTex(r"R^{\text{vec}}(2\pi) = \mathbb 1", font_size=38, color=VEC),
                     MathTex(r"R^{\text{spin}}(2\pi) = -\mathbb 1", font_size=38, color=SPIN)).arrange(RIGHT, buff=1.5
                                                                                                         ).move_to(3.35 * DOWN)
        self.say("Three hundred and sixty degrees. The vector matrix is the identity. The spinor matrix is minus the "
                 "identity.", FadeIn(res))
        d = self.voice("Seven hundred and twenty degrees, and both are the identity.")
        self.play(th.animate.set_value(4 * np.pi), run_time=d + 1.5, rate_func=linear)
        for m in (*ent, da, db):
            m.clear_updaters()
        self.remove(ang)
        self.play(FadeOut(VGroup(e1, e2)), run_time=0.6)
        why = MathTex(r"-\tfrac14[\gamma_1, \gamma_2] = -\tfrac12\,\gamma_1\gamma_2", r"\qquad", r"(\gamma_1\gamma_2)^2 = -\mathbb 1",
                      font_size=38, color=GOLD).move_to(2.7 * UP)
        self.say("Where does the half come from? From the quarter. The commutator of gamma one and gamma two is twice "
                 "their product, and that product squares to minus one: it behaves like i. So the spin generator is half "
                 "of an i, and the spinor turns at half the angle.", Write(why), run_time=2.5)
        self.clear(gv, gs, da, db, ph, res, why, self.chapter_tag, hold=0.4)
        self.chapter_tag = None
