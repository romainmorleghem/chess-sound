"""Épisode 05 — vérifications numériques (Hamilton, Poisson, temps propre, cyclotron, tenseur F, densité d'énergie).

    python3 qft/prototypes/ep05_validate.py      (≈ 3 s ; termine par TOUT OK)
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "ep05" / "scenes"))
from e05 import (pend_H, rk4_path, proper_time, wiggly, cyclotron, F_lower, F_upper, boosted_EB, EB_from_upper,  # noqa: E402
                 G)

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<64s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


# 1. flot de Hamilton du pendule : H conservé (oscillation et révolution)
for q0, p0 in ((1.0, 0.0), (0.0, 2.3)):
    P = rk4_path(q0, p0, 20.0, 4000)
    check(f"s01  pendule (q0={q0}, p0={p0}) : H conservé sur t = 20", np.abs(pend_H(P[:, 0], P[:, 1]) - pend_H(q0, p0)).max(), 1e-8)
# oscillateur : ellipse q² + p² = cste (m = ω = 1)
P = rk4_path(1.0, 0.0, 6.3, 2000, flow=lambda q, p: (p, -q))
check("s00  oscillateur : q² + p² = 1 le long du flot", np.abs(P[:, 0] ** 2 + P[:, 1] ** 2 - 1).max(), 1e-9)
# 2. crochets de Poisson (différences finies) : {q,p} = 1, {H,H} = 0, dF/dt = {F,H}
h = 1e-5
def pb(A, B, q, p):
    return ((A(q + h, p) - A(q - h, p)) * (B(q, p + h) - B(q, p - h)) - (A(q, p + h) - A(q, p - h)) * (B(q + h, p) - B(q - h, p))) / (4 * h * h)
qq, pp = 0.7, 0.4
check("s02  {q, p} = 1", abs(pb(lambda q, p: q, lambda q, p: p, qq, pp) - 1), 1e-8)
check("s02  {H, H} = 0", abs(pb(pend_H, pend_H, qq, pp)), 1e-8)
F = lambda q, p: q * p                                                     # noqa: E731
P = rk4_path(qq, pp, 1e-3, 10)
check("s02  dF/dt le long du flot = {F, H} (F = qp)", abs((F(*P[-1]) - F(qq, pp)) / 1e-3 - pb(F, pend_H, qq, pp)), 1e-3)
# 3. temps propre : la ligne droite maximise τ (T = 10, A = (0,0), B = (10, 0))
t = np.linspace(0, 10, 20001)
tau0 = proper_time(t, 0 * t)
check("s03  ligne droite : τ = 10", abs(tau0 - 10), 1e-12)
taus = [proper_time(t, wiggly(t, 10, a, n)) for a, n in ((0.8, 1), (0.5, 3), (0.3, 6), (1.5, 2))]
print("      τ des trajets tordus :", [round(x, 4) for x in taus])
check("s03  tous les trajets tordus vieillissent moins (τ < 10)", 0.0 if max(taus) < tau0 else 1.0, 0.5)
# 4. cyclotron : rayon = γ m v / (q B)
for v0 in (0.3, 0.9):
    S = cyclotron(v0, T=30.0, n=30000)
    R = 0.5 * (S[:, 1].max() - S[:, 1].min())
    g = 1 / np.sqrt(1 - v0 * v0)
    check(f"s04  cyclotron v = {v0} : rayon = γmv/qB = {g * v0:.4f}", abs(R - g * v0), 1e-6)
    check(f"s04  cyclotron v = {v0} : |v| conservé", np.abs(np.hypot(S[:, 2], S[:, 3]) - v0).max(), 1e-9)
# 5. tenseur F : F_{μν}F^{μν} = 2(B² − E²), invariants sous boost
E, B = np.array([0.3, 0.8, -0.2]), np.array([0.5, -0.1, 0.9])
FF = np.sum(F_lower(E, B) * F_upper(E, B))
check("s05  F_{μν}F^{μν} = 2(B² − E²)", abs(FF - 2 * (B @ B - E @ E)), 1e-12)
check("s05  E^i = F^{i0}, B extrait correctement", np.abs(np.r_[EB_from_upper(F_upper(E, B))] - np.r_[E, B]).max(), 1e-15)
e1 = e2 = 0
for beta in np.linspace(-0.9, 0.9, 19):
    Eb, Bb = boosted_EB(E, B, beta)
    e1 = max(e1, abs((Bb @ Bb - Eb @ Eb) - (B @ B - E @ E)))
    e2 = max(e2, abs(Eb @ Bb - E @ B))
check("s05  B² − E² invariant sous boost (19 vitesses)", e1, 1e-12)
check("s05  E·B invariant sous boost", e2, 1e-12)
Eb, Bb = boosted_EB(E, B, 0.6)
g = 1.25
check("s05  E_y' = γ(E_y − βB_z) (formule usuelle)", abs(Eb[1] - g * (E[1] - 0.6 * B[2])), 1e-12)
# 6. corde : impulsion de d'Alembert, H = ∫ ½ρφ̇² + ½𝒯φ'² constant, cinétique = potentielle
rho, Tn = 1.0, 4.0
v = np.sqrt(Tn / rho)
x = np.linspace(-20, 40, 60001)
def energies(tt):
    u = x - v * tt
    f = np.exp(-u ** 2)
    phit = 2 * u * v * f; phix = -2 * u * f
    return np.trapezoid(0.5 * rho * phit ** 2, x), np.trapezoid(0.5 * Tn * phix ** 2, x)
K0, U0 = energies(0.0); K1, U1 = energies(3.0)
check("s06  impulsion : énergie totale constante", abs((K1 + U1) - (K0 + U0)), 1e-10)
check("s06  impulsion progressive : cinétique = potentielle", abs(K0 - U0), 1e-10)
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
