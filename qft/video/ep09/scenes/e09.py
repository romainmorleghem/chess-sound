"""Épisode 09 — physique partagée (validée dans prototypes/ep09_validate.py)."""
import numpy as np
from scipy.linalg import expm

# ---------- translations : U(a) = e^{−i p̂ a}, ψ → ψ(x − a)
XT = np.linspace(-12, 12, 2048, endpoint=False)
KT = 2 * np.pi * np.fft.fftfreq(len(XT), XT[1] - XT[0])


def packet(x0=-4.0, s=0.8, k0=3.0):
    return np.exp(-(XT - x0) ** 2 / (2 * s * s) + 1j * k0 * XT)


def translate_exact(psi, a):
    return np.fft.ifft(np.exp(-1j * KT * a) * np.fft.fft(psi))


def translate_steps(psi, a, N):
    """(1 − i p̂ δa)^N avec δa = a/N : chaque pas = 1 − δa d/dx (exact en impulsion)."""
    f = np.fft.fft(psi) * (np.abs(KT) < 15)          # le paquet n'a rien au-delà (évite l'amplification du bruit)
    return np.fft.ifft((1 - 1j * KT * a / N) ** N * f)


# ---------- générateurs (4-vecteurs, ordre t, x, y, z) et matrices de spin ½
E = lambda i, j: np.eye(4)[:, [i]] @ np.eye(4)[[j], :]        # noqa: E731
J = [1j * (-E(2, 3) + E(3, 2)), 1j * (E(1, 3) - E(3, 1)), 1j * (-E(1, 2) + E(2, 1))]
K = [-1j * (E(0, 1) + E(1, 0)), -1j * (E(0, 2) + E(2, 0)), -1j * (E(0, 3) + E(3, 0))]
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
JH = [s / 2 for s in SIG]                                       # spin ½


def rot4(th, i=2):
    return expm(-1j * J[i] * th).real


def boost4(phi, i=0):
    return expm(1j * K[i] * phi).real


def spin_half(th):
    return expm(-1j * JH[2] * th)


def polar_rotation(L):
    """Λ = B R (B boost symétrique, R rotation) : B = (Λ Λᵀ)^{1/2} ; renvoie R."""
    w, V = np.linalg.eigh(L @ L.T)
    Bm = (V * np.sqrt(w)) @ V.T
    return np.linalg.solve(Bm, L)


def wigner_angle(phi):
    """Boost le long de x, puis le long de y (rapidité φ chacun) : Λ = B·R ; angle de la rotation R autour de z."""
    R = polar_rotation(boost4(phi, 1) @ boost4(phi, 0))
    return np.arctan2(R[2, 1], R[1, 1]), R


def wigner_exact(phi):
    """Boosts perpendiculaires égaux : tan θ = sh²φ /(2 ch φ) (en valeur absolue)."""
    return np.arctan(np.sinh(phi) ** 2 / (2 * np.cosh(phi)))


def boost_loop(phi):
    """B_y(−φ) B_x(−φ) B_y(φ) B_x(φ) ≈ rotation e^{−iJ³θ}, θ = +φ² (au premier ordre, via [K¹, K²] = −iJ³)."""
    return boost4(-phi, 1) @ boost4(-phi, 0) @ boost4(phi, 1) @ boost4(phi, 0)


# ---------- champs 2D : scalaire et vecteur, tournés « mal » (positions seules) ou « bien » (positions + flèches)
def vec_field(X, Y, d=np.array([1.6, 0.4]), w=np.array([0.0, 1.0])):
    """Champ de vecteurs : bosse centrée en d, flèches alignées sur w (amplitude gaussienne)."""
    g = np.exp(-((X - d[0]) ** 2 + (Y - d[1]) ** 2) / 1.2)
    return g * w[0], g * w[1]
