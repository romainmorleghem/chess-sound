"""s03 · Interprétation de Feynman–Stueckelberg. (A) m d²x^μ/dτ² = qF^μ_ν dx^ν/dτ : renverser τ revient à changer q.
Mouvement hyperbolique exact dans un champ E : la même ligne d'univers est « +q vers le futur » ou « −q vers le passé ».
(B) Absorber une particule d'énergie négative (−E, +e, p) = émettre une antiparticule (E, −e, −p) : même état final du
système. J^μ_em = (+q)2|N|²(−E, p) = (−q)2|N|²(E, −p)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN,
                eq, keybox, label, caption, aligned, plain_axes, curve, F_EQ, F_TXT, F_NOTE)
from e06 import hyperbolic
from manim import linear, smooth, LaggedStart, Indicate, MoveAlongPath, VMobject

A = 0.9


class Antiparticles(Narrated):
    def construct(self):
        self.chapter("6.3 · Backwards in time")
        eqm = eq(r"m\frac{\dd^2x^\mu}{\dd\tau^2} = q\,F^\mu{}_\nu\,\frac{\dd x^\nu}{\dd\tau}", size=F_EQ, at=2.6)
        self.say("Richard Feynman, and independently Ernst Stueckelberg, found a way out. Start with a classical charge "
                 "in an electromagnetic field. Tau is its proper time.", Write(eqm))
        note = caption(r"$\tau \to -\tau$: the right-hand side flips sign, exactly as if $q \to -q$", size=F_TXT, color=PURPLE).next_to(eqm, DOWN, buff=0.3)
        self.say("Run the particle's clock backwards. The left side does not change, the right side flips sign: exactly "
                 "as if the charge had been reversed.", FadeIn(note))
        ax, al = plain_axes((-0.2, 3.2), (-2.6, 2.6), 4.4, 4.4, xl="x", yl="t", fs=30)
        VGroup(ax, al).move_to([-3.0, -1.4, 0])
        tau = np.linspace(-1.85, 1.85, 300)
        t, x = hyperbolic(tau, A)
        wl = VMobject(stroke_color=FG, stroke_width=3.5)
        wl.set_points_smoothly([ax.c2p(xx, tt) for xx, tt in zip(x, t)])
        ef = Arrow([-2.6, 1.0, 0], [-1.2, 1.0, 0], buff=0, color=BLUE, stroke_width=3)
        efl = MathTex(r"\vb E", font_size=30, color=BLUE).next_to(ef, UP, buff=0.05)
        self.say("Here is a charge pushed by a uniform electric field: it comes in, slows down, turns around, and leaves. "
                 "Its world line is a hyperbola.", Create(ax), FadeIn(al), Create(wl), FadeIn(ef), FadeIn(efl))
        rev = VMobject().set_points_smoothly([ax.c2p(xx, tt) for xx, tt in zip(x[::-1], t[::-1])])
        d1 = Dot(ax.c2p(x[0], t[0]), radius=0.12, color=GOLD)
        l1 = MathTex(r"+q,\ \text{forward in time}", font_size=34, color=GOLD).move_to([2.8, -0.6, 0])
        self.play(FadeIn(l1), FadeIn(d1), run_time=0.5)
        self.play(MoveAlongPath(d1, wl), run_time=2.5, rate_func=linear)
        d2 = Dot(ax.c2p(x[-1], t[-1]), radius=0.12, color=PURPLE)
        l2 = MathTex(r"-q,\ \text{backward in time}", font_size=34, color=PURPLE).next_to(l1, DOWN, buff=0.35)
        self.play(FadeIn(l2), FadeIn(d2), run_time=0.5)
        self.play(MoveAlongPath(d2, rev), run_time=2.5, rate_func=linear)
        self.say("The very same world line can be read as a positive charge moving forward in time, or as a negative "
                 "charge moving backward in time. The two descriptions are indistinguishable.")
        self.clear(hold=0.4)

        # ---------- le courant et le système
        J = aligned([(r"J^\mu_{\text{em}}", r"(+q)\,2|N|^2\,(-E,\ \vb p)"), (r"", r"(-q)\,2|N|^2\,(E,\ -\vb p)")], size=40, buff=0.3)
        J.move_to([0, 2.5, 0])
        self.say("Apply this to the Klein-Gordon current. A negative energy solution with charge plus q carries exactly "
                 "the same current as a positive energy solution with charge minus q and opposite momentum.", Write(J),
                 run_time=2.5)
        cl, cr = np.array([-3.4, -0.7, 0]), np.array([3.4, -0.7, 0])
        sys_ = VGroup(Circle(radius=0.85, color=MUTED, fill_color=MUTED, fill_opacity=0.15).move_to(cl),
                      Circle(radius=0.85, color=MUTED, fill_color=MUTED, fill_opacity=0.15).move_to(cr))
        rd0 = VGroup(*[MathTex(r"\mathcal E,\ Q,\ \vb q", font_size=32).move_to(c) for c in (cl, cr)])
        tl = VGroup(caption("absorb a negative-energy particle", size=F_TXT, color=RED).next_to(sys_[0], UP, buff=1.25),
                    caption("emit a positive-energy antiparticle", size=F_TXT, color=PURPLE).next_to(sys_[1], UP, buff=1.25))
        self.say("Now let a system interact with such a particle. On the left, it absorbs a particle of negative energy, "
                 "charge plus e, momentum p. On the right, it emits an antiparticle of positive energy, charge minus e, "
                 "momentum minus p.", FadeIn(sys_), FadeIn(rd0), FadeIn(tl), run_time=2.0)
        inp = Arrow(cl + np.array([-2.6, 0.0, 0]), cl + np.array([-0.9, 0.0, 0]), buff=0, color=RED, stroke_width=4)
        inl = MathTex(r"(-E,\ +e,\ \vb p)", font_size=30, color=RED).next_to(inp, UP, buff=0.12)
        out = Arrow(cr + np.array([0.6, 0.5, 0]), cr + np.array([1.8, 1.2, 0]), buff=0, color=PURPLE, stroke_width=4)
        outl = MathTex(r"(E,\ -e,\ -\vb p)", font_size=30, color=PURPLE).next_to(out.get_end(), UP, buff=0.1)
        self.play(Create(inp), FadeIn(inl), Create(out), FadeIn(outl), run_time=1.5)
        rd1 = VGroup(*[MathTex(r"\to\ \mathcal E - E,\ Q + e,\ \vb q + \vb p", font_size=30, color=GOLD).move_to(c + 1.45 * DOWN)
                       for c in (cl, cr)])
        self.say("Look at the system afterwards. In both cases it has lost energy E, gained charge e, and gained "
                 "momentum p. The two processes are physically identical.", FadeIn(rd1), run_time=1.5)
        self.play(Indicate(rd1, color=GOLD), run_time=1.2)
        rule = label(r"negative-energy particle $=$ positive-energy antiparticle", size=36, color=GOLD).to_edge(DOWN, buff=0.35)
        self.say("So there is never any need for negative energies: every negative energy solution describes an "
                 "antiparticle, with positive energy, opposite charge and opposite momentum.", Write(rule))
        self.clear(hold=0.8)
