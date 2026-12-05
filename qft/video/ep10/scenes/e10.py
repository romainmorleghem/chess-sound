"""Épisode 10 — physique partagée (validée dans prototypes/ep10_validate.py).

Champ scalaire réel 1D sur réseau :  φ̈ = φ'' − m²(x, t) φ − (λ/6) φ³   (saute-mouton, boîte périodique)
Densités : 𝓗 = ½φ̇² + ½φ'² + ½m²φ² + λφ⁴/24 ;  quantité de mouvement 𝒫 = −φ̇ φ' ;  flux d'énergie S = −φ̇ φ'.
"""
import numpy as np

L_BOX, N = 120.0, 2400
X = np.linspace(-L_BOX / 2, L_BOX / 2, N, endpoint=False)
DX = X[1] - X[0]


def dxc(f):
    return (np.roll(f, -1) - np.roll(f, 1)) / (2 * DX)


def lap(f):
    return (np.roll(f, 1) - 2 * f + np.roll(f, -1)) / DX ** 2


class Lattice:
    def __init__(self, phi0, v0, m2=lambda x, t: 1.0 + 0 * x, lam=0.0, dt=0.01):
        self.m2, self.lam, self.dt, self.t = m2, lam, dt, 0.0
        self.phi = phi0.astype(float).copy()
        self.prev = self.phi - dt * v0 + 0.5 * dt * dt * self.acc(self.phi, 0.0)

    def acc(self, f, t):
        return lap(f) - self.m2(X, t) * f - self.lam / 6 * f ** 3

    def step(self, n=1):
        for _ in range(n):
            new = 2 * self.phi - self.prev + self.dt ** 2 * self.acc(self.phi, self.t)
            self.prev, self.phi = self.phi, new
            self.t += self.dt

    def fields(self):
        """(φ, φ̇) au demi-pas (estimation centrée)."""
        return 0.5 * (self.phi + self.prev), (self.phi - self.prev) / self.dt

    def densities(self):
        f, v = self.fields()
        g = dxc(f)
        H = 0.5 * v * v + 0.5 * g * g + 0.5 * self.m2(X, self.t - self.dt / 2) * f * f + self.lam / 24 * f ** 4
        P = -v * g
        return H, P

    def totals(self):
        H, P = self.densities()
        E, Pt = H.sum() * DX, P.sum() * DX
        return E, Pt, (X * H).sum() * DX / E


def run(lat, T, every):
    out = []
    n = int(round(T / lat.dt))
    for k in range(n // every + 1):
        H, P = lat.densities()
        f, _ = lat.fields()
        out.append((lat.t, f.copy(), H.copy(), *lat.totals()))
        if k < n // every:
            lat.step(every)
    return out


def mover(x0, s, A, v):
    """Paquet lancé à la vitesse v (approximation : forme gaussienne, φ̇ = −v φ')."""
    f = A * np.exp(-(X - x0) ** 2 / (2 * s * s))
    return f, v * (X - x0) / (s * s) * f


def bump_mass(x, t):
    """Masse dépendant de la position : m² = 1 + 3 e^{−x²/2} (une « colline » brise l'invariance par translation)."""
    return 1.0 + 3.0 * np.exp(-x ** 2 / 2)


def pulsing_mass(x, t):
    """Masse dépendant du temps : m² = 1 + 0.4 sin(2t) (brise l'invariance par translation dans le temps)."""
    return 1.0 + 0.4 * np.sin(2 * t) + 0 * x


# ---------- mécanique : potentiel central vs non central (RK4)
def orbit(V_grad, r0, v0, T=30.0, n=30000):
    dt = T / n
    s = np.r_[r0, v0].astype(float)
    out = np.zeros((n + 1, 4)); out[0] = s
    f = lambda s: np.r_[s[2:], -V_grad(s[:2])]                     # noqa: E731
    for i in range(n):
        k1 = f(s); k2 = f(s + dt / 2 * k1); k3 = f(s + dt / 2 * k2); k4 = f(s + dt * k3)
        s = s + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out[i + 1] = s
    return out


def grad_central(r):              # V = ½ r² + ¼ r⁴ (symétrie de rotation)
    return r * (1 + r @ r)


def grad_aniso(r):                # V = ½ (x² + 4y²)/... + ¼ r⁴ : pas de symétrie de rotation
    return np.array([r[0], 2.5 * r[1]]) + r * (r @ r)


def ang_mom(s):
    return s[:, 0] * s[:, 3] - s[:, 1] * s[:, 2]


def energy(s, aniso):
    r2 = s[:, 0] ** 2 + s[:, 1] ** 2
    V = (0.5 * (s[:, 0] ** 2 + 2.5 * s[:, 1] ** 2) if aniso else 0.5 * r2) + 0.25 * r2 ** 2
    return 0.5 * (s[:, 2] ** 2 + s[:, 3] ** 2) + V
