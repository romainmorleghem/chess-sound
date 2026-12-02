"""Prototype 4b — PIMC de bosons idéaux piégés (3D) : validation contre la récurrence exacte, puis figures.

    python3 path_integrals/prototypes/p4b_bosons.py
"""
import sys
import time
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "video" / "scenes"))
from pisim import (cached, trap_Tc, ideal_bosons_exact, boson_pimc, worldlines, cycles)  # noqa: E402

FIG = HERE / "fig"; FIG.mkdir(exist_ok=True)
N, d = 64, 3
Tc = trap_Tc(N, d)


def run(TT, nsweep=40000):
    beta = 1 / (TT * Tc)
    return cached("bos", lambda **k: boson_pimc(**k), N=N, beta=beta, d=d, nsweep=nsweep, ntherm=4000, seed=7, nsnap=10)


def main():
    print(f"N = {N}, d = {d}, Tc(thermo) = {Tc:.3f}")
    print(f"{'T/Tc':>5} | {'E/N exact':>9} | {'E/N MC':>16} | {'z':>5} | {'n0/N exact':>10} | {'P(k>N/2) ex':>11} | {'MC':>13} | {'χ²/ddl cycles':>13} | acc")
    rows = {}
    for TT in (1.5, 1.0, 0.8, 0.6, 0.4):
        t0 = time.time()
        r = run(TT); ex = ideal_bosons_exact(N, 1 / (TT * Tc), d)
        rows[TT] = (r, ex)
        z = (r["x2"] - ex["x2"]) / r["x2_err"]
        big = slice(N // 2, N)
        pl_ex, pl = ex["pi"][big].sum(), r["pi"][big].sum()
        pl_err = np.sqrt((r["pi_err"][big] ** 2).sum())
        m = r["pi_err"] > 0
        chi2 = (((r["pi"] - ex["pi"]) / np.where(m, r["pi_err"], 1)) ** 2)[m].sum() / max(m.sum(), 1)
        print(f"{TT:5.2f} | {ex['E'] / N:9.4f} | {r['x2'] / N:8.4f} ± {r['x2_err'] / N:.4f} | {z:+5.1f} | {ex['n0']:10.3f} | "
              f"{pl_ex:11.3f} | {pl:6.3f} ± {pl_err:.3f} | {chi2:13.2f} | {r['acc']:.2f}  ({time.time() - t0:.0f} s)")

    # figure 1 : distribution des longueurs de cycles, MC vs exact
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.8), sharey=True)
    k = np.arange(1, N + 1)
    for ax, TT in zip(axs, (1.5, 0.8, 0.4)):
        r, ex = rows[TT]
        ax.errorbar(k, r["pi"], r["pi_err"], fmt="o", ms=3, label="PIMC")
        ax.plot(k, ex["pi"], "k-", lw=1, label="récurrence exacte")
        ax.set_title(f"T/Tc = {TT}   (n0/N exact = {ex['n0']:.2f})"); ax.set_xlabel("longueur du cycle k")
        ax.set_yscale("log"); ax.set_ylim(1e-4, 1)
    axs[0].set_ylabel("P(particule dans un cycle de longueur k)"); axs[0].legend()
    fig.tight_layout(); fig.savefig(FIG / "p4b_cycles.png", dpi=110); plt.close(fig)

    # figure 2 : lignes d'univers (x, y, τ) au-dessus et en dessous de Tc
    fig = plt.figure(figsize=(12, 5.5))
    for j, TT in enumerate((1.5, 0.5)):
        beta = 1 / (TT * Tc)
        r = cached("bos", lambda **k: boson_pimc(**k), N=N, beta=beta, d=d, nsweep=8000, ntherm=4000, seed=3, nsnap=4)
        x, P = r["snaps_x"][-1], r["snaps_P"][-1]
        W = worldlines(x, P, beta, M=48)
        ax = fig.add_subplot(1, 2, j + 1, projection="3d")
        cyc = sorted(cycles(P), key=len, reverse=True)
        cols = plt.cm.tab10(np.arange(10))
        tau = np.linspace(0, beta, W.shape[1])
        for ci, c in enumerate(cyc):
            col = cols[ci % 10] if len(c) > 1 else (0.6, 0.6, 0.6, 0.6)
            for i in c:
                ax.plot(W[i, :, 0], W[i, :, 1], tau, color=col, lw=1.2 if len(c) > 1 else 0.6)
        ax.set_title(f"T/Tc = {TT} : cycles {[len(c) for c in cyc[:6]]}…")
        ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("τ")
    fig.tight_layout(); fig.savefig(FIG / "p4b_worldlines.png", dpi=110); plt.close(fig)
    print("figures :", FIG / "p4b_cycles.png", FIG / "p4b_worldlines.png")


if __name__ == "__main__":
    main()
