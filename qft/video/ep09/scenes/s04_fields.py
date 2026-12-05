"""s04 · Transformations des champs quantiques : Û(a)|x⟩ = |x + a⟩ (l'état bouge) mais Û†φ̂(x)Û = φ̂(x − a) (l'opérateur
« vise » ailleurs) ; détecteur et état localisés : les deux translations ratent la cible ; a†_m → e^{im·a}a†_m ;
règle générale Û†Φ̂(x)Û = D Φ̂(R⁻¹x)."""
from qc import (Narrated, np, VGroup, Line, Dot, Arrow, Circle, MathTex, Tex, FadeIn, FadeOut, Create, Write, ValueTracker,
                always_redraw, FG, MUTED, GOLD, RED, BLUE, GREEN, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN, eq, keybox,
                label, caption, aligned, F_EQ, F_TXT, F_NOTE)
from manim import smooth, LaggedStart, DashedLine


def scope(c, col=GOLD):
    return VGroup(Circle(radius=0.45, color=col, stroke_width=3).move_to(c),
                  Line(c + 0.65 * LEFT, c + 0.65 * RIGHT, color=col, stroke_width=2),
                  Line(c + 0.65 * DOWN, c + 0.65 * UP, color=col, stroke_width=2))


class FieldTransforms(Narrated):
    def construct(self):
        self.chapter("9.4 · Transforming quantum fields")
        two = aligned([(r"\hat U(a)\,|x\rangle", r"|x + a\rangle"), (r"\hat U^\dagger(a)\,\hat\phi(x)\,\hat U(a)", r"\hat\phi(x - a)")],
                      size=F_EQ, buff=0.4).move_to([0, 2.2, 0])
        self.say("A field operator phi of x acts at the point x, like a detector aimed at that point. A translation can "
                 "act on the state, moving it from x to x plus a. Or it can act on the operator, which then aims at x "
                 "minus a.", Write(two), run_time=2.5)
        ys = [-0.3, -2.3]
        tag = VGroup(Tex("move the state", font_size=F_TXT, color=TEAL).move_to([-5.0, ys[0] + 0.8, 0]),
                     Tex("move the operator", font_size=F_TXT, color=PURPLE).move_to([-5.0, ys[1] + 0.8, 0]))
        axes = VGroup(*[Line([-6.4, y, 0], [6.4, y, 0], color=MUTED, stroke_width=1.5) for y in ys])
        st0 = [Dot([0, y, 0], radius=0.16, color=TEAL) for y in ys]
        sc0 = [scope(np.array([0, y, 0])) for y in ys]
        self.say("Start with the state sitting at x, and the detector aimed at x: a hit.", Create(axes), FadeIn(tag),
                 *[FadeIn(s) for s in st0], *[FadeIn(s) for s in sc0])
        self.say("Translate the state, and it moves out of the cross hairs. Translate the operator instead, and it is the "
                 "aim that moves, the other way. Either way, a miss. The two descriptions are mirror images of each "
                 "other, and for fields we will always use the second one.", st0[0].animate.shift(2.5 * RIGHT),
                 sc0[1].animate.shift(2.5 * LEFT), run_time=2.0)
        self.clear(hold=0.3)
        ad = eq(r"\hat U^\dagger(a)\,\hat a^\dagger_{\vb m}\,\hat U(a) = \ee^{\ii\vb m\cdot\vb a}\,\hat a^\dagger_{\vb m}", size=F_EQ,
                color=PURPLE, at=1.8)
        self.say("Creation operators are fields too, living in momentum space. Translated, they still create a particle "
                 "with the same momentum, but pick up a phase.", Write(ad))
        gen = eq(r"\hat U^\dagger\,\hat{\boldsymbol\Phi}(x)\,\hat U = D\;\hat{\boldsymbol\Phi}\big(\mathbf R^{-1}x\big)", size=56,
                 color=GOLD, at=0.0)
        cap = caption(r"move the point where the field is evaluated, and rotate its components with $D$", size=F_TXT).next_to(gen, DOWN, buff=0.4)
        self.say("And the general rule for any field: evaluate it at the transformed point, and let the matrix D, the "
                 "right representation for this kind of field, act on its components.", Write(gen), FadeIn(cap))
        self.play(Create(keybox(gen)), run_time=0.6)
        self.clear(hold=0.8)
