"""Épisode 07 — vérifications numériques des champs sur réseau (≈ 20 s ; termine par TOUT OK).

    python3 qft/prototypes/ep07_validate.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "ep07" / "scenes"))
from e07 import X, DX, Field, run, gauss, mover, lattice_omega, static_source, rotate, osc_source   # noqa: E402

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<66s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


# 1. sans masse : deux impulsions se croisent sans interagir (linéarité exacte), énergie conservée
a0, a1 = mover(-8, 0.8, 1.0, +1); b0, b1 = mover(8, 0.8, 0.7, -1)
F = Field(a0 + b0, a1 + b1); Fa = Field(a0, a1); Fb = Field(b0, b1)
E0 = F.energy()
for f in (F, Fa, Fb):
    f.step(800)
check("s01  sans masse : φ(a+b) = φ(a) + φ(b) après croisement (t = 16)", np.abs(F.phi - Fa.phi - Fb.phi).max(), 1e-10)
check("s01  énergie conservée (relatif)", abs(F.energy() - E0) / E0, 2e-3)
i = np.argmax(Fa.phi)
print(f"      impulsion a : partie de x = −8, à t = 16 en x = {X[i]:.2f} (attendu +8 : vitesse c)")
check("s01  l'impulsion voyage à la vitesse de la lumière", abs(X[i] - 8.0), 0.1)
# 2. avec masse : dispersion du réseau ω² = m² + (2/dx)² sin²(k dx/2) ≈ m² + k²
m = 1.0
for kk in (0.0, 1.0, 3.0):
    k = 2 * np.pi * round(kk * 40 / (2 * np.pi)) / 40
    Fm = Field(np.cos(k * X), 0 * X, m=m, dt=0.005)
    Fm.step(1000)
    check(f"s02  mode k = {k:.3f} : φ(t=5) = cos(kx) cos(ω_réseau t)", np.abs(Fm.phi - np.cos(k * X) * np.cos(lattice_omega(k, m) * 5.0)).max(), 2e-3)
    print(f"      ω_réseau = {lattice_omega(k, m):.4f}, √(k²+m²) = {np.sqrt(k * k + m * m):.4f}")
# bosse immobile : sans masse elle se scinde ; avec masse il reste une oscillation au centre
F0 = Field(gauss(0, 1.0), 0 * X, m=0.0); F1 = Field(gauss(0, 1.0), 0 * X, m=1.0)
F0.step(500); F1.step(500)
print(f"      t = 10 : φ(0) sans masse = {F0.phi[400]:+.4f}, avec masse = {F1.phi[400]:+.4f}")
check("s02  sans masse : le centre se vide (|φ(0)| < 1e−3)", abs(F0.phi[400]), 1e-3)
# 3. source statique : φ = (Q/2m) e^{−m|x|}
for m in (0.5, 1.0, 2.0):
    ph = static_source(m)
    far = np.abs(X) > 1.0
    exact = np.exp(-m * np.abs(X)) / (2 * m)
    check(f"s03  source ponctuelle, m = {m} : φ = e^(−m|x|)/2m (|x| > 1)", np.abs(ph - exact)[far].max() / exact.max(), 1e-2)
# source oscillante (Ω = 1, allumage doux sur 10) : m = 0.6 < Ω rayonne, m = 1.6 > Ω reste localisé
def osc(m, T=24.0):
    fr = run(Field(0 * X, 0 * X, m=m, source=osc_source(1.0)), T, 25)
    return np.abs(fr[-30:]).max(0)
r_hi, r_lo = osc(0.6), osc(1.6)
far = (np.abs(X) > 8) & (np.abs(X) < 11)
print(f"      amplitude max à 8 < |x| < 11 : m = 1.6 → {r_lo[far].max():.2e}, m = 0.6 → {r_hi[far].max():.2e}")
check("s03  Ω < m : champ localisé (< 2 % du cas Ω > m au loin)", r_lo[far].max() / r_hi[far].max(), 2e-2)
# 4. φ⁴ : la superposition échoue ; fréquence dépend de l'amplitude ω² ≈ m² + λA²/8
lam = 6.0
a0, a1 = mover(-8, 0.8, 1.5, +1); b0, b1 = mover(8, 0.8, 1.5, -1)
F = Field(a0 + b0, a1 + b1, lam=lam); Fa = Field(a0, a1, lam=lam); Fb = Field(b0, b1, lam=lam)
E0 = F.energy()
for f in (F, Fa, Fb):
    f.step(800)
dev = np.abs(F.phi - Fa.phi - Fb.phi).max()
print(f"      φ⁴ (λ = 6) : écart à la superposition après collision = {dev:.3f}")
check("s04  φ⁴ : la superposition est violée (écart > 0.1)", 0.0 if dev > 0.1 else 1.0, 0.5)
check("s04  φ⁴ : énergie conservée (relatif)", abs(F.energy() - E0) / E0, 3e-3)
for A in (0.3, 0.6):
    Fu = Field(A + 0 * X, 0 * X, m=1.0, lam=1.0, dt=0.005)
    tr = [Fu.phi[0]]
    for _ in range(4000):
        Fu.step(); tr.append(Fu.phi[0])
    tr = np.array(tr); zc = np.flatnonzero((tr[:-1] > 0) & (tr[1:] <= 0))
    w = 2 * np.pi / (np.diff(zc).mean() * 0.005)
    check(f"s04  oscillation uniforme A = {A} : ω² ≈ m² + λA²/8", abs(w * w - (1 + A * A / 8)), 2e-3)
# 5. deux champs : la rotation commute avec l'évolution, énergie invariante
phi0 = np.stack([gauss(-3, 1.0, 1.2), gauss(2, 0.7, -0.8)], 1)
v0 = np.stack([0 * X, gauss(0, 1.5, 0.5)], 1)
th = 0.9
A = Field(phi0, v0, m=1.0, g=0.3); B = Field(rotate(phi0, th), rotate(v0, th), m=1.0, g=0.3)
check("s05  énergie invariante par rotation SO(2)", abs(A.energy() - B.energy()), 1e-10)
A.step(600); B.step(600)
check("s05  évoluer puis tourner = tourner puis évoluer (t = 12)", np.abs(rotate(A.phi, th) - B.phi).max(), 1e-9)
# 6. complexe : |∂ψ|² − m²|ψ|² − g|ψ|⁴ avec ψ = (φ1 + iφ2)/√2 ⇔ ½(∂φ)² − ½m²φ² − g'(φ1²+φ2²)², g' = g/4
f1, f2, d1, d2 = np.random.default_rng(1).normal(size=(4, 50))
psi, dpsi = (f1 + 1j * f2) / np.sqrt(2), (d1 + 1j * d2) / np.sqrt(2)
mm, gc = 1.3, 0.7
Lc = np.abs(dpsi) ** 2 - mm ** 2 * np.abs(psi) ** 2 - gc * np.abs(psi) ** 4
Lr = 0.5 * (d1 ** 2 + d2 ** 2) - 0.5 * mm ** 2 * (f1 ** 2 + f2 ** 2) - gc / 4 * (f1 ** 2 + f2 ** 2) ** 2
check("s06  ℒ complexe = ℒ à deux champs réels (g' = g/4)", np.abs(Lc - Lr).max(), 1e-12)
a = 0.7
check("s06  ψ → e^{iα}ψ ⇔ rotation de (φ1, φ2) d'angle α",
      np.abs((np.exp(1j * a) * psi) - (np.cos(a) * f1 - np.sin(a) * f2 + 1j * (np.sin(a) * f1 + np.cos(a) * f2)) / np.sqrt(2)).max(), 1e-14)
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
