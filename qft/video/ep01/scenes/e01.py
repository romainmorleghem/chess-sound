"""Épisode 01 — physique partagée par les séquences (validée dans prototypes/ep01_validate.py)."""
import numpy as np

# ---------- Fermat : A = (0, A_H) dans l'air, B = (D, −B_H) dans le verre, interface y = 0
N1, N2, A_H, B_H, D = 1.0, 1.5, 2.0, 2.0, 4.0


def travel(x):
    return N1 * np.hypot(A_H, x) + N2 * np.hypot(B_H, D - x)


def x_star():
    from scipy.optimize import brentq
    return brentq(lambda x: N1 * x / np.hypot(A_H, x) - N2 * (D - x) / np.hypot(B_H, D - x), 0, D, xtol=1e-14)


# ---------- chute libre : m = 1, g = 2, τ = 2, x(0) = x(τ) = 0
M, G, TAU = 1.0, 2.0, 2.0
TT = np.linspace(0, TAU, 4001)


def trap(y, x):
    return float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)


def x_cl(t):
    return G / 2 * t * (TAU - t)


def eta(t, n=1):
    return np.sin(n * np.pi * t / TAU)


def averages(x, t=TT, V=lambda x: M * G * x):
    """(T̄, V̄) d'un trajet x(t) échantillonné sur t."""
    v = np.gradient(x, t)
    tau = t[-1] - t[0]
    return trap(0.5 * M * v ** 2, t) / tau, trap(V(x), t) / tau


def action(x, t=TT, V=lambda x: M * G * x):
    Tb, Vb = averages(x, t, V)
    return (t[-1] - t[0]) * (Tb - Vb)


# ---------- descente de l'action discrète (solution exacte du flot de gradient linéaire)
class ActionFlow:
    """S = Σ m (x_{i+1} − x_i)²/(2 dt) − m g x_i dt, extrémités fixées à 0 ; x(s) = x* + e^{−A s}(x0 − x*)."""

    def __init__(self, n=14, seed=3):
        self.t = np.linspace(0, TAU, n + 2)
        dt = self.t[1] - self.t[0]
        A = (np.diag(2 * np.ones(n)) - np.diag(np.ones(n - 1), 1) - np.diag(np.ones(n - 1), -1)) * M / dt
        self.xs = np.linalg.solve(A, M * G * dt * np.ones(n))
        self.w, self.U = np.linalg.eigh(A)
        rng = np.random.default_rng(seed)
        self.x0 = rng.uniform(-0.4, 1.6, n)
        self.dt = dt

    def at(self, s):
        c = self.U.T @ (self.x0 - self.xs)
        inner = self.xs + self.U @ (np.exp(-self.w * s) * c)
        return np.r_[0.0, inner, 0.0]

    def S(self, x):
        return float(np.sum(M * np.diff(x) ** 2 / (2 * self.dt)) - np.sum(M * G * x[1:-1] * self.dt))


# ---------- paquet de Klein–Gordon (même construction qu'à l'épisode 00)
class Packet:
    def __init__(self, x0, k0, s, m=1.0, nk=161):
        self.k = np.linspace(k0 - 6 / s, k0 + 6 / s, nk)
        self.w = np.sqrt(self.k ** 2 + m * m)
        a = np.exp(-(self.k - k0) ** 2 * s * s / 2) * np.exp(-1j * self.k * x0)
        self.a = a / np.abs(a).sum()

    def __call__(self, x, t):
        return (self.a[None, :] * np.exp(1j * (np.outer(x, self.k) - self.w[None, :] * t))).sum(1).real
