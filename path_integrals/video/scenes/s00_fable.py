"""s00 · La fable (racontée par A. Zee, mise en scène avec Feynman, présentée comme inventée) : 2 fentes → 3 → 4 →
2e, 3e plaque → « et s'il y a tant de trous qu'il ne reste plus de plaque ? ». Figures d'intensité exactes."""
from pc import (Narrated, np, VGroup, Dot, Line, VMobject, Tex, MathTex, FG, MUTED, GOLD, RED, GREEN, TEAL, BLUE,
                UP, DOWN, LEFT, RIGHT, ORIGIN, GAP)
from boards import Board, intensity, slits
from manim import (FadeIn, FadeOut, Create, Write, Transform, ReplacementTransform, LaggedStart, RoundedRectangle,
                   Uncreate)

PROF, FEYN = "bm_george", "am_michael"
Z_DET = 12.0


class Fable(Narrated):
    def line(self, who, text, *anims, **kw):
        name, col, voice = ("Professor", MUTED, PROF) if who == "P" else ("Feynman", GOLD, FEYN)
        sub = VGroup(Tex(name + ":", font_size=30, color=col), Tex(text, font_size=30)).arrange(RIGHT, buff=0.2, aligned_edge=UP)
        if sub.width > 12.6:
            sub.scale_to_fit_width(12.6)
        sub.move_to(3.05 * DOWN)
        self.add(sub)
        self.say_as(voice, text, *anims, **kw)
        self.remove(sub)

    def construct(self):
        # ---------------- avertissement honnête
        note = VGroup(Tex(r"This story never happened.", font_size=44),
                      Tex(r"It is a fable told by the physicist Tony Zee.", font_size=34, color=MUTED),
                      Tex(r"We gave the student a famous name.", font_size=34, color=MUTED)).arrange(DOWN, buff=0.35)
        self.say("This story never happened. It is a fable told by the physicist Tony Zee. We just gave the student a "
                 "famous name.", FadeIn(note), run_time=2.0)
        self.play(FadeOut(note), run_time=0.7)

        # ---------------- tableau noir
        B = Board(z1=Z_DET, xr=4.5, center=0.45 * UP + 0.6 * LEFT, width=9.0, height=4.6)
        frame = RoundedRectangle(corner_radius=0.2, width=12.6, height=5.6, stroke_color=MUTED, stroke_width=2).move_to(0.45 * UP)
        X = np.linspace(-4.5, 4.5, 500)
        src, scr = B.source(), B.screen()

        def config(walls, zs):
            I, _ = intensity(walls, zs, X, Z_DET)
            return VGroup(*[B.wall(z, h) for z, h in zip(zs, walls)]), B.pattern(X, I, scale=1.5)

        w2 = [slits(2, 0.4, 1.6)]
        W, P = config(w2, [5.0])
        routes = VGroup(*[B.route([0, 5, Z_DET], [0, c, 0.4], TEAL, 2) for c in (-0.8, 0.8)])
        self.play(Create(frame), FadeIn(src), Create(scr), run_time=1.2)
        self.line("P", "And so the electron goes through both slits at once. The two amplitudes add up, and they "
                       "interfere.", Create(W), Create(routes), Create(P), run_time=2.5)
        self.line("F", "Professor, what if we drill a third hole?")
        W3, P3 = config([slits(3, 0.4, 1.6)], [5.0])
        r3 = VGroup(*[B.route([0, 5, Z_DET], [0, c, 0.4], TEAL, 2) for c in (-1.6, 0, 1.6)])
        self.line("P", "Then it goes through all three, and you add three amplitudes.",
                  ReplacementTransform(W, W3), ReplacementTransform(P, P3), ReplacementTransform(routes, r3))
        W4, P4 = config([slits(4, 0.4, 1.6)], [5.0])
        r4 = VGroup(*[B.route([0, 5, Z_DET], [0, c, 0.4], TEAL, 2) for c in (-2.4, -0.8, 0.8, 2.4)])
        self.line("F", "And a fourth?", ReplacementTransform(W3, W4), ReplacementTransform(P3, P4), ReplacementTransform(r3, r4))
        self.line("P", "Four amplitudes. Obviously.")

        # deuxième plaque
        walls2 = [slits(4, 0.4, 1.6), slits(3, 0.4, 1.8)]
        W5, P5 = config(walls2, [4.0, 8.0])
        r5 = VGroup(*[B.route([0, 4, 8, Z_DET], [0, a, b, 0.4], TEAL, 1.5, 0.8)
                      for a in (-2.4, -0.8, 0.8, 2.4) for b in (-1.8, 0, 1.8)])
        self.line("F", "And if I put a second plate behind the first one, with holes in it too?",
                  ReplacementTransform(W4, W5), ReplacementTransform(P4, P5), ReplacementTransform(r4, r5), run_time=2.0)
        self.line("P", "Then you add up every way of going through a hole in the first plate, and then through a hole "
                       "in the second. Twelve amplitudes.")
        walls3 = [slits(3, 0.4, 1.8), slits(4, 0.4, 1.6), slits(5, 0.4, 1.3)]
        W6, P6 = config(walls3, [3.0, 6.0, 9.0])
        r6 = VGroup(*[B.route([0, 3, 6, 9, Z_DET], [0, a, b, c, 0.4], TEAL, 1.0, 0.6)
                      for a in (-1.8, 0, 1.8) for b in (-2.4, -0.8, 0.8, 2.4) for c in (-2.6, -1.3, 0, 1.3, 2.6)])
        self.line("F", "And a third plate?", ReplacementTransform(W5, W6), ReplacementTransform(P5, P6),
                  ReplacementTransform(r5, r6), run_time=2.0)
        self.line("P", "Sixty amplitudes. Is there a point to all this, Mister Feynman?")

        # plus de trous… plus de plaque
        rng = np.random.default_rng(3)
        stages = []
        for n, f in ((8, 0.5), (16, 0.7), (32, 0.85), (64, 0.95)):
            pitch = 9.0 / n
            stages.append([slits(n, pitch * f, pitch)] * 3)
        self.line("F", "Well. What if we drill so many holes, that there is no plate left at all?")
        self.play(FadeOut(r6), run_time=0.6)
        cur_W, cur_P = W6, P6
        for walls in stages:
            Wn, Pn = config(walls, [3.0, 6.0, 9.0])
            self.play(ReplacementTransform(cur_W, Wn), ReplacementTransform(cur_P, Pn), run_time=0.9)
            cur_W, cur_P = Wn, Pn
        from pisim import free_gauss
        If = abs(free_gauss(X, Z_DET, 0.1, 0.1)) ** 2
        Pf = B.pattern(X, If / If.max(), scale=1.5)
        ts = np.linspace(0, Z_DET, 120)
        paths = VGroup()
        for _ in range(26):
            y = sum(rng.normal() * 1.6 / k * np.sin(np.pi * k * ts / Z_DET) for k in range(1, 8))
            paths.add(B.route(ts, y + 0.4 * ts / Z_DET, TEAL, 1.2, 0.7))
        self.play(FadeOut(cur_W), ReplacementTransform(cur_P, Pf), run_time=1.5)
        self.say("Silence in the classroom. Because the answer is strange. With no plate at all, the particle travels "
                 "through empty space, and yet it must still be adding up every possible way of getting from here to "
                 "there. Every path.", LaggedStart(*[Create(p) for p in paths], lag_ratio=0.08), run_time=4.0)
        self.say("That is the path integral. In this video we will do exactly what the student asked, on a computer: "
                 "drill holes, add plates, and watch empty space appear.")
        title = VGroup(Tex(r"No plate at all", font_size=72, color=GOLD),
                       Tex(r"the path integral, one hole at a time", font_size=38, color=FG)).arrange(DOWN, buff=0.35)
        self.play(FadeOut(VGroup(frame, src, scr, Pf, paths)), run_time=1.0)
        self.play(Write(title), run_time=1.6)
        self.wait(2.0)
        self.play(FadeOut(title), run_time=0.8)
