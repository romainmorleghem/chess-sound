"""Épisode 10 — vérifications numériques (symétries ↔ lois de conservation).

    python3 qft/prototypes/ep10_validate.py      (≈ 20 s ; termine par TOUT OK)
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "ep10" / "scenes"))
from e10 import (X, DX, Lattice, run, mover, bump_mass, pulsing_mass, orbit, grad_central, grad_aniso, ang_mom,  # noqa: E402
                 energy)

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<66s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


# 1. mécanique : potentiel central → L conservé ; anisotrope → L varie (E conservée dans les deux cas)
for aniso, g in ((False, grad_central), (True, grad_aniso)):
    s = orbit(g, [1.2, 0.0], [0.0, 0.9])
    Lv = ang_mom(s); Ev = energy(s, aniso)
    print(f"      {'anisotrope' if aniso else 'central   '} : L ∈ [{Lv.min():+.4f}, {Lv.max():+.4f}], E dérive {np.ptp(Ev):.1e}")
    check(f"s01  {'anisotrope' if aniso else 'central'} : énergie conservée", np.ptp(Ev), 1e-8)
check("s01  central : L conservé", np.ptp(ang_mom(orbit(grad_central, [1.2, 0.0], [0.0, 0.9]))), 1e-8)
check("s01  anisotrope : L varie (ptp > 0.3)", 0.0 if np.ptp(ang_mom(orbit(grad_aniso, [1.2, 0.0], [0.0, 0.9]))) > 0.3 else 1.0, 0.5)
# 2. champ : collision φ⁴, masse uniforme → E et P conservés
a0, a1 = mover(-12, 1.2, 1.2, +0.6); b0, b1 = mover(12, 1.0, 1.0, -0.5)
R = run(Lattice(a0 + b0, a1 + b1, lam=3.0), 24.0, 50)
E = np.array([r[3] for r in R]); P = np.array([r[4] for r in R]); Xc = np.array([r[5] for r in R]); T = np.array([r[0] for r in R])
check("s03  uniforme : énergie conservée (relatif)", np.ptp(E) / E.mean(), 1e-3)
check("s03  uniforme : quantité de mouvement conservée (relatif à E)", np.ptp(P) / E.mean(), 5e-3)
fit = np.polyfit(T, Xc, 1)
check("s05  centre d'énergie : mouvement uniforme, vitesse P/E", max(np.abs(Xc - np.polyval(fit, T)).max(), abs(fit[0] - P.mean() / E.mean())), 5e-3)
print(f"      E = {E.mean():.4f}, P = {P.mean():+.4f}, vitesse du centre = {fit[0]:+.4f}, P/E = {P.mean() / E.mean():+.4f}")
# 3. masse dépendant de la position : E conservée, P non
R = run(Lattice(*mover(-12, 1.2, 1.0, +0.7), m2=bump_mass), 40.0, 50)
E = np.array([r[3] for r in R]); P = np.array([r[4] for r in R])
check("s04  m(x) : énergie conservée", np.ptp(E) / E.mean(), 1e-3)
print(f"      m(x) : P varie de {P.min():+.4f} à {P.max():+.4f}")
check("s04  m(x) : P n'est pas conservé (variation > 20 % de |P0|)", 0.0 if np.ptp(P) > 0.2 * abs(P[0]) else 1.0, 0.5)
# 4. masse dépendant du temps : E non conservée
R = run(Lattice(*mover(-5, 1.2, 1.0, +0.7), m2=pulsing_mass), 12.0, 50)
E = np.array([r[3] for r in R]); P = np.array([r[4] for r in R])
print(f"      m(t) : E varie de {E.min():.4f} à {E.max():.4f} ; P varie de {np.ptp(P):.1e}")
check("s04  m(t) : E n'est pas conservée (variation > 10 %)", 0.0 if np.ptp(E) > 0.1 * E.mean() else 1.0, 0.5)
check("s04  m(t) : P reste conservé (translation d'espace intacte)", np.ptp(P) / abs(P).mean(), 5e-3)
# 5. continuité locale : d/dt ∫_{fenêtre} 𝓗 = S(gauche) − S(droite), S = −φ̇ φ'
lat = Lattice(a0 + b0, a1 + b1, lam=3.0)
lat.step(1000)
w = (X > -6) & (X < 4)
i0, i1 = np.flatnonzero(w)[[0, -1]]
H1, _ = lat.densities(); f, v = lat.fields(); S1 = -v * np.gradient(f, DX)
lat.step(1)
H2, _ = lat.densities(); f, v = lat.fields(); S2 = -v * np.gradient(f, DX)
dE = (H2[w].sum() - H1[w].sum()) * DX / lat.dt
flux = 0.5 * ((S1[i0 - 1] + S1[i0]) / 2 - (S1[i1] + S1[i1 + 1]) / 2 + (S2[i0 - 1] + S2[i0]) / 2 - (S2[i1] + S2[i1 + 1]) / 2)
check("s03  continuité : dE_fenêtre/dt = flux entrant", abs(dE - flux) / max(abs(dE), 1e-3), 2e-2)
print(f"      dE/dt fenêtre = {dE:+.5f}, flux entrant = {flux:+.5f}")
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
