"""Épisode 08 — physique partagée (validée dans prototypes/ep08_validate.py). ħ = c = 1."""
import numpy as np
from scipy.special import kv


# ---------- oscillateur (m = ω = 1) : état cohérent ; image de Schrödinger / de Heisenberg
def coherent_center(x0, p0, t):
    """Centre du paquet (Schrödinger) : la tache tourne dans le sens horaire dans le plan (x, p)."""
    return x0 * np.cos(t) + p0 * np.sin(t), -x0 * np.sin(t) + p0 * np.cos(t)


def heisenberg_axis(t):
    """x̂_H(t) = x̂ cos t + p̂ sin t : direction (cos t, sin t) dans le plan (x, p)."""
    return np.array([np.cos(t), np.sin(t)])


# ---------- oscillateur tronqué en matrices (pour les vérifications d'opérateurs)
def ladder(n=40):
    a = np.diag(np.sqrt(np.arange(1, n)), 1)
    x = (a + a.T) / np.sqrt(2)
    p = 1j * (a.T - a) / np.sqrt(2)
    H = a.T @ a + 0.5 * np.eye(n)
    return a, x, p, H


def U(H, t):
    w, V = np.linalg.eigh(H)
    return (V * np.exp(-1j * w * t)) @ V.conj().T


# ---------- amplitude hors du cône de lumière (1D) : A(x, t) = ∫ dp/2π e^{ipx − iE_p t}, E_p = √(p² + m²)
def amp_numeric(x, t, m=1.0, eps=0.2, P=160.0, n=64001):
    """Régularisée par e^{−ε E_p} (t → t − iε : particule de départ étalée sur ~ε)."""
    p = np.linspace(-P, P, n)
    E = np.sqrt(p * p + m * m)
    w = np.exp(-1j * E * (t - 1j * eps))
    dp = p[1] - p[0]
    return (np.exp(1j * np.outer(np.atleast_1d(x), p)) * w).sum(1) * dp / (2 * np.pi)


def amp_exact(x, t, m=1.0, eps=0.2):
    """Forme fermée : A = i m τ K1(m s)/(π s), τ = t − iε, s = √(x² − τ²)."""
    tau = t - 1j * eps
    s = np.sqrt(np.asarray(x, complex) ** 2 - tau ** 2)
    return 1j * m * tau * kv(1, m * s) / (np.pi * s)


# ---------- particule comprimée dans une boîte de taille L (masse m = 1)
def box_energy(L, m=1.0):
    return np.sqrt((np.pi / L) ** 2 + m * m)


L_PAIR = np.pi / np.sqrt(8.0)      # E − m = 2m  ⇔  π/L = √8 m
