"""Épisode 03 — vérifications numériques (boîte périodique, espaces de Fock bosons / fermions, échange, densités).

    python3 qft/prototypes/ep03_validate.py      (≈ 1 s ; termine par TOUT OK)
"""
import sys
from math import factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "ep03" / "scenes"))
from e03 import boson_ops, fermion_ops, ket, read, run_exchange, pair_density   # noqa: E402

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<64s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


# 1. boîte périodique : p_m = 2πm/L ⇒ e^{ipL} = 1 ; p quelconque : décalage de phase
L = 3.0
pm = 2 * np.pi * np.arange(-4, 5) / L
check("s01  e^{i p_m L} = 1 pour p_m = 2πm/L", np.abs(np.exp(1j * pm * L) - 1).max(), 1e-12)
print(f"      p = 2.6/L·2π non autorisé : phase après un tour = {(2.6 * 2 * np.pi) % (2 * np.pi):.3f} rad ≠ 0")
# 2. bosons : [a_i, a_j†] = δ_ij et [a_i†, a_j†] = 0 sur les états à n_tot ≤ nmax − 1 (troncature)
A, d = boson_ops(3, nmax=4)
low = [ket(ns, d) for ns in np.ndindex(3, 3, 3)]                    # n_i ≤ 2 < nmax : loin de la troncature
e = 0
for i in range(3):
    for j in range(3):
        C = A[i] @ A[j].T - A[j].T @ A[i]
        C2 = A[i].T @ A[j].T - A[j].T @ A[i].T
        for v in low:
            e = max(e, np.abs(C @ v - (i == j) * v).max(), np.abs(C2 @ v).max())
check("s04  bosons : [a_i, a_j†] = δ_ij, [a_i†, a_j†] = 0", e, 1e-12)
v = (A[0].T @ A[0].T @ A[1].T @ ket((0, 0, 0), d)) / (np.sqrt(factorial(2)) * np.sqrt(factorial(1)))
check("s03  |210⟩ = (a1†)²/√2! · a2† |000⟩ (normalisé)", np.abs(v - ket((2, 1, 0), d)).max(), 1e-12)
E = np.array([0.5, 2.0, 4.5])
H = sum(Ek * A[k].T @ A[k] for k, Ek in enumerate(E))
check("s02  H|210⟩ = (2E1 + E2)|210⟩", np.abs(H @ ket((2, 1, 0), d) - (2 * E[0] + E[1]) * ket((2, 1, 0), d)).max(), 1e-12)
# 3. fermions : {c_i, c_j†} = δ_ij, {c_i†, c_j†} = 0, (c†)² = 0, c1†c2†|00⟩ = −c2†c1†|00⟩
Cf, df = fermion_ops(3)
e = 0
for i in range(3):
    for j in range(3):
        e = max(e, np.abs(Cf[i] @ Cf[j].T + Cf[j].T @ Cf[i] - (i == j) * np.eye(8)).max(),
                np.abs(Cf[i].T @ Cf[j].T + Cf[j].T @ Cf[i].T).max())
check("s04  fermions : {c_i, c_j†} = δ_ij, {c_i†, c_j†} = 0", e, 1e-12)
check("s04  Pauli : (c_i†)² = 0", max(np.abs(Cf[i].T @ Cf[i].T).max() for i in range(3)), 1e-15)
check("s04  c1†c2†|0⟩ = −c2†c1†|0⟩", np.abs(Cf[0].T @ Cf[1].T @ ket((0, 0, 0), 2) + Cf[1].T @ Cf[0].T @ ket((0, 0, 0), 2)).max(), 1e-15)
# 4. échange cyclique |110⟩ → |101⟩ → |011⟩ → |110⟩
sb, sf = run_exchange("boson"), run_exchange("fermion")
print("      bosons  :", [(round(a, 3), ns) for a, ns in sb])
print("      fermions:", [(round(a, 3), ns) for a, ns in sf])
check("s04  bosons : retour à +|110⟩", abs(sb[-1][0] - 1) + (sb[-1][1] != (1, 1, 0)), 1e-12)
check("s04  fermions : retour à −|110⟩", abs(sf[-1][0] + 1) + (sf[-1][1] != (1, 1, 0)), 1e-12)
# 5. densité à deux particules : 1 ± cos((p−q)(x−y)) ; fermions nuls sur x = y ; bosons doublés
x = np.linspace(0, 1, 201)
X, Y = np.meshgrid(x, x)
p, q = 2 * np.pi * 1, 2 * np.pi * 3
for s in (+1, -1):
    Dn = pair_density(X, Y, p, q, s)
    check(f"s05  |Ψ|² = 1 {'+' if s > 0 else '−'} cos((p−q)(x−y)) (L = 1)", np.abs(Dn - (1 + s * np.cos((p - q) * (X - Y)))).max(), 1e-12)
check("s05  fermions : |Ψ(x, x)|² = 0", np.abs(np.diag(pair_density(X, Y, p, q, -1))).max(), 1e-12)
check("s05  bosons : |Ψ(x, x)|² = 2 × moyenne", np.abs(np.diag(pair_density(X, Y, p, q, +1)) - 2).max(), 1e-12)
# 6. limite continue : Σ_m (2π/L) f(p_m) → ∫ f dp
f = lambda k: np.exp(-k ** 2)                                     # noqa: E731
for Lb in (2.0, 5.0, 20.0):
    m = np.arange(-2000, 2001)
    S = (2 * np.pi / Lb) * f(2 * np.pi * m / Lb).sum()
    print(f"      L = {Lb:5.1f} : Σ (2π/L) f(p_m) = {S:.6f}  (∫ = {np.sqrt(np.pi):.6f})")
check("s05  somme → intégrale (L = 20)", abs((2 * np.pi / 20) * f(2 * np.pi * np.arange(-2000, 2001) / 20).sum() - np.sqrt(np.pi)), 1e-10)
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
