"""s03 · Translations d'espace-temps : T^{μν} = Π^μ∂^νφ − g^{μν}ℒ ; P⁰ = ∫ℋ (énergie), P^k = ∫π∂^kφ (impulsion).
Simulation φ⁴ (réseau) : collision de deux paquets, densité d'énergie dessinée, E et P constants ; fenêtre : l'énergie
qui y entre ou en sort passe par ses bords (continuité locale, validée)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, Rectangle, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from e10 import X, DX, Lattice, run, mover
from d10 import plot, filled, baseline, at, sx
from manim import linear

a0, a1 = mover(-12, 1.2, 1.2, +0.6)
b0, b1 = mover(12, 1.0, 1.0, -0.5)
FR = run(Lattice(a0 + b0, a1 + b1, lam=3.0), 24.0, 10)
WIN = (-6.0, 4.0)


class Translation(Narrated):
    def construct(self):
        self.chapter("10.3 · Energy and momentum")
        T = eq(r"T^{\mu\nu} = \Pi^\mu\,\partial^\nu\phi - g^{\mu\nu}\mathcal L", size=F_EQ + 2, color=GOLD, at=2.7)
        self.say("Apply the recipe to shifts in space and time, four symmetries at once. The four Noether currents form "
                 "a single object, the energy-momentum tensor T mu nu.", Write(T))
        PP = aligned([(r"P^0", r"\int \dd^3x\; T^{00} = \int \dd^3x\;\mathcal H"),
                      (r"P^k", r"\int \dd^3x\; T^{0k} = \int \dd^3x\;\pi\,\partial^k\phi")], size=40, buff=0.3).move_to([0, 1.1, 0])
        self.say("Its conserved charges are the total energy, the integral of the Hamiltonian density, and the total "
                 "momentum.", Write(PP))
        self.play(FadeOut(PP), T.animate.scale(0.75).move_to([-3.6, 2.8, 0]), run_time=0.6)
        S = ValueTracker(0)
        yf, ye = 0.9, -2.2

        def draw():
            t, f, H, E, P, _ = at(FR, S.get_value())
            g = VGroup(plot(f, yf, 0.9, TEAL), filled(H, ye, 0.9, GOLD))
            g.add(MathTex(rf"E = \int\mathcal H = {E:.3f}", font_size=32, color=GREEN).move_to([3.2, 2.85, 0]),
                  MathTex(rf"P = {P:+.3f}", font_size=32, color=BLUE).move_to([3.2, 2.3, 0]),
                  MathTex(rf"t = {t:.1f}", font_size=30, color=MUTED).move_to([5.7, 1.7, 0]))
            return g
        D = always_redraw(draw)
        lb = VGroup(MathTex(r"\phi", font_size=30, color=TEAL).move_to([-6.2, yf + 0.6, 0]),
                    MathTex(r"\mathcal H", font_size=30, color=GOLD).move_to([-6.2, ye + 0.6, 0]))
        self.add(baseline(yf), baseline(ye), D)
        self.say("Watch it on a simulated field, with a phi to the fourth interaction. Two lumps head for each other. "
                 "Above, the field; below, its energy density.", FadeIn(lb))
        self.during("They collide, deform, scatter. Energy sloshes from place to place, and yet the totals do not move: "
                    "the energy, and the momentum, are constant to the last digit shown.",
                    S.animate.set_value(len(FR) - 1), rate_func=linear)
        x0, x1 = sx(WIN[0]), sx(WIN[1])
        win = Rectangle(width=x1 - x0, height=4.2, color=PURPLE, stroke_width=2).move_to([(x0 + x1) / 2, -0.6, 0])

        def flux():
            k = int(S.get_value())
            t, f, H, *_ = at(FR, k)
            inside = H[(X > WIN[0]) & (X < WIN[1])].sum() * DX
            return MathTex(rf"E_{{\text{{window}}}} = {inside:.3f}", font_size=30, color=PURPLE).move_to([(x0 + x1) / 2, 1.85, 0])
        Fw = always_redraw(flux)
        S.set_value(0)
        self.add(Fw)
        self.during("And it is conserved locally. Put a window anywhere. The energy inside changes only because energy "
                    "flows in or out through its edges: it never jumps from one place to another.", Create(win),
                    S.animate.set_value(len(FR) - 1), rate_func=linear)
        self.clear(hold=0.6)
        self.remove(D, Fw)
