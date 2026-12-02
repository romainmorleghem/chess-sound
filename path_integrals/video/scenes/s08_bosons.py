"""s08 · Bosons : en temps imaginaire chaque atome est une boucle ; des atomes identiques peuvent refermer leur boucle
sur le départ d'un autre ; en refroidissant, les boucles s'enlacent en cycles géants (condensat de Bose–Einstein).
Loi des longueurs de cycle : PIMC vs récurrence exacte Z_N = (1/N) Σ Z_1(kβ) Z_{N−k}."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, plain_axes, to_scene, curve, box)
from pisim import cycles
import pidata
from manim import (FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw, linear, DecimalNumber, Indicate,
                   LaggedStart, Transform)


def loop_color(L):
    return MUTED if L == 1 else BLUE if L == 2 else TEAL if L == 3 else GREEN if L <= 5 else GOLD if L <= 9 else RED


class Bosons(Narrated):
    def speak_during(self, text, anim, extra=0.0):
        """La phrase et l'animation durent exactement le même temps."""
        d = self.voice(text)
        self.play(anim, run_time=d + GAP + extra, rate_func=linear)

    def construct(self):
        self.chapter("8 · Atoms that trade places")
        F = pidata.bosons_film()
        X, P, TT = F["X"], F["P"], F["TT"]
        nF, M, N, _ = X.shape
        fr = lambda tt: int(np.argmin(abs(TT - tt)))
        # premier instant (haute température) où deux atomes ont déjà échangé
        f0 = next(k for k in range(nF) if any(len(c) == 2 for c in cycles(P[k])))

        Hot = pidata.bosons_hot(f0)
        Xh, nH = Hot["X"], len(Hot["X"])
        s = ValueTracker(f0)           # image du refroidissement
        h = ValueTracker(0)            # image de l'agitation à T fixe (se termine exactement sur l'image f0)

        def state():
            if h.get_value() < nH - 1:
                v = h.get_value(); k = int(np.floor(v)); a = v - k
                return (1 - a) * Xh[k] + a * Xh[k + 1], P[f0]
            v = s.get_value(); k = int(np.clip(np.floor(v), 0, nF - 2)); a = v - k
            return (1 - a) * X[k] + a * X[k + 1], P[k if a < 0.5 else k + 1]

        # --- plan (x, y) : une boucle par cycle de la permutation
        R = 4.5
        ax, lab = plain_axes((-R, R), (-R, R), 5.4, 5.4, "x", "y")
        ax.move_to(4.0 * LEFT + 0.3 * DOWN)
        lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        frame_xy = box(5.4, 5.4, ax.get_center(), color=MUTED, width=1.5)

        def loops():
            Xi, Pi = state()
            g = VGroup()
            for c in cycles(Pi):
                pts = np.concatenate([Xi[:, i] for i in c] + [Xi[:1, c[0]]])
                pts = np.clip(pts, -R, R)
                m = VMobject(stroke_color=loop_color(len(c)), stroke_width=2.4 if len(c) > 1 else 1.8)
                m.set_points_as_corners(to_scene(ax, pts[:, 0], pts[:, 1]))
                g.add(m)
            for i in range(N):
                g.add(Dot(to_scene(ax, *np.clip(Xi[0, i], -R, R))[0], radius=0.045, color=FG))
            return g

        xy = always_redraw(loops)

        # --- tresse : x horizontal, temps imaginaire vertical (bas et haut identifiés)
        bx, blab = plain_axes((-R, R), (0, 1), 3.4, 5.0, "x", r"\tau")
        bx.move_to(1.0 * RIGHT + 0.3 * DOWN)
        blab[0].next_to(bx.x_axis, DOWN, buff=0.15).shift(1.6 * RIGHT); blab[1].next_to(bx.y_axis, UP, buff=0.1)
        bx.x_axis.shift(0 * UP)
        top = Line(bx.c2p(-R, 1), bx.c2p(R, 1), color=MUTED, stroke_width=1.5)
        bot = Line(bx.c2p(-R, 0), bx.c2p(R, 0), color=MUTED, stroke_width=1.5)
        tl = VGroup(MathTex(r"\tau = \hbar\beta", font_size=26, color=MUTED).next_to(top, UP, buff=0.08),
                    MathTex(r"\tau = 0", font_size=26, color=MUTED).next_to(bot, DOWN, buff=0.08).shift(1.0 * LEFT))

        def strands():
            Xi, Pi = state()
            L = {i: len(c) for c in cycles(Pi) for i in c}
            g = VGroup()
            tau = np.linspace(0, 1, M + 1)
            for i in range(N):
                xs = np.clip(np.append(Xi[:, i, 0], Xi[0, Pi[i], 0]), -R, R)
                g.add(curve(bx, xs, tau, loop_color(L[i]), width=2.0 if L[i] > 1 else 1.4))
            return g

        braid = always_redraw(strands)

        # --- légende et température
        legend = VGroup()
        for lab_, col in (("alone", MUTED), ("2", BLUE), ("3", TEAL), ("4--5", GREEN), ("6--9", GOLD), (r"$\geq 10$", RED)):
            legend.add(VGroup(Line(ORIGIN, 0.35 * RIGHT, color=col, stroke_width=4), Tex(lab_, font_size=24)).arrange(RIGHT, buff=0.12))
        legend.arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        legend = VGroup(Tex(r"atoms in the loop", font_size=26, color=MUTED), legend).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        legend.move_to(5.4 * RIGHT + 1.0 * DOWN)
        temp = VGroup(MathTex(r"T/T_c =", font_size=34),
                      DecimalNumber(TT[f0], num_decimal_places=2, font_size=34, color=GOLD)).arrange(RIGHT, buff=0.15)
        temp.move_to(5.3 * RIGHT + 2.2 * UP)
        temp[1].add_updater(lambda m: m.set_value(float(np.interp(s.get_value(), np.arange(nF), TT))))

        h.add_updater(lambda m, dt: m.set_value(min(m.get_value() + 11 * dt, nH - 1)))
        self.add(h)
        self.say("Back to imaginary time. Put sixteen identical atoms in a bowl-shaped trap, at a temperature well above "
                 "the point where something interesting will happen.", Create(ax), FadeIn(lab), FadeIn(xy), FadeIn(temp))
        self.say("Each atom is now a closed path: a little loop, whose imaginary duration is h-bar over k T. Its size is "
                 "the thermal wavelength. Hot atoms are small, tight loops.")

        rho = MathTex(r"\rho(R, R'; \beta) = \frac{1}{N!}\sum_{P}\, \rho_{\text{distinct}}(R, PR'; \beta)", font_size=34)
        rho.move_to(2.3 * RIGHT + 3.0 * UP)
        self.say("But these atoms are bosons, and identical. Nothing tells which one is which, so when the loop of an "
                 "atom closes, it may close on the starting point of another atom. The density matrix sums over all "
                 "these permutations, each with a plus sign.", Write(rho))
        self.play(FadeOut(rho), run_time=0.6)
        self.say("To see the permutations, unroll imaginary time vertically. Each atom draws a strand from bottom to top. "
                 "The top and the bottom are the same instant, so a strand that leaves at the top re-enters at the "
                 "bottom, possibly where another atom started.", Create(bx), FadeIn(blab), Create(top), Create(bot),
                 FadeIn(tl), FadeIn(braid))
        self.say("Here, two atoms have traded places. Their strands cross, and together they make a single loop, twice "
                 "as long. It is drawn in blue.", FadeIn(legend))

        while h.get_value() < nH - 1:
            self.wait(0.5)
        h.clear_updaters()
        self.speak_during("Now cool the gas, slowly, and watch the loops.", s.animate.set_value(fr(1.4)))
        self.speak_during("As the temperature falls, every loop grows, while the cloud sinks towards the bottom of the "
                          "trap. Neighbouring loops begin to overlap, and trading places becomes cheap.",
                          s.animate.set_value(fr(1.0)))
        self.speak_during("Near the critical temperature, pairs and triples appear, then longer chains.",
                          s.animate.set_value(fr(0.7)), extra=2.0)
        self.speak_during("Below it, something remarkable happens. One giant loop threads through most of the atoms. Its "
                          "strand winds around imaginary time again and again, braided with the others.",
                          s.animate.set_value(nF - 1), extra=3.0)
        self.wait(1.0)

        # --- loi des longueurs de cycle
        H = pidata.bosons_hist(N=N)
        xu = xy; xu.clear_updaters(); braid.clear_updaters(); temp[1].clear_updaters()
        self.play(FadeOut(braid), FadeOut(bx), FadeOut(blab), FadeOut(top), FadeOut(bot), FadeOut(tl), FadeOut(legend),
                  FadeOut(temp), run_time=0.9)
        hx, _ = plain_axes((0, N + 1), (-3, 0), 6.0, 4.2)
        hx.move_to(3.4 * RIGHT + 0.2 * DOWN)
        ylab = VGroup(*[Tex(t, font_size=24, color=MUTED).next_to(hx.c2p(0, y), LEFT, buff=0.12)
                        for t, y in (("1", 0), ("0.1", -1), ("0.01", -2), ("0.001", -3))])
        xlab = VGroup(*[Tex(str(k), font_size=24, color=MUTED).next_to(hx.c2p(k, -3), DOWN, buff=0.12) for k in (1, 4, 8, 12, 16)])
        ht = VGroup(Tex(r"loop length $k$", font_size=28).next_to(xlab, DOWN, buff=0.15),
                    Tex(r"probability that an atom is in a loop of length $k$", font_size=28).next_to(hx, UP, buff=0.3))
        self.say("Is this real, or an artefact of the pictures? Let us count. For each atom, record the length of the "
                 "loop it belongs to, over hundreds of thousands of configurations.",
                 Create(hx), FadeIn(ylab), FadeIn(xlab), FadeIn(ht))

        cols = (BLUE, TEAL, GOLD)
        ks = np.arange(1, N + 1)
        lg = lambda v: np.log10(np.maximum(v, 10 ** -3.2))

        def series(j):
            mc, ex = H[f"mc{j}"], H[f"ex{j}"]
            keep = mc > 10 ** -3
            dots = VGroup(*[Dot(hx.c2p(k, lg(v)), radius=0.06, color=cols[j]) for k, v in zip(ks[keep], mc[keep])])
            kk = ks[ex > 10 ** -3.05]
            line = curve(hx, kk, lg(ex[ex > 10 ** -3.05]), FG, width=2)
            tag = Tex(rf"$T/T_c = {H['TT'][j]:.1f}$", font_size=26, color=cols[j])
            return dots, line, tag

        tags = VGroup()
        d0, l0, t0 = series(0)
        t0.move_to(hx.c2p(13, -0.15)); tags.add(t0)
        self.say("Above the critical temperature, almost every atom is alone, or in a short loop: the probability falls "
                 "off very fast with the length.", LaggedStart(*[FadeIn(d) for d in d0], lag_ratio=0.1), FadeIn(t0))
        d1, l1, t1 = series(1); d2, l2, t2 = series(2)
        t1.move_to(hx.c2p(13, -0.42)); t2.move_to(hx.c2p(13, -0.69)); tags.add(t1, t2)
        self.say("Below it, the law becomes flat. An atom is just as likely to sit in a loop of length two, seven, or "
                 "sixteen.", LaggedStart(*[FadeIn(d) for d in d1], lag_ratio=0.05), FadeIn(t1),
                 LaggedStart(*[FadeIn(d) for d in d2], lag_ratio=0.05), FadeIn(t2), run_time=3.0)
        rec = MathTex(r"Z_N = \frac{1}{N}\sum_{k=1}^{N} Z_1(k\beta)\, Z_{N-k}", font_size=36, color=FG)
        rec.next_to(ht[1], UP, buff=0.3)
        self.say("The white lines are not fits. For ideal bosons, loops can be counted exactly: the partition function "
                 "obeys this recursion, where each term is one loop of length k, wrapped k times around imaginary time. "
                 "The simulation lands on it.", Write(rec), Create(l0), Create(l1), Create(l2))
        n0 = float(H["n0_2"])
        self.say(f"That flat plateau is the Bose-Einstein condensate, seen through paths. At the lowest temperature, "
                 f"{round(100 * n0)} percent of the atoms are in the lowest level, and they are carried by long exchange "
                 f"loops.")
        self.say("This is Feynman's picture, from 1953, and the reason why path-integral Monte Carlo is the method of "
                 "choice for superfluid helium.")
        self.clear(ax, lab, xu, hx, ylab, xlab, ht, d0, d1, d2, l0, l1, l2, tags, rec)
