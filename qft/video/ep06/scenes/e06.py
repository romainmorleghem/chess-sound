"""Épisode 06 — physique partagée (validée dans prototypes/ep06_validate.py). Unités ħ = c = 1, 1D en espace."""
import numpy as np

M = 1.0


def E_of(p, m=M):
    return np.sqrt(p * p + m * m)


class KGPacket:
    """φ(x, t) = Σ_p [a(p) e^{−i(E t − p x)} + b(p) e^{+i(E t − p x)}], E = √(p² + m²) (somme discrète exacte)."""

    def __init__(self, a, b, p0=1.0, s=0.8, x0=0.0, xb=None, np_=961, m=M):
        # somme discrète sur p : φ est périodique en x, de période 2π/Δp ≈ 400 ici (bien plus large que les fenêtres utilisées)
        """a, b : poids des fréquences positives / négatives ; x0 (resp. xb) : centre initial de chaque partie."""
        self.p = np.linspace(p0 - 6 / s, p0 + 6 / s, np_)
        self.E = E_of(self.p, m)
        g = np.exp(-(self.p - p0) ** 2 * s * s / 2)
        xb = x0 if xb is None else xb
        dp = self.p[1] - self.p[0]
        self.A = a * g * np.exp(-1j * self.p * x0) * dp / (2 * np.pi)
        self.B = b * g * np.exp(+1j * self.p * xb) * dp / (2 * np.pi)          # e^{−ip(x − xb)} : centré en xb

    def phi(self, x, t):
        ph = np.outer(x, self.p)
        return ((self.A * np.exp(-1j * (self.E * t - ph))).sum(1) + (self.B * np.exp(1j * (self.E * t - ph))).sum(1))

    def dphi_dt(self, x, t):
        ph = np.outer(x, self.p)
        return ((-1j * self.E * self.A * np.exp(-1j * (self.E * t - ph))).sum(1)
                + (1j * self.E * self.B * np.exp(1j * (self.E * t - ph))).sum(1))

    def rho(self, x, t):
        """ρ = i(φ* ∂_t φ − φ ∂_t φ*)."""
        f, ft = self.phi(x, t), self.dphi_dt(x, t)
        return (1j * (np.conj(f) * ft - f * np.conj(ft))).real


# ---------- mouvement hyperbolique : charge q dans un champ E uniforme (le long de x), départ au repos à l'origine
def hyperbolic(tau, a):
    """a = qE/m ; t(τ) = sinh(aτ)/a, x(τ) = (cosh(aτ) − 1)/a."""
    return np.sinh(a * tau) / a, (np.cosh(a * tau) - 1) / a
