"""Validation des simulations 1 (tube), 2 (Van Vleck–Gutzwiller), 4a (instantons).

    python3 path_integrals/prototypes/p124_validate.py [1] [2] [4a]
"""
import sys
import time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "video" / "scenes"))
import pisim as ps  # noqa: E402

which = sys.argv[1:] or ["1", "2", "4a"]

if "1" in which:
    print("(1) Somme exacte sur les chemins à N tranches vs propagateur de Mehler (x_a = −1, x_b = 0.5, ħ = 0.1)")
    print(f"{'t':>4} | {'ν exact':>7} | " + " | ".join(f"N={N:<4} err  λ<0" for N in (8, 32, 128, 512)))
    for t in (1.0, 2.5, 4.0, 7.0):
        Ke = ps.mehler_K(0.5, -1.0, t, 0.1)
        row = []
        for N in (8, 32, 128, 512):
            K, nn = ps.trotter_K(0.5, -1.0, t, N, 0.1)
            row.append(f"{abs(K - Ke) / abs(Ke):8.1e}  {nn:3d}")
        print(f"{t:4.1f} | {int(t // np.pi):7d} | " + " | ".join(row))
    ts = np.linspace(0, 2, 9)[1:-1]
    print("demi-largeur du tube (t = 2, milieu) : ħ = 0.1 →", np.round(ps.tube_halfwidth(2, 1.0, 0.1), 3),
          "; ħ = 0.01 →", np.round(ps.tube_halfwidth(2, 1.0, 0.01), 3), "(∝ √ħ)")

if "2" in which:
    print("\n(2) Van Vleck–Gutzwiller point à point vs split-step : V = x²/2 + x⁴/4, x0 = 1.5 (source σ = 0.4ħ)")
    print("    erreur L2 relative sur les X éclairés à plus de 0.25 de tout pli (caustique) ; harmonique λ = 0 : 0.002")
    print(f"{'t':>4} | {'ħ':>6} | {'chemins →0.3':>12} | {'ν max':>5} | {'X retenus':>9} | {'err VVG':>8} | {'sans Maslov':>11} | durée")
    for t, hb in ((1.0, 0.05), (2.5, 0.05), (2.5, 0.025), (2.5, 0.0125), (5.0, 0.05), (5.0, 0.025)):
        t0 = time.time()
        kw = dict(hbar=hb, sig=0.4 * hb, npp=int(30001 * 0.05 / hb) | 1)
        r = ps.vvg_point(t, **kw); r2 = ps.vvg_point(t, maslov=False, **kw)
        Xc = ps.fold_positions(r["xf"], r["p0"], np.exp(-(r["p0"] * 0.4) ** 2 / 2))
        ok = np.all(abs(r["X"][:, None] - Xc[None, :]) > 0.25, axis=1) & (r["qmin"] < 1e8)
        nrm = np.sqrt(np.sum(abs(r["kex"][ok]) ** 2))
        e1 = np.sqrt(np.sum(abs(r["ksc"][ok] - r["kex"][ok]) ** 2)) / nrm
        e2 = np.sqrt(np.sum(abs(r2["ksc"][ok] - r2["kex"][ok]) ** 2)) / nrm
        print(f"{t:4.1f} | {hb:6.4f} | {ps.count_paths(r['xf'], 0.3):12d} | {r['nu'].max():5d} | {ok.mean():9.0%} | {e1:8.3f} | {e2:11.3f} | {time.time() - t0:.0f} s")

if "4a" in which:
    lam, a, beta, M = 0.2, 1.5, 40.0, 400
    dEi, S0, w = ps.dw_instanton(lam, a)
    print(f"\n(4a) double puits λ = {lam}, a = {a} : ω = {w:.3f}, S0 = {S0:.3f}, β = {beta}, M = {M} (τ = {beta / M})")
    t0 = time.time()
    r = ps.dw_pimc(lam, a, beta, M, nsweep=40000)
    ex = ps.dw_exact(lam, a, beta, r["tau"])
    dE = ex["E"][1] - ex["E"][0]
    fits = [ps.fit_gap(r["tau"], Cb, beta, 2.0, 8.0) for Cb in r["Cblocks"]]
    fit = ps.fit_gap(r["tau"], r["C"], beta, 2.0, 8.0)
    z = (r["C"] - ex["C"]) / np.maximum(r["Cerr"], 1e-12)
    print(f"ΔE exact (diag) = {dE:.4f} | instanton = {dEi:.4f} ({dEi / dE - 1:+.1%}) | PIMC fit = {fit:.4f} ± {np.std(fits) / np.sqrt(len(fits)):.4f}"
          f" | E2−E0 = {ex['E'][2] - ex['E'][0]:.3f} | ({time.time() - t0:.0f} s)")
    print(f"C(τ) PIMC vs exact : max |z| = {abs(z).max():.1f}, ⟨z²⟩ = {np.mean(z ** 2):.2f}  (C(0) {r['C'][0]:.4f} vs {ex['C'][0]:.4f})")
    print("formule de l'instanton vs diagonalisation (λ = 0.2) quand la barrière s'approfondit :")
    print(f"{'a':>4} | {'S0':>5} | {'g':>6} | {'ΔE exact':>10} | {'inst/exact':>10} | {'inst·(1−71g/12)/exact':>21}")
    for a2 in (1.5, 1.8, 2.1, 2.4, 2.7):
        dEi2, S02, w2 = ps.dw_instanton(lam, a2); g = 1 / (4 * w2 * a2 * a2)
        E = ps.dw_exact(lam, a2, 1.0, [0.0], n=3000, L=a2 + 3.5)["E"]
        print(f"{a2:4.1f} | {S02:5.2f} | {g:6.4f} | {E[1] - E[0]:10.3e} | {dEi2 / (E[1] - E[0]):10.3f} | {dEi2 * (1 - 71 * g / 12) / (E[1] - E[0]):21.3f}")
