"""Figure de synthèse des simulations 1, 2, 4a → prototypes/fig/p124.png"""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "video" / "scenes"))
import pisim as ps  # noqa: E402

fig, A = plt.subplots(3, 3, figsize=(16, 13))
# --- 1 : tube
xa, xb, t = -1.0, 0.5, 2.0
for ax, hb in zip(A[0, :2], (0.1, 0.01)):
    ts, X, ph = ps.tube_paths(xa, xb, t, 64, hb, 400, 0.9, seed=1)
    col = plt.cm.RdBu_r(0.5 + 0.5 * np.cos(ph))
    for k in np.argsort(-abs(ph)):
        ax.plot(ts, X[k], color=col[k], lw=0.6, alpha=0.7)
    xc = ps.classical_path_ho(xa, xb, t, ts); w = ps.tube_halfwidth(t, ts, hb)
    ax.plot(ts, xc, "k", lw=2); ax.plot(ts, xc + w, "k--", lw=1); ax.plot(ts, xc - w, "k--", lw=1)
    ax.set_title(f"(1) chemins couleur = cos(ΔS/ħ) (rouge : en phase), ħ = {hb}\n(tirets : 1re zone de Fresnel)"); ax.set_xlabel("t"); ax.set_ylabel("x")
Ns = np.array([4, 8, 16, 32, 64, 128, 256, 512])
for tt in (1.0, 4.0):
    Ke = ps.mehler_K(0.5, -1.0, tt, 0.1)
    A[0, 2].loglog(Ns, [abs(ps.trotter_K(0.5, -1.0, tt, N, 0.1)[0] - Ke) / abs(Ke) for N in Ns], "o-", label=f"t = {tt}")
A[0, 2].loglog(Ns, 2 / Ns ** 2, "k:", label="∝ 1/N²"); A[0, 2].legend()
A[0, 2].set_title("(1) somme exacte à N tranches → Mehler"); A[0, 2].set_xlabel("N")
# --- 2 : tir et VVG
t = 2.5
p0s = np.linspace(-3.5, 5.5, 60)
ts, Xt = ps.classical_traj(1.5, p0s, t)
for k in range(len(p0s)):
    A[1, 0].plot(ts, Xt[:, k], color=plt.cm.viridis(k / len(p0s)), lw=0.7)
r = ps.vvg_point(t)
idx = np.nonzero((r["xf"][:-1] - 0.3) * (r["xf"][1:] - 0.3) < 0)[0]
w = np.exp(-(r["p0"] * 0.4) ** 2 / 2)
idx = idx[w[idx] > 0.05]
_, Xr = ps.classical_traj(1.5, r["p0"][idx], t)
for k, j in enumerate(idx):
    A[1, 0].plot(ts, Xr[:, k], "r", lw=2.5)
    A[1, 0].text(t + 0.05, 0.3 + 0.25 * (k - 1), f"ν = {r['nu'][j]}", color="r")
A[1, 0].plot(t, 0.3, "ko"); A[1, 0].set_ylim(-3, 3); A[1, 0].set_title("(2) tir depuis x0 = 1.5 : les chemins classiques vers 0.3 (rouge)")
A[1, 1].plot(r["p0"], r["xf"], "k", lw=1); A[1, 1].axhline(0.3, color="r", lw=1); A[1, 1].set_xlim(-4, 6); A[1, 1].set_ylim(-3, 3)
A[1, 1].set_title("(2) x(t) en fonction de p0 : plis = caustiques"); A[1, 1].set_xlabel("p0")
A[1, 2].plot(r["X"], abs(r["kex"]), "k", lw=2, label="split-step (exact)")
A[1, 2].plot(r["X"], abs(r["ksc"]), "r--", lw=1.5, label="Van Vleck–Gutzwiller")
r2 = ps.vvg_point(t, maslov=False)
A[1, 2].plot(r2["X"], abs(r2["ksc"]), color="0.6", lw=1, label="sans phase de Maslov")
A[1, 2].legend(); A[1, 2].set_title(f"(2) |K(X, 1.5; t = {t})|, ħ = 0.05"); A[1, 2].set_xlabel("X")
# --- 4a : instantons
lam, a, beta, M = 0.2, 1.5, 40.0, 400
rr = ps.dw_pimc(lam, a, beta, M, nsweep=20000, nsnap=4)
tau = np.arange(M) * beta / M
for k in range(2):
    A[2, 0 if k == 0 else 1].plot(tau, rr["snaps"][k + 1], "k", lw=0.7)
    A[2, 0 if k == 0 else 1].axhline(a, color="b", ls=":"); A[2, 0 if k == 0 else 1].axhline(-a, color="b", ls=":")
    A[2, 0 if k == 0 else 1].set_title("(4a) un chemin PIMC en temps imaginaire : sauts = instantons"); A[2, 0 if k == 0 else 1].set_xlabel("τ")
ex = ps.dw_exact(lam, a, beta, rr["tau"])
A[2, 2].semilogy(rr["tau"], ex["C"], "k", lw=2, label="exact (diagonalisation)")
A[2, 2].errorbar(rr["tau"][::5], rr["C"][::5], rr["Cerr"][::5], fmt="o", ms=3, color="r", label="PIMC")
dE = ex["E"][1] - ex["E"][0]
A[2, 2].semilogy(rr["tau"], ex["x01"] ** 2 * np.cosh(dE * (rr["tau"] - beta / 2)) / np.cosh(dE * beta / 2), "b:", label="|x01|² e^{−ΔE τ}")
A[2, 2].set_xlim(0, 15); A[2, 2].set_ylim(1e-2, 3); A[2, 2].legend(); A[2, 2].set_title("(4a) ⟨x(0)x(τ)⟩ : la pente donne ΔE")
fig.tight_layout(); fig.savefig(HERE / "fig" / "p124.png", dpi=90)
