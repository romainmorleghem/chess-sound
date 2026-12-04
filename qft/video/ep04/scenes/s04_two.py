"""s04 · Opérateurs à deux particules : V̂ = ½∫∫ ψ†(x)ψ†(y)V(x,y)ψ(y)ψ(x) (x, y, y, x) ; ordre normal ⇒ ⟨0|V̂|0⟩ = 0 ;
la mauvaise forme ½∫∫ V ρ(x)ρ(y) contient en plus ½∫ V(x,x) ρ(x) : chaque particule interagit avec elle-même (validé sur
réseau) ; en impulsion : V̂ = ½ Σ Ṽ_q a†_{p1+q} a†_{p2−q} a_{p2} a_{p1} : premier diagramme de Feynman, impulsion
conservée."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write,
                ValueTracker, always_redraw, VMobject, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT,
                RIGHT, ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from manim import LaggedStart, CurvedArrow, Cross, MoveAlongPath, linear, smooth, Indicate


def wiggle(p0, p1, n=7, amp=0.14, color=PURPLE):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0; L = np.linalg.norm(d); u = d / L; nr = np.array([-u[1], u[0], 0])
    s = np.linspace(0, 1, 200)
    pts = [p0 + si * d + amp * np.sin(2 * np.pi * n * si) * nr for si in s]
    m = VMobject(stroke_color=color, stroke_width=4)
    m.set_points_smoothly(pts)
    return m


class TwoParticles(Narrated):
    def construct(self):
        self.chapter("4.4 · Two particles at a time")
        V = eq(r"\hat V = \frac12\int \dd^3x\,\dd^3y\;\hat\psi^\dagger(\vb x)\,\hat\psi^\dagger(\vb y)\,V(\vb x, \vb y)\,"
               r"\hat\psi(\vb y)\,\hat\psi(\vb x)", size=40, at=2.3)
        self.say("Particles also interact with each other, for instance through their electric charges. The "
                 "interaction energy involves two particles at a time.", Write(V), run_time=2.5)
        self.play(Create(keybox(V)), run_time=0.6)
        rd = caption(r"read right to left: remove at $\vb x$, remove at $\vb y$, weigh by $V$, put back at $\vb y$, then $\vb x$",
                     size=F_TXT).next_to(V, DOWN, buff=0.4)
        self.say("Read it from right to left: remove a particle at x, another at y, weigh by the interaction energy "
                 "V of x and y, and put them back. The one half avoids counting each pair twice.", FadeIn(rd))
        no = VGroup(Tex(r"\textbf{normal ordering}: creation operators on the left", font_size=F_TXT + 2, color=GOLD),
                    eq(r"\langle 0|\hat V|0\rangle = 0", size=F_EQ)).arrange(DOWN, buff=0.3).move_to([0, -1.0, 0])
        self.say("Notice the order: all the creation operators stand to the left, all the annihilation operators to the "
                 "right. This is called normal ordering. Acting on the vacuum, the annihilators find nothing to remove, "
                 "so the empty vacuum has no interaction energy at all, as it should.", FadeIn(no), run_time=2.0)
        self.clear(rd, no, hold=0.3)
        wrong = eq(r"\frac12\int\!\!\int V(\vb x,\vb y)\,\hat\rho(\vb x)\,\hat\rho(\vb y) = \hat V"
                   r" + \frac12\int \dd^3x\;V(\vb x, \vb x)\,\hat\rho(\vb x)", size=40).move_to([0, 0.4, 0])
        wrong[0].set_color(MUTED)
        self.say("What if we had written the more naive guess, densities times densities? Reordering the operators "
                 "produces our normal-ordered answer, plus an extra term.", Write(wrong), run_time=2.5)
        p = Dot([0, -2.1, 0], radius=0.16, color=GOLD)
        loop = CurvedArrow(p.get_center() + 0.2 * RIGHT, p.get_center() + 0.2 * LEFT, angle=4.5, color=RED, stroke_width=3)
        cx = Cross(VGroup(p, loop), stroke_color=RED, stroke_width=5, scale_factor=0.9)
        self.say("That extra term is each particle interacting with itself, an infinite and meaningless self-energy. "
                 "Normal ordering throws it out.", FadeIn(p), Create(loop), run_time=1.5)
        self.play(Create(cx), run_time=0.6)
        self.clear(hold=0.4)

        # ---------- en impulsion : le premier diagramme de Feynman
        Vk = eq(r"\hat V = \frac12\sum_{\vb p_1\vb p_2\vb q}\tilde V_{\vb q}\;\hat a^\dagger_{\vb p_1+\vb q}\,"
                r"\hat a^\dagger_{\vb p_2-\vb q}\,\hat a_{\vb p_2}\,\hat a_{\vb p_1}", size=40, color=GOLD).move_to([0, 2.8, 0])
        self.say("Rewrite it with momentum operators. Two particles, with momenta p one and p two, are destroyed, and "
                 "recreated with momenta p one plus q, and p two minus q.", Write(Vk), run_time=2.5)
        vL, vR = np.array([-2.2, 0.0, 0]), np.array([2.2, 0.0, 0])
        inL, inR = vL + np.array([-1.0, -2.6, 0]), vR + np.array([1.0, -2.6, 0])
        outL, outR = vL + np.array([-1.0, 2.0, 0]), vR + np.array([1.0, 2.0, 0])
        lines = VGroup(Line(inL, vL, color=FG, stroke_width=4), Line(inR, vR, color=FG, stroke_width=4),
                       Line(vL, outL, color=FG, stroke_width=4), Line(vR, outR, color=FG, stroke_width=4))
        wg = wiggle(vR, vL)
        verts = VGroup(Dot(vL, radius=0.1, color=FG), Dot(vR, radius=0.1, color=FG))
        labs = VGroup(MathTex(r"\vb p_1", font_size=34).next_to(lines[0].get_center(), LEFT, buff=0.15),
                      MathTex(r"\vb p_2", font_size=34).next_to(lines[1].get_center(), RIGHT, buff=0.15),
                      MathTex(r"\vb p_1 + \vb q", font_size=34).next_to(lines[2].get_center(), LEFT, buff=0.15),
                      MathTex(r"\vb p_2 - \vb q", font_size=34).next_to(lines[3].get_center(), RIGHT, buff=0.15),
                      MathTex(r"\vb q", font_size=34, color=PURPLE).next_to(wg, DOWN, buff=0.2))
        tm = VGroup(Arrow([-6.3, -2.5, 0], [-6.3, 1.5, 0], buff=0, color=MUTED, stroke_width=2.5),
                    Tex("time", font_size=28, color=MUTED).rotate(np.pi / 2).move_to([-6.6, -0.5, 0]))
        self.say("Draw it, with time flowing upward. Two particles come in. One sends a packet of momentum q to the "
                 "other. Both fly out with new momenta.", Create(lines[:2]), FadeIn(labs[:2]), FadeIn(tm), run_time=1.5)
        a, b = Dot(inL, radius=0.12, color=GOLD), Dot(inR, radius=0.12, color=GOLD)
        self.play(FadeIn(a), FadeIn(b), run_time=0.3)
        self.play(a.animate.move_to(vL), b.animate.move_to(vR), FadeIn(verts), run_time=1.2)
        pk = Dot(vR, radius=0.1, color=PURPLE)
        self.play(Create(wg), MoveAlongPath(pk, wg), FadeIn(labs[4]), run_time=1.4)
        self.play(FadeOut(pk), Create(lines[2:]), a.animate.move_to(outL), b.animate.move_to(outR), FadeIn(labs[2:4]),
                  run_time=1.4)
        cons = eq(r"(\vb p_1 + \vb q) + (\vb p_2 - \vb q) = \vb p_1 + \vb p_2", size=36, color=GREEN).move_to([0, -3.3, 0])
        self.say("Momentum is conserved at each meeting point. This little drawing is our very first Feynman diagram: "
                 "a particle carrying the force, exchanged between two others.", Write(cons))
        self.clear(hold=0.8)
