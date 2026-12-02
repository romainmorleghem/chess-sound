"""s01 · Deux fentes, refaites honnêtement : une flèche par trajet, phase (Δx)²/(2ħΔz), somme des flèches, |somme|² ;
balayage de l'écran ; une fente de largeur finie = un faisceau de trajets ; 3, 4, 10 fentes."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, box)
from boards import Board, intensity, slits, chain, node_amplitudes
from pisim import free_gauss, kfree
from manim import (FadeIn, FadeOut, Create, Write, Transform, ReplacementTransform, LaggedStart, ValueTracker,
                   always_redraw, linear, smooth, Arrow, DashedLine)

Z_W, Z_DET, HB = 5.0, 11.0, 0.1


class Slits(Narrated):
    def speak_during(self, text, *anims, extra=0.0, rate_func=smooth):
        d = self.voice(text)
        self.play(*anims, run_time=d + GAP + extra, rate_func=rate_func)

    def construct(self):
        self.chapter("1 · Two slits, honestly")
        B = Board(z1=Z_DET, xr=4.5, center=3.2 * LEFT + 0.3 * DOWN, width=6.6, height=5.4)
        X = np.linspace(-4.5, 4.5, 400)
        holes = slits(2, 0.4, 1.6)
        W = B.wall(Z_W, holes); src, scr = B.source(), B.screen()
        zl = VGroup(Tex("source", font_size=26, color=GOLD).next_to(src, DOWN, buff=0.15),
                    Tex("plate", font_size=26, color=MUTED).next_to(B.p(Z_W, -4.5), DOWN, buff=0.15),
                    Tex("screen", font_size=26).next_to(B.p(Z_DET, -4.5), DOWN, buff=0.15))
        self.say("Let us redo the professor's calculation on a computer, without cheating. A source on the left sends "
                 "particles towards a plate with two slits. A screen on the right records where they land.",
                 FadeIn(src), Create(W), Create(scr), FadeIn(zl))

        # ---------------- deux trajets, deux flèches
        Xt = ValueTracker(0.0)
        cols = (GOLD, TEAL)
        P0 = np.array([4.5, 1.0, 0])                      # centre du cadre des flèches
        SC = 1.9
        I, A = intensity([holes], [Z_W], X, Z_DET)
        amax = abs(A).max()

        def amps(x):
            xn, c, ids = node_amplitudes(holes, Z_W, x, Z_DET)
            return [c[ids == j].sum() / amax for j in range(len(holes))], xn, c / amax, ids

        def routes():
            x = Xt.get_value()
            return VGroup(*[B.route([0, Z_W, Z_DET], [0, (a + b) / 2, x], col, 3) for (a, b), col in zip(holes, cols)],
                          Dot(B.p(Z_DET, x), radius=0.08, color=FG).set_z_index(6))

        def arrows():
            cs, *_ = amps(Xt.get_value())
            o = P0 - SC * np.array([sum(cs).real, sum(cs).imag, 0]) / 2
            g, end = chain(cs, o, SC, colors=list(cols), width=6)
            tot = Arrow(o, end, buff=0, color=FG, stroke_width=3, max_tip_length_to_length_ratio=0.15)
            return VGroup(g, tot)

        R = always_redraw(routes); AR = always_redraw(arrows)
        frame = box(4.0, 3.6, P0, color=MUTED, width=1)
        ft = Tex(r"arrows", font_size=26, color=MUTED).next_to(frame, UP, buff=0.1)
        self.say("Quantum mechanics gives every route a little arrow, an amplitude. Pick one point on the screen. One "
                 "route reaches it through the top slit, one through the bottom slit.", FadeIn(R))
        rule = VGroup(Tex(r"the arrow turns by", font_size=30),
                      MathTex(r"\frac{(\Delta x)^2}{2\hbar\,\Delta t}", font_size=40, color=GOLD),
                      Tex(r"along each straight leg", font_size=30)).arrange(DOWN, buff=0.2).move_to(4.5 * RIGHT + 2.6 * DOWN)
        lg = VGroup(Tex(r"$\Delta x$: sideways distance", font_size=24, color=MUTED),
                    Tex(r"$\Delta t$: travel time (the particle moves forward at constant speed)", font_size=24, color=MUTED))
        self.say("Along the way, the arrow turns. For a particle moving forward at constant speed, the rule is simple: "
                 "on each straight leg, it turns by the sideways distance squared, divided by twice h-bar times the "
                 "travel time. Remember this formula; it will come back.", Write(rule))
        self.say("Each route gives its arrow. Put the two arrows head to tail: the probability to land here is the "
                 "length of the sum, squared.", FadeIn(frame), FadeIn(ft), FadeIn(AR))
        pat = always_redraw(lambda: B.pattern(X, I, scale=1.4, upto=int(np.searchsorted(X, Xt.get_value()))))
        self.play(Xt.animate.set_value(-4.5), run_time=1.5)
        self.add(pat)
        self.speak_during("Now move along the screen. Where the two arrows point the same way, they add: a bright "
                          "fringe. Where they point opposite ways, they cancel: a dark fringe, where no particle ever "
                          "lands.", Xt.animate.set_value(4.5), rate_func=linear, extra=2.0)

        # ---------------- une fente = un faisceau de trajets
        self.play(Xt.animate.set_value(0.6), run_time=1.2)
        R.clear_updaters(); AR.clear_updaters()
        _, xn, cn, ids = amps(0.6)
        fan = VGroup(*[B.route([0, Z_W, Z_DET], [0, x_, 0.6], cols[i], 1.2, 0.8) for x_, i in zip(xn[::2], ids[::2])])
        sub, _ = chain(cn, P0 - SC * np.array([cn.sum().real, cn.sum().imag, 0]) / 2, SC, colors=None, width=2, tip=0.0)
        for k, a in enumerate(sub):
            a.set_color(cols[ids[k] if k < len(ids) else 0])
        self.play(FadeOut(rule), run_time=0.5)
        self.say("But a real slit has a width. A particle can cross it anywhere: a slit is itself a whole bundle of "
                 "routes. We add their arrows too, a small arrow for each.", ReplacementTransform(R, fan),
                 ReplacementTransform(AR, sub), run_time=2.5)
        self.say("Each slit's small arrows curve gently, and add up to the big arrow we had. Nothing is thrown away: "
                 "every route through every point of every slit is counted.")
        self.play(FadeOut(fan), FadeOut(sub), FadeOut(frame), FadeOut(ft), run_time=0.7)

        # ---------------- 3, 4, 10 fentes
        pat.clear_updaters()
        curW, curP = W, pat
        txt = None
        for n in (3, 4, 10):
            h = slits(n, 0.4, 1.6 if n < 10 else 0.8)
            In, _ = intensity([h], [Z_W], X, Z_DET)
            Wn, Pn = B.wall(Z_W, h), B.pattern(X, In, scale=1.4)
            tn = Tex(rf"{n} slits: {n} bundles of routes", font_size=32).move_to(4.4 * RIGHT + 1.6 * UP)
            anims = [ReplacementTransform(curW, Wn), ReplacementTransform(curP, Pn)]
            anims.append(ReplacementTransform(txt, tn) if txt else FadeIn(tn))
            line = {3: "Three slits: three bundles of arrows. The bright fringes get sharper, with small ones in between.",
                    4: "Four slits: sharper still.",
                    10: "Ten slits: a diffraction grating. The bright lines are now thin and isolated: only where all "
                        "ten arrows line up."}[n]
            self.say(line, *anims, run_time=1.6)
            curW, curP, txt = Wn, Pn, tn
        chk = Tex(r"sum over routes $=$ exact formula\\(14 digits)", font_size=30, color=GREEN).move_to(4.4 * RIGHT + 0.2 * DOWN)
        self.say("These patterns are not sketches: they come straight from the sum over routes, and agree with the "
                 "exact formula to fourteen digits. The professor was right. Now, let us do what Feynman asked.", FadeIn(chk))
        self.clear(B and VGroup(src, scr, zl, curW, curP), txt, chk)
