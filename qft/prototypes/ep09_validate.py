"""Épisode 09 — vérifications numériques (translations, rotations, représentations, boosts, rotation de Wigner).

    python3 qft/prototypes/ep09_validate.py      (≈ 1 s ; termine par TOUT OK)
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "ep09" / "scenes"))
from e09 import (XT, KT, packet, translate_exact, translate_steps, J, K, JH, rot4, boost4, spin_half,  # noqa: E402
                 wigner_angle, wigner_exact, boost_loop)

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<66s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


psi = packet()
a = 6.0
sh = translate_exact(psi, a)
check("s01  e^{−ip̂a}ψ(x) = ψ(x − a)", np.abs(sh - np.exp(-(XT - 2.0) ** 2 / (2 * 0.64) + 3j * (XT - a))).max(), 1e-10)
for N in (100, 1000, 10000):
    e = np.abs(translate_steps(psi, a, N) - sh).max()
    print(f"      (1 − ip̂ a/N)^N, N = {N:5d} : écart au translaté exact = {e:.3e}")
check("s01  (1 − ip̂ a/N)^N → e^{−ip̂a} (N = 10⁴)", np.abs(translate_steps(psi, a, 10000) - sh).max(), 2e-2)
check("s01  U(a)U(b) = U(a + b)", np.abs(translate_exact(translate_exact(psi, 2.0), 1.5) - translate_exact(psi, 3.5)).max(), 1e-10)
check("s01  unitaire : norme conservée", abs(np.linalg.norm(sh) - np.linalg.norm(psi)), 1e-9)
q = 2 * np.pi * 7 / 24
mom = np.exp(1j * q * XT)
check("s01  état d'impulsion q : U(a)|q⟩ = e^{−iqa}|q⟩", np.abs(translate_exact(mom, a) - np.exp(-1j * q * a) * mom).max(), 1e-10)
# rotations, représentations, algèbre de Lie
eps = np.zeros((3, 3, 3))
for i, j, k in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
    eps[i, j, k], eps[j, i, k] = 1, -1
e1 = e2 = 0
for i in range(3):
    for j in range(3):
        e1 = max(e1, np.abs(J[i] @ J[j] - J[j] @ J[i] - 1j * sum(eps[i, j, k] * J[k] for k in range(3))).max())
        e2 = max(e2, np.abs(JH[i] @ JH[j] - JH[j] @ JH[i] - 1j * sum(eps[i, j, k] * JH[k] for k in range(3))).max())
check("s03  vecteurs : [J^i, J^j] = iε^{ijk}J^k", e1, 1e-14)
check("s03  spin ½ : [J^i, J^j] = iε^{ijk}J^k (même algèbre)", e2, 1e-14)
th = 0.7
check("s03  e^{−iJ^z θ} = rotation d'angle θ autour de z", np.abs(rot4(th)[1:3, 1:3] - np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])).max(), 1e-14)
check("s03  vecteur : rotation de 2π = identité", np.abs(rot4(2 * np.pi) - np.eye(4)).max(), 1e-12)
check("s03  spin ½ : rotation de 2π = −1", np.abs(spin_half(2 * np.pi) + np.eye(2)).max(), 1e-12)
check("s03  spin ½ : rotation de 4π = +1", np.abs(spin_half(4 * np.pi) - np.eye(2)).max(), 1e-12)
# boosts
ph = 0.9
B = boost4(ph, 0)
check("s05  e^{iK^1 φ} = boost (ch φ, sh φ)", np.abs(B[:2, :2] - np.array([[np.cosh(ph), np.sinh(ph)], [np.sinh(ph), np.cosh(ph)]])).max(), 1e-13)
g = np.diag([1.0, -1, -1, -1])
check("s05  Λᵀ g Λ = g", np.abs(B.T @ g @ B - g).max(), 1e-13)
c = K[0] @ K[1] - K[1] @ K[0]
check("s05  [K^1, K^2] = −iJ^3 (deux boosts donnent une rotation)", np.abs(c + 1j * J[2]).max(), 1e-14)
check("s05  [J^1, K^1] = 0", np.abs(J[0] @ K[0] - K[0] @ J[0]).max(), 1e-14)
check("s05  [J^1, K^2] = iK^3", np.abs(J[0] @ K[1] - K[1] @ J[0] - 1j * K[2]).max(), 1e-14)
for ph in (0.3, 1.0, 2.0):
    w, R = wigner_angle(ph)
    check(f"s05  φ = {ph} : rotation de Wigner = arctan(sh²φ/2chφ) = {np.degrees(wigner_exact(ph)):.3f}°", abs(abs(w) - wigner_exact(ph)), 1e-10)
    check(f"s05  φ = {ph} : R est une rotation pure autour de z", np.abs(R[[0, 3]] - np.eye(4)[[0, 3]]).max(), 1e-10)
for ph in (0.1, 0.03):
    Lp = boost_loop(ph)
    err = np.abs(Lp - rot4(ph * ph)).max()
    print(f"      boucle de boosts φ = {ph} : écart à la rotation d'angle +φ² = {err:.2e} (∝ φ³)")
check("s05  boucle x, y, −x, −y ≈ rotation d'angle +φ² (φ = 0.03)", np.abs(boost_loop(0.03) - rot4(0.03 ** 2)).max(), 1e-4)
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
