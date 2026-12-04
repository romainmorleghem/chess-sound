"""Épisode 03 — physique partagée (validée dans prototypes/ep03_validate.py) : espaces de Fock en matrices.

Bosons : M modes tronqués à n ≤ nmax (produit tensoriel). Fermions : M modes, Jordan–Wigner (signe (−1)^{Σ_{j<i} n_j}).
Le mode 1 est le plus à gauche du ket |n1 n2 n3⟩.
"""
from functools import reduce

import numpy as np


def _kron(ms):
    return reduce(np.kron, ms)


def boson_ops(M, nmax=3):
    d = nmax + 1
    a1 = np.diag(np.sqrt(np.arange(1, d)), 1)          # a|n⟩ = √n |n−1⟩
    I = np.eye(d)
    return [_kron([a1 if j == i else I for j in range(M)]) for i in range(M)], d


def fermion_ops(M):
    c1 = np.array([[0, 1], [0, 0]], dtype=float)        # c|1⟩ = |0⟩
    Z = np.diag([1.0, -1.0])                            # (−1)^n
    I = np.eye(2)
    return [_kron([Z] * i + [c1] + [I] * (M - i - 1)) for i in range(M)], 2


def ket(ns, d):
    """Vecteur de base |n1 n2 …⟩ (mode 1 = facteur le plus à gauche)."""
    v = np.zeros(d ** len(ns))
    idx = 0
    for n in ns:
        idx = idx * d + n
    v[idx] = 1.0
    return v


def read(v, M, d, tol=1e-12):
    """Liste [(amplitude, (n1, n2, …))] des composantes non nulles."""
    out = []
    for idx in np.flatnonzero(np.abs(v) > tol):
        ns, r = [], idx
        for _ in range(M):
            ns.append(r % d); r //= d
        out.append((v[idx], tuple(reversed(ns))))
    return out


# séquence d'échange de l'épisode : |110⟩ → |101⟩ → |011⟩ → |110⟩ (indices 0, 1, 2 = états 1, 2, 3)
EXCHANGE = [("a", 1), ("c", 2), ("a", 0), ("c", 1), ("a", 2), ("c", 0)]   # (annihile/crée, mode), appliqués dans cet ordre


def run_exchange(kind):
    """Applique la séquence à |110⟩ ; renvoie la liste des (amplitude, occupations) après chaque opérateur."""
    ops, d = (boson_ops(3, 2) if kind == "boson" else fermion_ops(3))
    v = ket((1, 1, 0), d)
    steps = []
    for what, i in EXCHANGE:
        A = ops[i] if what == "a" else ops[i].T
        v = A @ v
        steps.append(read(v, 3, d)[0])
    return steps


# densité à deux particules (ondes planes, boîte périodique de longueur L) : |Ψ|² = (1 ± cos((p − q)(x − y)))/L²
def pair_density(x, y, p, q, sign, L=1.0):
    phi = lambda k, z: np.exp(1j * k * z) / np.sqrt(L)                       # noqa: E731
    psi = (phi(p, x) * phi(q, y) + sign * phi(q, x) * phi(p, y)) / np.sqrt(2)
    return np.abs(psi) ** 2
