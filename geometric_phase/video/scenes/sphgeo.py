"""Géométrie de l'épisode 1 (sphère unité ; numpy seulement ; tout est vérifié dans prototypes/validate.py).

Conventions : latitude lat, longitude lon (radians) ; repère local (N, E, n) = (nord, est, normale sortante).
Un vecteur tangent est repéré par son CAP ψ (angle depuis le nord, vers l'est : sens horaire vu de l'extérieur).

  transport le long du parallèle lat, vers l'est, d'un angle de longitude φ :  ψ(φ) = ψ0 + φ sin(lat)
  (le vecteur tourne de φ sin lat par rapport au nord local ; après un tour : 2π sin lat ; par rapport au vecteur
   de départ, l'holonomie vaut 2π − 2π sin lat = aire de la calotte au-dessus du parallèle, modulo 2π)

Cône tangent le long du parallèle lat (0 < lat < π/2) : sommet sur l'axe à la hauteur 1/sin(lat), génératrice
ℓ = cot(lat), demi-angle au sommet β = lat. Déroulé à plat : secteur de rayon ℓ et d'angle Θ = 2π sin(lat).
Dans le secteur, (u, v) = (distance au sommet, angle) ; un vecteur constant du plan = transport parallèle.
`cone_point(t, …)` déroule le cône de façon isométrique (t = 0 : cône tangent, t = 1 : secteur plat posé dans le plan
tangent à la sphère au point de contact du milieu du secteur).
"""
import numpy as np

PI = np.pi


def sph(lat, lon):
    return np.array([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)])


def east(lat, lon):
    return np.array([-np.sin(lon), np.cos(lon), 0.0])


def north(lat, lon):
    return np.array([-np.sin(lat) * np.cos(lon), -np.sin(lat) * np.sin(lon), np.cos(lat)])


def tangent(lat, lon, psi):
    """Vecteur tangent unitaire de cap ψ."""
    return np.cos(psi) * north(lat, lon) + np.sin(psi) * east(lat, lon)


def heading_parallel(lat, phi, psi0=0.0):
    """Cap du vecteur transporté le long du parallèle après une avancée φ vers l'est."""
    return psi0 + phi * np.sin(lat)


def holonomy_cap(lat):
    """Angle dont revient tourné le vecteur après un tour du parallèle = aire de la calotte nord (mod 2π)."""
    return (2 * PI * (1 - np.sin(lat))) % (2 * PI)


def transport_numeric(path, v0):
    """Transport parallèle discret (projection sur le plan tangent à chaque pas) le long de points de la sphère."""
    v = np.array(v0, float)
    for p in path[1:]:
        v = v - np.dot(v, p) * p
        v /= np.linalg.norm(v)
    return v


def great_circle(p, d, s):
    """Géodésique partant de p dans la direction tangente unitaire d, abscisse s (radians)."""
    return np.cos(s) * p + np.sin(s) * d


# ---------- ruban ----------
def tape_cylinder(lon, w):
    """Ruban droit posé sur l'équateur : il épouse le cylindre tangent (aucun pli)."""
    return np.array([np.cos(lon), np.sin(lon), w])


from functools import lru_cache


@lru_cache(maxsize=4096)
def _bump(la, target, k, lon_span):
    """Hauteur a des bosses h = a(1 − cos kφ)/2 telle que la rangée de latitude la ait la longueur `target`."""
    lons = np.linspace(0, lon_span, 1201)

    def length(a):
        h = a * (1 - np.cos(k * lons)) / 2
        dh = a * k * np.sin(k * lons) / 2
        return np.trapezoid(np.sqrt(((1 + h) * np.cos(la)) ** 2 + dh ** 2), lons)

    lo, hi = 0.0, 1.0
    if length(0.0) >= target:
        return 0.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if length(mid) < target else (lo, mid)
    return (lo + hi) / 2


def tape_wrinkled(lat, lon, w, W, lon_span, n_wr=9):
    """Ruban droit de demi-largeur W FORCÉ le long du parallèle lat (bord sud collé, w = −W) : chaque rangée garde la
    longueur du bord sud (papier inextensible), l'excès de papier (le nord est plus court) part en bourrelets radiaux.
    w ∈ [−W, W] ; la hauteur des bosses est calculée exactement (bissection sur la longueur)."""
    la = lat + w
    k = 2 * PI * n_wr / lon_span
    a = _bump(round(la, 9), lon_span * np.cos(lat - W), k, lon_span)
    h = a * (1 - np.cos(k * lon)) / 2
    return (1 + h) * sph(la, lon)


def wrinkle_excess(lat, W):
    return np.cos(lat - W) / np.cos(lat + W) - 1.0


# ---------- cône tangent et son déroulement ----------
def cone_slant(lat):
    return 1 / np.tan(lat)


def sector_angle(lat):
    return 2 * PI * np.sin(lat)


def _cone_raw(beta, u, chi):
    """Cône de sommet O, axe −z, demi-angle β ; point à la distance u du sommet, azimut χ."""
    return u * np.array([np.sin(beta) * np.cos(chi), np.sin(beta) * np.sin(chi), -np.cos(beta)])


def _beta(lat, t):
    s = np.sin(lat) + t * (1 - np.sin(lat))
    return np.arcsin(np.clip(s, 0, 1))


def _frame(lat, t, lon_mid):
    """Repère (point, e_u, e_v, n) du point de contact du milieu du secteur, dans le cône brut au temps t."""
    b, l = _beta(lat, t), cone_slant(lat)
    chi = lon_mid
    p = _cone_raw(b, l, chi)
    eu = p / np.linalg.norm(p)
    ev = np.array([-np.sin(chi), np.cos(chi), 0.0])
    return p, np.column_stack([eu, ev, np.cross(eu, ev)])


def cone_point(lat, t, u, v, lon_mid):
    """Point du cône (en cours de déroulement) correspondant au point (u, v) du secteur, v ∈ [0, Θ] ;
    v = Θ/2 est la génératrice qui reste fixe, posée sur la sphère au point de longitude lon_mid."""
    TH = sector_angle(lat)
    b = _beta(lat, t)
    chi = lon_mid + (v - TH / 2) / np.sin(b)
    raw = _cone_raw(b, u, chi)
    p_t, M_t = _frame(lat, t, lon_mid)
    p_0, M_0 = _frame(lat, 0.0, lon_mid)
    apex0 = np.array([0, 0, 1 / np.sin(lat)])
    return apex0 + p_0 + M_0 @ (M_t.T @ (raw - p_t))


def cone_vec(lat, t, u, v, lon_mid, d2):
    """Image sur le cône du vecteur constant d2 = (dx, dy) du plan du secteur, au point (u, v)."""
    h = 1e-5
    p = cone_point(lat, t, u, v, lon_mid)
    eu = (cone_point(lat, t, u + h, v, lon_mid) - p) / h
    ev = (cone_point(lat, t, u, v + h, lon_mid) - p) / (h * u)
    dr = d2[0] * np.cos(v) + d2[1] * np.sin(v)
    da = -d2[0] * np.sin(v) + d2[1] * np.cos(v)
    return dr * eu / np.linalg.norm(eu) + da * ev / np.linalg.norm(ev)
