"""Prototype 5 — thimbles de Lefschetz.

(a) jouet : ∫ e^{i(z³/3 + az)} dz = 2π Ai(a), décomposé en thimbles (n_σ, I_σ), pour plusieurs a ;
(b) propagateur anharmonique discrétisé (N pas de Trotter) : quadrature sur ℝ vs sur la variété flotée,
    référence split-step ; phase moyenne ⟨e^{iφ}⟩ en fonction du temps de flot (problème du signe).

    python3 path_integrals/prototypes/p5_thimbles.py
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
from pisim import airy_S, airy_decomposition, Anharmonic, metropolis_phase  # noqa: E402

FIG = HERE / "fig"; FIG.mkdir(exist_ok=True)


def part_a():
    print("(a) Airy : Σ n_σ I_σ  vs  2π Ai(a)")
    print(f"{'a':>14} | {'n':>7} | {'Σ n I':>22} | {'2π Ai(a)':>22} | {'|écart|':>8}")
    As = [2.0 * np.exp(0.05j), 0.5 * np.exp(0.05j), -1.0 + 0.05j, -3.0 + 0.05j, 2.0 * np.exp(2.5j)]
    res = []
    for a in As:
        r = airy_decomposition(a); res.append((a, r))
        print(f"{a:14.3f} | {str(r['n']):>7} | {r['total']:22.6f} | {r['exact']:22.6f} | {abs(r['total'] - r['exact']):8.1e}")
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.2))
    X, Y = np.meshgrid(np.linspace(-4, 4, 400), np.linspace(-4, 4, 400))
    for ax, (a, r) in zip(axs, res[:4]):
        S = airy_S(a)[0]
        ax.contourf(X, Y, np.clip(-S(X + 1j * Y).real, -6, 6), 30, cmap="RdBu_r")
        for k in range(2):
            for br in r["J"][k]:
                ax.plot(br.real, br.imag, color="gold" if r["n"][k] else "0.4", lw=2.2)
            for br in r["K"][k]:
                ax.plot(br.real, br.imag, color="k", lw=0.8, ls="--")
            ax.plot(r["crit"][k].real, r["crit"][k].imag, "wo", ms=6, mec="k")
        ax.axhline(0, color="w", lw=1)
        ax.set_xlim(-4, 4); ax.set_ylim(-4, 4); ax.set_aspect("equal")
        ax.set_title(f"a = {a:.2f}   n = {r['n']}")
    fig.suptitle("Re(−S) ; thimbles (or : contribuent), anti-thimbles (tirets)")
    fig.tight_layout(); fig.savefig(FIG / "p5_airy.png", dpi=110); plt.close(fig)


def quad_grid(m, T, L, n):
    """Quadrature produit (trapèzes) sur [−L, L]^N centrée en a (pour x_0) / interpolée vers x_f."""
    centers = np.linspace(m.a, m.xf, m.N + 1)[:-1]
    g = np.linspace(-L, L, n); h = g[1] - g[0]
    G = np.stack(np.meshgrid(*([g] * m.N), indexing="ij"), -1).reshape(-1, m.N) + centers
    tot = 0
    for chunk in np.array_split(G, max(1, len(G) // 20000)):
        tot += m.integrand(chunk, T).sum()
    f = None
    return m.pref() * tot * h ** m.N, f


def part_b():
    print("\n(b) propagateur anharmonique V = x²/2 + x⁴/4, t = 1, ψ0 gaussienne (a = 1, σ = 0.6), x_f = 0.5")
    print(f"{'N':>2} | {'T_flot':>6} | {'grille':>8} | {'Ψ quadrature':>22} | {'Ψ split-step':>22} | {'écart rel':>9} | {'⟨e^iφ⟩ grille':>13}")
    for N in (2, 3):
        m = Anharmonic(N)
        ref = m.reference()
        for T, n, L in ((0.0, 161, 8.0), (0.0, 321, 8.0), (0.05, 61, 4.0), (0.2, 41, 4.0), (0.2, 61, 4.0)):
            if N == 3 and n > 161:
                continue
            t0 = time.time()
            centers = np.linspace(m.a, m.xf, m.N + 1)[:-1]
            g = np.linspace(-L, L, n); h = g[1] - g[0]
            G = np.stack(np.meshgrid(*([g] * N), indexing="ij"), -1).reshape(-1, N) + centers
            f = np.concatenate([m.integrand(c, T) for c in np.array_split(G, max(1, len(G) // 20000))])
            val = m.pref() * f.sum() * h ** N
            phase = abs(f.sum()) / np.abs(f).sum()
            print(f"{N:2d} | {T:6.2f} | {n:4d}^{N} | {val:22.6f} | {ref:22.6f} | {abs(val - ref) / abs(ref):9.1e} | {phase:13.3f}  ({time.time() - t0:.0f} s)")
    # phase moyenne vs temps de flot pour N plus grand (Metropolis)
    print("\nphase moyenne |⟨e^{iφ}⟩| (Metropolis, 3000 tirages) en fonction du temps de flot")
    Ts = (0.0, 0.02, 0.05, 0.1, 0.2)
    print(f"{'N':>2} | " + " | ".join(f"T={T:<5}" for T in Ts))
    tab = {}
    for N in (2, 4, 6):
        m = Anharmonic(N)
        row = []
        for T in Ts:
            ph, acc = metropolis_phase(m, T, nsamp=3000, step=0.25 if T else 0.5, seed=N)
            row.append(abs(ph))
        tab[N] = row
        print(f"{N:2d} | " + " | ".join(f"{v:7.3f}" for v in row))
    # figure : intégrande sur ℝ vs sur la variété flotée (N = 2, coupe 2D) + phase moyenne
    m = Anharmonic(2)
    g = np.linspace(-3, 3, 241)
    G = np.stack(np.meshgrid(g + m.a, g + 0.75, indexing="xy"), -1).reshape(-1, 2)
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.4))
    for ax, T in zip(axs[:2], (0.0, 0.2)):
        f = m.integrand(G, T).reshape(len(g), len(g))
        ax.imshow(f.real, extent=[g[0] + m.a, g[-1] + m.a, g[0] + 0.75, g[-1] + 0.75], origin="lower", cmap="RdBu_r",
                  vmin=-abs(f).max(), vmax=abs(f).max())
        ax.set_title(f"Re f(x0, x1), temps de flot T = {T}"); ax.set_xlabel("x0"); ax.set_ylabel("x1")
    for N, row in tab.items():
        axs[2].plot(Ts, row, "o-", label=f"N = {N}")
    axs[2].set_xlabel("temps de flot T"); axs[2].set_ylabel("|⟨e^{iφ}⟩|"); axs[2].set_ylim(0, 1.05); axs[2].legend()
    axs[2].set_title("problème du signe apprivoisé")
    fig.tight_layout(); fig.savefig(FIG / "p5_propagator.png", dpi=110); plt.close(fig)
    print("figures :", FIG / "p5_airy.png", FIG / "p5_propagator.png")


if __name__ == "__main__":
    part_a()
    part_b()
