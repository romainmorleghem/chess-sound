"""Socle commun (vidéo « mécanique quantique dans l'espace des phases ») : chemins, style, voix, pendule et flots dans l'espace des phases.

Unités du dessin : m = ℓ = g = 1, donc H = p²/2 − cos θ (pendule), H = (p² + q²)/2 (ressort réduit).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "video"))
from common import style  # noqa: E402
style.setup()
from manim import config as _cfg  # noqa: E402
_cfg.disable_caching = True

import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402
from manim import (VGroup, Dot, Line, Arrow, Circle, Text, Tex, MathTex, Axes, DashedLine, ManimColor, VMobject,  # noqa: E402,F401
                   UP, DOWN, LEFT, RIGHT, ORIGIN, PI, UL, UR, DL, DR)
from common.style import BG, FG, MUTED, BAND, ACCENT, GOOD, POS, NEG  # noqa: E402,F401
from common.narrative import Narrated, NarratedCamera, PAUSE  # noqa: E402,F401

GOLD, RED, BLUE, GREEN, PURPLE = BAND, POS, NEG, GOOD, ACCENT
TEAL = ManimColor("#3FC8B4")


def ball(color=GOLD, r=0.13):
    return Dot(radius=r, color=color).set_z_index(3)


def ceiling(width=2.2, at=ORIGIN):
    base = Line(LEFT * width / 2, RIGHT * width / 2, color=MUTED, stroke_width=3).move_to(at)
    hatch = VGroup(*[Line(ORIGIN, 0.18 * (UP + RIGHT), color=MUTED, stroke_width=2).move_to(base.point_from_proportion(k / 10) + 0.09 * UP)
                     for k in range(11)])
    return VGroup(base, hatch)


def phase_axes(xr=(-PI, PI), yr=(-2.6, 2.6), w=6.4, h=4.4, xl=r"\theta", yl="p"):
    ax = Axes(x_range=[xr[0], xr[1], 1], y_range=[yr[0], yr[1], 1], x_length=w, y_length=h, tips=False,
              axis_config=dict(color=MUTED, include_ticks=False, stroke_width=2))
    lx = MathTex(xl, font_size=32, color=MUTED).next_to(ax.x_axis, RIGHT, buff=0.12)
    ly = MathTex(yl, font_size=32, color=MUTED).next_to(ax.y_axis, UP, buff=0.12)
    return ax, VGroup(lx, ly)


def to_scene(ax, x, y):
    """Coordonnées (tableaux) → points de la scène, pour des Axes linéaires."""
    o = ax.c2p(0, 0); ex = ax.c2p(1, 0) - o; ey = ax.c2p(0, 1) - o
    x, y = np.atleast_1d(x), np.atleast_1d(y)
    return o + x[:, None] * ex + y[:, None] * ey


# ---------- pendule : H = p²/2 − cos θ ----------
def H_pend(th, p):
    return 0.5 * p ** 2 - np.cos(th)


def pend_level(E, n=240):
    """Courbe de niveau H = E du pendule : liste de tableaux (θ, p) (une boucle si E < 1, deux branches sinon)."""
    if E < 1:
        u = np.linspace(0, 2 * np.pi, n)
        thm = np.arccos(-E)
        th = thm * np.sin(u)
        p = np.sign(np.cos(u)) * np.sqrt(np.maximum(2 * (E + np.cos(th)), 0))
        return [(th, p)]
    th = np.linspace(-np.pi, np.pi, n)
    p = np.sqrt(2 * (E + np.cos(th)))
    return [(th, p), (th, -p)]


def level_curves(ax, Es, color=GREEN, width=2.2, opacity=0.8, f=pend_level):
    g = VGroup()
    for E in Es:
        for th, p in f(E):
            c = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
            c.set_points_smoothly(to_scene(ax, th, p))
            g.add(c)
    return g


def pend_rhs(gamma=0.0):
    def f(t, y):
        n = len(y) // 2
        th, p = y[:n], y[n:]
        return np.concatenate([p, -np.sin(th) - gamma * p])
    return f


def flow(th0, p0, T, n=400, gamma=0.0, rhs=None):
    """Intègre en bloc N conditions initiales. Renvoie t (n,), θ (n, N), p (n, N)."""
    th0, p0 = np.atleast_1d(th0).astype(float), np.atleast_1d(p0).astype(float)
    N = len(th0)
    t = np.linspace(0, T, n)
    s = solve_ivp(rhs or pend_rhs(gamma), (0, T), np.concatenate([th0, p0]), t_eval=t, rtol=1e-9, atol=1e-11)
    return s.t, s.y[:N].T, s.y[N:].T


def sample(t, Y, s):
    """Interpolation linéaire au temps s de Y (n, N)."""
    k = np.clip(np.searchsorted(t, s) - 1, 0, len(t) - 2)
    a = (s - t[k]) / (t[k + 1] - t[k])
    return (1 - a) * Y[k] + a * Y[k + 1]


def shoelace(x, y):
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def pendulum_mob(c, R, th, color=GOLD):
    bob = c + R * np.array([np.sin(th), -np.cos(th), 0])
    return VGroup(Line(c, bob, color=FG, stroke_width=4), Dot(c, radius=0.06, color=FG),
                  Dot(bob, radius=0.17, color=color).set_z_index(3))


# ---------- voix : noms français en API, rythme plus posé ----------
import hashlib as _hl  # noqa: E402
import re as _re  # noqa: E402
from common import narrative as _nar  # noqa: E402
from manim import FadeOut as _FadeOut, ValueTracker as _VT  # noqa: E402

_nar.PRONOUNCE.update({r"\bLagrangians\b": "Lagranjians", r"\bLagrangian\b": "Lagranjian", r"\bNoether\b": "Nerter",
                       r"\bcovector": "co-vector", r"\bSchrödinger\b": "Shrohdinger"})
IPA = {"Haroche": "ɑːɹˈɔʃ", "Poisson": "pwɑːsˈɔ̃", "Legendre": "ləʒˈɑ̃dɹə", "Liouville": "ljuːvˈiːl", "Poincaré": "pwɛ̃kɑːɹˈeɪ",
       "Darboux": "dɑːɹbˈuː", "Cartan": "kɑːɹtˈɑ̃", "Lagrange": "ləɡɹˈɑ̃ʒ", "Gromov": "ɡɹˈoʊməf"}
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
GAP = 0.5           # silence après chaque phrase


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
                        with open("/tmp/claude-0/offscreen.log", "a") as f:
                            f.write(msg + "\n")

    def clock(self, rate=1.0):
        """Temps qui s'écoule tout seul (pendules, points de phase) pendant les phrases et les animations."""
        s = _VT(0)
        s.add_updater(lambda m, dt: m.increment_value(rate * dt))
        self.add(s)
        return s

    def clear(self, *mobs, hold=1.1):
        """Transition douce : on laisse lire, on efface, on respire."""
        self.wait(hold)
        self.play(*[_FadeOut(m) for m in mobs], run_time=0.9)
        self.wait(0.4)


# ---------- images de fonctions de Wigner dans des axes ----------
from manim import ImageMobject as _Img  # noqa: E402
from manim.constants import RESAMPLING_ALGORITHMS as _RS  # noqa: E402
from manim.utils.images import change_to_rgba_array as _rgba  # noqa: E402
from manim import Rectangle as _Rect  # noqa: E402


def image_on(ax, rgb, xr, yr):
    """Image (lignes = p décroissant) posée exactement sur le rectangle xr × yr des axes."""
    img = _Img(rgb)
    img.set_resampling_algorithm(_RS["bilinear"])
    a, b = ax.c2p(xr[0], yr[0]), ax.c2p(xr[1], yr[1])
    img.stretch_to_fit_width(b[0] - a[0]).stretch_to_fit_height(b[1] - a[1]).move_to((a + b) / 2)
    img.set_z_index(-1)
    return img


def set_rgb(img, rgb):
    img.pixel_array = _rgba(rgb)


def curve(ax, xs, ys, color, width=3):
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_as_corners(to_scene(ax, xs, ys))
    return m


def sign_legend(at, scale=1.0):
    """Petite légende : or = W > 0, bleu = W < 0."""
    from manim import Square
    g = VGroup(Square(0.22, fill_color=GOLD, fill_opacity=1, stroke_width=0), Tex(r"$W>0$", font_size=24),
               Square(0.22, fill_color=BLUE, fill_opacity=1, stroke_width=0), Tex(r"$W<0$", font_size=24))
    g.arrange(RIGHT, buff=0.12)
    g[2].shift(0.2 * RIGHT); g[3].shift(0.2 * RIGHT)
    return g.scale(scale).move_to(at)


def contour_mobs(ax, X, P, H, levels, color=GREEN, width=2, opacity=0.6):
    """Courbes de niveau de H (tableau sur la grille X, P) converties en VMobjects dans les axes."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig = plt.figure()
    cs = plt.contour(X, P, H, levels=levels)
    g = VGroup()
    for segs in cs.allsegs:
        for seg in segs:
            if len(seg) > 3:
                m = VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity)
                m.set_points_as_corners(to_scene(ax, seg[:, 0], seg[:, 1])); g.add(m)
    plt.close(fig)
    return g


def pend_panel(title, color, at, w=5.6, h=3.8):
    ax, lab = phase_axes(xr=(-PI, PI), yr=(-2.6, 2.6), w=w, h=h)
    ax.move_to(at); lab[0].next_to(ax.x_axis, RIGHT, buff=0.1); lab[1].next_to(ax.y_axis, UP, buff=0.1)
    t = Tex(title, font_size=30, color=color).next_to(ax, UP, buff=0.35)
    return ax, lab, t
