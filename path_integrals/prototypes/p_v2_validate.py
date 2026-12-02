"""Validation v2 : murs percés (somme sur les séquences de trous) et systèmes quadratiques (tir parabolique, oscillateur).

    python3 path_integrals/prototypes/p_v2_validate.py
"""
import sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "video" / "scenes"))
import pisim as ps  # noqa: E402

hb, s0 = 0.1, 0.1
X = np.linspace(-8, 8, 801)
rel = lambda a, b: np.sqrt(np.sum(abs(a - b) ** 2) / np.sum(abs(b) ** 2))

print("(A) somme sur les chemins à travers les trous (ħ = 0.1)")
print("    1 mur : vs formule exacte (Faddeeva) ; plusieurs murs : vs la même somme avec 4× plus de nœuds")
print(f"{'configuration':>30} | {'séquences':>9} | {'référence':>10} | {'err L2':>8}")
cfgs = [("1 mur, 2 fentes", [ps.slits(2, 0.4, 1.2)], [5, 6]),
        ("1 mur, 3 fentes", [ps.slits(3, 0.4, 1.2)], [5, 6]),
        ("1 mur, 4 fentes", [ps.slits(4, 0.4, 1.2)], [5, 6]),
        ("1 mur, 10 fentes", [ps.slits(10, 0.4, 1.2)], [5, 6]),
        ("2 murs (3 + 4 trous)", [ps.slits(3, 0.4, 1.5), ps.slits(4, 0.4, 1.3)], [4, 4, 5]),
        ("3 murs (3 + 4 + 5 trous)", [ps.slits(3, 0.4, 1.5), ps.slits(4, 0.4, 1.3), ps.slits(5, 0.4, 1.1)], [3, 3, 3, 4])]
for name, walls, dts in cfgs:
    A = ps.walls_amplitude(walls, dts, X, hb, s0, dens=60)
    if len(walls) == 1:
        R, ref = ps.one_wall_exact(walls[0], dts[0], dts[1], X, hb, s0), "exacte"
    else:
        R, ref = ps.walls_amplitude(walls, dts, X, hb, s0, dens=240), "4× nœuds"
    nseq = int(np.prod([len(w) for w in walls]))
    print(f"{name:>30} | {nseq:9d} | {ref:>10} | {rel(A, R):8.1e}")
A, parts = ps.walls_amplitude(cfgs[5][1], cfgs[5][2], X, hb, s0, dens=60, per_sequence=True)
print(f"    3 murs : somme des {len(parts)} contributions par séquence − total = {rel(sum(parts.values()), A):.1e}")

print("\n(B) des trous partout → particule libre : 3 murs, trous de pas 0.25 sur [−12, 12], fraction ouverte f")
print(f"{'f':>6} | {'err L2 vs libre exact':>21} | {'1 − f^3':>8}")
T = 3 + 3 + 3 + 4
exact = ps.free_gauss(X, T, hb, s0)
for f in (0.5, 0.75, 0.9, 0.97, 0.99, 1.0):
    w = 0.25 * f
    wall = ps.slits(int(24 / 0.25), w, 0.25) if f < 1 else [(-12.0, 12.0)]
    A = ps.walls_amplitude([wall] * 3, [3, 3, 3, 4], X, hb, s0, dens=80)
    print(f"{f:6.2f} | {rel(A, exact):21.2e} | {1 - f ** 3:8.3f}")

print("\n(C) systèmes quadratiques : somme exacte à N tranches vs propagateur exact (x_a = 0, x_b = 1, t = 2, ħ = 0.1)")
print(f"{'système':>24} | " + " | ".join(f"N={N:<4}" for N in (4, 16, 64, 256)))
for name, kw, ex in (("libre", dict(), ps.gravity_K(1.0, 0.0, 2.0, 0.1, 0.0)),
                     ("pesanteur g = 9.8", dict(g=9.8), ps.gravity_K(1.0, 0.0, 2.0, 0.1, 9.8)),
                     ("oscillateur ω = 1", dict(w=1.0), ps.mehler_K(1.0, 0.0, 2.0, 0.1))):
    errs = [abs(ps.quad_K_N(1.0, 0.0, 2.0, N, 0.1, **kw) - ex) / abs(ex) for N in (4, 16, 64, 256)]
    print(f"{name:>24} | " + " | ".join(f"{e:7.1e}" for e in errs))
