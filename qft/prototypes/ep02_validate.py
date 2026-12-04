"""Épisode 02 — vérifications numériques (oscillateur harmonique, opérateurs d'échelle, phonons).

    python3 qft/prototypes/ep02_validate.py      (≈ 2 s ; termine par TOUT OK)
Unités : ħ = m = ω = 1 pour l'oscillateur ; chaîne : m = K = a = 1.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "ep02" / "scenes"))
from e02 import psi, raise_op, lower_op, chain_modes, chain_evolve, omega_k   # noqa: E402

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<62s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


x = np.linspace(-9, 9, 14401)                      # dx = 1.25e-3 : erreurs des différences finies ∝ dx²
dx = x[1] - x[0]
# 1. H = −½ d²/dx² + ½x² par différences finies : valeurs propres n + ½, vecteurs = ψ_n
n_in = slice(1, -1)
main = 1 / dx ** 2 + 0.5 * x[n_in] ** 2
off = -0.5 / dx ** 2 * np.ones(len(main) - 1)
from scipy.linalg import eigh_tridiagonal  # noqa: E402
w, v = eigh_tridiagonal(main, off, select="i", select_range=(0, 6))
check("s01  valeurs propres de H : n + ½ (n = 0..6)", np.abs(w - (np.arange(7) + 0.5)).max(), 1e-5)
err = 0
for n in range(7):
    vn = v[:, n] / np.sqrt(dx)
    vn *= np.sign(vn @ psi(n, x[n_in]))
    err = max(err, np.abs(vn - psi(n, x[n_in])).max())
check("s01  vecteurs propres = fonctions de Hermite ψ_n", err, 1e-4)
check("s01  normalisation ∫ψ_n² = 1 (n = 0..6)", max(abs((psi(n, x) ** 2).sum() * dx - 1) for n in range(7)), 1e-10)
# 2. échelle : a† ψ_n = √(n+1) ψ_{n+1}, a ψ_n = √n ψ_{n−1}, a ψ_0 = 0, [a, a†] = 1
e1 = max(np.abs(raise_op(psi(n, x), x) - np.sqrt(n + 1) * psi(n + 1, x))[400:-400].max() for n in range(6))
e2 = max(np.abs(lower_op(psi(n, x), x) - np.sqrt(n) * psi(n - 1, x))[400:-400].max() for n in range(1, 6))
check("s02  a† ψ_n = √(n+1) ψ_{n+1} (n = 0..5)", e1, 1e-5)
check("s03  a ψ_n = √n ψ_{n−1} (n = 1..5)", e2, 1e-5)
check("s03  a ψ_0 = 0", np.abs(lower_op(psi(0, x), x))[400:-400].max(), 1e-6)
f = np.exp(-(x - 0.7) ** 2) * (1 + 0.3 * x)
comm = lower_op(raise_op(f, x), x) - raise_op(lower_op(f, x), x)
check("s02  [a, a†] f = f (fonction test)", np.abs(comm - f)[800:-800].max(), 1e-4)
# 3. superposition (ψ0 + ψ1)/√2 : <x>(t) = cos(t)/√2
for t in (0.0, 1.0, 2.5):
    ph = (psi(0, x) * np.exp(-0.5j * t) + psi(1, x) * np.exp(-1.5j * t)) / np.sqrt(2)
    xm = (np.abs(ph) ** 2 * x).sum() * dx
    check(f"s01  (ψ0+ψ1)/√2 : <x>(t={t}) = cos t/√2", abs(xm - np.cos(t) / np.sqrt(2)), 1e-8)
# 4. chaîne périodique N = 12 : modes propres, dispersion ω_k = 2|sin(k/2)|
N = 12
D = 2 * np.eye(N) - np.roll(np.eye(N), 1, 1) - np.roll(np.eye(N), -1, 1)
ev = np.sort(np.linalg.eigvalsh(D))
ks = 2 * np.pi * np.arange(-N // 2 + 1, N // 2 + 1) / N
check("s05  matrice dynamique : ω² = 4 sin²(ka/2) (N = 12)", np.abs(ev - np.sort(omega_k(ks) ** 2)).max(), 1e-12)
# évolution modale exacte vs intégration directe (Verlet, pas 1e-3)
rng = np.random.default_rng(4)
u0 = rng.normal(size=N) * 0.3
u0 -= u0.mean()
modes = chain_modes(u0)
uu, vv, dt = u0.copy(), np.zeros(N), 1e-3
for _ in range(int(6.0 / dt)):
    a = -D @ uu
    vv += 0.5 * dt * a; uu += dt * vv; vv += 0.5 * dt * (-D @ uu)
check("s05  superposition de modes = intégration directe (t = 6)", np.abs(chain_evolve(modes, 6.0) - uu).max(), 1e-5)
E_direct = 0.5 * (np.zeros(N) ** 2).sum() + 0.5 * u0 @ D @ u0
E_modes = N * sum(0.5 * omega_k(k) ** 2 * abs(c) ** 2 for k, c in zip(modes["k"], modes["c"]))   # Parseval
check("s05  énergie = somme des énergies des modes", abs(E_direct - E_modes), 1e-12)
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
