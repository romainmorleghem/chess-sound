"""Épisode 02 — physique partagée (validée dans prototypes/ep02_validate.py). Unités ħ = m = ω = 1 ; chaîne m = K = a = 1."""
import numpy as np


def psi(n, x):
    """Fonctions propres normalisées de l'oscillateur (récurrence stable des fonctions de Hermite)."""
    x = np.asarray(x, dtype=float)
    if n < 0:
        return np.zeros_like(x)
    p0 = np.pi ** -0.25 * np.exp(-x * x / 2)
    if n == 0:
        return p0
    p1 = np.sqrt(2) * x * p0
    for k in range(2, n + 1):
        p0, p1 = p1, np.sqrt(2 / k) * x * p1 - np.sqrt((k - 1) / k) * p0
    return p1


def deriv(f, x):
    return np.gradient(f, x, edge_order=2)


def raise_op(f, x):
    """a† = (x − d/dx)/√2."""
    return (x * f - deriv(f, x)) / np.sqrt(2)


def lower_op(f, x):
    """a = (x + d/dx)/√2."""
    return (x * f + deriv(f, x)) / np.sqrt(2)


# ---------- chaîne périodique (m = K = a = 1)
def omega_k(k):
    return 2 * np.abs(np.sin(np.asarray(k) / 2))


def chain_modes(u0):
    """Décomposition d'un déplacement initial (vitesses nulles) en modes de Fourier u_j = Σ_k c_k e^{ikj}."""
    N = len(u0)
    m = np.arange(-(N // 2) + 1, N // 2 + 1) if N % 2 == 0 else np.arange(-(N // 2), N // 2 + 1)
    k = 2 * np.pi * m / N
    j = np.arange(N)
    c = np.array([(u0 * np.exp(-1j * kk * j)).sum() / N for kk in k])
    return {"k": k, "c": c, "N": N}


def chain_evolve(modes, t, only=None):
    """u_j(t) = Σ_k c_k cos(ω_k t) e^{ikj} (exact) ; `only` = liste d'indices de modes à garder."""
    N = modes["N"]
    j = np.arange(N)
    u = np.zeros(N, dtype=complex)
    for i, (k, c) in enumerate(zip(modes["k"], modes["c"])):
        if only is not None and i not in only:
            continue
        u += c * np.cos(omega_k(k) * t) * np.exp(1j * k * j)
    return u.real
