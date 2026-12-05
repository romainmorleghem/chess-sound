"""Socle commun de la série « QFT » : style, voix, équations centrées, contrôles automatiques (QC_CHECK=1).

Conventions physiques (celles du livre) : c = ħ = 1, métrique (+,−,−,−), unités de Heaviside–Lorentz.
Toutes les scènes héritent de `Narrated` et importent leurs outils d'ici (`from qc import ...`).

Règles d'équations (STYLE.md) :
  * `eq()`       : une équation, taille standard, centrée horizontalement ;
  * `aligned()`  : plusieurs lignes alignées sur leur signe « = », bloc centré ;
  * `keybox()`   : cadre doré autour d'un résultat à retenir ;
  * `swap()`     : passage d'une forme à la suivante (TransformMatchingTex), position conservée.
QC_CHECK=1 consigne dans /tmp/claude-0/qft_qc.log tout texte hors cadre ou chevauchant un autre texte.
"""
import hashlib as _hl
import os
import re as _re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "video"))
from common import style  # noqa: E402
from common import narrative as _nar  # noqa: E402

from manim import config as _cfg, TexTemplate  # noqa: E402

TEX = TexTemplate()
TEX.add_to_preamble(r"\usepackage{amsmath,amssymb,bm,mathtools}"
                    r"\newcommand{\vb}[1]{\bm{#1}}"          # 3-vecteurs en gras italique (comme le livre)
                    r"\newcommand{\dd}{\mathrm{d}}"
                    r"\newcommand{\ee}{\mathrm{e}}"
                    r"\newcommand{\ii}{\mathrm{i}}")
style.setup()
_cfg.tex_template = TEX
_cfg.disable_caching = True

import numpy as np  # noqa: E402,F401
from manim import (VGroup, Dot, Line, Arrow, Circle, Text, Tex, MathTex, Axes, DashedLine, ManimColor, VMobject,  # noqa: E402,F401
                   SurroundingRectangle, RoundedRectangle, Rectangle, TransformMatchingTex, FadeIn, FadeOut, Write,
                   Create, ValueTracker, DecimalNumber, always_redraw, UP, DOWN, LEFT, RIGHT, ORIGIN, PI, UL, UR, DL, DR)
from common.style import BG, FG, MUTED, BAND, ACCENT, GOOD, POS, NEG, GRID  # noqa: E402,F401

# ---------- palette (sens fixe dans toute la série, voir STYLE.md) ----------
GOLD = BAND                       # le champ φ, les résultats à retenir
RED = POS                         # composante temporelle, énergie
BLUE = NEG                        # composantes spatiales, impulsion
GREEN = GOOD                      # invariants (même valeur pour tous les observateurs)
PURPLE = ACCENT                   # phase, nombres complexes
TEAL = ManimColor("#3FC8B4")      # deuxième champ / deuxième observateur

# tailles de police standard
F_EQ, F_BIG, F_SMALL, F_TXT, F_NOTE = 44, 58, 34, 32, 24

# ---------- voix ----------
_nar.PRONOUNCE.update({r"\bħ\b": "h-bar", r"\bhbar\b": "h-bar", r"\bQFT\b": "Q F T", r"\bQED\b": "Q E D"})
# Prononciation imposée (IPA) des termes que l'espeak de Kokoro lit mal. Vérifier CHAQUE nouveau terme technique avec
#   python3 qft/prototypes/pronounce_check.py NN      (affiche l'IPA de tous les termes de l'épisode)
IPA = {"Schrödinger": "ʃɹˈoʊdɪŋɚ", "Heaviside": "hˈɛvisaɪd", "Faraday": "fˈæɹədeɪ", "Fourier": "fˈʊɹieɪ",
       "Lorentz": "lˈɔːɹɛnts", "Noether": "nˈɜːɾɚ", "Dirac": "dɪɹˈæk", "Feynman": "fˈaɪnmən",
       "Minkowski": "mɪŋkˈɔfski", "d'Alembertian": "dˌælɑːmbˈɛɹʃən",
       "Lagrangian": "ləɡɹˈɑːndʒiən", "Lagrangians": "ləɡɹˈɑːndʒiənz",            # g doux (dʒ), pas « gue »
       "femtometre": "fˈɛmtoʊmˌiːɾɚ", "femtometres": "fˈɛmtoʊmˌiːɾɚz",
       "Klein": "klˈaɪn", "eta": "ˈeɪɾə", "Eta": "ˈeɪɾə",
       "Euler-Lagrange": "ˈɔɪlɚ ləɡɹˈɑːndʒ", "Lagrange": "ləɡɹˈɑːndʒ", "Fermat": "fɛɹmˈɑː",
       "Klein-Gordon": "klˈaɪn ɡˈɔːɹdən", "Pierre": "pjˈɛɹ",
       "phonon": "fˈoʊnɑːn", "phonons": "fˈoʊnɑːnz", "Phonons": "fˈoʊnɑːnz", "Hermite": "ɛɹmˈiːt",
       "eigenstate": "ˈaɪɡənstˌeɪt", "eigenstates": "ˈaɪɡənstˌeɪts", "Eigenstates": "ˈaɪɡənstˌeɪts",
       "eigenvalue": "ˈaɪɡənvˌæljuː", "eigenvalues": "ˈaɪɡənvˌæljuːz", "adjoint": "ˈædʒɔɪnt",
       "boson": "bˈoʊzɑːn", "bosons": "bˈoʊzɑːnz", "Bosons": "bˈoʊzɑːnz", "fermion": "fˈɛɹmiɑːn",
       "fermions": "fˈɛɹmiɑːnz", "Fermions": "fˈɛɹmiɑːnz", "Kronecker": "kɹˈoʊnɛkɚ", "Pauli": "pˈaʊli",
       "Poisson": "pwɑːsˈɑːn", "Ampere": "ˈæmpɪɹ", "Stueckelberg": "ʃtˈʏkəlbɛɹk", "Ernst": "ˈɛɹnst",
       "Poincaré": "pwæŋkɑːɹˈeɪ", "Wigner": "wˈɪɡnɚ"}
_NAMES = _re.compile(r"\b(" + "|".join(IPA) + r")('s)?\b")


def _synth(text):
    import soundfile as sf
    words = _nar.spoken(text)
    key = _hl.sha1(f"qft1|{_nar.VOICE}|{_nar.SPEED}|{words}".encode()).hexdigest()[:16]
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
QC_LOG = Path("/tmp/claude-0/qft_qc.log")


class Narrated(_nar.Narrated):
    def say(self, text, *anims, speech=None, run_time=None, pause=GAP):
        super().say(text, *anims, speech=speech, run_time=WRITE if run_time is None else run_time, pause=pause)

    def during(self, text, *anims, extra=0.0, speech=None, **kw):
        """Parler pendant toute la durée des animations (elles durent exactement la phrase + GAP + extra)."""
        d = self.voice(text, speech)
        self.play(*anims, run_time=d + GAP + extra, **kw)

    def play(self, *args, **kwargs):
        super().play(*args, **kwargs)
        self._qc()

    def swap(self, old, new, **kw):
        """Remplace une équation par la suivante en gardant les morceaux communs (et sa position)."""
        new.move_to(old)
        self.play(TransformMatchingTex(old, new, **kw), run_time=kw.pop("run_time", 1.4))
        return new

    def clear(self, *mobs, hold=1.0):
        """Transition douce : on laisse lire, on efface, on respire."""
        mobs = mobs or [m for m in self.mobjects if m is not self.chapter_tag]
        self.wait(hold)
        self.play(*[FadeOut(m) for m in mobs], run_time=0.8)
        self.wait(0.3)

    # ---------- contrôle qualité ----------
    def _qc(self):
        if not os.environ.get("QC_CHECK"):
            return
        from manim import SingleStringMathTex, Text as _T
        W2, H2 = _cfg.frame_width / 2 - 0.08, _cfg.frame_height / 2 - 0.08
        boxes = []

        def leaves(m, out):
            """Textes « extérieurs » : on ne descend pas dans les morceaux d'un même Tex/MathTex."""
            if isinstance(m, (SingleStringMathTex, _T)):
                out.append(m)
                return
            for c in m.submobjects:
                leaves(c, out)
        found = []
        for m in self.mobjects:
            leaves(m, found)
        for sub in found:
            pts = [z for z in sub.family_members_with_points() if z.get_fill_opacity() > 0.3]
            if not pts:
                continue
            l, r_, b, t = sub.get_left()[0], sub.get_right()[0], sub.get_bottom()[1], sub.get_top()[1]
            name = getattr(sub, "tex_string", getattr(sub, "text", ""))[:50]
            if l < -W2 or r_ > W2 or b < -H2 or t > H2:
                self._log(f"HORS CADRE {name!r} [{l:.2f},{r_:.2f}]x[{b:.2f},{t:.2f}]")
            boxes.append((l, r_, b, t, name))
        for a in range(len(boxes)):
            for c in range(a + 1, len(boxes)):
                l1, r1, b1, t1, n1 = boxes[a]
                l2, r2, b2, t2, n2 = boxes[c]
                ox, oy = min(r1, r2) - max(l1, l2), min(t1, t2) - max(b1, b2)
                if ox > 0.04 and oy > 0.04:
                    self._log(f"CHEVAUCHEMENT {n1!r} / {n2!r} ({ox:.2f}x{oy:.2f})")

    def _log(self, msg):
        QC_LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(QC_LOG, "a") as f:
            f.write(f"{type(self).__name__} t={self.renderer.time:.1f}s: {msg}\n")


# ---------- équations ----------
def eq(tex, size=F_EQ, color=FG, at=None, colors=None, **kw):
    """Une équation (chaîne ou liste de morceaux), centrée horizontalement (à la hauteur `at` si donnée)."""
    parts = tex if isinstance(tex, (list, tuple)) else [tex]
    m = MathTex(*parts, font_size=size, color=color, **kw)
    if colors:
        for k, c in colors.items():
            m.set_color_by_tex(k, c)
    if at is not None:
        m.move_to(np.array([0, at, 0]) if np.isscalar(at) else at)
    return m


def tcol(m, mapping):
    """Colore des sous-chaînes TeX isolées (`substrings_to_isolate`)."""
    for k, c in mapping.items():
        m.set_color_by_tex(k, c)
    return m


def aligned(rows, size=F_EQ, buff=0.32, color=FG, sep="="):
    """Lignes (gauche, droite) alignées sur `sep`, bloc centré en x = 0. Renvoie un VGroup de MathTex(g, sep, d)."""
    lines = [MathTex(l, sep, r, font_size=size, color=color) for l, r in rows]
    for i, m in enumerate(lines):
        if i:
            m.next_to(lines[i - 1], DOWN, buff=buff)
        m.shift((0 - m[1].get_center()[0]) * RIGHT)
    g = VGroup(*lines)
    g.shift(-g.get_center()[0] * RIGHT)
    return g


def keybox(m, color=None, buff=0.22):
    return SurroundingRectangle(m, color=color or GOLD, buff=buff, corner_radius=0.12, stroke_width=2.5)


def label(text, size=F_TXT, color=FG):
    """Texte courant (pas de maths en mode inline sans $...$)."""
    return Tex(text, font_size=size, color=color)


def caption(text, size=F_NOTE, color=MUTED):
    return Tex(text, font_size=size, color=color)


def card(*lines, size=F_TXT, color=FG, buff=0.25):
    return VGroup(*[Tex(l, font_size=size, color=color) for l in lines]).arrange(DOWN, buff=buff)


# ---------- dessin ----------
def to_scene(ax, x, y):
    """Coordonnées (tableaux) → points de la scène, pour des Axes linéaires."""
    o = ax.c2p(0, 0); ex = ax.c2p(1, 0) - o; ey = ax.c2p(0, 1) - o
    x, y = np.atleast_1d(x), np.atleast_1d(y)
    return o + x[:, None] * ex + y[:, None] * ey


def curve(ax, xs, ys, color, width=3, opacity=1.0, smooth=False):
    m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
    pts = to_scene(ax, xs, ys)
    (m.set_points_smoothly if smooth else m.set_points_as_corners)(pts)
    return m


def plain_axes(xr, yr, w, h, xl=None, yl=None, fs=30, ticks=False):
    ax = Axes(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1], x_length=w, y_length=h, tips=False,
              axis_config=dict(color=MUTED, include_ticks=ticks, stroke_width=2))
    lab = VGroup()
    if xl:
        lab.add(MathTex(xl, font_size=fs, color=MUTED).next_to(ax.x_axis, RIGHT, buff=0.12))
    if yl:
        lab.add(MathTex(yl, font_size=fs, color=MUTED).next_to(ax.y_axis, UP, buff=0.12))
    return ax, lab


def lerp_color(c1, c2, t):
    from manim import interpolate_color
    return interpolate_color(ManimColor(c1), ManimColor(c2), float(np.clip(t, 0, 1)))


def diverging(v):
    """Valeur dans [-1, 1] → couleur (bleu, fond, rouge) : la carte de couleurs des champs scalaires."""
    v = float(np.clip(v, -1, 1))
    return lerp_color(BG, RED, v) if v >= 0 else lerp_color(BG, BLUE, -v)
