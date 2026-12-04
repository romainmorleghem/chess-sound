"""s03 · Trois dimensions : (γ₁γ₂)² = −1 → il faut des complexes → matrices de Pauli ; ψ ∈ ℂ², x = ψ†σψ sur la sphère ;
rotation autour de z : ψ₁ tourne de −θ/2, ψ₂ de +θ/2, x de +θ ; 2π → −ψ, 4π → ψ. validate.py §s03."""
from sc import (Narrated, np, VGroup, Dot, Line, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, UP, DOWN, LEFT,
                RIGHT, ORIGIN, Dial, arrow, DashedLine, Circle, VMobject)
from manim import (FadeIn, FadeOut, Write, Create, ValueTracker, always_redraw, linear, SurroundingRectangle,
                   TracedPath, Ellipse)

AZ, EL = np.radians(-35), np.radians(18)


def proj(v, C, R):
    """Projection orthographique (azimut AZ, élévation EL) ; renvoie (point écran, profondeur > 0 = derrière)."""
    x, y, z = v
    xr = x * np.cos(AZ) - y * np.sin(AZ)
    yr = x * np.sin(AZ) + y * np.cos(AZ)
    sy = z * np.cos(EL) - yr * np.sin(EL)
    return C + R * np.array([xr, sy, 0.0]), yr * np.cos(EL) + z * np.sin(EL)


def circle3d(f, C, R, n=120, **kw):
    """Courbe 3D t ↦ f(t), t ∈ [0, 2π] : partie avant pleine, arrière en pointillés."""
    ts = np.linspace(0, 2 * np.pi, n + 1)
    front, back = VGroup(), VGroup()
    for a, b in zip(ts[:-1], ts[1:]):
        p, d = proj(f(a), C, R)
        q, _ = proj(f(b), C, R)
        seg = Line(p, q, **kw)
        (back if d > 0 else front).add(seg)
    back.set_stroke(opacity=0.35)
    return VGroup(back, front)


class Space(Narrated):
    def construct(self):
        self.chapter("3 · Three dimensions")
        t1 = Tex(r"three directions $\Rightarrow$ three matrices $\gamma_1, \gamma_2, \gamma_3$", font_size=38).move_to(2.6 * UP)
        self.say("In space there are three directions, so we need three matrices that square to one and all "
                 "anticommute.", FadeIn(t1))
        c3 = MathTex(r"\gamma_1\gamma_2 = \begin{pmatrix}0&1\\-1&0\end{pmatrix}", r"\quad\text{anticommutes with both, but}\quad",
                     r"(\gamma_1\gamma_2)^2 = -\mathbb 1", font_size=36).move_to(1.3 * UP)
        c3[2].set_color(RED)
        self.say("With real two by two matrices, there is an obvious candidate for the third one: the product gamma one "
                 "gamma two. It does anticommute with both. But its square is minus one, not one.", FadeIn(c3), run_time=2.5)
        fix = Tex(r"multiply by $i$: \ $(i\,\gamma_1\gamma_2)^2 = +\mathbb 1$", font_size=36, color=GREEN).move_to(0.2 * UP)
        self.say("A square of minus one? Multiply by i. We need complex numbers.", FadeIn(fix))
        pauli = MathTex(r"\sigma_1 = \begin{pmatrix}0&1\\1&0\end{pmatrix}", r"\quad",
                        r"\sigma_2 = \begin{pmatrix}0&-i\\i&0\end{pmatrix}", r"\quad",
                        r"\sigma_3 = \begin{pmatrix}1&0\\0&-1\end{pmatrix}", font_size=40, color=GOLD).move_to(1.5 * DOWN)
        lab = Tex(r"the Pauli matrices", font_size=32, color=MUTED).next_to(pauli, DOWN, buff=0.35)
        self.say("And there they are: three matrices that square to one and anticommute. Physicists know them well. "
                 "They are the Pauli matrices, discovered while trying to describe the spin of the electron.",
                 FadeIn(pauli), FadeIn(lab), run_time=2.0)
        self.clear(t1, c3, fix, lab, hold=0.4)
        self.play(pauli.animate.scale(0.7).move_to(2.85 * UP), run_time=0.8)

        # ---- formules
        sp = MathTex(r"\psi = \begin{pmatrix}\psi_1\\ \psi_2\end{pmatrix} \in \mathbb C^2", font_size=40, color=SPIN)
        xs = MathTex(r"x_k = \psi^\dagger\sigma_k\,\psi", font_size=40, color=VEC)
        ln = MathTex(r"|\vec x| = |\psi_1|^2 + |\psi_2|^2", font_size=40, color=VEC)
        fm = VGroup(sp, xs, ln).arrange(RIGHT, buff=0.9).move_to(1.6 * UP)
        self.say("So in space, a spinor is a column of two complex numbers.", FadeIn(sp))
        self.say("Its vector is psi dagger, sigma k, psi. The dagger means: transpose, and take complex conjugates.",
                 FadeIn(xs), speech="Its vector is psi dagger, sigma k, psi. The dagger means: transpose, and take "
                 "complex conjugates.")
        self.say("And once again, the length of the vector is the length of the spinor, squared.", FadeIn(ln))
        self.clear(fm, pauli, hold=0.6)

        # ---- sphère + deux cadrans
        C, R = 3.2 * LEFT + 0.25 * DOWN, 2.3
        sph = Circle(radius=R, color=MUTED, stroke_width=2).move_to(C)
        eq = circle3d(lambda t: (np.cos(t), np.sin(t), 0), C, R, color=MUTED, stroke_width=1.5)
        zax = DashedLine(proj((0, 0, -1.15), C, R)[0], proj((0, 0, 1.15), C, R)[0], color=MUTED, stroke_width=1.5)
        zl = MathTex("z", font_size=30, color=MUTED).next_to(proj((0, 0, 1.15), C, R)[0], UP, buff=0.1)
        beta = np.radians(55)
        lat = circle3d(lambda t: (np.sin(beta) * np.cos(t), np.sin(beta) * np.sin(t), np.cos(beta)), C, R,
                       color=VEC, stroke_width=1.5)
        lat.set_stroke(opacity=0.4)
        th = ValueTracker(0.0)

        def xvec():
            t = th.get_value()
            return np.array([np.sin(beta) * np.cos(t), np.sin(beta) * np.sin(t), np.cos(beta)])

        xa = always_redraw(lambda: arrow(C, proj(xvec(), C, R)[0], VEC, width=7))
        d1 = Dial(2.0 * RIGHT + 0.3 * UP, R=1.15, color=SPIN, label=r"\psi_1")
        d2 = Dial(5.0 * RIGHT + 0.3 * UP, R=1.15, color=SPIN, label=r"\psi_2")
        c0, s0 = np.cos(beta / 2), np.sin(beta / 2)
        d1.set(c0 + 0j).add_updater(lambda m: m.set(c0 * np.exp(-0.5j * th.get_value())))
        d2.set(s0 + 0j).add_updater(lambda m: m.set(s0 * np.exp(0.5j * th.get_value())))
        self.say("Let us draw it. On the left, the vector, in three dimensions. On the right, the spinor: two complex "
                 "numbers, so two little dials.", Create(sph), FadeIn(eq), Create(zax), FadeIn(zl), Create(xa),
                 FadeIn(d1), FadeIn(d2), run_time=2.5)
        self.add(d1, d2)
        rot = MathTex(r"\psi_1 \to e^{-i\theta/2}\psi_1", r"\qquad", r"\psi_2 \to e^{+i\theta/2}\psi_2", font_size=34,
                      color=SPIN).move_to(3.5 * RIGHT + 2.5 * UP)
        self.say("Turn the first dial backwards by half an angle theta, and the second one forwards by the same amount.",
                 FadeIn(rot))
        cnt = always_redraw(lambda: VGroup(
            MathTex(rf"\text{{vector: }}{th.get_value() / (2 * np.pi):.2f}\ \text{{turn}}", font_size=32, color=VEC),
            MathTex(rf"\text{{spinor: }}{th.get_value() / (4 * np.pi):.2f}\ \text{{turn}}", font_size=32, color=SPIN)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(3.5 * RIGHT + 2.0 * DOWN))
        self.add(cnt)
        self.play(FadeIn(lat), run_time=0.6)
        d = self.voice("The vector turns around the vertical axis, by the full angle theta.")
        self.play(th.animate.set_value(2 * np.pi), run_time=d + 3.0, rate_func=linear)
        flip = MathTex(r"\theta = 2\pi:\quad \psi \to -\psi", font_size=36, color=SPIN).move_to(3.5 * RIGHT + 3.0 * DOWN)
        self.say("One full turn. The vector is back. But both dials point the other way: the spinor has become minus "
                 "itself.", Write(flip))
        self.say("And from the vector alone, you cannot tell. Psi and minus psi give exactly the same vector: the "
                 "formula is quadratic, the sign drops out.")
        d = self.voice("One more turn, and the spinor comes back to itself.")
        self.play(th.animate.set_value(4 * np.pi), run_time=d + 3.0, rate_func=linear)
        self.wait(0.3)
        for m in (d1, d2):
            m.clear_updaters()
        self.remove(cnt)
        self.say("The same happens for a rotation about any axis: one turn gives minus psi, two turns give psi. The "
                 "square root of a vector exists in three dimensions too.")
        q = Tex(r"and the cube root?", font_size=44, color=GREEN).move_to(3.5 * RIGHT + 3.0 * DOWN)
        self.play(FadeOut(flip), run_time=0.4)
        self.say("But what about the cube root? In the plane, it was just as easy. In space, it does not exist. To see "
                 "why, we need to look at rotations themselves.", FadeIn(q))
        self.clear(VGroup(sph, eq, zax, zl, lat, xa, d1, d2, rot, q), self.chapter_tag, hold=0.4)
        self.chapter_tag = None
