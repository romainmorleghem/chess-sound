"""Épisode 01 — vérifications numériques de tout ce qui est affiché ou animé.

    python3 qft/prototypes/ep01_validate.py      (≈ 2 s ; termine par TOUT OK)
"""
import numpy as np

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<62s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


def trap(y, x):
    return float(np.sum((y[1:] + y[:-1]) * np.diff(x)) / 2)


# ---------- s00 Fermat : A = (0, a) dans l'air (n1), B = (d, −b) dans le verre (n2), interface y = 0
n1, n2, a, b, d = 1.0, 1.5, 2.0, 2.0, 4.0
T = lambda x: n1 * np.hypot(a, x) + n2 * np.hypot(b, d - x)                          # noqa: E731
from scipy.optimize import brentq
dT_dx = lambda x: n1 * x / np.hypot(a, x) - n2 * (d - x) / np.hypot(b, d - x)       # noqa: E731
xm = brentq(dT_dx, 0, d, xtol=1e-15)                                                 # minimum de T(x)
check("s00  c'est bien un minimum : T(x*) < T(x* ± 0.1)", 0.0 if T(xm) < min(T(xm - .1), T(xm + .1)) else 1.0, 0.5)
s1, s2 = xm / np.hypot(a, xm), (d - xm) / np.hypot(b, d - xm)
check("s00  au minimum de T(x) : n1 sin θ1 = n2 sin θ2", abs(n1 * s1 - n2 * s2), 1e-8)
print(f"      x* = {xm:.4f}, θ1 = {np.degrees(np.arcsin(s1)):.2f}°, θ2 = {np.degrees(np.arcsin(s2)):.2f}°, "
      f"T(x*) = {T(xm):.4f}, T(ligne droite) = {T(d * a / (a + b)):.4f}")

# ---------- s01 chute libre : m = 1, g = 2, τ = 2, x(0) = x(τ) = 0 → x_cl = t(2 − t)
m, g, tau = 1.0, 2.0, 2.0
t = np.linspace(0, tau, 20001)
xcl = g / 2 * t * (tau - t)
eta = np.sin(np.pi * t / tau)


def means(eps, et=eta):
    x = xcl + eps * et
    v = np.gradient(x, t)
    return trap(0.5 * m * v ** 2, t) / tau, trap(m * g * x, t) / tau


h = 1e-4
dT = (means(h)[0] - means(-h)[0]) / (2 * h)
dV = (means(h)[1] - means(-h)[1]) / (2 * h)
check("s01  dT̄/dε = dV̄/dε au vrai trajet (η = sin πt/τ)", abs(dT - dV), 1e-6)
print(f"      pente commune = {dT:.4f} (exacte 2g/π = {2 * g / np.pi:.4f}) ; T̄0 = {means(0)[0]:.4f}, V̄0 = {means(0)[1]:.4f}")
check("s01  pente exacte 2g/π", abs(dT - 2 * g / np.pi), 1e-6)

# ---------- s02 fonctionnelles
x = np.linspace(0, 1, 200001)
check("s02  F[x²] = ∫₀¹ x² dx = 1/3", abs(trap(x ** 2, x) - 1 / 3), 1e-10)
f = lambda x: 0.6 + 0.4 * np.sin(2 * np.pi * x) * np.exp(-x)                         # noqa: E731
G = lambda y: trap(y ** 2, x)                                                         # noqa: E731
err = 0
for x0 in np.linspace(0.1, 0.9, 9):
    w, e = 0.004, 1e-6
    bump = np.exp(-(x - x0) ** 2 / (2 * w * w)) / (np.sqrt(2 * np.pi) * w)            # aire 1 → δ(x − x0)
    ratio = (G(f(x) + e * bump) - G(f(x))) / e
    err = max(err, abs(ratio - 2 * f(x0)))
check("s02  δG/δf(x0) mesuré (bosse d'aire 1, largeur 0.004) = 2 f(x0)", err, 1e-3)

# ---------- s03 action : chute libre, minimum au vrai trajet ; ressort : stationnaire seulement
S = lambda eps, et=eta: tau * (means(eps, et)[0] - means(eps, et)[1])                 # noqa: E731
rng = np.random.default_rng(1)
worst = np.inf
for _ in range(20):
    c = rng.normal(size=4) * 0.3
    et = sum(ci * np.sin((k + 1) * np.pi * t / tau) for k, ci in enumerate(c))
    worst = min(worst, S(1.0, et) - S(0.0))
check("s03  chute libre : 20 trajets voisins ont tous S > S_cl", 0.0 if worst > 0 else 1.0, 0.5)
print(f"      S_cl = {S(0):.4f} ; plus petit excès sur 20 trajets aléatoires = {worst:.4f}")
for tt, sign in ((2.0, +1), (4.0, -1)):
    tg = np.linspace(0, tt, 40001)
    et = np.sin(np.pi * tg / tt)
    curv = trap(0.5 * np.gradient(et, tg) ** 2 - 0.5 * et ** 2, tg)                    # S(ε) = S0 + ε² curv (ω = 1)
    exact = tt / 4 * ((np.pi / tt) ** 2 - 1)
    check(f"s03  ressort ω=1, τ={tt:g} : courbure de S(ε) = (τ/4)((π/τ)² − 1) = {exact:+.4f}", abs(curv - exact), 1e-6)

# ---------- s03b ressort : parties cinétique K = ∫½ẋ² et potentielle P = ∫½x² des trajets d'essai (ε = 1)
tg = np.linspace(0, 4.0, 40001)
for n, Kex, Pex in ((1, np.pi ** 2 / 16, 1.0), (2, np.pi ** 2 / 4, 1.0)):
    et = np.sin(n * np.pi * tg / 4.0)
    K = trap(0.5 * np.gradient(et, tg) ** 2, tg); P = trap(0.5 * et ** 2, tg)
    check(f"s03b ressort, sin({n}πt/τ) : K = {Kex:.4f}, P = {Pex:.4f}", max(abs(K - Kex), abs(P - Pex)), 1e-6)
z = [t for t in (np.pi, 2 * np.pi) if t < 6.6]
check("s03b sin t s'annule en π, 2π mais pas en τ = 4 (|sin 4| > 0.7)", 0.0 if abs(np.sin(4.0)) > 0.7 else 1.0, 0.5)

# ---------- s04 Euler–Lagrange discret : ∂S/∂x_i = 0 (système linéaire) → parabole
N = 200
dt = tau / N
tt = np.linspace(0, tau, N + 1)
A = (np.diag(2 * np.ones(N - 1)) - np.diag(np.ones(N - 2), 1) - np.diag(np.ones(N - 2), -1)) * m / dt
rhs = -m * g * dt * np.ones(N - 1)
xs = np.linalg.solve(A, -rhs)
check("s04  action discrète stationnaire = x_cl (N = 200)", np.abs(xs - g / 2 * tt[1:-1] * (tau - tt[1:-1])).max(), 1e-10)

# ---------- s05 corde : ψ = sin(kx) cos(ωt), ω = k √(T/ρ) ; Klein–Gordon : paquet exact
Tn, rho, k = 4.0, 1.0, 2.0
v = np.sqrt(Tn / rho)
xx = np.linspace(0, 3, 301); hh = 1e-3
psi = lambda x, t: np.sin(k * x) * np.cos(k * v * t)                                  # noqa: E731
res = Tn * (psi(xx + hh, 0.3) - 2 * psi(xx, 0.3) + psi(xx - hh, 0.3)) / hh ** 2 \
    - rho * (psi(xx, 0.3 + hh) - 2 * psi(xx, 0.3) + psi(xx, 0.3 - hh)) / hh ** 2
check("s05  corde : T ψ'' − ρ ψ̈ = 0 (différences finies)", np.abs(res).max(), 1e-4)
mm = 1.0
kk = np.linspace(-6, 10, 801); w = np.sqrt(kk ** 2 + mm ** 2); A = np.exp(-(kk - 2) ** 2 / 2)
phi = lambda x, t: (A * np.cos(np.outer(x, kk) - w * t)).sum(1) / A.sum()            # noqa: E731
xx = np.linspace(-5, 5, 101); t0 = 0.7
kg = (phi(xx, t0 + hh) - 2 * phi(xx, t0) + phi(xx, t0 - hh)) / hh ** 2 \
    - (phi(xx + hh, t0) - 2 * phi(xx, t0) + phi(xx - hh, t0)) / hh ** 2 + mm ** 2 * phi(xx, t0)
check("s05  paquet : (∂² + m²)φ = 0 (différences finies)", np.abs(kg).max(), 1e-4)

# ---------- s06 phases e^{iS/ħ} : flèches des trajets ε η, S(ε) = S0 + c ε² (chute libre)
c2 = (S(0.5) - S(0)) / 0.25
check("s06  chute libre : S(ε) − S0 = c ε² exactement (quadratique)", abs((S(1.3) - S(0)) - c2 * 1.69), 1e-6)
print(f"      c = {c2:.5f} (exact ½∫η̇² dt = π²/(4τ) = {np.pi ** 2 / (4 * tau):.5f})")
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
