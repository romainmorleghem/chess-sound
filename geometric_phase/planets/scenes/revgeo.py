"""Surfaces de révolution (axe z) et pendule de Foucault : géométrie pure, numpy seulement ; vérifié dans
geometric_phase/prototypes/validate_planets.py.

Une planète = un profil t ↦ (r(t), z(t)) tourné autour de l'axe z ; point X(t, v) = (r cos v, r sin v, z).
`sign` oriente la normale vers l'extérieur (le côté où l'on se tient). La planète tourne d'un tour par jour autour de
+z (v croissant).

Physique : un pendule lent voit tourner le sol à la vitesse Ω·n (composante de la rotation le long de SA verticale n).
Rotation du plan d'oscillation par rapport au sol, en un jour : 360° × n_z (horaire vu de l'extérieur si n_z > 0).
Géométrie : c'est le transport parallèle le long du parallèle ; et le long d'un méridien,
    Δ(n_z) × 2π = courbure totale ∬K dA de la bande traversée (Gauss–Bonnet pour une bande).
"""
import numpy as np

PI = np.pi


class Rev:
    def __init__(self, r, z, t0, t1, sign=1.0, name=""):
        self.r, self.z, self.t0, self.t1, self.sign, self.name = r, z, t0, t1, sign, name

    def d(self, f, t, h=1e-5):
        return (f(t + h) - f(t - h)) / (2 * h)

    def dd(self, f, t, h=1e-4):
        return (f(t + h) - 2 * f(t) + f(t - h)) / h ** 2

    def X(self, t, v):
        return np.array([self.r(t) * np.cos(v), self.r(t) * np.sin(v), self.z(t)])

    def normal(self, t, v):
        rp, zp = self.d(self.r, t), self.d(self.z, t)
        n = np.array([zp * np.cos(v), zp * np.sin(v), -rp])
        return self.sign * n / np.linalg.norm(n)

    def nz(self, t):
        return self.normal(t, 0.0)[2]

    def rate(self, t):
        """Rotation du plan d'oscillation par rapport au sol, en degrés par jour (signée)."""
        return 360.0 * self.nz(t)

    def meridian(self, t, v):
        """Tangente unitaire au méridien, dans le sens des t croissants."""
        T = np.array([self.d(self.r, t) * np.cos(v), self.d(self.r, t) * np.sin(v), self.d(self.z, t)])
        return T / np.linalg.norm(T)

    def north(self, t, v):
        """« Nord » : tangente au méridien orientée comme sur la Terre ((nord × est)·n < 0) ; sur le disque plat, c'est
        la direction du centre."""
        M = self.meridian(t, v)
        return M if np.dot(np.cross(M, self.east(t, v)), self.normal(t, v)) < 0 else -M

    def east(self, t, v):
        return np.array([-np.sin(v), np.cos(v), 0.0])

    def K(self, t):
        rp, zp = self.d(self.r, t), self.d(self.z, t)
        rpp, zpp = self.dd(self.r, t), self.dd(self.z, t)
        return zp * (rp * zpp - zp * rpp) / (self.r(t) * (rp ** 2 + zp ** 2) ** 2)

    def band_curvature(self, ta, tb, n=4000):
        """∬ K dA sur la bande ta ≤ t ≤ tb (radians)."""
        ts = np.linspace(ta, tb, n)
        ds = np.array([np.hypot(self.d(self.r, t), self.d(self.z, t)) for t in ts])
        f = np.array([self.K(t) * 2 * PI * self.r(t) for t in ts]) * ds
        return np.trapezoid(f, ts)


# ---------- les planètes (rayon typique ~ 1) ----------
def sphere():
    return Rev(lambda t: np.cos(t), lambda t: np.sin(t), -PI / 2, PI / 2, 1.0, "sphere")


def torus(a=1.0, b=0.45):
    """t = latitude sur le tube : 0 équateur extérieur, π/2 dessus, π équateur intérieur."""
    return Rev(lambda t: a + b * np.cos(t), lambda t: b * np.sin(t), -PI, PI, 1.0, "torus")


def pseudosphere(R=1.0):
    """Trompette (tractrice tournée), courbure −1/R² partout ; t = abscisse le long du méridien depuis le bord
    (t ≥ 0 : la corne supérieure) ; r = R e^{−t/R}."""
    def z(t):
        tt = np.maximum(t, 1e-9)
        r = R * np.exp(-tt / R)
        return R * (np.arccosh(R / r) - np.sqrt(1 - (r / R) ** 2))
    return Rev(lambda t: R * np.exp(-t / R), z, 0.0, 4.0, 1.0, "pseudosphere")


def rounded_cylinder(R=0.8, H=0.7, f=0.12):
    """Cylindre de rayon R, demi-hauteur H, arêtes arrondies (congé de rayon f) ; t = abscisse le long du profil :
    centre du dessous → bord du dessous → flanc → bord du dessus → centre du dessus."""
    L1, L2, L3 = R - f, PI * f / 2, 2 * (H - f)
    seg = np.cumsum([0, L1, L2, L3, L2, L1])

    def rz(t):
        t = float(np.clip(t, 0, seg[-1]))
        if t < seg[1]:
            return t, -H
        if t < seg[2]:
            a = -PI / 2 + (t - seg[1]) / f
            return L1 + f * np.cos(a), -H + f + f * np.sin(a)
        if t < seg[3]:
            return R, -H + f + (t - seg[2])
        if t < seg[4]:
            a = (t - seg[3]) / f
            return L1 + f * np.cos(a), H - f + f * np.sin(a)
        return L1 - (t - seg[4]), H

    s = Rev(lambda t: max(rz(t)[0], 1e-6), lambda t: rz(t)[1], 0.0, seg[-1], 1.0, "cylinder")
    s.seg = seg
    return s


def flat_disc(R=1.0):
    """Terre plate : disque z = 0 (on se tient dessus, normale +z) ; t = distance au centre."""
    return Rev(lambda t: t, lambda t: 0.0 * t, 0.0, R, -1.0, "disc")


def transport_heading(S, t, phi, n=20000):
    """Transport parallèle numérique le long du parallèle t, d'un angle φ (sens de rotation de la planète) ;
    renvoie le cap final mesuré depuis le nord, vers l'est (comme l'ép. 1)."""
    vs = np.linspace(0, phi, n + 1)
    w = S.north(t, 0.0)
    for v in vs[1:]:
        nn = S.normal(t, v)
        w = w - np.dot(w, nn) * nn
        w /= np.linalg.norm(w)
    M, E = S.north(t, phi), S.east(t, phi)
    return np.arctan2(np.dot(w, E), np.dot(w, M))          # cap : depuis le nord, vers l'est
