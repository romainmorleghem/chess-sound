"""Socle commun (série « phases géométriques », ép. 1 : le pendule de Foucault) : style, voix, contrôle du cadre
(QC_CHECK=1), flèches. Code couleur : vecteur transporté = or (VEC), repère local (nord) = gris, courbure = violet."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "video"))
from common import style  # noqa: E402
style.setup()
from manim import config as _cfg  # noqa: E402
_cfg.disable_caching = True

import numpy as np  # noqa: E402
from manim import (VGroup, Dot, Line, Arrow, Circle, Text, Tex, MathTex, Axes, DashedLine, ManimColor, VMobject,  # noqa: E402,F401
                   UP, DOWN, LEFT, RIGHT, ORIGIN, PI, UL, UR, DL, DR)
from common.style import BG, FG, MUTED, BAND, ACCENT, GOOD, POS, NEG  # noqa: E402,F401
from common.narrative import PAUSE  # noqa: E402,F401

GOLD, RED, BLUE, GREEN, PURPLE = BAND, POS, NEG, GOOD, ACCENT
TEAL = ManimColor("#3FC8B4")
VEC, SPIN = BAND, ACCENT


# ---------- voix : noms propres en API (Kokoro lit l'orthographe anglaise) ----------
import hashlib as _hl  # noqa: E402
import re as _re  # noqa: E402
from common import narrative as _nar  # noqa: E402
from manim import FadeOut as _FadeOut, ValueTracker as _VT  # noqa: E402

IPA = {"Foucault": "fuːkˈoʊ", "Gauss": "ɡˈaʊs", "Bonnet": "bɔnˈeɪ", "Panthéon": "pˈænθiən", "Levi-Civita": "lˈɛvi tʃˈiːvɪtə",
       "Berry": "bˈɛɹi", "Aharonov": "ɑːhˈɑːɹənɔf", "Bohm": "bˈoʊm"}
_NAMES = _re.compile(r"\b(" + "|".join(IPA) + r")('s)?\b")


def _synth(text):
    import soundfile as sf
    words = _nar.spoken(text)
    key = _hl.sha1(f"ipa2|{_nar.VOICE}|{_nar.SPEED}|{words}".encode()).hexdigest()[:16]
    path = _nar.CACHE / f"{key}.wav"
    if not path.exists():
        _nar.CACHE.mkdir(parents=True, exist_ok=True)
        k = _nar._engine()
        parts, last = [], 0
        for m in _NAMES.finditer(words):
            if words[last:m.start()].strip():
                parts.append(k.tokenizer.phonemize(words[last:m.start()], "en-us"))
            parts.append(IPA[m.group(1)] + ("z" if m.group(2) else ""))
            last = m.end()
        if words[last:].strip():
            parts.append(k.tokenizer.phonemize(words[last:], "en-us"))
        samples, sr = k.create(" ".join(parts), voice=_nar.VOICE, speed=_nar.SPEED, is_phonemes=True)
        sf.write(path, samples, sr)
    info = sf.info(path)
    return path, info.frames / info.samplerate


_nar.synth = _synth
WRITE = 1.6          # durée standard d'apparition d'un texte / d'une équation
GAP = 0.5            # silence après chaque phrase


class Narrated(_nar.Narrated):
    def say(self, text, *anims, speech=None, run_time=None, pause=GAP):
        super().say(text, *anims, speech=speech, run_time=WRITE if run_time is None else run_time, pause=pause)

    def play(self, *args, **kwargs):
        super().play(*args, **kwargs)
        self._check_frame()

    def _check_frame(self):
        """Signale (QC_CHECK=1) tout texte, même partiellement, hors du cadre 16:9."""
        import os
        if not os.environ.get("QC_CHECK"):
            return
        from manim import SingleStringMathTex, Text as _T, config as _c
        W2, H2 = _c.frame_width / 2 - 0.05, _c.frame_height / 2 - 0.05
        for m in self.mobjects:
            for sub in m.get_family():
                if isinstance(sub, (SingleStringMathTex, _T)) and any(z.get_fill_opacity() > 0.05 for z in sub.family_members_with_points()):
                    l, r_, b, t = sub.get_left()[0], sub.get_right()[0], sub.get_bottom()[1], sub.get_top()[1]
                    if l < -W2 or r_ > W2 or b < -H2 or t > H2:
                        msg = f"{type(self).__name__} t={self.renderer.time:.1f}s: {getattr(sub, 'tex_string', '')[:70]!r} [{l:.2f},{r_:.2f}]x[{b:.2f},{t:.2f}]"
                        Path("/tmp/claude-0").mkdir(parents=True, exist_ok=True)
                        with open("/tmp/claude-0/offscreen.log", "a") as f:
                            f.write(msg + "\n")

    def say_as(self, voice, text, *anims, **kw):
        """Réplique d'un personnage (autre voix Kokoro)."""
        old = _nar.VOICE
        _nar.VOICE = voice
        try:
            self.say(text, *anims, **kw)
        finally:
            _nar.VOICE = old

    def clock(self, rate=1.0):
        """Temps qui s'écoule tout seul pendant les phrases et les animations."""
        s = _VT(0)
        s.add_updater(lambda m, dt: m.increment_value(rate * dt))
        self.add(s)
        return s

    def clear(self, *mobs, hold=1.1):
        """Transition douce : on laisse lire, on efface, on respire."""
        self.wait(hold)
        self.play(*[_FadeOut(m) for m in mobs], run_time=0.9)
        self.wait(0.4)


# ---------- outils de dessin ----------
def to_scene(ax, x, y):
    """Coordonnées (tableaux) → points de la scène, pour des Axes linéaires."""
    o = ax.c2p(0, 0); ex = ax.c2p(1, 0) - o; ey = ax.c2p(0, 1) - o
    x, y = np.atleast_1d(x), np.atleast_1d(y)
    return o + x[:, None] * ex + y[:, None] * ey


def plain_axes(xr, yr, w, h, xl=None, yl=None, fs=30):
    ax = Axes(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1], x_length=w, y_length=h, tips=False,
              axis_config=dict(color=MUTED, include_ticks=False, stroke_width=2))
    lab = VGroup()
    if xl:
        lab.add(MathTex(xl, font_size=fs, color=MUTED).next_to(ax.x_axis, RIGHT, buff=0.12))
    if yl:
        lab.add(MathTex(yl, font_size=fs, color=MUTED).next_to(ax.y_axis, UP, buff=0.12))
    return ax, lab


def curve(ax, xs, ys, color, width=3, opacity=1.0):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    m.set_points_as_corners(to_scene(ax, xs, ys))
    return m


def box(w, h, at=ORIGIN, color=MUTED, width=2):
    from manim import Rectangle
    return Rectangle(width=w, height=h, stroke_color=color, stroke_width=width).move_to(at)


def arrow(start, end, color, width=6, tip=0.22):
    return Arrow(start, end, buff=0, color=color, stroke_width=width, max_tip_length_to_length_ratio=0.3,
                 tip_length=tip)


class Dial(VGroup):
    """Cadran d'un nombre complexe : cercle, axes discrets, flèche de longueur |z|·R (mise à jour par .set(z))."""

    def __init__(self, center=ORIGIN, R=1.0, color=SPIN, label=None, fs=34):
        super().__init__()
        self.c, self.R, self.col = np.array(center, float), R, color
        self.ring = Circle(radius=R, color=MUTED, stroke_width=2).move_to(center)
        self.axes = VGroup(Line(self.c + 1.15 * R * LEFT, self.c + 1.15 * R * RIGHT, color=MUTED, stroke_width=1, stroke_opacity=0.5),
                           Line(self.c + 1.15 * R * DOWN, self.c + 1.15 * R * UP, color=MUTED, stroke_width=1, stroke_opacity=0.5))
        self.hand = arrow(self.c, self.c + R * RIGHT, color)
        self.add(self.axes, self.ring, self.hand)
        if label:
            self.lab = MathTex(label, font_size=fs, color=color).next_to(self.ring, DOWN, buff=0.2)
            self.add(self.lab)

    def tip(self, z):
        return self.ring.get_center() + self.R * np.array([z.real, z.imag, 0.0])

    def set(self, z):
        new = arrow(self.ring.get_center(), self.tip(z), self.col)
        self.hand.become(new)
        return self


from manim import ThreeDScene as _3D  # noqa: E402


class Narrated3D(Narrated, _3D):
    """Scène 3D narrée. Les textes se posent à l'écran avec self.flat(...) (fixés dans le cadre, puis FadeIn)."""

    def flat(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        self.remove(*mobs)
        return mobs[0] if len(mobs) == 1 else VGroup(*mobs)

    def live(self, fn):
        """Objet fixé à l'écran ET redessiné à chaque image (compteurs, schémas animés) : les morceaux recréés sont
        réenregistrés comme « fixés » à chaque image (sinon un texte qui gagne des caractères les laisse filer en 3D)."""
        from manim import always_redraw
        m = always_redraw(fn)
        cam = self.renderer.camera
        m.add_updater(lambda mm: cam.fixed_in_frame_mobjects.update(mm.get_family()))
        self.add_fixed_in_frame_mobjects(m)
        return m
