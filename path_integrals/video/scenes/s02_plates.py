"""s02 · Plus de plaques : 3 trous, puis 3 × 4 = 12 trajets, puis 3 × 4 × 5 = 60 ; une flèche par séquence de trous
(contribution exacte, intégrée sur la largeur des trous) ; chaîne de 60 flèches qui balaie l'écran ; la phase d'un
trajet = somme des phases de ses segments."""
from itertools import product
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, box)
from boards import Board, slits, chain, HB, S0
from pisim import walls_amplitude
from manim import (FadeIn, FadeOut, Create, Write, ReplacementTransform, LaggedStart, ValueTracker, always_redraw,
                   linear, smooth, Arrow)

ZS = [3.0, 6.0, 9.0]; Z_DET = 13.0
WALLS = [slits(3, 0.4, 1.5), slits(4, 0.4, 1.3), slits(5, 0.4, 1.1)]
COLS = [GOLD, TEAL, RED]


class Plates(Narrated):
    def speak_during(self, text, *anims, extra=0.0, rate_func=smooth):
        d = self.voice(text)
        self.play(*anims, run_time=d + GAP + extra, rate_func=rate_func)

    def construct(self):
        self.chapter("2 · More plates")
        B = Board(z1=Z_DET, xr=4.0, center=3.0 * LEFT + 0.3 * DOWN, width=7.0, height=5.4)
        X = np.linspace(-4.0, 4.0, 241)
        src, scr = B.source(), B.screen()

        def data(k):
            walls = WALLS[:k]; dts = list(np.diff([0] + ZS[:k] + [Z_DET]))
            A, parts = walls_amplitude(walls, dts, X, HB, S0, dens=40, per_sequence=True)
            I = abs(A) ** 2
            return dict(A=A, I=I / I.max(), parts=parts, amax=abs(A).max())

        D = {k: data(k) for k in (1, 2, 3)}
        Ws = [B.wall(z, h) for z, h in zip(ZS, WALLS)]
        P0 = np.array([4.5, 0.9, 0])
        Xt = ValueTracker(0.5)
        stage = {"k": 1}

        def ix():
            return int(np.clip(np.searchsorted(X, Xt.get_value()), 0, len(X) - 1))

        def routes():
            k = stage["k"]; x = X[ix()]
            seqs = list(D[k]["parts"].keys())
            op = 1.0 if k == 1 else 0.7 if k == 2 else 0.35
            g = VGroup()
            for s in seqs:
                xs = [0] + [np.mean(WALLS[j][s[j]]) for j in range(k)] + [x]
                g.add(B.route([0] + ZS[:k] + [Z_DET], xs, COLS[s[0]], 1.6, op))
            g.add(Dot(B.p(Z_DET, x), radius=0.08, color=FG).set_z_index(6))
            return g

        def arrows():
            k = stage["k"]; i = ix(); d = D[k]
            seqs = list(d["parts"].keys())
            sc = 2.2 if k == 1 else 2.0 if k == 2 else 2.6
            cs = [d["parts"][s][i] / d["amax"] for s in seqs]
            tot = sum(cs)
            o = P0 - sc * np.array([tot.real, tot.imag, 0]) / 2
            g, end = chain(cs, o, sc, colors=[COLS[s[0]] for s in seqs], width=5 if k < 3 else 3, tip=0.3)
            return VGroup(g, Arrow(o, end, buff=0, color=FG, stroke_width=3, max_tip_length_to_length_ratio=0.12))

        frame = box(4.0, 3.8, P0, color=MUTED, width=1)
        ft = Tex(r"one arrow per route", font_size=26, color=MUTED).next_to(frame, UP, buff=0.1)
        cnt = Tex(r"3 routes", font_size=34).move_to(4.5 * RIGHT + 2.55 * DOWN)
        R, AR = always_redraw(routes), always_redraw(arrows)
        pat = B.pattern(X, D[1]["I"], scale=1.3)
        self.say("Feynman's next question. Start with a single plate, now with three holes: three routes, three "
                 "arrows, and an interference pattern.", FadeIn(src), Create(scr), Create(Ws[0]), FadeIn(R), FadeIn(frame),
                 FadeIn(ft), FadeIn(AR), Create(pat), FadeIn(cnt))

        # 2e plaque
        stage["k"] = 2
        p2 = B.pattern(X, D[2]["I"], scale=1.3)
        c2 = Tex(r"$3 \times 4 = 12$ routes", font_size=34).move_to(cnt)
        self.say("Now a second plate, with four holes. To reach the screen, the particle must cross a hole in the first "
                 "plate, and then a hole in the second. Three times four: twelve routes, twelve arrows.",
                 Create(Ws[1]), ReplacementTransform(pat, p2), ReplacementTransform(cnt, c2))
        stage["k"] = 3
        p3 = B.pattern(X, D[3]["I"], scale=1.3)
        c3 = Tex(r"$3 \times 4 \times 5 = 60$ routes", font_size=34).move_to(cnt)
        self.say("A third plate, with five holes: sixty routes. Between the plates the particle may wander anywhere it "
                 "likes; it only has to pass through the holes.", Create(Ws[2]), ReplacementTransform(p2, p3),
                 ReplacementTransform(c2, c3))
        note = Tex(r"routes drawn through the middle of each hole;\\every point of every hole is counted",
                   font_size=22, color=MUTED).next_to(B.p(Z_DET / 2, -4.0), DOWN, buff=0.35)
        self.say("Each arrow is the whole contribution of one sequence of holes, coloured by the hole taken in the "
                 "first plate. Sixty arrows, head to tail, and their sum.", FadeIn(note))

        # balayage de l'écran
        self.play(FadeOut(p3), Xt.animate.set_value(-4.0), run_time=1.5)
        pat3 = always_redraw(lambda: B.pattern(X, D[3]["I"], scale=1.3, upto=ix()))
        self.add(pat3)
        self.speak_during("Now sweep along the screen. The chain of sixty arrows twists and uncurls. When it stretches "
                          "out, the arrows agree: a bright spot. When it curls up on itself, they cancel: a dark one.",
                          Xt.animate.set_value(4.0), rate_func=linear, extra=4.0)
        self.play(Xt.animate.set_value(1.1), run_time=1.2)

        # phase d'un trajet = somme des phases de ses segments
        R.clear_updaters(); AR.clear_updaters(); pat3.clear_updaters()
        s = (2, 1, 3)
        xs = [0] + [np.mean(WALLS[j][s[j]]) for j in range(3)] + [1.1]
        zz = [0] + ZS + [Z_DET]
        hl = B.route(zz, xs, GOLD, 5).set_z_index(7)
        legs = VGroup(*[MathTex(rf"\frac{{(\Delta x_{k})^2}}{{2\hbar\,\Delta t_{k}}}", font_size=22, color=GOLD)
                        .move_to(B.p((zz[k - 1] + zz[k]) / 2, (xs[k - 1] + xs[k]) / 2) + (0.55 if k % 2 else -0.55) * UP)
                        for k in range(1, 5)])
        rule = VGroup(Tex(r"turn of a route", font_size=30),
                      MathTex(r"= \sum_{\text{legs}} \frac{(\Delta x)^2}{2\hbar\,\Delta t}", font_size=36, color=GOLD)
                      ).arrange(DOWN, buff=0.2).move_to(4.5 * RIGHT + 0.9 * UP)
        self.play(FadeOut(AR), FadeOut(frame), FadeOut(ft), R.animate.set_stroke(opacity=0.15), run_time=0.8)
        self.say("Look at a single route. It is made of straight legs, from plate to plate. On each leg the arrow "
                 "turns by the same rule as before; along the whole route, the turns simply add up.",
                 Create(hl), LaggedStart(*[FadeIn(l) for l in legs], lag_ratio=0.3), Write(rule), run_time=3.0)
        chk = Tex(r"sum of the 60 arrows $=$ exact amplitude", font_size=28, color=GREEN).next_to(c3, UP, buff=0.3)
        self.say("And the sixty arrows together give the exact amplitude: nothing is approximate here. So what happens "
                 "when we keep drilling, until there is no plate left?", FadeIn(chk))
        self.clear(src, scr, VGroup(*Ws), R, hl, legs, rule, c3, chk, note, pat3)
