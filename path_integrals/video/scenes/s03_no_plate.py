"""s03 · Plus de plaque : murs de plus en plus troués → particule libre exacte (écarts calculés) ; plaques ouvertes de
plus en plus nombreuses → zigzags → chemins continus ; Σ(Δx)²/(2ħΔt) → (1/ħ)∫½v²dt = S/ħ : la règle de Feynman."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, box)
from boards import Board, slits, HB, S0
from pisim import walls_amplitude, free_gauss
from manim import (FadeIn, FadeOut, Create, Write, ReplacementTransform, Transform, LaggedStart, DashedLine,
                   SurroundingRectangle, TransformMatchingTex)

ZS = [3.0, 6.0, 9.0]; Z_DET = 13.0; DTS = [3, 3, 3, 4]


class NoPlate(Narrated):
    def construct(self):
        self.chapter("3 · No plate at all")
        B = Board(z1=Z_DET, xr=4.0, center=3.5 * LEFT + 0.3 * DOWN, width=6.8, height=5.4)
        X = np.linspace(-4.0, 4.0, 321); Xv = np.linspace(-8, 8, 801)
        src, scr = B.source(), B.screen()
        free = free_gauss(X, Z_DET, HB, S0); Imax = (abs(free) ** 2).max()
        freev = free_gauss(Xv, Z_DET, HB, S0)
        dash = DashedLine(*[B.p(Z_DET, 0)] * 2)   # placeholder
        fcurve = B.pattern(X, abs(free) ** 2 / Imax, scale=1.3, color=FG, width=2.5)
        fcurve = VGroup(*[B.pattern(X[i:i + 6], (abs(free) ** 2 / Imax)[i:i + 6], scale=1.3, color=FG, width=2.5)
                          for i in range(0, len(X) - 5, 12)])
        stages = []
        for f in (0.5, 0.75, 0.9, 0.97, 0.99):
            wall = slits(96, 0.25 * f, 0.25)
            A = walls_amplitude([wall] * 3, DTS, Xv, HB, S0, dens=60)
            err = np.sqrt(np.sum(abs(A - freev) ** 2) / np.sum(abs(freev) ** 2))
            Ai = np.interp(X, Xv, A.real) + 1j * np.interp(X, Xv, A.imag)
            stages.append((f, wall, abs(Ai) ** 2 / Imax, err))
        lw = Tex(r"white dashes: free particle, exact formula", font_size=24, color=MUTED).move_to(4.4 * RIGHT + 2.9 * DOWN)

        def walls_mob(wall):
            return VGroup(*[B.wall(z, [h for h in wall if -4 < h[0] < 4], width=5) for z in ZS])

        f, wall, I, err = stages[0]
        W = walls_mob(wall); P = B.pattern(X, I, scale=1.3)
        info = VGroup(Tex(rf"open fraction: {f:.2f}", font_size=32),
                      Tex(rf"routes: $96^3 \approx 900\,000$", font_size=30, color=MUTED),
                      Tex(rf"difference from free particle: {100 * err:.0f}\%", font_size=30, color=GOLD)
                      ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(4.4 * RIGHT + 1.2 * UP)
        self.say("Now, keep drilling. Three plates, each with ninety-six narrow holes: about nine hundred thousand "
                 "routes. The computer adds all their arrows.", FadeIn(src), Create(scr), Create(W), Create(P), FadeIn(info))
        self.say("The white dashes are what we expect with no plates at all: a free particle, spreading out, from the "
                 "exact formula.", Create(fcurve), FadeIn(lw))
        for f, wall, I, err in stages[1:]:
            Wn = walls_mob(wall); Pn = B.pattern(X, I, scale=1.3)
            inf = VGroup(Tex(rf"open fraction: {f:.2f}", font_size=32),
                         Tex(rf"routes: $96^3 \approx 900\,000$", font_size=30, color=MUTED),
                         Tex(rf"difference from free particle: {100 * err:.1f}\%" if err < 0.1 else
                             rf"difference from free particle: {100 * err:.0f}\%", font_size=30, color=GOLD)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(info)
            self.play(ReplacementTransform(W, Wn), ReplacementTransform(P, Pn), ReplacementTransform(info, inf), run_time=1.6)
            self.wait(0.4)
            W, P, info = Wn, Pn, inf
        self.say("As the holes widen, the fringes melt, and the pattern climbs onto the free particle. With ninety-nine "
                 "percent of each plate open, the difference is down to three and a half percent, and it vanishes when the plates "
                 "are gone.")
        self.say("So a free particle, with nothing in its way, is indeed summing over every way through every plate "
                 "that is not there.")
        self.play(FadeOut(W), FadeOut(P), FadeOut(info), FadeOut(lw), FadeOut(fcurve), run_time=0.8)

        # ---------------- plaques ouvertes de plus en plus nombreuses → chemins continus
        rng = np.random.default_rng(11)
        nf = 96; tz = np.linspace(0, Z_DET, nf + 1)
        bb = np.concatenate([[0], np.cumsum(rng.normal(size=nf) * np.sqrt(Z_DET / nf) * 0.55)])
        bb = bb - bb[-1] * tz / Z_DET + 0.6 * tz / Z_DET                           # pont brownien vers x = 0.6
        cur_lines, cur_path = VGroup(), None
        txt = None
        for n in (3, 6, 12, 24, 48, 96):
            idx = np.round(np.linspace(0, nf, n + 1)).astype(int)
            lines = VGroup(*[DashedLine(B.p(tz[i], -4), B.p(tz[i], 4), color=MUTED, stroke_width=1.2, dash_length=0.08)
                             for i in idx[1:-1]])
            path = B.route(tz[idx], np.clip(bb[idx], -4, 4), GOLD, 3)
            t_ = Tex(rf"{n - 1} open plates", font_size=32).move_to(4.4 * RIGHT + 1.6 * UP)
            if cur_path is None:
                self.say("Now go the other way. A fully open plate only says one thing: at this instant, the particle "
                         "is somewhere. Put in more and more open plates.", Create(lines), Create(path), FadeIn(t_))
            else:
                self.play(ReplacementTransform(cur_lines, lines), ReplacementTransform(cur_path, path),
                          ReplacementTransform(txt, t_), run_time=1.1)
            cur_lines, cur_path, txt = lines, path, t_
        self.say("A route becomes a zigzag through more and more points, and in the limit, any path at all, smooth or "
                 "wild. The sum over routes becomes a sum over all paths.")
        paths = VGroup()
        tsm = np.linspace(0, Z_DET, 120)
        for _ in range(22):
            y = sum(rng.normal() * 1.4 / k * np.sin(np.pi * k * tsm / Z_DET) for k in range(1, 9))
            paths.add(B.route(tsm, np.clip(y + 0.6 * tsm / Z_DET, -4, 4), TEAL, 1.2, 0.6))
        self.play(FadeOut(cur_lines), FadeIn(paths), run_time=1.5)

        # ---------------- la phase devient l'action
        self.play(FadeOut(txt), run_time=0.4)
        e1 = MathTex(r"\text{turn} = \sum_{\text{legs}} \frac{(\Delta x)^2}{2\hbar\,\Delta t}", font_size=38)
        e2 = MathTex(r"= \frac{1}{\hbar}\sum_{\text{legs}} \frac12\Big(\frac{\Delta x}{\Delta t}\Big)^2 \Delta t", font_size=38)
        e3 = MathTex(r"\longrightarrow\ \frac{1}{\hbar}\int \tfrac12\, v^2\, dt", font_size=38)
        e4 = MathTex(r"= \frac{S}{\hbar}", font_size=44, color=GOLD)
        eqs = VGroup(e1, e2, e3, e4).arrange(DOWN, aligned_edge=LEFT, buff=0.25).scale(0.9).move_to(3.8 * RIGHT + 1.1 * UP)
        self.say("Now remember the turning rule. Along a route, the arrow turns by the sum, over the legs, of delta x "
                 "squared over two h-bar delta t.", Write(e1))
        self.say("Rewrite it: one over h-bar, times the sum of one half, velocity squared, times the duration of each leg.",
                 Write(e2))
        self.say("When the legs become infinitely short, this is an integral: one over h-bar, times the integral of one "
                 "half v squared, d t. Physicists have a name for it: the action of the path, S.", Write(e3), Write(e4))
        rule = VGroup(Tex(r"Feynman's rule", font_size=34, color=GOLD),
                      MathTex(r"\text{amplitude} = \sum_{\text{all paths}} e^{\,iS[\text{path}]/\hbar}", font_size=40)
                      ).arrange(DOWN, buff=0.25).move_to(4.0 * RIGHT + 2.4 * DOWN)
        frame = SurroundingRectangle(rule, color=GOLD, buff=0.2)
        self.say("Nobody postulated anything. Drilling holes, we found Feynman's rule: the amplitude is the sum over "
                 "all paths of e to the i S over h-bar.", FadeIn(rule), Create(frame))
        tease = Tex(r"with a force: $S = \int \big(\tfrac12 m v^2 - V\big)\,dt$", font_size=30, color=MUTED)
        tease.move_to(3.8 * RIGHT + 1.6 * UP)
        self.play(FadeOut(VGroup(e1, e2, e3, e4)), run_time=0.8)
        self.say("For a free particle, the action is just the kinetic energy added up along the path; with a force, it "
                 "simply gets one more term. But the student was not done asking questions.", FadeIn(tease))
        self.clear(src, scr, cur_path, paths, rule, frame, tease)
