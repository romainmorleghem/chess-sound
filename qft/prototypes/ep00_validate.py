"""Épisode 00 — vérifications numériques de tout ce qui est affiché ou animé.

    python3 qft/prototypes/ep00_validate.py      (≈ 1 s ; imprime un tableau, termine par TOUT OK)
"""
import numpy as np
from scipy import constants as C

ok = []


def check(name, err, tol):
    ok.append(err < tol)
    print(f"{name:<58s} écart {err:9.2e}  (tol {tol:.0e})  {'OK' if err < tol else 'ÉCHEC'}")


g = np.diag([1.0, -1, -1, -1])


def boost(b):
    G = 1 / np.sqrt(1 - b * b)
    L = np.eye(4)
    L[0, 0] = L[1, 1] = G
    L[0, 1] = L[1, 0] = -b * G
    return L


rng = np.random.default_rng(0)
# 1. Lorentz : Λᵀ g Λ = g, intervalle invariant, inverse = Λ(−β)
e = max(np.abs(boost(b).T @ g @ boost(b) - g).max() for b in rng.uniform(-0.99, 0.99, 50))
check("s02  Λᵀ g Λ = g (50 boosts)", e, 1e-12)
X = rng.normal(size=(4, 200))
e = max(np.abs(np.einsum("ij,ia,ja->a", g, boost(b) @ X, boost(b) @ X) - np.einsum("ij,ia,ja->a", g, X, X)).max()
        for b in (0.3, 0.6, 0.9))
check("s02  t²−x²−y²−z² invariant (200 événements)", e, 1e-11)
check("s03  Λ^μ_ν Λ_μ^ρ = δ (inverse = boost opposé)", np.abs(boost(0.7) @ boost(-0.7) - np.eye(4)).max(), 1e-12)
# rapidités : composition additive, v1 ⊕ v2 = (v1+v2)/(1+v1 v2)
v1, v2 = 0.6, 0.7
check("s02  boost(v1)·boost(v2) = boost((v1+v2)/(1+v1v2))",
      np.abs(boost(v1) @ boost(v2) - boost((v1 + v2) / (1 + v1 * v2))).max(), 1e-12)
check("s02  rapidités additives : atanh(v1⊕v2) = atanh v1 + atanh v2",
      abs(np.arctanh((v1 + v2) / (1 + v1 * v2)) - np.arctanh(v1) - np.arctanh(v2)), 1e-12)
print(f"      (exemple affiché : 0.6 ⊕ 0.7 = {(v1 + v2) / (1 + v1 * v2):.4f})")
# 2. couche de masse : p·p = m² conservé par les boosts
m = 1.0
p = np.array([np.sqrt(m * m + 0.8 ** 2), 0.8, 0, 0])
e = max(abs((boost(b) @ p) @ g @ (boost(b) @ p) - m * m) for b in np.linspace(-0.95, 0.95, 39))
check("s03  E² − p² = m² le long d'un boost", e, 1e-12)
# 3. ∂_μ x^μ = 4 (trace de l'identité) ; □ e^{-ik·x} = −k² e^{-ik·x}
check("s03  ∂_μ x^μ = 4", abs(np.trace(np.eye(4)) - 4), 1e-15)
# 4. Fourier, convention du livre en 1D spatial : f̃(k) = ∫dx e^{-ikx} f(x), f(x) = ∫dk/2π e^{ikx} f̃(k)
x = np.linspace(-40, 40, 8001); dx = x[1] - x[0]
for s in (0.4, 1.0, 2.5):
    k = np.linspace(-10 / s, 10 / s, 2401); dk = k[1] - k[0]
    f = np.exp(-x ** 2 / (2 * s * s))
    ft = (np.exp(-1j * np.outer(k, x)) @ f) * dx
    exact = np.sqrt(2 * np.pi) * s * np.exp(-(s * k) ** 2 / 2)
    back = (np.exp(1j * np.outer(x[::40], k)) @ ft).real * dk / (2 * np.pi)
    check(f"s04  gaussienne σ={s} : f̃ exacte / aller-retour avec dk/2π",
          max(np.abs(ft - exact).max(), np.abs(back - f[::40]).max()), 1e-8)
    px = f ** 2 / (f ** 2).sum(); pk = np.abs(exact) ** 2 / (np.abs(exact) ** 2).sum()
    sx, sk = np.sqrt((px * x * x).sum()), np.sqrt((pk * k * k).sum())
    check(f"s04  Δx·Δk = 1/2 (σ={s})", abs(sx * sk - 0.5), 1e-6)
# 5. paquet de Klein–Gordon (s00) : centre à la vitesse de groupe k0/ω0
m, k0, s = 1.0, 2.0, 1.2
kk = np.linspace(k0 - 8 / s, k0 + 8 / s, 801); w = np.sqrt(kk ** 2 + m * m)
A = np.exp(-(kk - k0) ** 2 * s * s / 2)
xs = np.linspace(-20, 40, 3001)
cen = []
for t in (0.0, 10.0):
    ph = (A[None, :] * np.exp(1j * (np.outer(xs, kk) - w[None, :] * t))).sum(1)
    P = np.abs(ph) ** 2
    cen.append((P * xs).sum() / P.sum())
vg = (A ** 2 * kk / w).sum() / (A ** 2).sum()           # d<x>/dt = <dω/dk> exactement
check("s00  paquet massif : d<x>/dt = <k/ω> (< 1)", abs((cen[1] - cen[0]) / 10 - vg), 1e-6)
print(f"      (vitesse du paquet : {vg:.3f} ; k0/ω0 = {k0 / np.sqrt(k0 ** 2 + m * m):.3f})")
# 6. unités
alpha = C.e ** 2 / (4 * np.pi * C.epsilon_0 * C.hbar * C.c)
check("s05  1/α = 137.036 (CODATA, e²/4πε0ħc)", abs(1 / alpha - 137.035999), 1e-5)
hbarc = C.hbar * C.c / (1e6 * C.e) * 1e15
check("s05  ħc = 197.327 MeV·fm", abs(hbarc - 197.327), 1e-3)
print(f"      1/α = {1 / alpha:.6f}   ħc = {hbarc:.4f} MeV fm   ħ = {C.hbar / C.e:.4e} eV s")
print("TOUT OK" if all(ok) else f"{ok.count(False)} ÉCHEC(S)")
