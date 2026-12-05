"""Épisode 07 — champs classiques sur réseau 1D (validés dans prototypes/ep07_validate.py).

Équation générale (une ou deux composantes) :  φ̈ = ∂²ₓφ − m²φ − (λ/6) φ³ − 4g|φ|²φ + J(x, t)
Schéma saute-mouton (Störmer–Verlet), boîte périodique de longueur L, N sites.
"""
import numpy as np

L_BOX, N_SITES = 40.0, 800
X = np.linspace(-L_BOX / 2, L_BOX / 2, N_SITES, endpoint=False)
DX = X[1] - X[0]


def lap(f):
    return (np.roll(f, 1, 0) - 2 * f + np.roll(f, -1, 0)) / DX ** 2


class Field:
    """φ de forme (N,) ou (N, 2). `source(t)` renvoie J(x, t) (même forme que φ) ou None."""

    def __init__(self, phi0, dphi0, m=0.0, lam=0.0, g=0.0, source=None, dt=0.02):
        self.m, self.lam, self.g, self.src, self.dt = m, lam, g, source, dt
        self.t = 0.0
        self.phi = np.array(phi0, dtype=float)
        a0 = self.acc(self.phi, 0.0)
        self.prev = self.phi - dt * np.asarray(dphi0, float) + 0.5 * dt * dt * a0   # φ(−dt) par Taylor

    def acc(self, f, t):
        a = lap(f) - self.m ** 2 * f
        if self.lam:
            a = a - self.lam / 6 * f ** 3
        if self.g:
            r2 = (f ** 2).sum(1, keepdims=True) if f.ndim == 2 else f ** 2
            a = a - 4 * self.g * r2 * f
        if self.src is not None:
            a = a + self.src(t)
        return a

    def step(self, n=1):
        for _ in range(n):
            new = 2 * self.phi - self.prev + self.dt ** 2 * self.acc(self.phi, self.t)
            self.prev, self.phi = self.phi, new
            self.t += self.dt
        return self.phi

    def velocity(self):
        return (self.phi - self.prev) / self.dt

    def energy(self):
        """H = Σ dx [½φ̇² + ½φ'² + ½m²φ² + λφ⁴/4! + g|φ|⁴] (estimation centrée, sans source)."""
        v = self.velocity()
        f = 0.5 * (self.phi + self.prev)
        grad = (np.roll(f, -1, 0) - f) / DX
        r2 = (f ** 2).sum(1) if f.ndim == 2 else f ** 2
        dens = 0.5 * (v ** 2).reshape(len(X), -1).sum(1) + 0.5 * (grad ** 2).reshape(len(X), -1).sum(1) \
            + 0.5 * self.m ** 2 * r2 + self.lam / 24 * r2 ** 2 + self.g * r2 ** 2
        return float(dens.sum() * DX)


def run(field, T, every):
    """Évolue jusqu'à T ; renvoie la liste des φ tous les `every` pas (copie)."""
    frames = [field.phi.copy()]
    n = int(round(T / field.dt))
    for _ in range(n // every):
        field.step(every)
        frames.append(field.phi.copy())
    return np.array(frames)


def gauss(x0, s=0.8, A=1.0):
    return A * np.exp(-(X - x0) ** 2 / (2 * s * s))


def mover(x0, s, A, v):
    """Impulsion de forme gaussienne lancée à la vitesse v (= ±1 pour un champ sans masse : φ̇ = −v φ')."""
    f = gauss(x0, s, A)
    return f, v * (X - x0) / (s * s) * f


def lattice_omega(k, m):
    return np.sqrt(m * m + (2 / DX) ** 2 * np.sin(k * DX / 2) ** 2)


def static_source(m, Q=1.0, s=0.15):
    """Solution statique de (−∂ₓ² + m²)φ = J sur le réseau, J = gaussienne étroite d'aire Q."""
    J = Q * np.exp(-X ** 2 / (2 * s * s)) / (np.sqrt(2 * np.pi) * s)
    k = 2 * np.pi * np.fft.fftfreq(N_SITES, DX)
    return np.fft.ifft(np.fft.fft(J) / ((2 / DX) ** 2 * np.sin(k * DX / 2) ** 2 + m * m)).real


def rotate(f, th):
    c, s = np.cos(th), np.sin(th)
    return np.stack([c * f[:, 0] - s * f[:, 1], s * f[:, 0] + c * f[:, 1]], 1)


def osc_source(Om=1.0, Tr=10.0, s=0.15):
    """Source ponctuelle oscillante J = δ(x) cos Ωt, allumée doucement (sin² sur Tr)."""
    J0 = np.exp(-X ** 2 / (2 * s * s)) / (np.sqrt(2 * np.pi) * s)
    return lambda t: J0 * np.cos(Om * t) * (np.sin(np.pi * t / (2 * Tr)) ** 2 if t < Tr else 1.0)
