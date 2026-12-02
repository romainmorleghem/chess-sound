"""s02 · Le tube de Feynman : chaque chemin porte une flèche e^{iS/ħ} ; mises bout à bout pour une famille de chemins,
elles dessinent une spirale de Cornu ; seuls les chemins du tube (1re zone de Fresnel) comptent ; ħ → 0 resserre le tube
sur le chemin de Newton. Puis tous les chemins (couleur = phase), et la somme exacte à N pas → propagateur exact."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                UP, DOWN, LEFT, RIGHT, ORIGIN, GAP, plain_axes, to_scene, curve, box)
from pisim import ho_action, classical_path_ho, tube_halfwidth, tube_paths, trotter_K, mehler_K
from manim import (FadeIn, FadeOut, Create, Write, ValueTracker, always_redraw, linear, smooth, DecimalNumber, Arrow,
                   Polygon, LaggedStart, interpolate_color, Indicate, Transform)

XA, XB, T, NT = -1.0, 0.5, 2.0, 64
TS = np.linspace(0, T, NT + 1)
XC = classical_path_ho(XA, XB, T, TS)
MODE = np.sin(np.pi * TS / T)
S_CL = ho_action(XC, T)
A_MAX = 1.4


def phase(a, hb):
    """ΔS/ħ du chemin x_cl + a·sin(πt/T) (exact pour l'oscillateur, discrétisé finement)."""
    a = np.atleast_1d(a)
    return (ho_action(XC + a[:, None] * MODE, T) - S_CL) / hb


class Tube(Narrated):
    def speak_during(self, text, *anims, extra=0.0, rate_func=smooth):
        d = self.voice(text)
        self.play(*anims, run_time=d + GAP + extra, rate_func=rate_func)

    def construct(self):
        self.chapter("2 · The tube")
        # ---------------- panneau gauche : chemins de A à B
        ax, lab = plain_axes((0, T), (-2.2, 2.2), 5.7, 4.6, "t", "x")
        ax.move_to(3.3 * LEFT + 0.45 * DOWN)
        lab[0].next_to(ax.x_axis, RIGHT, buff=0.1).shift(0 * UP); lab[1].next_to(ax.y_axis, UP, buff=0.1)
        ax.x_axis.move_to(ax.c2p(T / 2, -2.2))                      # axe du temps en bas
        lab[0].next_to(ax.c2p(T, -2.2), RIGHT, buff=0.12)
        A = Dot(ax.c2p(0, XA), radius=0.09, color=FG).set_z_index(5)
        B = Dot(ax.c2p(T, XB), radius=0.09, color=FG).set_z_index(5)
        lA = Tex("A", font_size=34).next_to(A, LEFT, buff=0.15); lB = Tex("B", font_size=34).next_to(B, RIGHT, buff=0.15)
        cl = curve(ax, TS, XC, GOLD, width=5).set_z_index(4)
        q = Tex(r"amplitude to go from A to B?", font_size=34).move_to(3.6 * RIGHT + 2.6 * UP)
        self.say("Here is the basic question of quantum mechanics. A particle on a spring sits at A. What is the amplitude "
                 "to find it at B, a little later?", Create(ax), FadeIn(lab), FadeIn(A, lA, B, lB), Write(q))
        self.say("Newton would answer with a single path, the classical one, in gold.", Create(cl))
        rng = np.random.default_rng(5)
        some = VGroup(*[curve(ax, TS, XC + MODE * (rng.normal() * 0.8) + np.sin(2 * np.pi * TS / T) * rng.normal() * 0.4
                              + np.sin(3 * np.pi * TS / T) * rng.normal() * 0.2, MUTED, width=1.6, opacity=0.8) for _ in range(14)])
        self.say("Feynman's answer is stranger. Take every path from A to B: not only Newton's, all of them, however "
                 "absurd.", LaggedStart(*[Create(c) for c in some], lag_ratio=0.12), run_time=3.0)

        # ---------------- une flèche par chemin
        rule = VGroup(Tex(r"each path $\to$ an arrow", font_size=32),
                      MathTex(r"e^{\,iS[\text{path}]/\hbar}", font_size=40, color=GOLD),
                      Tex(r"amplitude $=$ sum of all the arrows", font_size=32)).arrange(DOWN, buff=0.25)
        rule.move_to(3.6 * RIGHT + 1.2 * UP)
        self.play(FadeOut(q), run_time=0.5)
        self.say("Each path gets an arrow, all of the same length. The direction of the arrow is the action of the path, "
                 "S, counted in units of h-bar. The amplitude is the sum of all these arrows.", Write(rule), run_time=3.0)
        self.play(FadeOut(some), run_time=0.6)
        hb0 = 0.1
        avals = (-0.9, -0.45, 0.0, 0.45, 0.9)
        cols = (BLUE, TEAL, GOLD, GREEN, RED)
        fam = VGroup(*[curve(ax, TS, XC + a * MODE, c, width=3 if a else 5) for a, c in zip(avals, cols)])
        arrows = VGroup()
        for k, (a, c) in enumerate(zip(avals, cols)):
            ph = phase(a, hb0)[0]
            o = np.array([2.3 + 0.95 * k, -1.7, 0])
            arrows.add(VGroup(Arrow(o, o + 0.8 * np.array([np.cos(ph), np.sin(ph), 0]), buff=0, color=c,
                                    stroke_width=5, max_tip_length_to_length_ratio=0.3),
                              Dot(o, radius=0.04, color=c)))
        note = Tex(r"angles measured from the gold arrow", font_size=24, color=MUTED).move_to(4.2 * RIGHT + 2.9 * DOWN)
        self.say("Here are five paths, bent more and more away from Newton's, each with its arrow. The gold path's arrow "
                 "points to the right; the others are turned by their extra action.",
                 FadeIn(VGroup(*[fam[i] for i in (0, 1, 3, 4)])), FadeIn(arrows), FadeIn(note), run_time=2.5)
        self.say("Close to the gold path, the arrows barely turn. Far from it, they spin a lot: a small change of path "
                 "changes the action by much more than h-bar.")
        self.play(FadeOut(VGroup(*[fam[i] for i in (0, 1, 3, 4)])), FadeOut(arrows), FadeOut(note), FadeOut(rule), run_time=0.8)

        # ---------------- spirale de Cornu : la famille x_cl + a sin(πt/T)
        hb = ValueTracker(hb0)
        aa = ValueTracker(-A_MAX)
        NA = 2400
        AG = np.linspace(-A_MAX, A_MAX, NA)
        SC = 4.6                                                  # longueur d'une unité de a dans le plan des flèches
        P0 = np.array([3.7, -0.3, 0])

        def chain_pts(h):
            z = np.concatenate([[0], np.cumsum(np.exp(1j * phase(AG, h)) * (AG[1] - AG[0]))])
            z = z - z[NA // 2]                                    # le chemin classique (a = 0) au centre du panneau
            return P0 + SC * np.stack([z.real, z.imag, 0 * z.real], -1), z

        def spiral():
            pts, z = chain_pts(hb.get_value())
            n = int(np.clip(np.searchsorted(AG, aa.get_value()), 1, NA))
            g = VGroup()
            m = VMobject(stroke_color=FG, stroke_width=2.5); m.set_points_as_corners(pts[:n + 1]); g.add(m)
            # zone dorée : |ΔS| < πħ
            ap = np.sqrt(np.pi / (phase(1.0, 1.0)[0]))            # a_π pour ħ = 1, puis × √ħ
            ap *= np.sqrt(hb.get_value())
            i0, i1 = np.searchsorted(AG, -ap), np.searchsorted(AG, ap)
            i1 = min(i1, n)
            if i1 > i0:
                gm = VMobject(stroke_color=GOLD, stroke_width=6); gm.set_points_as_corners(pts[i0:i1 + 1]); g.add(gm)
            g.add(Dot(pts[n], radius=0.06, color=TEAL))
            return g

        cur = always_redraw(lambda: curve(ax, TS, XC + aa.get_value() * MODE, TEAL, width=3.5).set_z_index(3))
        spi = always_redraw(spiral)
        frame_r = box(6.4, 5.0, P0 + 0.1 * DOWN, color=MUTED, width=1)
        ttl = Tex(r"the arrows, head to tail", font_size=30, color=MUTED).next_to(frame_r, UP, buff=0.12)
        self.say("Now take a whole family of paths, from bent far down to bent far up, and add their arrows head to tail, "
                 "one after the other.", FadeIn(frame_r), FadeIn(ttl), FadeIn(cur), FadeIn(spi))
        self.speak_during("Far from the classical path, neighbouring arrows point every which way: they curl into a tight "
                          "spiral, going round and round, and add up to almost nothing. Near the classical path, the "
                          "action hardly changes: the arrows line up, and the sum makes real progress.",
                          aa.animate.set_value(A_MAX), rate_func=linear)

        def band():
            ap = np.sqrt(np.pi * hb.get_value() / phase(1.0, 1.0)[0])
            up = to_scene(ax, TS, XC + ap * MODE); dn = to_scene(ax, TS, XC - ap * MODE)
            return Polygon(*up, *dn[::-1], stroke_width=0, fill_color=GOLD, fill_opacity=0.28).set_z_index(1)

        tube = always_redraw(band)
        tl = Tex(r"the tube", font_size=30, color=GOLD).move_to(ax.c2p(1.0, 1.7))
        self.play(FadeOut(cur), run_time=0.4)
        self.say("Almost the whole sum comes from the straight, gold part of the chain: the paths whose action is within "
                 "about pi h-bar of the classical one. On the left, they form a tube around Newton's path.",
                 FadeIn(tube), FadeIn(tl))

        # ---------------- curseur ħ
        sl = Line(LEFT * 1.4, RIGHT * 1.4, color=MUTED, stroke_width=3).move_to(3.7 * RIGHT + 2.65 * DOWN)
        knob = always_redraw(lambda: Dot(sl.point_from_proportion(
            float(np.log(hb.get_value() / 0.005) / np.log(0.1 / 0.005))), radius=0.1, color=GOLD))
        hbl = VGroup(MathTex(r"\hbar =", font_size=32), DecimalNumber(hb0, num_decimal_places=3, font_size=32, color=GOLD)
                     ).arrange(RIGHT, buff=0.12).next_to(sl, LEFT, buff=0.3)
        hbl[1].add_updater(lambda m: m.set_value(hb.get_value()))
        self.say("Now turn down h-bar, towards our everyday, classical world.", FadeIn(sl), FadeIn(knob), FadeIn(hbl))
        self.speak_during("The arrows spin faster, the spiral winds tighter, and the tube closes in on Newton's path. Its "
                          "width shrinks like the square root of h-bar.", hb.animate.set_value(0.006), extra=1.0)
        self.say("In the limit, only the classical path survives. The principle of least action is simply what remains "
                 "of the sum over all paths, when h-bar is small.")
        self.speak_during("And back to a quantum h-bar: the tube widens again.", hb.animate.set_value(hb0))
        self.wait(0.5)
        hbl[1].clear_updaters()
        self.play(FadeOut(spi), FadeOut(frame_r), FadeOut(ttl), FadeOut(tube), FadeOut(tl), FadeOut(sl), FadeOut(knob),
                  FadeOut(hbl), run_time=0.8)

        # ---------------- tous les chemins, couleur = phase
        ts2, X2, ph2 = tube_paths(XA, XB, T, NT, 1.0, 170, 0.8, seed=2)        # ph2 = ΔS (ħ = 1)
        hb2 = ValueTracker(0.1)
        order = np.argsort(-abs(ph2))

        def bundle():
            h = hb2.get_value()
            g = VGroup()
            for k in order:
                c = interpolate_color(BLUE, GOLD, 0.5 + 0.5 * np.cos(ph2[k] / h))
                g.add(curve(ax, ts2, X2[k], c, width=1.4, opacity=0.75))
            w = tube_halfwidth(T, TS[1:-1], h)
            g.add(curve(ax, TS[1:-1], XC[1:-1] + w, FG, width=2).set_z_index(4),
                  curve(ax, TS[1:-1], XC[1:-1] - w, FG, width=2).set_z_index(4))
            return g

        bun = always_redraw(bundle)
        leg = VGroup(VGroup(Line(ORIGIN, 0.5 * RIGHT, color=GOLD, stroke_width=5), Tex("in phase with Newton's path", font_size=28)).arrange(RIGHT),
                     VGroup(Line(ORIGIN, 0.5 * RIGHT, color=BLUE, stroke_width=5), Tex("opposite phase", font_size=28)).arrange(RIGHT),
                     VGroup(Line(ORIGIN, 0.5 * RIGHT, color=FG, stroke_width=3), Tex(r"edge of the tube", font_size=28)).arrange(RIGHT)
                     ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to(3.7 * RIGHT + 1.6 * UP)
        wf = MathTex(r"\text{width} \simeq \sqrt{\hbar\,t}", font_size=36).next_to(leg, DOWN, buff=0.5)
        hb2l = VGroup(MathTex(r"\hbar =", font_size=32), DecimalNumber(0.1, num_decimal_places=3, font_size=32, color=GOLD)
                      ).arrange(RIGHT, buff=0.12).next_to(wf, DOWN, buff=0.4)
        hb2l[1].add_updater(lambda m: m.set_value(hb2.get_value()))
        self.say("The same is true with every possible wiggle, not just one family. Here are a hundred and seventy random "
                 "paths, coloured by the direction of their arrow.", FadeIn(bun), FadeIn(leg), run_time=2.5)
        self.say("Gold paths push the sum forward, blue ones push it back. Outside the tube, gold and blue are mixed at "
                 "random, and they cancel.", Write(wf), FadeIn(hb2l))
        self.speak_during("Lower h-bar, and the colours scramble everywhere except in a thinner and thinner tube.",
                          hb2.animate.set_value(0.012), extra=1.0)
        self.wait(0.6)
        hb2l[1].clear_updaters(); bun.clear_updaters()
        self.play(FadeOut(leg), FadeOut(wf), FadeOut(hb2l), run_time=0.6)

        # ---------------- est-ce un vrai calcul ? somme exacte à N pas
        Ns = np.array([4, 8, 16, 32, 64, 128, 256, 512])
        Ke = mehler_K(XB, XA, T, 0.1)
        err = np.array([abs(trotter_K(XB, XA, T, N, 0.1)[0] - Ke) / abs(Ke) for N in Ns])
        ex, _ = plain_axes((0, 3), (-6, 0), 5.0, 3.6)
        ex.move_to(3.8 * RIGHT + 0.3 * DOWN)
        xt = VGroup(*[Tex(str(N), font_size=24, color=MUTED).next_to(ex.c2p(np.log10(N) - np.log10(4) + 0.15, -6), DOWN, buff=0.12)
                      for N in (4, 32, 512)])
        yt = VGroup(*[Tex(t_, font_size=24, color=MUTED).next_to(ex.c2p(0, y), LEFT, buff=0.12)
                      for t_, y in ((r"$10\%$", -1), (r"$10^{-4}$", -4), (r"$10^{-6}$", -6))])
        xl = Tex(r"number of time steps $N$", font_size=28).next_to(xt, DOWN, buff=0.15)
        yl = Tex(r"error on the amplitude", font_size=28).next_to(ex, UP, buff=0.25)
        lx = np.log10(Ns) - np.log10(4) + 0.15
        pts = VGroup(*[Dot(ex.c2p(x_, np.log10(e)), radius=0.07, color=GOLD) for x_, e in zip(lx, err)])
        ln = curve(ex, lx, np.log10(err), GOLD, width=2.5)
        zig = VGroup(*[curve(ax, np.linspace(0, T, 9), np.concatenate([[XA], XC[8:-1:8] + rng.normal(size=7) * 0.5, [XB]]),
                             MUTED, width=1.8) for _ in range(5)])
        self.play(FadeOut(bun), run_time=0.6)
        self.say("Is the sum over all paths a real calculation, or just a picture? Chop time into N small steps. A path is "
                 "then a zigzag, fixed by its N minus one corners.", LaggedStart(*[Create(z) for z in zig], lag_ratio=0.2))
        self.say("For a particle on a spring, the sum over all the zigzags can be done exactly. As N grows, it converges "
                 "to the exact quantum amplitude. With five hundred steps, the error is a few parts in a million.",
                 Create(ex), FadeIn(xt), FadeIn(yt), FadeIn(xl), FadeIn(yl), LaggedStart(*[FadeIn(p) for p in pts], lag_ratio=0.15),
                 Create(ln), run_time=3.5)
        self.say("Keep this picture in mind: the answer is carried by the paths near a classical path, the others cancel. "
                 "But what if there is more than one classical path?")
        self.clear(ax, lab, A, B, lA, lB, cl, zig, ex, xt, yt, xl, yl, pts, ln)
