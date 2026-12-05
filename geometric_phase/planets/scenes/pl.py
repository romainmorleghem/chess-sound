"""Socle des scènes « autres planètes » : accès au socle commun (sc.py de l'ép. 1), planètes prêtes à dessiner,
journée animée (les pendules tournent chacun à leur vitesse)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "video" / "scenes"))
from sc import Narrated, np, VGroup, Tex, MathTex, FG, MUTED, VEC, PURPLE, TEAL, UP, DOWN, LEFT, RIGHT, ORIGIN  # noqa
from manim import ValueTracker, always_redraw, linear, ManimColor, FadeIn, FadeOut  # noqa: E402
import revgeo as rg  # noqa: E402
import draw3d as d3  # noqa: E402

PI = np.pi
COL = {"sphere": ManimColor("#3B6EA5"), "disc": ManimColor("#7C9A6B"), "cylinder": ManimColor("#7C9A6B"),
       "torus": ManimColor("#C98A4B"), "pseudosphere": ManimColor("#5E7FB8")}


def samples(S, nt=48):
    """Échantillonnage en t adapté (le cylindre a des morceaux de tailles très différentes)."""
    if S.name == "cylinder":
        sg = S.seg
        parts = [np.linspace(sg[k], sg[k + 1], n) for k, n in zip(range(5), (6, 9, 8, 9, 6))]
        return np.concatenate([parts[0]] + [p[1:] for p in parts[1:]])
    if S.name == "pseudosphere":
        return np.linspace(0.0, 2.8, 44)
    return np.linspace(S.t0, S.t1, nt + 1)


class Planet:
    def __init__(self, S, cam, color=None, nv=72):
        self.S, self.cam, self.nv = S, cam, nv
        self.color = color or COL[S.name]

    def body(self, kmax=None):
        m = d3.surface(self.S, self.cam, color=self.color, ts=samples(self.S), nv=self.nv, kmax=kmax)
        return m.set_z_index(-1 if kmax else -2)          # la surface reste toujours sous les pendules et les textes

    def place(self, t, v):
        return self.cam.p(self.S.X(t, v))


class Day:
    """Une journée : les pendules (t, v) tournent de 360°·n_z ; `self.t` va de 0 à 1."""

    def __init__(self, planet, spots, size=0.2):
        self.p, self.spots, self.size = planet, spots, size
        self.t = ValueTracker(0.0)
        self.mobs = VGroup(*[always_redraw(lambda t=t, v=v: d3.station(
            planet.S, planet.cam, t, v, 2 * PI * self.t.get_value() * planet.S.nz(t), size)) for t, v in spots])

    def labels(self, offsets, fs=30, color=VEC):
        out = VGroup()
        for (t, v), off in zip(self.spots, offsets):
            r = self.p.S.rate(t)
            txt = f"{abs(r):.0f}" + r"^\circ" + (r"\ \circlearrowleft" if r < -0.5 else "")
            out.add(MathTex(txt, font_size=fs, color=color).move_to(self.p.place(t, v) + np.array([off[0], off[1], 0])))
        return out


def clock(day, at, fs=30):
    return always_redraw(lambda: Tex(f"day: {day.t.get_value():.2f}", font_size=fs, color=MUTED).move_to(at))
