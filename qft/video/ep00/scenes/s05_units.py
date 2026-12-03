"""s05 · Unités : Maxwell SI → Heaviside–Lorentz → c = 1, Coulomb, α = e²/4π ≈ 1/137.036 (CODATA),
tout en puissances d'énergie, ħc = 197.327 MeV·fm, longueur de Compton de l'électron, q = Q|e|."""
from qc import (Narrated, np, VGroup, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD, RED, BLUE, GREEN,
                PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from manim import ReplacementTransform, LaggedStart
from scipy import constants as C

ALPHA_INV = 4 * np.pi * C.epsilon_0 * C.hbar * C.c / C.e ** 2          # 137.035999…
HBARC = C.hbar * C.c / (1e6 * C.e) * 1e15                              # 197.327 MeV fm
ME = C.m_e * C.c ** 2 / (1e6 * C.e)                                    # 0.511 MeV


def maxwell(rows, y):
    """Quatre équations en grille 2×2, chaque colonne alignée sur « = », bloc centré."""
    left = aligned(rows[:2], size=40, buff=0.3)
    right = aligned(rows[2:], size=40, buff=0.3)
    g = VGroup(left, right).arrange(RIGHT, buff=1.2)
    return g.move_to([0, y, 0])


class Units(Narrated):
    def construct(self):
        self.chapter("0.5 · Units")
        si = maxwell([(r"\nabla\cdot\vb{E}", r"\frac{\rho}{\epsilon_0}"), (r"\nabla\cdot\vb{B}", r"0"),
                      (r"\nabla\times\vb{E}", r"-\frac{\partial\vb{B}}{\partial t}"),
                      (r"\nabla\times\vb{B}", r"\mu_0\vb{J} + \frac{1}{c^2}\frac{\partial\vb{E}}{\partial t}")], 1.3)
        hl = maxwell([(r"\nabla\cdot\vb{E}", r"\rho"), (r"\nabla\cdot\vb{B}", r"0"),
                      (r"\nabla\times\vb{E}", r"-\frac{1}{c}\frac{\partial\vb{B}}{\partial t}"),
                      (r"\nabla\times\vb{B}", r"\frac{1}{c}\Big(\vb{J} + \frac{\partial\vb{E}}{\partial t}\Big)")], 1.3)
        nat = maxwell([(r"\nabla\cdot\vb{E}", r"\rho"), (r"\nabla\cdot\vb{B}", r"0"),
                       (r"\nabla\times\vb{E}", r"-\partial_t\vb{B}"),
                       (r"\nabla\times\vb{B}", r"\vb{J} + \partial_t\vb{E}")], 1.3)
        tags = [label(s, size=F_TXT, color=c).move_to([0, -0.6, 0]) for s, c in
                [("SI units", MUTED), (r"Heaviside--Lorentz: $\epsilon_0 = \mu_0 = 1$", TEAL),
                 (r"Heaviside--Lorentz, and $c = 1$", GOLD)]]
        self.say("Finally, units. Here are Maxwell's equations as you probably first met them, in SI units, with "
                 "epsilon zero and mu zero scattered around.", Write(si), FadeIn(tags[0]), run_time=3.0)
        self.say("Particle physicists prefer Heaviside-Lorentz units, where epsilon zero and mu zero are set to one, "
                 "and the factors of four pi move into Coulomb's law instead.",
                 ReplacementTransform(si, hl), ReplacementTransform(tags[0], tags[1]), run_time=2.0)
        self.say("Then set the speed of light to one as well, and the equations become as clean as they can be.",
                 ReplacementTransform(hl, nat), ReplacementTransform(tags[1], tags[2]), run_time=2.0)
        coul = eq(r"V(\vb{x}) = \frac{q}{4\pi\epsilon_0|\vb{x}|}\;\longrightarrow\;\frac{q}{4\pi|\vb{x}|}", size=F_EQ,
                  at=-2.2)
        self.say("The potential of a point charge keeps its four pi, but loses its epsilon zero.", Write(coul))
        self.clear(nat, tags[2], coul, hold=0.4)

        # ---------- α
        a1 = eq(rf"\alpha = \frac{{e^2}}{{4\pi\epsilon_0\hbar c}} = \frac{{1}}{{{ALPHA_INV:.3f}}}", size=F_EQ + 6, at=1.7)
        a2 = eq(r"\alpha = \frac{e^2}{4\pi}", size=F_EQ + 10, color=GOLD, at=0.0)
        a3 = caption(rf"so in natural units the electron's charge is $|e| = \sqrt{{4\pi\alpha}} \approx "
                     rf"{np.sqrt(4 * np.pi / ALPHA_INV):.3f}$", size=F_TXT).move_to([0, -1.3, 0])
        self.say("The strength of electromagnetism is measured by a pure number, the fine-structure constant alpha, "
                 "about one over one hundred and thirty-seven. A pure number is the same in every system of units.",
                 Write(a1), run_time=2.5)
        self.say("In our units it reads simply e squared over four pi. The electron's charge is a small number, about "
                 "zero point three, and that smallness is why the theory of light and electrons can be done step by "
                 "step, as we will see.", FadeIn(a2), FadeIn(a3))
        self.play(Create(keybox(a2)), run_time=0.6)
        q = label(r"charges: $q = Q\,|e|$, \quad electron: $Q = -1$", size=F_TXT, color=MUTED).move_to([0, -2.4, 0])
        self.say("Charges are counted in units of the electron's charge. The electron itself has Q equals minus one.",
                 FadeIn(q))
        self.clear(hold=0.5)

        # ---------- ħ = c = 1
        one = eq(r"\hbar = c = 1", size=F_BIG if False else 56, color=GOLD, at=2.4)
        tab = VGroup(
            label(r"$[\text{mass}] = [\text{energy}] = [\text{length}]^{-1} = [\text{time}]^{-1}$", size=F_TXT + 2),
            eq(rf"\hbar c = {HBARC:.1f}\ \text{{MeV}}\cdot\text{{fm}}", size=F_EQ),
            label(rf"1 fm (a proton's size) $\;\leftrightarrow\;$ {HBARC:.0f} MeV", size=F_TXT),
            label(rf"electron: $m_e = {ME:.3f}$ MeV $\;\leftrightarrow\;$ $\hbar/m_e c = {HBARC / ME:.0f}$ fm",
                  size=F_TXT)).arrange(DOWN, buff=0.42).move_to([0, -0.4, 0])
        self.say("With h-bar and c both set to one, everything is measured in powers of a single unit, usually an "
                 "energy. Mass is an energy; length and time are inverse energies.", Write(one), FadeIn(tab[0]))
        self.say("To get back to the lab, one conversion factor is enough: h-bar c is about one hundred and ninety-"
                 "seven mega electron volts times a femtometre.", FadeIn(tab[1]))
        self.say("So a femtometre, the size of a proton, corresponds to about two hundred mega electron volts. And "
                 "the electron's mass corresponds to a length of three hundred and eighty-six femtometres, its "
                 "Compton wavelength.", LaggedStart(FadeIn(tab[2]), FadeIn(tab[3]), lag_ratio=0.6), run_time=2.5)
        self.clear(hold=0.8)
