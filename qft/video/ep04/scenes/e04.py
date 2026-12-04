"""Épisode 04 — physique partagée (validée dans prototypes/ep04_validate.py)."""
from functools import reduce

import numpy as np


# ---------- opérateur de champ dans une boîte 1D de longueur L, N modes p_m = 2πm/L (|m| ≤ M)
def kernel(x, M, L=1.0):
    """⟨y|ψ†(0)|0⟩ en y = x : (1/L) Σ_{|m|≤M} e^{i p_m x} (réel), noyau de Dirichlet ; → δ(x) quand M → ∞."""
    m = np.arange(-M, M + 1)
    return (np.cos(np.outer(x, 2 * np.pi * m / L))).sum(1) / L


# ---------- exemple à trois niveaux : H = E0 Σ d†d − (V/2) Σ_{p1 p2} d†_{p1} d_{p2} (une particule)
def three_level(V, E0=1.0):
    return E0 * np.eye(3) - V / 2 * np.ones((3, 3))


# ---------- liaisons fortes sur un anneau de N sites : H = −t Σ (c†_{j+1} c_j + h.c.)
def ring_H(N, t=1.0):
    H = np.zeros((N, N))
    for j in range(N):
        H[(j + 1) % N, j] = H[j, (j + 1) % N] = -t
    return H


def ring_evolve(psi0, times, N, t=1.0):
    w, U = np.linalg.eigh(ring_H(N, t))
    c = U.T @ psi0
    return [U @ (np.exp(-1j * w * tt) * c) for tt in times]


def E2d(kx, ky, t=1.0, a=1.0):
    return -2 * t * (np.cos(kx * a) + np.cos(ky * a))


# ---------- Fock fermions (Jordan–Wigner)
def fermion_ops(M):
    c1 = np.array([[0, 1], [0, 0]], dtype=float)
    Z = np.diag([1.0, -1.0])
    I = np.eye(2)
    return [reduce(np.kron, [Z] * i + [c1] + [I] * (M - i - 1)) for i in range(M)]


# ---------- Hubbard à deux sites, deux électrons de spins opposés
def hubbard2_ops(U, t=1.0):
    """H complet sur 4 modes (1↑, 1↓, 2↑, 2↓), construit à partir des opérateurs."""
    c = fermion_ops(4)
    H = np.zeros((16, 16))
    for s in (0, 1):                                   # spin
        a, b = c[0 + s], c[2 + s]                     # site 1, site 2
        H += -t * (a.T @ b + b.T @ a)
    n = [ci.T @ ci for ci in c]
    H += U * (n[0] @ n[1] + n[2] @ n[3])
    return H, c, n


def hubbard2_ground(U, t=1.0):
    """Énergie fondamentale (2 électrons, S_z = 0) et poids des configurations doublement occupées."""
    H, c, n = hubbard2_ops(U, t)
    N_up, N_dn = n[0] + n[2], n[1] + n[3]
    # restriction au secteur 1↑ 1↓
    idx = [i for i in range(16) if abs(N_up[i, i] - 1) < 1e-9 and abs(N_dn[i, i] - 1) < 1e-9]
    Hs = H[np.ix_(idx, idx)]
    w, v = np.linalg.eigh(Hs)
    g = v[:, 0]
    D = (n[0] @ n[1] + n[2] @ n[3])[np.ix_(idx, idx)]
    return w[0], float(g @ D @ g), w


def hubbard2_formula(U, t=1.0):
    return U / 2 - 0.5 * np.sqrt(U * U + 16 * t * t)


def hubbard2_weights(U, t=1.0):
    """Poids du fondamental (2 électrons, S_z = 0) sur les 4 configurations
    [↑↓ sur 1], [↑ sur 1, ↓ sur 2], [↓ sur 1, ↑ sur 2], [↑↓ sur 2] ; modes (1↑, 1↓, 2↑, 2↓), bit = occupé."""
    H, c, n = hubbard2_ops(U, t)
    occ = lambda i: [(i >> (3 - m)) & 1 for m in range(4)]                     # noqa: E731
    idx = [i for i in range(16) if occ(i)[0] + occ(i)[2] == 1 and occ(i)[1] + occ(i)[3] == 1]
    w, v = np.linalg.eigh(H[np.ix_(idx, idx)])
    g = v[:, 0] ** 2
    lab = {(1, 1, 0, 0): 0, (1, 0, 0, 1): 1, (0, 1, 1, 0): 2, (0, 0, 1, 1): 3}
    out = np.zeros(4)
    for k, i in enumerate(idx):
        out[lab[tuple(occ(i))]] = g[k]
    return out
