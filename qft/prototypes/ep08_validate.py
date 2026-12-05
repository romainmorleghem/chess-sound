"""Épisode 08 — vérifications numériques (évolution, images de Schrödinger et Heisenberg, amplitude hors cône).

    python3 qft/prototypes/ep08_validate.py      (≈ 3 s ; termine par TOUT OK)
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "ep08" / "scenes"))
from e08 import coherent_center, heisenberg_axis, ladder, U, amp_numeric, amp_exact, box_energy, L_PAIR   # noqa: E402

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<66s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


a, x, p, H = ladder(60)
I = np.eye(60)
t1, t2, t3 = 0.4, 1.3, 2.9
check("s01  U(t, t) = 1", np.abs(U(H, 0.0) - I).max(), 1e-12)
check("s01  U(t3,t2) U(t2,t1) = U(t3,t1)", np.abs(U(H, t3 - t2) @ U(H, t2 - t1) - U(H, t3 - t1)).max(), 1e-12)
check("s01  U(t1,t2) = U(t2,t1)⁻¹", np.abs(U(H, t1 - t2) @ U(H, t2 - t1) - I).max(), 1e-12)
check("s01  unitaire : U†U = 1", np.abs(U(H, 2.0).conj().T @ U(H, 2.0) - I).max(), 1e-12)
h = 1e-6
check("s01  i dU/dt = H U", np.abs(1j * (U(H, 1.0 + h) - U(H, 1.0 - h)) / (2 * h) - H @ U(H, 1.0)).max(), 1e-6)
# 2. Schrödinger vs Heisenberg : même ⟨x⟩ ; x_H(t) = x cos t + p sin t ; a†(t) = a† e^{it}
alpha = (1.2 + 0.5j) / np.sqrt(2)
from math import factorial  # noqa: E402
psi0 = np.array([np.exp(-abs(alpha) ** 2 / 2) * alpha ** n / np.sqrt(float(factorial(n))) for n in range(60)])
k = slice(0, 40)
for t in (0.0, 0.8, 2.5):
    Ut = U(H, t)
    xs = (Ut @ psi0).conj() @ x @ (Ut @ psi0)
    xH = Ut.conj().T @ x @ Ut
    xh = psi0.conj() @ xH @ psi0
    cx, cp = coherent_center(1.2, 0.5, t)
    check(f"s02  t = {t} : ⟨x⟩_S = ⟨x⟩_H = centre de la tache", max(abs(xs - xh), abs(xs.real - cx)), 1e-9)
    check(f"s02  t = {t} : x_H(t) = x cos t + p sin t (bloc n < 40)", np.abs((xH - (x * np.cos(t) + p * np.sin(t)))[k, k]).max(), 1e-9)
    check(f"s02  t = {t} : a†_H(t) = a† e^{{it}}", np.abs((Ut.conj().T @ a.T @ Ut - a.T * np.exp(1j * t))[k, k]).max(), 1e-9)
ax = heisenberg_axis(0.8)
check("s02  projection du centre fixe sur l'axe tournant = ⟨x(t)⟩", abs(ax @ np.array([1.2, 0.5]) - coherent_center(1.2, 0.5, 0.8)[0]), 1e-12)
xH = U(H, 0.7).conj().T @ x @ U(H, 0.7)
dx = (U(H, 0.7 + h).conj().T @ x @ U(H, 0.7 + h) - U(H, 0.7 - h).conj().T @ x @ U(H, 0.7 - h)) / (2 * h)
check("s02  dO_H/dt = i[H, O_H]", np.abs((dx - 1j * (H @ xH - xH @ H))[k, k]).max(), 1e-6)
# 3. amplitude hors du cône : formule fermée vs intégrale (ε = 0.2), décroissance e^{−m s}
xx = np.array([2.0, 3.0, 4.5, 6.0])
for t in (1.0, 2.5):
    num, ex = amp_numeric(xx, t), amp_exact(xx, t)
    check(f"s03  A(x, t = {t}) : intégrale = i m τ K1(ms)/(πs)", np.abs(num - ex).max() / np.abs(ex).max(), 1e-6)
    out = xx > t + 0.5
    print(f"      t = {t} : |A| hors du cône en x = {xx[out]} : {np.abs(ex[out])}")
r = np.abs(amp_exact(8.0, 1.0, eps=1e-6)) / np.abs(amp_exact(7.0, 1.0, eps=1e-6))
s8, s7 = np.sqrt(64 - 1), np.sqrt(49 - 1)
check("s03  décroissance e^{−m s}/s^{3/2} (loin du cône)", abs(np.log(r) - (-(s8 - s7) - 1.5 * np.log(s8 / s7))), 0.02)
check("s03  A n'est pas nul hors du cône (x = 3, t = 1)", 0.0 if abs(amp_exact(3.0, 1.0, eps=1e-6)) > 1e-3 else 1.0, 0.5)
# 4. boîte : E − m = 2m quand L = π/√8 ≈ 1.11 (comparé à h/m = 2π)
check("s03  boîte : E(L_pair) − m = 2m", abs(box_energy(L_PAIR) - 1 - 2), 1e-12)
print(f"      L_pair = {L_PAIR:.4f} ; longueur d'onde de Compton h/m = 2π = {2 * np.pi:.4f}")
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
