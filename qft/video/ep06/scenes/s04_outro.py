"""s04 · Solution générale = particule entrante + antiparticule sortante : plus une théorie à une particule ; bilan."""
from qc import (Narrated, np, VGroup, MathTex, Tex, FadeIn, FadeOut, Create, Write, FG, MUTED, GOLD, RED, BLUE, GREEN,
                PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox, label, caption, F_EQ, F_TXT, F_NOTE)
from manim import LaggedStart


class Outro(Narrated):
    def construct(self):
        self.chapter("6.4 · Particles and antiparticles")
        g = MathTex(r"\phi(x) = \underbrace{\ee^{-\ii(Et - \vb p\cdot\vb x)}}_{\text{incoming particle}}"
                    r" + \underbrace{\ee^{+\ii(Et - \vb p\cdot\vb x)}}_{\text{outgoing antiparticle}}", font_size=48)
        g[0][0:4].set_color(FG)
        g.move_to([0, 1.2, 0])
        self.say("A general solution of the Klein-Gordon equation, with all energies positive, is a mixture of two "
                 "kinds of waves: an incoming particle, and an outgoing antiparticle.", Write(g), run_time=2.5)
        msg = label(r"one equation, two kinds of particles: no longer a one-particle theory", size=F_TXT + 2, color=GOLD).move_to([0, -1.2, 0])
        self.say("So the equation cannot describe a single particle on its own. Particles come with their antiparticles, "
                 "and their numbers can change. That is exactly the kind of situation that calls for fields, rather "
                 "than wave functions.", FadeIn(msg))
        self.clear(hold=0.5)
        rec = VGroup(*[Tex(s, font_size=F_TXT + 2, color=c) for s, c in [
            (r"$E^2 = \boldsymbol p^2 + m^2$ with $E \to \mathrm{i}\partial_t$, $\boldsymbol p \to -\mathrm{i}\nabla$: $(\partial^2 + m^2)\phi = 0$", GOLD),
            (r"two branches: $E = \pm\sqrt{\boldsymbol p^2 + m^2}$, the lower one without a floor", RED),
            (r"conserved density $\rho = 2|N|^2E$: not a probability", PURPLE),
            (r"reversing proper time $=$ reversing the charge", TEAL),
            (r"negative-energy particle $=$ positive-energy antiparticle", GREEN)]]).arrange(DOWN, buff=0.42)
        self.say("Let us take stock. Squaring the relativistic energy gives the Klein-Gordon equation. Its energies come "
                 "with both signs, and its conserved density can be negative. Feynman and Stueckelberg reinterpreted "
                 "the negative energy solutions as antiparticles, moving forward in time with positive energy.",
                 LaggedStart(*[FadeIn(r, shift=0.15 * RIGHT) for r in rec], lag_ratio=0.6), run_time=7.0)
        self.clear(rec, hold=1.5)
        self.wait(0.5)
