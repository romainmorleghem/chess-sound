"""s00 · Accroche : un champ, une ride qui voyage (paquet de Klein–Gordon exact), deux rides identiques,
quanta d'énergie, l'énoncé central, un champ par particule, la série et le programme de l'épisode."""
from qc import (Narrated, np, VGroup, Line, Dot, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, card, label, caption, F_EQ, F_TXT, F_NOTE)
from e00 import Packet, FieldLine
from manim import LaggedStart, linear, RoundedRectangle, Indicate


class Hook(Narrated):
    def construct(self):
        F = FieldLine(y=0.3, h=1.3)
        flat = np.zeros_like(F.X)
        base = F.base()
        beads = F.beads(flat, every=10)
        self.during("Imagine that every point of space carries a number. Not a particle sitting there: just a value, "
                    "defined everywhere at once. Physicists call such a thing a field.",
                    Create(base), LaggedStart(*[FadeIn(b, scale=0.5) for b in beads], lag_ratio=0.03))
        self.play(FadeOut(beads), run_time=0.4)

        # ---------- une ride qui voyage
        P = Packet(x0=-4.5, k0=4.0, s=0.7)
        T = ValueTracker(0.0)
        wave = always_redraw(lambda: F.curve(P(F.X, T.get_value())))
        self.add(wave)
        speed = label(rf"speed $\approx {P.v:.2f}\,c$", color=FG).to_edge(DOWN, buff=1.2)
        self.during("Pluck the field in one place, and the disturbance moves away, keeping its shape for a while. "
                    "It carries energy and momentum, it travels slower than light, and seen from far off it looks "
                    "a lot like a particle.", T.animate.set_value(9.5), FadeIn(speed), rate_func=linear)
        self.play(FadeOut(speed), run_time=0.4)
        self.remove(wave)

        # ---------- deux rides identiques
        P1, P2 = Packet(x0=-5.0, k0=4.0, s=0.7), Packet(x0=-1.0, k0=4.0, s=0.7)
        T.set_value(0)
        two = always_redraw(lambda: F.curve(P1(F.X, T.get_value()) + P2(F.X, T.get_value())))
        self.add(two)
        self.during("Pluck it twice, and you get two lumps that are exactly alike. Not because nature copied one "
                    "carefully, but because both are ripples of the very same field.",
                    T.animate.set_value(6.0), rate_func=linear)

        # ---------- le quantum
        lev = VGroup()
        for n in range(4):
            y = -1.2 + 0.8 * n
            lev.add(VGroup(Line([-1.8, y, 0], [1.8, y, 0], color=GOLD if n else MUTED, stroke_width=4),
                           Tex(["no ripple", "1 particle", "2 particles", "3 particles"][n], font_size=F_TXT,
                               color=FG if n else MUTED).next_to([1.8, y, 0], RIGHT, buff=0.3)))
        En = eq(r"E = n\,\hbar\omega", size=F_EQ + 8).next_to(lev, LEFT, buff=1.2)
        VGroup(En, lev).move_to(ORIGIN)
        self.during("Quantum mechanics adds one twist. The energy stored in a ripple of frequency omega cannot take "
                    "any value. It comes in whole packets of h-bar omega.",
                    FadeOut(two), FadeOut(base), LaggedStart(*[FadeIn(l) for l in lev], lag_ratio=0.25), Write(En))
        self.say("One packet is what we call one particle. Two packets, two particles.",
                 Indicate(lev[1], color=GOLD), run_time=1.5)
        self.clear(lev, En, hold=0.3)

        # ---------- l'énoncé central
        big = card(r"Every particle is a quantum ripple", r"of a field that fills all of space and time.",
                   size=44).move_to(0.4 * UP)
        box = keybox(big, buff=0.4)
        self.say("And that is the central idea of this whole series. Every particle is a quantum ripple of a field "
                 "that fills all of space and time.", Write(big), Create(box), run_time=3.0)
        self.clear(big, box, hold=0.6)

        # ---------- un champ par espèce
        names = [("electron field", GOLD, 1.0, 3.0), ("photon field", TEAL, 0.0, 3.0), ("quark field", RED, 1.6, 3.0)]
        rows, packets = VGroup(), []
        for i, (nm, col, m, k0) in enumerate(names):
            Fi = FieldLine(y=2.0 - 2.0 * i, x0=-4.3, x1=6.3, L=13.0, h=0.8)
            rows.add(VGroup(Fi.base(), Tex(nm, font_size=F_NOTE + 4, color=col).next_to([-4.5, Fi.y, 0], LEFT, buff=0.2)))
            packets.append((Fi, Packet(x0=-4.0 + 0.6 * i, k0=k0, s=0.8, m=m), col))
        T.set_value(0)
        live = always_redraw(lambda: VGroup(*[Fi.curve(Pi(Fi.X, T.get_value()), color=c, width=3)
                                              for Fi, Pi, c in packets]))
        self.during("There is one field for each kind of particle: an electron field, a photon field, a field for "
                    "each kind of quark. Every electron in the universe is a ripple of the one electron field, which "
                    "is why all electrons are perfectly identical.",
                    LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3), FadeIn(live))
        self.during("The photon ripple has no mass, and it moves at exactly the speed of light. The massive ones lag "
                    "behind.", T.animate.set_value(8.0), rate_func=linear)
        self.clear(rows, live, hold=0.3)
        self.remove(live)

        # ---------- la série
        book = card(r"\textit{Quantum Field Theory for the Gifted Amateur}", r"T. Lancaster \& S. J. Blundell",
                    size=36).move_to(1.6 * UP)
        book[1].set_color(MUTED).scale(0.8)
        plan = Tex(r"one episode per chapter: $0, 1, 2, \dots, 50$", font_size=F_TXT).next_to(book, DOWN, buff=0.7)
        self.say("This series follows the textbook Quantum Field Theory for the Gifted Amateur, by Tom Lancaster and "
                 "Stephen Blundell, one episode for each of its fifty-one chapters.", FadeIn(book, shift=0.2 * DOWN),
                 FadeIn(plan), run_time=2.0)
        items = VGroup(*[Tex(s, font_size=F_TXT, color=c) for s, c in [
            (r"what a field is", GOLD), (r"spacetime and Lorentz transformations", TEAL),
            (r"upstairs and downstairs indices", BLUE), (r"Fourier transforms", PURPLE),
            (r"natural units, $\hbar = c = 1$", GREEN)]]).arrange(DOWN, buff=0.22).next_to(plan, DOWN, buff=0.6)
        self.say("Today is chapter zero, the overture. Before the music starts, we tune the instruments: what a field "
                 "is, how space and time fit together, a little index gymnastics, the Fourier transform, and the units "
                 "we will use for the rest of the series.",
                 LaggedStart(*[FadeIn(i, shift=0.15 * RIGHT) for i in items], lag_ratio=0.35), run_time=4.0)
        self.clear(book, plan, items, hold=0.5)
        self.chapter("0 · Overture")
        self.wait(0.6)
