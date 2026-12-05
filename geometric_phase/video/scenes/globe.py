"""Dessin du globe pour les scènes 3D de l'épisode 1 (manim, Cairo).

Le moteur 3D de Cairo trie mal une surface posée sur la sphère (trous, morceaux). Règle : la sphère est dessinée
d'abord ; tout ce qui est posé dessus (ruban, cône, flèches, courbes) est fait de facettes plates avec un z_index
plus grand, et les facettes cachées derrière la sphère sont omises (test avec la direction de la caméra).
"""
import numpy as np
from manim import (VGroup, Polygon, Sphere, VMobject, ManimColor, DEGREES, Line)
import sphgeo as g

R = 2.2
PAPER = ManimColor("#EDE6D3")
OCEAN = ManimColor("#1F3B5C")
GRID = ManimColor("#6F8AA8")
PI = np.pi


def view_dir(phi, theta):
    """Direction (unitaire) de la caméra manim pour les angles φ, θ."""
    return np.array([np.sin(phi) * np.cos(theta), np.sin(phi) * np.sin(theta), np.cos(phi)])


def hidden(p, view, r=R):
    """Le point p (coordonnées de la scène, sphère centrée en 0) est-il caché par la sphère ?"""
    d = np.dot(p, view)
    return d < 0 and np.linalg.norm(p - d * view) < r * 0.999


def globe(view=None, res=(24, 48), parallels=(-60, -30, 0, 30, 60), meridians=range(0, 180, 30), opacity=1.0):
    """Sphère opaque + quadrillage (la moitié arrière du quadrillage est omise : passer la direction de la caméra)."""
    s = Sphere(radius=R, resolution=res, fill_opacity=opacity, stroke_width=0, checkerboard_colors=False,
               fill_color=OCEAN)
    return VGroup(s, grid(parallels, meridians, view))


def grid(parallels=(-60, -30, 0, 30, 60), meridians=range(0, 180, 30), view=None):
    gr = VGroup()
    for la in np.radians(parallels):
        gr.add(polyline([R * 1.002 * g.sph(la, t) for t in np.linspace(0, 2 * PI, 121)], GRID, 1.2, 0.55, view))
    for lo in np.radians(list(meridians)):
        gr.add(polyline([R * 1.002 * np.array([np.cos(t) * np.cos(lo), np.cos(t) * np.sin(lo), np.sin(t)])
                         for t in np.linspace(0, 2 * PI, 121)], GRID, 1.2, 0.55, view))
    return gr


def polyline(pts, color, width=3, opacity=1.0, view=None, z=1):
    """Courbe en segments ; avec `view`, les morceaux cachés par la sphère sont omis."""
    out = VGroup()
    run = []
    for p in pts:
        if view is not None and hidden(p, view):
            if len(run) > 1:
                out.add(VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners(run))
            run = []
        else:
            run.append(p)
    if len(run) > 1:
        out.add(VMobject(stroke_color=color, stroke_width=width, stroke_opacity=opacity).set_points_as_corners(run))
    return out.set_z_index(z)


def mesh(fn, us, vs, color, opacity=1.0, view=None, z=2, stroke=0.6):
    """Surface en facettes plates (dessinée après la sphère) ; facettes cachées par la sphère omises."""
    P = np.array([[fn(u, v) for v in vs] for u in us])
    faces = []
    for i in range(len(us) - 1):
        for j in range(len(vs) - 1):
            q = [P[i, j], P[i + 1, j], P[i + 1, j + 1], P[i, j + 1]]
            c = np.mean(q, axis=0)
            if view is not None and hidden(c, view):
                continue
            faces.append((np.dot(c, view) if view is not None else 0.0, q))
    faces.sort(key=lambda f: f[0])                   # du plus loin au plus proche (peintre)
    out = VGroup(*[Polygon(*q, fill_color=color, fill_opacity=opacity, stroke_width=stroke, stroke_color=color,
                           stroke_opacity=opacity) for _, q in faces])
    return out.set_z_index(z)


def flat_arrow(p, d, n, color, length=0.7, width=0.07, head=0.22, z=4, opacity=1.0):
    """Flèche plate posée dans le plan de normale n, partant de p dans la direction d (coordonnées de la scène)."""
    d = np.asarray(d, float)
    d = d - np.dot(d, n) * n
    d /= np.linalg.norm(d)
    s = np.cross(n, d)
    tip = p + length * d
    b = tip - head * d
    shaft = Polygon(p + width / 2 * s, b + width / 2 * s, b - width / 2 * s, p - width / 2 * s,
                    fill_color=color, fill_opacity=opacity, stroke_width=0)
    hd = Polygon(tip, b + 1.1 * head * s * 0.62, b - 1.1 * head * s * 0.62, fill_color=color, fill_opacity=opacity,
                 stroke_width=0)
    return VGroup(shaft, hd).set_z_index(z)


def tarrow(lat, lon, psi, color, length=0.7, lift=1.006, **kw):
    """Flèche tangente à la sphère au point (lat, lon), de cap ψ (depuis le nord, vers l'est)."""
    p = R * lift * g.sph(lat, lon)
    return flat_arrow(p, g.tangent(lat, lon, psi), g.sph(lat, lon), color, length, **kw)
