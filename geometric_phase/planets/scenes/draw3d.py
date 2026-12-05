"""Dessin « 3D » maison dans une scène 2D : caméra orthographique fixe, facettes éclairées (Lambert), tri du plus
loin au plus proche (peintre), faces arrière retirées. Plus stable que le moteur 3D de manim pour des surfaces qui se
recouvrent (donut). Les stations (pendules) sont dessinées en projetant leur disque posé dans le plan tangent."""
import numpy as np
from manim import VGroup, Polygon, VMobject, ManimColor, interpolate_color, Line
import revgeo as rg

PI = np.pi
GOLDC = ManimColor("#F2B544")
WHITE = ManimColor("#ECECEC")
POS = ManimColor("#E0644F")       # courbure > 0
NEG = ManimColor("#4F8FE0")       # courbure < 0
FLAT = ManimColor("#9AA3AE")      # courbure nulle
SHADOW = ManimColor("#0E1116")


class Cam:
    def __init__(self, elev=25, azim=-90, scale=1.0, center=(0.0, 0.0)):
        e, a = np.radians(elev), np.radians(azim)
        self.view = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])   # vers la caméra
        self.right = np.array([-np.sin(a), np.cos(a), 0.0])
        self.up = np.cross(self.view, self.right)
        self.s, self.c = scale, np.array([center[0], center[1], 0.0])
        self.light = self.view * 0.55 + self.up * 0.6 - self.right * 0.45
        self.light /= np.linalg.norm(self.light)

    def p(self, X):
        return self.c + self.s * np.array([np.dot(X, self.right), np.dot(X, self.up), 0.0])

    def depth(self, X):
        return np.dot(X, self.view)


def shade(color, n, cam, amb=0.32):
    k = amb + (1 - amb) * max(0.0, float(np.dot(n, cam.light)))
    return interpolate_color(SHADOW, color, min(1.0, k))


def curvature_color(K, kmax):
    x = np.clip(K / kmax, -1, 1)
    return interpolate_color(FLAT, POS, x) if x >= 0 else interpolate_color(FLAT, NEG, -x)


def surface(S, cam, nt=48, nv=72, color=FLAT, ts=None, kmax=None, opacity=1.0, vrange=(0, 2 * PI), cull=True):
    """Facettes d'une surface de révolution, triées ; couleur unie (`color`) ou carte de courbure (`kmax`)."""
    ts = np.linspace(S.t0, S.t1, nt + 1) if ts is None else ts
    vs = np.linspace(vrange[0], vrange[1], nv + 1)
    P = np.array([[S.X(t, v) for v in vs] for t in ts])
    faces = []
    for i in range(len(ts) - 1):
        tm = (ts[i] + ts[i + 1]) / 2
        base = curvature_color(S.K(tm), kmax) if kmax else color
        for j in range(len(vs) - 1):
            q = [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]]
            vm = (vs[j] + vs[j + 1]) / 2
            n = S.normal(tm, vm)
            if cull and np.dot(n, cam.view) < -0.02:
                continue
            c = np.mean(q, axis=0)
            col = shade(base, n, cam)
            faces.append((cam.depth(c), Polygon(*[cam.p(x) for x in q], fill_color=col, fill_opacity=opacity,
                                                stroke_color=col, stroke_width=0.6, stroke_opacity=opacity)))
    faces.sort(key=lambda f: f[0])
    return VGroup(*[f[1] for f in faces])


def curve(S, cam, pts_tv, color, width=3, opacity=1.0, lift=0.01):
    """Courbe posée sur la surface ; les morceaux sur des faces tournées vers l'arrière sont omis."""
    out, run = VGroup(), []
    for t, v in pts_tv:
        n = S.normal(t, v)
        if np.dot(n, cam.view) < 0:
            if len(run) > 1:
                out.add(VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners(run))
            run = []
        else:
            run.append(cam.p(S.X(t, v) + lift * n))
    if len(run) > 1:
        out.add(VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners(run))
    return out


def station(S, cam, t, v, heading, size=0.28, swing=True, north=True, opacity=1.0):
    """Pendule posé en (t, v) : sol (disque), nord (flèche blanche), plan d'oscillation (trait or) de cap `heading`."""
    X, n = S.X(t, v), S.normal(t, v)
    N, E = S.north(t, v), S.east(t, v)
    X = X + 0.012 * n
    g = VGroup()
    ring = [cam.p(X + size * (np.cos(a) * N + np.sin(a) * E)) for a in np.linspace(0, 2 * PI, 48)]
    g.add(Polygon(*ring, fill_color=WHITE, fill_opacity=0.18 * opacity, stroke_color=WHITE, stroke_width=1.5,
                  stroke_opacity=0.7 * opacity))
    if north:
        tip, base = X + 0.95 * size * N, X + 0.6 * size * N
        w = 0.16 * size * E
        g.add(Polygon(cam.p(X + 0.035 * size * E), cam.p(base + 0.035 * size * E), cam.p(base + w), cam.p(tip),
                      cam.p(base - w), cam.p(base - 0.035 * size * E), cam.p(X - 0.035 * size * E),
                      fill_color=WHITE, fill_opacity=0.85 * opacity, stroke_width=0))
    if swing:
        d = np.cos(heading) * N + np.sin(heading) * E
        s = np.cross(n, d)
        L, W = 0.95 * size, 0.07 * size
        g.add(Polygon(cam.p(X - L * d + W * s), cam.p(X + L * d + W * s), cam.p(X + L * d - W * s),
                      cam.p(X - L * d - W * s), fill_color=GOLDC, fill_opacity=opacity, stroke_width=0))
    return g


def axis(cam, zbot, ztop, color=WHITE, width=3, opacity=0.8):
    return Line(cam.p(np.array([0, 0, zbot])), cam.p(np.array([0, 0, ztop])), stroke_color=color, stroke_width=width,
                stroke_opacity=opacity)


def spin_arrow(cam, z, radius, color=WHITE, width=3):
    """Flèche courbe autour de l'axe (sens de rotation : v croissant)."""
    pts = [cam.p(np.array([radius * np.cos(a), radius * np.sin(a), z])) for a in np.linspace(-2.2, 1.9, 40)]
    m = VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)
    a = 1.9
    tip = cam.p(np.array([radius * np.cos(a + 0.35), radius * np.sin(a + 0.35), z]))
    b = pts[-1]
    d = tip - b
    nrm = np.array([-d[1], d[0], 0]) / (np.linalg.norm(d) + 1e-9)
    head = Polygon(tip, b + 0.45 * np.linalg.norm(d) * nrm, b - 0.45 * np.linalg.norm(d) * nrm, fill_color=color,
                   fill_opacity=1, stroke_width=0)
    return VGroup(m, head)
