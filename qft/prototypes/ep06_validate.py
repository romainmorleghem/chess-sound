"""Épisode 06 — vérifications numériques (Klein–Gordon, dispersion, densité ρ, mouvement hyperbolique).

    python3 qft/prototypes/ep06_validate.py      (≈ 2 s ; termine par TOUT OK)
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "ep06" / "scenes"))
from e06 import E_of, KGPacket, hyperbolic   # noqa: E402

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<64s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


m = 1.0
# 1. onde plane : (∂_t² − ∂_x² + m²) φ = 0 si E² = p² + m², pour les deux signes de E
x = np.linspace(-3, 3, 61); h = 1e-3; t0 = 0.4
for sgn in (+1, -1):
    p = 1.3; E = sgn * E_of(p)
    f = lambda xx, tt: np.exp(-1j * (E * tt - p * xx))                         # noqa: E731
    r = (f(x, t0 + h) - 2 * f(x, t0) + f(x, t0 - h)) / h ** 2 - (f(x + h, t0) - 2 * f(x, t0) + f(x - h, t0)) / h ** 2 + m * m * f(x, t0)
    check(f"s01  onde plane E = {E:+.3f} solution de Klein–Gordon", np.abs(r).max(), 1e-5)
# 2. limite non relativiste : √(p²+m²) ≈ m + p²/2m, écart ~ p⁴/8m³
for p in (0.05, 0.1, 0.3):
    ratio = (E_of(p) - 1 - p * p / 2) / (-p ** 4 / 8)                       # → 1 quand p → 0 (écart ~ p²)
    check(f"s01  [√(p²+m²) − (m + p²/2m)] / (−p⁴/8m³) → 1 (p = {p})", abs(ratio - 1), 1.1 * p * p)
# 3. densité ρ : onde plane ρ = 2|N|²E ; charge totale conservée ; paquets ±
xs = np.linspace(-150, 150, 30001); dx = xs[1] - xs[0]
Pp = KGPacket(1.0, 0.0); Pm = KGPacket(0.0, 1.0); Mx = KGPacket(1.0, 0.8, s=0.8, x0=-9.0, xb=-1.0)   # paramètres de la scène s02
for name, P in (("fréquences positives", Pp), ("fréquences négatives", Pm), ("mélange", Mx)):
    Q0 = P.rho(xs, 0.0).sum() * dx
    Q1 = P.rho(xs, 5.0).sum() * dx
    Q2 = P.rho(xs, 10.0).sum() * dx
    check(f"s02  {name} : ∫ρ dx conservé (t = 0 → 5 → 10)", max(abs(Q1 - Q0), abs(Q2 - Q0)) / max(1e-12, abs(Q0)), 1e-8)
    print(f"      {name:22s} : Q = {Q0:+.4f}, min ρ = {P.rho(xs, 2.0).min():+.4f}, max ρ = {P.rho(xs, 2.0).max():+.4f}")
check("s02  positif : Q > 0 ; négatif : Q < 0", 0.0 if (Pp.rho(xs, 0).sum() > 0 and Pm.rho(xs, 0).sum() < 0) else 1.0, 0.5)
r2 = Mx.rho(xs, 2.0)
check("s02  mélange : un lobe négatif comparable au positif (min/max < −0.5)", 0.0 if r2.min() / r2.max() < -0.5 else 1.0, 0.5)
N = 0.7; p = 0.9; E = E_of(p)
xx = np.array([0.3]); f = N * np.exp(-1j * (E * 0.2 - p * xx)); ft = -1j * E * f
check("s02  onde plane : ρ = 2|N|²E", abs((1j * (np.conj(f) * ft - f * np.conj(ft))).real[0] - 2 * N * N * E), 1e-12)
# 4. mouvement hyperbolique : m d²x^μ/dτ² = q F^μ_ν dx^ν/dτ (E le long de x) ; τ → −τ équivaut à q → −q
a = 0.8
tau = np.linspace(-2, 2, 4001); dt = tau[1] - tau[0]
t, xh = hyperbolic(tau, a)
tdd = np.gradient(np.gradient(t, dt), dt); xdd = np.gradient(np.gradient(xh, dt), dt)
td, xd = np.gradient(t, dt), np.gradient(xh, dt)
check("s03  d²t/dτ² = a dx/dτ, d²x/dτ² = a dt/dτ", max(np.abs(tdd - a * xd)[5:-5].max(), np.abs(xdd - a * td)[5:-5].max()), 1e-5)
check("s03  normalisation (dt/dτ)² − (dx/dτ)² = 1", np.abs(td ** 2 - xd ** 2 - 1)[5:-5].max(), 1e-6)
# ligne d'univers parcourue à rebours, X(τ) = x(−τ) : elle obéit à la même équation avec la charge opposée
tr, xr = t[::-1], xh[::-1]
trd, xrd = np.gradient(tr, dt), np.gradient(xr, dt)
trdd, xrdd = np.gradient(trd, dt), np.gradient(xrd, dt)
check("s03  à rebours : d²t/dτ² = (−a) dx/dτ (charge opposée)", np.abs(trdd + a * xrd)[5:-5].max(), 1e-5)
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
