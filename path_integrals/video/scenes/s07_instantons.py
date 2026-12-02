"""s07 · Instantons : PIMC dans un double puits. Les chemins en temps imaginaire restent dans un puits et sautent
parfois ; un saut = roulement classique d'un sommet à l'autre du potentiel renversé (instanton, coût e^{−S0/ħ}).
ΔE (effet tunnel) mesuré par ⟨x(0)x(τ)⟩ ∝ e^{−ΔE τ}, comparé à la diagonalisation et à la formule de l'instanton."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, plain_axes, to_scene, curve, box)
import pidata
from manim import (FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw, linear, smooth, DashedLine, Rectangle,
                   LaggedStart, Transform, ReplacementTransform, SurroundingRectangle)

LAM, A_ = 0.2, 1.8
V = lambda x: LAM * (x ** 2 - A_ ** 2) ** 2


class Instantons(Narrated):
    def speak_during(self, text, *anims, extra=0.0, rate_func=smooth):
        d = self.voice(text)
        self.play(*anims, run_time=d + GAP + extra, rate_func=rate_func)

    def construct(self):
        self.chapter("7 · Instantons")
        D = pidata.instantons()
        snaps = D["snaps"]; M = snaps.shape[1]; beta = 80.0
        tau = np.arange(M) * beta / M
        w = D["w"]

        # ---------------- temps imaginaire : poids positifs
        f1 = VGroup(MathTex(r"t \;\to\; -i\tau", font_size=40),
                    MathTex(r"e^{\,iS/\hbar} \;\to\; e^{-S_E/\hbar}, \qquad S_E = \int \Big(\tfrac12 \dot x^2 + V(x)\Big)\,d\tau",
                            font_size=36)).arrange(DOWN, buff=0.35).move_to(0.6 * UP)
        f2 = Tex(r"positive weights $\Rightarrow$ paths can be drawn at random (Monte Carlo)", font_size=32, color=GOLD)
        f2.next_to(f1, DOWN, buff=0.5)
        self.say("Switch to imaginary time. The arrows stop turning: each path now gets a positive weight, e to the minus "
                 "its Euclidean action. Smooth paths that stay low in the potential are the most likely.", Write(f1), run_time=2.5)
        self.say("Positive weights are probabilities. So we can let a computer draw paths at random, with exactly these "
                 "odds. That is path-integral Monte Carlo.", FadeIn(f2))
        self.play(FadeOut(f1), FadeOut(f2), run_time=0.7)

        # ---------------- double puits (de profil) + panneau des chemins
        ax, lab = plain_axes((0, beta), (-2.8, 2.8), 9.6, 3.0, r"\tau", None)
        ax.move_to(1.25 * RIGHT + 1.15 * UP)
        ax.x_axis.move_to(ax.c2p(beta / 2, -2.8)); lab[0].next_to(ax.c2p(beta, -2.8), RIGHT, buff=0.1)
        x0s = ax.c2p(0, 0)[0] - 0.25
        xs = np.linspace(-2.6, 2.6, 200)
        sy = lambda x: ax.c2p(0, x)[1]
        Vs = 0.75
        well = VMobject(stroke_color=FG, stroke_width=3)
        well.set_points_smoothly([np.array([x0s - Vs * min(V(x), 2.6), sy(x), 0]) for x in xs])
        wl = VGroup(MathTex(r"V(x)", font_size=28).move_to([x0s - 1.2, sy(2.7) + 0.1, 0]),
                    MathTex(r"+a", font_size=26, color=MUTED).move_to([x0s - 2.15, sy(A_), 0]),
                    MathTex(r"-a", font_size=26, color=MUTED).move_to([x0s - 2.15, sy(-A_), 0]))
        lev = VGroup(*[DashedLine(ax.c2p(0, s * A_), ax.c2p(beta, s * A_), color=MUTED, stroke_width=1.2) for s in (1, -1)])
        self.say("Take a particle in a double well: two valleys, at plus and minus a, separated by a hill. Here the well "
                 "is drawn on its side, so that its height x matches the vertical axis on the right.",
                 Create(well), FadeIn(wl))
        self.say("Classically, a particle at rest in one valley stays there forever. Quantum mechanically it tunnels, and "
                 "the two lowest energy levels are split by a tiny amount, delta E. Let us measure it with random paths.")
        pth = lambda k: curve(ax, tau, np.clip(snaps[k], -2.8, 2.8), TEAL, width=1.6)
        order = [3, 7, 11, 15, 1, 9]
        cur = pth(order[0])
        self.say("Here is one path, drawn by the simulation over a long imaginary time, beta equals eighty.",
                 Create(ax), FadeIn(lab), Create(lev), Create(cur), run_time=2.5)
        d = self.voice("And another, and another. Each path jitters inside one valley for a long stretch, then suddenly "
                       "jumps to the other valley, and later jumps back.")
        each = (d + GAP) / (len(order) - 1)
        for k in order[1:]:
            nxt = pth(k)
            self.play(ReplacementTransform(cur, nxt), run_time=each)
            cur = nxt

        # ---------------- un saut = instanton
        sm = np.convolve(snaps[order[-1]], np.ones(21) / 21, "same")
        jumps = np.nonzero(np.diff(np.sign(sm)) != 0)[0]
        jumps = jumps[(jumps > 60) & (jumps < M - 60)]
        j0 = jumps[0]; t0 = tau[j0]; sg = np.sign(sm[j0 + 30])
        win = SurroundingRectangle(VGroup(Dot(ax.c2p(t0 - 6, -2.4)), Dot(ax.c2p(t0 + 6, 2.4))), color=GOLD, buff=0.05)
        tt = np.linspace(t0 - 8, t0 + 8, 200)
        inst = lambda u: sg * A_ * np.tanh(w * (u - t0) / 2)
        ins = curve(ax, tt, inst(tt), GOLD, width=4).set_z_index(5)
        self.say("Look closely at one jump. It is not random at all: it follows a precise, smooth shape.", Create(win))
        self.say("It is a hyperbolic tangent, the same for every jump.", Create(ins))

        # potentiel renversé
        ix, ilab = plain_axes((-2.8, 2.8), (-2.4, 0.4), 4.6, 2.3, "x", None)
        ix.move_to(3.6 * RIGHT + 2.35 * DOWN)
        ix.x_axis.move_to(ix.c2p(0, 0)); ilab[0].next_to(ix.c2p(2.8, 0), RIGHT, buff=0.1)
        ix.y_axis.set_opacity(0)
        inv = curve(ix, xs, -np.minimum(V(xs), 2.4), RED, width=3.5)
        it = VGroup(MathTex(r"-V(x)", font_size=30, color=RED).next_to(ix.c2p(0, -2.2), RIGHT, buff=0.3),
                    MathTex(r"\ddot x = +V'(x)", font_size=34).next_to(ix, LEFT, buff=0.6))
        u = ValueTracker(t0 - 7)
        ball = always_redraw(lambda: Dot(ix.c2p(inst(u.get_value()), -V(inst(u.get_value()))), radius=0.13, color=GOLD).set_z_index(6))
        mark = always_redraw(lambda: Dot(ax.c2p(u.get_value(), inst(u.get_value())), radius=0.09, color=GOLD).set_z_index(7))
        self.say("Why? In imaginary time, Newton's equation changes sign. The particle moves as if the potential were "
                 "turned upside down: the two valleys become two hilltops.", Create(ix), FadeIn(ilab), Create(inv), FadeIn(it))
        self.add(ball, mark)
        self.speak_during("The jump is a classical motion in this upside-down world: the particle starts at rest on one "
                          "hilltop, rolls down, and climbs exactly to the top of the other. This is an instanton.",
                          u.animate.set_value(t0 + 7), extra=0.5)
        s0 = VGroup(MathTex(r"\text{cost of one jump: } e^{-S_0/\hbar}", font_size=32),
                    MathTex(rf"S_0 = \int\!\sqrt{{2V}}\,dx = {D['S0']:.1f}\,\hbar", font_size=32)
                    ).arrange(DOWN, buff=0.25).move_to(4.4 * LEFT + 2.4 * DOWN)
        self.say("Each instanton costs an action S zero, so it comes with a factor e to the minus S zero over h-bar. "
                 "That is why jumps are rare, and the higher the hill, the rarer.", Write(s0))
        ball.clear_updaters(); mark.clear_updaters()
        self.play(FadeOut(ix), FadeOut(ilab), FadeOut(inv), FadeOut(it), FadeOut(ball), FadeOut(mark), FadeOut(s0),
                  FadeOut(win), FadeOut(ins), run_time=0.8)

        # ---------------- ΔE par la corrélation ⟨x(0)x(τ)⟩
        Tm = 26.0
        cx, clab = plain_axes((0, Tm), (-0.6, 0.6), 5.6, 2.5, r"\tau", None)
        cx.move_to(3.2 * LEFT + 2.35 * DOWN)
        cx.x_axis.move_to(cx.c2p(Tm / 2, -0.6)); clab[0].next_to(cx.c2p(Tm, -0.6), RIGHT, buff=0.1)
        yt = VGroup(*[Tex(t_, font_size=22, color=MUTED).next_to(cx.c2p(0, np.log10(v)), LEFT, buff=0.1)
                      for t_, v in (("3", 3), ("1", 1), ("0.3", 0.3))])
        ct = MathTex(r"\langle x(0)\,x(\tau)\rangle", font_size=32).next_to(cx.c2p(0, 0.6), UP, buff=0.15).shift(0.6 * RIGHT)
        dt = ValueTracker(0.3)
        ta = tau[M // 5]
        brk = always_redraw(lambda: VGroup(
            Line(ax.c2p(ta, -2.8), ax.c2p(ta, 2.8), color=GOLD, stroke_width=2.5),
            Line(ax.c2p(ta + dt.get_value(), -2.8), ax.c2p(ta + dt.get_value(), 2.8), color=GOLD, stroke_width=2.5)))
        tc, C, Ce, Cx = D["tau"], D["C"], D["Cerr"], D["Cex"]
        keep = tc <= Tm
        exl = always_redraw(lambda: curve(cx, tc[keep & (tc <= max(dt.get_value(), 0.2))],
                                          np.log10(Cx[keep & (tc <= max(dt.get_value(), 0.2))]), FG, width=3))
        self.say("Now, how do we read delta E off these pictures? Compare the position at two imaginary times, a "
                 "distance tau apart.", FadeIn(brk), Create(cx), FadeIn(clab), FadeIn(yt), FadeIn(ct))
        self.add(exl)
        self.speak_during("Close together, the two points are almost surely in the same valley: x times x is about a "
                          "squared. Far apart, a jump has probably happened in between, and the product averages away. "
                          "The memory fades exponentially, at a rate set by delta E.",
                          dt.animate.set_value(Tm), extra=0.5)
        sel = np.nonzero(keep)[0][::10]
        pts = VGroup(*[Dot(cx.c2p(tc[i], np.log10(C[i])), radius=0.06, color=GOLD) for i in sel])
        res = VGroup(MathTex(r"\langle x(0)x(\tau)\rangle \propto e^{-\Delta E\,\tau/\hbar}", font_size=32),
                     MathTex(rf"\text{{Monte Carlo: }} \Delta E = {D['fit']:.3f} \pm {D['fit_err']:.3f}", font_size=30, color=GOLD),
                     MathTex(rf"\text{{exact (diagonalisation): }} {D['E'][1] - D['E'][0]:.4f}", font_size=30),
                     MathTex(rf"\text{{instanton formula: }} {D['inst']:.3f}", font_size=30, color=TEAL)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to(3.4 * RIGHT + 2.3 * DOWN)
        self.say("The gold dots are the simulation, averaged over thousands of paths; the white line is the exact "
                 "answer from solving Schrödinger's equation on a computer. The slope is delta E.",
                 LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.05), FadeIn(res[0]), run_time=2.5)
        self.say(f"The Monte Carlo slope gives {D['fit']:.3f}, plus or minus {D['fit_err']:.3f}; the exact value is "
                 f"{D['E'][1] - D['E'][0]:.4f}.", FadeIn(res[1]), FadeIn(res[2]))
        self.say("And counting instantons by hand, as a dilute gas of jumps, gives the instanton formula: a few percent "
                 "off here, and better and better as the hill gets higher.", FadeIn(res[3]))
        self.say("Tunnelling, the most quantum of effects, is carried by rare, classical-looking jumps, in imaginary "
                 "time.")
        brk.clear_updaters(); exl.clear_updaters()
        self.clear(ax, lab, lev, cur, well, wl, brk, cx, clab, yt, ct, exl, pts, res)
