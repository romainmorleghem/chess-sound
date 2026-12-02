"""Validation des espions. python3 path_integrals/prototypes/p_spies_validate.py"""
import sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "scenes"))
import pisim as ps  # noqa: E402

X = np.linspace(-6, 6, 601); h = ps.slits(2, 0.4, 1.6)
rel = lambda a, b: np.sqrt(np.sum(abs(a - b) ** 2) / np.sum(abs(b) ** 2))
A1 = ps.one_wall_exact([h[0]], 5, 6, X); A2 = ps.one_wall_exact([h[1]], 5, 6, X)
print("(A) un espion à la fente du haut, recouvrement γ des témoins")
for g in (1.0, 0.5, 0.0):
    I, *_ = ps.spy_intensity([h], [5.0], 11.0, X, {0: {1}}, g)
    ref = abs(A1) ** 2 + abs(A2) ** 2 + 2 * g * np.real(A1 * np.conj(A2))
    print(f"   γ = {g:.1f} : écart à |A1|² + |A2|² + 2γ Re(A1 A2*) = {rel(I, ref):.1e}")

print("(B) matrice densité sans espion vs évolution libre analytique des deux faisceaux")
r = ps.watched_density(0, 0.5, nz=5)
x = r["x"]; T = 12.0
an = ps.free_gauss(x - 1.2, T, 0.1, 0.25) + ps.free_gauss(x + 1.2, T, 0.1, 0.25)
an = abs(an) ** 2; an /= an.sum() * (x[1] - x[0])
print(f"   écart relatif L2 à z = 12 : {rel(r['dens'][-1], an):.1e}")

print("(C) moyenne de K expériences uniques vs matrice densité (12 plaques d'espions, δ = 0.5)")
t0 = time.time(); dm = ps.watched_density(12, 0.5, nz=5)["dens"][-1]
for K in (50, 200, 800):
    avg = np.mean([ps.watched_run(12, 0.5, seed=s, nz=5)["dens"][-1] for s in range(K)], axis=0)
    print(f"   K = {K:4d} : écart relatif L2 = {rel(avg, dm):.3f}   (attendu ∝ 1/√K)")
print(f"   ({time.time() - t0:.0f} s)")

print("(D) visibilité des franges au centre (|x| < 3, z = 12)")
def vis(d):
    m = abs(x) < 3; I = d[m]; return (I.max() - I.min()) / (I.max() + I.min())
print(f"{'plaques':>8} | " + " | ".join(f"δ = {dl:<4}" for dl in (2.0, 1.0, 0.5)))
for npl in (0, 1, 3, 12, 48):
    print(f"{npl:8d} | " + " | ".join(f"{vis(ps.watched_density(npl, dl, nz=3)['dens'][-1]):8.2f}" for dl in (2.0, 1.0, 0.5)))
