"""s03 · Van Vleck–Gutzwiller : ressort anharmonique, plusieurs chemins classiques ; méthode du tir ; chaque chemin
apporte une flèche (longueur : étalement des voisins ; angle : S/ħ ; un quart de tour perdu à chaque point focal =
indice de Morse) ; comparaison avec Schrödinger exact, rôle des caustiques et de la phase de Maslov."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, plain_axes, to_scene, curve, box)
from pisim import classical_traj, traj_m12, fold_positions
import pidata
from manim import (FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw, linear, smooth, Arrow, Star,
                   LaggedStart, interpolate_color, DashedLine, Indicate, GrowArrow)

X0, TF, XT, HB = 1.5, 2.5, 0.3, 0.05


class Gutzwiller(Narrated):
    def speak_during(self, text, *anims, extra=0.0, rate_func=smooth):
        d = self.voice(text)
        self.play(*anims, run_time=d + GAP + extra, rate_func=rate_func)

    def construct(self):
        self.chapter("3 · Several classical paths")
        D = pidata.vvg(TF)
        # ---------------- panneau gauche : trajectoires x(t)
        ax, lab = plain_axes((0, TF), (-3, 3), 5.6, 4.8, "t", "x")
        ax.move_to(3.4 * LEFT + 0.45 * DOWN)
        ax.x_axis.move_to(ax.c2p(TF / 2, -3)); lab[0].next_to(ax.c2p(TF, -3), RIGHT, buff=0.12)
        lab[1].next_to(ax.y_axis, UP, buff=0.1)
        A = Dot(ax.c2p(0, X0), radius=0.09, color=FG).set_z_index(6)
        B = Dot(ax.c2p(TF, XT), radius=0.09, color=FG).set_z_index(6)
        lA = Tex("A", font_size=32).next_to(A, LEFT, buff=0.15); lB = Tex("B", font_size=32).next_to(B, RIGHT, buff=0.15)
        pot = VGroup(MathTex(r"V(x) = \tfrac12 x^2 + \tfrac14 x^4", font_size=36),
                     Tex(r"a spring that gets stiffer when stretched", font_size=28, color=MUTED)).arrange(DOWN, buff=0.2)
        pot.move_to(3.6 * RIGHT + 2.7 * UP)
        self.say("When h-bar is small, the sum over paths is dominated by the classical paths. But who said there is only "
                 "one? Take a spring that gets stiffer when it is stretched.", Create(ax), FadeIn(lab), Write(pot))
        self.say("Start at A, and ask for the amplitude to be at B, two and a half time units later.", FadeIn(A, lA, B, lB))

        # ---------------- méthode du tir
        bx, blab = plain_axes((-4.5, 6.5), (-3, 3), 5.4, 4.8, r"p_0", r"x(t_B)")
        bx.move_to(3.7 * RIGHT + 0.45 * DOWN)
        blab[0].next_to(bx.c2p(6.5, -3), RIGHT, buff=0.1).shift(0.15 * DOWN + 0.35 * LEFT)
        bx.x_axis.move_to(bx.c2p(1, -3)); blab[1].next_to(bx.c2p(-4.5, 3), UP, buff=0.12)
        blab[0].next_to(bx.c2p(6.5, -3), DOWN, buff=0.12)
        zero = DashedLine(bx.c2p(0, -3), bx.c2p(0, 3), color=MUTED, stroke_width=1.5)
        P = np.linspace(-4.0, 6.4, 140)
        tt, XX = classical_traj(X0, P, TF, n=300)
        pc_ = lambda p: interpolate_color(BLUE, GOLD, (p + 4) / 10.4)
        ps = ValueTracker(-4.0)
        ip = lambda: int(np.clip(np.searchsorted(P, ps.get_value()), 0, len(P) - 1))

        def fan():
            k = ip(); g = VGroup()
            for j in range(0, k, 3):
                g.add(curve(ax, tt, np.clip(XX[:, j], -3, 3), pc_(P[j]), width=1.2, opacity=0.35))
            g.add(curve(ax, tt, np.clip(XX[:, k], -3, 3), pc_(P[k]), width=3.5))
            return g

        def shot():
            k = ip(); g = VGroup()
            if k > 1:
                g.add(curve(bx, P[:k + 1], np.clip(XX[-1, :k + 1], -3, 3), FG, width=3))
            g.add(Dot(bx.c2p(P[k], np.clip(XX[-1, k], -3, 3)), radius=0.08, color=pc_(P[k])))
            return g

        F, Sh = always_redraw(fan), always_redraw(shot)
        self.play(FadeOut(pot), run_time=0.5)
        self.say("To find the classical paths, shoot. Launch the particle from A with every possible initial momentum, p "
                 "zero, and record where it is at the final time.", Create(bx), FadeIn(blab), Create(zero), FadeIn(F), FadeIn(Sh))
        self.speak_during("Slow launches drift down with the spring. Fast ones bounce off the stiff wall and come back "
                          "early. Because the spring gets stiffer, faster particles oscillate faster: the final position "
                          "folds back and forth.", ps.animate.set_value(6.4), rate_func=linear, extra=1.0)
        hl = DashedLine(bx.c2p(-4.5, XT), bx.c2p(6.5, XT), color=RED, stroke_width=2.5)
        # racines (chemins classiques vers B)
        p0, xf = D["p0"], D["xf"]
        idx = np.nonzero((xf[:-1] - XT) * (xf[1:] - XT) < 0)[0]
        roots = [p0[i] + (XT - xf[i]) * (p0[i + 1] - p0[i]) / (xf[i + 1] - xf[i]) for i in idx]
        rcol = [GOLD, RED, PURPLE, GREEN][:len(roots)]
        rd = VGroup(*[Dot(bx.c2p(r, XT), radius=0.1, color=c).set_z_index(5) for r, c in zip(roots, rcol)])
        F.clear_updaters(); Sh.clear_updaters()
        self.play(F.animate.set_stroke(opacity=0.18), run_time=0.6)
        paths = VGroup()
        for r, c in zip(roots, rcol):
            _, xr = classical_traj(X0, [r], TF, n=300)
            paths.add(curve(ax, tt, xr[:, 0], c, width=5).set_z_index(4))
        words = {1: "one", 2: "two", 3: "three", 4: "four"}[len(roots)]
        self.say(f"Now draw the line x equals B. Every crossing is a classical path from A to B. In this window there are "
                 f"{words}, and they are very different: one drifts down gently, the other swings deep and back.",
                 Create(hl), FadeIn(rd), LaggedStart(*[Create(p) for p in paths], lag_ratio=0.4), run_time=3.0)
        self.say("The quantum amplitude is, to a very good approximation, a sum of arrows, one per classical path. "
                 "That is the Van Vleck–Gutzwiller formula.")

        # ---------------- longueur des flèches : étalement des voisins ; points focaux
        vv = MathTex(r"K \approx \sum_{\text{classical}} \frac{1}{\sqrt{2\pi i\hbar\,|\partial x_B/\partial p_0|}}\;"
                     r"e^{\,iS/\hbar \;-\; i\nu\pi/2}", font_size=30).move_to(3.4 * RIGHT + 2.75 * UP)
        self.play(FadeOut(bx), FadeOut(blab), FadeOut(zero), FadeOut(Sh), FadeOut(hl), FadeOut(rd), FadeOut(F), run_time=0.8)
        self.say("Here it is. The angle of each arrow is the action of the path, as before.", Write(vv))
        bund, stars, nus = VGroup(), VGroup(), VGroup()
        for r, c in zip(roots, rcol):
            dp = np.linspace(-0.35, 0.35, 9)
            _, xb = classical_traj(X0, r + dp, TF, n=300)
            bund.add(VGroup(*[curve(ax, tt, np.clip(xb[:, j], -3, 3), c, width=1.5, opacity=0.8) for j in range(len(dp))]))
            ts_, xs_, m12 = traj_m12(X0, r, TF, n=2000)
            z = np.nonzero((m12[1:] * m12[:-1] < 0) & (ts_[1:] > 0.05))[0]
            for i in z:
                stars.add(Star(n=5, outer_radius=0.17, inner_radius=0.07, color=FG, fill_opacity=1, stroke_width=0)
                          .move_to(ax.c2p(ts_[i], xs_[i])).set_z_index(7))
            nus.add(MathTex(rf"\nu = {len(z)}", font_size=30, color=c))
        self.say("The length of the arrow depends on how quickly neighbouring paths spread apart. Launch a thin bundle "
                 "of trajectories around each classical one, with slightly different speeds.",
                 FadeIn(bund), paths.animate.set_stroke(width=3))
        self.say("Watch the bundles. At some instants they pinch to a single point: a focal point, marked with a star. "
                 "There, the neighbours have not spread at all, and the formula divides by zero.",
                 LaggedStart(*[FadeIn(s, scale=2) for s in stars], lag_ratio=0.3))
        nus.arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(3.0 * RIGHT + 0.9 * UP)
        mor = Tex(r"each focal point: the arrow\\loses a quarter turn", font_size=30).next_to(nus, DOWN, buff=0.35, aligned_edge=LEFT)
        self.say("Passing through a focal point costs the arrow a quarter turn. Count them along each path: that number, "
                 "nu, is the Morse index. The gold path has one focal point; the red one, two.", FadeIn(nus), FadeIn(mor))

        # ---------------- somme des flèches au point B
        P0a, XFa = D["p0all"], D["xfall"]
        arr = VGroup(); o = np.array([2.0, -1.6, 0]); tip = o.copy()
        for r, c in zip(roots, rcol):
            j = int(np.argmin(abs(P0a - r)))
            L = 0.55 / np.sqrt(2 * np.pi * HB * abs(D["m12"][j]))
            ang = D["S"][j] / HB - np.pi / 2 * D["nu"][j]
            v = 0.9 * L * np.array([np.cos(ang), np.sin(ang), 0])
            arr.add(Arrow(tip, tip + v, buff=0, color=c, stroke_width=6, max_tip_length_to_length_ratio=0.18)); tip = tip + v
        res = Arrow(o, tip, buff=0, color=FG, stroke_width=4, max_tip_length_to_length_ratio=0.12)
        rl = Tex(r"amplitude at B", font_size=28).next_to(res, DOWN, buff=0.2)
        self.say("Put the arrows head to tail: their sum is the amplitude to reach B.",
                 LaggedStart(*[GrowArrow(a_) for a_ in arr], lag_ratio=0.5), run_time=2.0)
        self.play(GrowArrow(res), FadeIn(rl), run_time=1.0)
        self.wait(1.0)
        self.play(FadeOut(arr), FadeOut(res), FadeOut(rl), FadeOut(nus), FadeOut(mor), FadeOut(bund), FadeOut(stars), run_time=0.8)

        # ---------------- comparaison avec Schrödinger exact
        X, kex, ksc, ksc0 = D["X"], D["kex"], D["ksc"], D["ksc0"]
        kx, klab = plain_axes((-2.2, 2.2), (0, 8), 5.6, 3.9, r"x_B", r"|K|")
        kx.move_to(3.7 * RIGHT + 0.75 * DOWN)
        kx.y_axis.move_to(kx.c2p(-2.2, 4)); klab[1].next_to(kx.c2p(-2.2, 8), UP, buff=0.1)
        cex = curve(kx, X, np.clip(abs(kex), 0, 8), FG, width=4)
        csc = DashedLine(ORIGIN, RIGHT)  # placeholder
        csc = VGroup(*[curve(kx, X[i:i + 4], np.clip(abs(ksc[i:i + 4]), 0, 8), GOLD, width=3) for i in range(0, len(X) - 3, 6)])
        leg = VGroup(VGroup(Line(ORIGIN, 0.45 * RIGHT, color=FG, stroke_width=5), Tex("exact (Schrödinger)", font_size=26)).arrange(RIGHT),
                     VGroup(Line(ORIGIN, 0.45 * RIGHT, color=GOLD, stroke_width=5), Tex("sum over classical paths", font_size=26)).arrange(RIGHT)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to(4.6 * RIGHT + 1.65 * UP)
        self.play(FadeOut(vv), run_time=0.5)
        self.say("Now do this for every end point B, and compare with the exact solution of Schrödinger's equation, "
                 "in white.", Create(kx), FadeIn(klab), Create(cex), FadeIn(leg[0]), run_time=2.5)
        self.say("The sum over classical paths, dashed gold, lands on it: every wiggle is the interference between "
                 "classical paths.", Create(csc), FadeIn(leg[1]), run_time=2.5)
        Xc = fold_positions(D["xfall"], D["p0all"], np.exp(-(D["p0all"] * 0.4) ** 2 / 2))
        Xc = Xc[abs(Xc) < 2.2]
        cl = VGroup(*[DashedLine(kx.c2p(x, 0), kx.c2p(x, 8), color=RED, stroke_width=2) for x in Xc])
        cw = Tex("caustic", font_size=28, color=RED).next_to(cl[0], UP, buff=0.1) if len(cl) else VGroup()
        self.say("Except here. This end point sits on a caustic: two classical paths merge, the neighbours pile up, and "
                 "the formula blows up. The true wave stays finite, and even leaks a little into the dark side, where "
                 "no classical path goes.", Create(cl), FadeIn(cw))
        c0 = VGroup(*[curve(kx, X[i:i + 4], np.clip(abs(ksc0[i:i + 4]), 0, 8), MUTED, width=2.5) for i in range(0, len(X) - 3, 6)])
        l0 = VGroup(Line(ORIGIN, 0.45 * RIGHT, color=MUTED, stroke_width=5), Tex("without the quarter turns", font_size=26)).arrange(RIGHT)
        l0.next_to(leg, DOWN, aligned_edge=LEFT, buff=0.15)
        self.say("And the quarter turns matter. Forget them, and the interference pattern, in grey, is simply wrong.",
                 FadeOut(csc), Create(c0), FadeIn(l0), run_time=2.5)
        self.play(FadeOut(c0), FadeOut(l0), FadeIn(csc), run_time=1.0)
        tab = VGroup(Tex(r"error away from caustics:", font_size=28),
                     MathTex(r"\hbar = 0.05 \to 1.9\%,\ \ 0.025 \to 0.9\%,\ \ 0.0125 \to 0.5\%", font_size=26)
                     ).arrange(DOWN, buff=0.15).next_to(kx, DOWN, buff=0.25)
        self.say("Away from caustics, the error is proportional to h-bar: halve h-bar, and it halves. Quantum mechanics "
                 "is classical mechanics, plus interference, plus a quarter turn at every focal point.", FadeIn(tab))
        self.clear(ax, lab, A, B, lA, lB, paths, kx, klab, cex, csc, leg, cl, cw, tab)
