"""Épisode 04 — vérifications numériques (opérateurs de champ, seconde quantification, liaisons fortes, Hubbard).

    python3 qft/prototypes/ep04_validate.py      (≈ 1 s ; termine par TOUT OK)
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "ep04" / "scenes"))
from e04 import (kernel, three_level, ring_H, ring_evolve, E2d, fermion_ops, hubbard2_ground,  # noqa: E402
                 hubbard2_formula)

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<64s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


# 1. noyau ⟨y|ψ†(x)|0⟩ : intégrale 1, hauteur (2M+1)/L, largeur ∝ 1/M
x = np.linspace(-0.5, 0.5, 20001)
for M in (3, 10, 40):
    K = kernel(x, M)
    check(f"s01  ∫⟨y|ψ†(0)|0⟩ dy = 1 (M = {M})", abs(np.trapezoid(K, x) - 1), 1e-9)
    check(f"s01  pic = (2M+1)/L (M = {M})", abs(kernel(np.array([0.0]), M)[0] - (2 * M + 1)), 1e-9)
# 2. exemple à trois niveaux
for V in (0.3, 1.0):
    w, v = np.linalg.eigh(three_level(V))
    check(f"s02  valeurs propres E0 − 3V/2, E0, E0 (V = {V})", np.abs(w - np.array([1 - 1.5 * V, 1, 1])).max(), 1e-12)
    check(f"s02  fondamental = (|100⟩+|010⟩+|001⟩)/√3 (V = {V})", np.abs(np.abs(v[:, 0]) - 1 / np.sqrt(3)).max(), 1e-12)
# 3. liaisons fortes : anneau N = 24, E_k = −2t cos(2πm/N) ; norme conservée ; 2D
N = 24
w = np.sort(np.linalg.eigvalsh(ring_H(N)))
check("s03  anneau : spectre = −2t cos(2πm/N)", np.abs(w - np.sort(-2 * np.cos(2 * np.pi * np.arange(N) / N))).max(), 1e-12)
psi0 = np.zeros(N); psi0[N // 2] = 1
ps = ring_evolve(psi0, np.linspace(0, 6, 7), N)
check("s03  évolution unitaire : Σ|ψ_j|² = 1", max(abs((np.abs(p) ** 2).sum() - 1) for p in ps), 1e-12)
check("s03  2D : E(0,0) = −4t, E(π,π) = +4t", abs(E2d(0, 0) + 4) + abs(E2d(np.pi, np.pi) - 4), 1e-12)
# 4. ordre normal (fermions, réseau de 3 sites) : ρ_i ρ_j = c_i†c_j†c_j c_i + δ_ij ρ_i
c = fermion_ops(3)
e = 0
for i in range(3):
    for j in range(3):
        rho_i, rho_j = c[i].T @ c[i], c[j].T @ c[j]
        e = max(e, np.abs(rho_i @ rho_j - (c[i].T @ c[j].T @ c[j] @ c[i] + (i == j) * rho_i)).max())
check("s04  ρ_i ρ_j = :ρ_i ρ_j: + δ_ij ρ_i (terme d'auto-énergie)", e, 1e-12)
vac = np.zeros(8); vac[0] = 1
check("s04  ordre normal : ⟨0| c†c†c c |0⟩ = 0", abs(vac @ (c[0].T @ c[1].T @ c[1] @ c[0]) @ vac), 1e-15)
# 5. Hubbard à deux sites
for U in (0.0, 2.0, 8.0, 40.0):
    E0, docc, _ = hubbard2_ground(U)
    check(f"s05  Hubbard 2 sites : E0 = U/2 − ½√(U²+16t²) (U = {U:g})", abs(E0 - hubbard2_formula(U)), 1e-12)
    print(f"      U = {U:5.1f} : E0 = {E0:+.4f}, poids double occupation = {docc:.4f}, −4t²/U = {-4 / U if U else float('nan'):+.4f}")
H1 = np.array([[0, -1], [-1, 0]])
check("s05  un électron : E = −t (liant), +t (antiliant)", np.abs(np.linalg.eigvalsh(H1) - np.array([-1, 1])).max(), 1e-15)
check("s05  U ≫ t : E0 → −4t²/U (U = 400)", abs(hubbard2_ground(400.0)[0] + 4 / 400) * 400, 1e-3)
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
