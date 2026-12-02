"""s04 · Les espions : un espion à une fente (curseur de netteté γ) ; des espions à certaines fentes (groupes de
flèches) ; à certaines plaques ; à toutes les plaques (plus aucune interférence). Règle : on additionne les flèches des
trajets que les espions ne distinguent pas, et les probabilités entre groupes. Calcul exact (pisim.spy_intensity)."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                PURPLE, UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, box)
from boards import Board, slits, chain, eye
from pisim import spy_intensity, one_wall_exact
from manim import (FadeIn, FadeOut, Create, Write, ReplacementTransform, LaggedStart, ValueTracker, always_redraw,
                   linear, smooth, DecimalNumber, SurroundingRectangle, Arrow)


class Spies(Narrated):
    def speak_during(self, text, *anims, extra=0.0, rate_func=smooth):
        d = self.voice(text)
        self.play(*anims, run_time=d + GAP + extra, rate_func=rate_func)

    def construct(self):
        self.chapter("4 · Spies")
        PROF, FEYN = "bm_george", "am_michael"
        X = np.linspace(-4.5, 4.5, 361)
        B = Board(z1=11.0, xr=4.5, center=3.2 * LEFT + 0.3 * DOWN, width=6.6, height=5.4)
        h2 = slits(2, 0.4, 1.6)
        src, scr, W = B.source(), B.screen(), B.wall(5.0, h2)
        A1 = one_wall_exact([h2[0]], 5, 6, X); A2 = one_wall_exact([h2[1]], 5, 6, X)
        I0, Ii = abs(A1) ** 2 + abs(A2) ** 2, 2 * np.real(A1 * np.conj(A2))
        nrm = (I0 + Ii).max()
        g = ValueTracker(1.0)
        pat = always_redraw(lambda: B.pattern(X, (I0 + g.get_value() * Ii) / nrm, scale=1.3))
        spy = eye(B.p(5.0, 0.8) + 0.55 * RIGHT)
        self.say_as(FEYN, "Professor, what if I put a little spy behind the top slit, to see which way the electron "
                          "goes?", FadeIn(src), Create(scr), Create(W), FadeIn(pat))
        self.play(FadeIn(spy, scale=1.5), run_time=0.8)
        self.say("Good question. A spy is anything that keeps a trace of the passage: a photon bouncing off the "
                 "electron, an atom that gets nudged. Let us give the spy a sharpness, from completely blind to perfect.")
        sl = Line(LEFT * 1.5, RIGHT * 1.5, color=MUTED, stroke_width=3).move_to(4.3 * RIGHT + 2.0 * UP)
        knob = always_redraw(lambda: Dot(sl.point_from_proportion(1 - g.get_value()), radius=0.1, color=GOLD))
        lbl = VGroup(Tex("blind", font_size=24, color=MUTED).next_to(sl, LEFT, buff=0.2),
                     Tex("perfect", font_size=24, color=MUTED).next_to(sl, RIGHT, buff=0.2),
                     Tex("spy sharpness", font_size=28).next_to(sl, UP, buff=0.25))
        form = MathTex(r"P = |A_1|^2 + |A_2|^2 + 2\,\gamma\,\mathrm{Re}(A_1 A_2^{*})", font_size=32).move_to(4.3 * RIGHT + 0.6 * UP)
        gam = VGroup(MathTex(r"\gamma =", font_size=30), DecimalNumber(1.0, num_decimal_places=2, font_size=30, color=GOLD)
                     ).arrange(RIGHT, buff=0.1).next_to(form, DOWN, buff=0.25)
        gam[1].add_updater(lambda m: m.set_value(g.get_value()))
        self.say("With a blind spy, nothing changes: the two arrows add, and we get fringes.", FadeIn(sl), FadeIn(knob),
                 FadeIn(lbl), Write(form), FadeIn(gam))
        self.speak_during("Sharpen the spy. The fringes fade. The interference term, the cross term between the two "
                          "arrows, is multiplied by gamma: how much the spy's two possible records overlap.",
                          g.animate.set_value(0.0), extra=1.0)
        rule = VGroup(Tex(r"add the \emph{arrows} of routes", font_size=28, color=GOLD),
                      Tex(r"the spies cannot tell apart,", font_size=28, color=GOLD),
                      Tex(r"add the \emph{probabilities} of the others", font_size=28, color=GOLD)).arrange(DOWN, buff=0.12)
        rule.move_to(4.2 * RIGHT + 1.4 * DOWN)
        self.say("With a perfect spy, the two routes lead to different worlds: one where the spy saw the electron, one "
                 "where it did not. Arrows ending in different worlds never add. Only their probabilities do.",
                 Write(rule), run_time=2.5)
        self.say("That is the whole rule. Add the arrows of routes the spies cannot tell apart; add the probabilities "
                 "of routes they can.")
        gam[1].clear_updaters(); pat.clear_updaters(); knob.clear_updaters()
        self.play(FadeOut(VGroup(sl, knob, lbl, form, gam, spy)), run_time=0.7)

        # ---------------- quatre fentes, espions à deux d'entre elles
        h4 = slits(4, 0.4, 1.6)
        W4 = B.wall(5.0, h4)
        I4p, *_ = spy_intensity([h4], [5.0], 11.0, X, {}, 1.0)
        I4s, *_ = spy_intensity([h4], [5.0], 11.0, X, {0: {0, 2}}, 0.0)
        mx = I4p.max()
        P4 = B.pattern(X, I4p / mx, scale=1.3)
        eyes = VGroup(*[eye(B.p(5.0, np.mean(h4[j])) + 0.55 * RIGHT, c) for j, c in ((0, RED), (2, BLUE))])
        self.say("Four slits now, and two spies, on the first and third slits.", ReplacementTransform(W, W4),
                 ReplacementTransform(pat, P4), FadeIn(eyes))
        grp = VGroup(Tex(r"spy 1 saw it: route 1 alone", font_size=26, color=RED),
                     Tex(r"spy 3 saw it: route 3 alone", font_size=26, color=BLUE),
                     Tex(r"no spy saw it: routes 2 and 4 together", font_size=26, color=GREEN)).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        grp.move_to(4.1 * RIGHT + 1.6 * UP)
        P4s = B.pattern(X, I4s / mx, scale=1.3)
        self.say("Sort the routes by what the spies report. Spy one saw it: one route. Spy three saw it: another. "
                 "Nobody saw anything: then it went through slit two or slit four, and those two arrows still add.",
                 LaggedStart(*[FadeIn(t) for t in grp], lag_ratio=0.4), ReplacementTransform(P4, P4s), run_time=3.0)
        self.say("So the pattern keeps fringes, but only the wide fringes of slits two and four, sitting on a smooth "
                 "background.")
        self.play(FadeOut(eyes), FadeOut(grp), FadeOut(rule), run_time=0.7)

        # ---------------- trois plaques : espions sur une plaque, puis partout
        ZS = [3.0, 6.0, 9.0]; WL = [slits(3, 0.4, 1.5), slits(4, 0.4, 1.3), slits(5, 0.4, 1.1)]
        B3 = Board(z1=13.0, xr=4.0, center=3.2 * LEFT + 0.3 * DOWN, width=6.6, height=5.4)
        X3 = np.linspace(-4, 4, 321)
        Ws = VGroup(*[B3.wall(z, h) for z, h in zip(ZS, WL)])
        Ip, *_ = spy_intensity(WL, ZS, 13.0, X3, {}, 1.0)
        I1, *_ = spy_intensity(WL, ZS, 13.0, X3, {1: "all"}, 0.0)
        Ia, *_ = spy_intensity(WL, ZS, 13.0, X3, {0: "all", 1: "all", 2: "all"}, 0.0)
        m3 = Ip.max()
        Pp = B3.pattern(X3, Ip / m3, scale=1.3)
        self.play(FadeOut(VGroup(src, scr, W4, P4s)), run_time=0.6)
        src3, scr3 = B3.source(), B3.screen()
        self.say("Back to three plates, sixty routes, and the full interference pattern.", FadeIn(src3), Create(scr3),
                 Create(Ws), Create(Pp))
        cols = [RED, BLUE, GREEN, GOLD]
        rts = VGroup()
        for a in range(3):
            for b in range(4):
                for c in range(5):
                    xs = [0, np.mean(WL[0][a]), np.mean(WL[1][b]), np.mean(WL[2][c]), 0.5]
                    rts.add(B3.route([0] + ZS + [13.0], xs, cols[b], 1.0, 0.5))
        eyes2 = VGroup(*[eye(B3.p(6.0, np.mean(h)) + 0.45 * RIGHT, cols[j], s=0.17) for j, h in enumerate(WL[1])])
        P1 = B3.pattern(X3, I1 / m3, scale=1.3)
        self.say("Now post a spy at every hole of the middle plate. The sixty routes split into four groups, coloured "
                 "by the middle hole the spies saw. Inside a group, arrows still add; between groups, only "
                 "probabilities.", FadeIn(eyes2), FadeIn(rts), ReplacementTransform(Pp, P1), run_time=3.0)
        eyes3 = VGroup(*[eye(B3.p(z, np.mean(h)) + 0.45 * RIGHT, FG, s=0.17) for z, w in ((3.0, WL[0]), (9.0, WL[2])) for h in w])
        Pa = B3.pattern(X3, Ia / m3, scale=1.3)
        self.say("Spies at every hole of every plate: now each route is alone in its group. No two arrows ever add. "
                 "The fringes are gone: the particle took one route, and the spies know which.",
                 FadeIn(eyes3), rts.animate.set_stroke(color=MUTED, opacity=0.35), ReplacementTransform(P1, Pa), run_time=3.0)
        self.say_as(FEYN, "And what if there are spies everywhere along the way, Professor? Even where there are no "
                          "plates at all?")
        self.clear(src3, scr3, Ws, rts, eyes2, eyes3, Pa)
