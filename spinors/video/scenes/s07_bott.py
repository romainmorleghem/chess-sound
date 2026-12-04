"""s07 · Toutes les dimensions, vite : table Clₙ,₀ / Cl₀,ₙ (n = 0..8) calculée par les règles de récurrence ; périodicité 8
(Bott) ; N = 2^⌊n/2⌋, N² = 2ⁿ : la taille du spineur est la racine carrée de la dimension. validate.py §s07."""
from sc import (Narrated, np, VGroup, Tex, MathTex, FG, MUTED, VEC, SPIN, RED, GREEN, GOLD, TEAL, UP, DOWN, LEFT,
                RIGHT, ORIGIN, Circle, Dot, Line)
from manim import FadeIn, FadeOut, Write, Create, SurroundingRectangle, LaggedStart, Indicate, Arc, CurvedArrow

COL = ["\\mathbb R", "2\\mathbb R", "M_2(\\mathbb R)", "M_2(\\mathbb C)", "M_2(\\mathbb H)", "2M_2(\\mathbb H)",
       "M_4(\\mathbb H)", "M_8(\\mathbb C)", "M_{16}(\\mathbb R)"]                     # Cl_{n,0}
ROW = ["\\mathbb R", "\\mathbb C", "\\mathbb H", "2\\mathbb H", "M_2(\\mathbb H)", "M_4(\\mathbb C)", "M_8(\\mathbb R)",
       "2M_8(\\mathbb R)", "M_{16}(\\mathbb R)"]                                           # Cl_{0,n}
FIELD = [r"\mathbb R", r"2\mathbb R", r"\mathbb R", r"\mathbb C", r"\mathbb H", r"2\mathbb H", r"\mathbb H", r"\mathbb C"]  # p − q = 0..7


class Bott(Narrated):
    def construct(self):
        self.chapter("7 · Every dimension")
        rules = VGroup(MathTex(r"\mathrm{Cl}_{1,1}\otimes\mathrm{Cl}_{p,q} \simeq \mathrm{Cl}_{p+1,\,q+1}", font_size=32),
                       MathTex(r"\mathrm{Cl}_{2,0}\otimes\mathrm{Cl}_{p,q} \simeq \mathrm{Cl}_{q+2,\,p}", font_size=32),
                       MathTex(r"\mathrm{Cl}_{0,2}\otimes\mathrm{Cl}_{p,q} \simeq \mathrm{Cl}_{q,\,p+2}", font_size=32)
                       ).arrange(DOWN, buff=0.3).move_to(3.6 * RIGHT + 1.6 * UP)
        self.say("What do these algebras look like in every dimension? There is a neat trick: three rules glue a small "
                 "algebra onto a bigger one, two dimensions at a time.", FadeIn(rules), run_time=2.0)
        hdr = VGroup(MathTex("n", font_size=30, color=MUTED), MathTex(r"\mathrm{Cl}_{n,0}", font_size=30, color=MUTED),
                     MathTex(r"\mathrm{Cl}_{0,n}", font_size=30, color=MUTED))
        xs = [-6.0, -4.3, -1.9]
        y0, dy = 2.75, 0.6
        for h, x in zip(hdr, xs):
            h.move_to(np.array([x, y0, 0]))
        table = VGroup()
        for n in range(9):
            r = VGroup(MathTex(str(n), font_size=30, color=MUTED), MathTex(COL[n], font_size=30), MathTex(ROW[n], font_size=30))
            for m, x in zip(r, xs):
                m.move_to(np.array([x, y0 - dy * (n + 1), 0]))
            table.add(r)
        self.say("Starting from the real numbers, they build the whole table. Real numbers, complex numbers, "
                 "quaternions, and matrices of those.", FadeIn(hdr),
                 LaggedStart(*[FadeIn(r) for r in table], lag_ratio=0.25), run_time=4.0)
        bot = SurroundingRectangle(VGroup(table[8][1], table[8][2]), color=GOLD, buff=0.1)
        top = SurroundingRectangle(VGroup(table[0][1], table[0][2]), color=GOLD, buff=0.1)
        self.say("And look at dimension eight. Both columns give sixteen by sixteen real matrices: the same as dimension "
                 "zero, just bigger.", Create(top), Create(bot))
        bott = MathTex(r"\mathrm{Cl}_{p+8,\,q} \simeq \mathrm{Cl}_{p,q}\otimes M_{16}(\mathbb R)", font_size=36, color=GOLD
                       ).move_to(3.6 * RIGHT + 1.6 * DOWN)
        self.say("From there, everything repeats with period eight. This is Bott periodicity, one of the deepest "
                 "patterns in mathematics, hiding in a table of matrices.", FadeIn(bott))
        self.play(FadeOut(rules), run_time=0.5)

        # horloge de Bott
        Cc, Rc = 3.6 * RIGHT + 1.45 * UP, 1.45
        ring = Circle(radius=Rc, color=MUTED, stroke_width=2).move_to(Cc)
        hours = VGroup()
        for k in range(8):
            a = np.pi / 2 - 2 * np.pi * k / 8
            p = Cc + Rc * np.array([np.cos(a), np.sin(a), 0])
            hours.add(VGroup(Dot(p, radius=0.05, color=MUTED),
                             MathTex(FIELD[k], font_size=32, color=SPIN).move_to(Cc + (Rc + 0.38) * np.array([np.cos(a), np.sin(a), 0]))))
        clab = Tex(r"$(p - q) \bmod 8$", font_size=28, color=MUTED).move_to(Cc)
        self.say("The kind of numbers involved, real, complex or quaternion, depends only on p minus q, modulo eight. "
                 "A clock with eight hours.", Create(ring), FadeIn(hours, lag_ratio=0.2), FadeIn(clab), run_time=2.5)
        self.clear(hdr, table, top, bot, bott, ring, hours, clab, hold=0.6)

        # racine de la dimension
        t = Tex(r"$\mathrm{Cl}_n$ acts as $N \times N$ matrices on spinors with $N$ components", font_size=34).move_to(2.7 * UP)
        self.say("One last square root. In every dimension, Clifford's algebra acts as square matrices, N by N, on "
                 "spinors with N components.", FadeIn(t))
        ns = list(range(2, 11))
        grid = VGroup()
        for i, n in enumerate(ns):
            col = VGroup(MathTex(str(n), font_size=32, color=MUTED), MathTex(f"2^{{{n}}}", font_size=32, color=GOLD),
                         MathTex(str(2 ** (n // 2)), font_size=34, color=SPIN)).arrange(DOWN, buff=0.4)
            grid.add(col)
        grid.arrange(RIGHT, buff=0.55).move_to(0.6 * UP + 0.6 * RIGHT)
        heads = VGroup(Tex(r"dimension $n$", font_size=28, color=MUTED), Tex(r"$\dim \mathrm{Cl}_n$", font_size=28, color=GOLD),
                       Tex(r"spinor $N$", font_size=28, color=SPIN))
        for h, m in zip(heads, grid[0]):
            h.next_to(grid, LEFT, buff=0.4).set_y(m.get_y())
        self.say("The algebra has two to the n dimensions. The spinor has two to the n over two components, rounded "
                 "down.", FadeIn(heads), FadeIn(grid, lag_ratio=0.1), run_time=2.0)
        eq = MathTex(r"N^2 = 2^n", r"\quad\Longrightarrow\quad", r"N = \sqrt{\dim \mathrm{Cl}_n}", font_size=48).move_to(1.6 * DOWN)
        eq[2].set_color(SPIN)
        note = Tex(r"(complex components, complex dimension)", font_size=24, color=MUTED).next_to(grid, DOWN, buff=0.25)
        self.add(note)
        self.say("In even dimensions, N squared is exactly two to the n: N by N matrices fill the whole algebra. So the "
                 "number of components of a spinor is the square root of the size of the algebra.", Write(eq), run_time=2.5)
        fin = Tex(r"even the size of a spinor is a square root", font_size=36, color=SPIN).move_to(2.8 * DOWN)
        self.say("Even the size of a spinor is a square root.", FadeIn(fin))
        self.clear(t, grid, heads, note, eq, fin, self.chapter_tag, hold=0.6)
        self.chapter_tag = None
