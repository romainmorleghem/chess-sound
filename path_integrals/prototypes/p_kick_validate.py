"""Le « coup de pied » des espions : largeur finale simulée (grille non coupée) vs formule exacte
⟨x²⟩(T) = ⟨x²⟩_libre(T) + Σ_j ħ² (T − z_j)² / (4δ²).   python3 path_integrals/prototypes/p_kick_validate.py"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "scenes"))
import pisim as ps  # noqa: E402

T, hb, d, s0 = 12.0, 0.1, 2.4, 0.25
x2_free = s0 ** 2 / 2 + (hb * T) ** 2 / (2 * s0 ** 2) + (d / 2) ** 2          # deux faisceaux, ⟨x²⟩ exact
print(f"{'espions':>22} | {'L, n':>10} | {'⟨x²⟩ simulé':>11} | {'⟨x²⟩ formule':>12} | {'largeur sim.':>12} | {'formule':>8} | {'coupé |x|<7':>11}")
for npl, dl in ((0, 0.5), (3, 1.0), (48, 0.5)):
    zj = np.linspace(0, T, npl + 2)[1:-1]
    f = x2_free + np.sum(hb ** 2 * (T - zj) ** 2 / (4 * dl ** 2))
    for L, n in ((16.0, 1024), (40.0, 2048)):
        r = ps.watched_density(npl, dl, nz=3, L=L, n=n)
        x, rho = r["x"], r["dens"][-1]
        x2 = np.sum(x ** 2 * rho) / np.sum(rho)
        m = abs(x) <= 7; cut = np.sqrt(np.sum(x[m] ** 2 * rho[m]) / np.sum(rho[m]))
        name = "aucun" if npl == 0 else f"{npl} rangées, δ = {dl}"
        print(f"{name:>22} | {f'{L:.0f}, {n}':>10} | {x2:11.3f} | {f:12.3f} | {np.sqrt(x2):12.3f} | {np.sqrt(f):8.3f} | {cut:11.3f}")
